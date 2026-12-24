---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# JV Agreement Economics Reviewer

Read the economic provisions of a JV agreement, operating agreement or LPA and produce a section-cited issue list: what each party gets, when, under what conditions, and where the words are ambiguous, circular, missing or one-sided.

---

## When to Use This Skill

Use this skill when a sponsor, capital partner, asset manager or investor has a near-final or signed agreement and needs to understand its economics: capital contributions and calls, default remedies, the distribution waterfall and promote, fees paid to the sponsor and its affiliates, reporting rights, transfers and exit mechanics, GP removal and what happens to the promote. It works at the level of the agreement, the entity and the deal. It does not assess any named person's character, credit, net worth or suitability.

Boundaries. This skill finds and explains terms; it gives no legal advice, and counsel decides what to negotiate or sign. To compute the dollars under the terms, use [JV Waterfall and Promote Modeler](skills/investor-reporting/jv-waterfall-and-promote-modeler.md). To compare competing capital proposals before a counterparty is chosen, use [Capital Stack Term Sheet Comparator](skills/capital-markets/capital-stack-term-sheet-comparator.md) or [Rescue Capital Comparator](skills/capital-markets/rescue-capital-comparator.md). For full lease, loan and closing-document review, use the legal and closing skills in this repo. This skill stops at the equity agreement's economics and control rights over cash.

---

## What You'll Need to Provide

- The agreement, or the economic articles (capital, distributions, fees, reporting, transfers, default, removal, dissolution), with exhibits and any side letters
- Which party the user is: capital partner, sponsor, or a third-party adviser
- The business deal in a paragraph: asset, capital stack, hold, plan, who funds what
- Defined terms section, because economic provisions lean on definitions
- Any term sheet the agreement was drafted from, so deviations can be flagged
- The question or worry: negotiating, closing, or understanding a signed deal

---

## Mission

Make the agreement's economics legible and testable: restate each economic term in plain words with its section number, list what is undefined or inconsistent, show the dollar effect of the ambiguity where it matters, and hand counsel a precise list of questions.

---

## Strategy

### Step 1: Map the Economic Provisions

Build a table of section, topic and one-line plain restatement for each of these. Mark any missing topic.
- Initial and additional capital: amounts, caps, dates, whether mandatory, notice period, who may call, what the call can be used for
- Failure to fund: member loan, dilution formula, preferred equity from the funding partner, forfeiture, buyout at a discount, loss of promote, removal of the operator, fee clawback, cure period, and any guarantee. Practitioner sources describe several of these as common remedies (dilution, partner loans, preferred equity, forfeiture, loss of promote or removal of the operator), and dilution multiples above 1x the shortfall are used in some agreements (Allen Matkins, 2020). Dilution can carry tax consequences, so flag it for tax advice.
- Distributions: order of cash, definition of distributable cash, who sets reserves, timing of distributions, the waterfall (see Step 2)
- Fees and reimbursements to the sponsor and its affiliates: acquisition, asset management, development, construction management, property management, leasing, disposition, financing; caps, subordination, approval, audit
- Reporting and information rights: statements, frequency, deadlines, audit right, books and records, capital account statements, tax forms
- Major decisions and consents that move cash: budget, capex, debt, sale, refinance, affiliate contracts
- Transfers, buy-sell, put and call rights, drag and tag, valuation method for buyouts, deadlock
- Removal and termination: causes, effect on promote, fees, and the sponsor's interest
- Dissolution and liquidation order, and clawback

### Step 2: Test the Waterfall Language

For the waterfall, check that each of these is answered in the text. Use the term map in [JV Waterfall Mechanics and Promote Structures](knowledge/jv-waterfall-mechanics-and-promote-structures.md).
- Pref rate, simple or compounding, compounding frequency, accrual base, start date, cumulative or not
- Meaning of return of capital, and the order of capital and pref
- Hurdle measure for each tier (IRR, equity multiple, both or either) and whose cash flows it is measured on
- Catch-up: share, target, profit definition, gross or net of fees and reserves, operating or liquidating distributions
- Promote tiers and splits, with no tier defined by reference to another that refers back
- Treatment of the sponsor's co-invest: pari passu, bears promote or not
- Deal-by-deal or whole-deal scope, operating promote (American) or none until all capital and pref are back (European), and the clawback clause, cap, tax adjustment, timing and security
- Fees outside the waterfall, and whether they are paid before distributable cash

For each unanswered item, record the plain question and the two readings. Where the readings differ in dollars, ask the modeler skill to run both and quote the difference.

### Step 3: Look for Structural Issues

Flag, with the section cited:
- Terms that favor one side without a counterweight (for example a promote paid from operations with no clawback, or fees that rank ahead of the pref)
- Circular or undefined definitions
- Inconsistent defined terms between sections or between the agreement and a term sheet
- Remedies for non-funding that could produce a result far out of proportion to the shortfall
- Reporting rights that do not let the capital partner verify the waterfall (no audit right, no capital account statement, no notice of promote paid)
- Control over reserves and distributable cash held by the party that benefits from the timing
- Consent rights that can be used to block a sale after the promote hurdle has been reached
- Anything the term sheet promised that the agreement omits

### Step 4: Quantify Where It Matters

For each material ambiguity, state the dollar effect on a stated case and show how it was found (use the modeler skill). If the case is illustrative, label it illustrative and say which inputs the user supplied.

### Step 5: Write the Questions

Produce a numbered list of questions for counsel, each with the section, the issue, the two or more readings and the economic stake. Mark each item as clarify, negotiate, accept or ask-the-other-side. Tell the user plainly that the review does not replace counsel and that tax allocations, regulatory status and enforceability are for qualified professionals.

---

## Output Format

```markdown
# JV Agreement Economics Review
## Agreement / Parties (by entity name) / User's role / Date reviewed:

### 1. Economic Map
| Topic | Section | Plain restatement | Status (clear / ambiguous / missing) |
|---|---|---|---|

### 2. Waterfall Term Map
| Term | Reading | Status | Section | Alternative reading and dollar effect |
|---|---|---|---|---|

### 3. Issues
| # | Section | Issue | Why it matters | Dollar effect (if quantified) | Severity (High / Medium / Low) | Action (clarify / negotiate / accept / ask) |
|---|---|---|---|---|---|---|

### 4. Questions for Counsel

### 5. What This Review Did Not Cover
(tax allocations, regulatory status, enforceability, side agreements not provided)

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Every issue cites a section number or says the text is silent
- Each plain restatement matches the agreement's words and does not add a term that is not there
- Dollar effects come from a reproducible calculation and are labelled illustrative
- Nothing in the review evaluates any named individual's financial strength, character or suitability
- Severity ratings explain why, and no severity is based on an unsourced market norm
- The review states what it did not cover and recommends counsel review before signature

---

## Red Flags & Dealbreakers

- Promote paid before capital and pref are returned, no clawback or escrow, and no audit right
- Sponsor fees paid ahead of investor distributions with no cap or approval right
- Dilution or forfeiture remedies keyed to a short cure period and a large multiple of the shortfall, with no notice requirement
- Hurdles measured on a base the investor cannot verify
- A waterfall that cannot be reproduced from the text alone
- Reporting that does not tie capital accounts and promote paid to the waterfall

---

## When Data is Missing

- Only part of the agreement: review the part provided, list sections not seen, and set confidence LOW
- No defined terms: treat every capitalized term as undefined and list them
- Side letters or amendments not provided: state that economic rights may differ
- No term sheet: skip the deviation check and say so

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Full executed agreement with exhibits and definitions reviewed; every waterfall term answered or flagged |
| MEDIUM | Full draft, or the economic articles with definitions; a few items depend on documents not seen |
| LOW | Excerpts only, no definitions, or a summary instead of the text |

---

## Related Knowledge Bases

- [JV Waterfall Mechanics and Promote Structures](knowledge/jv-waterfall-mechanics-and-promote-structures.md)
- [Investor Reporting Standards and Securities Guardrails](knowledge/investor-reporting-standards-and-securities-guardrails.md)
- [Rescue Capital and Pref Equity](knowledge/rescue-capital-and-pref-equity.md)

---

## Research Basis

See [JV Agreement Economics Reviewer Research](research/investor-reporting/jv-agreement-economics-reviewer-research.md).

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
