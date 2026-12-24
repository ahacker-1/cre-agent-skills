"""Offline tests. No network. Fixtures in tests/fixtures are trimmed copies of real responses saved
2026-12-24, except acs_sample_SYNTHETIC.json, which follows the documented ACS layout with invented
values (the Census Data API needs a key, which this repo does not hold).

Run:  python3 -m unittest discover -s plugins/aicn-cre-market-data/tests -v
"""
import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout
from unittest import mock

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(HERE, "..", "skills", "cre-market-data", "scripts")
sys.path.insert(0, os.path.join(SCRIPTS, "cre_data_lib"))

import cd_census  # noqa: E402
import cd_cli  # noqa: E402
import cd_common  # noqa: E402
import cd_fema  # noqa: E402
import cd_geo  # noqa: E402
import cd_hud  # noqa: E402
import cd_labor  # noqa: E402
import cd_rates  # noqa: E402
import cd_sec  # noqa: E402
from cd_common import FetchError, Response  # noqa: E402

FX = os.path.join(HERE, "fixtures")


def raw(name):
    with open(os.path.join(FX, name), "rb") as f:
        return f.read()


def resp(name, url="https://example.invalid/x"):
    return Response(200, raw(name), url, {}, "2026-12-24T00:00:00Z")


class CommonTests(unittest.TestCase):
    def test_allowlist_blocks_unknown_host(self):
        with self.assertRaises(FetchError) as c:
            cd_common.http_get("https://example.com/data")
        self.assertEqual(c.exception.kind, "host_blocked")

    def test_redact_url_removes_keys(self):
        u = cd_common.redact_url("https://api.census.gov/data?get=NAME&key=SECRET123&for=us:1")
        self.assertNotIn("SECRET123", u)
        self.assertIn("get=NAME", u)

    def test_null_figure_needs_reason(self):
        with self.assertRaises(ValueError):
            cd_common.fig(None, "s", "https://x", "g", "p")
        f = cd_common.null_fig("why", "s", "https://x", "g")
        self.assertIsNone(f["value"])
        self.assertEqual(f["reason"], "why")

    def test_zero_is_kept_as_zero(self):
        f = cd_common.fig(0, "s", "https://x", "g", "p")
        self.assertEqual(f["value"], 0)
        self.assertNotIn("reason", f)

    def test_to_number(self):
        self.assertIsNone(cd_common.to_number("."))
        self.assertIsNone(cd_common.to_number(""))
        self.assertEqual(cd_common.to_number("1,234"), 1234)
        self.assertEqual(cd_common.to_number("4.5"), 4.5)

    def test_ms_to_date_sentinel(self):
        self.assertEqual(cd_common.ms_to_date(1252627200000), "2009-09-11")
        self.assertIsNone(cd_common.ms_to_date(253392451200000))

    def test_error_message_never_holds_key(self):
        with mock.patch.dict(os.environ, {"CRE_DATA_RETRIES": "0", "CENSUS_API_KEY": "TOPSECRETKEY"}):
            with mock.patch.object(cd_common._OPENER, "open", side_effect=OSError("boom TOPSECRETKEY")):
                with self.assertRaises(FetchError) as c:
                    cd_common.http_get("https://api.census.gov/data/2024/acs/acs5", params={"key": "TOPSECRETKEY"},
                                       secrets=("TOPSECRETKEY",))
        self.assertNotIn("TOPSECRETKEY", json.dumps(c.exception.as_dict()))
        self.assertNotIn("TOPSECRETKEY", c.exception.url or "")

    def test_http_scheme_refused(self):
        with self.assertRaises(FetchError) as c:
            cd_common.http_get("http://api.census.gov/data")
        self.assertEqual(c.exception.kind, "host_blocked")

    def _redirect(self, req_url, new_url, headers=None):
        import urllib.request
        req = urllib.request.Request(req_url, headers=headers or {})
        h = cd_common._GuardedRedirect()
        return h.redirect_request(req, None, 302, "Found", {}, new_url)

    def test_redirect_to_unlisted_host_or_http_refused(self):
        for target in ("https://evil.example/x?key=SECRET", "http://api.census.gov/x"):
            with self.assertRaises(FetchError) as c:
                self._redirect("https://api.census.gov/data", target)
            self.assertEqual(c.exception.kind, "host_blocked")
            self.assertNotIn("SECRET", c.exception.url or "")

    def test_redirect_same_host_allowed_and_cross_host_drops_authorization(self):
        same = self._redirect("https://api.census.gov/data", "https://api.census.gov/data/missing_key.html",
                              {"Authorization": "Bearer T"})
        self.assertIsNotNone(same)
        self.assertTrue(same.has_header("Authorization"))
        cross = self._redirect("https://www.huduser.gov/a", "https://api.census.gov/b",
                               {"Authorization": "Bearer T"})
        self.assertFalse(cross.has_header("Authorization"))


class GeoTests(unittest.TestCase):
    def test_geocode_fixture(self):
        with mock.patch.object(cd_geo, "http_get", return_value=resp("geocoder_miami.json")):
            loc, why = cd_geo.geocode_address("600 Biscayne Blvd, Miami, FL 33132")
        self.assertIsNone(why)
        self.assertEqual(loc["county_geoid"], "12086")
        self.assertEqual(loc["state_abbr"], "FL")
        self.assertTrue(loc["warnings"])

    def test_no_match(self):
        empty = Response(200, b'{"result":{"addressMatches":[]}}', "u", {}, "t")
        with mock.patch.object(cd_geo, "http_get", return_value=empty):
            loc, why = cd_geo.geocode_address("1 Nowhere Rd")
        self.assertIsNone(loc)
        self.assertIn("no match", why)


class LaborTests(unittest.TestCase):
    def test_series_id(self):
        self.assertEqual(cd_labor.laus_series_id("36", "061", "03"), "LAUCN360610000000003")
        self.assertEqual(len(cd_labor.laus_series_id("36", "061", "03")), 20)

    def test_labor_and_cpi(self):
        with mock.patch.object(cd_labor, "http_get", return_value=resp("bls_sample.json")):
            figs, _ = cd_labor.fetch_labor("36", "061", "New York County")
        u = figs["unemployment_rate"]
        self.assertEqual(u["value"], 4.5)
        self.assertEqual(u["period"], "2026-10")
        self.assertTrue(u["preliminary"])
        cpi = figs["cpi_u_index"]
        self.assertEqual(cpi["value"], 336.04)
        self.assertAlmostEqual(cpi["year_over_year_pct"], round((336.04 / 324.122 - 1) * 100, 2))
        # series not in the fixture (unemployed etc.) must be null with a reason, never zero
        self.assertIsNone(figs["labor_force"]["value"])
        self.assertTrue(figs["labor_force"]["reason"])

    def test_missing_prior_year_month_is_null_with_reason(self):
        with mock.patch.object(cd_labor, "http_get", return_value=resp("bls_sample.json")):
            figs, _ = cd_labor.fetch_labor("36", "061", "New York County")
        self.assertIsNone(figs["unemployment_rate"]["year_earlier_value"])
        self.assertIn("2025-10", figs["unemployment_rate"]["year_earlier_reason"])


class CensusTests(unittest.TestCase):
    def test_bps_parse(self):
        text = raw("bps_sample.txt").decode()
        row = cd_census.parse_bps(text, "36", "061")
        self.assertEqual(row["with_imputation"]["5_plus_units"]["units"], 2981)
        self.assertEqual(row["with_imputation"]["3_4_units"]["units"], 0)
        total = sum(v["units"] for v in row["with_imputation"].values())
        self.assertEqual(total, 1 + 2 + 0 + 2981)
        self.assertIsNone(cd_census.parse_bps(text, "99", "999"))

    def test_blank_permit_cells_are_null_not_zero(self):
        line = "2025,36,061,1,2,Blank County" + ",".join([""] * 25) + "\n"
        listing = Response(200, b'<a href="co2611y.txt">x</a>', "u", {}, "t")
        body = Response(200, line.encode(), "u", {}, "t")
        with mock.patch.object(cd_census, "http_get", side_effect=lambda url, *a, **k: listing if url.endswith("/") else body):
            figs, _ = cd_census.fetch_permits("36", "061", "Blank County", 2026)
        for f in figs.values():
            self.assertIsNone(f["value"])

    def test_latest_ytd_file(self):
        html = '<a href="co2611y.txt">x</a><a href="co2610y.txt">y</a><a href="co2611c.txt">z</a>'
        self.assertEqual(cd_census.latest_ytd_file(html), (26, 11))
        self.assertIsNone(cd_census.latest_ytd_file("nothing"))

    def test_acs_sentinels_become_null(self):
        rows = json.loads(raw("acs_sample_SYNTHETIC.json"))
        rec = dict(zip(rows[0], rows[1]))
        out = cd_census._acs_level(rec, "tract", 2024, "https://api.census.gov/data/2024/acs/acs5", "t", rec["NAME"])
        self.assertIsNone(out["median_household_income"]["value"])
        self.assertIn("reason", out["median_household_income"])
        self.assertIsNone(out["median_home_value"]["value"])
        self.assertEqual(out["median_gross_rent"]["value"], 1850)
        self.assertEqual(out["median_gross_rent"]["margin_of_error_90pct"], 143)
        self.assertEqual(out["population"]["value"], 4210)
        self.assertEqual(out["population"]["margin_of_error_90pct"], 0)  # controlled estimate: Census says MOE may be treated as zero
        self.assertIsNone(out["median_age"].get("margin_reason"))

    def test_acs_without_key_explains(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("CENSUS_API_KEY", None)
            with self.assertRaises(FetchError) as c:
                cd_census.fetch_acs("12", "086", None, "x", 2026)
        self.assertIn("CENSUS_API_KEY", c.exception.message)


class FemaTests(unittest.TestCase):
    def _fake(self, layer_resp):
        def f(url, params=None, **kw):
            for k, v in layer_resp.items():
                if "/%s/query" % k in url:
                    return v
            raise AssertionError(url)
        return f

    def test_flood_screen_fixture(self):
        r28, r3 = resp("fema_layer28_miami.json"), resp("fema_layer3_miami.json")
        r22 = Response(200, b'{"features":[{"attributes":{"POL_NAME1":"CITY OF MIAMI","CID":"120650"}}]}', "u", {}, "t")
        with mock.patch.object(cd_fema, "http_get", side_effect=self._fake({"28": r28, "3": r3, "22": r22})):
            out, errs = cd_fema.flood_screen(25.780136607383, -80.189256893795)
        self.assertEqual(errs, [])
        self.assertEqual(out["flood_zone"]["value"], "AE")
        self.assertTrue(out["flood_zone"]["zone_detail"]["special_flood_hazard_area"])
        self.assertEqual(out["firm_panel"]["value"], "12086C0314L")
        self.assertEqual(out["firm_panel"]["effective_date"], "2009-09-11")

    def test_sentinel_minus_9999_is_null(self):
        self.assertIsNone(cd_fema._clean(-9999))
        self.assertEqual(cd_fema._clean(9.0), 9.0)

    def test_empty_result_is_not_low_risk(self):
        empty = Response(200, b'{"features":[]}', "u", {}, "t")
        with mock.patch.object(cd_fema, "http_get", return_value=empty):
            out, _ = cd_fema.flood_screen(40.0, -75.0)
        self.assertIsNone(out["flood_zone"]["value"])
        self.assertIn("NOT evidence of low risk", out["flood_zone"]["reason"])

    def test_service_error_retries_then_nulls(self):
        err = Response(200, b'{"error":{"code":400,"message":"Failed to execute query."}}', "u", {}, "t")
        with mock.patch.dict(os.environ, {"CRE_DATA_RETRY_SLEEP": "0"}):
            with mock.patch.object(cd_fema, "http_get", return_value=err) as m:
                out, errs = cd_fema.flood_screen(40.0, -75.0)
        self.assertIsNone(out["flood_zone"]["value"])
        self.assertTrue(errs)
        self.assertGreaterEqual(m.call_count, 4)


class HudTests(unittest.TestCase):
    def test_fmr_fixture(self):
        with mock.patch.object(cd_hud, "http_get", return_value=resp("hud_fmr_miami.json")):
            out = cd_hud.fmr_at_point(25.78, -80.19)
        self.assertEqual(out["fmr_2br"]["value"], 2436)
        self.assertIn("period_unverified", out["fmr_2br"])

    def test_api_needs_token(self):
        os.environ.pop("HUD_API_TOKEN", None)
        with self.assertRaises(FetchError):
            cd_hud.api_county("12", "086")


class RatesTests(unittest.TestCase):
    def test_treasury_missing_tag_is_missing(self):
        rows = cd_rates.parse_treasury(raw("treasury_sample.xml").decode())
        self.assertEqual(len(rows), 3)
        self.assertIn("BC_1_5MONTH", rows[0])
        self.assertNotIn("BC_1_5MONTH", rows[-1])
        self.assertNotIn("BC_20YEAR", rows[-1])

    def test_treasury_null_for_absent_tenor(self):
        xml = Response(200, raw("treasury_sample.xml"), "u", {}, "t")
        with mock.patch.object(cd_rates, "http_get", return_value=xml):
            out = cd_rates.fetch_treasury()
        self.assertIsNone(out["treasury_20y"]["value"])
        self.assertIn("omits the tag", out["treasury_20y"]["reason"])
        self.assertIsNotNone(out["treasury_10y"]["value"])
        self.assertAlmostEqual(out["spread_10y_2y"]["value"],
                               round(out["treasury_10y"]["value"] - out["treasury_2y"]["value"], 2))

    def test_sofr_fixture(self):
        with mock.patch.object(cd_rates, "http_get", return_value=resp("nyfed_sofr.json")):
            out = cd_rates.fetch_sofr()
        self.assertEqual(out["sofr"]["value"], 4.19)
        self.assertEqual(out["sofr"]["period"], "2026-12-23")
        self.assertIn("Terms of Use", out["sofr"]["notice"])

    def test_fred_needs_key(self):
        os.environ.pop("FRED_API_KEY", None)
        with self.assertRaises(FetchError) as c:
            cd_rates.fetch_fred()
        self.assertIn("FRED_API_KEY", c.exception.message)


class SecTests(unittest.TestCase):
    def test_needs_user_agent(self):
        os.environ.pop("SEC_USER_AGENT", None)
        with self.assertRaises(FetchError):
            cd_sec.user_agent()

    def test_cik_padding(self):
        self.assertEqual(cd_sec.cik10("1063761"), "0001063761")
        with self.assertRaises(ValueError):
            cd_sec.cik10("")

    def test_latest_fact_prefers_latest_annual(self):
        facts = {"facts": {"us-gaap": {"Assets": {"units": {"USD": [
            {"end": "2024-12-31", "val": 1, "fp": "FY", "form": "10-K", "filed": "2025-02-01"},
            {"end": "2025-12-31", "val": 2, "fp": "FY", "form": "10-K", "filed": "2026-02-01"},
            {"end": "2026-09-30", "val": 3, "fp": "Q3", "form": "10-Q", "filed": "2026-11-01"}]}}}}}
        _, item, tag = cd_sec.latest_fact(facts, ["Assets"], "USD")
        self.assertEqual(item["val"], 2)
        self.assertIsNone(cd_sec.latest_fact(facts, ["Revenues"], "USD"))


class CliTests(unittest.TestCase):
    def test_outage_exit_code_and_json(self):
        def boom(*a, **k):
            raise FetchError("network", "Could not reach host", None, "https://x")
        buf = io.StringIO()
        with mock.patch.object(cd_rates, "http_get", side_effect=boom), redirect_stdout(buf):
            os.environ.pop("FRED_API_KEY", None)
            rc = cd_cli.main(["rates"])
        d = json.loads(buf.getvalue())
        self.assertEqual(rc, 3)
        self.assertFalse(d["any_data"])
        self.assertEqual({e["section"] for e in d["errors"]}, {"treasury", "sofr"})

    def test_all_null_section_is_an_error_and_exit_3(self):
        empty = Response(200, b"<feed></feed>", "u", {}, "t")
        buf = io.StringIO()
        with mock.patch.object(cd_rates, "http_get", return_value=empty), redirect_stdout(buf):
            os.environ.pop("FRED_API_KEY", None)
            with mock.patch.object(cd_rates, "fetch_sofr", side_effect=FetchError("network", "down", None, "u")):
                rc = cd_cli.main(["rates"])
        d = json.loads(buf.getvalue())
        self.assertEqual(rc, 3)
        self.assertEqual(d["sections"]["treasury"]["status"], "error")
        self.assertIn("no_data", {e["kind"] for e in d["errors"] if e["section"] == "treasury"})

    def test_usage_error(self):
        with mock.patch("sys.stderr", new=io.StringIO()):
            self.assertEqual(cd_cli.main(["flood"]), 1)

    def test_egress_lists_every_allowed_host(self):
        hosts = " ".join(e["host"] for e in cd_cli.EGRESS)
        for h in cd_common.ALLOWED_HOSTS:
            self.assertIn(h.split(".")[0] if h.endswith("sec.gov") else h, hosts)


if __name__ == "__main__":
    unittest.main()
