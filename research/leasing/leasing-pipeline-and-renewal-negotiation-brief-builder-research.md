# Leasing Pipeline and Renewal Negotiation Brief Builder Research

## Purpose

- Supports `skills/leasing/leasing-pipeline-and-renewal-negotiation-brief-builder.md`
- Pairs with `knowledge/lease-loi-and-negotiation-terms.md` and `knowledge/leasing-net-effective-rent-methods.md`
- Intended users: landlords, tenants, and tenant representatives running a leasing pipeline and preparing negotiation briefs

## U.S.-Only Assumptions

- Geography: United States. Federal sources are U.S. government documents. Where a state is named it is an example, not a rule for other states.
- Asset types: office, industrial, and retail leases, from the landlord and tenant side. Residential leasing and tenant screening are out of scope.
- Nothing here is legal, tax, accounting, or investment advice. Enforceability of any lease term, and any broker licensing question, depends on state law and exact wording.

## Source Table

Source count: 10 cited, of which 3 are primary or quasi-primary (government documents, a public company filing, a statute compilation, or a standards body listing).

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| Blend-and-extend lease renewal strategy | Plante Moran Realpoint | https://www.plantemoran.com/explore-our-thinking/insight/2026/plante-moran-realpoint/blend-and-extend-lease-renewal-strategy | 2026-10-05 | 2026-12-24 | Tenant-advisory commentary | Blend-and-extend as an early renewal that resets the rate and extends the term; organizations with four years or less remaining should assess it |
| The art of renewing your office lease | Elkins Lane | https://elkins-lane.com/wphome/the-art-of-renewing-your-office-lease/ | 2016-10-07 | 2026-12-24 | Practitioner commentary (DC area, dated) | Start 12 months before expiry and finish 4 to 6 months before; holdover 150 to 200% of last rent; relocation takes 4 to 6 months. One local firm's view |
| Industrial tenants' leverage in the lease market | Mohr Partners | https://mohrpartners.com/white-papers/industrial-tenants-leverage-lease-market/ | 2026-10-19 | 2026-12-24 | Tenant-representative research | About three months of free rent on 5 to 7 year deals increasingly achievable; vacancy cited at 7.3%; suggests pulling expirations forward through early renewals or blend-and-extend |
| Houston Industrial Market Report Q3 2026 | Oxford Partners | https://oxfordcres.com/wp-content/uploads/2026/09/Oxford-Partners-Industrial-Market-Report-Q3-2026.pdf | 2026-09 (per URL; report dated Q3 2026) | 2026-12-24 | Local brokerage research (Houston only) | New leases averaged 2.4 months free and $3.95/SF TI against renewals at 1.0 month and $2.28/SF; 4 to 6 months free on 5-year terms at competing properties; 3.5% fixed escalations on large logistics; bulk TI $6 to $12/SF. One metro |
| Brixmor Property Group FY2025 Form 10-K | SEC / Brixmor | https://www.sec.gov/Archives/edgar/data/1581068/000158106826000007/brx-20251231.htm | 2026-02 | 2026-12-24 | Primary (public company filing) | Rent spread defined as the change in contractual annual base rent per SF from the last year of the old lease to the first year of the new; 2025 new-lease spread 38.7%, new and renewal 21.7% excluding options and 16.4% including options; anchor expiring $11.37 against new $17.84. One landlord's portfolio |
| CBRE Econometric Advisors effective rents show the office sector's full picture | CBRE | https://www.cbre.com/insights/articles/cbre-econometric-advisors-effective-rents-show-the-office-sectors-full-picture | 2024-03-08 | 2026-12-24 | Institutional market research | Net present value approach; discount rate tied to the long-run NCREIF office return; includes free rent, TI, escalations; national effective rent about 40% below asking and 33% below taking (the article's own figures) |
| Leasing commission structure | Ardor CRE | https://ardorcre.com/leasing-commission-structure/ | n.d. | 2026-12-24 | Practitioner commentary (undated) | Describes a percentage of aggregate rent with a stated range, a 50/50 split default, reduced renewals, a 6 to 12 month tail, landlord as payer. Used only as reported practice; no rate adopted |
| Real Estate License Law (sec. 442-d) | New York Department of State | https://dos.ny.gov/system/files/documents/2024/07/re-law.pdf | 2024-01 | 2026-12-24 | Primary (state statute compilation) | No action for compensation for leasing a property without proving a license on the date the cause of action arose. One state's rule used as an example that broker rules are local |
| Letters of intent in commercial real estate leases | Troutman Pepper Locke | https://www.troutman.com/insights/letters-of-intent-in-commercial-real-estate-leases/ | 2019-11-14 | 2026-12-24 | Law firm commentary | Say the LOI is nonbinding and remove any good-faith covenant when that is the intent; confidentiality and exclusivity typically bind |
| GAO-18-304 | U.S. Government Accountability Office | https://www.gao.gov/assets/gao-18-304.pdf | 2018-03 | 2026-12-24 | Primary (federal audit report) | Agency examples of 255 to 420 SF per person and 165 SF per person; agencies reducing space per person |

## Key Findings

### Renewal timing and structure
- Plante Moran (2026) describes blend-and-extend as an early renewal that resets the rate and extends the term, and suggests assessing it with four years or less remaining. Mohr (2026) recommends pulling expirations forward through early renewals or blend-and-extend in industrial. Elkins Lane (2016, DC area) suggests starting 12 months before expiry and finishing four to six months before, and mentions holdover of 150% to 200%. The skill uses these as references and requires the user's lease clause for notice dates and holdover.
### Renewal economics
- Oxford's Houston report (Q3 2026) shows lower concessions on renewals than on new leases in that market (1.0 month and $2.28/SF against 2.4 months and $3.95/SF). Brixmor's 10-K defines rent spread and reports 2025 spreads of 38.7% on new leases and 21.7% on new and renewal leases combined excluding options, 16.4% including options. Both are single-market or single-portfolio facts, so the skill does not assume a renewal discount or a spread.
- CBRE's effective-rent method supports valuing the concessions on a net present value basis; the skill uses the calculator for that.
### Footprint on renewal
- GAO (2018) records agencies reducing space per person, showing footprint review as a standard part of a renewal decision for large occupiers. It is a government example.
### Compensation
- Ardor (undated) and New York's license law show that commission is a separate agreement and that licensing rules are state-specific. No rate is adopted.
### Documents
- Troutman (2019) and the knowledge-base checklist support keeping LOI language and binding provisions in order before a negotiation reaches paper.

## Benchmark and Formula Decisions

Suitable as repo defaults:
- Pipeline rows tied to a named next action, an owner, and a calendar date.
- A brief layout that separates facts, asks, concessions, leverage evidence, risks, and walk-away, and labels any ask without a stated price as unpriced.
Case-by-case only:
- Renewal concession levels, rent spreads, timing windows, holdover multiples, commission terms, and walk-away points.

## Conflicting Source Resolution

- Renewals carry smaller concessions in the Houston report; the skill does not extend that to other markets. Brixmor's spread data are for one portfolio.
- Timing guidance (Elkins Lane) is a single local firm's view and dated 2016; the lease clause controls.

## Edge Cases and Red Flags

- Option notice windows can fall before the practical negotiation window.
- Holdover, restoration, and surrender terms depend on the lease.
- Blend-and-extend can change weighted average lease term, lender covenants, and tenant accounting; check them with the relevant adviser.
- Co-tenancy or exclusives in retail can limit what a renewal can change.

## Open Questions

- No source on pipeline management methods for leasing teams was opened. The pipeline table is a practical layout, not a researched method.
- Only one primary statute (New York licensing) was opened for broker rules.
