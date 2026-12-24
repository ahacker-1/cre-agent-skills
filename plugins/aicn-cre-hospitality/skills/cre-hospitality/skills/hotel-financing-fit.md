---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Hotel Financing Fit

Map a U.S. hotel to the lender lanes that will quote it, test the three sizing constraints on lender cash flow, and list the structure and documents a lender will require before closing.

---

## When to Use This Skill

Use this skill when sizing acquisition debt, testing a refinance, planning a bridge for a PIP or repositioning, or reviewing a maturity on a full service, select service, limited service, extended stay, or resort hotel. Use it before calling lenders, so the call starts with a lane and a structure, not a general request.

Hotel proceeds are usually set by lender net cash flow, trailing 12-month performance, FF&E reserve, management fee, and brand obligations, not by the borrower's pro forma or the loan-to-value conversation.

This skill stops at lane fit, sizing logic, and required structure. Building the lender call list is [Lender Outreach](skills/financing/lender-outreach.md). Comparing quotes is [Quote Comparator](skills/financing/quote-comparator.md). Formalizing a selected quote is [Term Sheet Builder](skills/financing/term-sheet-builder.md). Refinance, extension, and distressed servicing live in `skills/capital-markets/`. Lender-side loan request screening and sizing lives in `skills/lender-credit/loan-request-screening-and-sizing.md`. Construction and development loans live in `skills/development/`. Short-term rentals and casinos are out of scope.

This pack does not evaluate any person's credit, net worth, liquidity, or eligibility. Sponsor and guarantor terms are read as lender term sheet items and referred to the user's counsel and the lender.

This is educational decision support, not legal, tax, investment, or financing advice. Loan documents, carve-out guaranties, cash management, and brand and management agreement provisions are state-law and deal specific and require counsel and a real lender quote.

---

## What You'll Need to Provide

- Property profile: keys, brand and chain scale, service level, year built and last renovated, market, ownership (fee simple or leasehold), and whether it is stabilized
- Normalized TTM operating statement and the underwriting statement (outputs of the operating statement analyst and the model builder, or equivalent)
- Market read: RGI and index trend, seasonality, supply risk
- Franchise agreement and management agreement summaries: expiration, termination rights, performance test, fees, PIP status and cost, any SNDA or comfort letter terms
- Capital plan: PIP, deferred maintenance, property condition report highlights
- Request: purchase price or payoff, desired loan amount, term, rate type, amortization or interest-only
- Existing debt terms if refinancing, including maturity and prepayment terms
- Ground lease terms if leasehold: term, rent schedule, reset provisions, lender protections
- Any constraints on guaranties, recourse, or reserves the borrower can accept (as terms, not as an assessment of a person)

---

## Mission

Produce a financing fit that tells a human:

1. Which lanes are likely to quote, which are possible with structure, and which are unlikely, with the reasons
2. The lender NCF and the three sizing tests, with the binding test per lane
3. The reserves, escrows, and documents the lender will require
4. The agreement and PIP items that must be fixed before closing
5. The structure that fits the hotel's real risk, not the borrower's preferred leverage

---

## Strategy

### Step 1: Classify the hotel for lenders

Lenders classify a hotel before sizing. Record each of:

- **Stabilization.** Stabilized (representative TTM), transitional (PIP, conversion, ramp-up), or new
- **Service level.** Full service (meaningful F&B and meeting space), select service, limited service, extended stay, resort. STR treats a hotel as full service when F&B exceeds 5% of total revenue and as limited service below that
- **Brand and agreement position.** Franchised, managed by brand, managed by a third party, independent, affiliate-managed
- **Open PIP.** Whether a brand PIP is due and funded
- **Size and market.** Loan size and market depth; conduit and life company appetite differ by size and market
- **Ownership interest.** Fee simple or leasehold

### Step 2: Build lender NCF

Start from the TTM normalized statement. Then:

1. Deduct the management fee at the greater of contract and market (S&P, Fitch)
2. Deduct the FF&E reserve at the greater of contract, brand, and lender rate. Published agency conventions: S&P 4% to 5% of total revenue for full service and 5% to 6% for limited service, with 5% the minimum for hotels without an owned F&B outlet; Fitch typically a minimum of 5% of revenue for hotels
3. Remove nonrecurring income and income that depends on an unfunded PIP (Fitch gives no full credit to pro forma income predicated on PIPs)
4. Reset taxes and insurance to current bills and sale-triggered reassessment
5. Apply a lender haircut when the lender will (S&P cut one portfolio's NCF 12.5% below the issuer's in a 2024 presale; KBRA cut 7.1% below the issuer's in a 2024 presale). These are two dated examples, not defaults

Label the output "lender NCF, trailing basis".

### Step 3: Run the three tests per lane

For each lane, with its leverage, coverage, and debt yield floor, and rate and amortization:

- LTV or LTC: limit x value or cost
- DSCR: lender NCF / (floor x debt service constant)
- Debt yield: lender NCF / floor

The loan is the smallest. Report the binding test, loan-to-value, debt yield, DSCR on lender NCF, and the gap versus the requested loan. Test interest-only loans as if amortizing and with the floating-rate cap strike where applicable.

Published ranges are in `knowledge/hotel-lender-criteria.md`. They vary by source, hotel type, and date. Quote them as ranges.

### Step 4: Lane fit

Use the guidance below as the starting point for the lane screen and confirm with the lender.

| Lane | Typical fit | Typical conditions |
|---|---|---|
| CMBS conduit | Stabilized flagged hotel, enough scale, clean TTM, sponsor wants fixed rate and non-recourse | Debt yield and DSCR on trailing NCF, FF&E and tax and insurance escrows, lockbox, open PIP cleared or fully reserved at closing |
| SASB CMBS | Large portfolio or large asset | Rating agency NCF and value; PIP reserves; management and franchise agreement scrutiny |
| Life insurance company | High-quality hotels in core markets, strong brand, low leverage | Lowest leverage and highest debt yield floors; narrow appetite for hotels |
| Bank or balance sheet | Smaller loans, relationship-driven, moderate leverage | Often recourse or partial recourse; shorter fixed periods; amortization limits per bank policy |
| Debt fund or bridge | Transitional hotels: PIP, conversion, ramp-up, light maturity | Interest and renovation reserves, milestones, extension tests, heavier fees; exit refinance risk |
| SBA 7(a) or 504 | Owner-operated hotels meeting SBA eligibility | Transient revenue test, passive-business and management-agreement limits, brand on SBA Franchise Directory, equity requirements |

State the screen result as one of: **Likely**, **Possible with structure**, **Unlikely**, with the reason. A published guide that says a lane is "typical" is not a lender commitment.

### Step 5: Structure requirements

List what the lane will need:

- **Reserves.** FF&E reserve (monthly), tax and insurance escrow, PIP reserve (upfront or holdback), seasonal or operating reserve for resort and seasonal hotels, interest reserve for floating loans
- **Cash management.** Lockbox type (hard, soft, springing), triggers, operating account control, manager payment waterfall
- **Agreements.** Franchise comfort letter, manager SNDA, assignment of agreements, performance test, term beyond maturity, cure rights
- **Ground lease.** Term beyond loan maturity plus a customary tail, leasehold mortgage allowed without landlord consent, lender notice and cure, new lease right on termination, no amendment without lender consent, estoppel, casualty protections (HOTELS Magazine, 2011; Dechert, 2016)
- **Insurance.** Property, business interruption, terrorism and windstorm as required
- **Recourse.** Carve-outs and guaranty terms read from the term sheet, referred to counsel
- **Prepayment.** Defeasance or yield maintenance with an open window; step-down or lockout on other lanes
- **Franchise and manager timing.** Brand consent to the borrower or to a sale, PIP approval, and manager consent in the closing timeline

### Step 6: PIP and franchise gate

An open or pending PIP at closing is treated as an unfunded capital obligation by many conduit lenders. A broker guide says it must be completed and signed off or fully reserved before closing (Janover, 2026-06-24, secondary). In the S&P Atrium presale, $40.0 million of upfront PIP reserve and a monthly FF&E reserve were used, and $44.8 million of unreserved PIP was deducted from value. Check whether the franchise agreement ends inside the loan term and whether a sale triggers a new agreement and a new PIP (Goodwin, 2018; Seyfarth, 2025).

### Step 7: Verdict classes

| Verdict | Meaning |
|---|---|
| **Financeable as requested** | At least one lane clears the request on lender NCF with documented support |
| **Financeable with structure** | The request clears only with a stated change: smaller loan, upfront PIP reserve, equity, a different lane, an agreement fix |
| **Not financeable as requested** | No lane clears on lender NCF; show the gap and the options (equity, price, phase PIP, bridge-to-perm) |

The verdict applies to the hotel and the request. It is not a statement about any person.

### Step 8: Maturity and refinance risk

For a refinance, test the maturing loan against current lender NCF, not performance at origination. KBRA (2026-12-15) cites a 133-key hotel with about 84% occupancy and 1.74x DSCR before maturity that still did not repay at maturity because the legacy debt no longer fit the market, and reports that 25% of October 2026 lodging maturities defaulted. Compute the refinance gap (maturing balance minus new proceeds) and hand the gap to `skills/capital-markets/` for the extension or recapitalization work.

---

## Output Format

```
HOTEL FINANCING FIT - [Hotel], [City, State] | [keys] keys | [brand/scale] | Request: [amount, purpose]

1. HOTEL CLASSIFICATION
Stabilization, service level, brand and agreement position, PIP status, size, ownership interest.

2. LENDER NCF (TRAILING BASIS)
Bridge from TTM EBITDA less reserve to lender NCF: fee at greater of contract and market, reserve rate, nonrecurring removals, tax and insurance reset, haircut.

3. SIZING BY LANE
Table: lane | leverage limit | DSCR floor | debt yield floor | rate and amortization | loan by LTV | by DSCR | by debt yield | binding | resulting LTV | debt yield | DSCR.
Illustrative terms are labeled; real quotes replace them.

4. LANE SCREEN
Likely / Possible with structure / Unlikely, with reasons.

5. STRUCTURE REQUIRED
Reserves, cash management, agreements, ground lease, recourse and guaranty terms to read, prepayment, timing.

6. PIP AND FRANCHISE GATE
Open items and what closes them.

7. VERDICT
Financeable as requested / with structure / not financeable as requested; the gap and the options.

8. NEXT STEPS
Lender outreach list criteria; documents to prepare; counsel items.
```

---

## Illustrative Sizing (Synthetic)

Using the synthetic 150-key hotel in `skills/hospitality/hotel-underwriting-model-builder.md` (value $27,474,896; lender NCF $2,294,140; total cost $28,787,020). The terms below were chosen inside published ranges and are not quotes. Computed and checked in Python.

| Lane (illustrative terms) | Loan | Binding test | LTV | Debt yield on lender NCF | DSCR on lender NCF |
|---|---|---|---|---|---|
| CMBS: 65% LTV, 1.40x, 13.5% DY, 6.75%, 30-year | $16.99M | Debt yield | 61.9% | 13.5% | 1.73x |
| Life company: 60% LTV, 1.50x, 14.0% DY, 6.50%, 30-year | $16.39M | Debt yield | 59.6% | 14.0% | 1.85x |
| Bank: 60% LTV, 1.30x, 6.75%, 20-year amortization | $16.48M | LTV | 60.0% | 13.9% | 1.53x |
| Debt fund: 70% LTC, 10.0% interest-only, 1.10x IO, 9% DY | $20.15M | LTC | 73.3% | 11.4% | 1.14x (interest-only) |

Read the table as a shape, not a quote: the three permanent lanes cluster around $16.4M to $17.0M because trailing cash flow, not LTV, is the constraint. The debt fund lane gives about $3.2M to $3.8M more proceeds and leaves a 1.14x interest-only coverage cushion, which is only as good as the business plan and the exit.

---

## Quality Checks

1. Sizing uses lender NCF on a trailing basis, after the greater of contract and market management fee and the reserve, and is labeled that way.
2. Every lane shows its binding test.
3. The requested loan is compared to each lane's result and the gap is stated.
4. Published ranges carry source and date and are shown as ranges.
5. Debt service constant is computed from rate and amortization; interest-only loans are tested as if amortizing.
6. Open PIPs, franchise expiry, and ground lease term appear in the structure list.
7. No sizing relies on pro forma income from an unfunded PIP.
8. Refinance cases compare the maturing balance to current proceeds.
9. The verdict names conditions, not a promise. The output says it is not a lender commitment.
10. No person is scored, ranked, or judged. Guaranty and sponsor terms are read from the term sheet.

---

## When Data is Missing

- **No TTM statement.** Do not size. Provide the data request list and a range only if the user supplies an NOI estimate, labeled "borrower estimate".
- **No agreement terms.** Show the lane screen as provisional and hold the verdict.
- **No PIP estimate.** Show the lane screen with PIP unscoped and a sensitivity per key.
- **No lender terms.** Use ranges from `knowledge/hotel-lender-criteria.md` and label every number "illustrative range".
- **Ground lease terms unknown.** Mark leasehold lanes "Possible with structure" at best.

---

## Confidence Scoring

- **High:** TTM statement ties to the books, lender terms from quotes or term sheets, agreements and PIP scoped.
- **Medium:** Published ranges used for terms, or one agreement missing.
- **Low:** Pro forma only, no agreements, unscoped PIP, or a transitional hotel with no stabilization evidence.

State the score and the one item that would raise it.

---

## Red Flags & Dealbreakers

- Requested loan sized on forward NOI when lenders will use trailing NOI
- An open PIP with no funding path and a conduit execution
- Franchise agreement expiring inside the loan term, or a sale-triggered new agreement not yet obtained
- Management agreement with no termination path after foreclosure
- Management fee below market in an affiliate agreement
- Ground lease term shorter than the loan term plus a tail
- Trough months below debt service in a seasonal hotel with no reserve
- A debt fund request with no refinance exit analysis
- SBA structure on an investor-owned hotel run by a manager with sole discretion over operations

---

## Related Knowledge Bases

- `knowledge/hotel-lender-criteria.md`: lanes, ranges, rating agency conventions, SBA, reserves, market context
- `knowledge/hotel-operating-metrics-and-usali.md`: NOI definitions, formulas, fee and reserve ranges
- `knowledge/underwriting-calc.md`: general CRE formulas

---

## Research Basis

Rating agency cash flow conventions: S&P (2025-08-21), Fitch (effective 2026-01-30), S&P Atrium presale (2024-10-02), KBRA SDR 2024-DSNY (2024-04-15). Lender lane ranges: Crittenden Report (2026-01-26) and secondary 2026 lender guides, labeled as secondary. SBA: SOP 50 10 8 notices (2025). PIP and franchise transfer: Goodwin (2018), Seyfarth (2025). SNDA: Sidley (2025). Credit context: Trepp (2026-12-01), KBRA (2026-12-15). Full source table: `research/hospitality/hotel-financing-fit-research.md`.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
