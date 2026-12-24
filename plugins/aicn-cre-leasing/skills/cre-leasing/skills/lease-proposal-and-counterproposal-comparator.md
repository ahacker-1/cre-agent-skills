---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Lease Proposal and Counterproposal Comparator

Compare two or more commercial lease proposals, or a proposal and its counterproposal, on a like-for-like basis for a landlord, a tenant, or a tenant's representative, and say plainly where the ranking depends on the method. This is educational decision support, not legal, tax, accounting, investment, or brokerage advice. Residential leasing is out of scope.

---

## When to Use This Skill

Use this skill when there are at least two sets of terms to weigh: competing buildings for a tenant, competing tenants for a space, an initial proposal and a counter, or a renewal against a relocation. Typical asks: "which of these three offers is better", "does our counter beat theirs", "they quoted gross, we quoted NNN, how do these compare", "build the comparison for the committee".

For the economics of a single proposal, use the [Net Effective Rent and Lease Economics Analyst](skills/leasing/net-effective-rent-and-lease-economics-analyst.md). For drafting the LOI, use the [Lease LOI Builder](skills/leasing/lease-loi-builder.md).

---

## What You'll Need to Provide

- Each proposal as the party actually wrote it (LOI, term sheet, email, or counter), with the date and the sender
- For each: area basis (RSF, usable SF, load factor), term, commencement dates, rent and escalations, free rent (position and scope), expense structure and base year, TI, other landlord contributions, commission treatment
- Which party is asking (landlord, tenant, or tenant's representative), because the ranking differs by side
- The party's own discount rate or a range, and any non-economic criteria the user wants weighed (location, signage, expansion rights, term flexibility)
- Whether the spaces are the same space (competing tenants) or different spaces (competing buildings)

---

## Mission

Turn proposals written in different structures into one normalized table, run both undiscounted and discounted rankings, show the rate at which they flip, and list the non-economic terms that still decide the deal, without recommending a decision the user has not asked for.

---

## Strategy

### Step 1: Build the Term Matrix

One column per proposal, one row per term: area basis, term, possession and rent commencement, rent, escalations, free rent, expenses, TI, commission, options, termination, guaranty terms, delivery condition. Mark any cell the document does not state as **not stated** and keep it visible. Do not fill it in.

### Step 2: Normalize

- Area. If load factors differ, convert to rentable and usable for each. Compare tenant cost per usable SF when the tenant's usable need is fixed.
- Expenses. Bring gross, base-year, and NNN to the same basis by putting the landlord's operating expense and the tenant's payments in dollars.
- Free rent. Put every proposal on inside or outside the term, or run both.
- Escalations. Same anchor for each.
- Concessions. Treat TI, free rent, moving allowances, and amortized TI separately.

### Step 3: Run the Calculator

Use `tools/leasing/lease_economics.py compare`. The tool ranks landlord NER only when all proposals cover the same RSF, and ranks tenant cost per usable SF when usable SF is equal (per RSF when RSF is equal). It says when it skips a ranking. See [Leasing Net Effective Rent Methods](knowledge/leasing-net-effective-rent-methods.md).

### Step 4: Show the Method Dependence

State the ranking under the undiscounted view and under the discounted view at the party's rate. If they differ, show the crossover rate and the sensitivity table. In the reference example (10,000 RSF, 120 months, NNN, 3% escalations), the landlord ranks A above B undiscounted (37.96 against 37.55) and B above A at 8% (33.69 against 30.90), with the crossover near 1.1%. The tenant sees the reverse. This is the case to show a user who believes one number settles it.

### Step 5: List What Economics Cannot Rank

Options, termination rights, expansion rights, signage, delivery condition, location, and the credit and operational fit of the counterparty at the entity level. Note them beside the ranking, not inside it.

### Step 6: Landlord and Tenant Framing

- Landlord: rank by landlord NER net of operating expenses; show the effect of commissions and TI on payback; note any proposal that needs a lease guaranty or a security instrument and state its terms. Do not assess any individual's wealth or credit.
- Tenant: rank by effective occupancy cost, per usable SF when load factors differ; add own fit-out, moving, and overlap rent.
- Tenant representative: both views, plus the leverage each proposal gives for the counter.

### Step 7: Counterproposal Moves

Offer two or three moves with the effect of each on the numbers, for example "trade three months of free rent for $X of TI" and what that does to the discounted result at the party's rate. Do not propose a price that the user did not supply. A move that adds scope with no stated price is **unpriced**: label it that way.

---

## Output Format

1. **Term matrix** with "not stated" cells visible.
2. **Normalized economics table**, landlord and tenant views, straight-line and discounted.
3. **Ranking and flip analysis**: ranks under each method, crossover rate, sensitivity table.
4. **Non-economic terms** that could change the decision.
5. **Counter options** with the numeric effect of each, and any unpriced item flagged.
6. **Notes on method**: discount rates used, commission source, calculator version (`VERSION` string in the script).

---

## Quality Checks

- [ ] Every proposal is shown in its own words first; "not stated" is not silently filled
- [ ] Areas normalized and load factors shown
- [ ] Free rent position and scope set the same way for each proposal
- [ ] Both rankings shown if they differ, with the crossover rate
- [ ] Landlord rankings omitted where RSF differs, and the reason is stated
- [ ] No commission rate or discount rate presented as standard
- [ ] Counter options each carry a numeric effect, or are labeled unpriced
- [ ] The memo names no individual's credit, wealth, or housing eligibility as a factor
- [ ] No legal advice

---

## When Data is Missing

| Missing | Handling |
|---|---|
| Commission in one proposal | Leave it out of every proposal for the ranking and show a second run with the commission included if the user supplies it |
| Different areas or different spaces | Compare per RSF for tenants only where the spaces serve the same need; skip landlord ranking |
| One proposal quotes only gross rent | Ask for the building's operating expense; otherwise flag it as non-comparable to NNN |
| Free rent position unknown | Run both and show the spread |
| Discount rate unknown | Show 2%, 5%, 8%, and 10% as illustrations |

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | All proposals are in writing, all fields stated, same area basis, party's own rate used, ranking stable across the range |
| MEDIUM | One or two fields assumed and labeled, or ranking changes only outside the plausible range |
| LOW | The ranking flips inside a plausible range, or several fields are assumed, or the proposals are for different spaces |

---

## Boundary With Existing Skills

- Reading executed leases: [Office Lease Abstract Reviewer](skills/office/office-lease-abstract-reviewer.md), [Industrial Lease Abstract Reviewer](skills/industrial/industrial-lease-abstract-reviewer.md), [Retail Lease Abstract Reviewer](skills/retail/retail-lease-abstract-reviewer.md). This skill compares proposals before signing.
- Owner-side rollover and occupancy cost: [Office Rollover and Occupancy Cost Analyst](skills/office/office-rollover-and-occupancy-cost-analyst.md).
- Acquisition TI and LC modeling: [Office TI and LC Underwriting Model Builder](skills/office/office-ti-lc-underwriting-model-builder.md).
- Sale or purchase negotiation: [Deal Term Negotiation Brief Builder](skills/brokerage/deal-term-negotiation-brief-builder.md) covers purchase and sale terms, not leases.
- Multifamily: [Renewal Decision Analyst](skills/asset-management/renewal-decision-analyst.md) and [Lease-Up Concessions Analyst](skills/asset-management/lease-up-concessions-analyst.md).

---

## Related Knowledge Bases

- [Leasing Net Effective Rent Methods](knowledge/leasing-net-effective-rent-methods.md)
- [Lease LOI and Negotiation Terms](knowledge/lease-loi-and-negotiation-terms.md)

## Research Basis

- [Lease Proposal and Counterproposal Comparator Research](research/leasing/lease-proposal-and-counterproposal-comparator-research.md)

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
