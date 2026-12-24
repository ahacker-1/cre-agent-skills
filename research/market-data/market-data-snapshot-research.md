# Market Data Snapshot Research

## Purpose

- Supports `skills/market-data/market-data-snapshot.md`
- Records the sources, limits and live-test evidence behind the location, labor, CPI, permit, HUD rent and ACS sections of the snapshot
- Intended users: analysts who want sourced public figures for a U.S. address before writing a market study

## U.S.-Only Assumptions

- Geography: United States, Puerto Rico and Island Areas for the geocoder; U.S. counties and tracts for everything else.
- Deal type: any U.S. property type for the labor, CPI and permit figures; residential rent for the HUD and ACS figures.
- Market assumptions: county data stands in for a submarket only as a starting reference. The skill says so and sends the user to the asset-type market study for a verdict.
- Legal and accounting assumptions: none of this is legal, appraisal or investment advice. Source terms require notices, listed in the Source Register.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| Geocoding Services API | U.S. Census Bureau | https://geocoding.geo.census.gov/geocoder/Geocoding_Services_API.html | 2026-02 (last updated) | 2026-12-24 | Primary government | Keyless; needs structure number and street name; batch limit 10,000; coordinates interpolated |
| Census API Terms of Service | U.S. Census Bureau | https://www.census.gov/data/developers/about/terms-of-service.html | n.d. | 2026-12-24 | Primary government | Required not-endorsed notice; bars identifying individuals, households, businesses or entities |
| Query Limits | U.S. Census Bureau | https://www.census.gov/data/developers/guidance/api-user-guide.Query_Limits.html | 2026-05-21 | 2026-12-24 | Primary government | 50 variables per query; key required on every data query |
| Notes on ACS Estimate and Annotation Values | U.S. Census Bureau | https://www.census.gov/data/developers/data-sets/acs-1year/notes-on-acs-estimate-and-annotation-values.html | 2026-07-20 | 2026-12-24 | Primary government | Sentinel codes and meanings |
| Using 1-Year or 5-Year ACS Data | U.S. Census Bureau | https://www.census.gov/programs-surveys/acs/guidance/estimates.html | 2026-10-28 | 2026-12-24 | Primary government | 5-year covers 60 months, all areas; 1-year needs 65,000 or more population |
| Understanding and Using ACS Data, ch. 7 | U.S. Census Bureau | https://www.census.gov/content/dam/Census/library/publications/2020/acs/acs_general_handbook_2020_ch07.pdf | 2020-09 | 2026-12-24 | Primary government | Margins of error at 90 percent confidence; standard error = margin / 1.645 |
| Building Permits Survey | U.S. Census Bureau | https://www.census.gov/construction/bps/ | n.d. | 2026-12-24 | Primary government | Scope: new privately owned residential construction; annual 2025 data released 2026-05-14; place-level file change 2026-11-25 |
| County file layout (cntyasc.pdf) | U.S. Census Bureau | https://www2.census.gov/econ/bps/Documentation/cntyasc.pdf | 2022-02-09 | 2026-12-24 | Primary government | Column layout of the county files |
| BLS Public Data API FAQs | U.S. Bureau of Labor Statistics | https://www.bls.gov/developers/api_faqs.htm | 2023-08-30 | 2026-12-24 | Primary government | v1 and v2 limits; 429 on excess |
| BLS API Terms of Service | U.S. Bureau of Labor Statistics | https://www.bls.gov/developers/termsOfService.htm | n.d. | 2026-12-24 | Primary government | Required statement; cite access date; no logo; no altered content under BLS name |
| LAUS Overview | U.S. Bureau of Labor Statistics | https://www.bls.gov/lau/lauov.htm | 2025-03-17 | 2026-12-24 | Primary government | County estimates built with the Handbook method from several sources |
| HUD Fair Market Rents page | HUD USER | https://www.huduser.gov/portal/datasets/fmr.html | n.d. | 2026-12-24 | Primary government | FMR = 40th percentile gross rents; FY 2027 and FY 2026 documentation listed |

## Key Findings

- The Census Data API now requires a key on every data query. Verified live: an unkeyed ACS request is redirected to a missing-key page. The ACS section is therefore optional and its code path is not live-tested.
- The keyless sources worked end to end. Live run 2026-12-24 for 600 Biscayne Blvd, Miami, FL 33132: matched address, county Miami-Dade (12086), tract 12086003710; unemployment rate 1.5 percent for 2026-11 (21,470 of 1,434,315, recomputed 1.50 percent); county permits 16,535 units in 2025 and 10,608 in 2024; HUD 2-bedroom FMR 2,436. For 20 W 34th St, New York, NY 10001 (matched ZIP 10118): New York County unemployment 4.5 percent (preliminary, 2026-10); permits 2,984 units in 2025 and 4,467 in 2024; HUD 2-bedroom FMR 2,910.
- Latest period differs by source and county (Miami-Dade 2026-11, New York County 2026-10). The output reports periods, never "latest" alone.
- BLS had no value for 2025-10 for the county series or CPI, so a 12-month change that spans that month must be null. The tool returns null with a reason for the county series; CPI for 2026-11 compares to 2025-11, which was published (3.68 percent).
- The HUD public layer has no fiscal-year field, so the year cannot be confirmed from the data. The tool attaches an unverified-year note to every rent.

## Benchmark and Formula Decisions

- Recompute the unemployment rate from its parts as a check; a mismatch beyond rounding means the series are from different periods.
- CPI 12-month change = (index / index 12 months earlier - 1) x 100; shown to two decimals.
- Permit total = sum of units across the four structure groups, from the with-imputation columns; the reported-only columns are shown beside it.
- Standard error = margin of error / 1.645 (90 percent level), shown to help users judge tract estimates.

## Conflicting Source Resolution

- The HUD layer's description says FY2024 coverage while its last edit date is 2025-09-30, and HUD's page lists FY 2027 and FY 2026 documentation. These cannot be reconciled from the layer; the skill reports the figure and tells the user to confirm the year.
- BLS v1 limit pages describe 25 queries a day; the tool puts every series in one request, so one snapshot costs one query.

## Edge Cases and Red Flags

- Address matches that differ in house number; points near county or tract lines.
- County permit files can omit a county; the tool returns null with that reason.
- Preliminary BLS months can be revised.
- Counties with fewer than the sample needed return ACS sentinels instead of values.

## Open Questions

- The ACS path has not run against the live API (no key held). A first run by a keyed user is the proof.
- Rate limits for the Census geocoder, FEMA, HUD layer, Treasury and New York Fed are not published on the pages read; the tool throttles per host and retries politely.
- Standard asks 10 or more sources with at least 3 primary. This note lists 12, all primary government sources; no secondary commentary was added to pad the count.
