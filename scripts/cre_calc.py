#!/usr/bin/env python3
"""CRE underwriting calculator (standard library only).

Implements the formulas in knowledge/underwriting-calc.md so a model or a person can
run them instead of doing the arithmetic by hand.

Conventions (the same ones the skills state):
  * Rates are decimals: 0.0575 means 5.75%. A value of 1 or more is rejected.
  * Cash flows are annual and arrive at year end. Year 0 is closing.
  * Debt service is 12 monthly payments. Loan balance is the balance after 12 x N payments.
  * Exit value uses FORWARD NOI: the NOI of the year after the hold (Year N + 1) divided by
    the exit cap rate. Use exit.noi_basis = "trailing" to cap the final hold year (Year N)
    instead.
  * If the sale price does not cover the loan payoff, net sale proceeds are floored at zero
    (non-recourse debt) and the gap is reported as sale_shortfall_vs_loan. Set
    exit.allow_negative_proceeds to true to treat the gap as an equity contribution instead.
  * Recurring replacement reserves are an operating expense (they are already inside NOI).
    Capital funded at closing goes into total equity. Capital scheduled after closing is
    deducted from cash flow in the year it is spent.

Run `python3 scripts/cre_calc.py --help` for the command line. Example:

    python3 scripts/cre_calc.py example > parkview.json
    python3 scripts/cre_calc.py deal parkview.json
    python3 scripts/cre_calc.py example --grid > grid.json
    python3 scripts/cre_calc.py scenarios grid.json

Input file (JSON). Only the keys shown are needed; amounts are dollars, rates are decimals:
    purchase_price, closing_costs, upfront_capex, initial_reserves, hold_years
    loan: {amount or ltv, rate, amort_years, io_years}
    operations: one of {noi: [Year 1..N+1]}, {year1_noi, noi_growth},
                or {year1_egi, year1_opex, rent_growth, expense_growth} (needed for the grid)
    capex: [Year 1..N capex paid after closing]
    exit: {cap_rate, noi_basis: "forward" | "trailing", disposition_cost_pct, allow_negative_proceeds}
    scenarios (optional): rent_growth / expense_growth {down, base, up} absolute rates,
                exit_cap_shift {down, base, up}, probability {down, base, up}, stress_thresholds
"""
import argparse
import itertools
import json
import sys

# The Parkview Apartments deal from knowledge/underwriting-calc.md (Worked Examples 1-6).
EXAMPLE_DEAL = {
    "purchase_price": 32000000,
    "closing_costs": 0,
    "hold_years": 5,
    "loan": {"amount": 22400000, "rate": 0.0575, "amort_years": 30, "io_years": 0},
    "operations": {"year1_noi": 2063700, "noi_growth": 0.025},
    "exit": {"cap_rate": 0.0675, "noi_basis": "forward", "disposition_cost_pct": 0.02},
}

# Same deal with EGI, OpEx and base growth rates, which the 27-scenario grid needs.
EXAMPLE_GRID_DEAL = dict(
    EXAMPLE_DEAL,
    operations={"year1_egi": 3751200, "year1_opex": 1687500, "rent_growth": 0.03, "expense_growth": 0.03},
)

PROB_DEFAULT = {"down": 0.25, "base": 0.50, "up": 0.25}
STATES = ("down", "base", "up")
# Offsets from the base case, as in skills/underwriting/scenario-analyst.md: from a 3% base,
# rent growth runs -2% / 3% / 5%, expense growth 5% / 3% / 2%, and the exit cap +50 / 0 / -25 bps.
RENT_OFFSET_DEFAULT = {"down": -0.05, "base": 0.0, "up": 0.02}
EXPENSE_OFFSET_DEFAULT = {"down": 0.02, "base": 0.0, "up": -0.01}
EXIT_CAP_SHIFT_DEFAULT = {"down": 0.0050, "base": 0.0, "up": -0.0025}


# ---------------------------------------------------------------------------
# Debt
# ---------------------------------------------------------------------------

def _check_rate(rate):
    if rate < 0 or rate >= 1:
        raise ValueError("rate must be a decimal between 0 and 1 (0.0575 for 5.75 percent), got %r" % (rate,))


def monthly_payment(loan, annual_rate, amort_years, interest_only=False):
    """Level monthly payment on an amortizing loan, or the interest-only payment."""
    _check_rate(annual_rate)
    r = annual_rate / 12.0
    if interest_only:
        return loan * r
    n = int(round(amort_years * 12))
    if n <= 0:
        raise ValueError("amort_years must be positive")
    if r == 0:
        return loan / n
    growth = (1.0 + r) ** n
    return loan * r * growth / (growth - 1.0)


def annual_debt_service(loan, annual_rate, amort_years, interest_only=False):
    return 12.0 * monthly_payment(loan, annual_rate, amort_years, interest_only)


def loan_balance(loan, annual_rate, amort_years, months_elapsed, io_months=0):
    """Remaining principal after `months_elapsed` payments.

    The first `io_months` payments are interest only, then the loan amortizes over
    `amort_years` years starting from the end of the IO period.
    """
    _check_rate(annual_rate)
    if months_elapsed <= io_months:
        return float(loan)
    r = annual_rate / 12.0
    n = int(round(amort_years * 12))
    k = months_elapsed - io_months
    if k >= n:
        return 0.0
    pay = monthly_payment(loan, annual_rate, amort_years)
    if r == 0:
        return loan - pay * k
    growth = (1.0 + r) ** k
    return loan * growth - pay * (growth - 1.0) / r


def debt_service_by_year(loan, annual_rate, amort_years, years, io_years=0):
    """Annual debt service for each hold year. IO years pay interest only."""
    out = []
    for year in range(1, years + 1):
        if year <= io_years:
            out.append(annual_debt_service(loan, annual_rate, amort_years, True))
        else:
            out.append(annual_debt_service(loan, annual_rate, amort_years))
    return out


# ---------------------------------------------------------------------------
# Ratios
# ---------------------------------------------------------------------------

def dscr(noi, debt_service):
    return None if debt_service == 0 else noi / debt_service


def debt_yield(noi, loan):
    return None if loan == 0 else noi / loan


def cash_on_cash(cash_flow, equity):
    return None if equity == 0 else cash_flow / equity


def cap_rate(noi, price):
    return None if price == 0 else noi / price


# ---------------------------------------------------------------------------
# Exit
# ---------------------------------------------------------------------------

def exit_value(noi_by_year, hold_years, exit_cap, basis="forward"):
    """Gross sale price.

    noi_by_year is a list where index 0 is Year 1. "forward" capitalizes Year N + 1 NOI
    (so the list must hold at least hold_years + 1 entries); "trailing" capitalizes Year N.
    """
    if exit_cap <= 0:
        raise ValueError("exit_cap must be positive")
    if basis == "forward":
        if len(noi_by_year) < hold_years + 1:
            raise ValueError("forward NOI needs Year %d NOI; got %d years" % (hold_years + 1, len(noi_by_year)))
        noi = noi_by_year[hold_years]
    elif basis == "trailing":
        noi = noi_by_year[hold_years - 1]
    else:
        raise ValueError("basis must be 'forward' or 'trailing'")
    return noi / exit_cap


# ---------------------------------------------------------------------------
# Returns
# ---------------------------------------------------------------------------

def npv(rate, cash_flows):
    return sum(cf / (1.0 + rate) ** t for t, cf in enumerate(cash_flows))


def irr(cash_flows):
    """Annual IRR by bracketing and bisection. None if the flows never change sign."""
    if not (any(cf < 0 for cf in cash_flows) and any(cf > 0 for cf in cash_flows)):
        return None
    lo = -0.999999
    hi = 1.0
    f_lo = npv(lo, cash_flows)
    f_hi = npv(hi, cash_flows)
    while f_lo * f_hi > 0 and hi < 1e9:
        hi *= 2.0
        f_hi = npv(hi, cash_flows)
    if f_lo * f_hi > 0:
        return None
    for _ in range(300):
        mid = (lo + hi) / 2.0
        f_mid = npv(mid, cash_flows)
        if f_lo * f_mid <= 0:
            hi = mid
            f_hi = f_mid
        else:
            lo = mid
            f_lo = f_mid
        if hi - lo < 1e-14:
            break
    return (lo + hi) / 2.0


def equity_multiple(cash_flows):
    """Total distributions / total equity contributed.

    Year 0 and any later negative flow (a capital call) are contributions. Positive flows
    are distributions. None if nothing was contributed.
    """
    contributed = sum(-cf for cf in cash_flows if cf < 0)
    distributed = sum(cf for cf in cash_flows if cf > 0)
    return None if contributed == 0 else distributed / contributed


# ---------------------------------------------------------------------------
# Deal model
# ---------------------------------------------------------------------------

def total_equity(price, loan, closing_costs=0.0, upfront_capex=0.0, initial_reserves=0.0):
    """Equity at closing: price + closing costs + capital funded at closing + funded reserves - loan."""
    return price + closing_costs + upfront_capex + initial_reserves - loan


def _noi_path(ops, years, rent_growth=None, expense_growth=None):
    """NOI for Years 1..years, from one of three input styles. Returns (noi, egi, opex)."""
    if "noi" in ops:
        noi = [float(x) for x in ops["noi"]]
        if len(noi) < years:
            raise ValueError("operations.noi needs at least %d values" % years)
        return noi, None, None
    if "year1_egi" in ops:
        rg = ops.get("rent_growth", 0.0) if rent_growth is None else rent_growth
        eg = ops.get("expense_growth", 0.0) if expense_growth is None else expense_growth
        egi = [ops["year1_egi"] * (1.0 + rg) ** t for t in range(years)]
        opex = [ops["year1_opex"] * (1.0 + eg) ** t for t in range(years)]
        return [e - o for e, o in zip(egi, opex)], egi, opex
    if "year1_noi" in ops:
        g = ops.get("noi_growth", 0.0)
        return [ops["year1_noi"] * (1.0 + g) ** t for t in range(years)], None, None
    raise ValueError("operations needs noi, year1_egi + year1_opex, or year1_noi")


def run_deal(deal, rent_growth=None, expense_growth=None, exit_cap=None):
    """Full hold-period model. Optional arguments override the deal's growth rates and exit cap."""
    hold = int(deal.get("hold_years", 5))
    price = float(deal["purchase_price"])
    loan_in = deal["loan"]
    loan = float(loan_in["amount"]) if "amount" in loan_in else price * float(loan_in["ltv"])
    rate = float(loan_in["rate"])
    amort = float(loan_in["amort_years"])
    io_years = float(loan_in.get("io_years", 0))

    closing = float(deal.get("closing_costs", 0.0))
    upfront = float(deal.get("upfront_capex", 0.0))
    reserves0 = float(deal.get("initial_reserves", 0.0))
    equity0 = total_equity(price, loan, closing, upfront, reserves0)

    # Hold years plus the forward year used for the exit.
    noi_all, _, _ = _noi_path(deal["operations"], hold + 1, rent_growth, expense_growth)
    noi = noi_all[:hold]

    capex = [float(x) for x in deal.get("capex", [])]
    capex = (capex + [0.0] * hold)[:hold]

    ex = deal["exit"]
    cap = float(ex["cap_rate"]) if exit_cap is None else exit_cap
    basis = ex.get("noi_basis", "forward")
    disp_pct = float(ex.get("disposition_cost_pct", 0.0))

    ds = []
    for year in range(1, hold + 1):
        io = year <= io_years
        ds.append(annual_debt_service(loan, rate, amort, io))
    months = hold * 12
    bal = loan_balance(loan, rate, amort, months, io_months=int(round(io_years * 12)))

    gross = exit_value(noi_all, hold, cap, basis)
    disposition = gross * disp_pct
    net_sale = gross - disposition - bal
    # If the sale does not cover the loan, equity is not asked to fund the gap (non-recourse
    # debt) unless exit.allow_negative_proceeds is true (recourse debt: the gap is a capital call).
    shortfall = max(0.0, -net_sale)
    if not ex.get("allow_negative_proceeds", False):
        net_sale = max(0.0, net_sale)

    cf_before_capex = [n - d for n, d in zip(noi, ds)]
    cf_after_capex = [c - x for c, x in zip(cf_before_capex, capex)]
    flows = [-equity0] + list(cf_after_capex)
    flows[-1] += net_sale

    dscr_by_year = [dscr(n, d) for n, d in zip(noi, ds)]
    coc_by_year = [cash_on_cash(c, equity0) for c in cf_after_capex]
    return {
        "loan_amount": loan,
        "total_equity_at_closing": equity0,
        "noi_by_year": noi,
        "forward_noi_year_after_hold": noi_all[hold],
        "debt_service_by_year": ds,
        "capex_by_year": capex,
        "cash_flow_after_capex_by_year": cf_after_capex,
        "dscr_by_year": dscr_by_year,
        "cash_on_cash_by_year": coc_by_year,
        "debt_yield_year1": debt_yield(noi[0], loan),
        "in_place_cap_rate": cap_rate(noi[0], price),
        "exit_noi_basis": basis,
        "exit_cap_rate": cap,
        "exit_value": gross,
        "disposition_costs": disposition,
        "loan_balance_at_exit": bal,
        "net_sale_proceeds": net_sale,
        "sale_shortfall_vs_loan": shortfall,
        "cash_flows": flows,
        "irr": irr(flows),
        "equity_multiple": equity_multiple(flows),
        "min_dscr": min(d for d in dscr_by_year if d is not None) if any(d is not None for d in dscr_by_year) else None,
    }


# ---------------------------------------------------------------------------
# 27-scenario grid (rent growth x expense growth x exit cap)
# ---------------------------------------------------------------------------

def scenario_grid(deal):
    """Run the 3 x 3 x 3 grid from skills/underwriting/scenario-analyst.md.

    The grid varies rent growth, expense growth and exit cap rate. It does not vary vacancy.
    Rent growth applies to EGI and expense growth to OpEx, so the deal needs year1_egi,
    year1_opex, rent_growth and expense_growth (the BASE rates). DOWN and UP are offsets from
    BASE unless deal["scenarios"] gives absolute rates under rent_growth / expense_growth.
    """
    ops = deal["operations"]
    if "year1_egi" not in ops or "year1_opex" not in ops:
        raise ValueError("scenario grid needs operations.year1_egi and operations.year1_opex")
    if ("rent_growth" not in ops or "expense_growth" not in ops) and not (
            "rent_growth" in deal.get("scenarios", {}) and "expense_growth" in deal.get("scenarios", {})):
        raise ValueError("scenario grid needs the base operations.rent_growth and operations.expense_growth")
    sc = deal.get("scenarios", {})
    if "rent_growth" in sc:
        rent = sc["rent_growth"]
    else:
        base = ops["rent_growth"]
        rent = {k: round(base + v, 10) for k, v in RENT_OFFSET_DEFAULT.items()}
    if "expense_growth" in sc:
        exp = sc["expense_growth"]
    else:
        base = ops["expense_growth"]
        exp = {k: round(base + v, 10) for k, v in EXPENSE_OFFSET_DEFAULT.items()}
    shift = sc.get("exit_cap_shift", EXIT_CAP_SHIFT_DEFAULT)
    prob = sc.get("probability", PROB_DEFAULT)
    base_cap = float(deal["exit"]["cap_rate"])
    thresholds = sc.get("stress_thresholds", {"min_dscr": 1.0})
    results = []
    for r_state, e_state, x_state in itertools.product(STATES, STATES, STATES):
        out = run_deal(deal, rent_growth=rent[r_state], expense_growth=exp[e_state],
                       exit_cap=round(base_cap + shift[x_state], 10))
        cocs = [c for c in out["cash_on_cash_by_year"] if c is not None]
        results.append({
            "id": "S-%s-%s-%s" % (r_state.upper(), e_state.upper(), x_state.upper()),
            "rent_growth": rent[r_state],
            "expense_growth": exp[e_state],
            "exit_cap": round(base_cap + shift[x_state], 10),
            "year1_noi": out["noi_by_year"][0],
            "final_year_noi": out["noi_by_year"][-1],
            "forward_noi": out["forward_noi_year_after_hold"],
            "exit_value": out["exit_value"],
            "irr": out["irr"],
            "equity_multiple": out["equity_multiple"],
            "avg_cash_on_cash": sum(cocs) / len(cocs) if cocs else None,
            "min_dscr": out["min_dscr"],
            "min_cash_on_cash": min(cocs) if cocs else None,
            "probability": prob[r_state] * prob[e_state] * prob[x_state],
        })
    total_p = sum(s["probability"] for s in results)

    def weighted(key):
        pairs = [(s[key], s["probability"]) for s in results if s[key] is not None]
        return sum(v * p for v, p in pairs) / sum(p for _, p in pairs) if pairs else None

    by_irr = sorted((s for s in results if s["irr"] is not None), key=lambda s: s["irr"])
    median = by_irr[len(by_irr) // 2] if by_irr else None
    index = {s["id"]: s for s in results}

    def swing(axis):
        ids = {
            "rent": ("S-DOWN-BASE-BASE", "S-BASE-BASE-BASE", "S-UP-BASE-BASE"),
            "expense": ("S-BASE-DOWN-BASE", "S-BASE-BASE-BASE", "S-BASE-UP-BASE"),
            "exit_cap": ("S-BASE-BASE-DOWN", "S-BASE-BASE-BASE", "S-BASE-BASE-UP"),
        }[axis]
        d, b, u = (index[i]["irr"] for i in ids)
        return {"irr_down": d, "irr_base": b, "irr_up": u,
                "spread": (u - d) if d is not None and u is not None else None}

    stress = []
    for s in results:
        if s["min_dscr"] is not None and s["min_dscr"] < thresholds.get("min_dscr", 1.0):
            stress.append({"id": s["id"], "failure": "min DSCR below threshold", "value": s["min_dscr"]})
        if s["min_cash_on_cash"] is not None and s["min_cash_on_cash"] < 0:
            stress.append({"id": s["id"], "failure": "negative cash flow year", "value": s["min_cash_on_cash"]})
        if s["irr"] is not None and s["irr"] < 0:
            stress.append({"id": s["id"], "failure": "negative IRR", "value": s["irr"]})
        if s["equity_multiple"] is not None and s["equity_multiple"] < 1.0:
            stress.append({"id": s["id"], "failure": "equity multiple below 1.0x", "value": s["equity_multiple"]})
    failed_ids = {f["id"] for f in stress}
    return {
        "scenario_count": len(results),
        "probability_total": total_p,
        "scenarios": results,
        "best_case": by_irr[-1]["id"] if by_irr else None,
        "worst_case": by_irr[0]["id"] if by_irr else None,
        "median_case": median["id"] if median else None,
        # Weighted IRR covers scenarios where an IRR exists. A scenario that never returns the
        # equity has no IRR; it is listed here so the reader can see the average is flattered.
        "weighted_irr": weighted("irr"),
        "irr_undefined_scenarios": [s["id"] for s in results if s["irr"] is None],
        "irr_undefined_probability": sum(s["probability"] for s in results if s["irr"] is None),
        "weighted_equity_multiple": weighted("equity_multiple"),
        "weighted_avg_cash_on_cash": weighted("avg_cash_on_cash"),
        "sensitivity": {axis: swing(axis) for axis in ("rent", "expense", "exit_cap")},
        "stress_failures": stress,
        "stress_failure_scenarios": len(failed_ids),
        "stress_failure_probability": sum(index[i]["probability"] for i in failed_ids),
    }


# ---------------------------------------------------------------------------
# Command line
# ---------------------------------------------------------------------------

def _emit(obj):
    json.dump(obj, sys.stdout, indent=2, sort_keys=False)
    sys.stdout.write("\n")


def _load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def build_parser():
    p = argparse.ArgumentParser(description="CRE underwriting calculator (standard library only). Rates are decimals.")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("payment", help="monthly and annual debt service")
    s.add_argument("--loan", type=float, required=True)
    s.add_argument("--rate", type=float, required=True, help="annual rate as a decimal, 0.0575")
    s.add_argument("--amort-years", type=float, default=30)
    s.add_argument("--interest-only", action="store_true")

    s = sub.add_parser("balance", help="loan balance after N months")
    s.add_argument("--loan", type=float, required=True)
    s.add_argument("--rate", type=float, required=True)
    s.add_argument("--amort-years", type=float, default=30)
    s.add_argument("--months", type=int, required=True)
    s.add_argument("--io-months", type=int, default=0)

    s = sub.add_parser("dscr", help="NOI / debt service")
    s.add_argument("--noi", type=float, required=True)
    s.add_argument("--debt-service", type=float, required=True)

    s = sub.add_parser("debt-yield", help="NOI / loan")
    s.add_argument("--noi", type=float, required=True)
    s.add_argument("--loan", type=float, required=True)

    s = sub.add_parser("coc", help="cash-on-cash")
    s.add_argument("--cash-flow", type=float, required=True)
    s.add_argument("--equity", type=float, required=True)

    s = sub.add_parser("exit", help="exit value from an NOI list (Year 1 first)")
    s.add_argument("--noi", type=float, nargs="+", required=True, help="NOI for Year 1, Year 2, ...")
    s.add_argument("--hold-years", type=int, required=True)
    s.add_argument("--cap", type=float, required=True)
    s.add_argument("--basis", choices=("forward", "trailing"), default="forward")

    s = sub.add_parser("irr", help="IRR of annual cash flows, Year 0 first")
    s.add_argument("--flows", type=float, nargs="+", required=True)

    s = sub.add_parser("multiple", help="equity multiple of annual cash flows, Year 0 first")
    s.add_argument("--flows", type=float, nargs="+", required=True)

    s = sub.add_parser("example", help="print the Parkview example deal as JSON")
    s.add_argument("--grid", action="store_true", help="the EGI/OpEx version that the scenarios command needs")

    s = sub.add_parser("deal", help="full hold-period model from a JSON file")
    s.add_argument("file")

    s = sub.add_parser("scenarios", help="27-scenario grid from a JSON file")
    s.add_argument("file")
    return p


def main(argv=None):
    a = build_parser().parse_args(argv)
    try:
        if a.cmd == "payment":
            pay = monthly_payment(a.loan, a.rate, a.amort_years, a.interest_only)
            _emit({"monthly_payment": pay, "annual_debt_service": 12 * pay})
        elif a.cmd == "balance":
            _emit({"balance": loan_balance(a.loan, a.rate, a.amort_years, a.months, a.io_months)})
        elif a.cmd == "dscr":
            _emit({"dscr": dscr(a.noi, a.debt_service)})
        elif a.cmd == "debt-yield":
            _emit({"debt_yield": debt_yield(a.noi, a.loan)})
        elif a.cmd == "coc":
            _emit({"cash_on_cash": cash_on_cash(a.cash_flow, a.equity)})
        elif a.cmd == "exit":
            _emit({"exit_value": exit_value(a.noi, a.hold_years, a.cap, a.basis), "basis": a.basis})
        elif a.cmd == "irr":
            _emit({"irr": irr(a.flows)})
        elif a.cmd == "multiple":
            _emit({"equity_multiple": equity_multiple(a.flows)})
        elif a.cmd == "example":
            _emit(EXAMPLE_GRID_DEAL if a.grid else EXAMPLE_DEAL)
        elif a.cmd == "deal":
            _emit(run_deal(_load(a.file)))
        elif a.cmd == "scenarios":
            _emit(scenario_grid(_load(a.file)))
    except (ValueError, KeyError) as exc:
        sys.stderr.write("error: %s\n" % exc)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
