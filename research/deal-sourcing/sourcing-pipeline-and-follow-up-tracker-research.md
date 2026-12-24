# Sourcing Pipeline and Follow-Up Tracker Research

## Purpose

- Supports `skills/deal-sourcing/sourcing-pipeline-and-follow-up-tracker.md`
- Provides the source basis for pipeline lanes, pass reasons by criterion, call-for-offers vocabulary and the compliance checklist attached to outreach drafts
- Intended users: acquisitions teams tracking deals and follow-ups

## U.S.-Only Assumptions

- Geography: United States. State rules were checked for Florida only as an example.
- Deal type: pipeline and follow-up management for commercial acquisitions sourcing.
- Legal and accounting assumptions: none of this is legal, tax, investment, accounting or financing advice. Terms of service, statutes and county rules change; each source below carries the date it was read.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| CAN-SPAM Act: A Compliance Guide for Business | Federal Trade Commission | https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business | 2023-08, modified 2025-07-22 | 2026-12-24 | Primary government | Covers B2B email; header accuracy, ad identification, physical address, opt-out honored within 10 business days; penalty up to $53,088 per email |
| Complying with the Telemarketing Sales Rule | Federal Trade Commission | https://www.ftc.gov/business-guidance/resources/complying-telemarketing-sales-rule | n.d. | 2026-12-24 | Primary government | Most B2B calls exempt, with an exception for selling nondurable office or cleaning supplies |
| Q&A for Telemarketers and Sellers About DNC Provisions in the TSR | Federal Trade Commission | https://www.ftc.gov/business-guidance/resources/qa-telemarketers-sellers-about-dnc-provisions-tsr-0 | n.d. | 2026-12-24 | Primary government | B2B calls generally exempt from the do-not-call provisions; registry described as a consumer list |
| Stop Unwanted Robocalls and Texts | Federal Communications Commission | https://www.fcc.gov/consumers/guides/stop-unwanted-robocalls-and-texts | Updated 2026-12-23 | 2026-12-24 | Primary government | Consent required for autodialed or prerecorded calls and texts to wireless numbers |
| 47 U.S.C. 227, Restrictions on use of telephone equipment | Cornell Legal Information Institute (statute text) | https://www.law.cornell.edu/uscode/text/47/227 | Current edition | 2026-12-24 | Primary law (statute text) | The TCPA statute |
| Unlawful Communications (Unwanted Calls and Texts) | Federal Communications Commission | https://www.fcc.gov/enforcement/areas/unwanted-communications | 2022-12-20 | 2026-12-24 | Primary government | Texts treated as calls |
| Florida Statutes 501.059, Telephone solicitation | Florida Legislature | https://www.flsenate.gov/Laws/Statutes/2026/0501.059 | 2026 edition | 2026-12-24 | Primary law (state statute) | State telephone solicitation rules, including a provision on persons who asked not to be called |
| Florida Do Not Call | Florida Dept. of Agriculture and Consumer Services | https://www.fdacs.gov/Business-Services/Florida-Do-Not-Call | n.d. | 2026-12-24 | Primary government | State do-not-call list |
| CoStar Website Terms of Use | CoStar Group | https://www.costar.com/about/termsofuse | Last revised 2026-11-05 | 2026-12-24 | Primary (platform's own terms) | Scraping, robots, database storage; bars exposing the product to outside AI tools; contact-use consent language. Full text read |
| Crexi Customer Terms of Service | Crexi | https://www.crexi.com/tos | Last modified 2024-10-28 | 2026-12-24 | Primary (platform's own terms) | Scraping, request-rate limits for automated systems, collecting personal information, commercial solicitation use, bypassing access controls; commercial messaging rules. First page read; technical restrictions read from excerpts and a government-hosted copy of the same version |
| How to Screen CRE Deals | MotionCRE | https://motioncre.com/resources/how-to-screen-commercial-real-estate-deals | 2026-07-13 | 2026-12-24 | Vendor-affiliated practitioner guide | Short screening checklist |
| Commercial Real Estate Deal Screening | CREflow | https://creflow.pro/blog/commercial-real-estate-deal-screening | 2026-10-17 | 2026-12-24 | Vendor-affiliated practitioner guide | Pass, watch, advance lanes; record a pass reason. It also suggests tracking which brokers send good fits; this pack deliberately does not |
| Call for Offers (glossary) | PropRise | https://www.proprise.ai/primer/glossary/call-for-offers | 2026 | 2026-12-24 | Vendor glossary | Deadline for all buyers' proposals; early responders may get informal guidance; off-market runs one buyer at a time with less price transparency |
| How to Create a Buy Box for CRE Acquisitions | MotionCRE | https://motioncre.com/resources/how-to-create-a-buy-box-for-cre-acquisitions | 2026-07-13 | 2026-12-24 | Vendor-affiliated practitioner guide | Hard kill versus soft flag criteria; exception log; periodic review |

Source count: 14 listed, of which 10 are primary (government, statute, SEC filing or a platform's own published terms). Where a source was read only through excerpts or a partial page, its Notes cell says so.

## Key Findings

- The FTC's CAN-SPAM guide covers commercial email including business-to-business email; it lists accurate headers, no deceptive subject, ad identification, a physical postal address and an opt-out honored within 10 business days, and gives civil penalties up to $53,088 per email (S6).
- The FTC's Telemarketing Sales Rule guidance says most B2B calls are exempt with an exception for nondurable office or cleaning supplies, and its Q&A lists a business-to-business exemption from the do-not-call provisions and describes the registry as a consumer list (S7, S8). The FCC states that consent is required for autodialed or prerecorded calls and texts to wireless numbers and treats texts as calls (S9, S11; statute S10).
- States add their own rules; Florida's telephone solicitation statute and do-not-call list are one example (S12, S13).
- Platform terms bar using contacts obtained from the platform without required consents (S1) and restrict commercial messaging and solicitation use of service data (S5), so contacts from platforms are not mined for outreach.
- Practitioner guides support pass, watch and advance lanes with a recorded pass reason (S41, S43) and an exception log and review (S40). S43's source tracking idea is rejected for the person-level profiling reason.
- Call-for-offers vocabulary comes from a vendor glossary (S45).

## Benchmark and Formula Decisions

- Whose-move labels (OUR MOVE or WAITING ON THEM) and absolute dates with weekdays are conventions of this pack. Weekday for the sample deadline 2027-02-11 was verified by Python: Thursday.
- The stale interval is an editable convention.

## Conflicting Source Resolution

- The FTC and FCC pages address different channels; the skill applies the stricter reading per channel (email, phone, text).
- Exemptions for B2B calls are narrow and do not override state rules.

## Edge Cases and Red Flags

- A draft that implies knowledge of an owner's finances or motivation.
- Using a platform-supplied contact for cold outreach.
- A text to a mobile number.
- A held deal cleared without verification.
- A deadline set by someone else that the tracker mistakes for the buyer's own.

## Open Questions

- No primary source found for state licensing or finder rules; counsel decides.
- Other states' solicitation statutes were not read.
- The CAN-SPAM penalty figure is adjusted periodically.
