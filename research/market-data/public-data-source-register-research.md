# Public Data Source Register Research

## Purpose

- Supports `knowledge/public-data-source-register.md`
- Records where each key requirement, limit, required notice and trap in the register came from, and what was verified by live request
- Intended users: maintainers who must re-check the register when a publisher changes terms or endpoints

## U.S.-Only Assumptions

- Geography: U.S. federal and Federal Reserve publishers only.
- Deal type: none; this is source documentation.
- Market assumptions: none.
- Legal and accounting assumptions: source terms are summarized in plain words, not legal advice. Read the linked terms before building on a source.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| Geocoding Services API | U.S. Census Bureau | https://geocoding.geo.census.gov/geocoder/Geocoding_Services_API.html | 2026-02 | 2026-12-24 | Primary government | Keyless; batch limit; interpolation |
| Building Permits Survey and county file layout | U.S. Census Bureau | https://www.census.gov/construction/bps/ ; https://www2.census.gov/econ/bps/Documentation/cntyasc.pdf | n.d.; 2022-02-09 | 2026-12-24 | Primary government | Scope, file names, layout |
| Census API Terms of Service | U.S. Census Bureau | https://www.census.gov/data/developers/about/terms-of-service.html | n.d. | 2026-12-24 | Primary government | Notice; no identifying entities |
| Query Limits | U.S. Census Bureau | https://www.census.gov/data/developers/guidance/api-user-guide.Query_Limits.html | 2026-05-14 | 2026-12-24 | Primary government | Key required; 50 variables |
| Key signup | U.S. Census Bureau | https://api.census.gov/data/key_signup.html | n.d. | 2026-12-24 | Primary government | Where a free key is requested (page reachable; form not used) |
| BLS API FAQs | U.S. Bureau of Labor Statistics | https://www.bls.gov/developers/api_faqs.htm | 2023-08-30 | 2026-12-24 | Primary government | v1 and v2 limits |
| BLS API Terms of Service | U.S. Bureau of Labor Statistics | https://www.bls.gov/developers/termsOfService.htm | n.d. | 2026-12-24 | Primary government | Statement and conduct terms |
| National Flood Hazard Layer | FEMA | https://www.fema.gov/flood-maps/national-flood-hazard-layer | 2025-04-03 | 2026-12-24 | Primary government | Current effective data; viewers |
| NFHL MapServer | FEMA | https://hazards.fema.gov/arcgis/rest/services/public/NFHL/MapServer | live service | 2026-12-24 | Primary government | Layer list and limits |
| HUD Fair Market Rents | HUD USER | https://www.huduser.gov/portal/datasets/fmr.html | n.d. | 2026-12-24 | Primary government | Definition; FY listings |
| HUD USER FMR API | HUD USER | https://www.huduser.gov/portal/dataset/fmr-api.html | n.d. | 2026-12-24 | Primary government | Token required |
| Treasury yield curve methodology | U.S. Department of the Treasury | https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics/treasury-yield-curve-methodology | 2025-02-18 | 2026-12-24 | Primary government | Inputs, timing |
| Treasury developer notice | U.S. Department of the Treasury | https://home.treasury.gov/developer-notice-xml-changes | n.d. | 2026-12-24 | Primary government | Missing-value tag behavior |
| New York Fed SOFR and Terms of Use | Federal Reserve Bank of New York | https://www.newyorkfed.org/markets/reference-rates/sofr ; https://www.newyorkfed.org/privacy/termsofuse | n.d.; 2023-06-09 | 2026-12-24 | Primary central bank | Timing; required notice |
| FRED API and Terms of Use | Federal Reserve Bank of St. Louis | https://fred.stlouisfed.org/docs/api/fred/ ; https://fred.stlouisfed.org/docs/api/terms_of_use.html | n.d. | 2026-12-24 | Primary central bank | Key; notice; copyright |
| EDGAR APIs and fair access | U.S. Securities and Exchange Commission | https://www.sec.gov/edgar/sec-api-documentation ; https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data | 2025-04-08; 2026-11-20 | 2026-12-24 | Primary government | Limits; User-Agent rule |

## Key Findings

- Verified by live request on 2026-12-24: the Census Data API redirects an unkeyed request to a missing-key page; FRED returns HTTP 400 for a missing key; the SEC ticker file answers 403 to a generic agent while data.sec.gov answers 200; the NFHL service sometimes answers a valid query with an error; the BLS v1 API answers keyless.
- Not verified live: Census ACS, HUD USER API, FRED, BLS v2 (all key-gated; the pack holds no keys by policy).
- Every required notice in the register was copied from the publisher page that states it, not from memory.

## Benchmark and Formula Decisions

- The register lists a limit only if a page states it. Where no limit is published, the register says so, and the tool throttles anyway.
- Source order of authority when pages disagree: the data service's own response over a documentation page; a documentation page over a third-party summary.

## Conflicting Source Resolution

- The HUD layer's description (FY2024 coverage) conflicts with its edit date and with HUD's page listing newer fiscal years. The register records the conflict and does not pick a year.
- The Census Bureau's page on ACS annotation values replaced two meanings assumed earlier in this build (-222222222 and -333333333 are margin-of-error codes; -555555555 means a controlled estimate whose margin may be treated as zero); the register and code follow the page.

## Edge Cases and Red Flags

- Publisher pages change; a dated page can lag the service.
- Some pages (fema.gov, sec.gov, bls.gov) refuse plain scripted requests; they were read through a page fetcher, while the tool itself calls only data endpoints with its own declared agent.
- HUD's API terms page was empty to a scripted request and was not read.

## Open Questions

- Rate limits for the geocoder, FEMA, HUD layer, Treasury and New York Fed are unpublished on the pages read.
- Standard asks 10 or more sources with at least 3 primary. This note lists 16 entries, all primary.
