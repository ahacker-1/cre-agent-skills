# Hotel Lender Criteria

How lenders and rating agencies size U.S. hotel loans: lanes, coverage tests, reserves, brand and management agreement conditions, and where the published ranges disagree.

**Last updated:** 2026-12-24. Source notes, URLs, and access dates are in `research/hospitality/hotel-lender-criteria-research.md`.

**Scope:** U.S. hotel acquisition, refinance, and transitional loans on a single hotel or small portfolio. Short-term rentals, casinos, and gaming facilities are out of scope. Ranges below come from rating agency criteria, public filings, a broker article dated January 2026, and several secondary lender guides dated 2026; secondary guides are labeled. Nothing here is a lender quote or a repo default. Validate current local market conditions and call lenders before relying on any number.

---

## 1. Lanes at a Glance

Published ranges differ by source and by hotel. Treat the span as the real answer and the lender quote as the only number that counts.

| Lane | Leverage (LTV or LTC) | Coverage and yield floors | Sources and notes |
|---|---|---|---|
| CMBS conduit | About 55% to 70% LTV; 60% to 65% common | DSCR about 1.35x to 1.50x on trailing NOI; debt yield 9% to 13.5%+ depending on source and hotel | Crittenden Report 2026-01-26 (CMBS lenders targeting 13.5%+ debt yield, 6% to 7% rates); Janover 2026-06-24 (11% to 13% on T-12, 1.40x to 1.50x, 25 to 30 year amortization); Underwrote.ai 2026-09-26 (about 9% to 11% floor). Secondary guides disagree with each other on the floor. |
| Single-asset single-borrower CMBS (SASB) | Rating agency sized | Rating agency NCF and value | Larger loans. See S&P Atrium 2024-ATRM and KBRA SDR 2024-DSNY in section 3. |
| Life insurance company | About 55% to 65% LTV | DSCR about 1.35x to 1.50x+; debt yield about 14% to 15%+ | Crittenden 2026-01-26; Underwrote.ai 2026-09-26; Janover 2026-06-24 says life companies typically quote on well-flagged hotels in core markets. |
| Bank or balance sheet | About 55% to 65% LTV or LTC | DSCR about 1.25x to 1.35x | Crittenden 2026-01-26 names 65% LTC, 6.75% rate, 1.25x as a starting point; Janover says banks fit smaller loans, often recourse, shorter fixed periods. |
| Debt fund, bridge | Up to about 70% to 80% LTC | Coverage on in-place cash flow often 1.0x to 1.20x with interest reserve; going-in debt yield about 9%+ for bridge | Crittenden 2026-01-26 (SOFR plus 350 to 600 bps, about 70% leverage). Business plan and exit drive sizing. |
| SBA 7(a) and 504 | Equity commonly 15% to 20% of project on a hotel (Underwrote.ai, 2026-09-26, a secondary guide citing SBA rules) | SBA cash flow tests; lender-set | See section 4. Owner-operator program. |

The CRE Agent Skills repository's lender-credit knowledge base states a bank-policy frame in which hotel amortization is generally not more than 20 years (`knowledge/lender-credit-policy-benchmarks.md` in the repository, not bundled in the plugin). Conduit loans in the secondary guides quote 25 to 30 year schedules. Use the lender's own amortization in sizing.

---

## 2. The Three Sizing Tests

A hotel loan is the smallest of three amounts, each computed on a stated cash flow.

| Test | Formula | Input NOI |
|---|---|---|
| Loan-to-value | LTV limit x value | Value from the lender's or appraiser's cash flow and cap rate |
| Debt service coverage | Lender NCF / (DSCR floor x debt service constant) | Lender NCF, trailing, after fee and reserve |
| Debt yield | Lender NCF / debt yield floor | Same |

The debt service constant is annual payment divided by loan amount at the quoted rate and amortization. Interest-only sizing should also be tested as if amortizing (see the repo's lender-credit benchmarks).

**Which NOI feeds the tests.** Lender NCF is not the borrower's pro forma. It is the lender's trailing 12-month cash flow, normalized, with management fee at the greater of contract and market, FF&E reserve deducted, and haircuts to revenue and expenses. A broker article's worked example (Scientific Capital, 2022, a lender-broker program page, so secondary) makes the point: an NOI of $800,000 on $2.7 million revenue falls to $611,000 after a 4% FF&E reserve and a 3% management fee, and the maximum loan at a 10.5% debt yield falls with it. HOTELS Magazine, as quoted in a 2026 broker article, says hotel loans commonly assume a 4% FF&E reserve and a 3% management fee when testing covenants (secondary quote, not read directly).

**Binding constraint.** In current conduit and life company quotes the debt yield floor often binds before LTV. The worked example in `skills/hospitality/hotel-underwriting-model-builder.md` has debt yield binding at 61.9% LTV when the LTV limit is 65%.

---

## 3. Rating Agency Conventions

Rating agencies publish the closest thing to a neutral standard for lender cash flow.

| Item | S&P (CMBS Global Property Evaluation Methodology, 2025-08-21) | Fitch (U.S. and Canadian Multiborrower CMBS Rating Criteria, effective 2026-01-30 to 2026-07-22; a 2026-07-22 version exists but its text was not retrievable) |
|---|---|---|
| Revenue basis | Lodging generally on a trailing 12-month basis; TTM is more normalized than annualizing a part year | Hotels have no leases; the lesser of TTM or sustainable revenue |
| Pro forma from a PIP | Not stated in the retrieved text; S&P deducted unreserved PIP cost from value in the Atrium presale | In-place revenue; typically no full credit to pro forma income predicated on property improvement plans |
| Management fee | Greater of market and contractual | Higher of contractual and market; typical 3% to 6% of effective gross income, capped at $1.25 million for a single property loan if the fee is subordinate |
| Replacement reserve | Full service 4% to 5% of total revenue; limited service 5% to 6%; at least 5% where no owned F&B outlet | Typical minimum 5% of revenue for hotels |
| Seasonality | Considered for debt service | Not stated in the retrieved hotel text |

**Dated examples (not benchmarks):**

- S&P Atrium Hotel Portfolio Trust 2024-ATRM presale (2024-10-02): 24 hotels, S&P NCF 12.5% below the issuer's, 9.36% weighted cap rate, 3.0% management fee, 5.6% franchise fee, 5.0% FF&E, marketing plus management plus franchise fees 14.3% of revenue, $44.8 million deducted for unreserved PIPs, value $159,280 per guestroom. The loan had a $40.0 million upfront PIP reserve and a 4.0% monthly FF&E reserve.
- KBRA SDR 2024-DSNY (2024-04-15): KBRA NCF 7.1% below the issuer's and KBRA value 24.9% below the aggregate appraiser as-is values, on three full-service hotels with RevPAR $225.27 and penetration indices of 115.9% (occupancy), 121.5% (rate), and 140.1% (RevPAR) for the TTM period cited. KBRA's methodology body text was not retrievable, so only the presale commentary is cited.

---

## 4. SBA 7(a) and 504 on Hotels

SBA Standard Operating Procedure 50 10 8 took effect June 1, 2025 for applications issued an SBA loan number on or after that date. SBA's notice says it largely re-implements pre-2021 requirements and reinstitutes the SBA Franchise Directory. A secondary compliance site notes a later SOP version (50 10 8.1) applies to applications received on or after 2026-10-01; confirm the version in force before relying on any rule below.

Points from the SOP text (as reproduced on a secondary site, not the SBA PDF itself):

- Hotels and motels are eligible if more than 50% of the prior year's revenue comes from transients staying 30 days or less. A start-up's projections must show the same.
- A business that primarily owns real estate and leases it out is ineligible as a passive business, except an Eligible Passive Company. A third-party management agreement that gives the manager sole discretion over operations can make the applicant an ineligible passive business. The SOP lists meaningful oversight items: approving the annual operating budget, approving significant capital and operating expenses, controlling the bank accounts, and oversight of employees.
- A franchised hotel needs the brand on the SBA Franchise Directory if it meets the franchise definition.

Because the SOP's passive-business rule interacts with third-party management, an investor-owner using a brand-managed hotel should not assume SBA eligibility. SBA also publishes program size caps; check the current figures at SBA and in the regulations before quoting any maximum (the 504 and 7(a) maximums appear in different SBA and eCFR pages, and the figures in secondary sources conflict).

---

## 5. Reserves, PIPs, and Structure

| Item | Typical treatment | Source |
|---|---|---|
| FF&E reserve | Monthly deposit, commonly 4% of gross revenue in broker and lender guides; rating agencies use 4% to 6% depending on service level; management agreements commonly 4% to 5% | Janover 2026; S&P 2025; Host 10-K FY2025 |
| PIP | An open brand PIP at closing is typically handled with an upfront PIP reserve funded at closing, or completed before closing | Janover 2026-06-24 (broker guide); S&P Atrium 2024 (upfront $40.0 million reserve) |
| Taxes and insurance | Monthly escrow of one-twelfth of the annual amount | Fitch expects tax and insurance reserves; Scientific Capital program page |
| Seasonality or operating reserve | Sometimes added for resort or seasonal hotels | Janover 2026-06-24 (secondary) |
| Cash management | Soft or springing lockbox common; hard lockbox is a negotiated structure | Fitch states it may credit hard lockboxes and soft lockboxes for hotels; Scientific Capital |
| Franchise agreement and management agreement | Lenders review term, termination rights, PIP, and change-of-control provisions; comfort letters and subordination, non-disturbance, and attornment agreements (SNDA) are common requests | S&P 2025 (agreements analyzed for duration and termination rights); Sidley Austin article on hotel SNDAs, 2025-05-01 |
| Ground lease | Term beyond loan maturity, leasehold mortgage allowed without landlord consent, new lease right, notice and cure, no amendment without lender consent, estoppel, casualty protections | HOTELS Magazine, 2011-08-11 (secondary, older); Dechert, 2016-12-09 |
| Recourse | CMBS and life: non-recourse with carve-outs. Banks, debt funds, SBA: recourse or partial recourse more common | Janover 2026; Crittenden 2026; SBA SOP |

**PIP and franchise change-of-ownership trap.** Selling a branded hotel usually ends the seller's franchise agreement, and the buyer usually signs a new one with a current PIP. Goodwin (2018) and Seyfarth (May 2025 webinar slides) both discuss this, and Dentons (March 2025, a general rather than U.S.-specific article) describes brand transfer approval, fees, and new-agreement requirements on a sale. A buyer's debt should include PIP cost in sources and uses, and lender NCF should not credit income that depends on a PIP not yet funded (Fitch).

---

## 6. Market Context (Dated, Not a Forecast)

| Datum | Value | Source |
|---|---|---|
| Lodging CMBS delinquency rate, November 2026 | 5.94%, unchanged from October; 6.17% a year earlier. Overall CMBS delinquency 7.73%. | Trepp, 2026-12-01 and 2026-12-23 |
| Lodging in special servicing, November 2026 | 9.98%, down 19 bps | CREFC, 2026-12-21, from Trepp data |
| Fitch hotel CMBS delinquency, November 2026 | 3.55% (different index and definition from Trepp) | CRE Digest, 2026-12-21, citing Fitch (secondary) |
| KBRA lodging K-LOC index | 26.6% to 27% in August 2026 versus 80.1% in February 2021; KBRA calls current stress selective rather than systemic; 25% of October 2026 lodging maturities defaulted | KBRA, 2026-12-15 |
| 2025 U.S. hotel performance | Occupancy 62.3% (down 1.2%), ADR $160.54 (up 0.9%), RevPAR $100.02 (down 0.3%); first full-year occupancy and RevPAR decline since 2020 | CoStar press release, 2026-01-20 |
| Forecast cited by KBRA | CBRE forecasts 2026 RevPAR growth of about 5.2% for luxury and 0.7% for midscale | KBRA, 2026-12-15 |

KBRA's reading is that conversion of top-line growth to NOI after labor, insurance, F&B, franchise costs, and PIP requirements is the major risk. Lender underwriting reflects that by haircutting NCF, deducting reserves, and testing refinance risk.

---

## 7. Common Hotel Loan Red Flags

1. Debt sized on pro forma or forward NOI when the lender will use trailing NOI.
2. A pro forma that credits PIP-driven RevPAR gains with no funded PIP.
3. Management fee below the greater of contract and market, or an affiliate fee that reverts at sale.
4. FF&E reserve below the lender's or brand's requirement, or reserve treated as optional.
5. Open brand PIP at closing, or franchise agreement expiring inside the loan term.
6. A management agreement without a performance test, or with no termination right on a sale or foreclosure, in a deal where the lender needs a path to replace the manager.
7. Ground lease with fewer years remaining than the loan term plus customary tail.
8. Trough-month cash flow that does not cover debt service in a seasonal hotel.
9. Comp set RevPAR index inflated by a small or changed comp set.
10. Debt sized on EBITDA before reserve while the cap rate quoted is on EBITDA after reserve.

---

## Boundaries

- Lender outreach, quote comparison, and term sheets: `skills/financing/lender-outreach.md`, `skills/financing/quote-comparator.md`, `skills/financing/term-sheet-builder.md`.
- Refinance, extension, and distressed servicing: `skills/capital-markets/` and `knowledge/cmbs-servicing-and-default-playbook.md`.
- Construction and development loans: `skills/development/` and `knowledge/construction-lending-criteria.md`.
- This pack does not rate or evaluate any person's credit, net worth, or eligibility. Sponsor and guarantor terms are lender-specific loan document items to be read from the term sheet.
