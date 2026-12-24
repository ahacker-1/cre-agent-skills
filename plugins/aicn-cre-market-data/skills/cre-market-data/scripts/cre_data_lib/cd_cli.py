"""Command line for the public-data pack. Prints JSON to stdout. Never writes files."""
import argparse
import datetime
import json
import os
import sys

import cd_census
import cd_common
import cd_fema
import cd_geo
import cd_hud
import cd_labor
import cd_rates
import cd_sec
from cd_common import FetchError, add_error, env_secret, new_output, skipped

EGRESS = [
    {"host": "geocoding.geo.census.gov", "sends": "the street address or coordinates you give", "used_by": "geocode, snapshot, flood, rent-benchmark", "key": "none"},
    {"host": "hazards.fema.gov", "sends": "latitude and longitude of the point", "used_by": "flood, snapshot", "key": "none"},
    {"host": "services.arcgis.com", "sends": "latitude and longitude of the point (HUD rent layer)", "used_by": "rent-benchmark, snapshot", "key": "none"},
    {"host": "api.bls.gov", "sends": "county labor-force series IDs and the CPI series ID (derived from the county code, not the address)", "used_by": "snapshot", "key": "none (optional BLS_API_KEY)"},
    {"host": "www2.census.gov", "sends": "a request for a public county permit file (no address)", "used_by": "snapshot", "key": "none"},
    {"host": "api.census.gov", "sends": "state, county and tract codes (no address)", "used_by": "snapshot, rent-benchmark", "key": "CENSUS_API_KEY required"},
    {"host": "www.huduser.gov", "sends": "county codes (no address)", "used_by": "rent-benchmark", "key": "HUD_API_TOKEN required"},
    {"host": "home.treasury.gov", "sends": "a request for the public yield-curve feed (no property data)", "used_by": "rates", "key": "none"},
    {"host": "markets.newyorkfed.org", "sends": "a request for published SOFR data (no property data)", "used_by": "rates", "key": "none"},
    {"host": "api.stlouisfed.org", "sends": "series IDs (no property data)", "used_by": "rates", "key": "FRED_API_KEY required"},
    {"host": "data.sec.gov / www.sec.gov", "sends": "a company CIK or ticker, plus the User-Agent you declare", "used_by": "filings", "key": "none; SEC_USER_AGENT required"},
]
KEYS = [("CENSUS_API_KEY", "ACS demographics and rents"), ("BLS_API_KEY", "higher BLS limits (optional)"),
        ("HUD_API_TOKEN", "HUD USER API (income limits)"), ("FRED_API_KEY", "FRED series"),
        ("SEC_USER_AGENT", "SEC EDGAR requests (required for filings)")]


def _locate(args):
    if args.lat is not None and args.lon is not None:
        return cd_geo.locate_point(args.lat, args.lon)
    if args.address:
        return cd_geo.geocode_address(args.address)
    return None, "Give --address, or --lat and --lon."


def _figures(x):
    """Yield every figure dict (has value and retrieved_at) inside a nested result."""
    if isinstance(x, dict):
        if "value" in x and "retrieved_at" in x:
            yield x
        else:
            for v in x.values():
                for f in _figures(v):
                    yield f
    elif isinstance(x, (list, tuple)):
        for v in x:
            for f in _figures(v):
                yield f


def _section(out, name, fn):
    """Run one fetcher. A failure fills an error entry and never stops the other sections.

    A section whose figures are all null did not return data: it is marked error (kind no_data),
    so a run where every source came back empty exits 3, not 0.
    """
    try:
        res = fn()
        figs = list(_figures(res))
        if figs and all(f["value"] is None for f in figs):
            msg = "No figure in this section could be sourced; see each figure's reason."
            out["sections"][name] = {"status": "error", "reason": msg, "figures": res}
            out["errors"].append({"section": name, "kind": "no_data", "message": msg})
            return None
        out["sections"][name] = {"status": "ok", "figures": res}
        return res
    except FetchError as e:
        add_error(out, name, e)
        out["sections"][name] = {"status": "error", "reason": e.message}
    except Exception as e:  # keep the report whole; name the failure
        add_error(out, name, e)
        out["sections"][name] = {"status": "error", "reason": "Unexpected failure: %s" % e}
    return None


def _finish(out):
    ok = any(s.get("status") == "ok" for s in out["sections"].values())
    out["any_data"] = ok
    print(json.dumps(out, indent=2, sort_keys=False, ensure_ascii=False))
    return 0 if ok else 3


def _add_location(out, args):
    try:
        loc, why = _locate(args)
    except FetchError as e:
        add_error(out, "location", e)
        out["sections"]["location"] = {"status": "error", "reason": e.message}
        return None
    if loc is None:
        out["sections"]["location"] = {"status": "error", "reason": why}
        out["errors"].append({"section": "location", "kind": "no_match", "message": why})
        return None
    out["sections"]["location"] = {"status": "ok", "figures": loc}
    return loc


def cmd_geocode(args):
    out = new_output("geocode", {"address": args.address, "lat": args.lat, "lon": args.lon})
    _add_location(out, args)
    return _finish(out)


def cmd_snapshot(args):
    out = new_output("snapshot", {"address": args.address, "lat": args.lat, "lon": args.lon})
    loc = _add_location(out, args)
    if not loc:
        return _finish(out)
    sf, cf, name = loc["state_fips"], loc["county_fips"], loc["county_name"]
    today = datetime.date.today()
    _labor = _section(out, "labor_and_cpi", lambda: cd_labor.fetch_labor(sf, cf, name, today)[0])
    if _labor is not None:
        out["notices"].append(cd_labor.NOTICE)
    _section(out, "permits", lambda: cd_census.fetch_permits(sf, cf, name, today.year)[0])
    if env_secret("CENSUS_API_KEY"):
        tract_code = (loc.get("tract_geoid") or "")[5:] or None
        res = _section(out, "acs", lambda: cd_census.fetch_acs(sf, cf, tract_code, name, today.year)[0])
        if res is not None:
            out["notices"].append(cd_census.ACS_NOTICE)
    else:
        out["sections"]["acs"] = skipped("CENSUS_API_KEY is not set.", cd_census.HOW_TO_GET_CENSUS_KEY)
    if loc.get("latitude") is not None:
        _section(out, "hud_fair_market_rent", lambda: cd_hud.fmr_at_point(loc["latitude"], loc["longitude"]))
    return _finish(out)


def cmd_flood(args):
    out = new_output("flood", {"address": args.address, "lat": args.lat, "lon": args.lon})
    loc = _add_location(out, args)
    if not loc:
        return _finish(out)
    def run():
        figs, errs = cd_fema.flood_screen(loc["latitude"], loc["longitude"])
        for sec, e in errs:
            add_error(out, "flood." + sec, e)
        return figs
    res = _section(out, "flood", run)
    out["notices"].append("This is a screening read of FEMA's current effective flood data, not a flood zone determination. "
                          + cd_fema.HOW_TO)
    return _finish(out)


def cmd_rates(args):
    out = new_output("rates", {"fred": bool(env_secret("FRED_API_KEY"))})
    _section(out, "treasury", cd_rates.fetch_treasury)
    res = _section(out, "sofr", cd_rates.fetch_sofr)
    if res is not None:
        out["notices"].append(cd_rates.NYF_NOTICE)
    if env_secret("FRED_API_KEY"):
        if _section(out, "fred", cd_rates.fetch_fred) is not None:
            out["notices"].append(cd_rates.FRED_NOTICE)
    else:
        out["sections"]["fred"] = skipped("FRED_API_KEY is not set.", cd_rates.HOW_TO_FRED)
    return _finish(out)


def cmd_filings(args):
    out = new_output("filings", {"cik": args.cik, "ticker": args.ticker})
    def run():
        figs, notes = cd_sec.fetch_entity(cik=args.cik, ticker=args.ticker)
        out["notices"].extend(notes)
        return figs
    _section(out, "sec_edgar", run)
    return _finish(out)


def cmd_rent_benchmark(args):
    out = new_output("rent-benchmark", {"address": args.address, "lat": args.lat, "lon": args.lon})
    loc = _add_location(out, args)
    if not loc:
        return _finish(out)
    fmr = _section(out, "hud_fair_market_rent", lambda: cd_hud.fmr_at_point(loc["latitude"], loc["longitude"]))
    today = datetime.date.today()
    acs = None
    if env_secret("CENSUS_API_KEY"):
        tract_code = (loc.get("tract_geoid") or "")[5:] or None
        res = _section(out, "acs", lambda: cd_census.fetch_acs(loc["state_fips"], loc["county_fips"], tract_code, loc["county_name"], today.year)[0])
        if res is not None:
            acs = res
            out["notices"].append(cd_census.ACS_NOTICE)
    else:
        out["sections"]["acs"] = skipped("CENSUS_API_KEY is not set.", cd_census.HOW_TO_GET_CENSUS_KEY)
    if env_secret("HUD_API_TOKEN"):
        _section(out, "hud_api", lambda: cd_hud.api_county(loc["state_fips"], loc["county_fips"]))
    else:
        out["sections"]["hud_api"] = skipped("HUD_API_TOKEN is not set.", cd_hud.HOW_TO_TOKEN)
    derived = {}
    if acs:
        lvl = acs.get("tract") or acs.get("county")
        rent, inc = (lvl or {}).get("median_gross_rent"), (lvl or {}).get("median_household_income")
        if rent and inc and rent.get("value") and inc.get("value"):
            derived["area_median_rent_to_median_income_pct"] = round(rent["value"] * 12 / inc["value"] * 100, 1)
            derived["method"] = "median gross rent x 12 / median household income, same ACS geography. Area medians, not any household."
    if fmr and fmr.get("fmr_2br", {}).get("value") and acs:
        county = acs.get("county") or {}
        inc = county.get("median_household_income") or {}
        if inc.get("value"):
            derived["hud_2br_fmr_annualized_pct_of_county_median_income"] = round(fmr["fmr_2br"]["value"] * 12 / inc["value"] * 100, 1)
    if derived:
        out["sections"]["derived"] = {"status": "ok", "figures": derived}
    out["notices"].append("Area-level benchmarks only. Nothing here tests any person or household for eligibility.")
    return _finish(out)


def cmd_sources(args):
    out = new_output("sources", {})
    out["sections"]["keys"] = {"status": "ok", "figures": [
        {"env_var": k, "set": bool(os.environ.get(k, "").strip()), "enables": why} for k, why in KEYS]}
    return _finish(out)


def cmd_egress(args):
    out = new_output("egress", {})
    out["sections"]["egress"] = {"status": "ok", "figures": EGRESS}
    out["notices"].append("Only these hosts can be contacted (allowlist in cd_common.ALLOWED_HOSTS). Nothing is written to disk. "
                          "Keys are read from environment variables and never printed.")
    return _finish(out)


def build_parser():
    p = argparse.ArgumentParser(prog="cre_data", description="Free public U.S. data for a property location. JSON to stdout.")
    sub = p.add_subparsers(dest="command")
    def loc_args(sp):
        sp.add_argument("--address", help="One-line U.S. street address with number, street, city and state or ZIP")
        sp.add_argument("--lat", type=float)
        sp.add_argument("--lon", type=float)
    for name, fn, helptext in (("geocode", cmd_geocode, "Address or point to Census geography"),
                               ("snapshot", cmd_snapshot, "Location, labor, CPI, permits, rents, ACS if keyed"),
                               ("flood", cmd_flood, "FEMA NFHL flood zone screen"),
                               ("rent-benchmark", cmd_rent_benchmark, "HUD FMR plus ACS rent and income, area level")):
        sp = sub.add_parser(name, help=helptext)
        loc_args(sp)
        sp.set_defaults(fn=fn)
    sp = sub.add_parser("rates", help="Treasury curve, SOFR, FRED if keyed")
    sp.set_defaults(fn=cmd_rates)
    sp = sub.add_parser("filings", help="SEC EDGAR entity filings and XBRL facts (public companies, REITs)")
    sp.add_argument("--cik")
    sp.add_argument("--ticker")
    sp.set_defaults(fn=cmd_filings)
    sp = sub.add_parser("sources", help="Which optional keys are set (true or false only)")
    sp.set_defaults(fn=cmd_sources)
    sp = sub.add_parser("egress", help="List every host this tool can contact and what it sends")
    sp.set_defaults(fn=cmd_egress)
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    if not getattr(args, "fn", None):
        p.print_help(sys.stderr)
        return 1
    if args.fn in (cmd_geocode, cmd_snapshot, cmd_flood, cmd_rent_benchmark):
        if not args.address and (args.lat is None or args.lon is None):
            print("Give --address, or both --lat and --lon.", file=sys.stderr)
            return 1
    if args.fn is cmd_filings and not (args.cik or args.ticker):
        print("Give --cik or --ticker.", file=sys.stderr)
        return 1
    return args.fn(args)
