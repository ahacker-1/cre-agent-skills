---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Sourcing Pipeline and Follow-Up Tracker

Keep the acquisitions pipeline in one table: every deal, its stage, whose move it is, the next action with an owner and an absolute date, deadlines such as calls for offers, the questions waiting on a broker, and why each deal was passed. This is educational decision support, not legal, tax, investment, accounting or financing advice. It drafts follow-ups for a person to review and send; it sends nothing.

---

## When to Use This Skill

Use this skill after emails have been triaged and screened, when a team needs to know what to do next on each deal, what is waiting on someone else, which deadlines are coming, and what has gone quiet. It tracks properties and deals. It does not track, score, rank or profile brokers, sellers, owners or any other person: no responsiveness metrics, no hit rates, no "best source" lists. Contacts appear only as the person to whom a question goes. It does not underwrite (use [Financial Model Builder](skills/underwriting/financial-model-builder.md) for multifamily), run a seller-side process (the Brokerage pack's buyer-process and call-for-offers skills are the seller-side counterparts), or write outreach that sends itself.

---

## What You'll Need to Provide

- The deal list from [Broker Email and Listing Triage](skills/deal-sourcing/broker-email-and-listing-triage.md) and the lanes from [Quick Deal Screen](skills/deal-sourcing/quick-deal-screen.md)
- Today's date and the team's time zone
- Names of the people on the buyer's team who own deals or actions
- The buyer's pipeline stages if they differ from the defaults
- Any dated commitments: call-for-offers deadlines, tour dates, NDA dates, offer dates
- What has already been sent, to whom, and when (the user's own record)

---

## Mission

Produce a pipeline table in which every open deal has a stage, a lane, a status of OUR MOVE or WAITING ON THEM, a next action with a named owner and an absolute date, and a reason on file for any passed deal expressed as buy-box criteria. Produce a short follow-up queue that separates what the buyer must do from what is waiting on a broker, and draft only what a person asks for.

---

## Strategy

### Step 1: Set the Stages

Default stages: NEW, SCREENED, INFO REQUESTED, ADVANCED (underwriting review), UNDERWRITING, OFFER OR LOI, UNDER CONTRACT, PASSED, CLOSED. The buyer may rename them. A deal sits in exactly one stage. Lanes from the screen map to stages as a suggestion: ADVANCE becomes ADVANCED once a person accepts it; REQUEST INFO becomes INFO REQUESTED once a question is actually asked; PASS and DOES NOT FIT BUY BOX become PASSED once a person confirms.

### Step 2: Record Whose Move It Is

Label each open item OUR MOVE or WAITING ON THEM. An item waiting on a broker, seller or owner is information and a timer, not an overdue task of the buyer's team. A deal moves from WAITING to OUR MOVE only when a reply arrives or a stated date passes. Closing an item needs evidence (a reply, a document, a decision); with no evidence the item stays open and the tracker says what would close it.

### Step 3: Give Every Action an Owner and an Absolute Date

Write each next action as: action, owner (a role or name on the buyer's team), due date as YYYY-MM-DD with its weekday computed from the date. "Next week" is not a date. If an owner or date is missing, the tracker says so and asks; it does not invent one.

### Step 4: Maintain the Deadline Calendar

List call-for-offers and similar deadlines as absolute dates with weekday and days left, sorted by date. Flag any deadline in the next seven days, and any deadline on a day the buyer cannot work (the user states the days; do not assume). Remind that a deadline set by a seller or broker is theirs, and the tracker records it as stated.

### Step 5: Track Passed Deals by Criterion

When a deal is passed, record the reason as the buy-box criterion that drove it ("H1 property type", "C1 cap rate below 5.50%", "C4 occupancy"). Summarize passes by criterion over a period. If a criterion drives most passes, that is a signal to review the buy box, which is the buyer's decision. Do not summarize passes by sender, brokerage or any person.

### Step 6: Stale and Conflict Rules

- A deal in INFO REQUESTED with no reply after the user's chosen interval is flagged STALE for a person to decide whether to nudge or drop. The interval is an editable convention, not a market standard.
- A deal with unresolved conflicts between versions, or a probable duplicate, carries that flag until a person resolves it.
- A deal on HOLD - VERIFY SENDER stays held until a person confirms the sender through an independent channel; the tracker does not clear holds.

### Step 7: Drafts for a Human to Send

When the user asks for a follow-up draft, produce it as text for a person to review and send, marked DRAFT - NOT SENT, with the question or request, the deal reference, and the owner. Two kinds:

1. **A reply to a broker who wrote to the buyer** (a question about the missing NOI, a request for the rent roll): short, specific, no pressure, no claim the buyer cannot support. No bidding signals, price or buy-box detail unless the user adds them.
2. **A first note to an owner of record** (from [Property and Owner Entity Research](skills/deal-sourcing/property-and-owner-entity-research.md)): only to the lawful business path, with the checklist from [Sourcing Outreach and Public Records Rules](knowledge/sourcing-outreach-and-public-records-rules.md): real named sender, a specific true property-level reason, a physical postal address and an opt-out line for email (CAN-SPAM; opt-outs honored within 10 business days), no texts or recorded calls to mobile numbers (TCPA), state solicitation and do-not-call rules, and counsel review of the program. No claim about the owner's finances, motivation or situation.

Never include a contact's personal phone, personal email or home address. Never send, schedule or auto-send.

### Step 8: Weekly Summary

One page: new deals, advanced, passed (by criterion), stale, deadlines in the next 14 days, holds, and questions waiting on others.

---

## Output Format

```
PIPELINE - [date, weekday]

| Deal | Stage | Lane | Whose move | Next action | Owner | Due (YYYY-MM-DD, weekday) | Flags |

DEADLINE CALENDAR
| Deal | Deadline (date, weekday) | Days left | Note |

FOLLOW-UP QUEUE
OUR MOVE: [..]
WAITING ON THEM: [deal, question, asked on, evidence that would close it]

PASSED (by criterion, this period)
| Criterion | Count | Deals |

DRAFTS (only if requested; DRAFT - NOT SENT; a person sends)

WEEKLY SUMMARY
```

---

## Quality Checks

- Every open deal has a stage, a whose-move label, a next action, an owner and an absolute date.
- Items waiting on others are not listed as overdue tasks of the buyer's team.
- No item was closed without evidence.
- Every deadline has its weekday computed from the date.
- Pass reasons are buy-box criteria; none is attributed to a person or firm.
- No broker or owner metric (response time, hit rate, rank) appears anywhere.
- Drafts are marked DRAFT - NOT SENT and carry the compliance notes where they apply.
- No personal contact details are stored or drafted.

---

## Red Flags & Dealbreakers

- A tracker view or report that ranks senders or brokerages.
- A "hot owner" or "motivated seller" column.
- An action with no owner or no absolute date.
- A draft that makes claims about an owner's situation.
- A held deal cleared without independent verification.
- A deadline that has passed while the deal is still marked OUR MOVE with no action.

---

## When Data is Missing

- No owner for an action: ask for one; write "OWNER NEEDED".
- No deadline date: write "DATE NEEDED"; do not assume.
- No record of what was sent: do not assume it was sent; mark "unknown".
- No reply evidence: keep the item open and state what would close it.
- Today's date missing: ask for it.

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Every open deal has an owner and an absolute date; sent items are confirmed by the user; passed deals carry criterion reasons |
| MEDIUM | Some actions lack owners or dates, or the user has not confirmed what was sent |
| LOW | Only a list of deals with no dates, owners or send history |

---

## Related Knowledge Bases

- [Deal Sourcing Screening and Listing Data Rules](knowledge/deal-sourcing-screening-and-listing-data-rules.md)
- [Sourcing Outreach and Public Records Rules](knowledge/sourcing-outreach-and-public-records-rules.md)

## Research Basis

- [Sourcing Pipeline and Follow-Up Tracker Research](research/deal-sourcing/sourcing-pipeline-and-follow-up-tracker-research.md)

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
