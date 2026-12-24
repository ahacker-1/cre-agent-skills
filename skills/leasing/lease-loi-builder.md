---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Lease LOI Builder

Draft a complete lease letter of intent (LOI) or term sheet for U.S. office, industrial, or retail space, for a landlord, a tenant, or a tenant's representative, with every economic and legal term either filled from the user's instructions or visibly marked as open. The output is a draft for the user and the user's counsel to review. It is not legal advice, and nothing it says should be treated as legal advice. Residential leasing is out of scope.

---

## When to Use This Skill

Use this skill when a user needs the first written proposal for a lease, a revised LOI after a counterproposal, or a clean summary of agreed business terms before lease drafting. Typical asks: "draft an LOI for 12,000 SF of flex space", "turn our call notes into a term sheet", "revise this LOI with the landlord's comments", "what should the LOI say about free rent and TI".

For pricing the terms, use the [Net Effective Rent and Lease Economics Analyst](skills/leasing/net-effective-rent-and-lease-economics-analyst.md). For weighing competing LOIs, use the [Lease Proposal and Counterproposal Comparator](skills/leasing/lease-proposal-and-counterproposal-comparator.md).

---

## What You'll Need to Provide

- Which party the user is (landlord, tenant, or a representative) and the other party's legal name as it should appear
- Asset type (office, industrial, retail) and the premises, with a plan or description
- Area and the measurement standard named by full number and year if one is used
- Every economic term the user has decided: term, commencement, rent, escalations, free rent, expense structure, TI, options, security
- Any special terms: exclusives, co-tenancy, continuous operation, signage, parking, expansion or termination rights
- Whether the user wants any provision to be binding (for example confidentiality) and the governing state, if known
- The date and expiry of the offer, and who signs for each party

---

## Mission

Produce a draft LOI that settles the terms in a negotiation-ready form, states in plain words that the LOI is generally non-binding except for the provisions named as binding, flags state-by-state enforceability as a question for counsel, and lists every open term so nothing is quietly assumed.

---

## Strategy

### Step 1: State the Nature of the Document First

Write this at the top of the draft and again in the closing section, in the user's tone:

- The LOI is intended to be a non-binding statement of business terms, except for the provisions expressly identified as binding.
- No lease exists until a lease is signed and delivered by both parties.
- Whether any LOI term can be enforced varies by state and by the exact words used, and conduct can matter. Counsel should review before sending or signing.
- This draft is not legal advice.

Sources for the pattern: Troutman Pepper Locke (2019) on labeling the document non-binding and avoiding a good-faith covenant when non-binding is the aim; Miller Nash (2005) on a label not being enough by itself; Weil, Gotshal (2012) on state differences in enforcing preliminary agreements. See [Lease LOI and Negotiation Terms](knowledge/lease-loi-and-negotiation-terms.md).

### Step 2: Pick the Asset-Type Template

Load the checklist from [Lease LOI and Negotiation Terms](knowledge/lease-loi-and-negotiation-terms.md) and add the asset-specific items:

- **Office:** load factor and the BOMA method in use (BOMA lists ANSI/BOMA Z65.1-2024), base year, gross-up, operating expense exclusions, after-hours HVAC, parking.
- **Industrial:** BOMA lists ANSI/BOMA Z65.2-2025 for industrial; building specifications the tenant relies on (clear height, truck court depth, doors, power, trailer parking, yard) taken from the building's documents, net lease allocation of roof and structure, delivery condition.
- **Retail:** BOMA lists ANSI/BOMA Z65.5-2025 (GLA); exclusives, continuous operation, co-tenancy, signage, percentage rent, CAM and tax recovery and caps, radius and go-dark rights.

### Step 3: Fill, Do Not Invent

Fill each term from the user's instructions. Where the user has not decided, write **OPEN** with a one-line note of what is needed. Never insert a market rent, a commission rate, a TI amount, or a discount rate on the user's behalf. A figure the user gave is fine. A figure the skill suggested is a **proposal for the user to approve**, shown in brackets, and is never presented as standard.

### Step 4: Handle Free Rent, Escalations, and Expenses Precisely

- Free rent: months, inside or outside the term, scope (base only or base plus expenses). See [Leasing Net Effective Rent Methods](knowledge/leasing-net-effective-rent-methods.md).
- Escalations: type, amount, and the anchor date.
- Expenses: gross, base-year, or net, with the base year and any gross-up percentage written out.
- TI: amount per SF, who manages construction, spend deadline, treatment of unused funds.

### Step 5: Commission and Brokers

State only who the parties say represents them, and that any compensation is governed by a separate written agreement. Do not state a rate. Commission practice varies by market and deal. If the user supplies a commission term, repeat it as given and label its source. Licensing rules for brokers differ by state (New York's section 442-d is one example).

### Step 6: The Binding Section

If the user wants binding provisions (typical candidates: confidentiality, an exclusivity period with an end date, each party bearing its own costs, governing law), list them in a separate section titled "Binding Provisions" and label everything else "Non-Binding Business Terms". Never add a covenant to negotiate in good faith unless the user and counsel want one.

### Step 7: Self-Check the Draft

Search the draft for any sentence that says or implies the document settles the parties' legal rights, and for any fact that the user did not provide. Move each to OPEN or remove it.

---

## Output Format

1. **Draft LOI**, in letter form, in the user's party voice, with the nature-of-document statement at the top.
2. **Business terms table** (non-binding) and a **Binding Provisions** list if any.
3. **Open items list**: each OPEN term with who must decide it and what is needed.
4. **Unpriced scope**: any ask that adds work or cost with no price attached (for example landlord work, an expansion right, a termination right) listed separately so it is visible.
5. **Counsel review note**: one paragraph stating that counsel should review, that enforceability varies by state and wording, and that this is not legal advice.

The draft is for review. Do not send it to anyone.

---

## Quality Checks

- [ ] The non-binding statement and the "no lease until signed and delivered" statement appear
- [ ] Binding provisions are listed separately and only when the user wants them
- [ ] No good-faith negotiation covenant unless requested
- [ ] Every term is filled from the user's input or marked OPEN
- [ ] No commission, rent, TI, or discount rate invented
- [ ] BOMA standard cited by full number and year, or "measurement standard OPEN"
- [ ] Free rent position and scope stated
- [ ] Exclusivity, if any, has an end date
- [ ] Counsel review note present; no advice that sounds like legal advice
- [ ] Nothing about any named individual's credit or wealth appears in the draft

---

## When Data is Missing

| Missing | Handling |
|---|---|
| Measurement standard | Write "measurement standard OPEN" and list the current BOMA versions as options |
| Commission | Write "compensation per separate written agreement; no rate stated" |
| Governing state | Write "OPEN" and note that enforceability varies by state |
| Delivery condition | Write "as-is, OPEN" and flag the unpriced work risk |
| Other party's legal name | Placeholder in brackets; do not guess |
| User asks for a binding provision with no counsel review | Draft it, mark it, and repeat the counsel note |

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Every economic term and the premises supplied, binding section confirmed by the user, counsel will review |
| MEDIUM | Up to three terms OPEN, none of them economic |
| LOW | Economic terms OPEN, or the governing state or the parties are unknown |

---

## Boundary With Existing Skills

- Reading an executed lease or lease abstract: [Office Lease Abstract Reviewer](skills/office/office-lease-abstract-reviewer.md), [Industrial Lease Abstract Reviewer](skills/industrial/industrial-lease-abstract-reviewer.md), [Retail Lease Abstract Reviewer](skills/retail/retail-lease-abstract-reviewer.md). This skill drafts what comes before the lease.
- Purchase and sale term negotiation: [Deal Term Negotiation Brief Builder](skills/brokerage/deal-term-negotiation-brief-builder.md). Not for leases.
- Multifamily renewal and concession work: [Renewal Decision Analyst](skills/asset-management/renewal-decision-analyst.md) and [Lease-Up Concessions Analyst](skills/asset-management/lease-up-concessions-analyst.md).
- Residential leasing and tenant screening are out of scope for this pack.

---

## Related Knowledge Bases

- [Lease LOI and Negotiation Terms](knowledge/lease-loi-and-negotiation-terms.md)
- [Leasing Net Effective Rent Methods](knowledge/leasing-net-effective-rent-methods.md)
- [Office Lease Structures](knowledge/office-lease-structures.md)
- [Industrial Lease Structures](knowledge/industrial-lease-structures.md)
- [Retail Lease Structures](knowledge/retail-lease-structures.md)

## Research Basis

- [Lease LOI Builder Research](research/leasing/lease-loi-builder-research.md)

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
