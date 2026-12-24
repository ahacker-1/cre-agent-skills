# Public Data Source Register

Last updated: 2026-12-24

Scope: the free U.S. public data sources used by the Market Data pack. For each source: whether a key is needed, published limits, required notices, geography, freshness, known traps, and whether this pack live-tested it. This is an educational reference, not legal advice. Terms, limits and endpoints change. Confirm each against the publisher's page before building a process on it. Each row cites the publisher page it came from; the dates in the research note show when each page was read.

---

## Quick Table

| Source | Key needed | Published limits | Geography | Live-tested 2026-12-24 |
|---|---|---|---|---|
| Census Geocoder | No | None stated on the API page; batch up to 10,000 records | U.S., Puerto Rico, Island Areas | Yes |
| Census Building Permits Survey files | No | None stated | State, CBSA, county, place | Yes |
| Census Data API (ACS) | Yes, free | 50 variables per query; key required on every data query | Nation to block group (ACS 5-year) | No, no key held |
| BLS Public Data API v1 | No | 25 queries a day, 25 series a query, 10 years a query, 50 requests per 10 seconds | National, state, county, metro | Yes |
| BLS Public Data API v2 | Yes, free, renewed annually | 500 queries a day, 50 series, 20 years | Same | No |
| FEMA NFHL map service | No | None published | Mapped U.S. areas | Yes |
| HUD fair market rents, public map layer | No | Service maximum of 1,000 records a query | HUD FMR areas | Yes |
| HUD USER API | Yes, free account and token | Not read | County and metro | No |
| Treasury par yield curve | No | None stated | United States | Yes |
| New York Fed SOFR | No | None stated | United States | Yes |
| FRED API | Yes, free | Not published on pages read; the Terms of Use allow the bank to set limits | Varies by series | No |
| SEC EDGAR data APIs | No, but a declared User-Agent | 10 requests a second | Public companies and funds | Yes, keyless endpoints with a generic agent |

---

## Census Geocoder

- Page: geocoding.geo.census.gov/geocoder/Geocoding_Services_API.html (last updated February 2026).
- Matches U.S. addresses and returns coordinates and Census geographies. Needs a structure number and street name. Coordinates are interpolated along the address range, not surveyed to the parcel.
- Use `benchmark=Public_AR_Current` and `vintage=Current_Current`. The default response lists states, counties, tracts, places and districts; it does not list metropolitan statistical areas.
- Traps: a nearby house number can match; a point near a county or tract line can land on the wrong side; PO boxes, intersections and building names do not match.

## Census Building Permits Survey

- Pages: census.gov/construction/bps and the county files at www2.census.gov/econ/bps/County/ with layout documentation in `cntyasc.pdf`.
- Files: `co<YYYY>a.txt` annual, `co<YYMM>y.txt` year to date, `co<YYMM>c.txt` current month. Records by 1 unit, 2 units, 3 and 4 units, and 5 or more units; buildings, units and valuation, with and without imputation.
- Traps: new privately owned residential construction only; permits are authorizations, not starts; valuation is what the permit reports; imputed estimates include places that did not respond; a county can be absent or its code can change; the Census Bureau announced a place-level file format change on November 25, 2026, which does not affect the county files used here.

## Census Data API (American Community Survey)

- Pages: census.gov/data/developers (Terms of Service, Query Limits, ACS 5-year data set notes).
- A key is required on all data queries. Verified: a request without a key is redirected to a missing-key page. Request a free key at api.census.gov/data/key_signup.html. This pack does not hold one, so its ACS path is not live-tested.
- Required notice with products built on the API: "This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau." The terms also bar identifying any individual, household, business or entity, and bar implying Census endorsement.
- Vintage: the data set notes listed ACS 5-year data for 2009 to 2024 when read on 2026-12-24. The tool tries the newest likely year first and falls back.
- Traps: margins of error are at 90 percent confidence; sentinel values stand in for data (see the Interpretation Guide); the 5-year product is the only one with tract coverage; dollar values are inflation-adjusted to the final year.

## BLS Public Data API

- Pages: bls.gov/developers/api_faqs.htm and bls.gov/developers/termsOfService.htm.
- v1 needs no key. v2 needs free registration and offers higher limits and calculations.
- A 429 means a limit was hit. Required statement with data: "BLS.gov cannot vouch for the data or analyses derived from these data after the data have been retrieved from BLS.gov." Cite the access date. Do not alter content while naming BLS as the source. Do not use the BLS logo.
- Series used: county LAUS `LAUCN<state><county>00000000<measure>` with measures 03 rate, 04 unemployed, 05 employed, 06 labor force; CPI-U all items, U.S. city average, not seasonally adjusted, `CUUR0000SA0`.
- Traps: LAUS is by place of residence and monthly; county estimates are model-based; the latest month is often preliminary (footnote code P); a month can be missing (the live pull showed no 2025-10 value for the county series or CPI), so a year-over-year change across it is null.

## FEMA National Flood Hazard Layer

- Pages: fema.gov/flood-maps/national-flood-hazard-layer; service at hazards.fema.gov/arcgis/rest/services/public/NFHL/MapServer.
- Current effective data. Preliminary and pending changes are in separate viewers. For official use, FEMA points to the Map Service Center, the NFHL viewer and FIRMettes.
- Layers used: 28 flood hazard zones, 3 FIRM panels, 22 political jurisdictions.
- Traps: the service sometimes returns an error or resets the connection for a valid request, so the tool retries; sentinel -9999 on elevation, depth and velocity means not available; an empty result is not evidence of low risk; geocoded points are interpolated.

## HUD Fair Market Rents

- Page: huduser.gov/portal/datasets/fmr.html. FMRs are estimates of 40th percentile gross rents for standard quality units in a metropolitan area or nonmetropolitan county, used for housing assistance programs, and take effect at the start of the federal fiscal year.
- Keyless path used here: HUD's public ArcGIS layer `Fair_Market_Rents`. It has no fiscal-year field, and its description names FY2024 coverage while its last-edit date is September 30, 2025, so the year is unverifiable. HUD's page listed FY 2027 and FY 2026 FMR documentation on 2026-12-24. Always confirm the year on the HUD page.
- HUD USER API (`huduser.gov/hudapi/public`) needs an account and bearer token (huduser.gov/portal/dataset/fmr-api.html). Not live-tested here. Its terms page was not read.

## Treasury Par Yield Curve

- Pages: home.treasury.gov Daily Treasury Par Yield Curve Rates, the XML feed, the developer notice on the feed change, and the methodology page.
- The official curve is fitted with a monotone convex method to indicative bid-side quotations for the most recently auctioned securities, obtained by the New York Fed at or near 3:30 PM Eastern. Usually posted by 6:00 PM Eastern each trading day.
- Traps: in the current feed structure a missing value has no XML tag, so code must check for the tag; a morning pull shows the prior trading day; par yields are not loan rates.

## New York Fed SOFR

- Pages: newyorkfed.org/markets/reference-rates/sofr, the Markets API at markets.newyorkfed.org/api/rates/secured/, and the Terms of Use at newyorkfed.org/privacy/termsofuse.
- Published about 8:00 AM Eastern for the prior business day. SOFR averages and the index carry the publication date as their effective date.
- Required notice with reference rate data: the data are subject to the Terms of Use posted at newyorkfed.org; the New York Fed is not responsible for publication by the republisher, does not sanction or endorse any republication, and has no liability for your use. Label any modified content. SOFR data are licensed from DTCC Solutions.
- Trap: overnight SOFR is not Term SOFR and not a SOFR average; term sheets name which one applies.

## FRED

- Pages: fred.stlouisfed.org/docs/api/fred/ and the Terms of Use at fred.stlouisfed.org/docs/api/terms_of_use.html.
- A key is required and is uniquely associated with the registrant. Every user of an application needs their own key. Required notice: "This product uses the FRED API but is not endorsed or certified by the Federal Reserve Bank of St. Louis." Applications for other users must display a link to the terms and tell users that using the application binds them to the terms.
- Some series carry third-party copyright (the notes contain "Copyright"). The user is responsible for the owner's terms.
- Traps: default response format is XML, so request JSON; missing observations come back as "."; the terms bar concealing the application's identity.

## SEC EDGAR

- Pages: sec.gov/edgar/sec-api-documentation and sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data.
- `data.sec.gov` submissions and XBRL APIs need no key. Fair access: a maximum of 10 requests per second, and every automated request must declare a User-Agent with an organization name and contact details. Requests that do not follow this policy may be limited by the SEC.
- Traps: the ticker-to-CIK file on `www.sec.gov` answered HTTP 403 to a generic agent with no contact detail, so a ticker lookup needs a declared agent; the ticker file is not guaranteed accurate; XBRL tags vary by filer, so a missing tag does not mean a missing figure; amounts are as reported and consolidated; filing text is third-party content.

---

## Related

- [Public Data Interpretation Guide](knowledge/public-data-interpretation-guide.md)
- [Market Data Snapshot](skills/market-data/market-data-snapshot.md)

## Research Basis

- [Public Data Source Register Research](research/market-data/public-data-source-register-research.md)
