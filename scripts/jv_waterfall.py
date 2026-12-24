#!/usr/bin/env python3
"""Reference JV / LP distribution waterfall calculator (standard library only).

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Apache-2.0.

Educational tool. It is not fund accounting, not tax advice and not legal advice.
The governing document (JV agreement, operating agreement or LPA) controls every
definition. Use this to understand and check an agreement's economics, then
reconcile to the administrator's numbers.

Conventions (every one is a choice an agreement may make differently):
  * Dates are real calendar dates. Time is actual days / 365, the same
    convention as Excel XIRR. Hurdle rates are effective annual rates.
  * A hurdle measured as an IRR is tracked with an account that grows at the
    hurdle rate, receives each contribution, and is reduced by each
    distribution to the investor class. The hurdle is cleared when the account
    reaches zero. A negative balance (over-distribution) keeps earning the rate.
  * A compounding preferred return is that same IRR account, so return of
    capital and pref are cleared together (order does not matter).
  * A simple preferred return accrues on unreturned capital only, never on
    unpaid pref. It is paid pref first or capital first, as chosen.
  * An equity-multiple hurdle is cleared when cumulative investor
    distributions reach multiple x cumulative investor contributions.
  * Catch-up: after the pref band, the GP receives `share` of each dollar until
    cumulative promote equals `target_promote` x cumulative profit distributed
    to the investor class and the GP. Profit = cumulative distributions less
    cumulative contributions. Requires share > target_promote.
  * GP co-invest is pari passu with the LP on capital: it is funded in a fixed
    percentage of every contribution and receives the same share of every
    distribution that an LP dollar would receive before promote. By default it
    does not bear promote (`coinvest_bears_promote` false): the waterfall runs
    on LP capital only and the co-invest share is paid straight through.
  * Same-day events: contributions are processed before distributions, even
    when they are separate entries in the input.
  * LP multiple = total LP distributions / total LP contributions. A call and a
    distribution on the same date are never netted against each other.
  * Fees paid to the sponsor outside the waterfall come off gross cash before
    distributable cash is calculated, and are reported on their own line.
  * Clawback at the end (`clawback_due`): if the LP class has not reached its
    pref hurdle on the as-of date, the GP returns the lesser of promote
    received and the shortfall. Real clawbacks differ (caps, tax, guarantees,
    timing). Treat this as a screening number.

CLI:  python3 scripts/jv_waterfall.py deal.json
      python3 scripts/jv_waterfall.py --example
"""
import argparse
import json
import sys
from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Dict, List, Optional

TOL = 1e-6
INF = float("inf")


# ----------------------------------------------------------------- inputs
@dataclass
class Hurdle:
    irr: Optional[float] = None
    multiple: Optional[float] = None
    logic: str = "irr"  # irr | multiple | both | either


@dataclass
class Pref:
    rate: float = 0.08
    compounding: bool = True
    multiple: Optional[float] = None
    logic: str = "irr"
    simple_pay_order: str = "pref_first"  # or capital_first


@dataclass
class Tier:
    promote: float
    hurdle: Optional[Hurdle] = None  # None means residual tier (last)


@dataclass
class CatchUp:
    share: float = 1.0
    target_promote: Optional[float] = None


@dataclass
class Event:
    when: date
    contribution: float = 0.0
    gross_cash: float = 0.0
    fees_outside: float = 0.0


@dataclass
class Deal:
    pref: Pref
    tiers: List[Tier]
    events: List[Event]
    catch_up: Optional[CatchUp] = None
    gp_coinvest_pct: float = 0.0
    coinvest_bears_promote: bool = False
    name: str = "deal"


def _d(s):
    if isinstance(s, date):
        return s
    return datetime.strptime(s, "%Y-%m-%d").date()


def deal_from_dict(d: Dict) -> Deal:
    p = d.get("pref", {})
    if p.get("multiple") is not None and p.get("logic") is None:
        raise ValueError("pref has a multiple: set logic to irr, multiple, both or either")
    pref = Pref(
        rate=p.get("rate", 0.08),
        compounding=p.get("compounding", True),
        multiple=p.get("multiple"),
        logic=p.get("logic", "irr"),
        simple_pay_order=p.get("simple_pay_order", "pref_first"),
    )
    tiers = []
    for t in d.get("tiers", []):
        h = None
        if t.get("hurdle_irr") is not None or t.get("hurdle_multiple") is not None:
            logic = t.get("logic")
            if logic is None:
                if t.get("hurdle_irr") is not None and t.get("hurdle_multiple") is not None:
                    raise ValueError("tier has an IRR and a multiple hurdle: "
                                     "set logic to both or either")
                logic = "multiple" if t.get("hurdle_irr") is None else "irr"
            h = Hurdle(t.get("hurdle_irr"), t.get("hurdle_multiple"), logic)
        tiers.append(Tier(t["promote"], h))
    cu = d.get("catch_up")
    catch = CatchUp(cu.get("share", 1.0), cu.get("target_promote")) if cu else None
    events = [
        Event(_d(e["date"]), e.get("contribution", 0.0), e.get("gross_cash", 0.0),
              e.get("fees_outside", 0.0))
        for e in d["events"]
    ]
    return Deal(pref, tiers, events, catch, d.get("gp_coinvest_pct", 0.0),
                d.get("coinvest_bears_promote", False), d.get("name", "deal"))


def validate(deal: Deal) -> None:
    if not 0 <= deal.gp_coinvest_pct < 1:
        raise ValueError("gp_coinvest_pct must be in [0, 1)")
    if not deal.events:
        raise ValueError("no events")
    for e in deal.events:
        if e.contribution < 0 or e.gross_cash < 0 or e.fees_outside < 0:
            raise ValueError("amounts must be non-negative; use separate events")
        if e.fees_outside > e.gross_cash + TOL:
            raise ValueError("fees_outside exceed gross_cash on %s" % e.when)
    for i, t in enumerate(deal.tiers):
        if not 0 <= t.promote <= 1:
            raise ValueError("promote must be in [0, 1]")
        if t.hurdle is None and i != len(deal.tiers) - 1:
            raise ValueError("only the last tier may omit a hurdle")
    if deal.tiers and deal.tiers[-1].hurdle is not None:
        raise ValueError("last tier must be the residual (no hurdle)")
    if deal.catch_up:
        target = _catch_target(deal)
        if target is None:
            raise ValueError("catch_up needs target_promote or a first tier promote")
        if deal.catch_up.share <= target:
            raise ValueError("catch-up share must exceed the target promote")


def _catch_target(deal: Deal) -> Optional[float]:
    if deal.catch_up and deal.catch_up.target_promote is not None:
        return deal.catch_up.target_promote
    return deal.tiers[0].promote if deal.tiers else None


# --------------------------------------------------------------- engine
class _Class:
    """Investor-class hurdle accounts (the capital the promote is measured on)."""

    def __init__(self, deal: Deal):
        self.deal = deal
        self.contrib = 0.0
        self.dist = 0.0  # cumulative distributions to the investor class
        self.promote = 0.0  # cumulative GP promote taken from the class
        self.rates = []  # IRR accounts: one per band that uses an IRR
        self.bal = []
        self.unreturned = 0.0  # simple pref capital
        self.accr_pref = 0.0  # simple pref accrued
        self.band_irr_idx = {}  # band index -> account index
        self._add_irr(0, deal.pref.rate if deal.pref.compounding else None)
        for i, t in enumerate(deal.tiers, start=1):
            if t.hurdle and t.hurdle.irr is not None:
                self._add_irr(i, t.hurdle.irr)

    def _add_irr(self, band, rate):
        if rate is None:
            return
        self.band_irr_idx[band] = len(self.rates)
        self.rates.append(rate)
        self.bal.append(0.0)

    def accrue(self, years: float):
        for k, r in enumerate(self.rates):
            self.bal[k] *= (1.0 + r) ** years
        if not self.deal.pref.compounding:
            self.accr_pref += self.unreturned * self.deal.pref.rate * years

    def contribute(self, amt: float):
        self.contrib += amt
        self.unreturned += amt
        for k in range(len(self.bal)):
            self.bal[k] += amt

    def pay_investors(self, amt: float):
        self.dist += amt
        for k in range(len(self.bal)):
            self.bal[k] -= amt
        if not self.deal.pref.compounding:
            order = self.deal.pref.simple_pay_order
            left = amt
            if order == "pref_first":
                p = min(left, self.accr_pref)
                self.accr_pref -= p
                left -= p
                self.unreturned -= min(left, self.unreturned)
            else:
                c = min(left, self.unreturned)
                self.unreturned -= c
                left -= c
                self.accr_pref -= min(left, self.accr_pref)

    def required(self, band: int) -> float:
        """Investor distributions still needed to clear this band's hurdle."""
        deal = self.deal
        if band == 0:
            pref = deal.pref
            irr_req = (max(0.0, self.bal[self.band_irr_idx[0]]) if pref.compounding
                       else max(0.0, self.unreturned + self.accr_pref))
            mult_req = None if pref.multiple is None else max(
                0.0, pref.multiple * self.contrib - self.dist)
            return _combine(irr_req, mult_req, pref.logic)
        h = deal.tiers[band - 1].hurdle
        irr_req = None
        if h.irr is not None:
            irr_req = max(0.0, self.bal[self.band_irr_idx[band]])
        mult_req = None
        if h.multiple is not None:
            mult_req = max(0.0, h.multiple * self.contrib - self.dist)
        return _combine(irr_req, mult_req, h.logic)


def _combine(irr_req, mult_req, logic):
    if irr_req is None and mult_req is None:
        raise ValueError("hurdle has neither irr nor multiple")
    if irr_req is None:
        return mult_req
    if mult_req is None:
        return irr_req
    if logic == "multiple":
        return mult_req
    if logic == "irr":
        return irr_req
    if logic == "both":
        return max(irr_req, mult_req)
    if logic == "either":
        return min(irr_req, mult_req)
    raise ValueError("unknown hurdle logic %r" % logic)


def run(deal: Deal) -> Dict:
    """Run the waterfall. Returns rows, totals and conservation checks."""
    validate(deal)
    # Same-day rule: every contribution is processed before any distribution.
    events = sorted(deal.events, key=lambda e: (e.when, 0 if e.contribution > 0 else 1))
    g = deal.gp_coinvest_pct
    class_share = 1.0 if deal.coinvest_bears_promote else 1.0 - g
    inv_gp_share = g if deal.coinvest_bears_promote else 0.0  # co-invest share of class payouts
    cls = _Class(deal)
    n_bands = 1 + (1 if deal.catch_up else 0) + len(deal.tiers)
    rows = []
    last = events[0].when
    totals = {"lp": 0.0, "gp_coinvest": 0.0, "gp_promote": 0.0, "fees": 0.0,
              "lp_contrib": 0.0, "gp_contrib": 0.0, "gross_cash": 0.0}
    for ev in events:
        years = (ev.when - last).days / 365.0
        cls.accrue(years)
        last = ev.when
        # contributions
        class_in = ev.contribution * class_share
        gp_in = ev.contribution * g
        lp_in = ev.contribution - gp_in
        cls.contribute(class_in)
        totals["lp_contrib"] += lp_in
        totals["gp_contrib"] += gp_in
        # distribution
        distributable = ev.gross_cash - ev.fees_outside
        straight_gp = distributable * (1.0 - class_share)  # co-invest paid outside the class
        rem = distributable * class_share
        bands = [0.0] * n_bands
        inv_total = promote_total = 0.0
        band_no = 0
        # band 0: pref and return of capital
        need = cls.required(0)
        pay = min(rem, need)
        bands[band_no] = pay
        inv_total += pay
        cls.pay_investors(pay)
        rem -= pay
        band_no += 1
        # catch-up
        if deal.catch_up:
            c, p = deal.catch_up.share, _catch_target(deal)
            if cls.required(0) <= TOL and rem > 0:
                profit = max(0.0, cls.dist + cls.promote - cls.contrib)
                x = max(0.0, (p * profit - cls.promote) / (c - p))
                pay = min(rem, x)
                gp_cut = c * pay
                bands[band_no] = pay
                promote_total += gp_cut
                cls.promote += gp_cut
                inv_cut = pay - gp_cut
                inv_total += inv_cut
                cls.pay_investors(inv_cut)
                rem -= pay
            band_no += 1
        # promote tiers
        for i, t in enumerate(deal.tiers, start=1):
            if rem <= 0:
                band_no += 1
                continue
            if t.hurdle is None or t.promote >= 1.0:
                pay = rem
            else:
                need = cls.required(i)
                pay = min(rem, need / (1.0 - t.promote)) if need > 0 else 0.0
            gp_cut = t.promote * pay
            bands[band_no] = pay
            promote_total += gp_cut
            cls.promote += gp_cut
            inv_cut = pay - gp_cut
            inv_total += inv_cut
            cls.pay_investors(inv_cut)
            rem -= pay
            band_no += 1
        if not deal.tiers and rem > 0:
            inv_total += rem  # no promote tiers: leftover goes to investors
            cls.pay_investors(rem)
            bands[0] += rem
            rem = 0.0
        if rem > TOL:  # defensive: a hurdle-less structure leaves nothing here
            raise AssertionError("unallocated cash %.6f" % rem)
        lp_out = inv_total * (1.0 - inv_gp_share)
        gp_co_out = inv_total * inv_gp_share + straight_gp
        total_out = lp_out + gp_co_out + promote_total + ev.fees_outside
        if abs(total_out - ev.gross_cash) > TOL:
            raise AssertionError("cash not conserved on %s: %.6f vs %.6f"
                                 % (ev.when, total_out, ev.gross_cash))
        totals["lp"] += lp_out
        totals["gp_coinvest"] += gp_co_out
        totals["gp_promote"] += promote_total
        totals["fees"] += ev.fees_outside
        totals["gross_cash"] += ev.gross_cash
        rows.append({
            "date": ev.when.isoformat(), "contribution": ev.contribution,
            "gross_cash": ev.gross_cash, "fees_outside": ev.fees_outside,
            "to_lp": lp_out, "to_gp_coinvest": gp_co_out, "to_gp_promote": promote_total,
            "bands": bands, "pref_hurdle_remaining": cls.required(0),
        })
    shortfall = cls.required(0)
    clawback = min(cls.promote, shortfall)
    lp_flows = _flows(rows, "to_lp", deal, "lp")
    gp_flows = _flows(rows, "to_gp_coinvest", deal, "gp")
    return {
        "rows": rows, "totals": totals,
        "band_labels": _labels(deal),
        "pref_shortfall_at_end": shortfall,
        "clawback_due": clawback,
        "lp_irr": xirr(lp_flows),
        # distributions over paid-in capital, never netted within one date
        "lp_multiple": (totals["lp"] / totals["lp_contrib"]) if totals["lp_contrib"] else None,
        "gp_coinvest_irr": xirr(gp_flows) if g > 0 else None,
        "conserved": True,
    }


def _labels(deal: Deal) -> List[str]:
    out = ["pref and return of capital"]
    if deal.catch_up:
        out.append("GP catch-up")
    for i, t in enumerate(deal.tiers, start=1):
        out.append("tier %d (GP %.0f%%)" % (i, t.promote * 100))
    return out


def _flows(rows, key, deal, who):
    flows = []
    for r in rows:
        share = deal.gp_coinvest_pct if who == "gp" else 1.0 - deal.gp_coinvest_pct
        flows.append((_d(r["date"]), r[key] - r["contribution"] * share))
    return flows


def xirr(flows, lo=-0.99, hi=10.0) -> Optional[float]:
    """IRR on dated flows, actual/365 (Excel XIRR convention), bisection."""
    flows = [(d, a) for d, a in flows if abs(a) > 1e-12]
    if not flows or not any(a > 0 for _, a in flows) or not any(a < 0 for _, a in flows):
        return None
    d0 = min(d for d, _ in flows)

    def npv(r):
        return sum(a / (1.0 + r) ** ((d - d0).days / 365.0) for d, a in flows)

    flo, fhi = npv(lo), npv(hi)
    if flo * fhi > 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2.0
        fm = npv(mid)
        if flo * fm <= 0:
            hi = mid
        else:
            lo, flo = mid, fm
    return (lo + hi) / 2.0


# -------------------------------------------------------- portfolio tools
def run_portfolio(deals: List[Deal], mode: str = "deal_by_deal") -> Dict:
    """deal_by_deal: each deal runs alone. whole_fund: all events pooled in one waterfall.

    All deals must share the same terms (pref, tiers, catch-up, co-invest).
    """
    if mode == "deal_by_deal":
        results = [run(d) for d in deals]
        promote = sum(r["totals"]["gp_promote"] for r in results)
        return {"mode": mode, "gp_promote": promote, "results": results}
    if mode == "whole_fund":
        base = deals[0]
        pooled = Deal(base.pref, base.tiers, [e for d in deals for e in d.events],
                      base.catch_up, base.gp_coinvest_pct, base.coinvest_bears_promote,
                      "pooled")
        r = run(pooled)
        return {"mode": mode, "gp_promote": r["totals"]["gp_promote"], "results": [r]}
    raise ValueError("mode must be deal_by_deal or whole_fund")


def portfolio_clawback(deals: List[Deal]) -> float:
    """Promote paid deal-by-deal in excess of what a whole-fund waterfall would pay."""
    dbd = run_portfolio(deals, "deal_by_deal")["gp_promote"]
    wf = run_portfolio(deals, "whole_fund")["gp_promote"]
    return max(0.0, dbd - wf)


# -------------------------------------------------------------------- CLI
EXAMPLE = {
    "name": "example",
    "pref": {"rate": 0.08, "compounding": True},
    "tiers": [
        {"promote": 0.20, "hurdle_irr": 0.12},
        {"promote": 0.30},
    ],
    "gp_coinvest_pct": 0.0,
    "events": [
        {"date": "2025-03-01", "contribution": 1000000},
        {"date": "2027-03-01", "gross_cash": 2000000},
    ],
}


def _print(res: Dict) -> None:
    labels = res["band_labels"]
    print("%-12s %12s %12s %12s %12s %12s" %
          ("date", "contrib", "gross cash", "to LP", "GP co-inv", "GP promote"))
    for r in res["rows"]:
        print("%-12s %12.2f %12.2f %12.2f %12.2f %12.2f" %
              (r["date"], r["contribution"], r["gross_cash"], r["to_lp"],
               r["to_gp_coinvest"], r["to_gp_promote"]))
        if r["gross_cash"] > 0:
            for lab, amt in zip(labels, r["bands"]):
                print("    %-30s %12.2f" % (lab, amt))
            if r["fees_outside"]:
                print("    %-30s %12.2f" % ("fees outside waterfall", r["fees_outside"]))
    t = res["totals"]
    print("\nTotals: LP %.2f | GP co-invest %.2f | GP promote %.2f | fees %.2f | gross %.2f"
          % (t["lp"], t["gp_coinvest"], t["gp_promote"], t["fees"], t["gross_cash"]))
    li = res["lp_irr"]
    print("LP IRR (XIRR, act/365): %s | LP multiple: %s" %
          ("n/a" if li is None else "%.4f" % li,
           "n/a" if res["lp_multiple"] is None else "%.4f" % res["lp_multiple"]))
    print("Pref shortfall at end: %.2f | Clawback due (screen): %.2f" %
          (res["pref_shortfall_at_end"], res["clawback_due"]))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("path", nargs="?", help="deal JSON file")
    ap.add_argument("--example", action="store_true", help="run the built-in example")
    args = ap.parse_args(argv)
    if args.example:
        data = EXAMPLE
    elif args.path:
        with open(args.path) as fh:
            data = json.load(fh)
    else:
        ap.error("give a deal JSON file or --example")
    _print(run(deal_from_dict(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
