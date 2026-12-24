---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Hotel Market and STR Report Reader

Read a U.S. hotel's benchmarking report and market data, test the competitive set and the index math, separate rate from occupancy, and decide how much trailing performance can be underwritten.

---

## When to Use This Skill

Use this skill when buying, refinancing, valuing, or lending on a U.S. hotel and the user has a STR / CoStar benchmark report (STAR or equivalent), an appraisal or market study, or a monthly performance summary and needs to know what the numbers actually say. Use it before the operating statement analyst and the underwriting model builder, so the revenue case rests on a tested market read.

This skill stops at the market read. Normalizing the hotel's own P&L is [Hotel Operating Statement Analyst](skills/hospitality/hotel-operating-statement-analyst.md). Building the forward model is [Hotel Underwriting Model Builder](skills/hospitality/hotel-underwriting-model-builder.md). Short-term rentals and casinos are out of scope.

**Data licensing.** STR / CoStar report data is licensed to the subscriber. Work only from reports the user is entitled to use, quote the minimum needed, and do not paste full tables into shared output. The examples in this repo are synthetic. Published public figures (for example a CoStar press release) may be cited with attribution and a date.

This is educational decision support, not legal, tax, investment, appraisal, or financing advice. It does not replace a market study or appraisal.

---

## What You'll Need to Provide

- The benchmark report: monthly, year-to-date, trailing 12 months (TTM), and three-year views for occupancy, ADR, RevPAR, and the three indices (MPI, ARI, RGI), with the reporting period end date
- The comp set: hotel names, keys, chain scale, open and renovation dates, and the date and reason for any set change
- The subject's key count, chain scale, brand, open date, and renovation history
- The hotel's own rooms revenue and rooms sold for the same periods, so the report can be reconciled to the accounting records
- Segmentation and channel data if available (transient, group, contract, leisure, corporate, extended stay; brand.com, OTA, and central reservations share)
- New supply: hotels under construction or permitted in the comp area, with keys and expected opening dates
- Demand generators and known events (convention center, hospital, university, airport, stadium, large employer) and any single-source concentration
- The hold period and the question the market read must answer (purchase price support, refinance proceeds, lease-up case, PIP return)

---

## Mission

Produce a market read that says:

1. What the subject actually earned, in occupancy, ADR, and RevPAR, on a consistent period basis
2. Where it stands against its set, split into occupancy-led and rate-led share
3. Whether the set is trustworthy
4. How seasonal the hotel is and what the trough months look like
5. What supply and demand changes could move the answer inside the hold
6. Which performance period the model should start from, and what bridge is needed to get from there to Year 1

---

## Strategy

### Step 1: Fix the definitions

Use the STR / CoStar glossary definitions and state them in the output.

- Occupancy = rooms sold / rooms available
- ADR = room revenue / rooms sold
- RevPAR = room revenue / rooms available = ADR x occupancy
- MPI = (subject occupancy / comp set occupancy) x 100
- ARI = (subject ADR / comp set ADR) x 100
- RGI = (subject RevPAR / comp set RevPAR) x 100

The three indices relate by RGI = MPI x ARI / 100. Check every report against it. A mismatch beyond rounding means a number was misread or the report mixes periods.

### Step 2: Reconcile the report to the hotel's books

Compare report rooms revenue and rooms sold to the hotel's general ledger or operating statement for the same months. Confirm how the report treats taxes, service charges, resort fees, comp rooms, and group and contract rooms against the operating statement's rooms revenue. Read the current glossary definition for room revenue before explaining a gap. An unexplained gap larger than rounding stays open; do not "fix" it by choosing the higher number.

### Step 3: Test the comp set

The index is only as reliable as the set. Check:

- **Size and weight.** A set of three hotels with one dominant property tracks that property, not the market. Report the share of set rooms held by the largest hotel.
- **Fit.** Same chain scale, similar facilities, same demand pocket. A set built to flatter the subject shows an inflated RGI.
- **Change history.** A set change resets comparability. Note the date, and request index history on the old and new set.
- **Disruption.** A comp renovated, closed, or rebranded during the period distorts the comparison. Management agreement performance tests commonly excuse a failure caused by the closure of a comp set hotel, so the same event matters twice (HVS Guide to Hotel Management Contracts, 2020 excerpt).
- **Market versus set.** Compare the subject to the wider submarket or market, not only to the set.

### Step 4: Read the indices as a source of share

Compute MPI, ARI, and RGI for TTM and for the last three and twelve months.

- RGI above 100 from occupancy alone (MPI high, ARI near or below 100) means the hotel is buying share with rate. Test whether the discounting is sustainable and what it does to flow-through.
- RGI above 100 from rate (ARI high, MPI near or below 100) means pricing power but possibly weak demand capture.
- RGI below 100 with a pending renovation, flag change, or manager change needs a stated reason and a date when the index should recover. Do not assume the recovery.

Reference point: a hotel at fair share shows indices near 100. Where a published performance test uses 80% to 95% of comp set RevPAR (DLA Piper Hotel Management Handbook, U.S., 2021), the subject's RGI history shows how much cushion the agreement gives.

### Step 5: Seasonality and the trough

Build monthly occupancy, ADR, and RevPAR. Compute ADR by dividing revenue by rooms sold, never by averaging monthly ADRs. Identify the peak and trough months, the peak-to-trough RevPAR ratio, and whether any month falls below the level needed to cover fixed costs and debt service. Lenders analyze hotels on a trailing 12-month basis because seasonality makes partial years unrepresentative (S&P CMBS Global Property Evaluation Methodology, 2025).

### Step 6: Demand mix and concentration

Describe the hotel's segment mix and what each segment needs: corporate and negotiated accounts follow company travel, group follows booking pace and meeting space, leisure follows events, weather, and price. Flag a single source of demand (one employer, one hospital system, one event) that exceeds a large share of rooms sold, and ask what happens if it leaves.

### Step 7: Supply and new openings

List under-construction and permitted hotels in the comp area with keys, chain scale, and expected opening date. State new keys as a percentage of existing supply. Assume nothing about national pipeline data in a local market. As national context only, KBRA (2026-12-15) cites a CBRE expectation of inventory growth below 1% a year over the next three years; local pipeline controls.

### Step 8: Place performance in dated market context

Use public data as dated context only. CoStar's 2025 full-year release (2026-01-20) reported U.S. occupancy of 62.3%, ADR of $160.54, and RevPAR of $100.02, with occupancy and RevPAR down for the first time since 2020. KBRA (2026-12-15) cites a K-shaped recovery with CBRE forecasting 2026 luxury RevPAR growth of about 5.2% against about 0.7% for midscale. State the date and the source. A hotel's chain scale decides which part of that picture applies. Validate current local market conditions before using any national figure.

### Step 9: Choose the underwriting base and the bridge

- **Base period.** Use TTM for the base. Lenders use it (S&P, Fitch). Use forward periods only with a documented bridge.
- **Bridge TTM to Year 1.** List the occupancy change, ADR change, and the driver of each (renovation complete, flag change, market growth, new management). Mark each driver "contracted or completed", "planned and funded", or "assumed".
- **Forward index discipline.** Year 1 RGI above TTM RGI needs a named driver. Do not carry a recovery that has no funded plan.
- **Ramp-up.** For a new or repositioned hotel, a peer-reviewed study of 3,699 hotels supports the common three-year build-up assumption, with variation by type and location (O'Neill, Cornell Hospitality Quarterly, 2011). State the build-up used and its source.

---

## Output Format

```
HOTEL MARKET READ - [Hotel], [City, State]
Period basis: TTM ended [date] | Report source: [STR / CoStar STAR, appraisal, other] | Data licensed to: [user/firm]

1. PERFORMANCE SUMMARY
| Period | Occupancy | ADR | RevPAR | MPI | ARI | RGI |
| TTM | | | | | | |
| YTD | | | | | | |
| Last 3 months | | | | | | |
| Prior TTM | | | | | | |
Index check: RGI vs MPI x ARI / 100 -> [match / mismatch]
Books reconciliation: report rooms revenue [x] vs books [y]; difference [z]; explanation [ ]

2. COMP SET TEST
Hotels, keys, share of set rooms; largest hotel's weight; changes in period; disruption; fit rating (good / questionable / poor) with reasons.

3. SOURCE OF SHARE
Occupancy-led / rate-led / balanced, with the monthly pattern and what it implies for flow-through.

4. SEASONALITY
Monthly table: occupancy, ADR (revenue-weighted), RevPAR, peak month, trough month, peak-to-trough ratio, trough-month coverage note.

5. DEMAND AND SUPPLY
Segment mix, concentration flags, supply pipeline with keys and dates, local demand generators and risks.

6. DATED MARKET CONTEXT
National or chain-scale data with source and date. Local controls.

7. UNDERWRITING BASE AND BRIDGE
Base period; TTM to Year 1 bridge table with driver status (completed / funded / assumed); forward RGI vs TTM RGI.

8. MARKET VERDICT
Supported / Supported with adjustments / Not supported, with the load-bearing reasons and the evidence that would change it.

9. OPEN ITEMS
What the user must obtain: missing months, set history, segment data, supply details.
```

---

## Quality Checks

1. Every ADR is revenue-weighted. Show one aggregation check: sum of monthly rooms revenue divided by sum of monthly rooms sold equals the annual ADR used.
2. RGI = MPI x ARI / 100 within rounding on every row. Worked check with synthetic numbers: subject occupancy 72.2%, ADR $167.02, RevPAR $120.62; comp set occupancy 70.0%, ADR $168.00, RevPAR $117.60. MPI 103.2, ARI 99.4, RGI 102.6, and 103.2 x 99.4 / 100 = 102.6.
3. Every period is labeled with its end date. TTM, YTD, and calendar year are never mixed in one comparison.
4. Rooms available uses actual days in each month and the keys actually in service.
5. The comp set test is done even when the report is a client's own marketing summary.
6. Public benchmarks carry a source and a date. No data from a licensed report is shown beyond what the user's license allows.
7. No forecast is presented as a market fact. Forward numbers are labeled assumptions with a status.
8. No individual person is scored or ranked. The unit of analysis is the hotel, the set, and the market.

---

## When Data is Missing

- **No benchmark report.** Say the market read is incomplete. Use the hotel's own monthly occupancy and ADR for the performance table, mark the indices "not available", and make the verdict at most "Supported with adjustments" only if an appraisal or market study provides set data. Otherwise "Not supported" for any share-gain assumption.
- **Comp set history missing.** Treat any RGI trend as unreliable and ask for index history on the current and prior set.
- **Only annual data.** Do not build seasonality. State that debt service coverage in the trough cannot be tested, and ask for monthly data.
- **No segmentation.** Assume nothing about group or corporate share. Request it before underwriting a group-driven or conversion case.
- **Report revenue does not tie to books.** Hold the verdict until the gap is explained.

---

## Confidence Scoring

- **High:** TTM and monthly data tie to the books, the set is sound and stable, index identity checks out, supply pipeline sourced.
- **Medium:** Report is current but the set changed once, or the books tie within a small unexplained gap, or supply data is partial.
- **Low:** No benchmark report, annual data only, a set built by the seller, or an unreconciled revenue gap.

State the score and the single biggest thing that would raise it.

---

## Red Flags & Dealbreakers

- A comp set that changed shortly before the sale or financing, with no index history on the old set
- RGI gains that coincide with discounting, falling ADR, and weak flow-through
- A report supplied as a seller PDF that cannot be tied to rooms revenue in the books
- Forward RGI above TTM RGI with no funded driver
- A trough month that cannot cover fixed costs and debt service in a seasonal hotel
- A single demand source that drives a large share of rooms sold with no contract
- New supply opening inside the hold that the market read ignores

---

## Related Knowledge Bases

- `knowledge/hotel-operating-metrics-and-usali.md`: KPI formulas, index math, seasonality, ramp-up, dated market data
- `knowledge/hotel-lender-criteria.md`: how lenders use trailing performance and seasonality
- `knowledge/underwriting-calc.md`: general CRE formulas (debt yield, DSCR, IRR conventions)

---

## Research Basis

Index and KPI definitions: CoStar STR Benchmark glossary. Trailing-12-month and seasonality treatment: S&P CMBS Global Property Evaluation Methodology (2025-08-21) and Fitch U.S. and Canadian Multiborrower CMBS Rating Criteria (effective 2026-01-30). Performance-test ranges: DLA Piper Hotel Management Handbook, U.S. (2021) and HVS Guide to Hotel Management Contracts excerpt (2020). Market context: CoStar press release (2026-01-20), KBRA (2026-12-15). Ramp-up: O'Neill (2011). Full source table with URLs and access dates: `research/hospitality/hotel-market-and-str-report-reader-research.md`.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
