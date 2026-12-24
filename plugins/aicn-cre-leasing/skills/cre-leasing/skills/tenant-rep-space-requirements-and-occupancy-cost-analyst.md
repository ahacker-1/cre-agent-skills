---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Tenant Rep Space Requirements and Occupancy Cost Analyst

Turn a tenant's business needs into a defensible space requirement and a total occupancy cost, so a tenant (or its representative) can search, shortlist, and negotiate on facts. Covers office, industrial, and retail. This is educational decision support, not legal, tax, accounting, investment, or brokerage advice. Residential leasing is out of scope.

---

## When to Use This Skill

Use this skill when a tenant or tenant representative is starting a search, right-sizing at renewal, or comparing a move with a stay. Typical asks: "how much office space do we need", "what is our all-in occupancy cost in each building", "does the higher load factor change which building is cheaper", "what should the industrial requirement list say", "build the requirements document for the brokers".

For the comparison of proposals once they arrive, use the [Lease Proposal and Counterproposal Comparator](skills/leasing/lease-proposal-and-counterproposal-comparator.md).

---

## What You'll Need to Provide

- Business unit and use: office, industrial (warehouse, distribution, flex, manufacturing), or retail, and the operating model (for example hybrid work pattern, shifts, throughput, customer traffic)
- Headcount now and at the end of the term, or the volume of goods, pallets, or sales the space supports
- Current space: area, rent, expiry, and what is and is not working
- Target market, timing, and any constraint such as a fixed move date
- Budget lens: a ceiling on total occupancy cost, or a ceiling on cash outlay at move-in
- Non-negotiables: access, power, clear height, signage, parking, adjacency
- The tenant's own discount rate for comparing options, or a request to show a range

---

## Mission

Convert needs into area, specifications, and a search brief, then convert each candidate proposal into effective occupancy cost per usable SF so buildings with different load factors and expense structures compare honestly.

---

## Strategy

### Step 1: Size the Requirement From Use, Not Habit

**Office.** Build the requirement from headcount and work pattern, not from a ratio copied from another firm. Public benchmarks exist but show how wide the range is: GAO's 2022 report (GAO-22-105105) noted that GSA's benchmark of 180 usable SF per employee assumes employees work in the office most days, and GAO's 2018 report (GAO-18-304) gave agency examples ranging from 165 to 420 SF per person and recorded agencies reducing space per person. JLL's occupancy planning page reports a 2025 benchmark of 165 SF per person trending to 132 across 99 organizations, with utilization of 54% against a 79% target, and seat sharing of 1.1 against a 1.3 target. These are government and large-organization data points, not a standard for any tenant. Calculate: peak simultaneous occupancy, seats per person, meeting and shared space, and growth. Show the requirement as a range with the assumptions beside it.

**Industrial.** Start from throughput: pallet positions, racking height, dock activity, trailer movements, and shifts. Specifications to put in the requirement come from the tenant's operating plan: clear height, column spacing, dock and drive-in doors, power, truck court depth, yard, and trailer parking. CREDA's glossary defines clear height and truck court depth; this pack states no standard number for any of them. Take figures from the operator and the building's documents.

**Retail.** Start from the format, the concept's typical frontage and depth needs, trade-area traffic, and the tenant's sales model. Occupancy cost as a percentage of sales is a retail-specific lens: see [Retail Tenant Sales and Occupancy Cost](knowledge/retail-tenant-sales-and-occupancy-cost.md) and do not repeat it here.

### Step 2: Fix the Measurement Basis

State area by the standard the building uses, by full number and year. As of 2026-12-24 BOMA lists ANSI/BOMA Z65.1-2024 (office), Z65.2-2025 (industrial), and Z65.5-2025 (retail). Ask the landlord which method and version the building was measured under. Convert every candidate to usable SF so the tenant compares what it can use. Rentable = usable x load factor.

### Step 3: Write the Search Brief

Area range, specifications, location, timing, term preference, and concessions to seek. Add a list of what is not known yet. A 2016 DC-area brokerage article (Elkins Lane) suggests that planning a move can take four to six months. That is one practitioner's local experience; replace it with the tenant's own plan.

### Step 4: Price Each Candidate

For each proposal, run `tools/leasing/lease_economics.py` with the tenant's own fit-out and move costs. Report:

- Effective occupancy cost per RSF per year and per usable SF per year, undiscounted and discounted at the tenant's rate.
- Total nominal cost over the term.
- Cash required at move-in: fit-out beyond the allowance, moving, furniture, cabling, deposits.
- Overlap rent if a move requires paying two rents.

### Step 5: Test the Stay Option

For a renewal, price three cases: renew as-is, renew with blend-and-extend, and relocate. Plante Moran's 2026 article describes blend-and-extend as an early renewal that resets the rate and extends the term. Do not assume a renewal discount. A Houston industrial report (Q3 2026 edition, 2025 deal comps) showed smaller concessions on renewals than on new leases in that market, which is local evidence. Check the user's own market.

### Step 6: Worked Example for Load Factor

Two buildings, each housing 10,000 usable SF for 120 months. Tower 1 has a base-year lease, load factor 1.18, and quotes $46 per RSF. Building 2 has an NNN lease, load factor 1.12, and quotes $31 per RSF plus operating expenses of $15. Both have a $46 first-year occupancy cost per RSF, but the calculator shows tenant cost per usable SF of $66.47 straight-line and $65.71 discounted at 8% for Tower 1 and $65.14 and $66.66 for Building 2. The rank flips between methods, and the two are nearly tied at 5% (65.96 against 66.03), so show the sensitivity and not a winner.

---

## Output Format

1. **Requirement summary**: area range, specifications, assumptions, and what would change them.
2. **Search brief** for the representative or the tenant's own team.
3. **Candidate comparison table**: per RSF and per usable SF, straight-line and discounted, with the rate named.
4. **Cash at move-in** and overlap rent.
5. **Stay versus move** summary if relevant.
6. **Unknowns list** and the questions to ask each landlord.

---

## Quality Checks

- [ ] Every space number has its assumptions beside it, and benchmark data is labeled as a data point, not a standard
- [ ] Area shown in usable and rentable terms
- [ ] BOMA standard stated by full number and year, or asked
- [ ] Fit-out, moving, and overlap rent included in the tenant view
- [ ] Discount rate is the tenant's own, or a labeled range
- [ ] Industrial specifications come from the operator's plan and the building's documents
- [ ] No commission rate stated as standard
- [ ] No comment on any named individual's credit, wealth, or housing eligibility
- [ ] No legal advice

---

## When Data is Missing

| Missing | Handling |
|---|---|
| Headcount or throughput | Provide a low-base-high range and state what each rests on; ask for the figure |
| Fit-out cost | Show the allowance as a credit but mark the net cost as incomplete |
| Load factor | Compare per RSF only and flag the limitation |
| Operating expenses | Mark the NNN or base-year cost as incomplete |
| Discount rate | Show 5% and 8% as illustrations and ask for the tenant's own |
| Specification for industrial | List as open and request the operator's requirement |

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Requirement built from the tenant's own headcount or throughput, proposals in writing with all fields, fit-out estimate from a contractor, rate from the tenant |
| MEDIUM | One of those inputs assumed and labeled |
| LOW | Requirement from a benchmark alone, or proposals missing expense structure or load factor |

---

## Boundary With Existing Skills

- The owner's view of a building's rollover and occupancy cost: [Office Rollover and Occupancy Cost Analyst](skills/office/office-rollover-and-occupancy-cost-analyst.md). This skill is the tenant's view of its own occupancy.
- Reading an executed lease: [Office Lease Abstract Reviewer](skills/office/office-lease-abstract-reviewer.md), [Industrial Lease Abstract Reviewer](skills/industrial/industrial-lease-abstract-reviewer.md), [Retail Lease Abstract Reviewer](skills/retail/retail-lease-abstract-reviewer.md).
- Retail tenant sales and occupancy cost ratios: [Retail Tenant Sales and Occupancy Cost](knowledge/retail-tenant-sales-and-occupancy-cost.md).
- TI and LC economics at the building level: [Office TI and LC Economics](knowledge/office-ti-lc-economics.md).
- Multifamily renewal and concession analysis: [Renewal Decision Analyst](skills/asset-management/renewal-decision-analyst.md), [Lease-Up Concessions Analyst](skills/asset-management/lease-up-concessions-analyst.md).

---

## Related Knowledge Bases

- [Leasing Net Effective Rent Methods](knowledge/leasing-net-effective-rent-methods.md)
- [Lease LOI and Negotiation Terms](knowledge/lease-loi-and-negotiation-terms.md)
- [Office Lease Structures](knowledge/office-lease-structures.md)
- [Industrial Lease Structures](knowledge/industrial-lease-structures.md)
- [Retail Lease Structures](knowledge/retail-lease-structures.md)

## Research Basis

- [Tenant Rep Space Requirements and Occupancy Cost Analyst Research](research/leasing/tenant-rep-space-requirements-and-occupancy-cost-analyst-research.md)

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
