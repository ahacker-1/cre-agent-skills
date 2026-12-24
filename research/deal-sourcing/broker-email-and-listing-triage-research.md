# Broker Email and Listing Triage Research

## Purpose

- Supports `skills/deal-sourcing/broker-email-and-listing-triage.md`
- Provides the source basis for platform-terms handling, address normalization, cap-rate reconciliation, injected-instruction handling and payment-request red flags used in triage
- Intended users: acquisitions teams that receive dozens of broker emails a day

## U.S.-Only Assumptions

- Geography: United States. No non-U.S. listing practices are covered.
- Deal type: triage of emails about commercial property for sale, including off-market tips and calls for offers.
- Legal and accounting assumptions: none of this is legal, tax, investment, accounting or financing advice. Terms of service, statutes and county rules change; each source below carries the date it was read.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| CoStar Website Terms of Use | CoStar Group | https://www.costar.com/about/termsofuse | Last revised 2026-11-05 | 2026-12-24 | Primary (platform's own terms) | Scraping, robots, database storage; bars exposing the product to outside AI tools; contact-use consent language. Full text read |
| CoStar License Agreement Terms and Conditions (PDF) | CoStar Group | https://www.costar.com/sites/costar.com.na/files/2026-10/CoStar%20T&C%2007062026.pdf | Effective date not confirmed | 2026-12-24 | Primary (platform's own terms) | Same kind of AI-tool restriction as S1; effective date not confirmed in the text read |
| LoopNet Terms of Use | LoopNet (CoStar Group) | https://www.loopnet.com/solutions/LoopNetTerms-of-Use | Last revised 2025-05-07 | 2026-12-24 | Primary (platform's own terms) | Scraping, robots, database storage, contacts without consents. Read from search excerpts only; direct fetch was refused. No AI clause seen in excerpts, not verified in full text |
| LoopNet Advertising Agreement Terms and Conditions | LoopNet (CoStar Group) | https://www.loopnet.com/solutions/LoopNetTerms-and-Conditions | Effective 2025-02-06 | 2026-12-24 | Primary (platform's own terms) | Same scraping prohibition; a seller-side advertiser document |
| Crexi Customer Terms of Service | Crexi | https://www.crexi.com/tos | Last modified 2024-10-28 | 2026-12-24 | Primary (platform's own terms) | Scraping, request-rate limits for automated systems, collecting personal information, commercial solicitation use, bypassing access controls; commercial messaging rules. First page read; technical restrictions read from excerpts and a government-hosted copy of the same version |
| LLM01:2025 Prompt Injection | OWASP GenAI Security Project | https://genai.owasp.org/llmrisk/llm01-prompt-injection/ | Modified 2025-04-17 | 2026-12-24 | Industry security guidance | Direct and indirect prompt injection; mitigations |
| Prompt injection is not SQL injection (it may be worse) | UK National Cyber Security Centre | https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection | 2025-12-08 | 2026-12-24 | Primary government guidance | Residual risk; deterministic safeguards; limit what a compromised model can do |
| FinCEN Advisory FIN-2019-A005, Email Compromise Fraud | FinCEN | https://www.fincen.gov/resources/advisories/fincen-advisory-fin-2019-a005/ | 2019-07-16 | 2026-12-24 | Primary government | Real estate among affected sectors; verify payment instructions by more than one means |
| Appraisal guidance: capitalization rate development | Freddie Mac Multifamily | https://mf.freddiemac.com/docs/appraisal_guidance_capitalization_rates_development.pdf | 2022-06 | 2026-12-24 | Institutional (agency) guidance | T-12 versus pro forma cap rates can differ by roughly 50 to 100 bps or more |
| SEC correspondence, Retail Opportunity Investments Corp. | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1407623/000117184311001890/filename1.htm | 2011-06-27 | 2026-12-24 | Primary company filing | Cites Appraisal Institute cap rate definitions; NOI year ambiguous. Read from excerpts |
| SEC correspondence, Lightstone Value Plus REIT V | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1387061/000110465910059361/filename1.htm | 2010-11-19 | 2026-12-24 | Primary company filing | Cap rate variant: projected first-12-month NOI over price plus reserves. Read from excerpts |
| Inland Real Estate Income Trust prospectus supplement No. 26 | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1528985/000089262615000026/ireit-supp26.htm | 2015-01-30 | 2026-12-24 | Primary company filing | Cap rate = annualized NOI at acquisition / contract purchase price. Read from excerpts |
| Lightstone filing R12 (financial statement note) | U.S. SEC (EDGAR) | https://www.sec.gov/Archives/edgar/data/1387061/000182912622006705/R12.htm | 2022 | 2026-12-24 | Primary company filing | Cap rate = NOI including property taxes and management fees on a trailing-12-month basis / price. Read from excerpts |
| Call for Offers (glossary) | PropRise | https://www.proprise.ai/primer/glossary/call-for-offers | 2026 | 2026-12-24 | Vendor glossary | Deadline for all buyers' proposals; early responders may get informal guidance; off-market runs one buyer at a time with less price transparency |
| USPS Publication 28, Postal Addressing Standards | U.S. Postal Service | https://pe.usps.com/text/pub28/welcome.htm | October 2024 | 2026-12-24 | Primary government | Appendix C1 street suffix abbreviations; directionals. Only the table of contents was visible in the page read |

Source count: 15 listed, of which 12 are primary (government, statute, SEC filing or a platform's own published terms). Where a source was read only through excerpts or a partial page, its Notes cell says so.

## Key Findings

- CoStar's current Website Terms of Use prohibit scraping and database storage and prohibit exposing its product to AI tools outside the product (S1); its license terms carry a similar restriction (S2). LoopNet's terms prohibit scraping and database storage (S3, S4), and Crexi's customer terms prohibit scraping, automated access above a human request rate and collecting personal information (S5). The triage skill therefore works only from content the user may lawfully use and asks the user to confirm their license before pasting platform content.
- Cap rate is defined differently in public filings and agency guidance (S34 to S38). The skill reproduces the cap rate from stated price and in-place NOI and treats a stated figure as a claim to check.
- A call for offers is a process with a deadline for all buyers' proposals, and an off-market process tends to be one buyer at a time with less price transparency (S45, a vendor glossary used for vocabulary only).
- Address matching depends on consistent street suffix and directional abbreviations; USPS Publication 28 is the standard reference, though only its table of contents was visible in the page read, so the skill does not reproduce the tables (S46).
- OWASP lists prompt injection, including indirect injection through content a model reads, as the top LLM risk, and the UK NCSC says it differs from SQL injection and recommends deterministic safeguards and limiting what a compromised system can do (S31, S32). The skill names embedded instructions, does not follow them, and keeps sending out of its reach.
- FinCEN's 2019 advisory on email compromise fraud covers real estate transactions and recommends verifying payment-instruction changes by more than one means (S33). A payment request before an NDA or memorandum is therefore a hold, not a screen.

## Benchmark and Formula Decisions

- Implied cap = in-place NOI / price. Rounding half-unit = 0.5 times the last stated decimal. Tolerance = larger of the half-unit and the buyer's floor (10 basis points in the sample, an unsourced convention).
- DERIVED NOI = price x cap; DERIVED price = NOI / cap; for an approximate stated cap show the range from cap minus half-unit to cap plus half-unit. Verified by Python: $11,400,000 at 6.50% is $741,000; range $735,300 to $746,700.
- Mismatch diagnostics were verified: $672,000 / $9,600,000 = 7.000% versus a stated 7.5%; NOI of $720,000 or a price of $8,960,000 would be needed for 7.5%.
- Duplicate windows (3% size, one year, 5% price) are unsourced conventions.

## Conflicting Source Resolution

- The platform terms may differ from a user's own license; the public terms govern only what they say. The skill tells the user to check their license and does not rely on the public text alone.
- S3 was available only as excerpts; if the full LoopNet text addresses AI tools, the skill's caution is already the safer reading.
- S33 predates current AI-assisted fraud; its verification advice is used as a principle.

## Edge Cases and Red Flags

- A revised email whose figures equal the superseded version: record it as a fact, not as evidence of intent.
- An off-market tip that matches a listed asset.
- A stated cap rate that belongs to a pro forma NOI.
- A signature or attachment name carrying an instruction.
- Two brokers' figures for the same asset that differ.

## Open Questions

- Whether the full LoopNet Terms of Use contain an AI clause: not verified.
- The effective date of the CoStar license terms (S2).
- No primary source found on how common email-borne prompt injection is in broker mail; the sample is synthetic.
