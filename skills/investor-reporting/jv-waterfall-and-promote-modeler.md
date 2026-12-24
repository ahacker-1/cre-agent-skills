---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# JV Waterfall and Promote Modeler

Model how a JV or sponsor-led equity vehicle splits cash between the capital partner, the sponsor's co-invest and the sponsor's promote, tier by tier and period by period, and prove the result conserves cash.

---

## When to Use This Skill

Use this skill when you need the dollars: a projected or actual distribution run through a defined waterfall, a comparison of promote structures, the promote at several exit values, or a reconciliation of an administrator's distribution to the agreement. It fits acquisitions, value-add and development JVs, recapitalizations and hold / sell decisions where the split changes the answer.

Boundaries. This skill computes. To read an agreement and find ambiguous or one-sided terms, use [JV Agreement Economics Reviewer](skills/investor-reporting/jv-agreement-economics-reviewer.md). To compare competing capital offers before one is chosen, use [Capital Stack Term Sheet Comparator](skills/capital-markets/capital-stack-term-sheet-comparator.md) or [Rescue Capital Comparator](skills/capital-markets/rescue-capital-comparator.md); once a JV is chosen, come back here for the waterfall math. To present results to investors, use [LP Quarterly Update Writer](skills/investor-reporting/lp-quarterly-update-writer.md). The hold, sell or refinance decision itself is [Hold, Sell or Refi Analyst](skills/asset-management/hold-sell-refi-analyst.md), which takes this skill's LP and sponsor outputs as inputs. This is educational analysis, not legal, tax, accounting or investment advice, and the agreement controls every definition.

---

## What You'll Need to Provide

- The waterfall provisions of the agreement, with section numbers, or a plain description of each term. Any term you cannot provide will be marked MISSING and modeled under a stated assumption.
- Dated contributions, including capital calls after closing, and the split between the capital partner and the sponsor's co-invest
- Dated distributable cash, or the property cash flow and exit assumptions to derive it, plus reserves and any sponsor fees paid outside the waterfall
- Hurdles: pref rate, simple or compounding, start date, order of capital and pref, each promote tier's split and hurdle (IRR, equity multiple or both), catch-up terms
- Scope: single deal, or several deals under one set of terms (deal-by-deal against whole-fund), and any clawback terms
- The question: a distribution to compute, an exit-value sensitivity, a reconciliation, or a structure comparison

---

## Mission

Turn the agreement's words into a transparent period-by-period waterfall, show who gets which dollar and why, state every convention, and give the sponsor's and investors' returns on an after-promote, after-fee basis that someone can check by hand.

---

## Strategy

### Step 1: Build the Term Map Before Any Math

Fill the term map in [JV Waterfall Mechanics and Promote Structures](knowledge/jv-waterfall-mechanics-and-promote-structures.md): pref accrual, compounding, start date, cumulative or not, order inside the pref tier, hurdle measure, hurdle owner, catch-up, promote basis, American or European, scope, clawback and fees outside. Mark every row STATED (with section number), ASSUMED or MISSING. A MISSING term gets the more common reading stated aloud and a sensitivity to the other reading in Step 5. Do not pick a convention silently.

### Step 2: Build the Dated Cash Timeline

- List each contribution with its date and the investor split. If the sponsor's co-invest share changes between calls, say so; the reference model assumes a constant share and a varying share needs a custom model.
- List each distributable cash event with its date. Reconcile gross cash to distributable cash: gross cash less reserves held back less sponsor fees paid outside the waterfall. Show fees on their own line and never inside the promote.
- Use actual dates. Time is actual days divided by 365, the XIRR convention.

### Step 3: Run the Waterfall in Bands

Process events in date order, contributions before distributions on the same date, following the algorithm in the knowledge base:
1. Band 1, return of capital and pref. Under a compounding pref, track one balance growing at the pref rate. Under a simple pref, accrue on unreturned capital only and pay in the order the agreement states.
2. Catch-up if any. Size it from `X = p * P / (c - p)` and require the catch-up share to exceed the target.
3. Each promote tier. The band holds the remaining investor requirement divided by one minus the promote. Measure IRR hurdles on the investor's cash flows after promote. Measure equity-multiple hurdles on cumulative investor contributions. For "both" use the larger requirement and for "either" the smaller.
4. Residual at the last split.

If a code tool is available, run `scripts/jv_waterfall.py` from the repository with a JSON input (the knowledge base shows the fields) and show the output. If not, run the algorithm by hand or in a spreadsheet and show each band. The script is not required to use this skill.

### Step 4: Prove It

Do all of these and show the results:
- **Conservation.** In every period, LP + co-invest + promote + fees outside = gross cash. Contributions split to the same total.
- **Hand check one band.** Recompute the first tier boundary yourself: capital x (1 + rate)^(days / 365), adjusted for interim calls and distributions.
- **Pref-only check.** With cash equal to the pref hurdle, the LP's XIRR equals the pref rate.
- **Edge case.** Run a case that never clears the pref and confirm no promote is paid.
- **Co-invest check.** The LP result in a pari passu case should scale with the LP's capital share against a no-co-invest run.

### Step 5: Sensitize

Run and show:
- Exit value across a range and exit date earlier and later
- Compounding against simple pref, and each MISSING term's alternative reading
- IRR hurdle against equity-multiple hurdle for the same tier, and which one binds at each exit date
- Catch-up on and off, and full against partial
- Whole-deal against deal-by-deal when more than one deal is under the terms, and the promote paid deal-by-deal that a whole-fund test would not pay, as the clawback exposure
- The single-deal clawback screen: if the LP has not reached its pref hurdle at the as-of date, the lesser of promote received and the shortfall

### Step 6: Report What the Structure Does

State, for each case: LP total distributions, IRR and multiple after promote and fees; sponsor co-invest return; promote paid and promote as a share of total profit; the band where the last dollar fell; how close the result is to the next hurdle. If an exit date or value is within a small margin of a hurdle, say the structure gives the sponsor a timing incentive there and let the reader judge. Hand the LP's numbers to the update writer or the hold / sell analyst.

---

## Output Format

```markdown
# JV Waterfall Model
## Deal / Scope / As-of date:
## Term Map
| Term | Reading used | Status (STATED / ASSUMED / MISSING) | Section | Alternative reading tested |
|---|---|---|---|---|

## Cash Timeline
| Date | Contribution | Gross cash | Fees outside | Distributable |
|---|---:|---:|---:|---:|

## Waterfall by Period
| Date | Band | Amount | To LP | To GP co-invest | To GP promote |
|---|---|---:|---:|---:|---:|

## Results
| Party | Contributions | Distributions | Profit | IRR (act/365) | Multiple |
|---|---:|---:|---:|---:|---:|
| LP (after promote and fees) | | | | | |
| GP co-invest | | | | | |
| GP promote | n/a | | | | |
| Fees outside the waterfall | n/a | | | | |

## Checks
- Cash conserved every period: PASS / FAIL (largest difference)
- Hand-checked tier boundary: calculation and result
- Pref-only IRR check, never-clears-pref case, co-invest scaling case

## Sensitivities
| Case | LP IRR | LP multiple | Promote paid | Promote % of profit | Binding hurdle |
|---|---:|---:|---:|---:|---|

## Clawback / Whole-Fund Screen
## Open Terms and Questions for Counsel
## Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Every term has a status and a section number or an assumption; none is silently chosen
- Cash is conserved in every period and contributions match across parties
- At least one tier boundary was recomputed by hand and agrees with the model
- IRR hurdles are measured on investor cash flows after promote
- Fees outside the waterfall appear on their own line and reconcile to the fee schedule
- A never-clears-pref case and a mid-hold capital call case were run when the deal has either feature
- Gross and net return labels are stated, and the dates and day-count convention are named
- Any result that depends on an ASSUMED term is shown beside the alternative reading

---

## Red Flags & Dealbreakers

- A promote paid before capital and pref are back, with no clawback, escrow or guarantee in the agreement
- A hurdle defined on project IRR when the investor's net IRR would clear later
- A catch-up measured against a profit base that is undefined or circular
- Fees outside the waterfall with no cap, no subordination and no schedule
- Model output that does not match the administrator's distribution and no one has reconciled the term map
- A sponsor co-invest whose share varies by call, modeled with a constant share
- Tax allocations, preferred equity inside the stack or recap resets that this model does not cover

---

## When Data is Missing

- No agreement text: build the term map from the user's description, mark every row ASSUMED, and set confidence LOW
- No contribution dates: do not annualize; ask for dates or return a multiple-only result and say IRR cannot be computed
- No fee schedule: model gross-to-net with fees at zero and flag that results are overstated for the LP
- Ambiguous language: model each reading and show the difference in dollars
- Unclear whether the sponsor's co-invest bears promote: run both and show both

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Agreement text in hand, every term STATED, dated cash flows, checks passed, and the result reconciles to an administrator figure or a second calculation |
| MEDIUM | Most terms STATED, one or two ASSUMED with alternative readings shown, checks passed |
| LOW | Agreement not seen, several terms ASSUMED or MISSING, or the structure includes features the model does not cover |

---

## Related Knowledge Bases

- [JV Waterfall Mechanics and Promote Structures](knowledge/jv-waterfall-mechanics-and-promote-structures.md)
- [Investor Reporting Standards and Securities Guardrails](knowledge/investor-reporting-standards-and-securities-guardrails.md)
- [Underwriting Calculations](knowledge/underwriting-calc.md)
- [Rescue Capital and Pref Equity](knowledge/rescue-capital-and-pref-equity.md)

---

## Research Basis

See [JV Waterfall and Promote Modeler Research](research/investor-reporting/jv-waterfall-and-promote-modeler-research.md). The reference calculator is `scripts/jv_waterfall.py` with tests in `tests/test_jv_waterfall.py`; the worked examples in the knowledge base are reproduced by those tests.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
