"""Census data: ACS 5-year (key required) and Building Permits Survey county files (keyless)."""
import re

from cd_common import FetchError, env_secret, fig, http_get, null_fig, to_number, utc_now

ACS_BASE = "https://api.census.gov/data/%d/acs/acs5"
ACS_DOCS = "https://www.census.gov/data/developers/data-sets/acs-5year.html"
ACS_SOURCE = "U.S. Census Bureau, American Community Survey 5-year estimates (detailed tables)"
ACS_NOTICE = "This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau."
# Census annotation sentinels for estimates and margins of error that are not real values.
ACS_SENTINELS = {
    -666666666: "Census could not compute the estimate (too few sample observations, or a 5-year median whose margin of error exceeded the median)",
    -999999999: "Census withheld the value: too few sample cases in this geography",
    -888888888: "Census marks the value not applicable or not available",
    -222222222: "Census could not compute the margin of error (too few sample observations)",
    -333333333: "Census could not compute the margin of error (median in an open-ended interval)",
}
# -555555555 appears only on margins of error: the estimate is controlled to an independent total,
# has no sampling error, and Census says the margin may be treated as zero.
MOE_CONTROLLED = -555555555
ACS_VARS = [
    ("population", "B01003_001E", "B01003_001M", "persons"),
    ("median_household_income", "B19013_001E", "B19013_001M", "USD per year (inflation-adjusted to the survey end year)"),
    ("median_gross_rent", "B25064_001E", "B25064_001M", "USD per month"),
    ("median_home_value", "B25077_001E", "B25077_001M", "USD"),
    ("median_age", "B01002_001E", "B01002_001M", "years"),
    ("housing_units", "B25002_001E", "B25002_001M", "units"),
    ("vacant_housing_units", "B25002_003E", "B25002_003M", "units"),
    ("occupied_housing_units", "B25003_001E", "B25003_001M", "units"),
    ("renter_occupied_units", "B25003_003E", "B25003_003M", "units"),
]
HOW_TO_GET_CENSUS_KEY = ("The Census Data API requires a free key. Request one at "
                         "https://api.census.gov/data/key_signup.html, then set CENSUS_API_KEY in your environment. "
                         "No-code route: data.census.gov, search the table (for example B19013) and your tract.")


def _acs_year_candidates(today_year):
    # The newest 5-year release is usually the prior calendar year's end year, published in December.
    return [today_year - 1, today_year - 2, today_year - 3]


def fetch_acs(state_fips, county_fips, tract_code, geo_label, today_year):
    """Return (figures by level, notes). Requires CENSUS_API_KEY. Not live-tested in this repo."""
    key = env_secret("CENSUS_API_KEY")
    if not key:
        raise FetchError("api", "CENSUS_API_KEY is not set. " + HOW_TO_GET_CENSUS_KEY)
    get = ",".join(["NAME"] + [v for _, e, m, _ in ACS_VARS for v in (e, m)])
    levels = [("county", {"for": "county:%s" % county_fips, "in": "state:%s" % state_fips})]
    if tract_code:
        levels.insert(0, ("tract", {"for": "tract:%s" % tract_code,
                                    "in": "state:%s county:%s" % (state_fips, county_fips)}))
    last = None
    for year in _acs_year_candidates(today_year):
        url = ACS_BASE % year
        figs = {}
        try:
            for level, geo in levels:
                params = {"get": get, "key": key}
                params.update(geo)
                resp = http_get(url, params=params, secrets=(key,))
                rows = resp.json()
                if not isinstance(rows, list) or len(rows) < 2:
                    raise FetchError("parse", "ACS returned no data row.", resp.status, url)
                head, row = rows[0], rows[1]
                rec = dict(zip(head, row))
                figs[level] = _acs_level(rec, level, year, url, resp.retrieved_at, rec.get("NAME") or geo_label)
            return figs, year
        except FetchError as e:
            last = e
            if e.status in (404, 400):
                continue  # that vintage may not be published yet
            raise
    raise last or FetchError("api", "No ACS 5-year vintage answered.")


def _acs_level(rec, level, year, url, retrieved_at, name):
    out = {}
    period = "%d-5-year (survey years %d-%d)" % (year, year - 4, year)
    for fname, est, moe, unit in ACS_VARS:
        v = to_number(rec.get(est))
        m = to_number(rec.get(moe))
        geo = "%s: %s" % (level, name)
        if v is None or (isinstance(v, (int, float)) and v in ACS_SENTINELS):
            why = ACS_SENTINELS.get(v, "no value returned")
            out[fname] = null_fig("Census returned a non-value (%s)." % why, ACS_SOURCE, url, geo, period, unit, retrieved_at)
            continue
        extra = {"variable": est}
        if m == MOE_CONTROLLED:
            extra["margin_of_error_90pct"] = 0
            extra["margin_note"] = "Controlled estimate: Census reports no sampling error."
        elif m is not None and m not in ACS_SENTINELS:
            extra["margin_of_error_90pct"] = m
        else:
            extra["margin_of_error_90pct"] = None
            extra["margin_reason"] = ACS_SENTINELS.get(m, "No margin of error returned.")
        out[fname] = fig(v, ACS_SOURCE, url, geo, period, unit, retrieved_at, **extra)
    return out


# ---------------------------------------------------------------- Building Permits Survey

BPS_DIR = "https://www2.census.gov/econ/bps/County/"
BPS_DOCS = "https://www.census.gov/construction/bps/"
BPS_SOURCE = "U.S. Census Bureau, Building Permits Survey, county files (new privately owned residential construction)"
BPS_TYPES = [("1_unit", 0), ("2_units", 1), ("3_4_units", 2), ("5_plus_units", 3)]


def parse_bps(text, state_fips, county_fips):
    """Return the row for one county as a dict, or None. Columns follow the Census record layout."""
    for line in text.splitlines():
        parts = line.split(",")
        if len(parts) < 30 or not parts[0].strip().isdigit():
            continue
        if parts[1].strip() == state_fips and parts[2].strip() == county_fips:
            nums = [to_number(p) for p in parts[6:30]]
            imputed = nums[:12]
            reported = nums[12:24]
            return {"survey_date": parts[0].strip(), "name": parts[5].strip(),
                    "with_imputation": _bps_groups(imputed), "reported_only": _bps_groups(reported)}
    return None


def _bps_groups(nums):
    out = {}
    for label, i in BPS_TYPES:
        b, u, v = nums[i * 3: i * 3 + 3]
        out[label] = {"buildings": b, "units": u, "valuation_usd": v}
    return out


def latest_ytd_file(listing_html):
    best = None
    for m in re.finditer(r'href="co(\d{2})(\d{2})y\.txt"', listing_html, re.I):
        yy, mm = int(m.group(1)), int(m.group(2))
        if 1 <= mm <= 12 and (best is None or (yy, mm) > best[:2]):
            best = (yy, mm)
    return best


def fetch_permits(state_fips, county_fips, county_name, today_year):
    """County residential permits: latest full year, year before, and latest year-to-date."""
    geo = "%s (state %s, county %s)" % (county_name or "county", state_fips, county_fips)
    figs, notes = {}, []
    listing = http_get(BPS_DIR).text()
    ytd = latest_ytd_file(listing)
    files = []
    for yr in (today_year - 1, today_year - 2):
        files.append(("annual_%d" % yr, "co%da.txt" % yr, "%d (calendar year)" % yr))
    if ytd:
        yy, mm = ytd
        files.append(("year_to_date", "co%02d%02dy.txt" % (yy, mm), "20%02d year to date, January through month %02d" % (yy, mm)))
    for key, fname, period in files:
        url = BPS_DIR + fname
        try:
            resp = http_get(url)
        except FetchError as e:
            figs[key] = null_fig("File %s could not be fetched (%s)." % (fname, e.message), BPS_SOURCE, url, geo, period, "units")
            continue
        row = parse_bps(resp.text(), state_fips, county_fips)
        if row is None:
            figs[key] = null_fig("County %s%s is not listed in %s. Counties with no permit-issuing places "
                                 "reporting, or with changed codes, are absent." % (state_fips, county_fips, fname),
                                 BPS_SOURCE, url, geo, period, "units", resp.retrieved_at)
            continue
        units = {k: v["units"] for k, v in row["with_imputation"].items()}
        if all(u is None for u in units.values()):
            figs[key] = null_fig("County %s%s is listed in %s but every unit count is blank, so no total is reported."
                                 % (state_fips, county_fips, fname), BPS_SOURCE, url, geo, period, "units", resp.retrieved_at)
            continue
        total = sum(u for u in units.values() if u is not None)
        figs[key] = fig(total, BPS_SOURCE, url, geo, period, "housing units authorized by permit (all types)",
                        resp.retrieved_at, by_type=row["with_imputation"], reported_only_by_type=row["reported_only"],
                        note="Estimates include imputation for non-respondents; reported_only shows respondents alone. "
                             "Residential only. Permits are authorizations, not starts or completions.")
    return figs, notes
