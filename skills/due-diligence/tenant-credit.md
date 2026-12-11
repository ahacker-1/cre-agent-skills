---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Rent Roll Stability Analyst

Evaluates how stable the income on a multifamily rent roll is: lease mix, concentration, expiration schedule, expected renewal rate and bad-debt allowance. Produces a property-level income stability score that informs underwriting assumptions. Individual residents are not assessed.

---

## When to Use This Skill

Use this skill when you have a property's rent roll and need to assess the stability of the current rental income before making an acquisition decision. It is most valuable during due diligence when you want to understand how much revenue is at risk from non-renewals, identify problematic concentrations, and set defensible bad-debt and vacancy assumptions for your underwriting model.

---

## Scope Boundary: Property Totals Only

This skill measures a rent roll. It does not assess residents.

- Resident names, incomes, employers, credit reports, credit scores and individual payment histories are not needed. If a source file contains them, ignore those columns and leave them out of the output.
- Do not rate, score, rank or flag an individual resident, and do not say whether anyone is creditworthy or should be renewed.
- Report counts, shares and averages for the property. A company that leases space or a block of units may be named when its share of revenue is a concentration risk.

---

## What You'll Need to Provide

- **Rent roll data** — unit number, lease start date, lease end date, monthly rent, security deposit, unit status (occupied/vacant/NTV/down/model/employee), unit type, and lease type (standard/month-to-month/Section 8/corporate) for every unit
- **Property details** — property name, address, total unit count, property class (A/B/C/D)
- **Market rent data** (optional) — market rents by unit type for comparison; if not provided, reference the Multifamily Benchmarks knowledge base
- **Property-level collections history** (optional) — total uncollected rent or total delinquency by month, if the seller provides it
- **Section 8 contract rents** (optional) — if any units are subsidized, provide the HAP contract amounts

---

## Mission

Measure income stability across the property. For large properties (>50 units), process the rent roll in batches if needed. Produce a property-level assessment that informs underwriting risk assumptions.

---

## Strategy

### Step 1: Receive and Validate the Rent Roll

- Read the rent roll and extract lease records
- Build the lease data model:

| Field              | Description                                         |
|--------------------|-----------------------------------------------------|
| unit_number        | Unit identifier                                     |
| lease_start        | Lease commencement date                             |
| lease_end          | Lease expiration date                               |
| monthly_rent       | Current monthly rent                                |
| deposit            | Security deposit amount                             |
| status             | Occupied, Vacant, NTV, Down, Model, Employee        |
| unit_type          | Studio, 1BR, 2BR, 3BR, etc.                        |
| lease_type         | Standard, Month-to-Month, Section 8, Corporate      |
| move_in_date       | Original move-in date                               |

- Validate: total unit count matches the property details provided, no duplicate unit numbers
- Count: total tenants, occupied, vacant, NTV, down, model/employee

### Step 2: Batch Processing Decision

For properties with more than 50 units, process leases in batches of up to 50 units at a time. For each batch:

1. Calculate lease term remaining for each unit
2. Classify lease status: Active, Expiring Soon (<90 days), Month-to-Month, Expired
3. Total the deposits held and compare them with one month of rent for the batch
4. Total the units and rent under subsidy contracts

Aggregate all batch results into the property totals after processing.

For properties ≤50 units, analyze all leases directly using Steps 3-7.

### Step 3: Assess Lease Mix

Summarize the rent roll:

| Mix Category              | Metric                                             |
|---------------------------|-----------------------------------------------------|
| Residential vs Commercial | % of units/revenue from each (if mixed-use)        |
| Individual vs Corporate   | % of leases held by individuals vs companies        |
| Market Rate vs Subsidized | % of units at market vs Section 8/LIHTC/other       |
| Lease Type               | % Standard, Month-to-Month, Short-term              |
| Tenant Tenure             | % < 1 year, 1-3 years, 3-5 years, 5+ years         |

Compare the mix with typical ranges for the property class in the Multifamily Benchmarks knowledge base. Subsidy contracts matter here for their contract terms and expiration dates.

### Step 4: Identify Concentration Risks

| Risk Type                    | Threshold                         | Severity |
|------------------------------|-----------------------------------|----------|
| Single company >10% revenue  | Any company >10% of GPI           | HIGH     |
| Subsidy contracts >50%       | >50% of rent under contracts with a near expiration | MEDIUM |
| Month-to-month >25%         | >25% of tenants on MTM            | MEDIUM   |
| Corporate tenant >15%       | Single corporate tenant >15% units | HIGH     |
| Single unit type >70%       | Over-reliance on one unit type     | LOW      |

For each concentration risk identified:
- Calculate the exposure (% of revenue or units)
- Assess the impact if that concentration fails
- Recommend mitigation strategies

### Step 5: Analyze Lease Expiration Schedule

Build a month-by-month expiration calendar for the next 24 months:

For each month:
- Count leases expiring
- Sum rent at risk
- Calculate % of total rent expiring

Flag:
- Any single month with >15% of leases expiring → HIGH risk
- Any quarter with >30% of leases expiring → HIGH risk
- More than 40% of leases expiring in next 12 months → MEDIUM risk
- Significant clustering around any single date → investigate cause

### Step 6: Estimate the Property Renewal Rate

Start from the property's own trailing renewal rate. If it is not available, use the class benchmark. Then adjust the rate for the property as a whole:

| Factor | Raises the expected rate | Lowers the expected rate |
|---|---|---|
| Average in-place rent vs market | At or below market | More than 10% above market |
| Share of leases month-to-month | Low | High |
| Average time since first lease at the property | Longer than class norm | Shorter than class norm |
| Property condition trend | Improving | Declining |

Calculate:
- Expected property renewal rate, with the starting point and each adjustment shown
- Revenue at risk from turnover (annual expiring rent x (1 - expected renewal rate))
- Projected turnover rate

### Step 7: Calculate the Income Stability Score

Aggregate all analysis into a single property-level score (0-100):

| Component                   | Weight | Score Basis                                       |
|-----------------------------|--------|---------------------------------------------------|
| Occupancy stability         | 20%    | Physical occupancy rate                           |
| Lease quality               | 20%    | % on standard leases vs MTM                      |
| Average tenure              | 15%    | Property average vs class norm                    |
| Concentration risk          | 15%    | Inverse of concentration (lower = better)         |
| Expiration distribution     | 15%    | Evenness of expiration schedule                   |
| Renewal probability         | 15%    | Expected property renewal rate                    |

Score interpretation:
- 80-100: EXCELLENT — Low risk, stable income
- 60-79: GOOD — Manageable risk, some areas to watch
- 40-59: FAIR — Moderate risk, active management needed
- 20-39: POOR — High risk, unstable income
- 0-19: CRITICAL — Severe income instability

---

## Output Format

```json
{
  "property": "{property_name}",
  "analysis_date": "{YYYY-MM-DD}",
  "status": "COMPLETE | PARTIAL | FAILED",

  "processing_method": "DIRECT | BATCHED",
  "batch_count": 0,

  "rent_roll_summary": {
    "total_units": 0,
    "occupied_units": 0,
    "vacant_units": 0,
    "ntv_units": 0,
    "down_units": 0,
    "model_employee_units": 0
  },

  "lease_mix": {
    "residential_pct": 0,
    "commercial_pct": 0,
    "individual_pct": 0,
    "corporate_pct": 0,
    "market_rate_pct": 0,
    "section_8_pct": 0,
    "other_subsidized_pct": 0,
    "standard_lease_pct": 0,
    "month_to_month_pct": 0,
    "short_term_pct": 0,
    "tenure_distribution": {
      "less_than_1yr": 0,
      "one_to_3yr": 0,
      "three_to_5yr": 0,
      "over_5yr": 0
    },
    "avg_tenant_tenure_months": 0
  },

  "concentration_risks": [
    {
      "risk_type": "",
      "company_or_category": "",
      "exposure_pct": 0,
      "revenue_at_risk": 0,
      "severity": "HIGH | MEDIUM | LOW",
      "mitigation": ""
    }
  ],

  "lease_expiration_schedule": {
    "next_12_months": {
      "total_expiring": 0,
      "pct_of_total": 0,
      "rent_at_risk": 0,
      "monthly_detail": [
        {
          "month": "YYYY-MM",
          "count_expiring": 0,
          "rent_expiring": 0,
          "pct_of_total": 0,
          "risk_flag": false
        }
      ]
    },
    "next_13_to_24_months": {
      "total_expiring": 0,
      "pct_of_total": 0,
      "rent_at_risk": 0
    },
    "peak_expiration_month": "",
    "peak_expiration_pct": 0,
    "clustering_flags": []
  },

  "renewal_analysis": {
    "expected_renewal_rate_pct": 0,
    "starting_point": "property_trailing | class_benchmark",
    "projected_turnover_rate_pct": 0,
    "revenue_at_risk_from_turnover": 0
  },

  "bad_debt_allowance": {
    "estimated_annual_bad_debt_pct": 0,
    "estimated_annual_bad_debt_amount": 0,
    "basis": "property_collections_history | class_benchmark"
  },

  "income_stability_score": {
    "total_score": 0,
    "rating": "EXCELLENT | GOOD | FAIR | POOR | CRITICAL",
    "component_scores": {
      "occupancy_stability": 0,
      "lease_quality": 0,
      "tenant_tenure": 0,
      "concentration_risk": 0,
      "expiration_distribution": 0,
      "renewal_probability": 0
    }
  },

  "risk_flags": [],
  "recommendations": [],
  "confidence_level": "HIGH | MEDIUM | LOW",
  "data_quality_notes": [],
  "uncertainty_flags": [
    {
      "field_name": "",
      "reason": "estimated | assumed | unverified | stale_data | interpolated",
      "impact": "Description of what downstream analysis this affects"
    }
  ]
}
```

---

## Quality Checks

Before finalizing output, run all of the following checks:

**Schema and Math**
- Verify all required output fields are present, non-null, and correctly typed
- All strategy steps have produced output or a documented data gap
- All lease expiration counts sum to the total occupied unit count
- All mix percentages sum to approximately 100%

**Numeric Sanity**

| Field | Valid Range | Flag If |
|-------|-----------|---------| 
| concentrationRisk | LOW, MEDIUM, HIGH | Invalid enum |
| largestCompanyExposure | 0.0 - 1.0 | Outside range |
| delinquencyRate | 0.0 - 1.0 | Outside range or > 0.30 (warning) |
| expectedRenewalRate | 0.0 - 1.0 | Outside range |
| leaseExpirations sum | Must equal totalUnits | Sum mismatch |

**Rent Roll Validation**
- Lease record count matches the unit count provided
- All lease start dates are before lease end dates
- No rent is negative or exceeds 3x market median for unit type
- Income stability score is between 0 and 100
- The output contains no resident name and no rating of an individual resident
- All occupied units have an expiration date or MTM designation

**Confidence Scoring**
- Set confidence_level based on data completeness
- Populate uncertainty_flags for any estimated or assumed values

---

## Red Flags & Dealbreakers

| Dealbreaker | Detection Criteria |
|------------|-------------------|
| Rent roll does not reconcile | Scheduled rent on the rent roll cannot be tied to reported collections and the seller cannot explain the difference |

Immediately set `severityRating = "CRITICAL"` and add to `risk_flags` with category `"dealbreaker"` if this dealbreaker is triggered. Continue analysis but surface the dealbreaker prominently in findings.

---

## When Data is Missing

**If lease type (standard/MTM/Section 8) is not provided:**
- Classify leases without an end date or with very short remaining terms as month-to-month
- Note the classification assumption in `data_quality_notes`
- If subsidy contracts cannot be identified, note this as a data gap and recommend verification with the seller

**If market rent data is not provided:**
- Reference the Multifamily Benchmarks knowledge base (knowledge/multifamily-benchmarks.md) for typical rent ranges by unit type and property class
- Note the substitution in `uncertainty_flags`

**If property-level collections history is not available:**
- Estimate bad debt based on property class benchmarks from the Multifamily Benchmarks knowledge base:
  - Class A: 0.5-1.0% of GPI
  - Class B: 1.0-2.0% of GPI
  - Class C: 2.0-4.0% of GPI
  - Class D: 4.0-8.0% of GPI
- Flag as an estimate in `uncertainty_flags`

For any assumed or estimated value:
- Add to `uncertainty_flags`: `{ "field": "{name}", "reason": "Data unavailable - using {method}", "confidence": "LOW" }`
- Continue analysis; do not halt for non-critical data gaps

---

## Confidence Scoring

Rate the overall confidence of your analysis using this rubric:

| Level | Criteria | When to Assign |
|-------|----------|---------------|
| **HIGH** | All primary data sources available, no significant assumptions, cross-references validate | Complete data, no workarounds needed |
| **MEDIUM** | Most data available, 1-2 assumptions made with reasonable basis, minor cross-reference gaps | Some estimates used, benchmarks substituted for actuals |
| **LOW** | Significant data gaps, multiple assumptions, limited ability to cross-reference | Major data unavailable, heavy reliance on estimates |

Include in output:
```json
{
  "confidence": "HIGH|MEDIUM|LOW",
  "confidenceFactors": [
    { "factor": "{description}", "impact": "positive|negative", "detail": "{explanation}" }
  ]
}
```

---

## Related Knowledge Bases

For deeper analysis, pair this skill with:
- [Underwriting Calculations](knowledge/underwriting-calc.md) for bad debt assumptions and vacancy projections
- [Multifamily Benchmarks](knowledge/multifamily-benchmarks.md) for lease mix, renewal and turnover norms by class
- [Risk Scoring Framework](knowledge/risk-scoring.md) for concentration risk scoring methodology

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
