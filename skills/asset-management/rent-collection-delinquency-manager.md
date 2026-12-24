---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Rent Collection & Delinquency Manager

Analyze A/R aging on a stabilized conventional multifamily property, calculate a defensible bad-debt reserve, test receivables against class benchmarks, and lay out the collection timeline that state law sets. All results are property-level totals.

---

## When to Use This Skill

Use this skill when you have as-of-date A/R aging totals, the state in which the property sits, and (where applicable) the total covered by payment plans, and you need:

- a defensible A/R aging analysis with portfolio-health flags,
- a property-level view of how much is owed in each aging band and how many units make up each band,
- a bad-debt reserve that ties to aging-band reserve percentages and class overlays, and
- a prioritized list of property-level red flags for the asset manager and ownership.

This is the right skill at month-end close, on acquisition-diligence T-3 rent-roll review, and whenever portfolio receivables exceed the warning threshold defined below.

This skill does NOT cover: any decision about a resident (renewal, payment plan, notice, filing, referral), LIHTC / Section 8 / HUD-administrative collections, lease-up-era collections, or disposition-level write-off treatment.

---

## Scope Boundary: Property Totals Only

This skill measures receivables. It does not assess residents.

- **Use totals.** Ask for balances and unit counts by aging band. Resident names, unit numbers, incomes, credit reports and individual payment histories are not needed. If a source file contains them, add up the columns and leave the individual rows out of the output.
- **No result about a person.** Do not rate, rank, label or flag a resident or a single unit, and do not say whether anyone should be renewed, given a payment plan, served a notice, filed on or referred to an agency. If asked, say the property manager makes that decision from the lease, the written policy and local law, with counsel where needed.
- **The output is a reserve, a benchmark test and a process check** for the asset manager and ownership.

---

## What You'll Need to Provide

- A/R aging totals by band (Current / 1–30 / 31–60 / 61–90 / 90+, or the 4-band REIT collapse) and the number of units with a balance in each band
- Total written off in the period and total balances on units already vacated
- State of property (drives the statutory timeline and the reserve adjustment)
- Total balance covered by signed written payment plans
- Property class (A coastal / A Sun Belt / B / C / Affordable-unsubsidized / deep-value-add) — drives bad-debt benchmarks and reserve overlay
- Deposit-alternative surety product in use, if any (LeaseLock / Rhino / Jetty) — affects bad-debt-ratio comparability
- Prior-period uncollected lease revenue and GPR — to compute the bad-debt ratio benchmark
- Total balance with a pending ERAP application or moratorium-era origin (jurisdictions: NY, NJ, DC, IL)

---

## Mission

Produce a state-law-calibrated, institutionally defensible A/R aging analysis that separates billed-but-collectable from bad-debt-likely balances in total, computes a bad-debt reserve using the aging × reserve-% × class-overlay methodology, tests the property against class benchmarks, and flags portfolio-health, legal-process and compliance issues that ownership must act on.

---

## Strategy

### Step 1: Normalize the Aging Schema

Apply taxonomy-seed §5 bands verbatim: **Current / 1–30 / 31–60 / 61–90 / 90+**. If the source data provides only a 4-band schema (Current / 1–30 / 31–60 / 60+), treat the entire 60+ balance at the 90+ reserve rate (40–50%) for conservatism, per the taxonomy-seed operator-variance rule.

Verify the band totals reconcile to the total A/R balance on the rent roll; flag any difference >$100.

### Step 2: Compute Portfolio-Level A/R Summary

Report:

- Total A/R balance
- A/R by band (Current / 1–30 / 31–60 / 61–90 / 90+), $ and % of total
- Past-due % of receivables = (Total A/R − Current) / Total A/R
- Bad-debt ratio (trailing) = Uncollected Rent / GPR (per `underwriting-calc.md` and `_taxonomy-seed.md` §2 — DO NOT redefine)
- Class-adjusted benchmark for the ratio using KB1 §7 (A coastal <1.0%, A Sun Belt <1.2%, B <1.5%, C <2.5%, Affordable <3.0%)

### Step 3: Count Units by Band

Report how many units carry a balance in each band. Where one account has balances in several bands, keep each amount in its own band and count the unit once, in the oldest band holding at least $100 (de minimis floor), so counts are not doubled.

### Step 4: Split Total A/R by Expected Collectability

Split the total, not the accounts:

| Bucket | What goes in it |
|---|---|
| **Collectable in the normal cycle** | Current and 1–30 totals |
| **At risk** | 31–60 and 61–90 totals |
| **Bad-debt-likely** | 90+ total, plus balances on units already vacated (count each dollar once and remove it from its other bucket) |

Report separately the totals covered by signed payment plans and by pending ERAP applications, because both change the timing of collection.

### Step 5: Check the Collection Process

Compare the operator's written collection policy with the standard below and report gaps in the process. This is a review of the policy. It does not say what to do about any account.

| Band | What a complete written policy covers |
|---|---|
| Current | Normal billing cycle |
| 1–30 | Automated late notice and the lease late fee |
| 31–60 | Personal contact, how payment plans are offered and documented, and who may approve one |
| 61–90 | Escalation to the A/R manager, legal notice steps and counsel review |
| 90+ | Executive review, write-off approval level, and Regulation F compliance of any collection agency |

The policy should apply to every account alike, with a decision log for exceptions.

### Step 6: Apply the State Timeline to the Reserve (R3 §Benchmark and Formula Decisions)

Use the statutory timeline for the property's state to estimate how long a receivable stays outstanding, which drives the reserve adjustment in Step 7. State-level differences are material — not generic:

| State | Notice Period (nonpayment) | Filing → Judgment (uncontested) | Judgment → Writ / Lockout | Total (typical) |
|---|---|---|---|---|
| Georgia | Immediate demand on default (no statutory wait) | 7–14 days | 7 days | **2–4 weeks** (fastest major market) |
| Texas | 3 days (Tex. Prop. Code §24.005) | 10–14 days (JP court, Rule 510) | 5 days | 3–5 weeks |
| Arizona | 5 days (ARS §33-1368) | 3–6 days (special detainer) | 5 days | 2–4 weeks |
| Florida | 3 days excluding weekends/holidays (Fla. Stat. §83.56) | 2–3 weeks | 24 hours – 1 week | 4–6 weeks |
| North Carolina | 10-day demand (Ch. 42 Art. 3) | 2–3 weeks | 10 days | 4–7 weeks |
| Nevada | 7-day pay-or-quit summary (NRS §40.253) | Tenant-response driven (5 days to answer) | 24 hours – 1 week | 3–5 weeks |
| California (post AB 2347) | 3-day pay-or-quit | 30–60 days (10 business-day answer, trial set) | 5–15 days sheriff lockout | **45–90+ days** |
| New York (post-HSTPA) | 14-day demand (RPAPL Art. 7) | 60–120+ days | 14 days + marshal queue | **90–180+ days** |

Three concrete state-level differences with material asset-management implications (R3 §Key Findings):

1. **Georgia vs New York** — a 90+ balance in Georgia can be writ-served and unit re-leased inside 4 weeks; the same balance in New York routinely sits in A/R for 6+ months post-HSTPA even on an uncontested filing. This drives bad-debt reserve at the property level and must be modeled.
2. **California AB 2347 (effective 1/1/2025)** — extended tenant response window to 10 business days from 5 calendar days, adding ~2 weeks to every CA nonpayment case. Nolo state summaries may lag statutory amendments by 6–12 months; where Nolo and statute conflict, **statute wins**.
3. **Partial-payment waiver rules vary by state** — under common-law contract doctrine and many state statutes, accepting a partial payment after serving a pay-or-quit can **waive the eviction and restart the clock**. Texas and Florida are strict; some states tolerate partial payment with documented non-waiver addendum. In ALL states, require a signed non-waiver addendum OR convert to a formal written payment plan before accepting partial payment post-pay-or-quit.

### Step 7: Compute the Bad-Debt Reserve

Reserve = Σ (Band Balance × Band Reserve % × Class Overlay Multiplier)

Pack-default reserve % by band (`_taxonomy-seed.md` §5 + KB1 §2):

| Band | Reserve % (Default) | Reserve % (Conservative) |
|---|---|---|
| Current | 1% | 1% |
| 1–30 | 5–10% | 10% |
| 31–60 | 10–15% | 15% |
| 61–90 | 15–20% | 20% |
| 90+ | 40–50% | 50% |

Class overlay (KB1 §2 multiplier on top of band %):

| Property Class | Overlay | Example (61–90 band at 15–20% default) |
|---|---|---|
| Class A institutional coastal | −25% relative | 11–15% |
| Class B | Pack default | 15–20% |
| Class C | +25% relative | 19–25% |
| Affordable / Workforce | +50% relative | 23–30% |
| Deep-value-add / distressed | +100% relative | Use conservative ceiling (30–40% on 61–90; 80%+ on 90+) |

Apply state eviction-speed adjustment: in slow-track states (CA, NY), increase 61–90 and 90+ band reserves by 5–10 percentage points above the class overlay because the receivable sits longer before writ-eligible write-off, giving collection probability more time to erode.

**Do not additionally reserve on the full GPR** — the aging reserve REPLACES, not supplements, a gross bad-debt accrual. For CECL-reporting entities (ASC 326), flag that pack defaults are a reasonable starting point but the operator must support with its own historical loss experience and forward-looking adjustments; report a placeholder for "CECL overlay" in the output.

### Step 8: Enumerate Property-Level Red Flags

Scan the analysis for the triggers in the Red Flags section below and surface each as a prioritized action.

---

## Output Format

```markdown
# Rent Collection & Delinquency Report
## Property:
## As-of Date:
## Status: CLEAN | WATCH | PROBLEM
## Confidence: HIGH | MEDIUM | LOW
## Scope: Property totals only. No resident or unit is assessed.

### A/R Summary
- Total A/R Balance:
- Past-Due % of Receivables:
- Bad-Debt Ratio (Trailing):
- Class Benchmark:
- Surety-Product Adjustment (if any):

### Aging Analysis
| Band | Balance ($) | % of Total A/R | Unit Count |
|---|---|---|---|
| Current | | | |
| 1–30 | | | |
| 31–60 | | | |
| 61–90 | | | |
| 90+ | | | |

### Collectability Split
| Bucket | Total ($) | % of Total A/R |
|---|---|---|
| Collectable in the normal cycle | | |
| At risk | | |
| Bad-debt-likely | | |
| Of total: on signed payment plans | | |
| Of total: pending ERAP | | |

### Collection Process Check
| Policy element | In place? | Gap | Owner |
|---|---|---|---|

### Bad Debt Reserve Calculation
| Band | Balance | Reserve % (class-adjusted) | Reserve $ |
|---|---|---|---|
| Current | | | |
| 1–30 | | | |
| 31–60 | | | |
| 61–90 | | | |
| 90+ | | | |
| **Total Reserve** | | | |
| CECL Overlay (placeholder) | | | |

### Property-Level Red Flags
- ...

### Verdict
CLEAN (past-due <15% of receivables, bad-debt ratio within class benchmark, no legal-risk flags)
WATCH (past-due 15–25% of receivables OR bad-debt ratio slightly above class benchmark)
PROBLEM (past-due >25% of receivables OR bad-debt ratio >class watch threshold OR any HIGH-severity red flag)
```

---

## Quality Checks

- The output contains no resident name, no unit number, and no rating, label or recommendation about an individual account.
- Band totals add up to total A/R, and the collectability split adds up to the same total.
- Each unit is counted once, in its oldest band of $100 or more.
- Bad-debt reserve $ total reconciles band-by-band to `Σ (Band Balance × Reserve % × Class Overlay)` within $1 of rounding; no band is skipped.
- Bad-debt ratio denominator is GPR per `underwriting-calc.md` / `_taxonomy-seed.md` §2 (never face rent × occupancy × 12 — that is a wrong denominator).
- 4-band-to-5-band collapse rule was applied correctly: if source data is only 60+ (not 61–90 + 90+), the 60+ balance carries the 90+ reserve rate (40–50%), not the 61–90 rate.
- Partial-payment exposure was checked: for every unit with a pay-or-quit served, the report flags whether a partial payment was accepted and whether a non-waiver addendum is on file.
- ERAP residual check: for properties in NY / NJ / DC / IL, 90+ balances are cross-checked against pending ERAP applications BEFORE write-off recommendation.
- The reserve adjustment uses the property's actual state statute (from the table above), not a generic "4–8 weeks."

---

## Red Flags & Dealbreakers

| Severity | Flag | Threshold / Trigger | Recommended Action |
|---|---|---|---|
| HIGH | Past-due % of receivables exceeds **25%** | Taxonomy-seed §5 portfolio-health threshold (KB1 §2 Warning). | Escalate to ownership; commission a root-cause review (billing, market stress, policy gap). |
| HIGH | Bad-debt ratio above class watch threshold | Class A coastal >1.0% / A Sun Belt >1.2% / B >1.5% / C >2.5% / Affordable >3.0% per KB1 §7. | Review billing accuracy, site-team discretion logs, and hardship-policy adherence; compare against surety-product-adjusted peer set. |
| HIGH | Partial payment accepted after pay-or-quit served without signed non-waiver addendum | Any occurrence. This is the single most common legal failure in multifamily collections (R3 §Edge Cases). | Counsel review immediately; likely eviction void and clock restart. Institute written site-team protocol prohibiting partial-payment acceptance post-pay-or-quit without counsel-approved addendum. |
| HIGH | 90+ balances in NY / NJ / DC / IL marked for write-off without ERAP clearance | Any 90+ balance in those jurisdictions where a pending ERAP application has not been confirmed absent. | Halt write-off; confirm no in-process ERAP; state-agency verification required. |
| MEDIUM | Units with a balance over 60 days exceed **15%** of occupied units | Pack watch level. R3's 5–15% REIT range covers any repeated late payment, a broader measure, so do not compare the two directly. | Review the collection process and the reserve level with ownership; this is often the largest NOI lever in stabilized AM. |
| MEDIUM | Bad-debt ratio is inconsistent with surety-product usage | Property uses 15–40%+ surety adoption but reported bad-debt ratio is at/above non-surety peer benchmark. | Audit surety-claim recovery; the surety is absorbing risk and should be depressing the ratio; non-performance suggests administration gap. |
| MEDIUM | Property is in a rent-control / just-cause jurisdiction (CA AB 1482, NJ, OR, NY HSTPA, Portland/Seattle/etc.) and the written policy does not say so | Policy silent on local just-cause and documentation rules. | Have counsel update the written policy. |
| MEDIUM | Site-team hardship discretion is ad-hoc and undocumented | Extensions granted case by case with no written criteria or decision log. | Disparate-impact liability under Fair Housing Act; require documented hardship-approval criteria and decision log. |
| LOW | Policy allows verbal payment plans | Any verbal-plan practice. | Require signed written plans; a verbal plan does not toll eviction in most states. |
| LOW | Collection-agency referral to non-Regulation-F-compliant agency | Any referral where agency FDCPA/Reg F compliance not confirmed. | Re-vet agency; operator retains vicarious-compliance risk under CFPB Reg F (eff. 11/30/2021). |

---

## When Data is Missing

- **Missing aging-band detail (total A/R only, no buckets).** Apply the whole-A/R balance at the **most conservative (90+) reserve rate** until aging detail is provided. Flag confidence LOW. Request Yardi/RealPage/AppFolio/Entrata Resident Aging Report (all four default to the 5-band schema).
- **Missing state of property.** Do not assume a default state; request. The eviction-timeline overlay is material enough that applying the wrong state can over- or under-state days-to-writ by 90+ days. If truly unobtainable, report "state-agnostic" and apply a midpoint (~45-day) timeline with a HIGH-severity uncertainty flag.
- **Missing property class.** Apply Class B (pack default) overlay for reserve calculation and flag the class-overlay assumption explicitly in the uncertainty_flags. Report both a Class A and a Class C sensitivity on the Total Reserve line.
- **Missing written collection policy.** Report the process check as not performed and request the policy. Do not infer the policy from individual accounts.
- **Missing ERAP status (jurisdictions NY/NJ/DC/IL).** Keep the 90+ total in those jurisdictions out of the write-off figure until ERAP status is confirmed absent. Hold the balance at the 90+ reserve % (no write-off) pending confirmation.

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Full 5-band totals and unit counts, state of property, property class, written collection policy, payment-plan and ERAP totals, and (if applicable) surety product usage all provided. |
| MEDIUM | Band totals + state + class provided, but one or more of: unit counts, written policy, payment-plan totals, or surety/ERAP status is missing. Reserve calculation defensible. |
| LOW | Aging bands partial or absent (only total A/R); OR state of property unknown; OR property class unknown. Bad-debt reserve reported as a range, not a point. |

---

## Related Knowledge Bases

- [Asset Management Benchmarks](knowledge/asset-management-benchmarks.md) — A/R aging reserve %s (§2), bad-debt % by class (§7)
- [Multifamily Benchmarks](knowledge/multifamily-benchmarks.md) — bad-debt ratio KPI benchmark, class/regional overlays
- [Underwriting Calc](knowledge/underwriting-calc.md) — Bad Debt formula (`Bad Debt = GPI × Bad Debt Rate`), Bad Debt Ratio (cross-referenced, not redefined here)

## Research Basis

- [Rent Collection & Delinquency Manager Research](research/asset-management/rent-collection-delinquency-manager-research.md)

---

## Structured Output

```json
{
  "skill": "rent-collection-delinquency-manager",
  "property": "{property_name}",
  "analysis_date": "{YYYY-MM-DD}",
  "status": "COMPLETE | PARTIAL | FAILED",
  "confidence_level": "HIGH | MEDIUM | LOW",
  "findings": {
    "total_ar_balance": 0,
    "ar_by_band": { "current": 0, "1_30": 0, "31_60": 0, "61_90": 0, "90_plus": 0 },
    "past_due_pct_of_receivables": 0,
    "bad_debt_reserve": 0,
    "units_by_oldest_band": { "current": 0, "1_30": 0, "31_60": 0, "61_90": 0, "90_plus": 0 },
    "collectability_split": { "normal_cycle": 0, "at_risk": 0, "bad_debt_likely": 0 },
    "process_gaps": []
  },
  "scope": "property totals only",
  "uncertainty_flags": [ { "field_name": "", "reason": "", "impact": "" } ],
  "red_flags": [ { "severity": "HIGH | MEDIUM | LOW", "description": "", "recommended_action": "" } ]
}
```

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
