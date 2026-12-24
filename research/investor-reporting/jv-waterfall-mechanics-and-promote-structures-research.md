# JV Waterfall Mechanics and Promote Structures Research

## Purpose

- Supports `knowledge/jv-waterfall-mechanics-and-promote-structures.md`
- Supports `scripts/jv_waterfall.py` and `tests/test_jv_waterfall.py`
- Intended users: Anyone using the Investor Reporting skills who needs the definitions, formulas and worked examples behind a real estate JV waterfall.

## U.S.-Only Assumptions

- Geography: United States. Securities references are to U.S. federal law and rules; state securities (blue sky) law is not covered.
- Deal type: privately held U.S. commercial real estate joint ventures, syndications and funds reporting to existing investors.
- Legal assumptions: nothing here is legal, tax or investment advice. Whether a sponsor is an investment adviser, which offering exemption applies and what a communication may say are questions for the user's securities counsel.
- No term, rate or split in the knowledge base is a market default. Worked examples use invented round numbers and are reproduced by the test suite.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| XIRR function | Microsoft Support | https://support.microsoft.com/en-us/office/xirr-function-de1242ec-6477-445b-b11b-a303ad9adc9d | n.d. | 2026-12-24 | Vendor documentation (convention reference) | XIRR discounts irregular cash flows on an actual/365 basis |
| ILPA Principles 3.0 | Institutional Limited Partners Association | https://ilpa.org/wp-content/uploads/2019/06/ILPA-Principles-3.0_2019.pdf | 2019 | 2026-12-24 | Industry standards body (quasi-primary) | Whole-of-fund waterfall as the preferred model, deal-by-deal with lower-of-cost-or-market and escrow safeguards, clawback gross of tax, hard hurdle; written for private equity funds |
| ILPA Reporting Template v2.0, Suggested Guidance | Institutional Limited Partners Association | https://ilpa.org/wp-content/uploads/2025/01/ILPA-Reporting-Template-v.-2.0-Suggested-Guidance.pdf | 2025-01 | 2026-12-24 | Industry standards body (quasi-primary) | First reporting period Q1 2026; gross and net performance, fees and expenses; guidance states it was designed for closed-end private equity and does not fully meet real estate needs |
| NCREIF PREA Reporting Standards 2025 Handbook, Volume I | NCREIF / PREA Reporting Standards | https://reportingstandards.info/wp-content/uploads/2025/08/rs-handbook-volume-i.pdf | 2025-08-20 (update date shown in document) | 2026-12-24 | Industry standards body (quasi-primary) | Effective for fiscal years ending on or after 2025-12-31; since-inception IRR disclosure (PR.06) and multiple measures (PR.07 to PR.10); applies to commingled funds and separate accounts |
| Performance metrics white paper (MOIC, TVPI, DPI, PIC, RVPI) | NCREIF / PREA Reporting Standards | https://reportingstandards.info/wp-content/uploads/2026/01/rs-performance-metrics-whitepaper-final-1.21.2026.pdf | 2026-01-21 | 2026-12-24 | Industry standards body (quasi-primary) | How multiple-of-invested-capital and paid-in-based ratios are used and labelled |
| Key Terms of Real Estate Joint Venture Agreements | Bradley Arant Boult Cummings (The Practical Lawyer) | https://bradley.com/-/media/files/insights/publications/2023/09/key-terms-of-real-estate-joint-venture-agreements.pdf | 2023-10 | 2026-12-24 | Law firm commentary | Practitioner overview of JV economics, capital contributions, distributions, promotes and governance |
| Real Estate Joint Ventures: Building Solid Foundations, key issues to address in JV agreements | Mayer Brown | https://mayerbrown.com/-/media/files/perspectives-events/publications/2020/04/real-estate-joint-ventures-building-solid-foundations_key-issues-to-address-in-jv-agreements.pdf | 2020 | 2026-12-24 | Law firm commentary (European focus) | Issue list for JV agreements; written for a European audience, used for issue spotting only |
| Joint Venture Capital Obligations in the Time of COVID-19 | Allen Matkins | https://allenmatkins.com/real-ideas/joint-venture-capital-obligations-in-the-time-of-covid-19.html | 2020-05-11 | 2026-12-24 | Law firm commentary | Capital call mechanics, default remedies and dilution in real estate JVs |
| Distribution Waterfalls in Real Estate | The Crowdfund Lawyer (Dickinson Wright) | https://thecrowdfundlawyer.com/blog/syndication-and-fund-formation/distribution-waterfalls-real-estate/ | 2026-04-03 | 2026-12-24 | Law firm commentary | Plain-language waterfall structures: preferred return, return of capital, catch-up and tiers |
| Real Estate Equity Waterfall Model with Catch-Up and Clawback | Adventures in CRE | https://adventuresincre.com/real-estate-equity-waterfall-model-catch-up-clawback/ | Updated 2026-11-11 | 2026-12-24 | Practitioner commentary | Worked waterfall mechanics with catch-up and clawback; used to cross-check definitions, not as a rule source |

Source count: 10, of which 4 are primary government, regulation text or standards-body (quasi-primary) documents. Every URL above was opened on the access date. Pages that could not be read (for example some law firm and agency pages that returned errors) were not cited.

## Key Findings

### Definitions

- The knowledge base defines each term once (return of capital, preferred return, hurdle, tier, promote, catch-up, clawback, co-invest) and tells the reader to map the agreement's wording onto these terms before calculating. Crowdfund Lawyer, Adventures in CRE and Bradley use overlapping names for the same mechanics, and Adventures in CRE and Crowdfund Lawyer give worked examples with catch-up and clawback that were used as cross-checks of the formulas.

### Formulas and conventions

- Actual/365 day count follows Microsoft's XIRR documentation, so reported IRRs can be reproduced in a spreadsheet.
- Catch-up size X = p x P / (c - p) comes from solving for the GP's target share p of cumulative profit P when the GP receives share c of catch-up cash (c greater than p). Hand calculations and unit tests confirm it, for example a full catch-up on sale proceeds of 1,400,000 in the test suite gives an 80,000 promote.
- The IRR-account hurdle, simple-versus-compounding preferred return, equity-multiple hurdle, deal-by-deal versus whole-fund and clawback screen are the calculator's conventions, described as such. They are not taken from a single standard.

### Standards context

- ILPA Principles 3.0 prefers a whole-of-fund waterfall and sets out safeguards for deal-by-deal waterfalls (lower of cost or market, escrow, clawback gross of tax). The knowledge base reproduces these as comparison points and labels them as written for private equity funds.
- NCREIF PREA 2025 and its January 2026 white paper are cited for gross and net labelling, since-inception IRR and the difference between MOIC and the paid-in-based ratios.

## Benchmark and Formula Decisions

- Defaults sourced: actual/365; gross and net labelling.
- Conventions chosen and labelled: IRR-account hurdle, catch-up formula, co-invest treatment, clawback screen.
- Worked examples are verified by running `tests/test_jv_waterfall.py` (25 tests passing at last run; see the test file for the hand calculations).

## Conflicting Source Resolution

- Practitioner sources use different words for the same mechanic. The knowledge base fixes one vocabulary and a mapping table.
- Standards for funds (ILPA, NCREIF) and JV practice differ in structure. The agreement controls.

## Edge Cases and Red Flags

- Promote tiers tested on project-level or leveraged cash flows, rather than investor-level cash flows, are not covered by the calculator's default convention.
- Tax distributions, special allocations, preferred equity layers and mezzanine structures need separate treatment.
- A clawback may be due only at liquidation, or tested periodically, or capped at after-tax proceeds. The contract formula governs.

## Open Questions

- No primary source standardizes real estate JV waterfall mechanics.
- ILPA Performance Template guidance was not opened.
- Market-norm tiers and splits are intentionally not published.
