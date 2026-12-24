# Public Data Interpretation Guide Research

## Purpose

- Supports `knowledge/public-data-interpretation-guide.md`
- Records the definitions and arithmetic behind each interpretation rule in the guide
- Intended users: analysts and maintainers checking that a rule matches its source

## U.S.-Only Assumptions

- Geography: U.S. data only.
- Deal type: general U.S. real estate screening.
- Market assumptions: none.
- Legal and accounting assumptions: not legal, appraisal, engineering, insurance or financing advice.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| Understanding and Using ACS Data, ch. 7 | U.S. Census Bureau | https://www.census.gov/content/dam/Census/library/publications/2020/acs/acs_general_handbook_2020_ch07.pdf | 2020-09 | 2026-12-24 | Primary government | 90 percent margins; SE = margin / 1.645 |
| Using 1-Year or 5-Year ACS Data | U.S. Census Bureau | https://www.census.gov/programs-surveys/acs/guidance/estimates.html | 2026-10-28 | 2026-12-24 | Primary government | 1-year needs 65,000 or more; 5-year covers all areas |
| Notes on ACS Estimate and Annotation Values | U.S. Census Bureau | https://www.census.gov/data/developers/data-sets/acs-1year/notes-on-acs-estimate-and-annotation-values.html | 2026-07-20 | 2026-12-24 | Primary government | Sentinels |
| LAUS Overview | U.S. Bureau of Labor Statistics | https://www.bls.gov/lau/lauov.htm | 2025-03-17 | 2026-12-24 | Primary government | Handbook method for counties |
| Flood Zones glossary | FEMA | https://www.fema.gov/glossary/flood-zones | 2020-07-08 | 2026-12-24 | Primary government | SFHA and zone labels |
| HUD Fair Market Rents | HUD USER | https://www.huduser.gov/portal/datasets/fmr.html | n.d. | 2026-12-24 | Primary government | 40th percentile gross rent |
| Treasury yield curve methodology | U.S. Department of the Treasury | https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics/treasury-yield-curve-methodology | 2025-02-18 | 2026-12-24 | Primary government | Par yield curve |
| Secured Overnight Financing Rate | Federal Reserve Bank of New York | https://www.newyorkfed.org/markets/reference-rates/sofr | n.d. | 2026-12-24 | Primary central bank | Overnight rate; publication timing |
| Building Permits Survey | U.S. Census Bureau | https://www.census.gov/construction/bps/ | n.d. | 2026-12-24 | Primary government | Residential scope |
| Accessing EDGAR Data | U.S. Securities and Exchange Commission | https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data | 2026-11-20 | 2026-12-24 | Primary government | Entity filings; fair access |
| Underwriting Calculations | CRE Agent Skills (this repository) | knowledge/underwriting-calc.md | repository file | 2026-12-24 | Repository reference | DSCR and debt service conventions the rate examples follow |

## Key Findings

- Every arithmetic example in the guide was run in Python on 2026-12-24 and matched: unemployment 43,853 / 967,885 = 4.53 percent; CPI 336.04 / 324.122 - 1 = 3.68 percent; permits 1 + 2 + 0 + 2,981 = 2,984; freeboard 11.5 - 9.0 = 2.5; payment 65,059.35, debt service 780,712.22, constant 7.807 percent, DSCR 1.281; floating interest 728,986.11, DSCR 1.372; rent to income 30.0 percent; 2,900 / 2,436 = 119.0 percent; margin 143 gives SE 86.9, CV 4.7 percent; liabilities to assets 78.0 percent and debt to assets 64.0 percent for the hypothetical entity.
- Values labeled hypothetical are inputs the user would supply (spread, subject rent, tract medians, entity balance sheet). Values labeled with a date came from that day's pulls.

## Benchmark and Formula Decisions

- Standard payment formula, monthly compounding, level payment; debt constant, DSCR and debt yield follow the repository's formulas.
- The 365/360 factor is shown separately so users can see its effect (1.4 percent).

## Conflicting Source Resolution

- None between the sources used. The guide follows the Census annotation page over any remembered sentinel meanings.

## Edge Cases and Red Flags

- A reader applying county or national figures to a submarket or a person.
- Using HUD FMR as market rent; using overnight SOFR where Term SOFR is named.

## Open Questions

- Standard asks 10 or more sources with at least 3 primary. This note lists 11 including one repository reference; 10 are primary.
