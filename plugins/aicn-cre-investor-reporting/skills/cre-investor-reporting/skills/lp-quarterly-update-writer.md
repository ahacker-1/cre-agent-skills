---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# LP Quarterly Update Writer

Draft a quarterly (or annual) update to existing investors in a JV, fund or syndication in which every number traces to an input the user supplied, bad news comes first and in plain words, and every projection is labelled.

---

## When to Use This Skill

Use this skill when a sponsor or asset manager must report to people who already hold an interest: property and portfolio performance, leasing, capital plan, debt, capital account activity and the status of the waterfall. It writes the letter. It does not send it, and it is not an offering or marketing document.

Boundaries.
- [Quarterly Asset Review Writer](skills/asset-management/quarterly-asset-review-writer.md) produces the institutional, ten-section asset review from operating data and the variance work. Use it first when an operating review is needed. This skill writes the investor-facing letter, takes that review's figures as source inputs and does not repeat its operating analysis.
- [JV Waterfall and Promote Modeler](skills/investor-reporting/jv-waterfall-and-promote-modeler.md) computes the capital account and promote figures that go into the letter's capital account section.
- [Capital Call and Distribution Notice Builder](skills/investor-reporting/capital-call-and-distribution-notice-builder.md) writes the notices; this letter can summarize them.
- Do not use this skill to solicit new investors. A line about a next fund, deal or raise turns an update into a possible offering communication. Stop and have securities counsel review before any such line goes out.

This is a drafting aid, not legal or compliance advice. The user reviews, sends and owns the letter.

---

## What You'll Need to Provide

- Reporting period, entity name, the audience (all investors or one class) and the delivery date
- Source documents or numbers: the operating statement or quarterly asset review, budget, rent roll summary, leasing activity, loan statement and covenant results, capital account statements, the waterfall output, capex tracker, any appraisal or valuation the agreement requires
- Prior letters, so statements stay consistent
- What the agreement requires in the update (sections, deadlines, defined terms)
- Known issues: defaults, covenant tests, litigation, casualty, tenant failures, delays, cost overruns, valuation changes
- Any forward-looking statements the user wants to make, with the assumptions behind them

---

## Mission

Write a clear, honest letter whose every figure can be traced to a supplied source, in which actual results, budget and projections are never mixed, and in which a reader learns the worst news in the first half page.

---

## Strategy

### Step 1: Build the Source Ledger First

List every figure the letter might use, with an ID, the value, the period, the source document and page or cell, and whether it is stated or computed (with the formula). Use a ledger like:

| ID | Figure | Value | Period | Source | Stated or computed |
|---|---|---:|---|---|---|

Rules:
- A number with no ledger row does not appear in the letter
- A computed number shows its formula and inputs
- Net and gross returns are separate rows with the fees inside them listed
- Figures from the quarterly asset review or the waterfall model are cited to that output and date
- A conflict between two sources is listed and resolved by asking the user; do not pick one silently

### Step 2: Triage the News

Sort items into: bad news (missed budget, covenant trip, default, tenant loss, cost overrun, delay, valuation decline, distribution reduced or suspended, capital call needed, litigation, casualty), neutral and good. Material bad news that the user knows and the draft leaves out is a defect. Ask the user about anything the sources imply but do not state.

### Step 3: Draft in This Order

1. **What investors need to know now.** Two to five sentences. The worst news first. State what happened, when it was learned, the dollar effect on the investment and on distributions, what is not yet known, and what happens next with a date. Use plain verbs: "we missed", "the loan is in default", "we are reducing the distribution". Do not use softeners such as "challenges" or "headwinds" in place of facts. Do not bury bad news in an appendix.
2. **Performance against budget and last period.** Actuals only, from the ledger. Show variance in dollars and percent and the cause, in one line each. Say whether a variance is timing or permanent only if a source supports it.
3. **Leasing and operations.** Occupancy, rent roll changes, tenant events, collections, expenses.
4. **Capital plan and costs.** Spend to date against budget, schedule, change orders, remaining funding and source of the funds.
5. **Debt.** Balance, rate, maturity, extension tests, covenant results and any waivers, reserves, rate cap status.
6. **Capital accounts and the waterfall.** Contributions, distributions in the period and to date, pref balance, promote status, and any clawback exposure, taken from the modeler output or the administrator's statements and described in the agreement's defined terms. State whether any returns shown are gross or net, which fees are inside them, and the formula. See [Investor Reporting Standards and Securities Guardrails](knowledge/investor-reporting-standards-and-securities-guardrails.md) for how the NCREIF PREA standards ask returns to be disclosed.
7. **Outlook (projections).** Everything forward-looking goes in this section only, under a heading that says it is a projection. Each projection states its basis, the date prepared, the key assumptions and what would change it, and is never presented as a result or a promise. Include a downside as well as a base case where the sources allow. Do not use words such as "will" for outcomes that depend on markets, tenants or lenders.
8. **Upcoming dates.** Calls, distributions, loan events, meetings, reports due.
9. **Contact and how to ask questions.** Through the channel in the agreement.

### Step 4: Number Trace and Tone Pass

Produce a number-trace table that lists every figure in the final text against its ledger ID. Delete any figure with no match. Then read the draft for: unlabelled projections, adjectives that characterize performance without a figure ("strong", "solid"), omitted known bad news, claims about the future stated as fact, comparisons to benchmarks without a cited source, and any sentence that could read as inviting a new investment.

### Step 5: Hand Back as a Draft

Return the letter, the number-trace table, the open questions for the user and a note listing anything counsel should review (any distribution reduction or default notice, any forward-looking text, any valuation, any statement about performance that may be reused). State that the letter has not been sent.

---

## Output Format

```markdown
# [Entity] Investor Update, [Period]
(Draft for review. Not sent.)

## What You Need to Know Now
## Performance Against Budget
## Leasing and Operations
## Capital Plan
## Debt
## Capital Accounts and Distributions
## Outlook (Projections)
Projection basis, date prepared, key assumptions, what would change it.
## Upcoming Dates
## Questions

---
## Number Trace (for the sender, not for investors)
| Figure in text | Ledger ID | Source | Stated or computed |
|---|---|---|---|

## Open Questions for the Sender
## Items for Counsel or Compliance Review
## Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Every number in the letter appears in the number-trace table and in the source ledger
- No number is invented, rounded into a different claim, or carried from memory
- The worst news is in the opening section, in plain words, with the date it was learned and the next step with a date
- Actuals, budget and projections sit in separate labelled sections, and every projection has a basis, a date and assumptions
- Gross and net returns are labelled and the fees inside them are named
- Defined terms match the agreement and prior letters
- The letter contains no bank details, no request to invest and no mention of a new offering
- The draft says it has not been sent

---

## Red Flags & Dealbreakers

- A figure the sources cannot support
- Known material adverse facts left out, or softened until they read as neutral
- Projections written as results, or targets presented as expected returns
- Performance language that could be reused as marketing, or any line inviting additional investment
- A capital account section that does not tie to the waterfall model or the administrator
- A distribution change, default or covenant event described without the investor-level dollar effect

---

## When Data is Missing

- No source for a figure the user asks for: leave it out and list it as missing; do not estimate
- No capital account data: ship an operating-only letter labelled as such and say capital account information will follow separately
- No budget: report actuals and prior period only
- Conflicting numbers: stop and list the conflict for the sender to resolve
- No prior letters: flag that consistency could not be checked

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Source ledger complete, every figure traced, waterfall output or administrator statement supplied, prior letter checked |
| MEDIUM | Most figures traced; one or two sections lean on a summary rather than a source document |
| LOW | Several sections lack sources, figures conflict, or known issues are unconfirmed |

---

## Related Knowledge Bases

- [Investor Reporting Standards and Securities Guardrails](knowledge/investor-reporting-standards-and-securities-guardrails.md)
- [JV Waterfall Mechanics and Promote Structures](knowledge/jv-waterfall-mechanics-and-promote-structures.md)
- [Asset Management Reporting Standards](knowledge/asset-management-reporting-standards.md)

---

## Research Basis

See [LP Quarterly Update Writer Research](research/investor-reporting/lp-quarterly-update-writer-research.md).

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
