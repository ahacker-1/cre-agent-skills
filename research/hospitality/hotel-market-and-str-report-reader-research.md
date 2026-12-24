# Research Note: Hotel Market and STR Report Reader

## Purpose

Support the skill that reads a hotel's benchmarking report and market data: KPI and index definitions, comp set tests, seasonality, trailing-period conventions, and the bridge from trailing performance to an underwriting year.

## U.S.-Only Assumptions

U.S. hotels only (full service, select service, limited service, extended stay, resort). Rating agency criteria are the U.S. and Canadian sections. Short-term rentals and casinos are out of scope. STR / CoStar benchmark data is licensed; this note uses only published definitions and press releases, and every numeric example is synthetic.

Source count: 15 sources, of which 14 are primary or publisher-origin (standards bodies, SEC filings, rating agencies, regulators, peer-reviewed or publisher research). Law firm articles, broker guides, and vendor pages are labeled secondary in the table. Access date for every source: 2026-12-24.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| [S01] STR Benchmark Glossary | CoStar (STR) | https://www.costar.com/products/str-benchmark/resources/glossary | undated (page read 2026-12-24) | 2026-12-24 | Standard / publisher definitions | Occupancy, ADR, RevPAR, MPI, ARI, RGI, flow-through, flex, GOPPAR, comp set, full service (F&B above 5% of total revenue) and limited service (below 5%). |
| [S46] Profit and Loss Glossary | STR (CoStar) | https://str.com/sites/default/files/profit-and-loss-glossary.pdf | 2020 | 2026-12-24 | Standard / publisher definitions | Rooms revenue net of rebates and discounts; full service hotels report F&B above 5% of total revenue. |
| [S16] U.S. hotels report first full-year occupancy, RevPAR declines since 2020 | CoStar (STR) | https://www.costar.com/products/str-benchmark/resources/press-releases/us-hotels-report-first-full-year-occupancy-revpar | 2026-01-20 | 2026-12-24 | Publisher press release | 2025 U.S. occupancy 62.3%, ADR $160.54, RevPAR $100.02. |
| [S15] What the K-LOC Index Tells Us About Lodging CMBS Credit | KBRA (KCP) | https://go.kbra.com/rs/558-LIP-706/images/Beyond%20Delinquency-Lodging.pdf | 2026-12-15 | 2026-12-24 | Rating agency commentary | Lodging K-LOC 26.6% to 27% in Aug 2026 vs 80.1% in Feb 2021; selective stress; 25% of October lodging maturities defaulted; CBRE RevPAR forecast and supply note. |
| [S11] CMBS Global Property Evaluation Methodology | S&P Global Ratings | https://www.spglobal.com/ratings/en/regulatory/article/-/view/type/HTML/id/3448479 | 2025-08-21 | 2026-12-24 | Rating agency criteria | TTM basis for lodging; greater of market and contractual management fee; hotel FF&E reserve 4% to 5% full service, 5% to 6% limited service. |
| [S13] U.S. and Canadian Multiborrower CMBS Rating Criteria (effective 2026-01-30 to 2026-07-22) | Fitch Ratings | https://assets.fitchratings.com/downloadFile?reportType=report&sfReport=false&slug=structured-finance%2Fus-canadian-multiborrower-cmbs-rating-criteria-30-01-2026 | 2026-01-30 | 2026-12-24 | Rating agency criteria | Hotels use lesser of TTM or sustainable revenue; no full credit to PIP-based pro forma; management fee higher of contract and market, 3% to 6% of EGI; hotel replacement minimum 5% of revenue; lockbox treatment. A later version dated 2026-07-22 exists but its body text was not retrievable. |
| [S19] Guide to Hotel Management Contracts 2020 (excerpt) | HVS | https://hvs.com/PaidPublications/Samples/Excerpts_HVS%20Guide%20to%20Hotel%20Management%20Contracts%202020.pdf | 2020 | 2026-12-24 | Industry research | Performance test commencement year (year 4 most common, 39%), collective test 79%, excusable events. |
| [S20] Hotel Management Handbook, United States | DLA Piper | https://www.dlapiperintelligence.com/hotelmanagement/countries/handbook.pdf?c=US | 2021-02-09 | 2026-12-24 | Law firm guide | Term ranges, base fee ranges, incentive subordination, two-prong performance test 80% to 95%, termination on sale, ROFO, Maryland law. |
| [S40] Hotel Occupancy: Is the Three-Year Stabilization Assumption Justified? (O'Neill) | Cornell Hospitality Quarterly (SAGE) | https://journals.sagepub.com/doi/10.1177/1938965510393733 | 2011-02-04 | 2026-12-24 | Peer-reviewed journal | 3,699 hotels; supports three-year build-up with variation by hotel type and location. |
| [S44] Market Study for Full-service Hotels (HVS / Matrix, proposed hotel) | HVS | https://media.modbee.com/static/blc2000/mohotelstudy.pdf | undated | 2026-12-24 | Industry research (project document) | Three-year ramp-up assumption; stabilized occupancy definition; ADR discounting before stabilization. |
| [S45] Evolution of Hotel Management Agreements and Rise of Alternative Agreements (Sen) | HVS | https://www.hvs.com/Print/Evolution-of-Hotel-Management-Agreements-and-Rise-of-Alternative-Agreements?id=8899 | undated | 2026-12-24 | Industry research (Middle East sample) | Performance tests start once stabilized, 3 to 4 years after opening; thresholds 85% to 95%. |
| [S32] CMBS Delinquency Rate Falls 14 Basis Points to 7.73% in November 2026 | Trepp | https://www.trepp.com/trepptalk/cmbs-delinquency-rate-falls-14-basis-points-to-7.73-in-november-2026 | 2026-12-01 | 2026-12-24 | Industry research | Lodging delinquency 5.94%, unchanged. |
| [S34] CREFC November 2026 Monthly CMBS Loan Performance Report | CRE Finance Council | https://www.crefc.org/cre/cre/content/News/Items/Research_and_Data/2026/CREFCs_November_2026_Monthly_CMBS_Loan_Performance_Report_12_21_26.aspx | 2026-12-21 | 2026-12-24 | Trade body | Lodging special servicing 9.98%. |
| [S18] 2026 United States Hotel Development Cost Survey | HVS | https://www.hvs.com/Print/HVS-US-Hotel-Development-Cost-Survey-2026?id=10509 | 2026-07 | 2026-12-24 | Industry research | Median cost per room by product type from 2025 project budgets; survey caveats. |
| [S17] Trends and Applications of Capitalization Rates and Room Revenue Multipliers for Limited-Service Hotels | HVS | https://www.hvs.com/article/10124-trends-and-applications-of-capitalization-rates-and-room-revenue-multipliers-for-limited-service-hotels | 2025-03-12 | 2026-12-24 | Industry research | Cap rate defined on EBITDA less replacement reserve; non-stabilized hotels need adjustment; direct cap, multiplier, DCF. |

## Key Findings

Source IDs in parentheses, such as (S01), refer to the bracketed IDs in the first column of the source table.

- Definitions come from the publisher: occupancy = rooms sold / rooms available; ADR = room revenue / rooms sold; RevPAR = room revenue / rooms available; MPI, ARI, RGI are subject-to-set ratios x 100 with 100 as fair share (S01). RGI = MPI x ARI / 100 follows algebraically from RevPAR = ADR x occupancy and is used as a check.
- STR's profit and loss glossary defines Rooms revenue as net of rebates and discounts (S46), and the benchmark glossary defines Total Revenue to include other departments and miscellaneous revenue such as resort fees and cancellation fees (S01). This is the reason the skill requires a reconciliation of report revenue to the books before using the index.
- A hotel is full service in STR Benchmark when F&B is above 5% of total revenue and limited service when below 5% (S01).
- Lenders analyze lodging on a trailing 12-month basis because seasonality makes partial years unrepresentative (S11). Fitch uses the lesser of TTM or sustainable revenue for hotels (S13).
- Performance tests commonly use a percentage of budgeted GOP and a percentage of comp set RevPAR, typically 80% to 95% (S20). HVS's 2020 excerpt shows year 4 as the most common test start (39%) and collective GOP plus RevPAR tests at 79% of its sample, and says tests are not exercisable when a comp set hotel closes, among other excused events (S19). An HVS Middle East sample says tests start once the hotel is stabilized, 3 to 4 years from opening (S45); its geography limits its weight.
- A study of 3,699 hotels that opened in the prior cycle found support for a three-year build-up with variation by type and location (S40). An HVS proposed-hotel market study uses a three-year ramp and defines stabilized occupancy as the level over the remaining economic life excluding abnormal conditions (S44).
- Dated market context: 2025 U.S. occupancy 62.3%, ADR $160.54, RevPAR $100.02, first annual occupancy and RevPAR decline since 2020 (S16). KBRA, 2026-12-15, calls lodging credit stress selective, cites a CBRE forecast of 2026 RevPAR growth of about 5.2% for luxury versus 0.7% for midscale, and a CBRE expectation of inventory growth below 1% a year for three years (S15).
- Trepp lodging CMBS delinquency was 5.94% in November 2026 versus 6.17% a year earlier (S32, S33); CREFC reports lodging special servicing at 9.98% (S34). Used as dated context only.
- HVS notes direct capitalization and rooms revenue multipliers rely on one year of performance, so non-stabilized hotels need adjustments (S17), which is why the skill requires a base period choice and a bridge.

## Benchmark and Formula Decisions

- Base period is TTM, matching lender practice (S11, S13). Forward periods require a bridge with a status for each driver.
- ADR and RevPAR aggregation: revenue-weighted. The synthetic example shows a simple average of monthly ADRs understating annual ADR by $1.35 ($165.67 vs $167.02).
- No numeric threshold is set for a 'good' RGI. The only fixed reference is 100 (fair share). Performance-test percentages are quoted as published ranges, not as targets.
- No national benchmark is a default. National figures are shown with date and source.

## Conflicting Source Resolution

- Franchise and management test percentages: DLA Piper says 80% to 95% (S20); the HVS Middle East sample says 85% to 95% (S45). The skill quotes the U.S. DLA Piper range and notes the HVS sample's limits.
- Test start year: DLA Piper does not give a year; HVS 2020 excerpt says year 4 is most common (S19), and the Middle East sample says 3 to 4 years (S45). The skill says 'around year 3 or 4'.

## Edge Cases and Red Flags

- Comp set changes and closures distort RGI and also affect performance tests.
- A new or renovated hotel has transitional indices; do not capitalize them.
- Resort fees and loyalty accounting changes in USALI 12th can shift revenue between lines; reconcile.
- Rooms out of service for renovation change rooms available; confirm the report's convention.
- Seasonal hotels need monthly data; annual-only data cannot test trough coverage.

## Open Questions

- STR / CoStar data licensing terms differ by contract; the repo assumes the user holds a valid license and uses only minimal excerpts.
- Whether the current STR report layout changed in 2026 after the CoStar rebranding was not checked.
- Local supply pipeline data requires a local source; none is cited.
