---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Buy Box Builder

Turn an acquisitions team's habits, past deals and capital plan into a written buy box: a short list of hard filters, a set of weighted criteria with visible weights, thresholds, and a way to test it against deals the team has already seen. This is educational decision support, not legal, tax, investment, accounting or financing advice. The buy box belongs to the people who set it; the skill drafts it, tests it and keeps it editable.

---

## When to Use This Skill

Use this skill when a buyer is starting to screen listings and has no written criteria, when the existing criteria live in one person's head, when too many deals are reaching underwriting that should have been passed in five minutes, or when a buy box is due for its periodic review. The output feeds [Broker Email and Listing Triage](skills/deal-sourcing/broker-email-and-listing-triage.md) and [Quick Deal Screen](skills/deal-sourcing/quick-deal-screen.md). It does not underwrite a deal, size debt, or set an investment strategy; those belong to [Financial Model Builder](skills/underwriting/financial-model-builder.md) and the buyer's investment committee. It describes a buyer's criteria for properties. It does not describe, rank or profile brokers, sellers, owners or any other person.

---

## What You'll Need to Provide

- Target property types and sub-types (for example garden multifamily, flex, single-tenant net lease), and which are out of scope
- Target geography at the level the buyer actually uses: states, metros, submarkets, or named cities, and any priority tiers
- Price range, size range (units or SF), and the vintage range the buyer will accept
- Return and risk measures the buyer already uses (in-place cap rate, price per unit or SF, occupancy floor), with the basis stated
- Five to ten recent deals the buyer saw, with the buyer's own decision on each (advanced, passed, bought) and the reason
- Capital and timing constraints that affect fit (equity range, financing preference, hold period) if the buyer wants them reflected
- Who owns and may edit the buy box, and how often it is reviewed

---

## Mission

Produce a one-page buy box a person could apply in five minutes: hard filters that are pass or fail, a small set of weighted criteria whose weights and bands are visible and editable, thresholds for each recommended lane, and a back-test showing how the buy box would have treated the deals the buyer has already decided on. Every number is the buyer's, shown as editable.

---

## Strategy

### Step 1: Separate Hard Filters From Weighted Criteria

Ask of each criterion: would the buyer decline a deal outright if it failed this one thing, whatever else was true? If yes, it is a hard filter: pass or fail, never weighted. Typical hard filters are property type, state or market list, price range and size range. Everything else is weighted. Practitioner buy-box guides draw the same line between hard "kill" criteria and soft flags and recommend logging exceptions and reviewing the box on a schedule (MotionCRE, July 2026); they are vendor-affiliated and are used here only for that structure. A hard filter whose input is missing is UNKNOWN, not pass and not fail.

### Step 2: Define the Weighted Criteria and Their Bands

Keep the list short: five to eight criteria. For each, state the measure, its basis, its unit and its bands.

- Going-in cap rate: define it as in-place NOI divided by price, name the NOI basis (T-12 is the sample default), and never score a pro forma figure here.
- Price per unit (multifamily) or per SF (industrial, office, retail), with a separate band for each property type.
- Vintage, occupancy (physical, leased or economic, stated), submarket priority (a list the buyer supplies), and price band.
- Use three bands (100, 50 and 0 points) unless the buyer wants finer ones. State the edge of each band so no deal falls in a gap.

### Step 3: Set Weights and Show Them

Weights sum to 100. Show the weights in the table, not in a formula. Run a sensitivity check the buyer can see: pick two criteria and move weight between them, then show how the score changes for two sample deals. Example, verified by Python: a deal scoring 50, 50, 100, 100, 100, 100 on weights 30, 20, 10, 15, 15, 10 totals 75.0; on weights 20, 20, 10, 25, 15, 10 the same deal totals 80.0. If a small weight shift changes the lane, say so; that is the buyer's cue to decide which criterion matters more.

### Step 4: Set Thresholds

Set, and label as editable: the minimum coverage (share of total weight that must be known before a score counts, 70% in the sample), the score at or above which a deal is recommended for underwriting review (65 in the sample), the score at or above which it goes on a watch list (45), the cap-rate reconciliation tolerance (10 basis points or the stated cap's rounding half-unit, whichever is larger) and the duplicate windows. All are unsourced conventions chosen to start the conversation. State that they are conventions.

### Step 5: Back-Test on Real Past Decisions

Run each of the buyer's five to ten past deals through the draft buy box. Produce a table: deal, the buyer's actual decision, the buy box's lane, and the criterion that drove any disagreement. Disagreements are information, not errors: the buyer decides whether the box or the past decision was wrong, and edits the weights, bands or hard filters accordingly. Do not tune the box to match every past decision; one or two honest disagreements are normal.

### Step 6: Check the Criteria Themselves

- Property and market fundamentals only. Do not use the protected characteristics of residents or neighbors, or proxies for them, as criteria. The Department of Justice's Fair Housing Act page lists the protected classes; a criterion that refers to one belongs with counsel.
- No criterion about a person: no preference for or against a named broker, seller or owner, and no scoring of any person. A "relationship" preference is handled by the buyer's own judgment, outside the score.
- No criterion that depends on information the buyer cannot lawfully obtain or use.

### Step 7: Version, Date and Log

Stamp the buy box with a version, a date and an owner. Add an exceptions log (deals that were advanced despite failing a hard filter, with the reason and the approver). Set a review date. A buy box with no review date goes stale.

---

## Output Format

```
BUY BOX - [Buyer label] - Version [n], dated [YYYY-MM-DD], owner [role]

HARD FILTERS (pass / fail; missing input = UNKNOWN)
| # | Filter | Rule | Applies to |

WEIGHTED CRITERIA (weights sum to 100; editable)
| # | Criterion and basis | Weight | 100 points when | 50 points when | 0 otherwise |

THRESHOLDS (editable)
| Setting | Value |
Minimum coverage | ADVANCE at or above | WATCH at or above | Cap tolerance | Duplicate windows

SENSITIVITY
[Two criteria, weights moved, effect on two sample deals]

BACK-TEST
| Past deal | Buyer's decision | Buy box lane | Driving criterion | Disagreement? |

CRITERIA CHECK
[Fundamentals only; no person-level criteria; fair housing check; open questions for counsel]

EXCEPTIONS LOG (empty at start)
REVIEW DATE
```

---

## Quality Checks

- Weights sum to 100 and are printed in the table.
- Every band has stated edges with no gaps or overlaps.
- The cap-rate criterion names its NOI basis and says in-place, not pro forma.
- Every threshold is labeled editable and, where it has no source, labeled an unsourced convention.
- The back-test uses the buyer's real past decisions and does not rewrite them.
- No criterion names or scores a person, a brokerage or an owner.
- No criterion is a protected characteristic or a proxy for one.
- A hard filter with a missing input is UNKNOWN in the examples, never pass or fail.

---

## Red Flags & Dealbreakers

- A buy box with more than about eight weighted criteria, which hides the weights.
- Weights nobody can see, or a score formula the buyer cannot reproduce by hand.
- A cap-rate criterion with no named NOI basis.
- A criterion that scores a broker, a firm or an owner.
- Criteria built on who lives near the property.
- A back-test run only on deals that were bought.

---

## When Data is Missing

- No past deals: build the box from stated preferences, label the back-test NOT RUN, and recommend a re-test after the first ten screened deals.
- Buyer cannot name a band edge: leave the band blank and mark the criterion UNSET so it is excluded from the score and lowers coverage.
- Conflicting statements from two team members: record both, do not choose, and list the question for the owner of the buy box.
- No date or owner: do not mark the box final.

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Eight or more past decisions back-tested; every band edge stated; thresholds confirmed by the box owner; a counsel check on criteria is on file |
| MEDIUM | Back-test on three to seven deals, or one threshold left at the sample value without confirmation |
| LOW | Fewer than three past deals, or several bands unset, or the owner has not reviewed it |

---

## Related Knowledge Bases

- [Deal Sourcing Screening and Listing Data Rules](knowledge/deal-sourcing-screening-and-listing-data-rules.md)
- [Sourcing Outreach and Public Records Rules](knowledge/sourcing-outreach-and-public-records-rules.md)

## Research Basis

- [Buy Box Builder Research](research/deal-sourcing/buy-box-builder-research.md)

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
