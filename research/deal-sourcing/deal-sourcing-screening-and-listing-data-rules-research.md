# Deal Sourcing Screening and Listing Data Rules Research

## Purpose

- Supports `knowledge/deal-sourcing-screening-and-listing-data-rules.md`
- Provides the cap-rate definitions, duplicate-key conventions, scoring rules and untrusted-text handling used across the Deal Sourcing skills
- Intended users: acquisitions teams screening broker emails

## U.S.-Only Assumptions

- Geography: United States. No non-U.S. definitions are used.
- Deal type: screening of commercial property deals from broker emails and teasers.
- Legal and accounting assumptions: none of this is legal, tax, investment, accounting or financing advice. Terms of service, statutes and county rules change; each source below carries the date it was read.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| Appraisal guidance: capitalization rate development | Freddie Mac Multifamily | https://mf.freddiemac.com/docs/appraisal_guidance_capitalization_rates_development.pdf | 2022-06 | 2026-12-24 | Institutional (agency) guidance | T-12 versus pro forma cap rates can differ by roughly 50 to 100 bps or more |
| SEC correspondence, Retail Opportunity Investments Corp. | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1407623/000117184311001890/filename1.htm | 2011-06-27 | 2026-12-24 | Primary company filing | Cites Appraisal Institute cap rate definitions; NOI year ambiguous. Read from excerpts |
| SEC correspondence, Lightstone Value Plus REIT V | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1387061/000110465910059361/filename1.htm | 2010-11-19 | 2026-12-24 | Primary company filing | Cap rate variant: projected first-12-month NOI over price plus reserves. Read from excerpts |
| Inland Real Estate Income Trust prospectus supplement No. 26 | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1528985/000089262615000026/ireit-supp26.htm | 2015-01-30 | 2026-12-24 | Primary company filing | Cap rate = annualized NOI at acquisition / contract purchase price. Read from excerpts |
| Lightstone filing R12 (financial statement note) | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1387061/000182912622006705/R12.htm | 2022 | 2026-12-24 | Primary company filing | Cap rate = NOI including property taxes and management fees on a trailing-12-month basis / price. Read from excerpts |
| Call for Offers (glossary) | PropRise | https://www.proprise.ai/primer/glossary/call-for-offers | 2026 | 2026-12-24 | Vendor glossary | Deadline for all buyers' proposals; early responders may get informal guidance; off-market runs one buyer at a time with less price transparency |
| USPS Publication 28, Postal Addressing Standards | U.S. Postal Service | https://pe.usps.com/text/pub28/welcome.htm | October 2024 | 2026-12-24 | Primary government | Appendix C1 street suffix abbreviations; directionals. Only the table of contents was visible in the page read |
| LLM01:2025 Prompt Injection | OWASP GenAI Security Project | https://genai.owasp.org/llmrisk/llm01-prompt-injection/ | Modified 2025-04-17 | 2026-12-24 | Industry security guidance | Direct and indirect prompt injection; mitigations |
| Prompt injection is not SQL injection (it may be worse) | UK National Cyber Security Centre | https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection | 2025-12-08 | 2026-12-24 | Primary government guidance | Residual risk; deterministic safeguards; limit what a compromised model can do |
| FinCEN Advisory FIN-2019-A005, Email Compromise Fraud | FinCEN | https://www.fincen.gov/resources/advisories/fincen-advisory-fin-2019-a005/ | 2019-07-16 | 2026-12-24 | Primary government | Real estate among affected sectors; verify payment instructions by more than one means |
| Change in Ownership FAQ | California State Board of Equalization | https://www.boe.ca.gov/proptaxes/faqs/changeinownership.htm | Page copyright 2026 | 2026-12-24 | Primary government | Proposition 13 reassessment to market value on a change in ownership |
| How to Create a Buy Box for CRE Acquisitions | MotionCRE | https://motioncre.com/resources/how-to-create-a-buy-box-for-cre-acquisitions | 2026-07-13 | 2026-12-24 | Vendor-affiliated practitioner guide | Hard kill versus soft flag criteria; exception log; periodic review |
| How to Screen CRE Deals | MotionCRE | https://motioncre.com/resources/how-to-screen-commercial-real-estate-deals | 2026-07-13 | 2026-12-24 | Vendor-affiliated practitioner guide | Short screening checklist |
| Commercial Real Estate Underwriting, step by step | Altrio | https://altrio.com/resources/commercial-real-estate-underwriting | 2026-10-28 | 2026-12-24 | Vendor-affiliated practitioner guide | A handful of numbers from the OM; compute cap on in-place NOI |

Source count: 14 listed, of which 8 are primary (government, statute, SEC filing or a platform's own published terms). Where a source was read only through excerpts or a partial page, its Notes cell says so.

## Key Findings

- Cap rate is defined differently across filings and guidance: annualized NOI at acquisition over contract price (S37); NOI including property taxes and management fees on a trailing-12-month basis over price (S38); projected first-12-month NOI over price plus reserves (S36); Appraisal Institute definitions cited without fixing the NOI year (S35). Freddie Mac Multifamily's guidance notes T-12 and pro forma cap rates can differ by roughly 50 to 100 basis points or more (S34).
- Listing vocabulary for call for offers and off-market comes from a vendor glossary (S45) and is used for description only.
- USPS Publication 28 is the standard for street suffix and directional abbreviations (S46); only its contents list was visible, so no table is reproduced.
- Prompt injection and the fraud pattern in payment requests are covered by S31, S32 and S33.
- Screening practice (short checklist, lanes, recorded pass reason) follows S41, S42 and S40, with person-level source tracking excluded.
- California's change-in-ownership reassessment is the example for the tax haircut (S29).

## Benchmark and Formula Decisions

- Implied cap = NOI / price; reconcile within the larger of the rounding half-unit and a user floor (10 bps in the sample).
- DERIVED = third figure from two stated, labeled, with range when approximate.
- Score and coverage formulas as in the Quick Deal Screen research note. All worked examples were verified by running Python on the sample inbox (`templates/sample-inputs/deal-sourcing/reference-check.py`), which reproduced the expected lanes and scores for all nine deals.
- Duplicate windows and thresholds are unsourced conventions.

## Conflicting Source Resolution

- Cap-rate definitions conflict across sources; the pack picks one (in-place NOI over stated price), says so, and labels any other basis.

## Edge Cases and Red Flags

- NOI basis not stated; occupancy basis not stated; headline yield that is pro forma; superseded versions repeated by another sender; probable duplicates with no address.

## Open Questions

- Whether a standard exists for how brokers should label NOI basis in teasers: none found.
- Weights, bands and thresholds are conventions and need testing on the buyer's past decisions.
