---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Leasing Pipeline and Renewal Negotiation Brief Builder

Organize a landlord's or tenant representative's leasing pipeline, and prepare a one-page negotiation brief for a specific lease deal or renewal, with the economics, the timeline, the options, and the open asks laid out. Covers office, industrial, and retail. This is educational decision support, not legal, tax, accounting, investment, or brokerage advice. Residential leasing and tenant screening are out of scope.

---

## When to Use This Skill

Use this skill when the user needs to see where leasing deals stand, plan around upcoming expirations, or prepare for a negotiation session. Typical asks: "build the leasing pipeline for this building", "prepare our brief for the renewal meeting", "what should we ask for in a blend-and-extend", "lay out our leverage and our walk-away", "which expirations need action in the next 12 months".

For drafting the LOI, use the [Lease LOI Builder](skills/leasing/lease-loi-builder.md). For pricing the terms in the brief, use the [Net Effective Rent and Lease Economics Analyst](skills/leasing/net-effective-rent-and-lease-economics-analyst.md).

---

## What You'll Need to Provide

- Which party the brief is for (landlord, tenant, or tenant's representative)
- For a pipeline: the list of spaces and expirations, current prospects or tenants by entity, stage, last action, and the next action with an owner and a date
- For a brief: the lease or proposal terms, the current rent and expiry, the other side's last position, market comparables the user trusts, and the user's goals and limits
- The user's discount rate or a range, and the commission arrangement if known
- Any hard dates: expiry, notice deadlines, option exercise windows, a move date
- Anything the user does not want said or conceded

---

## Mission

Give the user a pipeline that shows what needs action and by when, and a negotiation brief that separates what is known from what is assumed, prices each option, names the leverage each side has at the deal level, and lists the asks and concessions in order.

---

## Strategy

### Step 1: Build or Update the Pipeline Table

One row per space or deal. Columns: space and area, tenant or prospect entity, stage (inquiry, tour, proposal, counter, LOI, lease draft, signed), last action and date, next action, owner, due date as a calendar date, and the lease expiry or notice dates. Work at the deal, lease, and entity level. Do not score or rank individuals.

### Step 2: Run the Expiry Calendar

Sort leases by expiry and notice windows. Flag any lease whose renewal option notice date falls inside the next 12 months. For renewal planning, one practitioner article (Elkins Lane, 2016, DC area) suggests starting about 12 months before expiry and finishing four to six months before; use that as one reference, then replace it with the actual notice dates in the lease. Holdover rent, often described as a percentage of the last rent, comes from the lease clause, not from this pack.

### Step 3: Choose the Deal Path for Each Expiry

Options: renew on current terms, renew with changed terms, blend-and-extend (an early renewal that resets the rate and extends the term, per Plante Moran 2026), relocate or expand, or let it expire. For each, price both sides with the calculator. Do not assume a renewal discount or a renewal concession level. A Houston industrial report (Q3 2026 edition, 2025 deal comps) showed lower concessions on renewals than on new leases in that market, which is one market and one year of deals. Another source (Brixmor FY2025 10-K) defines a rent spread as the change in contractual annual base rent per square foot from the last year of the old lease to the first year of the new, and reported spreads of 38.7% on new leases and 21.7% on new and renewal leases combined excluding options (16.4% including options) for its own portfolio in 2025. These are one landlord's reported numbers and not a benchmark for another asset.

### Step 4: Write the Negotiation Brief

Use this layout for each deal.

1. **Deal in one line**: parties (entities), space, term, current rent, expiry, and what is being negotiated.
2. **Where the money is**: NER or occupancy cost under the other side's last proposal, under the user's counter, and the gap, each undiscounted and discounted.
3. **The asks in order**: for each ask, the dollar effect, and whether it has a stated price. Mark asks that add scope with no price **unpriced**.
4. **Concessions available**: what the user can give, and the cost of each.
5. **Leverage at the deal level**: timing, alternatives, market evidence the user supplied, and the cost to the other side of delay. State the evidence. Do not infer anything about any person.
6. **Risks and unknowns**: items missing, and what would change the position.
7. **Walk-away**: the point at which the user prefers the alternative, in numbers, from the user's input.
8. **Calendar**: next steps, each with an owner and an absolute date.

### Step 5: Landlord and Tenant Perspectives

- Landlord: downtime and re-leasing cost against the renewal concession, with TI, free rent, and commissions in the NER; the effect of a renewal on weighted average lease term and rollover timing at the property level.
- Tenant: cost of staying against moving, including fit-out, moving, and overlap rent; the value of term certainty against flexibility.

### Step 6: Commission and Compensation

Use only the commission terms the user supplies. Commission practice varies by market and deal, and renewals often have reduced treatment in reported practice. State the source and mark any missing agreement.

---

## Output Format

1. **Pipeline table** and **expiry calendar** (if a pipeline was requested).
2. **Negotiation brief** in the layout above, one page per deal.
3. **Economics table** from the calculator, with rates and conventions.
4. **Unpriced asks** and **open items**, each with an owner and a calendar date for resolution.
5. **Sources and assumptions** list.

---

## Quality Checks

- [ ] Every next step has an owner and a calendar date
- [ ] Economics show undiscounted and discounted views and the rate
- [ ] Any ask that adds scope without a stated price is labeled unpriced
- [ ] Renewal concession levels are not assumed from another market
- [ ] No commission rate stated as standard
- [ ] Leverage is stated at the deal level with evidence
- [ ] No ranking, scoring, or judgment of any named person, and no statement about any person's credit or wealth
- [ ] Market statistics are labeled with their market, date, and source
- [ ] No legal advice

---

## When Data is Missing

| Missing | Handling |
|---|---|
| Notice dates | Flag the lease and ask for the clause; do not infer from the expiry |
| Other side's position | Write the brief on the user's goals and mark the other side as unknown |
| Market evidence | Leave the comps section blank and ask for signed comparable leases |
| Commission | Run without it and state the landlord result is overstated |
| Discount rate | Show 5% and 8% as illustrations |
| Walk-away | Ask; do not set it for the user |

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Lease and notice terms in hand, the other side's last position in writing, signed comps supplied, user's rate and limits stated |
| MEDIUM | One of those missing and flagged |
| LOW | Terms or notice dates unknown, or the position of the other side rests on hearsay |

---

## Boundary With Existing Skills

- A building's rollover and occupancy cost analysis for an owner or buyer: [Office Rollover and Occupancy Cost Analyst](skills/office/office-rollover-and-occupancy-cost-analyst.md). This skill runs the negotiation and pipeline for individual deals.
- Executed lease review: [Office Lease Abstract Reviewer](skills/office/office-lease-abstract-reviewer.md), [Industrial Lease Abstract Reviewer](skills/industrial/industrial-lease-abstract-reviewer.md), [Retail Lease Abstract Reviewer](skills/retail/retail-lease-abstract-reviewer.md).
- Purchase and sale negotiation: [Deal Term Negotiation Brief Builder](skills/brokerage/deal-term-negotiation-brief-builder.md).
- Multifamily renewals and concessions: [Renewal Decision Analyst](skills/asset-management/renewal-decision-analyst.md) and [Lease-Up Concessions Analyst](skills/asset-management/lease-up-concessions-analyst.md). Residential leasing is out of scope here.
- TI and LC economics for acquisitions: [Office TI and LC Underwriting Model Builder](skills/office/office-ti-lc-underwriting-model-builder.md) and [Office TI and LC Economics](knowledge/office-ti-lc-economics.md).

---

## Related Knowledge Bases

- [Lease LOI and Negotiation Terms](knowledge/lease-loi-and-negotiation-terms.md)
- [Leasing Net Effective Rent Methods](knowledge/leasing-net-effective-rent-methods.md)

## Research Basis

- [Leasing Pipeline and Renewal Negotiation Brief Builder Research](research/leasing/leasing-pipeline-and-renewal-negotiation-brief-builder-research.md)

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
