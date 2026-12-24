# JV Waterfall and Promote Modeler Research

## Purpose

- Supports `skills/investor-reporting/jv-waterfall-and-promote-modeler.md`
- Supports `scripts/jv_waterfall.py` and `tests/test_jv_waterfall.py`, the reference calculator and its hand-calculation tests
- Supports `knowledge/jv-waterfall-mechanics-and-promote-structures.md`
- Intended users: Sponsors, asset managers and capital partners who model or check distributions under a U.S. commercial real estate JV or fund agreement.

## U.S.-Only Assumptions

- Geography: United States. Securities references are to U.S. federal law and rules; state securities (blue sky) law is not covered.
- Deal type: privately held U.S. commercial real estate joint ventures, syndications and funds reporting to existing investors.
- Legal assumptions: nothing here is legal, tax or investment advice. Whether a sponsor is an investment adviser, which offering exemption applies and what a communication may say are questions for the user's securities counsel.
- Market assumption: no promote tier, preferred return, catch-up percentage or hurdle is a market default here. Every economic term is an input read from the agreement.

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

### Day count and IRR convention

- Microsoft documents XIRR as discounting irregular dated cash flows on an actual/365 basis. The calculator uses the same convention for hurdle accounts and reported IRR, so its IRR can be reproduced in a spreadsheet.
- An IRR hurdle is modeled as an account that grows at the hurdle rate and is reduced by distributions to the investor class. This is the calculator's stated convention. The practitioner sources read here describe preferred return and IRR tiers in prose and do not fix one formula, so the agreement's own definition (compounding frequency, day count, treatment of capital calls) must be confirmed by the user.

### Waterfall components

- The practitioner sources (Crowdfund Lawyer, Adventures in CRE, Bradley) describe waterfalls built from return of capital, preferred return, tiered promote and a GP catch-up. Names and ordering are agreement-specific, which is why the modeler requires the agreement text for order of cash.
- Allen Matkins treats capital calls, default remedies and dilution as part of JV economics. The calculator supports contributions at any date (including a mid-hold call) and leaves default and dilution mechanics to the agreement reviewer.

### Whole-fund, deal-by-deal and clawback

- ILPA Principles 3.0 prefers a whole-of-fund waterfall. Where a deal-by-deal waterfall is used, it recommends safeguards such as a lower-of-cost-or-market test and an escrow of carried interest, with 30% or more given as an example, and a clawback computed gross of tax. These are written for private equity funds and are used here as a checklist of terms to look for, not as defaults for a real estate JV.
- The calculator reports the clawback screen as the lesser of promote received and the remaining preferred-return hurdle shortfall at the as-of date, and for portfolios as deal-by-deal promote minus whole-fund promote. These are screening conventions chosen for the tool and labelled as such. The contractual clawback formula controls.

### Performance measures

- NCREIF PREA Reporting Standards (2025 Handbook Volume I) require a since-inception IRR and multiple measures, and require disclosure of whether returns are gross or net and at what level. The modeler therefore reports gross-to-net bridges and states the level.
- The January 2026 NCREIF PREA white paper discusses MOIC against TVPI, DPI, PIC and RVPI. The modeler's equity-multiple hurdle uses cumulative investor distributions divided by cumulative contributions, which corresponds to a distributions-only multiple. It is named as such in the output so it is not confused with TVPI.
- ILPA Reporting Template v2.0 guidance asks for gross and net performance and fee and expense detail. Its own text states it was designed for closed-end private equity, so it is a reference for what investors may ask to see, not a real estate standard.

### Fees outside the waterfall

- JV agreements commonly charge fees to the entity (for example asset management, acquisition, development, leasing or financing fees). This is general practice and is not tied to a cited source here. The calculator deducts fees from gross cash first and reports them on their own line, and the agreement controls whether a fee is a cost of the deal or a payment from the GP's share. ILPA Reporting Template guidance is the reference for how fees and expenses may be shown to investors.

## Benchmark and Formula Decisions

- Defaults adopted from sources: actual/365 day count (Microsoft XIRR documentation); gross and net labelling and since-inception IRR (NCREIF PREA 2025).
- Conventions chosen by the calculator and labelled as such: IRR-account hurdles, catch-up size p x P / (c - p), same-day contributions before distributions, GP co-invest pari passu with promote on LP capital only by default, clawback screen formula.
- No default values for pref rate, split, hurdle or catch-up. These must come from the agreement.
- Verification: every hand-calculated example in the knowledge base is reproduced in `tests/test_jv_waterfall.py`, which also asserts that cash is conserved in every period.

## Conflicting Source Resolution

- Sources use different names for similar mechanics (hurdle, pref, return of capital, catch-up). The note resolves by defining each term once in the knowledge base and requiring the agreement's own words to be mapped to those terms.
- ILPA and NCREIF performance standards are oriented to funds, while JV agreements are bespoke. Agreement text takes priority over either standard.
- Mayer Brown's paper is written for a European audience and was used only to confirm that a given issue (for example promote ordering or default) is commonly negotiated, not for any U.S. term.

## Edge Cases and Red Flags

- Promote definitions that depend on project-level IRR rather than investor-level IRR, or on a cash-on-cash test, are not modeled by the IRR-account approach without custom rules. Flag them.
- A hurdle computed on levered project cash flow, on capital with a different contribution timing, or on a monthly rather than annual effective rate can change tier boundaries. Confirm the rate convention.
- Interim promote distributions followed by a later capital call can create clawback exposure. Run the multi-period case before any promote is paid.
- Tax distributions, special allocations, partnership tax capital accounts and carried-interest tax treatment are outside the calculator. Send them to tax and legal advisers.

## Open Questions

- No primary source defines how an IRR hurdle account is measured in a real estate JV. The practitioner sources describe the idea only in prose. Counsel or the agreement author should confirm the convention in each deal.
- ILPA Performance Template guidance was not opened for this note.
- No survey of market-standard promote tiers is cited, and none is adopted as a default.
