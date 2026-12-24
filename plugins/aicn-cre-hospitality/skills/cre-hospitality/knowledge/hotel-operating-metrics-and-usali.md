# Hotel Operating Metrics and USALI

Formulas, statement structure, and NOI definitions for U.S. hotel analysis. Use it as the shared reference for the hotel market reader, operating statement analyst, underwriting model builder, agreement reviewer, and financing fit skills.

**Last updated:** 2026-12-24. Source notes, URLs, and access dates are in `research/hospitality/hotel-operating-metrics-and-usali-research.md`.

**Scope:** U.S. hotels (full service, select service, limited service, extended stay, resort) owned by an investor and run by a third-party manager or a franchisee. Short-term rentals, casinos and gaming operations, timeshare, and condo-hotel unit sales are out of scope. Ranges are published market context with dates, not repo defaults. Validate current local market conditions, brand standards, and lender terms before relying on any figure here. This is educational decision support, not legal, tax, accounting, investment, or financing advice.

---

## 1. Core Formulas

| Metric | Formula | Notes |
|---|---|---|
| Rooms available | Keys x days in period | Count keys in service. Rooms out of order or taken out for renovation: see edge cases. |
| Occupancy | Rooms sold / rooms available | STR glossary definition |
| ADR | Room revenue / rooms sold | Revenue-weighted. Never average monthly ADRs. |
| RevPAR | Room revenue / rooms available = ADR x occupancy | STR glossary definition |
| TRevPAR | Total operating revenue / rooms available | Also written Total RevPAR; follows from the RevPAR definition applied to total revenue. Use it to compare full-service hotels |
| GOPPAR | Gross operating profit / rooms available | STR glossary definition |
| Flow-through % | (Change in GOP / change in total revenue) x 100 | STR glossary definition. Used when revenue rises versus budget or prior year. |
| Flex % | (1 - change in GOP / change in total revenue) x 100 | STR glossary definition. Used when revenue falls. |
| Per key | Any dollar amount / keys | Price, NOI, debt, PIP cost, reserve |
| Per occupied room (POR) | Departmental revenue or expense / rooms sold | Common for F&B and expense benchmarking |
| FTE | Hours worked / 2,080 | STR glossary; USALI 12th adds a payroll FTE schedule (Schedule 15) |

**Checks that catch most errors**

- Sum monthly rooms revenue before computing annual ADR. Annual ADR = annual rooms revenue / annual rooms sold. A simple average of 12 monthly ADRs is wrong whenever occupancy varies by month (worked example below: simple average $165.67 versus weighted $167.02).
- Annual RevPAR must equal annual rooms revenue / annual rooms available, and must also equal annual ADR x annual occupancy. If it does not, an input is wrong.
- Use actual days: a 150-key hotel has 4,200 rooms available in a 28-day February and 4,650 in a 31-day month.

---

## 2. Index Math (STR / CoStar Definitions)

Subject hotel relative to its competitive set (comp set) or market. 100 means "fair share".

| Index | Formula |
|---|---|
| MPI (occupancy index) | (Subject occupancy / comp set occupancy) x 100 |
| ARI (rate index) | (Subject ADR / comp set ADR) x 100 |
| RGI (RevPAR index) | (Subject RevPAR / comp set RevPAR) x 100 |

**Identity:** RGI = MPI x ARI / 100, because RevPAR = ADR x occupancy. Use it as a check on any report.

**Synthetic example (not market data):** subject occupancy 72.2%, ADR $167.02, RevPAR $120.62; comp set occupancy 70.0%, ADR $168.00, RevPAR $117.60. MPI 103.2, ARI 99.4, RGI 102.6. The hotel is at fair share on rate and slightly ahead on occupancy.

STR defines the comp set as the group of hotels the property competes against, typically in the same geographic area with similar services and amenities. The index is only as good as the set. See the market reader skill for set tests.

---

## 3. USALI: Current Edition and What It Means for Analysis

**Edition status (verified 2026-12-24).** The USALI 12th Revised Edition was published by Hospitality Financial and Technology Professionals (HFTP) on July 11, 2024. The Global Finance Committee, sponsored by AHLA and HFTP, oversaw it. The stated adoption date is January 1, 2026. A 2024 HFTP presentation notes that many contractual agreements require definitions or calculations that originate with the USALI, so the edition named in a management agreement, franchise agreement, or loan agreement matters ("then-current edition" versus a named edition).

USALI is a reporting guide, not GAAP. HFTP's presentation lists GOP and EBITDA among USALI's non-GAAP terms.

**Changes in the 12th edition that affect an analyst** (HFTP and AHLA summaries; paraphrased, schedules not reproduced):

- New executive lounge detail in the rooms schedule.
- Loyalty program costs split into more accounts (member benefits in rooms, service recovery in administrative and general, program and promotion costs in sales and marketing).
- Utilities schedule became Energy, Water, and Waste; waste moved out of property operation and maintenance.
- New Schedule 15, payroll full-time equivalents.
- New Schedule 16, annual mandatory brand and operator costs. It gathers mandatory brand and operator charges (reservations, royalties, loyalty, technology, programs and services, base and incentive management fees) in one table. HFTP says its categories may not match similarly named operating statement lines and should not be used to benchmark brands against each other.
- New Part II for all-inclusive hotels.
- Mini bar is no longer treated as an F&B outlet. Schedules 4, 7, and 11 were clarified. Management fees (Schedule 10) are unchanged.

**Analyst consequence:** a trailing 12-month statement that straddles the adoption date, or one prepared by an operator that tracked early, may map accounts differently from the prior year. Before comparing years or comps, ask which edition the statement uses and re-map loyalty, lounge, and utilities-or-waste lines to one convention.

---

## 4. The Statement Ladder and NOI Definitions

USALI Summary Operating Statement order (structure from HFTP material, 11th edition text; the 12th edition FAQ confirms the same ending):

| Step | Line | What is deducted |
|---|---|---|
| 1 | Total operating revenue | Rooms, food and beverage, other operated departments, miscellaneous income |
| 2 | Total departmental profit | Departmental expenses |
| 3 | **Gross operating profit (GOP)** | Undistributed expenses: administrative and general, IT and telecommunications, sales and marketing, property operation and maintenance, energy water and waste. **Before** management fees, property taxes, insurance, and rent |
| 4 | Income before nonoperating income and expenses | Management fees (base and incentive) |
| 5 | **EBITDA** | Nonoperating income and expenses: rent (including land lease rent per the HFTP 11th-edition text), property and other taxes, insurance, other. Owner expenses such as asset management fees and partnership expenses also sit here (12th edition FAQ) |
| 6 | **EBITDA less replacement reserve** | Replacement reserve |

**The replacement reserve is notional.** The USALI 12th edition FAQ calls it a non-GAAP adjustment shown on the operator's statement when contractually required, usually by a management agreement, franchise agreement, or loan agreement. It is a presentation line, not a charge in determining EBITDA or net income. The owner statement continues from EBITDA to interest, depreciation and amortization, and income taxes. A format that places owner expenses such as asset management fees and partnership expenses below EBITDA is not USALI-conforming (FAQ question 3).

**Franchise fees.** At a franchised hotel the USALI FAQ puts both the royalty fee and the marketing fee in Sales and Marketing, an undistributed expense above GOP. Where reservation, loyalty, and technology charges are recorded was not confirmed, so read them from the operator's statement. Schedule 16 now collects mandatory brand charges for reporting. In a model, show franchise fees on their own line for clarity, and say you did so.

### Which NOI Is Capped and Which Is Sized to Debt

Hotel NOI has no single definition. The same hotel can show three different "NOI" numbers within one deal. State the definition every time.

| Use | NOI definition | Period | Why |
|---|---|---|---|
| **Value (direct capitalization)** | EBITDA less replacement reserve, which is after management fee, taxes, insurance, ground rent, and the reserve | A stabilized or forward year | HVS defines the hotel cap rate as EBITDA less replacement reserve divided by price. HVS also says non-stabilized hotels need adjustment. |
| **Debt sizing (lender NCF)** | Lender-underwritten net cash flow: after management fee at the greater of contract and market, after FF&E reserve, with expense and revenue haircuts | Trailing 12 months, normalized | S&P and Fitch analyze hotels on a trailing 12-month basis, use the greater of market and contract management fee, and deduct a reserve |
| **Cash available after debt service** | EBITDA less replacement reserve, adjusted for actual reserve spending, minus debt service | Each projection year | The reserve is a proxy for real capital spending; if actual capital spending differs, show it |

**Rule used in this pack:** value is the forward or stabilized EBITDA less replacement reserve divided by the cap rate. Debt is sized on the lender's trailing, haircut cash flow, not on the forward NOI used for value. Exit value uses forward NOI, meaning the NOI of the year after the hold, capped at the exit cap rate. A cap rate quoted on EBITDA before reserve is not comparable to one quoted on EBITDA less reserve. In the worked example below, capping EBITDA before reserve at the same 9.00% overstates value by 13.1%.

---

## 5. Published Fee, Reserve, and Term Ranges

All figures are quoted context from the named source and date. They are not defaults. Use contract terms from the actual agreements.

| Item | Published range | Source and date |
|---|---|---|
| Base management fee, brand-managed | Generally 2% to 3% of annual gross revenues | Host Hotels & Resorts Form 10-K, FY2025, filed 2026-02-25 |
| Base management fee, branded vs non-branded | 2.5% to 4% (branded), 2% to 3% (non-branded third party) | DLA Piper Hotel Management Handbook, United States, last modified 2021-02-09 |
| Variable management fee structure | 2.5% to 3.5% of gross revenues, about 81% of 217 hotels | Apple Hospitality REIT Form 10-K, FY2025, filed 2026-02-23 |
| Incentive management fee | Generally 10% to 20% of operating profit after the owner's priority return | Host 10-K FY2025 |
| Management agreement initial term | 10 to 50 years (Host, brand-managed); 1 to 30 years (Apple, mostly short variable-fee agreements) | Host and Apple 10-Ks FY2025 |
| License or franchise fee on rooms | Generally 5% of room revenue, plus generally 2% of F&B revenue in some cases | Host 10-K FY2025 |
| Franchise fee ranges | License or franchise 3% to 6% of room sales; F&B 2% to 5%; marketing 1% to 3% of room sales; reservation and rewards fees extra | Goodwin, 2018-02-28 |
| Franchise term | 10 to 30 years | Goodwin 2018; Apple 10-K FY2025 |
| Liquidated damages for early franchise termination | Usually a multiple (for example 2 to 5 years) of trailing 12-month fees | Goodwin 2018 |
| Fee ramps on new, converted, or renovated hotels | Temporary fee reductions phased out over 2 to 4 years | Goodwin 2018 |
| FF&E reserve under management agreements | Typically 4% to 5% of gross revenues | Host 10-K FY2025 |
| Rating agency FF&E reserve | S&P: 4% to 5% of total revenue full service, 5% to 6% limited service, minimum 5% where there is no owned F&B outlet. Fitch: typical minimum 5% of revenue for hotels | S&P CMBS Global Property Evaluation Methodology, 2025-08-21; Fitch U.S. and Canadian Multiborrower CMBS Rating Criteria, effective 2026-01-30 |
| Rating agency management fee | S&P: greater of market and contractual rate. Fitch: higher of contractual and market, typically 3% to 6% of effective gross income | Same two criteria documents |
| Performance test | Two-prong test: a percentage of budgeted GOP and a percentage of comp set RevPAR, typically 80% to 95%; test usually starts around year 3 or 4 | DLA Piper 2021; HVS Guide to Hotel Management Contracts 2020 excerpt |

A note on reading these: Host reports on large branded full-service and resort hotels, Apple on select-service and extended-stay hotels. Neither set is a small-hotel or independent benchmark. The Fitch criteria quoted here were effective 2026-01-30 to 2026-07-22; a newer version dated 2026-07-22 exists and its text was not retrievable, so confirm the current criteria before quoting.

---

## 6. Flow-Through, Fixed and Variable Costs

When revenue rises, profit flow-through exceeds the average GOP margin because a share of undistributed costs (administrative, maintenance, utilities, insurance, taxes) does not move with occupancy. When revenue falls, flex works the other way.

Model this explicitly. In the worked example, undistributed fixed-type costs grow with inflation while sales and marketing, franchise fees, and management fees scale with revenue, and Year 1 to Year 2 flow-through comes out at 46.4% against a 44.5% GOP margin. If a model holds every expense as a fixed percentage of revenue, flow-through equals margin by construction, which understates both upside and downside.

---

## 7. Seasonality and Ramp-Up

**Seasonality.** Lenders analyze lodging on a trailing 12-month basis because seasonality makes a partial year or a prior calendar year less representative (S&P 2025). Build monthly for any hotel with a pronounced peak, and test debt service in the trough months. Broker guides say some CMBS lenders add a seasonality or operating reserve for resort or seasonal hotels (Janover, 2026-06-24, secondary source).

**Ramp-up.** A peer-reviewed study of 3,699 hotels that opened in the prior cycle found support for the common three-year occupancy build-up assumption, with some hotel types and locations stabilizing more slowly or quickly and size and service level not significant (O'Neill, Cornell Hospitality Quarterly, 2011). Franchise fee ramps run 2 to 4 years (Goodwin 2018), and management performance tests usually begin around year 3 or 4 after opening (HVS). An HVS market study for a proposed hotel defines stabilized occupancy as the level the hotel can achieve over its remaining economic life, excluding abnormal supply and demand conditions and nonrecurring events.

**Rule:** do not capitalize a ramp-up year. Capitalize the stabilized year, then deduct the cost and lost income of getting there (the "as-stabilized less cost to stabilize" bridge), or discount the ramp cash flows.

---

## 8. Per-Key Reference Points

| Reference | Figure | Source and date |
|---|---|---|
| Median development cost per room, all surveyed hotels | About $213,000 | HVS U.S. Hotel Development Cost Survey 2026, July 2026, 2025 project budgets |
| Limited service and midscale extended stay medians | About $170,000 to $197,000 per room | Same |
| Select service median | About $200,000 per room | Same |
| Full service median | About $467,000 per room | Same |
| Luxury median | More than $1.6 million per room | Same |
| Example rating agency value per key | $159,280 per guestroom for a 24-hotel portfolio (S&P value, 9.36% cap rate, 12.5% haircut to issuer NCF, after deducting $44.8 million unreserved PIP) | S&P presale, Atrium Hotel Portfolio Trust 2024-ATRM, 2024-10-02 |

HVS says the survey should not be used for valuation of an actual project and is not a year-over-year comparison tool. The Atrium figure is one dated portfolio, not a market price.

---

## 9. Worked Example Reference (Synthetic)

The full example is in `skills/hospitality/hotel-underwriting-model-builder.md` and was checked by running Python. Key outputs for a synthetic 150-key hotel:

| Item | Result |
|---|---|
| Year 1 rooms revenue | $6,604,053 (occupancy 72.2%, ADR $167.02, RevPAR $120.62) |
| Year 1 total revenue | $8,122,985 |
| Year 1 GOP (margin) | $3,613,000 (44.5%) |
| Year 1 EBITDA | $2,797,660 |
| Year 1 EBITDA less 4% reserve ("NOI after reserve") | $2,472,741 |
| Value at 9.00% on forward NOI after reserve | $27,474,896 ($183,166 per key) |
| Lender NCF, trailing basis | $2,294,140 |
| Loan: LTV 65% / DSCR 1.40x / debt yield 13.5% | $17.86M / $21.05M / $16.99M, debt yield binds at $16,993,632 |
| Exit on Year 6 NOI after reserve at 9.25% | $32,323,427 |
| Levered / unlevered IRR (5-year hold) | 16.11% / 10.86% |

All inputs are synthetic teaching values.

---

## 10. Edge Cases

- **Ground lease.** Land lease rent sits in nonoperating expenses in the USALI ladder, so it is deducted before EBITDA. A hotel on a ground lease is valued and sized after ground rent. Lenders that finance a leasehold require lease term beyond loan maturity and lender protections; see the financing fit skill.
- **Owner-affiliated manager.** Underwrite the greater of the contract fee and a market fee for debt. For value, a buyer would renegotiate an above-market affiliate fee (S&P's stated rationale).
- **Rooms out of service.** Count rooms available as keys in service for rooms-available calculations only if the source report does the same, and state which convention applies. Displacement during a PIP renovation is a cash cost, not a rounding item.
- **Resort fees, loyalty accounting, and executive lounge.** Treatment changed in the 12th edition. Map one convention before comparing years.
- **All-inclusive hotels.** USALI 12th Part II uses a package-revenue structure. Do not apply the European-plan ladder without re-mapping.
- **Small independent hotels.** Published REIT and rating-agency ranges are weak benchmarks. Use the hotel's own history and local comps.

---

## Boundaries

- Loan sizing, structure, and lane selection: `skills/hospitality/hotel-financing-fit.md`, then `skills/financing/` and `skills/capital-markets/` for outreach, quote comparison, term sheets, refinancing, and extensions.
- Ground-up hotel development budgets, construction loans, and yield on cost: `skills/development/`.
- Franchise and management agreement review: `skills/hospitality/hotel-franchise-and-management-agreement-reviewer.md`. Not legal advice.
