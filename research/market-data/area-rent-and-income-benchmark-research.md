# Area Rent and Income Benchmark Research

## Purpose

- Supports `skills/market-data/area-rent-and-income-benchmark.md`
- Records what HUD fair market rents and ACS rent and income figures mean, their vintages and limits, and the guardrails that keep the skill at the area level
- Intended users: multifamily analysts checking a rent assumption against public area benchmarks

## U.S.-Only Assumptions

- Geography: U.S. HUD FMR areas and Census tracts and counties.
- Deal type: residential rental property.
- Market assumptions: HUD rents are 40th percentile program benchmarks, not market rents.
- Legal and accounting assumptions: not fair housing, appraisal or financing advice. Never an applicant, tenant or household test.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| HUD Fair Market Rents (40th Percentile Rents) | HUD USER | https://www.huduser.gov/portal/datasets/fmr.html | n.d. | 2026-12-24 | Primary government | Definition; effective at start of the fiscal year; FY 2027 and FY 2026 documentation listed |
| HUD USER FMR and Income Limits API | HUD USER | https://www.huduser.gov/portal/dataset/fmr-api.html | n.d. | 2026-12-24 | Primary government | Account and bearer token required; county entity id = state + county + 99999 |
| Fair_Market_Rents feature layer | HUD (public ArcGIS service) | https://services.arcgis.com/VTyQ9soqVukalItT/arcgis/rest/services/Fair_Market_Rents/FeatureServer/0 | live service | 2026-12-24 | Primary government (service metadata) | Fields FMR_CODE, FMR_AREANAME, FMR_0BDR to FMR_4BDR; no fiscal-year field |
| Using 1-Year or 5-Year ACS Data | U.S. Census Bureau | https://www.census.gov/programs-surveys/acs/guidance/estimates.html | 2026-10-28 | 2026-12-24 | Primary government | 5-year product covers all areas, 60 months |
| Understanding and Using ACS Data, ch. 7 | U.S. Census Bureau | https://www.census.gov/content/dam/Census/library/publications/2020/acs/acs_general_handbook_2020_ch07.pdf | 2020-09 | 2026-12-24 | Primary government | 90 percent confidence; standard error = margin / 1.645 |
| Notes on ACS Estimate and Annotation Values | U.S. Census Bureau | https://www.census.gov/data/developers/data-sets/acs-1year/notes-on-acs-estimate-and-annotation-values.html | 2026-07-20 | 2026-12-24 | Primary government | Sentinel values |
| Census API Terms of Service | U.S. Census Bureau | https://www.census.gov/data/developers/about/terms-of-service.html | n.d. | 2026-12-24 | Primary government | Required notice; no identifying individuals or households |
| Query Limits | U.S. Census Bureau | https://www.census.gov/data/developers/guidance/api-user-guide.Query_Limits.html | 2026-05-14 | 2026-12-24 | Primary government | Key required; 50 variables per query |

## Key Findings

- HUD defines FMRs as estimates of 40th percentile gross rents for standard quality units in a metro area or nonmetropolitan county, for program use. Gross means rent plus utilities.
- Live pull 2026-12-24 at the Miami test address (Miami-Miami Beach-Kendall, FL HUD Metro FMR Area): 1,828 / 1,995 / 2,436 / 3,127 / 3,613 for studio to 4 bedrooms. New York test address (New York, NY HUD Metro FMR Area): 2,529 / 2,655 / 2,910 / 3,644 / 3,959.
- The public layer's year cannot be verified: its description names FY2024 coverage, its last-edit date is 2025-09-30, and HUD's page lists FY 2027 and FY 2026 documentation. The skill requires the user to confirm the fiscal year.
- Income limits are available only through the token API or the HUD website. The skill reports them only as area thresholds and does not apply them to any person.
- Census sentinels become null with a reason. Controlled estimates carry a margin that Census says may be treated as zero.
- The ACS path is synthetic-fixture tested only, because the Census Data API requires a key that this repo does not hold.

## Benchmark and Formula Decisions

- Area rent-to-income = median gross rent x 12 / median household income, from the same geography. Hypothetical tract: 1,850 x 12 / 74,000 = 30.0 percent. Labeled an area ratio of medians.
- Subject versus FMR = subject rent / FMR. Hypothetical: 2,900 / 2,436 = 119.0 percent, a 464 gap. The skill names the basis difference (asking versus 40th percentile gross, utilities).
- Standard error from a published margin = margin / 1.645; hypothetical 143 gives 86.9 and a coefficient of variation of 4.7 percent.

## Conflicting Source Resolution

- ACS median rent (all renter-occupied units that pay rent, mixed tenure lengths) and HUD FMR (40th percentile, standard quality, gross) measure different things and should not be netted against each other; the skill shows them side by side.

## Edge Cases and Red Flags

- Requests to judge a household's affordability or eligibility: declined at the skill level; the pack never scores, ranks or flags an individual or household.
- Tracts with sentinel medians; wide margins; HUD small-area FMR areas that return a list.

## Open Questions

- HUD's API terms page returned no readable content and was not read. The token path is not live-tested.
- Standard asks 10 or more sources with at least 3 primary. This note lists 8, all primary government; below the standard by two. No secondary sources were added to pad. A fair-housing or affordability-metrics reference would be needed if the skill ever moved past area benchmarks, which it should not.
