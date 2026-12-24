---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Net Effective Rent and Lease Economics Analyst

Compute and explain the net effective rent (NER) and effective occupancy cost of one commercial lease proposal, from the landlord side and the tenant side, undiscounted and discounted, with every convention stated. This is educational decision support, not legal, tax, accounting, investment, or brokerage advice. Residential leasing is out of scope.

---

## When to Use This Skill

Use this skill when a user has one or more office, industrial, or retail lease proposals (or counterproposals) and needs the real economics: after free rent, TI, commissions, escalations, and operating expense structure. Typical asks: "what is the net effective rent on this deal", "what does this really cost us per year", "is the straight-line number misleading", "normalize this gross offer against that NNN offer", "what does a 20% load factor do to our cost".

Comparing two or more proposals side by side, with a ranking and a recommendation memo, goes to the [Lease Proposal and Counterproposal Comparator](skills/leasing/lease-proposal-and-counterproposal-comparator.md), which calls this skill's method.

---

## What You'll Need to Provide

- Space: rentable SF, or usable SF and load factor (rentable divided by usable), and the measurement standard if the proposal names one
- Term in months, the possession date and rent commencement date if they differ
- Starting base rent per RSF per year, and the escalation (percentage or dollar steps, and whether they anchor to possession or to rent commencement)
- Free rent: months, inside or outside the term, and whether it abates base rent only or also operating expenses
- Expense structure (gross, base-year or expense stop, NNN), the year-1 operating expense per RSF, its growth, and the base year amount if applicable
- TI allowance per SF and when it is paid, any amortized TI and its interest rate, other landlord costs (moving allowance, landlord work)
- Commission: percentage of aggregate base rent or a flat amount, from the commission agreement or the landlord's own figure. There is no default
- Tenant side: total fit-out cost, moving and other up-front costs
- Two discount rates (landlord and tenant), or the user's instruction to show a range. There is no default rate

---

## Mission

Produce a number the user can defend: NER or occupancy cost, per RSF per year, undiscounted and discounted, with the free rent position, expense normalization, load factor, discount rate, and commission treatment written beside it, and with a sensitivity range wherever the answer could change.

---

## Strategy

### Step 1: Pin the Definitions

Say which "effective rent" is meant. CREDA's glossary gives two definitions (rent after concessions, and a discounted normalized rent). Say which "straight-line" is meant: straight-line NER is an undiscounted average of rent less concessions. GAAP straight-line rent under ASC 842 is an accounting convention for recognizing lease income evenly and is a different thing (PwC leases guide, July 2026). Never mix them.

### Step 2: Normalize the Inputs

- Convert area. Rentable = usable x load factor. State the BOMA standard by full number and year if the proposal names one (office Z65.1-2024, industrial Z65.2-2025, retail Z65.5-2025 on BOMA's page as of 2026-12-24).
- Put free rent in position. Inside the term means fewer paying months in the stated term. Outside means the lease runs from possession for free months plus term. Ask when it is not stated.
- Anchor escalations to the stated date.
- Put the expense structure in dollars: what the landlord bears and recovers, and what the tenant pays.
- Treat every commission, TI, and operating expense figure that was not supplied as missing, not as zero. List each.

### Step 3: Run the Calculator

Use `tools/leasing/lease_economics.py`. Save the proposals as JSON (the module docstring lists every field; `example_counter.json` and `example_buildings.json` show the shape) and run:

```
python3 tools/leasing/lease_economics.py compare proposals.json --landlord-rate 0.08 --tenant-rate 0.08 --sensitivity 0.02,0.05,0.08,0.10
```

The rates shown are illustrations. Replace them with the user's. If a runtime is unavailable, apply the formulas in [Leasing Net Effective Rent Methods](knowledge/leasing-net-effective-rent-methods.md) by hand and say so. Never invent a result.

### Step 4: Read the Outputs in Order

1. Headline NER (undiscounted, ignores operating expenses). This is the broker's number. Label it.
2. Landlord NER net of the building's operating expenses for the space, straight-line and discounted.
3. Tenant effective occupancy cost, straight-line and discounted, per RSF, and per usable SF when load factors differ.
4. Face terms: starting and average rent, free rent value, commission dollars.
5. Notes the tool prints: missing commission, TI with no fit-out cost, zero operating expenses on a gross deal, free rent outside the term.

### Step 5: Interpret Without Overreaching

- A discounted figure weights up-front costs and early free rent more heavily. A proposal that front-loads concessions looks worse discounted from the landlord side and better from the tenant side.
- If the straight-line and discounted views point in different directions, say so and give the discount rate where they cross.
- Do not turn a discount-rate choice into a recommendation. Public-sector examples exist (GSA's R100 template discounts at 5%; OMB M-26-09 lists nominal Treasury rates of 3.4% to 4.1% for 2026) but neither is a market rate for a deal.

### Step 6: Worked Example to Reproduce

One 10,000 RSF space, 120 months, NNN, 3% escalations, 5% commission, tenant fit-out $95 per RSF, 8% for both parties:

| | Landlord straight-line | Landlord discounted | Tenant straight-line | Tenant discounted |
|---|---|---|---|---|
| A: $46, 10 months free, $85 TI | 37.96 | 30.90 | 49.90 | 47.86 |
| B: $39, 3 months free, $40 TI | 37.55 | 33.69 | 49.23 | 50.36 |

Straight-line favors A for the landlord, discounted favors B; the landlord's crossover is near a 1.1% rate. Run `python3 tools/leasing/lease_economics.py example counter` to see the output.

---

## Output Format

1. **Headline**: NER and occupancy cost, per RSF per year, with the method named.
2. **Table**: landlord and tenant views, straight-line and discounted, at each rate shown.
3. **Conventions**: free rent position and scope, escalation anchor, expense structure, load factor and area basis, discount rates, commission source.
4. **What moved the answer**: a short list of the two or three inputs that changed it most.
5. **Missing inputs and sensitivity**: each assumed or absent figure, and what the result does across the rate range.
6. **Boundary note**: what the calculator does not model (gross-up, caps, audits, percentage rent, renewal options).

---

## Quality Checks

- [ ] Every number states straight-line or discounted, and the rate if discounted
- [ ] Free rent position (inside or outside) and scope (base only or base plus expenses) stated
- [ ] Operating expense normalization done before comparing gross, base-year, and NNN
- [ ] Rentable and usable area both shown when load factors differ
- [ ] No commission rate stated as standard; the source of the commission is named or flagged missing
- [ ] No discount rate stated as standard; at least three rates shown if a ranking depends on it
- [ ] Straight-line NER not confused with GAAP straight-line rent
- [ ] Calculator output reproduced exactly, or hand-calculated and labeled
- [ ] Output carries no legal advice and no judgment about any named person

---

## When Data is Missing

| Missing | Handling |
|---|---|
| Commission | Run without it and state the landlord result is overstated; show the result at the user's stated rate if given |
| Discount rate | Show results at 2%, 5%, 8%, and 10%, labeled illustrations, and ask for the party's own rate |
| Operating expenses | Use the structure's pass-through logic only if the user gives an amount; otherwise show headline NER only and say operating expenses were left out |
| Fit-out cost | Skip the tenant's net-of-TI cost and say the TI value is not shown in the tenant view |
| Load factor | Use rentable SF only and say usable-SF comparisons were not possible |
| Free rent position | Run both inside and outside and show the difference |

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | All proposal fields come from the signed proposal or counterproposal, the commission agreement and operating expense budget are in hand, rates are the parties' own, and sensitivity shows the ranking is stable |
| MEDIUM | One input assumed (commission or operating expenses) and labeled; the ranking is stable across the rate range |
| LOW | Several inputs assumed, rates are illustrations, or the ranking changes inside a plausible rate range |

---

## Boundary With Existing Skills

This pack prices a lease proposal before signing. It does not repeat the following.

- Reading an executed lease for economics and issue spotting: [Office Lease Abstract Reviewer](skills/office/office-lease-abstract-reviewer.md), [Industrial Lease Abstract Reviewer](skills/industrial/industrial-lease-abstract-reviewer.md), [Retail Lease Abstract Reviewer](skills/retail/retail-lease-abstract-reviewer.md).
- A building's rollover and occupancy cost for an owner or buyer: [Office Rollover and Occupancy Cost Analyst](skills/office/office-rollover-and-occupancy-cost-analyst.md).
- TI and leasing commission underwriting in an acquisition model: [Office TI and LC Underwriting Model Builder](skills/office/office-ti-lc-underwriting-model-builder.md) and [Office TI and LC Economics](knowledge/office-ti-lc-economics.md), which carries a simple undiscounted NER formula. This skill extends it with a discounted method and a tenant view.
- Multifamily renewals and concessions: [Renewal Decision Analyst](skills/asset-management/renewal-decision-analyst.md) and [Lease-Up Concessions Analyst](skills/asset-management/lease-up-concessions-analyst.md). Those are residential and a different problem.

---

## Related Knowledge Bases

- [Leasing Net Effective Rent Methods](knowledge/leasing-net-effective-rent-methods.md)
- [Lease LOI and Negotiation Terms](knowledge/lease-loi-and-negotiation-terms.md)
- [Office TI and LC Economics](knowledge/office-ti-lc-economics.md)

## Research Basis

- [Net Effective Rent and Lease Economics Analyst Research](research/leasing/net-effective-rent-and-lease-economics-analyst-research.md)

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
