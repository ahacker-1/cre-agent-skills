---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Capital Call and Distribution Notice Builder

Draft capital call notices and distribution notices to existing investors with per-investor amounts that foot to the total, the authority and purpose stated, and no bank details anywhere.

---

## When to Use This Skill

Use this skill when a JV, fund or syndication must call capital from, or distribute cash to, investors who are already in the deal. It computes each investor's share, checks the call or distribution against the agreement's notice and funding terms, and drafts the notice. It writes a draft only. The user reviews, sends and owns every notice.

Boundaries.
- The waterfall split of a distribution among tiers comes from [JV Waterfall and Promote Modeler](skills/investor-reporting/jv-waterfall-and-promote-modeler.md). This skill takes those figures as input and does not re-derive them.
- Narrative reporting to investors is [LP Quarterly Update Writer](skills/investor-reporting/lp-quarterly-update-writer.md). Lender-facing packages are [Lender Update Package Builder](skills/capital-markets/lender-update-package-builder.md).
- A notice to default a non-funding partner, or to exercise a remedy, is a legal notice. Draft nothing beyond a factual summary; send the user to counsel.
- A notice that mentions a new offering, a new fund or additional commitments beyond the agreement is outside this skill. Have securities counsel review it first.

---

## What You'll Need to Provide

- The agreement sections that authorize a call or distribution, state the notice period and funding deadline, and describe the consequences of not funding
- Investor schedule: entity names (not personal financial details), commitment or ownership percentage, contributed to date, distributed to date, remaining unfunded commitment
- For a call: total amount, purpose and use of proceeds with the budget or loan document it ties to, due date, and whether the call is pro rata
- For a distribution: total, source (operating, refinance, sale), tier allocation from the waterfall output, any withholding or holdbacks, record and payment dates
- The sender's name and the verified contact the notice should point to (a name and role; the phone number belongs in the agreement or portal, not in the draft unless the user supplies it)
- Prior notices, for consistency with defined terms and numbering

---

## Mission

Produce a notice an investor can act on and an administrator can reconcile: authority cited, amounts that foot, dates that meet the agreement, a clear statement of purpose or source, and a payment-safety statement that keeps bank details out of the message.

---

## Strategy

### Step 1: Authority and Timing Check

Quote the section that permits the call or distribution. Compute the earliest allowable due date from the notice period in the agreement (business days against calendar days as the agreement states). If the requested due date is earlier, say so and show the earliest compliant date. If the agreement requires a minimum notice, an approval, a budget, or a condition (lender consent, reserve level), list each as met, not met or unknown. For distributions, confirm the agreement allows the distribution given reserves, loan covenants and cash-management triggers; ask the user if lender consent is needed.

### Step 2: Compute Each Investor's Amount

- Pro rata calls: investor amount = total x ownership percentage, rounded to cents with the largest-remainder method so the rounded amounts sum exactly to the total.
- Non-pro-rata (for example a call to one class or a sponsor-only call): compute from the stated allocation and say why.
- Check each investor's call against remaining unfunded commitment where the agreement caps calls.
- Distributions: take the investor-class and sponsor amounts from the waterfall output. Show return of capital, preferred return, catch-up and promote lines per the agreement's terms and the tier allocation.
- Footing check: sum of investor amounts equals the total, percentages sum to 100%, cumulative called plus remaining commitment equals total commitment, cumulative distributions tie to the prior notice plus this one.

### Step 3: Write the Notice

A capital call notice contains:
1. Entity name, date of notice, notice number, defined terms
2. Authority: the agreement section
3. Total amount called, each investor's amount, due date and time zone
4. Purpose and use of proceeds, tied to a budget line, loan draw or shortfall, in plain words. State what the money is for; do not describe the investment's prospects
5. Cumulative called, uncalled commitment remaining after this call
6. Consequences of not funding, quoted or closely paraphrased from the agreement with the section number, and no characterization beyond it
7. The payment-safety statement (below)
8. Contact for questions, by name and role

A distribution notice contains:
1. Entity name, date, notice number
2. Total distributed, payment date, record date
3. Source of the cash (operating, refinance, sale) and period
4. Each investor's amount and how it was allocated across return of capital, preferred return, catch-up and promote or split, using the agreement's terms
5. Cumulative distributions to date and any reserve or holdback with its reason
6. Any withholding the administrator has computed, taken from the administrator, not estimated here
7. Tax characterization is the administrator's and accountant's; say the notice does not state it
8. The payment-safety statement, and contact

### Step 4: Payment-Safety Statement and Hard Rule

Every notice carries wording like this, adapted to the sender's real process:

> This notice does not contain wire or account instructions and will never ask you to send them by email. Payment instructions were provided through [the verified channel named in your subscription or investment documents, for example the secure investor portal]. If you receive an email or call that changes where to send funds, do not act on it. Call [name/role] at the telephone number already on file from closing, and confirm before any payment.

Hard rules:
- The draft never contains an account number, routing number, wire instructions, SWIFT or IBAN, or a request for an investor's bank details
- If the user pastes bank details, do not repeat them in the draft. Tell the user to remove them from the notice and send them only through the verified channel
- Tell the user to deliver wire instructions through a verified channel: a secure portal, a call to a known number from the executed agreement, or in-person. The user decides which
- For any changed instruction the notice tells the recipient to call back on a known number first (see FinCEN's 2019 email compromise advisory and the FBI IC3 guidance in [Investor Reporting Standards and Securities Guardrails](knowledge/investor-reporting-standards-and-securities-guardrails.md))

### Step 5: Hand Back as a Draft

Return the notice, the per-investor schedule with footing checks, a list of items the user must confirm (authority, notice period, lender consent, wire channel) and items for counsel (anything about default, remedies or a new offering). State clearly that nothing has been sent.

---

## Output Format

```markdown
# [Capital Call / Distribution] Notice No. [ ] (Draft, not sent)
## Authority and Timing Check
| Requirement | Agreement section | Status (met / not met / unknown) |
|---|---|---|

## Notice Text
(ready to paste, with the payment-safety statement)

## Investor Schedule
| Investor (entity) | % | Amount | Cumulative called/distributed | Remaining commitment |
|---|---:|---:|---:|---:|
| Total | 100% | | | |

## Footing Checks
- Sum of investor amounts equals total: yes / no (difference)
- Percentages sum to 100%: yes / no
- Cumulative figures tie to prior notice: yes / no

## Distribution Tier Allocation (distributions only)
| Tier | Amount | To investors | To sponsor |
|---|---:|---:|---:|

## User Must Confirm Before Sending
## Items for Counsel
## Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Authority section and notice period are cited, and the due date meets the minimum
- Per-investor amounts foot to the total to the cent, and cumulative figures tie to prior notices
- The purpose or source is stated plainly and ties to a budget, loan document or waterfall output
- Consequences of non-funding are quoted from the agreement, not characterized
- The notice contains no bank details and tells the recipient not to act on emailed changes
- The user is told to deliver wire instructions through a verified channel
- No new offering language and no investment prospects
- The draft is labelled not sent

---

## Red Flags & Dealbreakers

- A call with a due date earlier than the agreement permits
- A call whose purpose cannot be tied to a budget, loan draw or shortfall
- A distribution made while a lender cash-management trigger or reserve requirement is unconfirmed
- Investor amounts that do not foot, or a cumulative figure that disagrees with the prior notice
- Any bank detail in the draft, or a request that investors reply with bank details
- A notice that characterizes default consequences more strongly than the agreement does

---

## When Data is Missing

- No agreement section: draft with bracketed placeholders for authority and notice period, mark both "unknown", and set confidence LOW
- No waterfall output for a distribution: show the total and each investor's pro rata share only, and say the tier allocation is not included
- No ownership schedule: do not guess; ask
- No wire channel decided: leave the channel as a bracket and remind the user to set it up before sending
- Missing prior notice: flag numbering and cumulative figures as unverified

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Agreement sections cited, notice period met, schedule foots, tied to a budget or waterfall output, wire channel set |
| MEDIUM | Schedule foots; one item such as lender consent or the prior notice is unconfirmed |
| LOW | Agreement not provided, schedule unverified, or the wire channel and purpose are undefined |

---

## Related Knowledge Bases

- [Investor Reporting Standards and Securities Guardrails](knowledge/investor-reporting-standards-and-securities-guardrails.md)
- [JV Waterfall Mechanics and Promote Structures](knowledge/jv-waterfall-mechanics-and-promote-structures.md)
- [Asset Management Reporting Standards](knowledge/asset-management-reporting-standards.md)

---

## Research Basis

See [Capital Call and Distribution Notice Builder Research](research/investor-reporting/capital-call-and-distribution-notice-builder-research.md).

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
