---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Property and Owner Entity Research

Build a one-page fact sheet on a commercial property and the legal entity that owns it, using only public records a person can read: assessor and recorder records, Secretary of State filings and SEC filings. The result tells an acquisitions team who the owner of record is, what is recorded against the parcel, and what lawful path exists to ask whether the owner would talk. This is educational decision support, not legal, tax, investment or accounting advice. It works at the level of property and entity. It never researches, scores or profiles a person.

---

## When to Use This Skill

Use this skill when a buyer is looking for off-market property, or has a listing and wants to check the record against what the email says (owner of record, size, last recorded transfer, liens), and the owner of record is a company. It does not run a title search or order a title commitment (due diligence skills and a title company do that), judge a seller's motivation, find personal contact details, or draft anything that sends itself. A natural person as owner of record, or a residential parcel, is a stop condition (Step 1). For the seller-side counterparts see the Brokerage pack; for extracting a memorandum see [Offering Memo Parser](skills/document-ingestion/offering-memo-parser.md).

---

## What You'll Need to Provide

- The property address or the parcel number, and the county and state
- Where the lead came from (a broker email, a drive-by, an owner list the user already lawfully holds), so the research can be matched against what was said
- Any records the user already has and is allowed to use (assessor print-out, recorded deed, a state filing)
- Which county, state and SEC pages the user can access; the skill reads what the user pastes or what is openly available to a person reading a page, and does not scrape
- The buyer's reason for contacting the owner, if outreach is contemplated (the reason must be specific, true and about the property)

---

## Mission

Produce a source-cited fact sheet that separates what each public record says from what it does not say, flags where records disagree or are stale, names the owner of record and the entity's filing facts, lists recorded documents as documents, and ends with the lawful contact path and the compliance notes a human reviews before any outreach. Where a record is silent, the sheet says "not found" and does not fill the gap.

---

## Strategy

### Step 1: Stop Conditions and Source Rules

Stop and hand to a human, with the reason, if any of these is true:

- The owner of record is a natural person, a trust that names an individual as the occupant, or the parcel is residential or owner-occupied. This skill does not research individuals.
- The only way to get a fact is a people-search site, a consumer data broker, skip tracing, or a source whose terms forbid the use.
- A county or state site's terms forbid the intended use (for example mailing or phone lists for solicitation, scraping, data mining, or redistribution of owner names and addresses); read the terms of the specific site first.
- The records suggest a sale price or distress that the buyer wants labeled. The skill records documents, not labels.

Records are read one page at a time by a person or from pasted text. There is no crawler, no automated search loop and no login to any listing service. Read [Sourcing Outreach and Public Records Rules](knowledge/sourcing-outreach-and-public-records-rules.md) for the source map, each source's limits, and the platform and county terms found on the dates listed there.

### Step 2: Assessor or Property Appraiser Record

Record, with the county's page and the date read: parcel number, situs address, owner of record as listed, mailing address as listed (and whether it looks like a business address or a residence; do not use a residence), legal description, land area, building area, year built, assessed and appraised values, tax status, and the date of the owner listing if shown. Note that owner fields can lag a sale. Note whether the state discloses sale prices; some do not, and a missing price is "not disclosed", not "zero".

### Step 3: Recorder or Register of Deeds

List recorded documents as documents: type, date, recording number, parties as the document names them, and consideration only if stated. Include deeds, mortgages, assignments, easements, liens, and recorded notices. A recorded notice (for example a notice of pending litigation, a tax lien, or a notice of default) is a fact about the property with its date and filing. Do not translate it into a label for the owner such as "distressed" or "motivated". Do not read the loan balance, a lender's terms, or anyone's finances from the existence of a document.

### Step 4: Secretary of State Entity Record

For the entity named as owner, record: exact legal name, entity type, status, file number, formation date and state, registered agent name and address, principal business address as filed, and any filed officers or managers only to the extent the filing office publishes them and only as filing facts. Note that some states do not publish members or managers, and that filing offices generally accept documents at face value. Check whether the entity name on the deed matches the entity name on the Secretary of State record exactly, and note a mismatch, a different formation state, or a dissolved or inactive status as record facts.

### Step 5: SEC Filings (If Any)

If the owner or a parent is an SEC registrant or the issuer of a Form D, record the issuer's name, filing type, date, and offering facts (for example offering amount and date). A Form D lists related persons by name; this skill records the issuer entity only and does not collect the individuals. SEC's access guidance sets a request-rate limit and asks automated users to declare a User-Agent; reading a handful of filings by hand is well below it.

### Step 6: Link Entities Only From Documents

Connect two entities only when a document states the link (a deed from one entity to another, an assignment of a mortgage, a merger filing). Do not connect entities because the same individual appears on both filings. Do not draw a family tree or a network. Beneficial ownership is not available from FinCEN for U.S. companies under the rule described in the knowledge base; say so rather than implying it can be found.

### Step 7: Reconcile With the Lead

Compare the record to what the broker email or tip said: address, size, year built, owner, any claim that a property is off-market or has no mortgage. Record each agreement and disagreement as a fact ("email says 138 units; assessor lists 136 dwelling units").

### Step 8: Contact Path and Outreach Notes

State the lawful path that exists: the registered agent address and the principal business address on file. Say that a registered agent exists to receive legal notices and may not forward a solicitation (unsourced practical note). If the buyer wants to draft an outreach note, route it to [Sourcing Pipeline and Follow-Up Tracker](skills/deal-sourcing/sourcing-pipeline-and-follow-up-tracker.md) as a draft for a person to review and send, and attach the compliance checklist from the knowledge base: sender identity, a specific true property-level reason, a physical address, an opt-out for email (CAN-SPAM requires honoring opt-outs within 10 business days), no cold texts or recorded calls to mobile numbers (TCPA), state telephone solicitation and do-not-call rules, and counsel review of the program. Do not provide personal phone numbers, personal emails, or home addresses.

---

## Output Format

```
PROPERTY AND ENTITY FACT SHEET - [address / parcel] - read [YYYY-MM-DD]

STOP CHECK: [owner type; residential?; source terms read] -> PROCEED / STOP (reason)

ASSESSOR: [fields] | Source: [county page, date read] | Price disclosure: [disclosed / not disclosed / unknown]
RECORDED DOCUMENTS: | Type | Date | Recording no. | Parties as named | Notes |
ENTITY (Secretary of State): [legal name, type, status, file no., formed, registered agent, principal address, filed officers if published] | Source and date
SEC: [issuer, filing, date, offering facts] or "none found"
LINKS BETWEEN ENTITIES (document-stated only): [..]

RECONCILIATION WITH THE LEAD: | Item | Lead said | Record says | Match? |
NOT FOUND / NOT AVAILABLE: [list]

CONTACT PATH: [registered agent address; principal business address]
OUTREACH NOTES FOR A HUMAN: [compliance checklist; counsel review; no sending]
```

---

## Quality Checks

- Every fact has a source, a page or document reference, and the date read.
- The owner of record is an entity; otherwise the sheet stops.
- No personal phone, personal email, home address or people-search result appears.
- No recorded notice or document is turned into a label for a person.
- Entity links are document-stated; none came from a shared individual.
- Missing sale prices are labeled "not disclosed" or "not found", never zero.
- The site's terms were read for each county or state page used.
- The compliance notes are present for any outreach draft, and the draft is marked for a person to send.

---

## Red Flags & Dealbreakers

- Owner of record is a natural person or the parcel is residential.
- The entity on the deed is not the entity on the Secretary of State record.
- A recorder shows a transfer the assessor does not reflect.
- A site's terms bar the use the buyer intends.
- The email says "no mortgage" or "off-market" and the record shows otherwise (a fact, not a finding about a person).
- A mailing address that looks like a residence.

---

## When Data is Missing

- Assessor page not available: ask for a pasted print-out; do not infer.
- Recorder system requires a paid account the user does not have: state "not read"; do not infer.
- Entity not found in the state searched: say so and name other states a person could check; do not guess the entity's state.
- Sale price not disclosed: write "not disclosed" and leave the price field blank.
- No registered agent shown: say none was shown.

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Assessor, recorder and Secretary of State records all read and consistent; entity on the deed matches the filing; terms of each site read |
| MEDIUM | One record not read or not available; or records differ on a minor fact such as unit count or owner-name spelling |
| LOW | Only one record read, or records disagree on the owner, or the entity cannot be found |

---

## Related Knowledge Bases

- [Sourcing Outreach and Public Records Rules](knowledge/sourcing-outreach-and-public-records-rules.md)
- [Deal Sourcing Screening and Listing Data Rules](knowledge/deal-sourcing-screening-and-listing-data-rules.md)

## Research Basis

- [Property and Owner Entity Research Note](research/deal-sourcing/property-and-owner-entity-research-research.md)

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
