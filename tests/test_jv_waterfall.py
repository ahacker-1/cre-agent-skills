"""Tests for scripts/jv_waterfall.py. Run: python3 -m unittest discover -s tests -v

Every expected number below is a hand calculation (shown in the comment above
the case), not output copied from the calculator.
Dates are chosen so 2025-03-01 to 2026-03-01 is exactly 365 days and
2025-03-01 to 2027-03-01 is exactly 730 days, so (1+r)^years is exact.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import jv_waterfall as w  # noqa: E402

T0, T1, T2 = "2025-03-01", "2026-03-01", "2027-03-01"


def deal(events, pref=None, tiers=None, **kw):
    d = {"pref": pref or {"rate": 0.08}, "tiers": tiers if tiers is not None else
         [{"promote": 0.20}], "events": events}
    d.update(kw)
    return w.deal_from_dict(d)


def sale(amount, when=T2, contrib=1000000):
    return [{"date": T0, "contribution": contrib}, {"date": when, "gross_cash": amount}]


class Conservation(unittest.TestCase):
    def test_all_scenarios_conserve_cash(self):
        cases = [
            deal(sale(2000000), tiers=[{"promote": .2, "hurdle_irr": .12}, {"promote": .3}]),
            deal(sale(1100000)),
            deal(sale(1400000), catch_up={"share": 1.0}),
            deal(sale(1400000), catch_up={"share": 0.5}),
            deal(sale(2000000), gp_coinvest_pct=0.1),
            deal(sale(2000000), gp_coinvest_pct=0.1, coinvest_bears_promote=True),
            deal(sale(2000000), tiers=[{"promote": .2, "hurdle_multiple": 1.5}, {"promote": .3}]),
            deal([{"date": T0, "contribution": 1000000},
                  {"date": T1, "contribution": 200000, "gross_cash": 100000},
                  {"date": T2, "gross_cash": 2000000, "fees_outside": 50000}]),
        ]
        for c in cases:
            res = w.run(c)
            t = res["totals"]
            self.assertAlmostEqual(t["lp"] + t["gp_coinvest"] + t["gp_promote"] + t["fees"],
                                   t["gross_cash"], places=6)
            for r in res["rows"]:
                self.assertAlmostEqual(
                    r["to_lp"] + r["to_gp_coinvest"] + r["to_gp_promote"] + r["fees_outside"],
                    r["gross_cash"], places=6)


class Tiers(unittest.TestCase):
    def test_pref_then_two_irr_tiers(self):
        # Capital 1,000,000, 2 years. H8 = 1.08^2 x 1,000,000 = 1,166,400.
        # H12 = 1.12^2 x 1,000,000 = 1,254,400. Sale 2,000,000.
        # Band 1: 1,166,400 to LP. Band 2: LP needs 1,254,400-1,166,400 = 88,000
        #   at 80% -> 110,000 total; GP 22,000. Residual 2,000,000-1,276,400 = 723,600
        #   at 30% GP = 217,080; LP 506,520.
        # LP = 1,166,400+88,000+506,520 = 1,760,920. GP = 239,080.
        res = w.run(deal(sale(2000000),
                         tiers=[{"promote": .2, "hurdle_irr": .12}, {"promote": .3}]))
        self.assertAlmostEqual(res["totals"]["lp"], 1760920.0, places=4)
        self.assertAlmostEqual(res["totals"]["gp_promote"], 239080.0, places=4)
        self.assertAlmostEqual(res["rows"][-1]["bands"][0], 1166400.0, places=4)
        self.assertAlmostEqual(res["rows"][-1]["bands"][1], 110000.0, places=4)
        self.assertAlmostEqual(res["rows"][-1]["bands"][2], 723600.0, places=4)

    def test_single_tier_80_20_over_pref(self):
        # Sale 1,500,000: LP 1,166,400 first; residual 333,600 -> GP 66,720, LP 266,880.
        res = w.run(deal(sale(1500000)))
        self.assertAlmostEqual(res["totals"]["gp_promote"], 66720.0, places=4)
        self.assertAlmostEqual(res["totals"]["lp"], 1433280.0, places=4)

    def test_lp_irr_is_exactly_pref_when_nothing_above(self):
        res = w.run(deal(sale(1166400)))
        self.assertAlmostEqual(res["lp_irr"], 0.08, places=6)
        self.assertEqual(res["totals"]["gp_promote"], 0.0)

    def test_pref_never_cleared(self):
        # Sale 1,100,000 < 1,166,400: all to LP, no promote, shortfall 66,400, no clawback.
        res = w.run(deal(sale(1100000)))
        self.assertAlmostEqual(res["totals"]["lp"], 1100000.0, places=6)
        self.assertEqual(res["totals"]["gp_promote"], 0.0)
        self.assertAlmostEqual(res["pref_shortfall_at_end"], 66400.0, places=4)
        self.assertEqual(res["clawback_due"], 0.0)
        self.assertLess(res["lp_irr"], 0.08)


class CatchUp(unittest.TestCase):
    def test_full_catch_up(self):
        # Sale 1,400,000. Pref band 1,166,400 (profit 166,400). Catch-up X where GP = 20% of
        # (166,400+X) and GP = X: X = 0.2x166,400/0.8 = 41,600. Residual 192,000:
        # GP 38,400, LP 153,600. GP = 80,000 = 20% of 400,000 profit. LP = 1,320,000.
        res = w.run(deal(sale(1400000), catch_up={"share": 1.0}))
        self.assertAlmostEqual(res["totals"]["gp_promote"], 80000.0, places=4)
        self.assertAlmostEqual(res["totals"]["lp"], 1320000.0, places=4)

    def test_half_catch_up(self):
        # 50% catch-up: X = 0.2x166,400/(0.5-0.2) = 110,933.33; GP gets 55,466.67 of it,
        # LP the other 55,466.67. GP = 20% x (166,400+110,933.33) = 55,466.67 at that point.
        # Residual = 1,400,000-1,166,400-110,933.33 = 122,666.67; GP 24,533.33.
        # GP total 80,000 again (20% of 400,000 profit).
        res = w.run(deal(sale(1400000), catch_up={"share": 0.5}))
        self.assertAlmostEqual(res["rows"][-1]["bands"][1], 110933.3333, places=3)
        self.assertAlmostEqual(res["totals"]["gp_promote"], 80000.0, places=4)

    def test_catch_up_only_partly_filled(self):
        # Sale 1,200,000: pref band 1,166,400 leaves 33,600, less than the 41,600 the
        # catch-up needs, so the GP takes all 33,600 and nothing reaches the residual.
        res = w.run(deal(sale(1200000), catch_up={"share": 1.0}))
        self.assertAlmostEqual(res["totals"]["gp_promote"], 33600.0, places=4)

    def test_catch_up_share_must_exceed_target(self):
        with self.assertRaises(ValueError):
            w.run(deal(sale(1400000), catch_up={"share": 0.2}))


class Hurdles(unittest.TestCase):
    def test_equity_multiple_hurdle(self):
        # Tier 1 ends at 1.5x of 1,000,000 = 1,500,000 to LP. Sale 2,000,000.
        # Band 1: 1,166,400. Band 2: LP needs 333,600 at 80% -> 417,000; GP 83,400.
        # Residual 2,000,000-1,583,400 = 416,600 at 30%: GP 124,980, LP 291,620.
        res = w.run(deal(sale(2000000),
                         tiers=[{"promote": .2, "hurdle_multiple": 1.5}, {"promote": .3}]))
        self.assertAlmostEqual(res["totals"]["gp_promote"], 208380.0, places=4)
        self.assertAlmostEqual(res["totals"]["lp"], 1791620.0, places=4)

    def test_both_and_either_logic(self):
        # IRR 12% needs 1,254,400; 1.5x needs 1,500,000 (2-year hold).
        # both -> larger (1,500,000); either -> smaller (1,254,400).
        both = w.run(deal(sale(2000000), tiers=[
            {"promote": .2, "hurdle_irr": .12, "hurdle_multiple": 1.5, "logic": "both"},
            {"promote": .3}]))
        either = w.run(deal(sale(2000000), tiers=[
            {"promote": .2, "hurdle_irr": .12, "hurdle_multiple": 1.5, "logic": "either"},
            {"promote": .3}]))
        self.assertAlmostEqual(both["totals"]["gp_promote"], 208380.0, places=4)
        self.assertAlmostEqual(either["totals"]["gp_promote"], 239080.0, places=4)

    def test_irr_binds_on_long_hold_multiple_binds_on_short(self):
        # At 1 year, 12% IRR needs 1,120,000 but 1.5x needs 1,500,000: multiple is larger.
        # Under "both" the tier-1 band must carry the 1.5x. Tier 1 starts after the 8% pref
        # (1,080,000 at one year): LP needs 420,000 more at 80% -> 525,000 total, GP 105,000.
        res = w.run(deal(sale(2000000, when=T1), tiers=[
            {"promote": .2, "hurdle_irr": .12, "hurdle_multiple": 1.5, "logic": "both"},
            {"promote": .3}]))
        self.assertAlmostEqual(res["rows"][-1]["bands"][1], 525000.0, places=4)


class CoInvest(unittest.TestCase):
    def test_pari_passu_no_promote_on_coinvest(self):
        # GP funds 10%: LP 900,000, GP 100,000. Sale 2,000,000. GP co-invest takes 10% =
        # 200,000 straight. LP class gets 1,800,000 against 900,000 capital:
        # pref 900,000x1.1664 = 1,049,760; tier-1 need 900,000x1.2544-1,049,760 = 79,200
        # at 80% -> 99,000 (GP 19,800); residual 1,800,000-1,148,760 = 651,240 at 30% GP
        # 195,372. LP = 1,049,760+79,200+455,868 = 1,584,828; promote = 215,172.
        res = w.run(deal(sale(2000000), gp_coinvest_pct=0.1,
                         tiers=[{"promote": .2, "hurdle_irr": .12}, {"promote": .3}]))
        t = res["totals"]
        self.assertAlmostEqual(t["gp_coinvest"], 200000.0, places=4)
        self.assertAlmostEqual(t["lp"], 1584828.0, places=4)
        self.assertAlmostEqual(t["gp_promote"], 215172.0, places=4)
        self.assertAlmostEqual(t["lp_contrib"], 900000.0, places=6)
        self.assertAlmostEqual(t["gp_contrib"], 100000.0, places=6)
        # LP result equals 90% of the no-co-invest LP result.
        self.assertAlmostEqual(t["lp"], 0.9 * 1760920.0, places=3)

    def test_coinvest_bearing_promote(self):
        # All 1,000,000 of capital is in the class (LP 900,000, GP 100,000). Result matches
        # the no-co-invest case; investors get 1,760,920 split 90/10; GP promote 239,080.
        res = w.run(deal(sale(2000000), gp_coinvest_pct=0.1, coinvest_bears_promote=True,
                         tiers=[{"promote": .2, "hurdle_irr": .12}, {"promote": .3}]))
        t = res["totals"]
        self.assertAlmostEqual(t["lp"], 0.9 * 1760920.0, places=3)
        self.assertAlmostEqual(t["gp_coinvest"], 0.1 * 1760920.0, places=3)
        self.assertAlmostEqual(t["gp_promote"], 239080.0, places=3)


class MultiPeriod(unittest.TestCase):
    def test_capital_call_mid_hold(self):
        # t0: 1,000,000 in. t1 (1y): 200,000 capital call and 100,000 distribution.
        # t2 (2y): sale 2,000,000. Pref 8%, then 80/20.
        # Account: t1 = 1,080,000 + 200,000 - 100,000 = 1,180,000; t2 = 1,180,000 x 1.08
        # = 1,274,400. At t1 the 100,000 goes all to LP (below hurdle).
        # t2: band 1 = 1,274,400. Residual 725,600: GP 145,120, LP 580,480.
        # LP total = 100,000 + 1,274,400 + 580,480 = 1,954,880.
        res = w.run(deal([
            {"date": T0, "contribution": 1000000},
            {"date": T1, "contribution": 200000, "gross_cash": 100000},
            {"date": T2, "gross_cash": 2000000}]))
        self.assertAlmostEqual(res["rows"][1]["to_lp"], 100000.0, places=6)
        self.assertAlmostEqual(res["totals"]["gp_promote"], 145120.0, places=4)
        self.assertAlmostEqual(res["totals"]["lp"], 1954880.0, places=4)
        self.assertAlmostEqual(res["totals"]["lp_contrib"], 1200000.0, places=6)

    def test_promote_paid_early_then_capital_call_triggers_clawback(self):
        # t0 1,000,000 in. t1: 1,200,000 distribution. H8 = 1,080,000 -> LP; residual
        # 120,000 -> GP 24,000, LP 96,000. LP account = 1,080,000-1,176,000 = -96,000.
        # t2 (one year on): 500,000 capital call. Account = -96,000x1.08+500,000 = 396,320.
        # t3 (365 days later): account 396,320x1.08 = 428,025.60. Distribution 400,000 all
        # to LP (pref band). Shortfall 28,025.60. Clawback = min(promote 24,000, 28,025.60).
        res = w.run(deal([
            {"date": T0, "contribution": 1000000},
            {"date": T1, "gross_cash": 1200000},
            {"date": T2, "contribution": 500000},
            {"date": "2028-02-29", "gross_cash": 400000}]))
        self.assertAlmostEqual(res["totals"]["gp_promote"], 24000.0, places=4)
        self.assertAlmostEqual(res["pref_shortfall_at_end"], 28025.6, places=3)
        self.assertAlmostEqual(res["clawback_due"], 24000.0, places=4)

    def test_clawback_capped_by_shortfall(self):
        # Same as above but final distribution 410,000: shortfall 18,025.60 < promote 24,000.
        res = w.run(deal([
            {"date": T0, "contribution": 1000000},
            {"date": T1, "gross_cash": 1200000},
            {"date": T2, "contribution": 500000},
            {"date": "2028-02-29", "gross_cash": 410000}]))
        self.assertAlmostEqual(res["clawback_due"], 18025.6, places=3)


class SimplePref(unittest.TestCase):
    P = {"rate": 0.08, "compounding": False}

    def test_simple_pref_two_years(self):
        # Simple 8% for 2 years on 1,000,000 = 160,000. Band 1 = 1,160,000 (compound would
        # be 1,166,400). Sale 1,500,000: residual 340,000: GP 68,000, LP 272,000.
        res = w.run(deal(sale(1500000), pref=self.P))
        self.assertAlmostEqual(res["rows"][-1]["bands"][0], 1160000.0, places=4)
        self.assertAlmostEqual(res["totals"]["gp_promote"], 68000.0, places=4)

    def test_simple_pref_with_interim_distribution_pref_first(self):
        # t1: pref accrued 80,000; 100,000 paid pref first -> 80,000 pref + 20,000 capital.
        # Unreturned 980,000. t2: pref accrues 78,400 on 980,000. Need 1,058,400.
        # Sale 1,500,000: residual 441,600 -> GP 88,320.
        res = w.run(deal([{"date": T0, "contribution": 1000000},
                          {"date": T1, "gross_cash": 100000},
                          {"date": T2, "gross_cash": 1500000}], pref=self.P))
        self.assertAlmostEqual(res["rows"][-1]["bands"][0], 1058400.0, places=4)
        self.assertAlmostEqual(res["totals"]["gp_promote"], 88320.0, places=4)

    def test_simple_pref_does_not_compound_on_unpaid_pref(self):
        res = w.run(deal(sale(1160000), pref=self.P))
        self.assertAlmostEqual(res["pref_shortfall_at_end"], 0.0, places=6)
        self.assertEqual(res["totals"]["gp_promote"], 0.0)


class Fees(unittest.TestCase):
    def test_fees_outside_waterfall_are_reported_not_shared(self):
        # Gross 2,100,000 less 100,000 sponsor fee = 2,000,000 distributable.
        events = [{"date": T0, "contribution": 1000000},
                  {"date": T2, "gross_cash": 2100000, "fees_outside": 100000}]
        res = w.run(deal(events, tiers=[{"promote": .2, "hurdle_irr": .12}, {"promote": .3}]))
        self.assertAlmostEqual(res["totals"]["fees"], 100000.0, places=6)
        self.assertAlmostEqual(res["totals"]["lp"], 1760920.0, places=4)
        self.assertAlmostEqual(res["totals"]["gp_promote"], 239080.0, places=4)

    def test_fee_larger_than_cash_rejected(self):
        with self.assertRaises(ValueError):
            w.run(deal([{"date": T0, "contribution": 1}, {"date": T1, "gross_cash": 10,
                                                          "fees_outside": 11}]))


class WholeVsDealByDeal(unittest.TestCase):
    def test_clawback_from_deal_by_deal(self):
        # Deal A: 1,000,000 in, 1,500,000 out after 2y: promote 66,720 (see single tier case).
        # Deal B: 1,000,000 in, 600,000 out: no promote.
        # Whole fund: 2,000,000 in, 2,100,000 out. Pref hurdle 2,332,800 not reached: promote 0.
        # Deal-by-deal promote 66,720 exceeds whole-fund 0: clawback 66,720.
        a = deal(sale(1500000))
        b = deal(sale(600000))
        self.assertAlmostEqual(w.run_portfolio([a, b], "deal_by_deal")["gp_promote"],
                               66720.0, places=4)
        self.assertAlmostEqual(w.run_portfolio([a, b], "whole_fund")["gp_promote"], 0.0,
                               places=6)
        self.assertAlmostEqual(w.portfolio_clawback([a, b]), 66720.0, places=4)


class Conventions(unittest.TestCase):
    def test_lp_multiple_not_netted_on_same_date(self):
        # Mid-hold case: 1,200,000 paid in, 1,954,880 distributed in total.
        # Multiple = 1,954,880 / 1,200,000 = 1.629067 (not netted to 1.686).
        res = w.run(deal([
            {"date": T0, "contribution": 1000000},
            {"date": T1, "contribution": 200000, "gross_cash": 100000},
            {"date": T2, "gross_cash": 2000000}]))
        self.assertAlmostEqual(res["lp_multiple"], 1954880.0 / 1200000.0, places=6)

    def test_same_day_contribution_processed_before_distribution(self):
        # Distribution listed before a same-date call must give the same answer as the
        # call listed first, because the call raises the hurdle account first.
        base = [{"date": T0, "contribution": 1000000}]
        tail = [{"date": T2, "gross_cash": 1000000}]
        a = w.run(deal(base + [{"date": T1, "gross_cash": 1200000},
                               {"date": T1, "contribution": 500000}] + tail))
        b = w.run(deal(base + [{"date": T1, "contribution": 500000},
                               {"date": T1, "gross_cash": 1200000}] + tail))
        self.assertAlmostEqual(a["totals"]["gp_promote"], b["totals"]["gp_promote"], places=6)

    def test_ambiguous_hurdle_logic_rejected(self):
        with self.assertRaises(ValueError):
            w.deal_from_dict({"pref": {"rate": .08}, "events": sale(1),
                              "tiers": [{"promote": .2, "hurdle_irr": .12,
                                         "hurdle_multiple": 1.5}, {"promote": .3}]})
        with self.assertRaises(ValueError):
            w.deal_from_dict({"pref": {"rate": .08, "multiple": 1.2}, "events": sale(1),
                              "tiers": [{"promote": .2}]})


class Inputs(unittest.TestCase):
    def test_rejects_bad_inputs(self):
        with self.assertRaises(ValueError):
            w.run(deal(sale(1), gp_coinvest_pct=1.0))
        with self.assertRaises(ValueError):
            w.run(deal(sale(1), tiers=[{"promote": .2, "hurdle_irr": .12}]))  # no residual
        with self.assertRaises(ValueError):
            w.run(deal([]))

    def test_xirr_matches_closed_form(self):
        r = w.xirr([(w._d(T0), -1000000), (w._d(T2), 1210000)])
        self.assertAlmostEqual(r, 0.10, places=6)


if __name__ == "__main__":
    unittest.main()
