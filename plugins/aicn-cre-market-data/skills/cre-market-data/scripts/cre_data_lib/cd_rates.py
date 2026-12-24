"""Rates: Treasury par yield curve, NY Fed SOFR (keyless), FRED (key required, optional)."""
import datetime
import xml.etree.ElementTree as ET

from cd_common import FetchError, env_secret, fig, http_get, null_fig, to_number

TSY = "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml"
TSY_SOURCE = "U.S. Department of the Treasury, Daily Treasury Par Yield Curve Rates"
TSY_TAGS = [("1m", "BC_1MONTH"), ("3m", "BC_3MONTH"), ("6m", "BC_6MONTH"), ("1y", "BC_1YEAR"), ("2y", "BC_2YEAR"),
            ("3y", "BC_3YEAR"), ("5y", "BC_5YEAR"), ("7y", "BC_7YEAR"), ("10y", "BC_10YEAR"),
            ("20y", "BC_20YEAR"), ("30y", "BC_30YEAR")]
NYF = "https://markets.newyorkfed.org/api/rates/secured/"
NYF_SOURCE = "Federal Reserve Bank of New York, Secured Overnight Financing Rate (SOFR)"
NYF_NOTICE = ("SOFR data: subject to the Terms of Use posted at newyorkfed.org. The New York Fed is not responsible "
              "for publication of the data by this tool, does not sanction or endorse any republication, and has no "
              "liability for your use.")
FRED = "https://api.stlouisfed.org/fred/series/observations"
FRED_SOURCE = "Federal Reserve Bank of St. Louis, FRED"
FRED_NOTICE = ("This product uses the FRED API but is not endorsed or certified by the Federal Reserve Bank of St. Louis. "
               "Use is subject to the FRED API Terms of Use at https://fred.stlouisfed.org/docs/api/terms_of_use.html. "
               "Some series carry third-party copyright.")
FRED_DEFAULT = ["DGS10", "DGS5", "DPRIME"]
HOW_TO_FRED = ("FRED needs a free key. Create a FRED account at fred.stlouisfed.org, request an API key, and set "
               "FRED_API_KEY. Not required for the Treasury and SOFR figures above.")


def _local(tag):
    return tag.rsplit("}", 1)[-1]


def parse_treasury(xml_text):
    """Return list of {'date': 'YYYY-MM-DD', tag: float or absent}. A missing tag stays missing (never zero)."""
    root = ET.fromstring(xml_text)
    rows = []
    for entry in root.iter():
        if _local(entry.tag) != "properties":
            continue
        row = {}
        for child in entry:
            name = _local(child.tag)
            if name == "NEW_DATE":
                row["date"] = (child.text or "")[:10]
            elif name.startswith("BC_") and child.text and child.text.strip():
                v = to_number(child.text)
                if v is not None:
                    row[name] = v
        if row.get("date"):
            rows.append(row)
    rows.sort(key=lambda r: r["date"])
    return rows


def fetch_treasury(today=None):
    today = today or datetime.date.today()
    months = [today.strftime("%Y%m")]
    prev = today.replace(day=1) - datetime.timedelta(days=1)
    months.append(prev.strftime("%Y%m"))
    rows, resp = [], None
    for m in months:
        url = TSY + "?data=daily_treasury_yield_curve&field_tdr_date_value_month=" + m
        resp = http_get(url, headers={"Accept": "application/xml, */*"})
        try:
            rows = parse_treasury(resp.text())
        except ET.ParseError:
            raise FetchError("parse", "Treasury feed was not valid XML.", resp.status, url)
        if rows:
            break
    out = {}
    if not rows:
        out["treasury_curve"] = null_fig("The Treasury feed returned no rows for %s or the month before." % months[0],
                                         TSY_SOURCE, TSY, "United States", retrieved_at=resp.retrieved_at if resp else None)
        return out
    last = rows[-1]
    prior = rows[-2] if len(rows) > 1 else {}
    for label, tag in TSY_TAGS:
        if tag in last:
            extra = {}
            if tag in prior:
                extra["change_vs_prior_business_day_pct_points"] = round(last[tag] - prior[tag], 2)
                extra["prior_date"] = prior["date"]
            out["treasury_" + label] = fig(last[tag], TSY_SOURCE, resp.url, "United States", last["date"],
                                           "percent, par yield (fitted curve; indicative bid-side inputs)", resp.retrieved_at, **extra)
        else:
            out["treasury_" + label] = null_fig("Treasury published no value for this tenor on %s (the feed omits the tag)." % last["date"],
                                                TSY_SOURCE, resp.url, "United States", last["date"], "percent", resp.retrieved_at)
    if all(t in last for t in ("BC_10YEAR", "BC_2YEAR")):
        out["spread_10y_2y"] = fig(round(last["BC_10YEAR"] - last["BC_2YEAR"], 2), TSY_SOURCE, resp.url, "United States",
                                   last["date"], "percentage points", resp.retrieved_at,
                                   note="Computed here as the 10-year minus the 2-year par yield.")
    return out


def fetch_sofr():
    out = {}
    url = NYF + "sofr/last/2.json"
    resp = http_get(url)
    rates = (resp.json().get("refRates") or [])
    rates = [r for r in rates if r.get("type") == "SOFR" and to_number(r.get("percentRate")) is not None]
    rates.sort(key=lambda r: r.get("effectiveDate", ""))
    if not rates:
        out["sofr"] = null_fig("The New York Fed returned no SOFR observation.", NYF_SOURCE, url, "United States",
                               retrieved_at=resp.retrieved_at)
    else:
        r = rates[-1]
        extra = {"percentile_25": r.get("percentPercentile25"), "percentile_75": r.get("percentPercentile75"),
                 "volume_billions_usd": r.get("volumeInBillions"), "notice": NYF_NOTICE}
        if len(rates) > 1:
            extra["prior_value"] = rates[-2]["percentRate"]
            extra["prior_date"] = rates[-2]["effectiveDate"]
        out["sofr"] = fig(to_number(r["percentRate"]), NYF_SOURCE, url, "United States", r["effectiveDate"],
                          "percent", resp.retrieved_at, **extra)
    url2 = NYF + "sofrai/last/1.json"
    try:
        resp2 = http_get(url2)
        ai = [r for r in (resp2.json().get("refRates") or []) if r.get("type") == "SOFRAI"]
        if ai:
            a = ai[-1]
            for k, name in (("average30day", "sofr_avg_30d"), ("average90day", "sofr_avg_90d"), ("average180day", "sofr_avg_180d")):
                v = to_number(a.get(k))
                if v is None:
                    out[name] = null_fig("No value returned.", NYF_SOURCE, url2, "United States", a.get("effectiveDate"), "percent", resp2.retrieved_at)
                else:
                    out[name] = fig(v, NYF_SOURCE, url2, "United States", a.get("effectiveDate"), "percent",
                                    resp2.retrieved_at, note="The effective date on SOFR Averages is the publication date; the average ends the prior business day.")
    except FetchError as e:
        out["sofr_averages"] = null_fig("SOFR averages did not load: " + e.message, NYF_SOURCE, url2, "United States")
    return out


def fetch_fred(series_ids=None):
    key = env_secret("FRED_API_KEY")
    if not key:
        raise FetchError("api", "FRED_API_KEY is not set. " + HOW_TO_FRED)
    out = {}
    for sid in (series_ids or FRED_DEFAULT):
        params = {"series_id": sid, "api_key": key, "file_type": "json", "sort_order": "desc", "limit": "10"}
        resp = http_get(FRED, params=params, secrets=(key,))
        obs = [o for o in (resp.json().get("observations") or []) if o.get("value") not in (".", "", None)]
        if not obs:
            out["fred_" + sid] = null_fig("FRED returned no non-missing observation for %s." % sid, FRED_SOURCE, FRED, "United States", retrieved_at=resp.retrieved_at)
        else:
            o = obs[0]
            out["fred_" + sid] = fig(to_number(o["value"]), FRED_SOURCE, FRED + "?series_id=" + sid, "United States", o["date"],
                                     "as defined by the series", resp.retrieved_at,
                                     note="Some FRED series carry third-party copyright. Check the series page for terms.")
    return out
