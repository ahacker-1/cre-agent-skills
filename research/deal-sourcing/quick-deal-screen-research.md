# Quick Deal Screen Research

## Purpose

- Supports `skills/deal-sourcing/quick-deal-screen.md`
- Provides the source basis for the screen's figures: implied cap rate, in-place versus pro forma, screen-adjusted NOI and the tax-reassessment caution
- Intended users: acquisitions teams that need a five-minute pass before underwriting

## U.S.-Only Assumptions

- Geography: United States. No non-U.S. figures are used.
- Deal type: first-pass screening of commercial property deals against a buyer's criteria.
- Legal and accounting assumptions: none of this is legal, tax, investment, accounting or financing advice. Terms of service, statutes and county rules change; each source below carries the date it was read.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| Appraisal guidance: capitalization rate development | Freddie Mac Multifamily | https://mf.freddiemac.com/docs/appraisal_guidance_capitalization_rates_development.pdf | 2022-06 | 2026-12-24 | Institutional (agency) guidance | T-12 versus pro forma cap rates can differ by roughly 50 to 100 bps or more |
| SEC correspondence, Retail Opportunity Investments Corp. | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1407623/000117184311001890/filename1.htm | 2011-06-27 | 2026-12-24 | Primary company filing | Cites Appraisal Institute cap rate definitions; NOI year ambiguous. Read from excerpts |
| SEC correspondence, Lightstone Value Plus REIT V | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1387061/000110465910059361/filename1.htm | 2010-11-19 | 2026-12-24 | Primary company filing | Cap rate variant: projected first-12-month NOI over price plus reserves. Read from excerpts |
| Inland Real Estate Income Trust prospectus supplement No. 26 | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1528985/000089262615000026/ireit-supp26.htm | 2015-01-30 | 2026-12-24 | Primary company filing | Cap rate = annualized NOI at acquisition / contract purchase price. Read from excerpts |
| Lightstone filing R12 (financial statement note) | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1387061/000182912622006705/R12.htm | 2022 | 2026-12-24 | Primary company filing | Cap rate = NOI including property taxes and management fees on a trailing-12-month basis / price. Read from excerpts |
| STAG Industrial Form 10-K, FY2025 | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1479094/000147909426000009/stag-20251231.htm | 2026-02-11 | 2026-12-24 | Primary company filing | Example of a published acquisition strategy and target property profile |
| How to Create a Buy Box for CRE Acquisitions | MotionCRE | https://motioncre.com/resources/how-to-create-a-buy-box-for-cre-acquisitions | 2026-07-13 | 2026-12-24 | Vendor-affiliated practitioner guide | Hard kill versus soft flag criteria; exception log; periodic review |
| How to Screen CRE Deals | MotionCRE | https://motioncre.com/resources/how-to-screen-commercial-real-estate-deals | 2026-07-13 | 2026-12-24 | Vendor-affiliated practitioner guide | Short screening checklist |
| Commercial Real Estate Underwriting, step by step | Altrio | https://altrio.com/resources/commercial-real-estate-underwriting | 2026-10-28 | 2026-12-24 | Vendor-affiliated practitioner guide | A handful of numbers from the OM; compute cap on in-place NOI |
| Commercial Real Estate Deal Screening | CREflow | https://creflow.pro/blog/commercial-real-estate-deal-screening | 2026-10-17 | 2026-12-24 | Vendor-affiliated practitioner guide | Pass, watch, advance lanes; record a pass reason. It also suggests tracking which brokers send good fits; this pack deliberately does not |
| Change in Ownership FAQ | California State Board of Equalization | https://www.boe.ca.gov/proptaxes/faqs/changeinownership.htm | Page copyright 2026 | 2026-12-24 | Primary government | Proposition 13 reassessment to market value on a change in ownership |
| Call for Offers (glossary) | PropRise | https://www.proprise.ai/primer/glossary/call-for-offers | 2026 | 2026-12-24 | Vendor glossary | Deadline for all buyers' proposals; early responders may get informal guidance; off-market runs one buyer at a time with less price transparency |

Source count: 12 listed, of which 6 are primary (government, statute, SEC filing or a platform's own published terms). Where a source was read only through excerpts or a partial page, its Notes cell says so.

## Key Findings

- A screen compares a few numbers read from the offering and computed on in-place NOI (S42). Practitioner screening guides use short checklists and pass, watch and advance lanes with a recorded pass reason (S41, S43); the lane names and the criterion-level pass reason follow that idea. S43 also suggests broker tracking, which is not adopted.
- Going-in cap rate must be defined by its NOI basis (S34 to S38).
- On a sale, some jurisdictions reassess to market value: California's Board of Equalization explains the change-in-ownership reassessment under Proposition 13 (S29). The reassessment haircut in the adjusted view is therefore a user input, replaced by the assessor's own method when known.
- A published acquisition strategy shows what a buyer's profile looks like (S39).
- The off-market and call-for-offers vocabulary is from a vendor glossary (S45).

## Benchmark and Formula Decisions

- Score = sum(weight x points) over known criteria / sum(weight) over known criteria; coverage = known weight / total weight. Unknown criteria are excluded, never zero and never average; both choices are conventions to avoid penalizing a deal for missing data and to avoid inventing a value.
- Verified by Python on the sample buy box: Willow Terrace scores 75.0 (50, 50, 100, 100, 100, 100 on weights 30, 20, 10, 15, 15, 10); with the 7.2% pro forma cap it would score 90.0; Halloran Yards scores 37.5; the flex building 72.5 (lane REQUEST INFO, because its stated cap does not reconcile); Fairmont Court versions 67.5 and 75.0.
- Adjusted NOI example verified by Python: 536,900 - 19,500 - 30,000 = 487,400; adjusted cap 5.356%; loan at a 65% loan-to-value of $9,100,000 = $5,915,000; debt yield 487,400 / 5,915,000 = 8.24%. The $250 per unit, $30,000 and 65% are placeholders.
- Thresholds (70, 65, 45) are unsourced conventions.

## Conflicting Source Resolution

- Sources define cap rate differently; the skill states its own definition and uses it for every deal so deals are comparable.
- Vendor guides give different checklists; none supplies a benchmark used here.

## Edge Cases and Red Flags

- Occupancy stated without a basis.
- A stated cap that cannot be reproduced.
- A deal in a state where the sale price is not public, affecting any later comp check.
- A lane that differs across versions of the same deal.

## Open Questions

- No primary source gives reserve or tax haircut benchmarks; the skill leaves them to the user.
- Whether a buyer's lender would use the same NOI basis for debt yield.
