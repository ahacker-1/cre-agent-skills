# Buy Box Builder Research

## Purpose

- Supports `skills/deal-sourcing/buy-box-builder.md`
- Provides the structure (hard filters versus weighted criteria), the criteria list, and the fair housing boundary used to draft an acquisition buy box
- Intended users: acquisitions teams without a written buy box or with one that lives in a person's head

## U.S.-Only Assumptions

- Geography: United States. No non-U.S. property or market evidence is used.
- Deal type: acquisitions of multifamily, industrial, flex and similar commercial property; the sample uses garden multifamily and flex.
- Legal and accounting assumptions: none of this is legal, tax, investment, accounting or financing advice. Terms of service, statutes and county rules change; each source below carries the date it was read.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| STAG Industrial Form 10-K, FY2025 | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1479094/000147909426000009/stag-20251231.htm | 2026-02-11 | 2026-12-24 | Primary company filing | Example of a published acquisition strategy and target property profile |
| The Fair Housing Act | U.S. Department of Justice, Civil Rights Division | https://www.justice.gov/crt/fair-housing-act-1 | Updated 2023-06-22 | 2026-12-24 | Primary government | Protected classes under the Fair Housing Act |
| How to Create a Buy Box for CRE Acquisitions | MotionCRE | https://motioncre.com/resources/how-to-create-a-buy-box-for-cre-acquisitions | 2026-07-13 | 2026-12-24 | Vendor-affiliated practitioner guide | Hard kill versus soft flag criteria; exception log; periodic review |
| How to Screen CRE Deals | MotionCRE | https://motioncre.com/resources/how-to-screen-commercial-real-estate-deals | 2026-07-13 | 2026-12-24 | Vendor-affiliated practitioner guide | Short screening checklist |
| Commercial Real Estate Underwriting, step by step | Altrio | https://altrio.com/resources/commercial-real-estate-underwriting | 2026-10-28 | 2026-12-24 | Vendor-affiliated practitioner guide | A handful of numbers from the OM; compute cap on in-place NOI |
| Commercial Real Estate Deal Screening | CREflow | https://creflow.pro/blog/commercial-real-estate-deal-screening | 2026-10-17 | 2026-12-24 | Vendor-affiliated practitioner guide | Pass, watch, advance lanes; record a pass reason. It also suggests tracking which brokers send good fits; this pack deliberately does not |
| Investment Real Estate Buy Box | Coffee Real Estate | https://coffeerealestate.com/investment-real-estate-buy-box/ | 2025-12-18 | 2026-12-24 | Practitioner commentary | Buy box components for investors |
| Appraisal guidance: capitalization rate development | Freddie Mac Multifamily | https://mf.freddiemac.com/docs/appraisal_guidance_capitalization_rates_development.pdf | 2022-06 | 2026-12-24 | Institutional (agency) guidance | T-12 versus pro forma cap rates can differ by roughly 50 to 100 bps or more |
| Inland Real Estate Income Trust prospectus supplement No. 26 | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1528985/000089262615000026/ireit-supp26.htm | 2015-01-30 | 2026-12-24 | Primary company filing | Cap rate = annualized NOI at acquisition / contract purchase price. Read from excerpts |
| Lightstone filing R12 (financial statement note) | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1387061/000182912622006705/R12.htm | 2022 | 2026-12-24 | Primary company filing | Cap rate = NOI including property taxes and management fees on a trailing-12-month basis / price. Read from excerpts |
| SEC correspondence, Retail Opportunity Investments Corp. | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1407623/000117184311001890/filename1.htm | 2011-06-27 | 2026-12-24 | Primary company filing | Cites Appraisal Institute cap rate definitions; NOI year ambiguous. Read from excerpts |
| SEC correspondence, Lightstone Value Plus REIT V | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1387061/000110465910059361/filename1.htm | 2010-11-19 | 2026-12-24 | Primary company filing | Cap rate variant: projected first-12-month NOI over price plus reserves. Read from excerpts |

Source count: 12 listed, of which 6 are primary (government, statute, SEC filing or a platform's own published terms). Where a source was read only through excerpts or a partial page, its Notes cell says so.

## Key Findings

- A published buy box looks like a short statement of property profile, size and market focus. STAG Industrial's FY2025 10-K describes its acquisition strategy in terms of the property types and characteristics it targets, which is the kind of criteria this skill drafts (S39).
- Practitioner guides separate criteria that disqualify a deal outright from those that only lower its appeal, recommend an exceptions log and a scheduled review (S40, S44). They are vendor-affiliated, so only the structure is used and no threshold is taken from them.
- The cap-rate criterion has to name its NOI basis. SEC filings define cap rate differently (annualized NOI at acquisition over price in S37; trailing 12-month NOI including taxes and management fees in S38; projected first-12-month NOI over price plus reserves in S36), and Freddie Mac Multifamily's appraisal guidance notes that T-12 and pro forma cap rates can differ materially (S34).
- The Department of Justice's Fair Housing Act page lists the protected classes; buy-box criteria for residential property should come from property and market fundamentals and should not use those classes or proxies for them (S30).
- One practitioner guide suggests tracking which brokers send good fits (S43). This pack does not do that: this repository's directory policy bars scoring, ranking or flagging a named individual, and a broker tally is a profile of people. Criteria apply to properties.

## Benchmark and Formula Decisions

- Weights sum to 100 and are shown in a table: a convention chosen so each point of weight is one percent of the score; no source prescribes it.
- Bands of 100, 50 and 0 points are a convention for readability. A buyer may use finer bands.
- Minimum coverage of 70%, advance at 65, watch at 45, a 10 basis point cap tolerance, a 5% price window and a 3% size window are unsourced starting conventions. They are labeled editable in the skill.
- The sensitivity example was verified by running Python: weights 30, 20, 10, 15, 15, 10 on points 50, 50, 100, 100, 100, 100 give 75.0; weights 20, 20, 10, 25, 15, 10 give 80.0.

## Conflicting Source Resolution

- Practitioner guides disagree on how many criteria a buy box should carry; none gives evidence. The skill's five to eight criteria is a readability convention.
- S43 recommends source tracking; the pack does not follow it for the reason above.

## Edge Cases and Red Flags

- A buy box with a price band but no size band lets very small or very large deals through.
- A criterion on tenants' or residents' characteristics: refer to counsel.
- A buyer whose past decisions contradict its stated box: record both and let the owner decide.
- Hard filters that depend on data brokers do not usually provide, such as precise occupancy basis.

## Open Questions

- No primary source gives a recommended number of criteria or weight scheme for a buy box; counsel and the buyer's investment committee decide.
- The pack does not test buy boxes on non-U.S. property.
