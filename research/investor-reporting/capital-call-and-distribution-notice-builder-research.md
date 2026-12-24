# Capital Call and Distribution Notice Builder Research

## Purpose

- Supports `skills/investor-reporting/capital-call-and-distribution-notice-builder.md`
- Intended users: Sponsors, fund administrators and asset managers preparing capital call and distribution notices to existing investors in U.S. commercial real estate JVs and funds.

## U.S.-Only Assumptions

- Geography: United States. Securities references are to U.S. federal law and rules; state securities (blue sky) law is not covered.
- Deal type: privately held U.S. commercial real estate joint ventures, syndications and funds reporting to existing investors.
- Legal assumptions: nothing here is legal, tax or investment advice. Whether a sponsor is an investment adviser, which offering exemption applies and what a communication may say are questions for the user's securities counsel.
- The skill drafts notice text for the user to review and send. It never contains bank details and never asks for them.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| ILPA Capital Call and Distribution Template, Suggested Guidance | Institutional Limited Partners Association | https://ilpa.org/wp-content/uploads/2025/09/ILPA-Suggested-Guidance-2025-Final.pdf | 2025-09 | 2026-12-24 | Industry standards body (quasi-primary) | Version 2.0; supplements the manager's own notice; first delivery expected from Q1 2027; scope includes private equity, private credit, real assets, funds of funds and co-investment |
| Updated Advisory on Email Compromise Fraud Schemes Targeting Vulnerable Business Processes (FIN-2019-A005) | FinCEN | https://fincen.gov/system/files/advisory/2019-07-16/Updated%20BEC%20Advisory%20FINAL%20508.pdf | 2019-07-16 | 2026-12-24 | Primary government | Business email compromise and altered payment instructions; confirm changes out of band through known contacts |
| Business E-mail Compromise PSA I-050417-PSA | FBI Internet Crime Complaint Center | https://ic3.gov/PSA/2017/PSA170504 | 2017-05-04 | 2026-12-24 | Primary government | Public service announcement on business email compromise and verification of payment changes |
| 17 CFR 240.10b-5 Employment of manipulative and deceptive devices | SEC rule text via Cornell LII | https://law.cornell.edu/cfr/text/17/240.10b-5 | Continuously updated; version in force at access | 2026-12-24 | Primary regulation | Untrue statements and misleading omissions of material fact in connection with a securities purchase or sale |
| 17 CFR 275.206(4)-8 Pooled investment vehicles | SEC rule text via Cornell LII | https://law.cornell.edu/cfr/text/17/275.206(4)-8 | Continuously updated; version in force at access | 2026-12-24 | Primary regulation | Antifraud rule for advisers to pooled investment vehicles, covering statements to investors and prospective investors |
| ILPA Principles 3.0 | Institutional Limited Partners Association | https://ilpa.org/wp-content/uploads/2019/06/ILPA-Principles-3.0_2019.pdf | 2019 | 2026-12-24 | Industry standards body (quasi-primary) | Whole-of-fund waterfall as the preferred model, deal-by-deal with lower-of-cost-or-market and escrow safeguards, clawback gross of tax, hard hurdle; written for private equity funds |
| ILPA Reporting Template v2.0, Suggested Guidance | Institutional Limited Partners Association | https://ilpa.org/wp-content/uploads/2025/01/ILPA-Reporting-Template-v.-2.0-Suggested-Guidance.pdf | 2025-01 | 2026-12-24 | Industry standards body (quasi-primary) | First reporting period Q1 2026; gross and net performance, fees and expenses; guidance states it was designed for closed-end private equity and does not fully meet real estate needs |
| Joint Venture Capital Obligations in the Time of COVID-19 | Allen Matkins | https://allenmatkins.com/real-ideas/joint-venture-capital-obligations-in-the-time-of-covid-19.html | 2020-05-11 | 2026-12-24 | Law firm commentary | Capital call mechanics, default remedies and dilution in real estate JVs |
| Key Terms of Real Estate Joint Venture Agreements | Bradley Arant Boult Cummings (The Practical Lawyer) | https://bradley.com/-/media/files/insights/publications/2023/09/key-terms-of-real-estate-joint-venture-agreements.pdf | 2023-10 | 2026-12-24 | Law firm commentary | Practitioner overview of JV economics, capital contributions, distributions, promotes and governance |
| Distribution Waterfalls in Real Estate | The Crowdfund Lawyer (Dickinson Wright) | https://thecrowdfundlawyer.com/blog/syndication-and-fund-formation/distribution-waterfalls-real-estate/ | 2026-04-03 | 2026-12-24 | Law firm commentary | Plain-language waterfall structures: preferred return, return of capital, catch-up and tiers |

Source count: 10, of which 7 are primary government, regulation text or standards-body (quasi-primary) documents. Every URL above was opened on the access date. Pages that could not be read (for example some law firm and agency pages that returned errors) were not cited.

## Key Findings

### Notice content

- The ILPA Capital Call and Distribution Template guidance (Version 2.0, September 2025) is a suggested template that supplements the manager's own notice, expects first delivery from Q1 2027, and states a scope that includes private equity, private credit, real assets, funds of funds and co-investment. The notice builder uses its field list as a completeness check (what is being called, purpose, amounts by category, due date, how to confirm) while keeping the agreement's own notice terms as the controlling content.
- Allen Matkins covers capital call mechanics and default remedies in real estate JVs. The notice builder therefore pulls notice period, due date, default and cure language from the agreement and quotes it only from supplied text.

### Payment fraud controls

- FinCEN advisory FIN-2019-A005 (updated July 2019) describes business email compromise schemes that redirect payments, and recommends confirming payment instruction changes through a different, known channel. The FBI IC3 public service announcement of May 2017 describes the same pattern for business email compromise.
- The skill's standing rules follow from these: the notice never contains wire or account details and never asks for them; it tells the recipient that payment instructions were delivered through a verified channel; it says that any changed instruction is to be confirmed by calling a telephone number already on file; and it tells the user to deliver instructions through a verified channel outside the notice.

### Accuracy and disclosure

- Rules 10b-5 and 206(4)-8 require that statements to investors are not misleading. A notice that states a purpose or use of proceeds must match supplied documents. The skill does not describe performance or promise results in a notice.

### Distributions

- Waterfall figures in a distribution notice come from the waterfall modeler or the administrator's records, never recomputed in the notice. ILPA Reporting Template v2.0 guidance asks for fee and expense disclosure and gross and net performance, and ILPA Principles 3.0 covers waterfall and fee practices. The skill shows each component of a distribution (for example return of capital and profit) separately so investors can reconcile it. That layout is the skill's own choice. Both ILPA documents are written for private equity funds and are context only.

## Benchmark and Formula Decisions

- No default notice period, cure period or default remedy is adopted. The agreement's terms are quoted or the field is left as a bracketed question.
- The verified-channel statement is a fixed block in every notice, using the wording documented in the skill.
- Amounts are totals checked by the skill (sum of components equals total called or distributed); the skill re-adds them.

## Conflicting Source Resolution

- ILPA templates are for private equity-style funds. A single-asset JV may have no administrator and bespoke notice terms. The agreement controls.
- FinCEN and IC3 describe fraud patterns, not a standard notice text. The notice wording is the skill's own drafting, based on their recommendations to verify changes through known contacts.

## Edge Cases and Red Flags

- A changed investor address, account or contact appearing in a request is a stop condition, to be confirmed by phone with a number already on file.
- Notice delivery methods and deemed-receipt clauses are legal questions in the agreement. Do not assume e-mail delivery is valid.
- Defaults, dilution and penalties for missed calls need counsel before any notice invokes them.
- Capital calls for different purposes (acquisition, fees, expenses, reserves) should be itemized, and use-of-proceeds statements must be supplied by the user.

## Open Questions

- ILPA guidance is for private equity-style funds. Whether it fits a given real estate JV is a judgment for the sponsor.
- No U.S. rule or case law on capital call notice formalities was researched. That is counsel's role.
- The FinCEN and FBI sources are from 2019 and 2017. Newer advisories exist and were not reviewed.
