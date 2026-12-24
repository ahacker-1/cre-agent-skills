# Property and Owner Entity Research Research

## Purpose

- Supports `skills/deal-sourcing/property-and-owner-entity-research.md`
- Provides the source basis for entity-level public-records research: what assessor, recorder, Secretary of State and SEC records show, their limits, and county-level terms
- Intended users: acquisitions teams researching off-market property owned by companies

## U.S.-Only Assumptions

- Geography: United States. State and county rules vary; examples were read for one jurisdiction each.
- Deal type: entity-level research for commercial property; residential property and individual owners are out of scope by design.
- Legal and accounting assumptions: none of this is legal, tax, investment, accounting or financing advice. Terms of service, statutes and county rules change; each source below carries the date it was read.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| Beneficial Ownership Information | FinCEN | https://www.fincen.gov/boi | Page reflects a 2026-08 final rule | 2026-12-24 | Primary government | States U.S. companies are exempt from BOI reporting; BOI not a public source |
| Accessing EDGAR Data | U.S. SEC | https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data | Reviewed 2026-11-20 | 2026-12-24 | Primary government | Ten requests per second; declare a User-Agent |
| What is a Form D | U.S. SEC | https://www.sec.gov/resources-small-businesses/capital-raising-building-blocks/what-form-d | 2026-04-24 | 2026-12-24 | Primary government | Notice of exempt offerings; issuer and offering facts |
| Form D (blank form) | U.S. SEC | https://www.sec.gov/info/edgar/forms/formd.pdf | n.d. | 2026-12-24 | Primary government | Item 3 lists related persons by name, individuals |
| Form D Frequently Asked Questions | U.S. SEC, Division of Corporation Finance | https://www.sec.gov/about/divisions-offices/division-corporation-finance/frequently-asked-questions-answers-form-d | 2026-01-22 (reviewed 2026-07-09) | 2026-12-24 | Primary government | Form D filing practice |
| Division of Corporations FAQs | Delaware Division of Corporations | https://corp.delaware.gov/faqs/ | n.d. | 2026-12-24 | Primary government | Entity search shows name, file number, formation date, registered agent; alternative entities need not list members or managers |
| Sunbiz corporation records search guide | Florida Division of Corporations | https://dos.fl.gov/sunbiz/search/guides/corporation-records/ | n.d. | 2026-12-24 | Primary government | Search results show filed officers or managers and registered agent |
| Sunbiz FAQs | Florida Division of Corporations | https://dos.fl.gov/sunbiz/about-us/faqs/ | n.d. | 2026-12-24 | Primary government | Filing office is ministerial; documents accepted at face value |
| ACRIS (Automated City Register Information System) | NYC Department of Finance | https://www.nyc.gov/site/finance/property/acris.page | n.d. | 2026-12-24 | Primary government | Deeds, mortgages and UCC records from 1966 to the present, per the page |
| Parcel Search Terms of Use and Liability Statement | Kootenai County, Idaho | https://www.kcgov.us/DocumentCenter/View/10124/Parcel-Search-Terms-of-Use-and-Liability-Statement | n.d. | 2026-12-24 | Primary government | No use as a mailing or phone list for soliciting; cites Idaho Code 74-120 |
| Dallas County Tax Office site terms | Dallas County, Texas | https://www.dallasact.com/act_webdev/dallas/terms.jsp | Last updated 2013-03-19 | 2026-12-24 | Primary government | No scraping; no unsolicited solicitation use |
| Property search disclaimer | Knox County, Tennessee | https://propertyinfo.knoxcountytn.gov/Search/Disclaimer.aspx | n.d. | 2026-12-24 | Primary government | No data mining |
| Barron County Tax Data Disclaimer | Barron County, Wisconsin | https://www.barroncountywi.gov/index.asp?DE=F14B2A86-819E-4B0E-AD7C-55F4EE6BAEDC&SEC=6A7304B0-8E55-4726-9BA5-0E3B1DEB1B6A | n.d. | 2026-12-24 | Primary government | Owner names, addresses and tax information may not be redistributed or republished |
| Public Disclosure of Real Estate Sales Price (report update) | Montana Department of Revenue (hosted by the Montana Legislature archive) | https://archive.legmt.gov/content/Committees/Interim/2013-2014/Revenue-and-Transportation/Meetings/July-2014/DOR%20Report%20Update%20on%20Public%20Disclosure.pdf | 2014-06 | 2026-12-24 | Primary government (dated) | Lists 11 non-disclosure states from 2011 and 2014 sources, including Texas, Utah, Idaho and Kansas |
| Fiscal note, H.B. 1101, 87th Legislature | Texas Legislative Budget Board | https://capitol.texas.gov/tlodocs/87R/fiscalnotes/html/HB01101I.htm | 2021-04-19 | 2026-12-24 | Primary government | States that Texas does not require sales price disclosure |
| Change in Ownership FAQ | California State Board of Equalization | https://www.boe.ca.gov/proptaxes/faqs/changeinownership.htm | Page copyright 2026 | 2026-12-24 | Primary government | Proposition 13 reassessment to market value on a change in ownership |

Source count: 16 listed, of which 16 are primary (government, statute, SEC filing or a platform's own published terms). Where a source was read only through excerpts or a partial page, its Notes cell says so.

## Key Findings

- A Secretary of State record shows entity facts but not always who owns or controls an LLC: Delaware's alternative entities need not list members or managers (S19); Florida's Sunbiz shows filed officers or managers and registered agent and describes the filing office as ministerial, accepting documents at face value (S20, S21).
- New York City's ACRIS provides deeds, mortgages and UCC records from 1966 to the present, per the city's page (S22). Other counties differ.
- Sale prices are not public in every state: a 2014 Montana Department of Revenue report lists 11 non-disclosure states from 2011 and 2014 sources (S27) and a 2021 Texas fiscal note states that Texas does not require sales price disclosure (S28). The list is dated and county practice varies.
- County terms can restrict use: Kootenai County, Idaho bars use as a solicitation list and cites Idaho Code 74-120 (S23); Dallas County, Texas bars scraping and unsolicited solicitation use (S24, page last updated 2013); Knox County, Tennessee bars data mining (S25); Barron County, Wisconsin bars redistribution of owner names, addresses and tax information (S26).
- SEC Form D is a notice of an exempt offering; Item 3 names related persons, who are individuals (S16, S17, S18). The skill records only the issuer entity and offering facts.
- SEC asks automated users to keep to ten requests per second and declare a User-Agent (S15).
- FinCEN's page states U.S. companies are exempt from beneficial ownership reporting, so beneficial ownership is not a public source (S14).
- California reassesses on change in ownership (S29), which is why a recorded transfer matters to a later tax estimate.

## Benchmark and Formula Decisions

- No formula. Conventions: stop when the owner of record is a natural person or the parcel is residential; link entities only from documents that state the link; record recorded notices as dated documents and never as labels.
- A missing sale price is "not disclosed" or "not found", never zero.

## Conflicting Source Resolution

- The Montana list (2014) and the Texas note (2021) are different dates; the skill relies on neither as current for any county and tells the user to check the county.
- County pages differ; the skill requires reading the terms of the specific county each time.

## Edge Cases and Red Flags

- The entity on the deed differs from the entity on the Secretary of State record.
- Owner lag after a sale.
- A mailing address that is a residence.
- A registered agent that is a commercial service.
- A trust or a single-member LLC whose only evident principal is one person: stop and hand to a human.

## Open Questions

- No primary source was found on state real estate licensing or finder rules for buyer-side solicitation of owners; the skill sends that question to counsel.
- Terms of other counties were not read.
- The Wisconsin page is a treasurer's tax data disclaimer, not an assessor terms page.
