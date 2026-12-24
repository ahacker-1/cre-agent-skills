#!/usr/bin/env python3
"""Tests for scripts/cre_calc.py (standard library only).

Run:  python3 scripts/test_cre_calc.py

The Parkview worked example is checked two ways. The calculator uses closed-form formulas; the
checks here use independent methods (a month-by-month loan schedule with Decimal arithmetic,
a payment found by bisection on the schedule, and a secant-method IRR) so a mistake in one
formula cannot hide behind itself.
"""
import contextlib
import copy
import io
import json
import os
import sys
import unittest
from decimal import Decimal, getcontext

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import cre_calc as c  # noqa: E402

getcontext().prec = 40

# Parkview (knowledge/underwriting-calc.md, Worked Examples 1-6)
PRICE = 32_000_000
LOAN = 22_400_000
EQUITY = 9_600_000
NOI1 = 2_063_700


def schedule_balance(loan, annual_rate, payment, months):
    """Balance by stepping the loan one month at a time (no closed form)."""
    r = Decimal(str(annual_rate)) / 12
    bal = Decimal(str(loan))
    for _ in range(months):
        bal = bal * (1 + r) - payment
    return bal


def schedule_payment(loan, annual_rate, years):
    """Find the level payment that retires the loan, by bisection on the month-by-month schedule."""
    months = years * 12
    lo, hi = Decimal(0), Decimal(str(loan))
    for _ in range(200):
        mid = (lo + hi) / 2
        if schedule_balance(loan, annual_rate, mid, months) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def secant_irr(flows):
    """IRR by the secant method on NPV (a different algorithm from the calculator's bisection)."""
    def f(x):
        return sum(Decimal(str(cf)) / (1 + x) ** t for t, cf in enumerate(flows))
    x0, x1 = Decimal("0.05"), Decimal("0.15")
    for _ in range(100):
        f0, f1 = f(x0), f(x1)
        if f1 == f0:
            break
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        x0, x1 = x1, x2
        if abs(x1 - x0) < Decimal("1e-20"):
            break
    return x1


def parkview():
    return copy.deepcopy(c.EXAMPLE_DEAL)


class DebtTests(unittest.TestCase):
    def test_textbook_payment(self):
        # $100,000 at 6% over 30 years is the standard $599.55 a month.
        self.assertAlmostEqual(c.monthly_payment(100_000, 0.06, 30), 599.55, places=2)

    def test_payment_matches_schedule_method(self):
        pay = c.monthly_payment(LOAN, 0.0575, 30)
        self.assertAlmostEqual(pay, float(schedule_payment(LOAN, 0.0575, 30)), places=4)
        self.assertAlmostEqual(pay, 130_720.32, places=2)
        self.assertAlmostEqual(c.annual_debt_service(LOAN, 0.0575, 30), 1_568_643.84, places=2)

    def test_balance_matches_schedule_method(self):
        pay = schedule_payment(LOAN, 0.0575, 30)
        for months in (12, 60, 120, 359):
            expected = float(schedule_balance(LOAN, 0.0575, pay, months))
            self.assertAlmostEqual(c.loan_balance(LOAN, 0.0575, 30, months), expected, places=3)
        self.assertAlmostEqual(c.loan_balance(LOAN, 0.0575, 30, 60), 20_778_729.85, places=2)

    def test_balance_edges(self):
        self.assertEqual(c.loan_balance(LOAN, 0.0575, 30, 360), 0.0)
        self.assertEqual(c.loan_balance(LOAN, 0.0575, 30, 0), LOAN)
        # During IO the balance does not move; amortization starts after.
        self.assertEqual(c.loan_balance(LOAN, 0.0575, 30, 24, io_months=24), LOAN)
        self.assertAlmostEqual(
            c.loan_balance(LOAN, 0.0575, 30, 84, io_months=24), c.loan_balance(LOAN, 0.0575, 30, 60), places=6)

    def test_interest_only(self):
        self.assertAlmostEqual(c.monthly_payment(LOAN, 0.0575, 30, interest_only=True), 107_333.3333, places=3)
        self.assertAlmostEqual(c.annual_debt_service(LOAN, 0.0575, 30, interest_only=True), 1_288_000, places=6)

    def test_zero_rate(self):
        self.assertAlmostEqual(c.monthly_payment(360_000, 0.0, 30), 1000.0)

    def test_percent_not_decimal_rejected(self):
        with self.assertRaises(ValueError):
            c.monthly_payment(LOAN, 5.75, 30)


class RatioTests(unittest.TestCase):
    def test_ratios(self):
        ads = c.annual_debt_service(LOAN, 0.0575, 30)
        self.assertAlmostEqual(c.dscr(NOI1, ads), 1.3156, places=4)
        self.assertAlmostEqual(c.debt_yield(NOI1, LOAN), 0.0921, places=4)
        self.assertAlmostEqual(c.cash_on_cash(NOI1 - ads, EQUITY), 0.05157, places=5)
        self.assertAlmostEqual(c.cap_rate(NOI1, PRICE), 0.06449, places=5)

    def test_zero_denominators(self):
        self.assertIsNone(c.dscr(100, 0))
        self.assertIsNone(c.debt_yield(100, 0))
        self.assertIsNone(c.cash_on_cash(100, 0))


class IrrTests(unittest.TestCase):
    def test_known_irr(self):
        self.assertAlmostEqual(c.irr([-100, 110]), 0.10, places=10)
        self.assertAlmostEqual(c.irr([-1000, 0, 0, 1331]), 0.10, places=10)
        self.assertAlmostEqual(c.irr([-100, 50, 50, 50]), 0.2338, places=4)  # standard textbook figure

    def test_negative_irr(self):
        self.assertAlmostEqual(c.irr([-100, 90]), -0.10, places=10)

    def test_no_sign_change(self):
        self.assertIsNone(c.irr([100, 100]))
        self.assertIsNone(c.irr([-100, -5]))

    def test_matches_secant_method(self):
        flows = [-9_600_000, 495_056.16, 546_648.66, 599_530.97, 653_735.34, 13_829_666.99]
        self.assertAlmostEqual(c.irr(flows), float(secant_irr(flows)), places=9)

    def test_equity_multiple(self):
        self.assertAlmostEqual(c.equity_multiple([-100, 10, 10, 130]), 1.5)
        # A capital call in Year 2 counts as equity contributed, not as a reduction of distributions.
        self.assertAlmostEqual(c.equity_multiple([-100, 10, -20, 150]), 160 / 120)
        self.assertIsNone(c.equity_multiple([0, 10]))


class ExitTests(unittest.TestCase):
    def test_forward_vs_trailing(self):
        noi = [100.0, 110.0, 121.0, 133.1, 146.41, 161.051]
        self.assertAlmostEqual(c.exit_value(noi, 5, 0.05, "forward"), 161.051 / 0.05)
        self.assertAlmostEqual(c.exit_value(noi, 5, 0.05, "trailing"), 146.41 / 0.05)

    def test_forward_needs_the_extra_year(self):
        with self.assertRaises(ValueError):
            c.exit_value([100.0] * 5, 5, 0.05, "forward")


class WorkedExampleTests(unittest.TestCase):
    """Knowledge base Worked Examples 1-6, against independent computations."""

    def setUp(self):
        self.r = c.run_deal(parkview())

    def test_equity_and_debt_service(self):
        self.assertEqual(self.r["total_equity_at_closing"], EQUITY)
        self.assertAlmostEqual(self.r["debt_service_by_year"][0], 1_568_643.84, places=2)

    def test_noi_path_and_forward_year(self):
        want = [2_063_700, 2_115_293, 2_168_175, 2_222_379, 2_277_939]
        for got, w in zip(self.r["noi_by_year"], want):
            self.assertAlmostEqual(got, w, delta=0.6)
        self.assertAlmostEqual(self.r["forward_noi_year_after_hold"], 2_334_887, delta=0.6)

    def test_exit_and_proceeds(self):
        self.assertAlmostEqual(self.r["exit_value"], 34_590_920, delta=1)
        self.assertAlmostEqual(self.r["disposition_costs"], 691_818, delta=1)
        self.assertAlmostEqual(self.r["loan_balance_at_exit"], 20_778_730, delta=1)
        self.assertAlmostEqual(self.r["net_sale_proceeds"], 13_120_372, delta=1)

    def test_year_by_year_cash_flows(self):
        want = [495_056, 546_649, 599_531, 653_735, 709_295]
        for got, w in zip(self.r["cash_flow_after_capex_by_year"], want):
            self.assertAlmostEqual(got, w, delta=1)
        self.assertAlmostEqual(self.r["cash_flows"][-1], 13_829_667, delta=1)

    def test_returns_against_independent_method(self):
        # Rebuild the whole deal with Decimal, a loan schedule and a secant IRR.
        pay = schedule_payment(LOAN, 0.0575, 30)
        ads = pay * 12
        noi = [Decimal(NOI1) * Decimal("1.025") ** t for t in range(6)]
        bal = schedule_balance(LOAN, 0.0575, pay, 60)
        gross = noi[5] / Decimal("0.0675")
        net = gross * Decimal("0.98") - bal
        flows = [Decimal(-EQUITY)] + [noi[t] - ads for t in range(5)]
        flows[5] += net
        self.assertAlmostEqual(self.r["irr"], float(secant_irr(flows)), places=9)
        self.assertAlmostEqual(self.r["equity_multiple"], float(sum(flows[1:]) / EQUITY), places=9)
        # Published figures in the knowledge base.
        self.assertAlmostEqual(self.r["irr"], 0.1192, places=4)
        self.assertAlmostEqual(self.r["equity_multiple"], 1.680, places=3)
        self.assertAlmostEqual(self.r["min_dscr"], 1.316, places=3)
        self.assertAlmostEqual(self.r["cash_on_cash_by_year"][0], 0.0516, places=4)
        self.assertAlmostEqual(self.r["cash_on_cash_by_year"][4], 0.0739, places=4)

    def test_the_old_figures_were_wrong(self):
        # The earlier text stated 12.8% and 1.72x. Its own cash flows give 11.82% and 1.673x.
        old = [-9_600_000, 494_868, 546_461, 599_343, 653_547, 13_765_547]
        self.assertAlmostEqual(c.irr(old), 0.1182, places=4)
        self.assertAlmostEqual(c.equity_multiple(old), 1.673, places=3)
        self.assertNotAlmostEqual(self.r["irr"], 0.128, places=2)

    def test_trailing_basis_is_lower_and_labelled(self):
        deal = parkview()
        deal["exit"]["noi_basis"] = "trailing"
        t = c.run_deal(deal)
        self.assertEqual(t["exit_noi_basis"], "trailing")
        self.assertAlmostEqual(t["exit_value"], 33_747_239, delta=1)
        self.assertAlmostEqual(t["irr"], 0.1068, places=4)
        self.assertLess(t["irr"], self.r["irr"])

    def test_closing_costs_raise_equity_and_lower_returns(self):
        deal = parkview()
        deal["closing_costs"] = 640_000
        r = c.run_deal(deal)
        self.assertEqual(r["total_equity_at_closing"], 10_240_000)
        self.assertAlmostEqual(r["irr"], 0.1034, places=4)
        self.assertAlmostEqual(r["cash_on_cash_by_year"][0], 495_056 / 10_240_000, places=5)

    def test_interest_only_deal(self):
        deal = parkview()
        deal["loan"]["io_years"] = 7  # longer than the hold: no paydown
        r = c.run_deal(deal)
        self.assertAlmostEqual(r["debt_service_by_year"][0], 1_288_000, places=4)
        self.assertEqual(r["loan_balance_at_exit"], LOAN)
        self.assertAlmostEqual(r["net_sale_proceeds"], 11_499_102, delta=1)


class CapitalTreatmentTests(unittest.TestCase):
    """Each capital dollar is counted once: reserves in OpEx, closing capital in equity, later capital in cash flow."""

    def test_capital_funded_at_closing_goes_to_equity_only(self):
        deal = parkview()
        deal["upfront_capex"] = 2_250_000
        r = c.run_deal(deal)
        self.assertEqual(r["total_equity_at_closing"], 11_850_000)
        self.assertEqual(r["capex_by_year"], [0.0] * 5)
        self.assertAlmostEqual(r["cash_flow_after_capex_by_year"][0], 495_056, delta=1)

    def test_scheduled_capex_reduces_that_years_cash_flow_only(self):
        deal = parkview()
        deal["capex"] = [0, 0, 300_000, 0, 0]
        r = c.run_deal(deal)
        base = c.run_deal(parkview())
        self.assertAlmostEqual(r["cash_flow_after_capex_by_year"][2], base["cash_flow_after_capex_by_year"][2] - 300_000, places=6)
        self.assertEqual(r["total_equity_at_closing"], EQUITY)
        self.assertLess(r["irr"], base["irr"])
        # NOI, DSCR and exit value are untouched by capex.
        self.assertEqual(r["noi_by_year"], base["noi_by_year"])
        self.assertEqual(r["exit_value"], base["exit_value"])

    def test_capital_call_counts_as_equity_contributed(self):
        deal = parkview()
        deal["capex"] = [0, 0, 1_000_000, 0, 0]  # larger than Year 3 cash flow: a capital call
        r = c.run_deal(deal)
        year3 = r["cash_flow_after_capex_by_year"][2]
        self.assertLess(year3, 0)
        distributed = sum(cf for cf in r["cash_flows"] if cf > 0)
        contributed = EQUITY - year3
        self.assertAlmostEqual(r["equity_multiple"], distributed / contributed, places=9)


class ScenarioGridTests(unittest.TestCase):
    def deal(self):
        d = parkview()
        d["operations"] = {
            "year1_egi": 3_751_200, "year1_opex": 1_687_500, "rent_growth": 0.03, "expense_growth": 0.03}
        return d

    def test_grid_shape(self):
        g = c.scenario_grid(self.deal())
        ids = [s["id"] for s in g["scenarios"]]
        self.assertEqual(g["scenario_count"], 27)
        self.assertEqual(len(set(ids)), 27)
        self.assertIn("S-BASE-BASE-BASE", ids)
        self.assertIn("S-DOWN-UP-DOWN", ids)
        self.assertAlmostEqual(g["probability_total"], 1.0, places=12)
        self.assertAlmostEqual(
            [s for s in g["scenarios"] if s["id"] == "S-BASE-BASE-BASE"][0]["probability"], 0.125)
        self.assertAlmostEqual(
            [s for s in g["scenarios"] if s["id"] == "S-DOWN-DOWN-DOWN"][0]["probability"], 0.015625)

    def test_variables_are_rent_expense_exit_cap_not_vacancy(self):
        g = c.scenario_grid(self.deal())
        keys = set(g["scenarios"][0])
        self.assertTrue({"rent_growth", "expense_growth", "exit_cap"} <= keys)
        self.assertFalse(any("vacancy" in k for k in keys))
        rents = {s["rent_growth"] for s in g["scenarios"]}
        exps = {s["expense_growth"] for s in g["scenarios"]}
        caps = {round(s["exit_cap"], 6) for s in g["scenarios"]}
        self.assertEqual({round(x, 6) for x in rents}, {-0.02, 0.03, 0.05})
        self.assertEqual({round(x, 6) for x in exps}, {0.02, 0.03, 0.05})
        self.assertEqual(caps, {0.0725, 0.0675, 0.065})

    def test_base_scenario_equals_base_case(self):
        d = self.deal()
        g = c.scenario_grid(d)
        base = [s for s in g["scenarios"] if s["id"] == "S-BASE-BASE-BASE"][0]
        r = c.run_deal(d)
        self.assertAlmostEqual(base["irr"], r["irr"], places=12)
        self.assertAlmostEqual(base["equity_multiple"], r["equity_multiple"], places=12)
        self.assertAlmostEqual(base["exit_value"], r["exit_value"], places=6)
        self.assertAlmostEqual(base["forward_noi"], r["forward_noi_year_after_hold"], places=6)

    def test_monotonic_in_each_variable(self):
        g = c.scenario_grid(self.deal())
        # A scenario that never returns the equity has no IRR; rank it below every real IRR.
        idx = {s["id"]: dict(s, irr=-9.0 if s["irr"] is None else s["irr"]) for s in g["scenarios"]}
        for a in ("DOWN", "BASE", "UP"):
            for b in ("DOWN", "BASE", "UP"):
                self.assertLessEqual(idx["S-DOWN-%s-%s" % (a, b)]["irr"], idx["S-BASE-%s-%s" % (a, b)]["irr"])
                self.assertLessEqual(idx["S-BASE-%s-%s" % (a, b)]["irr"], idx["S-UP-%s-%s" % (a, b)]["irr"])
                self.assertLessEqual(idx["S-%s-DOWN-%s" % (a, b)]["irr"], idx["S-%s-BASE-%s" % (a, b)]["irr"])
                self.assertLessEqual(idx["S-%s-BASE-%s" % (a, b)]["irr"], idx["S-%s-UP-%s" % (a, b)]["irr"])
                self.assertLessEqual(idx["S-%s-%s-DOWN" % (a, b)]["irr"], idx["S-%s-%s-BASE" % (a, b)]["irr"])
                self.assertLessEqual(idx["S-%s-%s-BASE" % (a, b)]["irr"], idx["S-%s-%s-UP" % (a, b)]["irr"])

    def test_exit_value_uses_forward_year_in_every_scenario(self):
        g = c.scenario_grid(self.deal())
        for s in g["scenarios"]:
            self.assertAlmostEqual(s["exit_value"], s["forward_noi"] / s["exit_cap"], places=6)
            egi6 = 3_751_200 * (1 + s["rent_growth"]) ** 5
            opex6 = 1_687_500 * (1 + s["expense_growth"]) ** 5
            self.assertAlmostEqual(s["forward_noi"], egi6 - opex6, places=4)

    def test_weighted_and_summary_values(self):
        g = c.scenario_grid(self.deal())
        defined = [s for s in g["scenarios"] if s["irr"] is not None]
        want = sum(s["irr"] * s["probability"] for s in defined) / sum(s["probability"] for s in defined)
        self.assertAlmostEqual(g["weighted_irr"], want, places=12)
        self.assertEqual(sorted(g["irr_undefined_scenarios"]),
                         sorted(s["id"] for s in g["scenarios"] if s["irr"] is None))
        self.assertAlmostEqual(g["irr_undefined_probability"],
                               sum(s["probability"] for s in g["scenarios"] if s["irr"] is None), places=12)
        irrs = {s["id"]: s["irr"] for s in defined}
        self.assertEqual(g["best_case"], max(irrs, key=irrs.get))
        self.assertEqual(g["best_case"], "S-UP-UP-UP")
        self.assertIn(g["worst_case"], {s["id"] for s in defined})
        sens = g["sensitivity"]
        for axis in ("rent", "expense", "exit_cap"):
            self.assertGreater(sens[axis]["spread"], 0)

    def test_stress_failures_flag_low_dscr(self):
        d = self.deal()
        g = c.scenario_grid(d)
        worst = [s for s in g["scenarios"] if s["id"] == "S-DOWN-DOWN-DOWN"][0]
        failing = {f["id"] for f in g["stress_failures"]}
        self.assertEqual("S-DOWN-DOWN-DOWN" in failing, worst["min_dscr"] < 1.0 or worst["min_cash_on_cash"] < 0
                         or worst["irr"] < 0 or worst["equity_multiple"] < 1.0)
        self.assertEqual(g["stress_failure_scenarios"], len(failing))

    def test_one_scenario_by_hand(self):
        # S-UP-DOWN-DOWN: rent +5%, expense +5%, exit cap +50 bps (UP rent, DOWN expense, DOWN exit).
        g = c.scenario_grid(self.deal())
        s = [x for x in g["scenarios"] if x["id"] == "S-UP-DOWN-DOWN"][0]
        pay = schedule_payment(LOAN, 0.0575, 30)
        ads = pay * 12
        egi = [Decimal(3_751_200) * Decimal("1.05") ** t for t in range(6)]
        opex = [Decimal(1_687_500) * Decimal("1.05") ** t for t in range(6)]
        noi = [e - o for e, o in zip(egi, opex)]
        bal = schedule_balance(LOAN, 0.0575, pay, 60)
        net = noi[5] / Decimal("0.0725") * Decimal("0.98") - bal
        flows = [Decimal(-EQUITY)] + [noi[t] - ads for t in range(5)]
        flows[5] += net
        self.assertAlmostEqual(s["irr"], float(secant_irr(flows)), places=9)
        self.assertAlmostEqual(s["equity_multiple"], float(sum(flows[1:]) / EQUITY), places=9)
        self.assertAlmostEqual(s["min_dscr"], float(min(noi[:5]) / ads), places=9)

    def test_sale_below_loan_is_floored_and_reported(self):
        deal = parkview()
        deal["exit"]["cap_rate"] = 0.20  # sale price far below the loan
        floored = c.run_deal(deal)
        self.assertEqual(floored["net_sale_proceeds"], 0.0)
        self.assertGreater(floored["sale_shortfall_vs_loan"], 0)
        deal["exit"]["allow_negative_proceeds"] = True
        recourse = c.run_deal(deal)
        self.assertLess(recourse["net_sale_proceeds"], 0)
        self.assertAlmostEqual(recourse["net_sale_proceeds"], -recourse["sale_shortfall_vs_loan"])

    def test_needs_egi_and_opex(self):
        with self.assertRaises(ValueError):
            c.scenario_grid(parkview())


class CommandLineTests(unittest.TestCase):
    def run_cli(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = c.main(list(argv))
        return code, out.getvalue()

    def test_payment_command(self):
        code, out = self.run_cli("payment", "--loan", "22400000", "--rate", "0.0575", "--amort-years", "30")
        self.assertEqual(code, 0)
        self.assertAlmostEqual(json.loads(out)["monthly_payment"], 130_720.32, places=2)

    def test_balance_and_ratio_commands(self):
        code, out = self.run_cli("balance", "--loan", "22400000", "--rate", "0.0575", "--months", "60")
        self.assertAlmostEqual(json.loads(out)["balance"], 20_778_729.85, places=2)
        code, out = self.run_cli("dscr", "--noi", "2063700", "--debt-service", "1568643.84")
        self.assertAlmostEqual(json.loads(out)["dscr"], 1.3156, places=4)
        code, out = self.run_cli("irr", "--flows", "-100", "110")
        self.assertAlmostEqual(json.loads(out)["irr"], 0.10, places=10)

    def test_exit_command_defaults_to_forward(self):
        code, out = self.run_cli(
            "exit", "--noi", "100", "110", "121", "133.1", "146.41", "161.051", "--hold-years", "5", "--cap", "0.05")
        res = json.loads(out)
        self.assertEqual(res["basis"], "forward")
        self.assertAlmostEqual(res["exit_value"], 161.051 / 0.05, places=6)

    def test_example_then_deal_round_trip(self):
        code, out = self.run_cli("example")
        self.assertEqual(code, 0)
        deal = json.loads(out)
        path = os.path.join(os.environ.get("TMPDIR", "/tmp"), "cre_calc_test_deal.json")
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(deal, fh)
        try:
            code, out = self.run_cli("deal", path)
        finally:
            os.remove(path)
        self.assertEqual(code, 0)
        self.assertAlmostEqual(json.loads(out)["irr"], 0.1192, places=4)

    def test_grid_example_runs_27_scenarios(self):
        code, out = self.run_cli("example", "--grid")
        deal = json.loads(out)
        path = os.path.join(os.environ.get("TMPDIR", "/tmp"), "cre_calc_test_grid.json")
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(deal, fh)
        try:
            code, out = self.run_cli("scenarios", path)
        finally:
            os.remove(path)
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["scenario_count"], 27)

    def test_bad_rate_exits_nonzero(self):
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code, _ = self.run_cli("payment", "--loan", "1000000", "--rate", "5.75")
        self.assertEqual(code, 2)
        self.assertIn("decimal", err.getvalue())


class KnowledgeBaseConsistencyTests(unittest.TestCase):
    """The worked examples in the knowledge base must match what the calculator computes."""

    @classmethod
    def setUpClass(cls):
        path = os.path.join(REPO, "knowledge", "underwriting-calc.md")
        if not os.path.isfile(path):
            raise unittest.SkipTest("knowledge/underwriting-calc.md not present (running from a pack copy)")
        with open(path, encoding="utf-8") as fh:
            cls.doc = fh.read()

    def test_figures_appear_in_the_text(self):
        r = c.run_deal(parkview())
        want = [
            "%.2f%%" % (r["irr"] * 100),                            # 11.92%
            "%.3fx" % r["equity_multiple"],                         # 1.680x
            "$%s" % format(round(r["exit_value"]), ","),            # 34,590,920
            "$%s" % format(round(r["loan_balance_at_exit"]), ","),  # 20,778,730
            "$%s" % format(round(r["net_sale_proceeds"]), ","),     # 13,120,372
            "$%s" % format(round(r["debt_service_by_year"][0]), ","),
            "%.3fx" % r["min_dscr"],                                # 1.316x
        ]
        for text in want:
            self.assertIn(text, self.doc, text)

    def test_old_wrong_figures_are_gone(self):
        for stale in ("12.8%", "1.72x", "$20,830,000", "$1,568,832", "$34,578,000"):
            self.assertNotIn(stale, self.doc, stale)

    def test_operating_expense_table_sums_to_the_stated_total(self):
        lines = self.doc.split("\n")
        start = next(i for i, ln in enumerate(lines) if ln.startswith("| Expense Category"))
        total = 0
        for ln in lines[start + 2:]:
            if not ln.startswith("|"):
                break
            cells = [x.strip() for x in ln.strip("|").split("|")]
            if cells[0].startswith("**Total"):
                stated = int(cells[1].strip("*$").replace(",", ""))
                break
            total += int(cells[1].replace("$", "").replace(",", ""))
        self.assertEqual(total, stated)
        self.assertEqual(total, 1_687_500)


if __name__ == "__main__":
    unittest.main(verbosity=2)
