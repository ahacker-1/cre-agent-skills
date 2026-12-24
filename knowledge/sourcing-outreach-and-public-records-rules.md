# Sourcing Outreach and Public Records Rules

Last updated: 2026-12-24

Scope: U.S. acquisitions teams researching a property or its owning entity from public records, deciding what a listing platform's terms allow, and preparing outreach that a person will review and send. This is an educational reference, not legal advice. Terms of service, statutes and county rules change and differ by place; every item below carries the date it was read, and a lawyer should review any outreach program before use. Nothing here covers skip tracing, consumer data brokers, or residential owners, which are out of scope on purpose.

Boundary: this file supports [Property and Owner Entity Research](skills/deal-sourcing/property-and-owner-entity-research.md) and the outreach drafts in [Sourcing Pipeline and Follow-Up Tracker](skills/deal-sourcing/sourcing-pipeline-and-follow-up-tracker.md). It adds no sending ability. The Brokerage pack covers the seller side. A separate market-data pack, if installed, covers submarket statistics; nothing here depends on it.

---

## 1. Listing Platform Terms (read 2026-12-24)

Listing platforms restrict automated access and, in at least one case, AI use. The summaries below paraphrase the terms as published on the dates shown. Terms change, some pages were readable only in part, and a user's own license can differ from the public terms. Check your agreement.

| Platform | Document and date | What it says on access (paraphrase) | Read status |
|---|---|---|---|
| CoStar | Website Terms of Use, last revised November 5, 2026 | Without written permission, no scraping, robots or spiders, data mining, or storing content in a database. It also bars exposing the CoStar product to AI tools outside the product, and using it as input to generative AI or retrieval-augmented generation. Contacts obtained from the product may not be used for marketing without the consents the terms require | Full text read |
| CoStar | License Agreement terms and conditions (PDF posted in the October 2026 files folder) | Carries the same kind of AI-tool restriction as the website terms; its effective date was not confirmed in the text read | Read through a secondary excerpt and the PDF text; effective date unconfirmed |
| LoopNet | Terms of Use, last revised May 7, 2025 | Prohibits scraping, robots, storing content in databases, and using contacts without required consents. A prohibition on AI use was not seen in the excerpts read | Excerpts only; the page returned an access error to automated fetches |
| LoopNet | Advertising Agreement terms, effective February 6, 2025 | Same scraping prohibition (written for advertisers, so a seller-side document) | Full text read |
| Crexi | Customer Terms of Service, last modified October 28, 2024 | Prohibits scraping, automated systems that exceed a human request rate, collecting personal information, using service data for commercial solicitation, and bypassing access controls. It also sets rules for sending commercial messages | First section read; technical restrictions read from excerpts and a government-hosted copy of the same version |

What follows for this pack:

1. The pack does not scrape, crawl, call or log in to any listing platform. It works from content you already hold and may lawfully use: emails brokers sent you, your own notes, and public-record pages you read yourself.
2. Before pasting or uploading anything exported from a listing platform, confirm that your license allows that content to be placed into an AI tool. Under CoStar's current terms as read above, content from the CoStar product may not be allowed into an outside AI tool even when you are entitled to the export. If you are unsure, ask the platform or counsel. "Alerts and exports you are entitled to" is the right starting point, and it is not the end of the check.
3. Contacts that appear inside a platform are covered by the platform's own consent language. Do not mine them for outreach unless the terms allow it.
4. A broker email that you receive is a different thing from platform content. It was sent to you; the common sense limits still apply (do not re-circulate it).

---

## 2. Public Records Map: What Each Source Shows and Does Not

| Record | Where | Usually shows | Does not show | Traps |
|---|---|---|---|---|
| Assessor / property appraiser | County or city | Parcel number, owner of record and mailing address, legal description, land and building size, assessed value, tax status | Beneficial owners, sale price in some states, current lease or loan terms | Owner name can lag a sale by months; the mailing address may be a tax-bill address, not a business address; the county's terms may limit use |
| Recorder / register of deeds / clerk | County, or a city system such as New York City's ACRIS (deeds, mortgages, UCC and related documents from 1966 to present, per the city's page) | Recorded deeds, mortgages, assignments, liens, easements, recorded notices | Unrecorded agreements, private lender terms, anything the document does not state | A recorded document is a fact about the document, not about anyone's finances or intentions |
| Secretary of State business filings | State | Entity name, status, file number, formation date, registered agent. Some states list officers or managers (Florida's Sunbiz does); others do not require members or managers to be listed (Delaware's alternative entities, per its Division of Corporations FAQ) | Who actually owns or controls a limited liability company in states that do not list them | Filing offices generally accept documents at face value, so a filing is not a check on accuracy (Florida's own FAQ describes the filing as ministerial) |
| SEC EDGAR | Federal | Registrant filings, including Form D notices of exempt offerings (issuer name, offering size and dates), and annual and quarterly reports for public companies | Private owners that never filed | Form D Item 3 lists related persons by name; this pack records the issuer entity and offering facts only, not the individuals |
| UCC filings | State, and some recorders | Secured-party filings against an entity's personal property | Mortgage balances | Reading a filing for what it says about the entity is fine; inferring distress is not |
| FinCEN beneficial ownership | Federal | Not public; not available. FinCEN's page states that U.S. companies are now exempt from the reporting requirement (final rule dated August 2026) | Everything | Do not tell a user that beneficial ownership can be pulled; verify the current rule before relying on this line |

SEC's access guidance, read 2026-12-24, sets a limit of ten requests per second for EDGAR and asks automated users to declare a User-Agent. A person reading a few filings by hand stays far below that; anyone adding a script owns the limit.

### Sale prices are not public everywhere

Some states do not require the sale price to be disclosed to the public record. A 2014 Montana Department of Revenue report listed 11 non-disclosure states, including Texas, Utah, Idaho and Kansas, and a 2021 Texas fiscal note confirms Texas does not require price disclosure. The list is dated and the rule can vary by county and by document, so treat a missing price in the record as "not disclosed" and never as "zero" or "unknown to the buyer".

### County terms can restrict use

County sites often carry their own terms. Examples read on 2026-12-24 (each a different county, each a different date): an Idaho county's parcel search terms bar use of the data to build mailing or phone lists for soliciting and cite Idaho Code 74-120; a Texas county site (page last updated 2013) bars scraping and use for unsolicited solicitation; a Tennessee county's disclaimer bars data mining; a Wisconsin county's tax data disclaimer bars redistributing owner names, addresses and related tax information. The rules differ, so read the terms of the specific county before using its data for anything beyond looking up one parcel by hand.

---

## 3. Entity-Level Research Boundary

The research stays at the level of the property and the legal entity of record.

Allowed:

- Property facts from the assessor and recorder: parcel, legal description, size, assessed value, recorded transfers, recorded liens and recorded notices stated as documents.
- The owning entity's name, status, file number, formation date, registered agent and principal business address from the Secretary of State.
- Offering facts from SEC filings made by the entity or the issuer.
- A path to ask: the registered agent or the principal business address on file. Outreach through that path is for a person to decide and send.

Not allowed in this pack:

- Personal phone numbers, personal email addresses, or home addresses. Do not use a mailing address that looks like a residence.
- Skip tracing, people-search sites, consumer data brokers, or data bought about individuals.
- Researching a natural person. If the owner of record is a natural person, or the parcel is residential, stop and tell a human; the pack does not proceed.
- Inferring distress, motivation, health, age, family or finances of any person. A recorded notice such as a lis pendens is recorded as a property-level fact with its date and filing, never as a label on a seller or an owner such as "distressed" or "motivated".
- Linking entities because the same individual's name appears on filings. Entity relationships come from documents that state them (a deed from one entity to another, an assignment) and not from a shared person.
- Scoring, ranking or profiling an owner, a broker, an officer or any other person.
- Scraping any site whose terms forbid it.

---

## 4. Outreach: Rules Before a Person Sends Anything

The pack drafts. A person reviews and sends. Nothing in this pack sends, schedules or automates an email, message or call.

### Email (CAN-SPAM)

The FTC's CAN-SPAM compliance guide states that the law covers commercial email, including business-to-business email. As summarized there, a commercial message must have accurate header information, no deceptive subject line, a clear identification that it is an advertisement where that applies, a valid physical postal address, and a working way to opt out that is honored within 10 business days. The guide gives civil penalties of up to $53,088 per email (as updated in 2025; the amount is adjusted periodically).

### Phone and text (TCPA and Telemarketing Sales Rule)

- The FCC's guidance states that consent is required for autodialed or prerecorded calls and texts to wireless numbers, and the FCC treats texts as calls (47 U.S.C. 227 is the statute). Do not draft texts or recorded calls to cell numbers for cold outreach.
- The FTC's Telemarketing Sales Rule guide says most business-to-business calls are exempt from the rule, with an exception for selling nondurable office or cleaning supplies, and the FTC's do-not-call Q&A lists a business-to-business exemption from the do-not-call provisions and describes the registry as a consumer list. Exemptions are narrow and fact-specific; they do not remove state rules.
- States have their own rules. Florida, for example, has its own telephone solicitation statute (Fla. Stat. 501.059, current text read 2026) and a state do-not-call list run by its Department of Agriculture and Consumer Services. Check the state of the person or business being contacted.

### Unsourced items to take to counsel

- Whether a given state's real estate licensing or finder rules limit unlicensed buyer-side solicitation of owners. This pack found no primary source it could cite for a general rule; it varies by state.
- Whether a registered agent will forward a solicitation. Registered agents exist to receive legal notices, and many are commercial services; treat the registered agent as a lawful address, not as a way to reach a decision maker. This is a practical note, not a sourced rule.
- State and local solicitation or "no contact" rules for specific property types.

### Draft content

A draft outreach note contains: who the sender is (a real, named person at the buyer), why the note is being sent (a specific, true, property-level reason, such as the buyer's stated interest in that parcel or property type), what is being asked (a conversation, never a deadline or pressure), the sender's physical address and an opt-out line where email rules apply, and no claim about the recipient's finances or situation. It does not describe the owner as motivated, distressed, behind, aging or in difficulty. It states nothing the buyer cannot support.

---

## 5. Fair Housing Caution for Buy Boxes

Buy-box criteria should come from property and market fundamentals (type, size, location by submarket, vintage, price, return metrics). Do not build criteria on the protected characteristics of residents or neighbors. The Department of Justice's Fair Housing Act page lists the protected classes (race, color, religion, sex, national origin, familial status and disability), and residential acquisitions teams should not use them as proxies for a "good" or "bad" area. A buy box that names a protected class or a proxy for one should be sent to counsel.

---

## 6. Red Flags

- Using a listing platform's content in an AI tool without checking the license.
- A script, crawler or macro pointed at a platform or a county site whose terms forbid it.
- A natural person on the owner line, or a residential parcel, and the research proceeding anyway.
- A recorded notice turned into a label for a person.
- A DERIVED sale price where the state does not disclose prices.
- Outreach with no sender identity, no physical address or no opt-out.
- Texting or calling a mobile number from a list.
- Two entities joined because they share an officer.

---

## 7. Related Research

- [Sourcing Outreach and Public Records Rules Research](research/deal-sourcing/sourcing-outreach-and-public-records-rules-research.md)
