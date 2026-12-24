#!/usr/bin/env python3
"""Tests for lease_economics.py. Standard library only.

Expected values are worked by hand or by brute-force sums written in the test,
not by calling the module's own helpers.

Run: python3 -m unittest test_lease_economics -v   (from this folder)
"""

import contextlib
import io
import json
import unittest

import lease_economics as L


def base(**kw):
    p = {
        "name": "t", "rentable_sf": 10000, "term_months": 60, "structure": "nnn",
        "opex_psf": 0.0, "rent_psf": 24.0,
    }
    p.update(kw)
    return p


def annuity_due_bruteforce(months, annual):
    i = (1 + annual) ** (1 / 12) - 1
    return sum((1 + i) ** (-t) for t in range(months))


def landlord(p, rate=0.08):
    return L.analyse(p, rate, rate)["landlord_ner_net_of_opex"]


def tenant(p, rate=0.08):
    return L.analyse(p, rate, rate)["tenant_occupancy_cost"]


class StraightLine(unittest.TestCase):
    def test_flat_rent_with_ti(self):
        # (24 * 5 - 10) / 5 = 22.00
        r = landlord(base(ti_psf=10.0))
        self.assertAlmostEqual(r["straight_line_psf_yr"], 22.0, places=9)

    def test_free_rent_inside_term(self):
        # 24 * 57 / 12 = 114 over 5 years = 22.80
        r = landlord(base(free_rent_months=3, free_rent_position="inside"))
        self.assertAlmostEqual(r["straight_line_psf_yr"], 22.8, places=9)

    def test_free_rent_outside_term(self):
        # 63 months from possession: 60 paid months = $120 PSF over 5.25 years
        r = landlord(base(free_rent_months=3, free_rent_position="outside"))
        self.assertAlmostEqual(r["straight_line_psf_yr"], 120.0 / 5.25, places=9)

    def test_outside_equals_inside_on_the_same_possession_period(self):
        inside = base(term_months=63, free_rent_months=3, free_rent_position="inside")
        outside = base(term_months=60, free_rent_months=3, free_rent_position="outside")
        a, b = landlord(inside), landlord(outside)
        self.assertAlmostEqual(a["straight_line_psf_yr"], b["straight_line_psf_yr"], places=9)
        self.assertAlmostEqual(a["discounted_psf_yr"], b["discounted_psf_yr"], places=9)

    def test_percentage_escalation(self):
        # 36 months at 20, 20.6, 21.218: average 20.606
        r = landlord(base(term_months=36, rent_psf=20.0, annual_escalation_pct=0.03))
        self.assertAlmostEqual(r["straight_line_psf_yr"], (20 + 20.6 + 21.218) / 3, places=9)

    def test_dollar_escalation(self):
        r = landlord(base(term_months=36, rent_psf=20.0, annual_escalation_psf=1.0))
        self.assertAlmostEqual(r["straight_line_psf_yr"], 21.0, places=9)

    def test_explicit_schedule(self):
        r = landlord(base(term_months=24, rent_schedule_psf=[30.0, 33.0]))
        self.assertAlmostEqual(r["straight_line_psf_yr"], 31.5, places=9)

    def test_commission_percent_of_aggregate_rent(self):
        # aggregate rent = 24 * 5 * 10,000 = 1.2m; 5 percent = 60,000 = $6 PSF; /5 years = 1.20 per year
        r = L.analyse(base(commission_pct=0.05), 0.08, 0.08)
        self.assertAlmostEqual(r["commission_total_dollars"], 60000.0, places=6)
        self.assertAlmostEqual(r["landlord_ner_net_of_opex"]["straight_line_psf_yr"], 24.0 - 1.2, places=9)

    def test_commission_on_rent_after_free_rent(self):
        r = L.analyse(base(commission_pct=0.05, free_rent_months=6), 0.08, 0.08)
        self.assertAlmostEqual(r["commission_total_dollars"], 0.05 * 24.0 * (54 / 12) * 10000, places=6)

    def test_flat_commission_psf(self):
        r = L.analyse(base(commission_psf=3.0), 0.08, 0.08)
        self.assertAlmostEqual(r["commission_total_dollars"], 30000.0, places=6)

    def test_amortized_ti_is_neutral_undiscounted_at_zero_rate(self):
        plain = landlord(base())
        amort = landlord(base(amortized_ti_psf=20.0, amortized_ti_rate=0.0))
        self.assertAlmostEqual(plain["straight_line_psf_yr"], amort["straight_line_psf_yr"], places=9)
        # Discounted, the landlord is worse off: it funds the cost on day one and is repaid later.
        self.assertLess(amort["discounted_psf_yr"], plain["discounted_psf_yr"])


class Discounted(unittest.TestCase):
    def test_flat_lease_no_concessions_equals_face_rent_at_any_rate(self):
        for rate in (0.0, 0.03, 0.08, 0.15):
            r = landlord(base(rent_psf=30.0), rate)
            self.assertAlmostEqual(r["discounted_psf_yr"], 30.0, places=9)

    def test_ti_at_signing_discounted_level(self):
        rate = 0.08
        n = 60
        af = annuity_due_bruteforce(n, rate)
        expected = 24.0 - 10.0 / af * 12.0 / 1.0 / 1.0 / 1.0  # TI PSF spread as level annual rent
        r = landlord(base(ti_psf=10.0), rate)
        self.assertAlmostEqual(r["discounted_psf_yr"], expected, places=9)

    def test_discounting_penalises_upfront_cost_more_than_straight_line(self):
        r = landlord(base(ti_psf=10.0))
        self.assertLess(r["discounted_psf_yr"], r["straight_line_psf_yr"])

    def test_zero_rate_equals_straight_line(self):
        p = base(ti_psf=12.0, free_rent_months=4, annual_escalation_pct=0.03, commission_pct=0.04)
        r = landlord(p, 0.0)
        self.assertAlmostEqual(r["discounted_psf_yr"], r["straight_line_psf_yr"], places=9)

    def test_present_value_matches_bruteforce(self):
        p = base(term_months=24, rent_psf=12.0)  # $1.00 PSF per month for 24 months
        rate = 0.10
        i = (1 + rate) ** (1 / 12) - 1
        expected_pv_psf = sum(1.0 / (1 + i) ** t for t in range(24))
        r = landlord(p, rate)
        self.assertAlmostEqual(r["present_value_dollars"] / 10000, expected_pv_psf, places=9)


class Structures(unittest.TestCase):
    def test_gross_and_nnn_normalise_to_the_same_landlord_net_and_tenant_cost(self):
        gross = base(structure="gross", rent_psf=40.0, opex_psf=15.0)
        nnn = base(structure="nnn", rent_psf=25.0, opex_psf=15.0)
        self.assertAlmostEqual(landlord(gross)["straight_line_psf_yr"], 25.0, places=9)
        self.assertAlmostEqual(landlord(nnn)["straight_line_psf_yr"], 25.0, places=9)
        self.assertAlmostEqual(tenant(gross)["straight_line_psf_yr"], 40.0, places=9)
        self.assertAlmostEqual(tenant(nnn)["straight_line_psf_yr"], 40.0, places=9)

    def test_gross_lease_erodes_with_expense_growth_nnn_does_not(self):
        g = base(structure="gross", term_months=36, rent_psf=40.0, opex_psf=15.0, opex_growth_pct=0.05)
        n = base(structure="nnn", term_months=36, rent_psf=25.0, opex_psf=15.0, opex_growth_pct=0.05)
        lg = landlord(g)["straight_line_psf_yr"]
        ln = landlord(n)["straight_line_psf_yr"]
        # Landlord on the gross lease bears expense growth: 15 * (0 + 0.05 + 0.1025) / 3
        self.assertAlmostEqual(ln - lg, 15.0 * (0.05 + 0.1025) / 3, places=9)

    def test_base_year_tenant_pays_increases_over_base(self):
        p = base(structure="base_year", term_months=36, rent_psf=30.0, opex_psf=12.0, opex_growth_pct=0.05)
        # tenant pays 0, 12 * 0.05, 12 * 0.1025 over the base in years 1 to 3
        expected = 30.0 + (0.0 + 12 * 0.05 + 12 * 0.1025) / 3
        self.assertAlmostEqual(tenant(p)["straight_line_psf_yr"], expected, places=9)

    def test_base_year_stop_above_actual_never_credits_the_tenant(self):
        p = base(structure="base_year", rent_psf=30.0, opex_psf=12.0, base_year_opex_psf=20.0)
        self.assertAlmostEqual(tenant(p)["straight_line_psf_yr"], 30.0, places=9)

    def test_free_rent_scope_base_only_vs_base_and_opex(self):
        a = base(rent_psf=20.0, opex_psf=10.0, free_rent_months=6, free_rent_scope="base")
        b = base(rent_psf=20.0, opex_psf=10.0, free_rent_months=6, free_rent_scope="base_and_opex")
        # Tenant cost: base-only abatement still pays opex in months 1 to 6
        diff = tenant(a)["total_dollars"] - tenant(b)["total_dollars"]
        self.assertAlmostEqual(diff, 10.0 * 10000 * 6 / 12, places=6)


class AreaAndLoad(unittest.TestCase):
    def test_load_factor_changes_total_cost_at_equal_rate_per_rsf(self):
        p = base(rentable_sf=None, usable_sf=10000, load_factor=1.15, rent_psf=40.0, term_months=12)
        r = L.analyse(p, 0.08, 0.08)
        self.assertAlmostEqual(r["rentable_sf"], 11500.0, places=6)
        self.assertAlmostEqual(r["tenant_occupancy_cost"]["total_dollars"], 460000.0, places=6)
        self.assertAlmostEqual(r["tenant_occupancy_cost_per_usf"]["straight_line_psf_yr"], 46.0, places=9)

    def test_lower_load_factor_wins_on_per_usable_cost(self):
        a = base(name="a", rentable_sf=None, usable_sf=10000, load_factor=1.20, rent_psf=40.0)
        b = base(name="b", rentable_sf=None, usable_sf=10000, load_factor=1.10, rent_psf=42.0)
        out = L.compare([a, b], 0.08, 0.08)
        # 40 * 1.20 = 48.00 per usable; 42 * 1.10 = 46.20 per usable
        self.assertEqual(out["tenant_ranking_basis"], "per usable SF")
        self.assertEqual(out["rankings"]["tenant_straight_line"]["b"], 1)


class Comparison(unittest.TestCase):
    def test_counter_example_straight_line_and_discounted_rankings_differ(self):
        out = L.compare(L.EXAMPLES["counter"], 0.08, 0.08)
        a = "A: higher rent, heavy concessions"
        b = "B: lower rent, light concessions"
        self.assertEqual(out["rankings"]["landlord_straight_line"][a], 1)
        self.assertEqual(out["rankings"]["landlord_discounted"][b], 1)
        self.assertTrue(out["ranking_flips"])

    def test_counter_example_hand_check_of_straight_line_ner(self):
        # A: 10 years at 46 with 3 percent steps, 10 months free, TI 85, commission 5 percent of rent paid.
        out = L.compare(L.EXAMPLES["counter"], 0.08, 0.08)
        a = out["results"][0]
        rents = [46.0 * 1.03 ** k for k in range(10)]
        free_value = 46.0 * 10 / 12
        paid = sum(rents) - free_value
        expected = (paid - 85.0 - 0.05 * paid) / 10.0
        self.assertAlmostEqual(a["landlord_ner_net_of_opex"]["straight_line_psf_yr"], expected, places=9)

    def test_counter_example_discounted_ranking_crosses_near_one_percent(self):
        a = "A: higher rent, heavy concessions"
        b = "B: lower rent, light concessions"
        # At 0 percent the discounted result equals straight-line, so A leads. B leads from about 1.1 percent up.
        for rate in (0.0, 0.01):
            self.assertEqual(L.compare(L.EXAMPLES["counter"], rate, rate)["rankings"]["landlord_discounted"][a], 1, rate)
        for rate in (0.02, 0.03, 0.05, 0.08, 0.10, 0.12):
            self.assertEqual(L.compare(L.EXAMPLES["counter"], rate, rate)["rankings"]["landlord_discounted"][b], 1, rate)

    def test_different_areas_skip_landlord_ranking(self):
        out = L.compare(L.EXAMPLES["buildings"], 0.08, 0.08)
        self.assertNotIn("landlord_straight_line", out["rankings"])
        self.assertTrue(out["comparison_notes"])

    def test_buildings_example_same_first_year_cost_per_rsf(self):
        t1, b2 = L.EXAMPLES["buildings"]
        self.assertEqual(t1["rent_psf"], b2["rent_psf"] + b2["opex_psf"])

    def test_sensitivity_returns_one_row_per_rate(self):
        rows = L.sensitivity(L.EXAMPLES["counter"], [0.05, 0.08], "landlord")
        self.assertEqual([r["rate"] for r in rows], [0.05, 0.08])

    def test_compare_requires_unique_names_and_two_proposals(self):
        with self.assertRaises(L.InputError):
            L.compare([base()], 0.08, 0.08)
        with self.assertRaises(L.InputError):
            L.compare([base(), base()], 0.08, 0.08)


class Anchors(unittest.TestCase):
    def test_escalation_anchor_rent_commencement_delays_the_first_step(self):
        # 6 free months, 18 paid months. Anchored to rent commencement the first step lands at paid month 13 (month 19).
        poss = base(term_months=18, free_rent_months=6, free_rent_position="outside",
                    rent_psf=24.0, annual_escalation_pct=0.10, escalation_anchor="possession")
        rc = dict(poss, escalation_anchor="rent_commencement")
        total_poss = L.analyse(poss, 0.0, 0.0)["landlord_ner_net_of_opex"]["total_dollars"]
        total_rc = L.analyse(rc, 0.0, 0.0)["landlord_ner_net_of_opex"]["total_dollars"]
        # Possession anchor: months 7-12 at 24 (year 1), months 13-24 at 26.4. Paid months 7-12 = 6 mo, 13-24 = 12 mo.
        self.assertAlmostEqual(total_poss, 10000 * (24.0 * 6 / 12 + 26.4 * 12 / 12), places=6)
        # Rent-commencement anchor: paid months 1-12 at 24, 13-18 at 26.4.
        self.assertAlmostEqual(total_rc, 10000 * (24.0 + 26.4 * 6 / 12), places=6)
        self.assertLess(total_rc, total_poss)


class Validation(unittest.TestCase):
    def test_rates_are_required(self):
        with self.assertRaises(L.InputError):
            L.analyse(base(), None, 0.08)

    def test_missing_area(self):
        p = base()
        del p["rentable_sf"]
        with self.assertRaises(L.InputError):
            L.analyse(p, 0.08, 0.08)

    def test_free_rent_longer_than_term_inside(self):
        with self.assertRaises(L.InputError):
            L.analyse(base(free_rent_months=60), 0.08, 0.08)

    def test_bad_structure(self):
        with self.assertRaises(L.InputError):
            L.analyse(base(structure="triple"), 0.08, 0.08)

    def test_both_escalation_types_rejected(self):
        with self.assertRaises(L.InputError):
            L.analyse(base(annual_escalation_pct=0.03, annual_escalation_psf=1.0), 0.08, 0.08)

    def test_usable_cannot_exceed_rentable(self):
        with self.assertRaises(L.InputError):
            L.analyse(base(usable_sf=12000), 0.08, 0.08)

    def test_no_commission_is_flagged(self):
        r = L.analyse(base(), 0.08, 0.08)
        self.assertTrue(any("commission" in n.lower() for n in r["notes"]))
        r2 = L.analyse(base(commission_pct=0.04), 0.08, 0.08)
        self.assertFalse(any("No commission" in n for n in r2["notes"]))

    def test_ti_without_fitout_cost_is_flagged(self):
        r = L.analyse(base(ti_psf=40.0), 0.08, 0.08)
        self.assertTrue(any("fit-out" in n for n in r["notes"]))

    def test_input_is_not_mutated(self):
        p = base(ti_psf=10.0)
        before = json.dumps(p, sort_keys=True)
        L.analyse(p, 0.08, 0.08)
        self.assertEqual(before, json.dumps(p, sort_keys=True))


class Cli(unittest.TestCase):
    def run_cli(self, argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = L.main(argv)
            except SystemExit as exc:  # argparse errors
                code = exc.code
        return code, out.getvalue(), err.getvalue()

    def test_example_runs(self):
        for which in ("counter", "buildings"):
            code, out, _ = self.run_cli(["example", which])
            self.assertEqual(code, 0)
            self.assertIn("LANDLORD VIEW", out)

    def test_example_json_parses(self):
        code, out, _ = self.run_cli(["example", "counter", "--json"])
        self.assertEqual(code, 0)
        self.assertIn("results", json.loads(out))

    def test_compare_requires_rates(self):
        code, _, _ = self.run_cli(["compare", "x.json"])
        self.assertNotEqual(code, 0)

    def test_compare_reads_file(self):
        import os
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "p.json")
            with open(path, "w") as fh:
                json.dump({"proposals": L.EXAMPLES["counter"]}, fh)
            code, out, _ = self.run_cli(["compare", path, "--landlord-rate", "0.08", "--tenant-rate", "0.08"])
        self.assertEqual(code, 0)
        self.assertIn("RANKING FLIP", out)

    def test_bad_file_gives_error_code(self):
        code, _, err = self.run_cli(["compare", "/nonexistent/file.json", "--landlord-rate", "0.08", "--tenant-rate", "0.08"])
        self.assertEqual(code, 1)
        self.assertIn("error", err)


if __name__ == "__main__":
    unittest.main()
