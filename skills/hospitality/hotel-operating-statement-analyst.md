---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Hotel Operating Statement Analyst

Rebuild a hotel's operating statement on the USALI departmental structure, find what is missing or misclassified, and walk from reported revenue to GOP, EBITDA, and EBITDA less replacement reserve with every adjustment shown.

---

## When to Use This Skill

Use this skill when a seller, operator, or borrower hands over a hotel P&L (monthly, TTM, or annual) and you need an underwritable version for an acquisition, refinance, valuation, or lender review. It applies to full service, select service, limited service, extended stay, and resort hotels in the U.S.

It stops at the normalized statement. The market read is [Hotel Market and STR Report Reader](skills/hospitality/hotel-market-and-str-report-reader.md). The forward model, value, debt sizing, and returns are [Hotel Underwriting Model Builder](skills/hospitality/hotel-underwriting-model-builder.md). Management and franchise fee terms are checked in [Hotel Franchise and Management Agreement Reviewer](skills/hospitality/hotel-franchise-and-management-agreement-reviewer.md). Short-term rentals and casinos are out of scope.

This is educational decision support, not accounting, tax, legal, appraisal, or financing advice. USALI is a reporting guide, not GAAP.

---

## What You'll Need to Provide

- Monthly or TTM operating statements, ideally 24 months or more, by department with revenue and expense lines
- The statement's USALI edition or chart of accounts, and the date the operator moved to the 12th edition if it did
- Total keys, days open, and rooms sold by month
- The management agreement and franchise agreement fee terms (base fee percent, incentive fee basis, royalty, marketing, reservation, loyalty, other brand charges) and any fee ramp
- Property tax bills, the assessed value, and any appeal or reassessment risk; insurance policy and premium
- Ground lease rent schedule if the land is leased
- Payroll detail or a payroll full-time-equivalent schedule, if available
- FF&E reserve requirements under the management agreement, franchise agreement, and loan documents
- Capital expenditures for the last three years and the capex plan
- A list of nonrecurring, affiliate, or owner-paid items the seller considers excludable

---

## Mission

Produce a single normalized statement that:

1. Uses one USALI structure across all periods
2. Separates what the property earns before and after the manager and the owner's fixed costs
3. Shows every adjustment from reported to underwritten with a reason and a source
4. States the three profit definitions (GOP, EBITDA, EBITDA less replacement reserve) and which one feeds value and which feeds debt
5. Flags what the lender will do to the number

---

## Strategy

### Step 1: Map the statement to one structure

Use the USALI Summary Operating Statement order:

Operating revenue (rooms, F&B, other operated departments, miscellaneous income) -> departmental expenses -> total departmental profit -> undistributed expenses (administrative and general, IT and telecommunications, sales and marketing, property operation and maintenance, energy water and waste) -> **GOP** -> management fees -> income before nonoperating items -> nonoperating income and expenses (rent, property and other taxes, insurance, other) -> **EBITDA** -> replacement reserve -> **EBITDA less replacement reserve**.

Mark the line each seller figure was found on. If the seller's statement shows "NOI" or "EBITDA" with the reserve or management fee in a different place, rebuild it. The USALI 12th edition FAQ says a format that moves owner expenses such as asset management fees below EBITDA, or presents the reserve differently, is not USALI-conforming.

### Step 2: Edition and mapping check

The 12th Revised Edition was published July 11, 2024, with an adoption date of January 1, 2026. Ask which edition each period uses. If the statement crosses the adoption date or the operator tracked early, re-map these lines to one convention before comparing years:

- Executive lounge costs (new detail in rooms)
- Loyalty program costs: member benefits (rooms), service recovery (administrative and general), program and promotion costs (sales and marketing)
- Utilities, now energy, water, and waste, with waste moved out of property operation and maintenance
- Mini bar, no longer an F&B outlet
- Schedule 16, annual mandatory brand and operator costs, as a reconciliation check on brand fees (it does not map one-for-one to statement lines and should not be used to compare brands)

Write the mapping decision and any figures you could not re-map.

### Step 3: Departmental view

For rooms, F&B, and other operated departments compute revenue, expense, profit, margin, per available room, and per occupied room. Test:

- Rooms revenue ties to the market read: rooms sold x ADR
- F&B revenue and margin against the hotel's service level: STR classes a hotel as full service when F&B exceeds 5% of total revenue and limited service when below 5%. Check that the classification matches what the lender and the brand think
- Other operated departments: parking, spa, resort fees, attrition and cancellation fees. Identify any pass-through recorded gross
- Miscellaneous income: confirm recurring versus one-time

### Step 4: Undistributed expenses

Compute each undistributed line as a percentage of total revenue and per available room. Separate fixed-type lines (administrative, maintenance, utilities, much of IT) from revenue-driven lines (sales and marketing, franchise fees, credit card fees, and management fees). Compare year over year; a line that fell while revenue grew needs an explanation. Payroll: if a payroll FTE schedule exists, compute hours per occupied room and FTEs per 100 keys; STR's FTE convention is hours divided by 2,080.

### Step 5: Management fees, franchise fees, and mandatory brand charges

- Management fee: compute base fee as percent of total revenue and incentive fee in dollars; confirm against the agreement.
- Franchise royalty and marketing: per the franchise agreement, usually on rooms revenue. Compute as percent of rooms revenue.
- Underwrite a management fee at the greater of the contract fee and a market fee for debt. S&P and Fitch both do this. For value, a buyer would renegotiate an above-market affiliate fee (S&P's stated rationale).
- If the franchise agreement has a fee ramp, tie the ramp year to the underwriting year (ramps typically phase out over 2 to 4 years, per Goodwin 2018).

### Step 6: Nonoperating items

Property taxes: confirm the current bill, the assessed value, and whether a sale resets the assessment. Fitch flags reassessments after sales, payments in lieu of taxes, tax abatements, insurance premiums in coastal or weather-prone areas, and ground lease payments as items to check for increases. Insurance: confirm premium against the current policy, not the seller's average. Rent: include ground rent; its escalators and reset dates matter. Other: owner expenses such as asset management fees and partnership expenses sit in nonoperating expenses and inside EBITDA under the 12th edition.

### Step 7: Replacement reserve

State the reserve percentage and its source (management agreement, franchise agreement, loan agreement). Published ranges: management agreements commonly 4% to 5% of gross revenue (Host Hotels FY2025 10-K); S&P 4% to 5% for full service and 5% to 6% for limited service with a floor of 5% for hotels without owned F&B; Fitch a typical minimum of 5% of revenue. The reserve is a notional USALI line, not a GAAP charge. Compare reserve to actual capital spending and the property condition report.

### Step 8: Bridge from reported to underwritten

Build a table of every adjustment:

| Line | Reported | Adjustment | Underwritten | Reason | Evidence | Status |
|---|---|---|---|---|---|---|

Status values: Documented, Reasonable but undocumented, Seller assertion. Do not carry a Seller assertion into the lender case.

### Step 9: Flow-through and margins

Compute year-over-year flow-through = change in GOP / change in total revenue, and flex if revenue fell. Compare to the average GOP margin. Flow-through well above the margin on revenue growth is plausible because some costs are fixed. Flow-through that stays near the margin while fixed-cost lines are flat suggests costs are being deferred. Compute GOPPAR and TRevPAR for comparison with benchmarks.

### Step 10: Three profit lines and what each is used for

| Line | Used for |
|---|---|
| GOP | Operator performance, incentive fee bases, performance tests |
| EBITDA | Comparison to the owner's actual cash before reserve |
| EBITDA less replacement reserve | Value (direct capitalization) when a forward or stabilized year is used, and the starting point for lender NCF |

Lender NCF is then built from the trailing period, with the management fee at the greater of contract and market and reserve at the lender's rate, and haircuts applied. State both the underwriter's EBITDA less reserve and the lender view. Do not size debt from a forward EBITDA less reserve unless the lender has said it will use it.

---

## Output Format

```
HOTEL OPERATING STATEMENT - [Hotel], [City, State]
Periods: [list] | USALI edition by period: [ ] | Keys: [n] | Fee terms source: [documents]

1. NORMALIZED STATEMENT (annual and per key, % of total revenue)
Revenue by department; departmental expenses and profit; undistributed expenses; GOP; management fee; nonoperating items; EBITDA; replacement reserve; EBITDA less replacement reserve.

2. MAPPING NOTES
Edition handling, re-mapped lines, lines that could not be re-mapped.

3. KPIs
Occupancy, ADR, RevPAR, TRevPAR, GOPPAR, margins by department, flow-through or flex year over year.

4. BRIDGE: REPORTED TO UNDERWRITTEN
Adjustment table with status.

5. FEE AND RESERVE CHECK
Management fee, franchise fees, brand charges, reserve: contract vs underwritten vs market-based lender view.

6. FLAGS
Items the lender, brand, or appraiser will change; evidence needed.

7. THREE-LINE SUMMARY
GOP, EBITDA, EBITDA less replacement reserve for the underwriting period and TTM, with a one-line statement of which feeds value and which feeds debt.

8. VERDICT
Reliable / Reliable with adjustments / Not reliable for lender purposes, plus the open items.
```

---

## Quality Checks

1. The chain from revenue to EBITDA less replacement reserve foots to the dollar for every period. Print the check.
2. GOP is before management fee, taxes, insurance, and rent. EBITDA is after them. The reserve is below EBITDA.
3. ADR, RevPAR, and TRevPAR use revenue-weighted aggregation.
4. Fees and reserves recomputed from agreement terms, not copied from the seller.
5. Every adjustment has a status. No Seller assertion is in the lender case.
6. Mapping notes name the USALI edition used per period.
7. Reserve is described as notional and its source is cited.
8. Hotels with a ground lease show ground rent before EBITDA.
9. Nothing in the analysis evaluates any person. The unit is the hotel.

---

## When Data is Missing

- **Only a one-page summary P&L.** Do not build the departmental view. State that departmental profit, margins, and flow-through cannot be tested, and ask for the departmental statement.
- **No agreement terms.** Use placeholders labeled "unsourced rule of thumb" only if the user requests a scenario, and give the ranges with their sources from `knowledge/hotel-operating-metrics-and-usali.md`. Mark the result "Not reliable for lender purposes".
- **Edition unknown.** Treat comparisons across the 2025 and 2026 boundary as unverified.
- **No tax bill.** Show taxes as a placeholder and a reassessment risk flag.
- **No reserve history.** Use the contract percentage and list the capex history as unreconciled.

---

## Confidence Scoring

- **High:** 24 months of departmental statements that foot, agreement fee terms in hand, tax and insurance documents, edition known.
- **Medium:** Departmental statements for TTM only, or missing one document set, or minor mapping gaps.
- **Low:** Summary P&L only, unknown edition, seller adjustments undocumented, or no agreements.

State the score and the one item that would raise it.

---

## Red Flags & Dealbreakers

- Management fee, reserve, or franchise fees missing from a statement labeled NOI
- Income shown above the management fee and called net operating income
- Affiliate management fees below market with a reversion at sale
- Property taxes at a prior-owner assessment with a reset on sale
- F&B revenue recorded gross for events with pass-through costs
- Capex deferred while the PIP or brand standards are coming due
- Large "nonrecurring" add-backs that recur every year
- A statement that mixes USALI 11th and 12th edition conventions across periods with no mapping note
- Revenue growth with flat or falling fixed-cost lines

---

## Related Knowledge Bases

- `knowledge/hotel-operating-metrics-and-usali.md`: formulas, USALI ladder, edition changes, NOI definitions, fee ranges
- `knowledge/hotel-lender-criteria.md`: how lender NCF differs from the borrower's
- `knowledge/underwriting-calc.md`: general CRE formulas

---

## Research Basis

USALI edition, structure, and changes: HFTP and AHLA announcement (2024-07-11), HFTP 12th edition summary and Schedule 16 articles (2024), USALI 12th edition FAQ (HFTP, 2025). Fee and reserve ranges: Host Hotels FY2025 10-K, Apple Hospitality FY2025 10-K, S&P (2025-08-21), Fitch (effective 2026-01-30). Flow-through, FTE, and service classification: CoStar STR glossary. Fee ramps: Goodwin (2018). Full source table: `research/hospitality/hotel-operating-statement-analyst-research.md`.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
