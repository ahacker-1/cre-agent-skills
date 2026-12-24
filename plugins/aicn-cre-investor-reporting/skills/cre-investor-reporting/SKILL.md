---
name: cre-investor-reporting
description: "CRE Investor Reporting suite - 5 specialist skills for U.S. JV waterfall and promote modeling, JV agreement economics review, LP quarterly updates, capital call and distribution notices, and investor question responses. Reporting to existing investors only."
argument-hint: "[task-description]"
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# CRE Investor Reporting Suite

You have access to 5 specialist skills for U.S. commercial real estate joint venture economics and reporting to existing investors.

Scope: reporting to investors who already hold an interest. Soliciting new investors is out of scope. Offering materials, marketing communications, performance claims and projections for a raise go to the user's securities counsel. Notices never contain bank or wire details.

## Available Skills

| Skill | File | Use When |
|---|---|---|
| JV Waterfall and Promote Modeler | `skills/jv-waterfall-and-promote-modeler.md` | User needs distributions computed or checked under a preferred return, IRR or equity-multiple hurdles, tiered promote, catch-up, co-invest or clawback |
| JV Agreement Economics Reviewer | `skills/jv-agreement-economics-reviewer.md` | User needs the economic terms of a JV or LP agreement extracted, mapped to defined terms, and checked for gaps and ambiguity |
| LP Quarterly Update Writer | `skills/lp-quarterly-update-writer.md` | User needs an investor letter in which every number traces to a supplied input and bad news is stated plainly |
| Capital Call and Distribution Notice Builder | `skills/capital-call-and-distribution-notice-builder.md` | User needs a capital call or distribution notice drafted from agreement terms, with payment-safety language and no bank details |
| Investor Question and DDQ Response Builder | `skills/investor-question-and-ddq-response-builder.md` | User needs investor questions or a diligence questionnaire turned into source-cited draft answers with approvals and counsel gates |

## How to Use

1. Read the user's request to determine which skill is needed.
2. Load the full skill file, for example: `Read skills/jv-waterfall-and-promote-modeler.md`.
3. Load relevant knowledge files when the skill asks for them.
4. Follow the Strategy steps exactly.
5. Produce output in the specified format.
6. Run Quality Checks before delivering results.

For deeper analysis, load knowledge bases:

- `knowledge/jv-waterfall-mechanics-and-promote-structures.md` - order of cash, hurdles, catch-up, co-invest, clawback and verified worked examples
- `knowledge/investor-reporting-standards-and-securities-guardrails.md` - ILPA and NCREIF PREA context, securities-law guardrails, payment-fraud rules
- `knowledge/underwriting-calc.md` - canonical CRE formulas
- `knowledge/rescue-capital-and-pref-equity.md` - preferred equity and rescue capital terms
- `knowledge/asset-management-reporting-standards.md` - asset-level reporting conventions

If the user says "$ARGUMENTS", use that to determine which skill to load.

## Quick Reference

**JV Waterfall and Promote Modeler** - Order of cash, pref accrual, IRR and multiple hurdles, tiered promote, catch-up, GP co-invest, whole-deal or deal-by-deal, clawback screen, fees outside the waterfall, cash conservation check.

**JV Agreement Economics Reviewer** - Capital, distribution, fee, default, clawback and reporting terms extracted in the agreement's own words, mapped to defined terms, with ambiguities listed for counsel.

**LP Quarterly Update Writer** - Source-tagged letter, bad news first, actuals separate from labelled projections, gross and net labelled, distribution check before sending.

**Capital Call and Distribution Notice Builder** - Notice drafted from agreement terms, components that add to the total, fixed payment-safety statement, no bank details, verified-channel instruction to the user.

**Investor Question and DDQ Response Builder** - Questions classed by what it takes to answer them safely, source-cited answers, prior-answer reconciliation, approval routing and counsel gate for prospective-investor questionnaires.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
