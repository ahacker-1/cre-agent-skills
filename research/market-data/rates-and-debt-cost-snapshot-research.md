# Rates and Debt Cost Snapshot Research

## Purpose

- Supports `skills/market-data/rates-and-debt-cost-snapshot.md`
- Records the publishers, definitions, notices and live-test evidence for Treasury par yields, SOFR and FRED, and the arithmetic conventions used in the debt-cost illustrations
- Intended users: analysts testing a financing assumption against dated benchmark rates

## U.S.-Only Assumptions

- Geography: U.S. Treasury and U.S. dollar SOFR only.
- Deal type: fixed-rate loans priced off Treasuries and floating-rate loans indexed to SOFR.
- Market assumptions: spreads, floors, caps and day counts come from the user's term sheet. The skill never supplies a spread.
- Legal and accounting assumptions: not investment, lending or hedging advice.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| Treasury Yield Curve Methodology | U.S. Department of the Treasury | https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics/treasury-yield-curve-methodology | 2025-02-18 | 2026-12-24 | Primary government | Par yield curve, monotone convex fit, indicative bid-side inputs at or near 3:30 PM, posted by about 6:00 PM |
| Developer notice on XML changes | U.S. Department of the Treasury | https://home.treasury.gov/developer-notice-xml-changes | n.d. | 2026-12-24 | Primary government | Old feed retired 2022; new structure omits the tag for a missing value |
| Daily Treasury Par Yield Curve Rates (XML feed) | U.S. Department of the Treasury | https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_yield_curve | live data | 2026-12-24 | Primary government (data) | Tenors 1.5 month to 30 year; latest row 2026-12-23 |
| Secured Overnight Financing Rate | Federal Reserve Bank of New York | https://www.newyorkfed.org/markets/reference-rates/sofr | n.d. | 2026-12-24 | Primary central bank | Published about 8:00 AM Eastern for the prior business day |
| Terms of Use | Federal Reserve Bank of New York | https://www.newyorkfed.org/privacy/termsofuse | 2023-06-09 | 2026-12-24 | Primary central bank | Required reference-rate notice; label modified content; no implied endorsement; SOFR licensed from DTCC Solutions |
| Reference rates API (SOFR and SOFR averages) | Federal Reserve Bank of New York | https://markets.newyorkfed.org/api/rates/secured/sofr/last/2.json | live data | 2026-12-24 | Primary central bank (data) | The documentation page is script-rendered and could not be read; the endpoint was verified by use |
| FRED API | Federal Reserve Bank of St. Louis | https://fred.stlouisfed.org/docs/api/fred/ | n.d. | 2026-12-24 | Primary central bank | Endpoint list; API version 1 series observations |
| FRED API Terms of Use | Federal Reserve Bank of St. Louis | https://fred.stlouisfed.org/docs/api/terms_of_use.html | n.d. | 2026-12-24 | Primary central bank | Notice text; own key; third-party copyright; no concealing identity; terms link for downstream users |

## Key Findings

- Treasury curve on 2026-12-23 (feed and the tool agreed): 1-month 4.35, 2-year 4.86, 10-year 5.03, 30-year 5.42 percent; 10-year minus 2-year 0.17 points. SOFR 2026-12-23 was 4.19 percent with 25th and 75th percentiles 4.17 and 4.25 and volume 3,241 billion dollars; the 30, 90 and 180 day averages were 4.05675, 3.97104 and 3.83746 with a publication date of 2026-12-24.
- Treasury says the curve is usually posted by 6:00 PM Eastern, so a morning pull shows the prior trading day.
- In the current Treasury XML, a missing value has no tag. A test fixture with tags removed confirmed the parser returns null with a reason and never zero.
- FRED returns HTTP 400 "Variable api_key is not set" without a key. FRED is optional and not live-tested.
- The generic outage test (all HTTPS routed to a closed local port) produced two network errors, a skipped FRED section, exit code 3 and JSON naming each failure.

## Benchmark and Formula Decisions

- Payment = P x r / (1 - (1 + r)^-N), with r the annual rate / 12 and N the months. Debt constant = annual debt service / loan. DSCR = NOI / annual debt service, as in the repository's Underwriting Calculations. Debt yield = NOI / loan.
- Floating interest = loan x rate x 365 / 360 for an actual/360 loan; the skill says to follow the term sheet's day count.
- Verified in Python: 10,000,000 at 6.78 percent over 360 months gives 65,059.35 a month, 780,712.22 a year, constant 7.807 percent, DSCR 1.281 at NOI 1,000,000; floating 7.19 percent actual/360 gives 728,986.11, DSCR 1.372.

## Conflicting Source Resolution

- An earlier assumption that Treasury par yields are quoted on a bond-equivalent basis was dropped. The methodology page says the curve is a fitted par yield curve and only says bill inputs correspond to bond equivalent yields, so the tool labels the unit "percent, par yield" with the fitting note.
- The SOFR average endpoint's effective date is the publication date, one business day after the SOFR date it summarizes. Both dates are shown.

## Edge Cases and Red Flags

- Overnight SOFR used where a term sheet names Term SOFR or an average.
- Floors and caps are not in this data.
- Missing Treasury tenors; holiday dates with no row.
- FRED series with third-party copyright.

## Open Questions

- The Markets API documentation page could not be read, and no rate limit was found. The tool makes two requests per run.
- Standard asks 10 or more sources with at least 3 primary. This note lists 8 entries, all primary, and two of them are live data endpoints rather than documents. That is below the standard. Adding the Federal Register or ARRC conventions for Term SOFR would be honest next sources if the skill is extended to Term SOFR.
