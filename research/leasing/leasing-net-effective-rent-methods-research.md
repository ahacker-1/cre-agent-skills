# Leasing Net Effective Rent Methods Research

## Purpose

- Supports `knowledge/leasing-net-effective-rent-methods.md`
- Supports the calculator at `tools/leasing/lease_economics.py` and its tests
- Intended users: anyone comparing lease economics and quoting NER or occupancy cost

## U.S.-Only Assumptions

- Geography: United States. Federal sources are U.S. government documents. Where a state is named it is an example, not a rule for other states.
- Asset types: office, industrial, and retail leases, from the landlord and tenant side. Residential leasing and tenant screening are out of scope.
- Nothing here is legal, tax, accounting, or investment advice. Enforceability of any lease term, and any broker licensing question, depends on state law and exact wording.

## Source Table

Source count: 14 cited, of which 4 are primary or quasi-primary (government documents, a public company filing, a statute compilation, or a standards body listing).

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| Request for Lease Proposals template R100 (June 2025), sec. 1.01D and 4.09 Present Value Price Evaluation (OCT 2024) | U.S. General Services Administration | https://www.gsa.gov/system/files/Global%20Request%20for%20Lease%20Proposal%20(RLP)%20Template%20R100%20(June%202025).pdf | 2025-06 | 2026-12-24 | Primary (federal procurement document) | Offers converted to an annual rent on a common area basis; free rent evaluated in the year offered; a commission credit subtracted from year-1 rent; gross price discounted annually at 5%; operating expenses escalated at 2.5% and discounted at 5%; lump sums not discounted; no lease formed until the contracting officer executes it (1.01D). A government convention, not a market rate |
| M-26-09, Discount Rates for OMB Circular No. A-94 (Appendix C) | Office of Management and Budget | https://www.whitehouse.gov/wp-content/uploads/2026/03/M-26-09-2026-Discount-Rates-for-OMB-Circular-No.-A-94.pdf | 2026-03-06 | 2026-12-24 | Primary (federal memorandum) | Nominal Treasury rates for 2026 of 3.4, 3.5, 3.6, 3.7, 4.0, 4.1% for 3, 5, 7, 10, 20, 30 years; real rates 1.1 to 2.0%. For federal lease-purchase and cost-effectiveness analysis, so a risk-free reference only |
| CBRE Econometric Advisors effective rents show the office sector's full picture | CBRE | https://www.cbre.com/insights/articles/cbre-econometric-advisors-effective-rents-show-the-office-sectors-full-picture | 2024-03-08 | 2026-12-24 | Institutional market research | Net present value approach; discount rate tied to the long-run NCREIF office return; includes free rent, TI, escalations; national effective rent about 40% below asking and 33% below taking (the article's own figures) |
| CBRE Econometric Advisors develops office taking rent series | CBRE | https://www.cbre.com/insights/viewpoints/cbre-econometric-advisors-develops-office-taking-rent-series | 2023-01-11 | 2026-12-24 | Institutional market research | Modeled ask-to-take discount from CBRE deal data; does not say whether taking rent includes concessions |
| Industry terms and definitions (formerly NAIOP glossary) | CREDA (formerly NAIOP) | https://www.credaglobal.org/education-and-career/industry-terms-and-definitions | n.d. | 2026-12-24 | Industry association glossary (quasi-primary) | Definitions of net, NNN, gross, modified gross; load factor as rentable over usable; two meanings of effective rent; clear height; truck court depth. Does not define base year, expense stop, or TI allowance |
| Leases guide (0726) | PwC Viewpoint | https://viewpoint.pwc.com/dt/us/en/pwc/accounting_guides/leases/assets/pwcleasesguide0726.pdf | 2026-07 | 2026-12-24 | Professional accounting guidance (secondary) | An operating lease results in lease income recognized on a straight-line basis (ASC 842). Shows that GAAP straight-line is an accounting treatment distinct from straight-line NER |
| Grossing up operating expenses in commercial leases | Lowndes | https://www.lowndes-law.com/newsroom/insights/grossing-up-operating-expenses-in-commercial-leases | 2023-08-09 | 2026-12-24 | Law firm commentary | Gross-up of variable operating expenses to a stated occupancy, often 95 to 100%, not fixed expenses; interaction with base-year leases |
| BOMA Standards | BOMA International | https://boma.org/boma-standards/ | n.d. (page read on access date) | 2026-12-24 | Primary (standards body listing) | Current standards listed: office Z65.1-2024, industrial Z65.2-2025, gross areas Z65.3-2024, multifamily and hospitality Z65.4-2023, retail Z65.5-2025, mixed-use Z65.6-2026; each standard is listed with its full number and year |
| BOMA 2024: what changed | Stevenson Systems | https://stevensonsystems.com/articles/boma-2024-what-changed | 2026-08 (updated 2026-12 per page) | 2026-12-24 | Vendor commentary (software vendor with standard co-authors) | Methods A (floor-by-floor load factor) and B (single building-wide load factor), owner picks one per building; new Non-Allocated Tenant Area category, ground-level outdoor amenities, tenant shafts. BOMA's own page does not list these |
| Brixmor Property Group FY2025 Form 10-K | SEC / Brixmor | https://www.sec.gov/Archives/edgar/data/1581068/000158106826000007/brx-20251231.htm | 2026-02 | 2026-12-24 | Primary (public company filing) | Rent spread defined as the change in contractual annual base rent per SF from the last year of the old lease to the first year of the new; 2025 new-lease spread 38.7%, new and renewal 21.7% excluding options and 16.4% including options; anchor expiring $11.37 against new $17.84. One landlord's portfolio |
| Tenant improvement allowance | Cushman & Wakefield | https://www.cushmanwakefield.com/en/united-states/insights/tenant-improvement-allowance | n.d. | 2026-12-24 | Institutional market research | TI allowance defined as a per-SF landlord payment toward fit-out; covers interior construction, electrical, flooring; excludes non-attached FF&E |
| Leasing commission structure | Ardor CRE | https://ardorcre.com/leasing-commission-structure/ | n.d. | 2026-12-24 | Practitioner commentary (undated) | Describes a percentage of aggregate rent with a stated range, a 50/50 split default, reduced renewals, a 6 to 12 month tail, landlord as payer. Used only as reported practice; no rate adopted |
| Industrial tenants' leverage in the lease market | Mohr Partners | https://mohrpartners.com/white-papers/industrial-tenants-leverage-lease-market/ | 2026-10-19 | 2026-12-24 | Tenant-representative research | About three months of free rent on 5 to 7 year deals increasingly achievable; vacancy cited at 7.3%; suggests pulling expirations forward through early renewals or blend-and-extend |
| Houston Industrial Market Report Q3 2026 | Oxford Partners | https://oxfordcres.com/wp-content/uploads/2026/09/Oxford-Partners-Industrial-Market-Report-Q3-2026.pdf | 2026-09 (per URL; report dated Q3 2026) | 2026-12-24 | Local brokerage research (Houston only) | New leases averaged 2.4 months free and $3.95/SF TI against renewals at 1.0 month and $2.28/SF; 4 to 6 months free on 5-year terms at competing properties; 3.5% fixed escalations on large logistics; bulk TI $6 to $12/SF. One metro |

## Key Findings

### Definitions
- CREDA's glossary shows two meanings of effective rent and defines load factor as rentable over usable. CBRE's articles show the institutional definition (net present value, long-run NCREIF office return as the discount rate, concessions and escalations counted) and a modeled taking rent. PwC shows that GAAP straight-line is a separate accounting concept.
### Discount rates
- GSA's R100 discounts offers at 5% with operating expenses escalated at 2.5%, as an evaluation convention. OMB's M-26-09 lists nominal Treasury rates of 3.4% to 4.1% for 2026 as a risk-free reference for federal analyses. CBRE's series uses a long-run NCREIF return. Resolution: three purposes, no adoption, and a required sensitivity range.
### Concessions, expenses, and area
- GSA's template shows free rent evaluated in the year offered and commission credit against year-1 rent. Lowndes explains gross-up on variable operating expenses. BOMA lists the current area standards, and Stevenson Systems describes the office methods (a vendor source, flagged as such).
- Cushman and Wakefield's TI allowance definition (a per-SF landlord payment toward fit-out) fixes what the TI input means, and Ardor CRE (undated) is cited only to show that commission structure is negotiated and varies, so it stays an input.
### Straight-line versus discounted
- The reference example shows a ranking flip with a crossover near a 1.1% rate; hand and brute-force checks in the test file reproduce the discounted figure. Free rent inside against outside the term changes the result (straight-line $38.00 against $38.10 on a flat $40 rent with six free months, checked with the tool).
### Market context
- CBRE (2024), Mohr (2026), Oxford (2026), and Brixmor (2026) provide dated context and must not be applied to a specific space.

## Benchmark and Formula Decisions

Suitable as repo defaults (all stated in the module docstring and the knowledge base):
- Monthly model, rent paid at the start of each month, effective annual rate converted to a monthly rate with (1 + r)^(1/12) - 1.
- Discounted NER as the level annuity-due rent per RSF per year with the same present value.
- No default discount rate or commission rate.
- Landlord view net of the building's operating expenses; headline NER reported separately.
Case-by-case only:
- All rates, concession levels, and expense levels.

## Conflicting Source Resolution

- Three discount-rate conventions (GSA, OMB, CBRE). No adoption.
- Two effective-rent definitions (CREDA). Both retained, with a requirement to say which.
- CBRE's taking rent includes an unstated treatment of concessions; the pack does not use it as an input.

## Edge Cases and Red Flags

- Not modeled: gross-up, caps, audits, percentage rent, renewal options, termination fees.
- Zero-rate discounting returns the straight-line result; the tests cover this.
- Different lease lengths and outside-the-term free rent change the averaging period.
- Landlord ranking across different RSF is skipped.

## Open Questions

- No industry-wide standard for a discounted NER was found, so the method is the pack's own and fully stated.
- The GSA present value model page returned an error; only the RLP template was used.
