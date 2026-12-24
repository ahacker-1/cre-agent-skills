---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Renewal Decision Analyst

Run the retain-vs-replace economic comparison on a multifamily property's expiring leases, grouped by unit type and expiration month, and produce a defensible renewal pricing schedule that applies to every lease in a group alike.

---

## When to Use This Skill

Use this skill when a property has a rolling pipeline of expiring leases and the asset manager, revenue manager, or on-site leader must set renewal pricing: what rent to offer for each unit type, how far to move it, and what turnover to budget for. The skill is the right entry point for:

- Monthly / quarterly renewal-batch reviews (the expiring-lease pipeline for the next 60–90 days)
- Overriding or stress-testing output from an algorithmic pricing engine (RealPage AIRM / LRO, Yardi RevenueIQ) before offers go out
- Softening-market environments where new-lease trade-out has gone negative and retention economics dominate
- Mid-hold asset reviews where loss-to-lease gap is widening and the operator is debating a stepped rent-correction plan

It is **not** the right skill for deciding whether a particular resident is offered a renewal, for property-level absorption / lease-up underwriting (separate scope) or for value-add renovation capex decisions that are treated as a standalone program.

---

## Scope Boundary: Pricing by Group, Not by Resident

This skill prices unit types. It does not assess residents.

- **Inputs are about the unit and the market**: unit type, in-place rent, market rent, concession and expiration month. Resident names, incomes, credit reports, payment histories, lease violations, voucher status and length of residence are not needed and are not used. If a source file contains them, ignore those columns.
- **One schedule for every lease in a group.** Every lease of the same unit type expiring in the same period gets the same recommended pricing. Do not vary an offer by resident.
- **No result about a person.** Do not say whether a resident should or should not be renewed, and do not rank, tier or flag residents. If asked, say the property manager makes that decision from the lease, the written policy and local law.

---

## What You'll Need to Provide

- **Rent roll with lease expirations** — unit type, current in-place rent, concessions remaining, and expiration date, with no resident information needed (at minimum for the 60–90 day forward window)
- **Market rent comps** — current achievable market rent per unit type at the subject property (comp-set averaged; as-of today, not as-of lease-signing) and most recent new-lease trade-out (achieved new-lease rent vs. prior in-place rent for the same or comparable unit)
- **Current concession policy** — standard renewal concession structure (if any), new-lease concession structure, and any loss-leader / retention-bonus programs currently in force
- **Unit-turn capex estimate** — operator's actual cost-per-turn benchmark for the property (or property class + submarket if not available; pack defaults will apply — see Section 2 of `knowledge/renewal-economics.md`)
- **Property class and submarket** — Class A / B / C, urban / suburban / tertiary, gateway-metro flag, vintage (pre-1990 flag), Tier 1 cost-of-living flag — to calibrate turn-capex, days-vacant, and leasing-cost defaults

If any of the above is unavailable, the skill should apply pack defaults and explicitly flag the assumption — never silently fill from priors.

---

## Mission

Produce an auditable renewal pricing schedule for the forward pipeline by running the canonical Retain-vs-Replace cost comparison for each lease group, applying rent-bump elasticity constraints, and aggregating into a property-level renewal strategy that closes loss-to-lease without cratering retention.

---

## Strategy

### Step 1: Build the Expiring-Lease Pipeline

Group the leases expiring in the forward window by unit type and expiration month. For each group:

- Count the leases and compute average in-place rent and average concession remaining
- Compute current effective rent per the taxonomy seed rent-definition table (face rent minus amortized concession)
- Attach current market rent for the comparable unit type
- Compute loss-to-lease for the group: `LTL % = (Market Rent − In-Place Rent) / Market Rent × 100`

### Step 2: Split Groups by Loss-to-Lease Band

Where in-place rents within a unit type vary widely, split the group into loss-to-lease bands (for example under 5%, 5–12%, over 12%) so the pricing in Step 6 fits the gap. The split uses rent only.

Set aside two kinds of unit because their economics differ: units scheduled for renovation at the next move-out, and units whose rent is set by a program or regulation rather than by the market.

### Step 3: Compute Retention Cost (average per lease in the group)

```
Retention Cost = Renewal Concession $ (if any)
              + (Market Rent − Renewal Rent) × 12
              + ~$25 administrative cost
```

The `(Market Rent − Renewal Rent) × 12` term is the opportunity cost of renewing below market. If the renewal rent equals or exceeds market rent, this term is zero or negative (a retention *benefit*). [R4]

### Step 4: Compute Turnover Cost (average per turn in the group)

```
Turn Cost = Unit-Turn CapEx
         + Downtime Rent Loss (Days Vacant × Monthly Rent / 30)
         + Leasing Cost Per New Lease
         + New-Lease Concession (annualized)
         − (New-Lease Rent − Current In-Place Rent) × 12    [replacement-lease rent pickup]
```

The final subtraction is the replacement-lease rent pickup — in tight markets this can be positive and materially offsets turn cost; in softening markets (Sun Belt 2024–2025) it is typically zero or negative, which amplifies the case for renewal. [R4]

### Step 5: Apply Pack Default Benchmarks When Operator Data Is Missing

| Class | Unit-Turn CapEx | Days Vacant | Leasing Cost |
|---|---|---|---|
| Class A urban/primary | $3,000 | 15 | $1,000 |
| Class B suburban/primary | $2,200 | 25 | $700 |
| Class C / tertiary | $1,500 | 35 | $500 |

Apply the Tier 1 cost-of-living multiplier (1.30x–1.70x for NYC, SF, Boston, DC, LA) to unit-turn capex and the pre-1990 vintage multiplier (1.10x–1.25x) where applicable. Add 5–15 days to the Days Vacant estimate for winter turns (Dec–Feb). [R4]

### Step 6: Recommend a Renewal Rent Level Within the Elasticity Band

Set one recommended renewal rent or percentage for the group so that:

1. `Retention Cost < Turn Cost` (the renewal-favored rule), AND
2. The rent-bump percentage stays within an acceptable elasticity band — specifically: the **+5 to +7% band is the inflection point** where shopping behavior activates (renewal rate falls roughly 2–3 percentage points per additional 1% of rent bump), and **+10%+ craters retention** (renewal rate drops into the 15–25% range). [R4]
3. The recommended bump does **not** exceed the achievable new-lease trade-out on a comparable unit (floor rule — offering more than the replacement lease can achieve invites the resident to shop and confirm they can do better elsewhere).
4. The loss-to-lease gap supports the proposed bump (a group at 12% below market supports a larger increase than one at 2% below market, because the market alternative is further away).

Apply seasonal modifier: reduce recommended bump by 100–150 bps for Nov–Feb expirations; add 100 bps for May–Aug expirations where LTL gap supports.

### Step 7: Compute Expected-Value Retain vs. Turn

For each candidate renewal rent for the group, weight the Retention Cost by expected renewal probability (from the elasticity table) and compare to Turn Cost × (1 − renewal probability) + Retention Cost × renewal probability. The recommended offer is the one minimizing expected total cost.

### Step 8: Aggregate to Property-Level Renewal Strategy

Roll up the groups to:

- Total expected retention count (and rate)
- Total projected retention cost
- Total projected turn cost (on expected move-outs)
- Forward LTL-gap closure estimate (renewals close ~50–60% of the gap; new leases on turned units close the full gap)
- Aggregate rent-roll impact on a 12-month forward basis

### Step 9: Flag Property-Level Edge Cases

- Group with a large LTL gap (15%+): present a stepped 2-cycle correction beside a one-cycle increase
- Units scheduled for value-add renovation at next move-out: Turn Cost is only *incremental* make-ready over renovation cost — treat as a separate group
- Heavy winter expirations: recommend shifting future lease terms toward May–Aug rather than pushing rent
- Units under a program or regulated rent: exclude from the pricing model
- Rent-control or just-cause jurisdiction: state the cap and have counsel confirm it before offers go out
- Compressed-spread peak market (new-lease > renewal growth): rare — operator may rationally push renewals; requires confirming new-lease trade-out data

---

## Output Format

```markdown
# Renewal Decision Analysis
## Property:
## Analysis Date:
## Forward Window:
## Status: COMPLETE | PARTIAL | FAILED

### Expiring-Lease Pipeline
- Total Expiring Leases:
- Class / Submarket:
- Current Average In-Place Rent:
- Current Average Market Rent:
- Property LTL Gap:

### Renewal Pricing Schedule (same offer for every lease in a group)

| Unit Type | Expiration Month | Leases | Avg In-Place Rent | Market Rent | LTL % | Recommended Renewal Rent | Bump % | Expected Renewal Rate | Avg Retention Cost | Avg Turn Cost | Delta (Turn − Retain) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1BR | ... | ... | ... | ... | ... | ... | +X% | ~Y% | $ | $ | $ |

### Aggregate Renewal Strategy
- Expiring Leases Covered by the Schedule: N
- Expected Retention Rate: ~Z%
- Expected Turnover Count: N units
- Aggregate Projected Retention Cost:
- Aggregate Projected Turn Cost (on expected move-outs):
- Forward 12-Month LTL-Gap Closure Estimate:
- Blended Rent-Roll Change (%):

### Retention-Cost vs Turnover-Cost Summary
- Average Retention Cost per Retained Unit:
- Average Turn Cost per Turned Unit:
- Portfolio-Weighted Retain-vs-Turn Delta:
- Groups Where Retention Is Worth Most (by delta):
- Groups Where Turn Cost < Retention Cost (reprice or budget for turnover):

### Seasonal / Elasticity Considerations
- Peak-Season Expirations (May–Aug):
- Off-Season Expirations (Nov–Feb):
- Groups in +5–7% Elasticity Band (inflection zone):
- Groups in +10%+ Zone (retention-crater risk):

### Edge Cases Flagged
- Large LTL gap:
- Scheduled value-add renovation:
- Program or regulated rents:
- Local rent cap or just-cause rule:
- Winter expiration concentration:

### Key Risks
- ...

### Verdict
RAISE TOWARD MARKET | HOLD RETENTION PRICING | BUDGET FOR HIGHER TURNOVER

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Worked Example (Class B Suburban, Softening Market)

Illustrative calculation for one group, shown per lease, numbers cited to R4 benchmarks.

**Inputs:**
- 1BR units expiring in the same month, Class B suburban Sun Belt, built 2006 (no vintage penalty)
- In-place rent: $1,800/mo
- Current market rent: $1,850/mo (LTL gap = 2.7%)
- Achievable new-lease rent on comparable unit: $1,800/mo (new-lease trade-out of -3% vs. prior lease, consistent with FY 2024 MAA/CPT Sun Belt disclosures) [R4]
- Unit-turn capex: $2,200 (Class B pack default) [R4]
- Days vacant: 28 (slightly above Class B pack default of 25, reflecting Sun Belt competitive pressure) [R4]
- Leasing cost: $700 (Class B Sun Belt pack default) [R4]
- No renewal concession, no new-lease concession

**Retention Cost at proposed renewal rent $1,854 (+3%):**

```
Retention Cost = $0 (no concession)
              + ($1,850 − $1,854) × 12
              + $25
            = $0 + (−$48) + $25
            = −$23 (effectively zero — renewal rent is at/slightly above market)
```

**Turn Cost:**

```
Downtime rent loss = 28 × ($1,800 / 30) = $1,680

Turn Cost = $2,200 (unit-turn capex)
         + $1,680 (downtime)
         + $700 (leasing cost)
         + $0 (no new-lease concession assumed)
         − ($1,800 − $1,800) × 12  [replacement-lease rent pickup is zero in this softening scenario]
         = $4,580
```

**Delta = Turn Cost − Retention Cost = $4,580 − (−$23) = $4,603 in favor of renewal.**

Even at a +3% renewal bump, renewal dominates turn by ~$4,600. [R4]

**Stress test — what if operator pushes renewal to +8% ($1,944)?**

- Per the elasticity curve, renewal rate drops from ~55% baseline (at +3%) to ~35% (at +8%) — a 20 pp reduction. [R4]
- Incremental rent captured on renewals: (8% − 3%) × $1,800 × 12 × 55% retained probability = **$594 in higher rent retained**
- Forgone value from 20 pp higher turn probability: 20% × $4,580 avoided turn cost = **$916 in expected turn cost incurred**
- **Net: pushing to +8% destroys ~$322 of expected value vs. the +3% offer.**

The +3% renewal is the right price for this group. The skill would set the 1BR renewal rent at $1,854 (+3%) for every lease in the group and document that pushing above +3% tips into the elasticity band where expected-value math inverts. This is the canonical shape of most Sun-Belt Class B renewal decisions in a softening 2024–2026 environment.

---

## Quality Checks

- **Retention Cost < Turnover Cost → price to retain.** The core pricing rule. Any group priced above that point must cite a market reason, not a resident characteristic.
- **Recommended renewal bump ≤ achievable new-lease trade-out on comparable unit.** Floor rule. Violation prices the property above its own new leases.
- **Recommended bump stays out of the +10%+ retention-crater zone unless LTL gap is very large AND confirmed by market comps.** Above +10%, expected renewal rate drops to 15–25% — math only works for groups with a 12%+ LTL gap.
- **Seasonal modifier applied.** Nov–Feb expirations reduce recommended bump by 100–150 bps; May–Aug expirations add 100 bps where LTL supports. Absent this adjustment, winter turns materially under-price retention.
- **No resident data used.** The output contains no names, unit numbers, tiers, flags or renew / do-not-renew calls, and every lease in a group has the same recommended price.
- **Replacement-lease rent pickup modeled explicitly.** The `− (New-Lease Rent − Current Rent) × 12` term must appear in every Turn Cost computation — omitting it understates the case for turning in tight markets and is a common modeling error.
- **Pack defaults flagged when used.** Any field defaulted from the pack benchmark table (turn capex, days vacant, leasing cost) must be explicitly tagged in the output, not silently applied.

---

## Red Flags & Dealbreakers

- **Property-wide renewal rate projected below 45%** under the recommended strategy: either pricing is too aggressive, offer timing is late, or service quality is weak. Do not release the schedule without operator review.
- **Recommended renewal bump exceeds confirmed new-lease trade-out by more than 200 bps on any group**: floor-rule violation. The offer is above what the property achieves on new leases. Reduce the bump.
- **Aggregate turn cost exceeds the property's quarterly operating budget for turnover**: the recommended set cannot be physically executed (make-ready capacity, leasing-agent bandwidth). Force a staggered / batched recommendation.
- **Loss-to-lease gap at property > 12% with recommendations that leave the gap unchanged after the cycle**: the renewal program is anchoring LTL, not closing it. Institutional best practice is to set renewal rent at the midpoint between in-place and market — not at in-place.

---

## When Data is Missing

- **Market rent comps unavailable or stale** (>90 days): apply submarket ask-rent average from the most recent Yardi Matrix / ALN / Costar pull; flag confidence as LOW on every group and recommend a pre-release comp-set refresh before offers go out.
- **Operator unit-turn capex benchmark not provided**: fall back to pack defaults by class ($3,000 / $2,200 / $1,500 midpoint), apply Tier 1 multiplier if applicable, flag the assumption in the output. Confidence MEDIUM at best on those groups.
- **New-lease trade-out data not available**: default to the REIT-peer-group indicative ranges by submarket (Sun Belt −3 to −5%, coastal +1 to +3%) per R4, flag the assumption, and recommend that the operator provide actual property-level trade-out before the final offer set is released.
- **Concession policy undefined**: assume zero concession on both renewal and new lease; flag. If actual concession activity is material at the property, the math is materially understated on the Turn Cost side.

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Rent roll complete, current market comps (<30 days), operator-provided turn capex, recent new-lease trade-out data for the property, concession policy documented |
| MEDIUM | Rent roll complete, market comps 30–90 days old OR operator turn capex missing (pack defaults applied) |
| LOW | Rent roll incomplete or stale, market comps >90 days, no new-lease trade-out data, pack defaults applied across multiple inputs |

---

## Related Knowledge Bases

- [Renewal Economics](knowledge/renewal-economics.md) — primary framework source; Retain-vs-Replace formula, rent-bump elasticity curve, turnover cost components, seasonality modifiers
- [Asset Management Benchmarks](knowledge/asset-management-benchmarks.md) — cross-reference for property-level retention/renewal-rate targets and turnover benchmarks
- [Multifamily Benchmarks](knowledge/multifamily-benchmarks.md) — cost-of-living / vintage / catastrophe multipliers applied to turn capex; class-based turnover benchmarks
- [Underwriting Calculations](knowledge/underwriting-calc.md) — canonical Loss-to-Lease, Effective Rent, and Concession formulas (cross-reference only; not redefined here)

---

## Research Basis

- [Renewal Decision Analyst Research](research/asset-management/renewal-decision-analyst-research.md) (R4) — sourced from AvalonBay / Essex / Equity Residential / MAA / Camden / UDR FY 2024 10-Ks and Q4 supplementals, NMHC Quarterly Apartment Markets, NAA 2024 "From Momentum to Management" survey, IREM Income/Expense IQ, RealPage multifamily renewal analytics, Yardi Matrix, ALN Apartment Data, J Turner retention research, RentCafe renter-intent survey, ResMan make-ready benchmarks, Multifamily Executive turnover-cost framework

---

## Structured Output

```json
{
  "skill": "renewal-decision-analyst",
  "property": "{property_name}",
  "analysis_date": "{YYYY-MM-DD}",
  "status": "COMPLETE | PARTIAL | FAILED",
  "confidence_level": "HIGH | MEDIUM | LOW",
  "findings": {
    "expiring_leases_count": 0,
    "pricing_schedule_by_group": [],
    "retention_cost_total": 0,
    "turnover_cost_total": 0,
    "portfolio_retention_strategy": ""
  },
  "uncertainty_flags": [],
  "red_flags": []
}
```

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
