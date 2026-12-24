---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Hotel Underwriting Model Builder

Build a monthly or annual hotel cash flow from rooms revenue down to NOI after reserve, then value, debt sizing, and levered return, with each NOI definition labeled and the exit priced on forward NOI.

---

## When to Use This Skill

Use this skill when you need an acquisition, refinance, or hold-versus-sell model for a U.S. hotel with a third-party manager or an owner-operator under a franchise agreement. It covers full service, select service, limited service, extended stay, and resort hotels.

Use the market read first ([Hotel Market and STR Report Reader](skills/hospitality/hotel-market-and-str-report-reader.md)) and the normalized statement ([Hotel Operating Statement Analyst](skills/hospitality/hotel-operating-statement-analyst.md)) so the inputs are tested. Use [Hotel Franchise and Management Agreement Reviewer](skills/hospitality/hotel-franchise-and-management-agreement-reviewer.md) for fee terms and PIP scope, and [Hotel Financing Fit](skills/hospitality/hotel-financing-fit.md) for lender lanes and structure.

**Boundaries.** Lender outreach, quote comparison, and term sheets live in `skills/financing/`. Refinance, extension, and recapitalization diagnostics live in `skills/capital-markets/`. Ground-up hotel development budgets, construction loan sizing, and yield on cost live in `skills/development/`. This skill covers an operating or repositioned hotel. Short-term rentals and casinos are out of scope.

**IC memo.** This pack has no hotel IC memo writer. The existing IC memo skills in the repo are built around multifamily units, sector-specific lease inputs, recapitalization decisions, or development budgets, and none carries hotel sections. Use the output of this skill as the numerical exhibit for a memo written by a human or adapted from the closest repo memo skill.

This is educational decision support, not investment, accounting, legal, tax, or financing advice.

---

## What You'll Need to Provide

- Key count, brand and chain scale, ownership structure (fee simple or ground lease), and the hold period
- Normalized TTM operating statement from the operating statement analyst, with department revenue and expense ratios
- Market read: base-period RevPAR, forward occupancy and ADR bridge, ramp-up if any, monthly seasonality
- Management agreement terms: base fee, incentive fee, priority return, term, termination, performance test
- Franchise terms: royalty, marketing, reservation, loyalty, fee ramp, term, PIP scope and cost estimate
- FF&E reserve percentage and who requires it
- Property tax, insurance, ground rent, and any known reassessment
- Capex plan and PIP schedule, with rooms taken out of service and for how long
- Debt assumptions or quotes: rate, amortization, interest-only period, LTV, DSCR, and debt yield limits, reserves, fees
- Purchase price or value basis, closing costs, equity structure, and the exit assumption (exit cap rate, selling costs)

---

## Mission

Produce a model that:

1. Builds revenue from keys, days, occupancy, and ADR by month, with revenue-weighted annual ADR
2. Walks to GOP, EBITDA, and EBITDA less replacement reserve using the USALI order
3. Treats fixed and variable costs separately, so flow-through is not forced equal to margin
4. Values the hotel on a stated NOI definition and period
5. Sizes debt on lender NCF (trailing, after management fee and reserve, haircut) and shows which test binds
6. Computes levered and unlevered returns with the exit on forward NOI
7. Shows sensitivity to RevPAR, margin, cap rate, and PIP outcome

---

## Strategy

### Step 1: State the conventions first

Write these at the top of the output and keep them fixed.

- **NOI used for value:** EBITDA less replacement reserve (after management fee, taxes, insurance, ground rent, and reserve), for the forward or stabilized year.
- **NOI used for debt:** lender NCF on the trailing 12 months, with management fee at the greater of contract and market, reserve at the lender's rate, and any lender haircut.
- **Exit value:** forward NOI, meaning the NOI of the year after the hold, divided by the exit cap rate, less selling costs.
- **Cap rate basis:** every cap rate in the model is on EBITDA less replacement reserve. A cap rate quoted on EBITDA before reserve is a different number.

### Step 2: Revenue build

Rooms available = keys in service x days. Rooms sold = rooms available x occupancy. Rooms revenue = rooms sold x ADR. Build by month when the hotel is seasonal; annual ADR = annual rooms revenue / annual rooms sold. Grow later years by explicit occupancy and ADR assumptions linked to the market read, not by one blended revenue growth number. Include a ramp-up for a new or repositioned hotel and state its source and length (a peer-reviewed study supports a three-year build-up with variation by hotel type and location; O'Neill, 2011).

Other revenue: F&B, other operated departments, and miscellaneous income as ratios of rooms revenue or per occupied room, taken from the normalized statement.

### Step 3: Departmental profit and undistributed costs

Departmental expenses by department ratio. Undistributed costs split into:

- **Fixed-type** (administrative and general, IT, property operation and maintenance, energy water and waste): modeled per key, grown with inflation, and adjusted by step for known events.
- **Variable** (sales and marketing, credit card fees, franchise fees on rooms revenue): modeled as ratios.

This split drives flow-through. When every cost is a fixed percentage of revenue, flow-through equals margin by construction, which understates upside and downside.

### Step 4: Fees, nonoperating items, and reserve

Management fee on total revenue (base) plus incentive fee on the contract basis. Franchise royalty, marketing, and reservation on rooms revenue, with any ramp. Property taxes and insurance per key or per bill, with the reassessment on a sale. Ground rent with its schedule. Replacement reserve at the contract or lender percentage of total revenue. Show GOP, EBITDA, and EBITDA less replacement reserve on separate lines.

### Step 5: PIP, capex, and displacement

Fund the PIP in sources and uses, with a schedule. Rooms out of service reduce rooms available and revenue. Displacement revenue loss = rooms out x days out x occupancy x ADR, and the lost profit follows the department margin and the variable fees.

Illustration with the worked example's Year 1 occupancy (72.2%) and ADR ($167.02): 15 rooms out for 90 days is 1,350 room nights unavailable, about 975 occupied room nights lost, and about $162,840 of rooms revenue lost, before fee savings. Lenders do not give pro forma credit for PIP-driven income without a funded PIP (Fitch), and a PIP renovation inside a loan term reduces trailing cash flow when the loan is sized.

### Step 6: Value

Value = forward (or stabilized) EBITDA less replacement reserve / cap rate. State the source of the cap rate: sale comps adjusted for age, brand, and condition, or an appraisal. HVS defines the hotel cap rate on EBITDA less replacement reserve and notes that non-stabilized hotels need adjustment. If the hotel is not stabilized, value the stabilized year and deduct the cost and lost income of reaching it, or discount the ramp. Do not capitalize a ramp-up year.

### Step 7: Debt sizing

Debt = the smallest of three tests, each on lender NCF:

- LTV: loan <= LTV x value
- DSCR: loan <= lender NCF / (DSCR floor x debt service constant)
- Debt yield: loan <= lender NCF / debt yield floor

Debt service constant = annual payment / loan, from the quoted rate and amortization. Test interest-only loans as if amortizing. Report the binding test. Report debt yield and DSCR both on lender NCF and on the underwriting case, and show the loan-to-value that results.

### Step 8: Cash flow and returns

Annual cash flow = NOI after reserve less debt service (reserve is treated as spent; if actual capital spending differs from the reserve, show the difference). Equity = price plus closing costs plus PIP funding plus reserves minus loan. Hold period of N years. Exit value = Year N+1 NOI after reserve / exit cap rate; net sale = exit value x (1 - selling costs); equity at exit = net sale - remaining loan balance. Compute levered IRR, unlevered IRR, equity multiple, cash-on-cash, DSCR, and debt yield by year. Use cash flows at year end and state the convention.

### Step 9: Sensitivity and breakpoints

Run RevPAR down 5% and 10%, margin down by 100 and 200 bps, exit cap up 50 and 100 bps, PIP over budget, a one-year delay in ramp-up, and a higher mortgage rate. Find the RevPAR decline at which debt service coverage reaches 1.0x on NOI after reserve.

### Step 10: Seasonality and trough test

If monthly data exist, compute monthly cash flow before debt service and compare each month with one-twelfth of annual debt service. Flag any month that does not cover it and size an operating or seasonality reserve if the lender will require one.

---

## Output Format

```
HOTEL UNDERWRITING - [Hotel], [City, State] | [keys] keys | [brand/scale] | Hold [N] years
Conventions: value on [definition, period]; debt on [definition, period]; exit on Year N+1 NOI after reserve.

1. ASSUMPTIONS TABLE
Inputs with source and status (documented / planned and funded / assumed).

2. MONTHLY REVENUE BUILD (if seasonal)
Month, days, rooms available, occupancy, ADR, rooms revenue, RevPAR; annual totals and revenue-weighted ADR.

3. ANNUAL PRO FORMA (TTM and Years 1 to N+1)
Revenue by department, departmental profit, undistributed, GOP, management fee, taxes, insurance, ground rent, EBITDA, reserve, EBITDA less replacement reserve; per key and % of revenue.

4. VALUE
Cap rate, source, NOI definition, value, per key, implied multiple of rooms revenue.

5. DEBT SIZING
Lender NCF; LTV, DSCR, debt yield tests; binding test; loan; debt service; metrics on both NOI views.

6. SOURCES AND USES; RETURNS
Equity, cash-on-cash by year, exit value and net proceeds, levered and unlevered IRR, equity multiple.

7. SENSITIVITIES AND BREAKPOINTS

8. VERDICT AND OPEN ITEMS
Supports / supports with conditions / does not support at the price and structure; the decision a human must make.
```

---

## Illustrative Calculation (Synthetic, Verified by Python)

A synthetic 150-key hotel. Every input is a teaching value, not market data. The calculation was run in Python and cross-checked (IRR root found two ways, loan balance by closed form and a 60-month loop, net present value at the IRR equal to zero). The script is reproduced in `research/hospitality/hotel-underwriting-model-builder-research.md`.

**Inputs.** Rooms available 54,750 per year. Year 1 monthly occupancy and ADR (synthetic seasonality):

| Month | Days | Rooms avail. | Occ. | ADR | Rooms revenue | RevPAR |
|---|---|---|---|---|---|---|
| Jan | 31 | 4,650 | 58% | $150 | $404,550 | $87.00 |
| Feb | 28 | 4,200 | 62% | $152 | $395,808 | $94.24 |
| Mar | 31 | 4,650 | 70% | $160 | $520,800 | $112.00 |
| Apr | 30 | 4,500 | 74% | $165 | $549,450 | $122.10 |
| May | 31 | 4,650 | 78% | $170 | $616,590 | $132.60 |
| Jun | 30 | 4,500 | 82% | $178 | $656,820 | $145.96 |
| Jul | 31 | 4,650 | 84% | $182 | $710,892 | $152.88 |
| Aug | 31 | 4,650 | 83% | $180 | $694,710 | $149.40 |
| Sep | 30 | 4,500 | 77% | $170 | $589,050 | $130.90 |
| Oct | 31 | 4,650 | 74% | $168 | $578,088 | $124.32 |
| Nov | 30 | 4,500 | 66% | $158 | $469,260 | $104.28 |
| Dec | 31 | 4,650 | 58% | $155 | $418,035 | $89.90 |
| **Year** | 365 | 54,750 | 72.2% | **$167.02** | **$6,604,053** | **$120.62** |

Annual ADR is $6,604,053 / 39,542 rooms sold = $167.02. The simple average of the twelve monthly ADRs is $165.67, which understates the true ADR by $1.35.

**Other assumptions.** F&B revenue 18% of rooms revenue, other operated departments 4%, miscellaneous 1%. Departmental expense ratios: rooms 26% of rooms revenue, F&B 78%, other 55%. Fixed-type undistributed costs per key (Year 0 basis, grown 3% a year): administrative and general $2,200, IT $350, property operation and maintenance $1,500, energy and water $1,300. Sales and marketing 4.5% of total revenue. Franchise royalty plus marketing and reservation fees 8% of rooms revenue (shown on its own line for clarity). Base management fee 3% of total revenue, no incentive fee. Property taxes $2,600 per key and insurance $1,100 per key (Year 0 basis, grown 3% a year). Replacement reserve 4% of total revenue. T-12 (Year 0) is Year 1 with occupancy 2.0 points lower and ADR 3% lower. Years 2 to 5 add 0.5 occupancy points a year (capped at +2.0 points) and 3% ADR growth.

**Year 1 pro forma (forward year).**

| Line | Amount | % of total revenue | Per key |
|---|---|---|---|
| Rooms revenue | $6,604,053 | 81.3% | $44,027 |
| Total revenue | $8,122,985 | 100.0% | $54,153 |
| Total departmental profit | $5,333,433 | 65.7% | $35,556 |
| Undistributed expenses (incl. franchise fees $528,324) | $1,720,434 | 21.2% | $11,470 |
| **GOP** | $3,613,000 | 44.5% | $24,087 |
| Management fee (3%) | $243,690 | 3.0% | $1,625 |
| Property taxes | $401,700 | 4.9% | $2,678 |
| Insurance | $169,950 | 2.1% | $1,133 |
| **EBITDA** | $2,797,660 | 34.4% | $18,651 |
| Replacement reserve (4%) | $324,919 | 4.0% | $2,166 |
| **EBITDA less replacement reserve ("NOI after reserve")** | **$2,472,741** | 30.4% | $16,485 |

TRevPAR $148.37; GOPPAR $65.99. Year 1 to Year 2 flow-through (change in GOP / change in total revenue) is 46.4%, against a 44.5% GOP margin, because fixed-type costs inflate rather than scale with revenue.

**T-12 (Year 0) for debt sizing.** Total revenue $7,662,744, GOP $3,385,532, EBITDA $2,600,650, reserve $306,510, **lender NCF $2,294,140** (management fee already at the 3% contract rate, which equals the assumed market rate, so no adjustment).

**Value.** $2,472,741 / 9.00% = **$27,474,896** ($183,166 per key). Capping EBITDA before reserve ($2,797,660) at the same 9.00% would produce $31,085,112, an overstatement of 13.1%.

**Debt sizing (synthetic terms: 6.75% rate, 30-year amortization, 65% LTV, 1.40x DSCR, 13.5% debt yield).**

| Test | Maximum loan |
|---|---|
| LTV: 65% x $27,474,896 | $17,858,683 |
| DSCR: $2,294,140 / 1.40 / 7.7832% constant | $21,054,020 |
| Debt yield: $2,294,140 / 13.5% | **$16,993,632** (binds) |

Loan $16,993,632 = 61.9% of value. Annual debt service $1,322,645. Debt yield is 13.5% on lender NCF and 14.55% on Year 1 NOI after reserve. Sizing on forward NOI instead of T-12 would have shown $18,316,598, which is $1.32M more than the lender test allows.

**Sources and uses.** Price $27,474,896, closing costs 1.5% ($412,123), PIP funding $6,000 per key ($900,000). Total uses $28,787,020. Equity $11,793,387.

**Five-year cash flow and exit (exit on Year 6 NOI).**

| Year | NOI after reserve | Debt service | Cash flow | DSCR | Cash-on-cash |
|---|---|---|---|---|---|
| 1 | $2,472,741 | $1,322,645 | $1,150,096 | 1.87x | 9.75% |
| 2 | $2,574,318 | $1,322,645 | $1,251,673 | 1.95x | 10.61% |
| 3 | $2,679,764 | $1,322,645 | $1,357,120 | 2.03x | 11.51% |
| 4 | $2,789,220 | $1,322,645 | $1,466,576 | 2.11x | 12.44% |
| 5 | $2,902,832 | $1,322,645 | $1,580,188 | 2.19x | 13.40% |

Exit: Year 6 NOI after reserve $2,989,917 / 9.25% exit cap = $32,323,427 ($215,490 per key). Net of 2% selling costs: $31,676,958. Loan balance after 60 payments: $15,952,893. Year 5 equity cash flow = $1,580,188 + $31,676,958 - $15,952,893 = $17,304,253.

**Returns.** Levered IRR **16.11%**, equity multiple 1.91x, unlevered IRR 10.86%. If the exit had used trailing Year 5 NOI instead of forward Year 6 NOI, net sale proceeds would fall by $922,630. Convention matters; state it.

**Reserve sensitivity.** The example uses a 4% reserve, the low end of S&P's 4% to 5% range for full service hotels. At 5%, Year 1 NOI after reserve is $2,391,511 (value at 9.00%: $26,572,342) and T-12 lender NCF is $2,217,513 (debt yield loan at 13.5%: $16,426,022). Run the reserve the lender and the brand will actually require.

Note what the example shows: value and debt use different NOI. The lender's trailing, after-reserve NCF ($2.29M) is 7.2% below the forward NOI ($2.47M) used for value, and the debt yield floor, not LTV, sets proceeds.

---

## Quality Checks

1. Annual ADR equals annual rooms revenue / annual rooms sold. Annual RevPAR equals annual ADR x occupancy.
2. The chain foots: total revenue - departmental expenses - undistributed = GOP; GOP - management fee - taxes - insurance - ground rent = EBITDA; EBITDA - reserve = NOI after reserve.
3. Every cap rate and debt yield states its NOI definition and period.
4. Debt sized on lender NCF; the binding test is named; sizing on forward pro forma NOI is flagged unless the lender confirms it.
5. Exit value uses the NOI of the year after the hold. If a different convention is used, label it.
6. Loan balance at exit is checked against a loop or the closed form.
7. IRR is checked by NPV at the computed rate (should be zero within rounding).
8. Sensitivity includes a downside that breaks the debt test, with the breakeven RevPAR decline.
9. The reserve is treated as spent unless capex history proves otherwise.
10. A model that carries a PIP shows rooms out of service, not only the PIP cost.
11. No person's finances, credit, or eligibility is assessed. Output is at the hotel and deal level; a human makes the decision.

---

## When Data is Missing

- **No agreement terms.** Run the model with fee and reserve ranges taken from `knowledge/hotel-operating-metrics-and-usali.md`, each labeled with its source and date, and mark the result "not tied to the agreements".
- **No monthly data.** Run annual only and state that trough coverage is untested.
- **No debt quote.** Show sizing at a range of rates and coverage floors from `knowledge/hotel-lender-criteria.md`, labeled "illustrative, not a quote".
- **No cap rate source.** Show value at three cap rates and mark none as supported.
- **No PIP estimate.** Show a PIP cost sensitivity per key and mark the base case "PIP unscoped"; do not carry brand-standard revenue upside.
- **Unstabilized hotel.** Value the stabilized year, deduct cost and lost income to stabilize, and do not use a ramp-up year's NOI for debt or value.

---

## Confidence Scoring

- **High:** Normalized TTM statement, agreements in hand, scoped PIP, lender terms from a quote, monthly seasonality, cap rate from sales or an appraisal.
- **Medium:** Annual data only, agreements summarized rather than read, or lender terms from published ranges.
- **Low:** Seller pro forma only, no agreements, no PIP scope, or an unstabilized hotel with no ramp evidence.

State the score and the single input that would raise it.

---

## Red Flags & Dealbreakers

- Value capped on EBITDA before reserve with a cap rate taken from reserve-adjusted comps
- Debt sized on forward NOI while lenders use trailing NOI
- Exit on trailing NOI of the final year, or a lower exit cap than the entry cap with no stated reason
- No reserve in a forward NOI
- No PIP funding in sources and uses for a branded hotel on a sale
- Revenue growth driven by RevPAR above comp set growth with no funded driver
- Fixed expenses held flat while revenue grows
- Trough months that do not cover debt service in a seasonal hotel
- Management fee below market at an affiliate-managed hotel, assumed to continue after sale

---

## Related Knowledge Bases

- `knowledge/hotel-operating-metrics-and-usali.md`: formulas, NOI definitions, fee and reserve ranges, ramp-up
- `knowledge/hotel-lender-criteria.md`: lanes, sizing tests, rating agency conventions, reserves
- `knowledge/underwriting-calc.md`: general CRE formulas, IRR and DSCR conventions

---

## Research Basis

NOI definitions and the statement ladder: USALI 12th edition FAQ and HFTP presentations. Cap rate definition and stabilized-year concept: HVS (2025-03-12 article; Hotel Valuation Techniques). Lender cash flow conventions: S&P (2025-08-21), Fitch (effective 2026-01-30), the S&P Atrium presale (2024-10-02). Fee, reserve, and term ranges: Host and Apple Hospitality FY2025 10-Ks, Goodwin (2018), DLA Piper (2021). Ramp-up: O'Neill (2011). Worked example verified in Python; script in the research note. Full source table: `research/hospitality/hotel-underwriting-model-builder-research.md`.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
