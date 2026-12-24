"""BLS Public Data API: county labor force (LAUS) and national CPI-U.

Keyless v1 (25 queries a day, 25 series, 10 years) unless BLS_API_KEY is set, then v2.
One request carries every series, so a snapshot costs one daily query.
"""
import datetime

from cd_common import FetchError, fig, http_get, null_fig, to_number

V1 = "https://api.bls.gov/publicAPI/v1/timeseries/data/"
V2 = "https://api.bls.gov/publicAPI/v2/timeseries/data/"
DOCS = "https://www.bls.gov/developers/api_faqs.htm"
SOURCE_LAUS = "BLS Local Area Unemployment Statistics (LAUS), not seasonally adjusted"
SOURCE_CPI = "BLS Consumer Price Index for All Urban Consumers (CPI-U), U.S. city average, all items, not seasonally adjusted"
CPI_SERIES = "CUUR0000SA0"
MEASURES = [("unemployment_rate", "03", "percent"), ("unemployed", "04", "persons"),
            ("employed", "05", "persons"), ("labor_force", "06", "persons")]
NOTICE = ("BLS.gov cannot vouch for the data or analyses derived from these data after the data "
          "have been retrieved from BLS.gov.")


def laus_series_id(state_fips, county_fips, measure_code):
    """LA + U (not seasonally adjusted) + CN + state(2) + county(3) + 8 zeros + measure(2) = 20 characters."""
    return "LAUCN%s%s00000000%s" % (state_fips, county_fips, measure_code)


def _parse_series(series_obj):
    out = {}
    for d in series_obj.get("data", []):
        p = d.get("period", "")
        if not (len(p) == 3 and p[0] == "M" and p != "M13"):
            continue
        val = to_number(d.get("value"))
        prelim = any((f or {}).get("code") == "P" for f in d.get("footnotes", []) or [])
        out[(int(d["year"]), int(p[1:]))] = (val, prelim)
    return out


def _latest(points):
    keys = sorted(k for k, v in points.items() if v[0] is not None)
    return keys[-1] if keys else None


def fetch_labor(state_fips, county_fips, county_name, today=None):
    """Return (figures dict, errors list). Raises FetchError when the API cannot be reached."""
    from cd_common import env_secret
    key = env_secret("BLS_API_KEY")
    today = today or datetime.date.today()
    ids = {name: laus_series_id(state_fips, county_fips, code) for name, code, _ in MEASURES}
    ids["cpi_u"] = CPI_SERIES
    body = {"seriesid": list(ids.values()), "startyear": str(today.year - 2), "endyear": str(today.year)}
    if key:
        body["registrationkey"] = key
    resp = http_get(V2 if key else V1, json_body=body, secrets=(key,) if key else ())
    data = resp.json()
    if data.get("status") != "REQUEST_SUCCEEDED":
        raise FetchError("api", "BLS API did not succeed: %s" % "; ".join(data.get("message") or ["no message"]),
                         resp.status, V2 if key else V1)
    messages = data.get("message") or []
    by_id = {s.get("seriesID"): s for s in (data.get("Results") or {}).get("series", [])}
    geo = "%s, %s (county FIPS %s%s)" % (county_name or "county", state_fips, state_fips, county_fips)
    figs = {}
    api_url = V2 if key else V1
    for name, code, unit in MEASURES:
        sid = ids[name]
        pts = _parse_series(by_id.get(sid, {}))
        k = _latest(pts)
        if k is None:
            why = [m for m in messages if sid in m] or ["no monthly values returned"]
            figs[name] = null_fig("BLS returned no usable value for series %s: %s" % (sid, why[0]),
                                  SOURCE_LAUS, api_url, geo, None, unit, resp.retrieved_at)
            continue
        val, prelim = pts[k]
        prior = pts.get((k[0] - 1, k[1]))
        extra = {"series_id": sid, "preliminary": prelim}
        if prior and prior[0] is not None:
            if unit == "percent":
                extra["change_vs_year_earlier_pct_points"] = round(val - prior[0], 2)
            else:
                extra["change_vs_year_earlier_pct"] = round((val / prior[0] - 1) * 100, 2) if prior[0] else None
            extra["year_earlier_value"] = prior[0]
        else:
            extra["year_earlier_value"] = None
            extra["year_earlier_reason"] = "No value published for %04d-%02d." % (k[0] - 1, k[1])
        figs[name] = fig(val, SOURCE_LAUS, api_url, geo, "%04d-%02d" % k, unit, resp.retrieved_at, **extra)
    pts = _parse_series(by_id.get(CPI_SERIES, {}))
    k = _latest(pts)
    if k is None:
        figs["cpi_u_index"] = null_fig("BLS returned no CPI values.", SOURCE_CPI, api_url, "United States", None,
                                       "index 1982-84=100", resp.retrieved_at)
    else:
        val, prelim = pts[k]
        prior = pts.get((k[0] - 1, k[1]))
        extra = {"series_id": CPI_SERIES}
        if prior and prior[0]:
            extra["year_over_year_pct"] = round((val / prior[0] - 1) * 100, 2)
            extra["year_earlier_value"] = prior[0]
        else:
            extra["year_over_year_pct"] = None
            extra["year_over_year_reason"] = ("No CPI value is published for %04d-%02d, so a 12-month change "
                                              "cannot be computed from this series." % (k[0] - 1, k[1]))
        figs["cpi_u_index"] = fig(val, SOURCE_CPI, api_url, "United States", "%04d-%02d" % k,
                                  "index 1982-84=100", resp.retrieved_at, **extra)
    return figs, [m for m in messages if m]
