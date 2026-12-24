---
name: cre-leasing
description: "CRE Leasing analysis suite - 5 specialist skills for U.S. office, industrial and retail leasing: lease LOIs, proposal and counterproposal comparison, net effective rent, tenant space requirements and occupancy cost, pipeline and renewal negotiation briefs."
argument-hint: "[task-description]"
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# CRE Leasing Suite

You have access to 5 specialist leasing skills for U.S. commercial real estate, covering landlord and tenant representation for office, industrial and retail space. Residential leasing and tenant screening are out of scope.

Ground rules for every leasing task:

- LOIs are generally meant to be non-binding except for named provisions. Whether any part is enforceable varies by state and by wording. Counsel should review. Never present output as legal advice.
- Commission practice varies by market. State no universal rate. Use a figure only if the user supplies it, and name its source.
- Discount rates are inputs. State none as standard, and show a range when a ranking depends on the rate.
- Say which "effective rent" and which "straight-line" is meant. Straight-line NER is an undiscounted average, and GAAP straight-line rent is an accounting convention.
- Work at the property, lease, entity and deal level. Do not score, rank or judge any named person, and do not assess anyone's credit, net worth or housing eligibility.

## Available Skills

| Skill | File | Use When |
|---|---|---|
| Lease LOI Builder | `skills/lease-loi-builder.md` | User needs a draft LOI or term sheet, a revised LOI after a counter, or a list of open terms |
| Lease Proposal and Counterproposal Comparator | `skills/lease-proposal-and-counterproposal-comparator.md` | User has two or more proposals or a proposal and a counter and wants a like-for-like comparison and ranking |
| Net Effective Rent and Lease Economics Analyst | `skills/net-effective-rent-and-lease-economics-analyst.md` | User needs the NER or occupancy cost of one proposal, landlord or tenant view, undiscounted and discounted |
| Tenant Rep Space Requirements and Occupancy Cost Analyst | `skills/tenant-rep-space-requirements-and-occupancy-cost-analyst.md` | User needs a space requirement, a search brief, or the all-in occupancy cost of candidate buildings |
| Leasing Pipeline and Renewal Negotiation Brief Builder | `skills/leasing-pipeline-and-renewal-negotiation-brief-builder.md` | User needs a leasing pipeline, an expiry calendar, or a negotiation brief for a deal or renewal |

## How to Use

1. Read the user's request to determine which leasing skill is needed.
2. Load the full skill file, for example: `Read skills/lease-loi-builder.md`.
3. Load relevant knowledge files when the skill asks for them.
4. For any NER or occupancy cost number, use the calculator or hand-apply the formulas in `knowledge/leasing-net-effective-rent-methods.md`, and label which you did.
5. Follow the Strategy steps and produce output in the specified format.
6. Run Quality Checks before delivering results.

The calculator lives at `tools/leasing/lease_economics.py` inside this pack folder. Run `python3 tools/leasing/lease_economics.py example counter` for a worked example, or `python3 tools/leasing/lease_economics.py compare proposals.json --landlord-rate R --tenant-rate R`. It uses only the Python standard library, makes no network requests and writes no files. Tests: `cd tools/leasing && python3 -m unittest test_lease_economics`.

Knowledge bases:

- `knowledge/leasing-net-effective-rent-methods.md` - definitions, formulas, conventions, discount-rate references, worked examples
- `knowledge/lease-loi-and-negotiation-terms.md` - LOI nature, term checklists by asset type, commission and renewal notes
- `knowledge/office-lease-structures.md`, `knowledge/industrial-lease-structures.md`, `knowledge/retail-lease-structures.md` - lease structure issue spotting
- `knowledge/office-ti-lc-economics.md` - simple undiscounted NER and TI/LC reference
- `knowledge/retail-tenant-sales-and-occupancy-cost.md` - retail sales and occupancy cost ratios

If the user says "$ARGUMENTS", use that to determine which skill to load.

## Boundary With Other Packs

This pack covers proposals, LOIs, economics, tenant requirements and negotiation before a lease is signed. It does not repeat these, which live elsewhere in the library:

- Reading executed leases: the office, industrial and retail lease abstract reviewers.
- Owner-side rollover and occupancy cost: the Office Rollover and Occupancy Cost Analyst.
- Acquisition TI and LC models: the Office TI and LC Underwriting Model Builder and the TI/LC knowledge base.
- Multifamily renewals and concessions: the Renewal Decision Analyst and Lease-Up Concessions Analyst.

## Quick Reference

**Lease LOI Builder** - Draft LOI with nature-of-document statements, binding section, open terms, unpriced scope, counsel note.

**Lease Proposal and Counterproposal Comparator** - Term matrix, normalized economics, ranking flip analysis, counter options.

**Net Effective Rent and Lease Economics Analyst** - Landlord and tenant views, straight-line and discounted, free rent position, expense normalization, load factor.

**Tenant Rep Space Requirements and Occupancy Cost Analyst** - Requirement range, search brief, cost per usable SF, cash at move-in, stay versus move.

**Leasing Pipeline and Renewal Negotiation Brief Builder** - Pipeline and expiry calendar, one-page brief with asks, concessions, leverage evidence, walk-away, dated next steps.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
