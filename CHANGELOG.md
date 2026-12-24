# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Changed

- README and `docs/HOW-TO-USE.md`: Cursor is now Grok Build, and the setup steps copy a whole pack into `.agents/skills/` or `.grok/skills/`. The old step copied one `.md` file into `.cursor/rules/`, which the Grok Build desktop app ignores.

## [1.9.1] - 2026-12-24

### Fixed

- Older skills now agree with the sourced figures added in v1.9.0. `knowledge/underwriting-calc.md`: management fee, LTV, DSCR, debt yield, other income, bad debt, expense ratio, payroll and reserve guidance cites NAA 2024, Fannie Mae, Freddie Mac, HUD, the OCC handbook or CREFC where a source exists, and is labeled an unsourced rule of thumb where none does. The acquisition screen's minimum DSCR is 1.25x (was 1.20x).
- `knowledge/underwriting-calc.md`, lease-up edge case: a stabilized 1.20x DSCR was marked as meeting the agency minimum. It is below 1.25x; the example now says so and shows the loan that does meet it (about $21.52M).
- `opex-analyst` and `annual-operating-budget-builder` no longer flag a management fee only because it is under 3% of EGI. They check it against the signed agreement; NAA's 2024 average is about 2.95%. Bad debt is checked against the property's own collections first.
- `quote-comparator` and `term-sheet-builder` no longer fail every loan above 75% LTV. They test the buyer's own limit or, if none, the lender program's maximum. `lender-outreach` uses the lender's stated debt yield minimum.

### Changed

- The eleven plugins whose files changed get a patch bump.

## [1.9.0] - 2026-12-24

### Added

- Investor Reporting v1 (plugin `aicn-cre-investor-reporting` 1.0.0): 5 skills for U.S. JV waterfall and promote modeling, JV agreement economics review, LP quarterly updates, capital call and distribution notices, and investor question responses; 2 knowledge bases; 7 research notes. Scope is reporting to existing investors. The pack does not help solicit new investors and sends offering, marketing and performance-claim questions to counsel.
- `scripts/jv_waterfall.py`, a standard-library waterfall calculator, and `tests/test_jv_waterfall.py` (28 tests: cash conservation, each tier, a deal that never clears the pref, a multi-year deal with a mid-hold call, clawback, co-invest, simple and compounding pref, whole-fund versus deal-by-deal, same-date ordering, ambiguous hurdle logic).
- Leasing v1 (plugin `aicn-cre-leasing` 1.0.0): 5 U.S. leasing skills for landlord and tenant representation across office, industrial and retail (lease LOI builder, proposal and counterproposal comparator, net effective rent and lease economics analyst, tenant rep space requirements and occupancy cost analyst, leasing pipeline and renewal negotiation brief builder); 2 knowledge bases; 7 research notes. LOI guidance says LOIs are generally meant to be non-binding except for named provisions, that enforceability varies by state and wording, and that counsel should review. No commission rate or discount rate is stated as standard.
- `tools/leasing/lease_economics.py` with 45 tests: a standard-library net effective rent calculator for landlord and tenant views. No network access, no file writes. The plugin ships a copy.
- Deal Sourcing v1 (plugin `aicn-cre-deal-sourcing` 1.0.0): 5 skills (buy box builder, broker email and listing triage, quick deal screen, property and owner entity research, sourcing pipeline and follow-up tracker); 2 knowledge bases; 7 research notes; a fictional sample inbox, sample buy box and expected results in `templates/sample-inputs/deal-sourcing`. Scores apply to properties and deals only. Owner research is entity-level. Outreach is drafted for a person to send. Triage names embedded instructions and payment-request fraud flags and follows neither.
- Hospitality v1 (plugin `aicn-cre-hospitality` 1.0.0): 5 U.S. hotel skills (market and STR report reader, operating statement analyst, underwriting model builder, franchise and management agreement reviewer, financing fit); 2 knowledge bases; 7 research notes. The underwriting skill carries a worked synthetic 150-key example, checked in Python, that values on forward NOI after reserve, sizes debt on trailing lender cash flow and prices the exit on forward NOI.
- Market Data v1 (plugin `aicn-cre-market-data` 1.0.0), an optional live-data pack with 5 skills, 2 knowledge bases and 7 research notes. It runs a standard-library Python script that calls only an allowlist of websites (Census, BLS, FEMA, HUD data hosted on Esri ArcGIS Online, Treasury, New York Fed, SEC, and FRED with a key), returns each figure with its source, URL, geography, period and retrieval time, and returns a null with a reason instead of a zero or an estimate. Keyless sources were live-tested; the key-gated paths (Census ACS, FRED, HUD API, BLS v2) were tested offline only. 37 offline tests. Listed in `.claude-plugin/marketplace.json` for GitHub installs only. It has its own privacy statement.
- `scripts/cre_calc.py` and `scripts/test_cre_calc.py`: a standard-library underwriting calculator (debt service, DSCR, IRR, equity multiple, forward-NOI exit, 27-scenario grid) with 47 tests.
- CI job `python-tests` runs the attribution check, the calculator tests, the waterfall tests, the leasing tests, the market data tests and the deal sourcing sample check.

### Changed

- Underwriting math corrected. Worked Examples 3-6 in `knowledge/underwriting-calc.md` use exact figures: Year 5 loan balance $20,778,730, levered IRR 11.92% (was 12.8%), equity multiple 1.680x (was 1.72x). Example 1's OpEx table now sums to its stated total. Exit value uses forward NOI (the year after the hold) in underwriting-calc, financial-model-builder, scenario-analyst, term-sheet-builder, hold-sell-refi-analyst and the retail, office and industrial underwriting model builders, each with the switch to trailing NOI. `financial-model-builder` counts each capital dollar once. Scenario analysis flexes rent growth, expense growth and exit cap rate, not vacancy. `templates/sample-inputs/t12-financials-sample.csv`: April, September and December monthly OpEx and NOI totals corrected.
- Multifamily benchmarks and lender criteria sourced. `knowledge/multifamily-benchmarks.md` and `knowledge/lender-criteria.md` carry source keys, as-of dates on rates and spreads, and "unsourced rule of thumb" labels. Corrected against current sources: management fee, insurance, opex anchor (NAA 2024), agency program minimums, LTV and DSCR grids, HUD 223(f), CMBS leverage, agency, CMBS and life company spreads, the NFIP multifamily limit, 421-a and 485-x, Texas Chapter 313 expiry, and Opportunity Zone permanence. Removed: the top-10 state tax table, the 18-metro tax table and the 10-25 bps green incentive. New notes under `research/multifamily/`.
- README no longer says every benchmark traces to a cited source, and the "no API keys" and "no external services" lines now name the Market Data plugin as the exception. `PRIVACY.md` and `SECURITY.md` now describe the scripts and the Market Data plugin.
- Existing plugins whose files changed get a patch bump: Acquisitions, Asset Management, Capital Markets, Development, Financing / Legal / Closing and Lender / Credit to 1.8.6; Office and Industrial and Retail to 1.8.4.
- `hold-sell-refi-analyst`: the LP cash return is measured after the waterfall, and the hurdle-proximity window and 0.15x spread are labeled unsourced rules of thumb.
- `asset-management-reporting-standards` and `quarterly-asset-review-writer`: ILPA templates are described as reference layouts for closed-end funds, not a verbatim requirement for real estate; IRR disclosure cites the NCREIF PREA Reporting Standards; tier reconciliation is no longer attributed to ILPA.
- `renewal-economics`: the multi-tier waterfall example states that tiers vary by agreement. `rescue-capital-and-pref-equity`: catch-up is defined and separated from the JV promote catch-up.
- `retail-rent-roll-and-tenant-mix-analyst`: the BOMA Z65.5 reference notes that BOMA lists the 2025 edition as current and that the GLA and 2% figures were read from the 2020 edition.
- `environmental-review`: the Zone X row states a hazard rating only, not an insurance rule.
- `quick-deal-screen`: a stated cap rate that does not reconcile with price and NOI now means REQUEST INFO, not ADVANCE. `financial-model-builder`: the management fee note cites the NAA 2024 average instead of 5-8%.

## [1.8.5] - 2026-12-24

### Changed

- Asset Management, Lender and Credit (version 1.8.5). The Anthropic directory refused both for "credit or housing eligibility from a person's profile". The skills now work on properties, lease groups and loans, and return no result about a person.
- `rent-collection-delinquency-manager`: property totals only. Keeps the aging bands, class overlays, state timelines and bad-debt reserve math. Adds a collectability split and a collection process check. Removes the unit action list, the short-term / chronic / write-off labels and the renewal routing.
- `renewal-decision-analyst`: one renewal price per unit type and expiration month, applied to every lease in the group. Keeps the Retain-vs-Replace formulas, elasticity bands and seasonal modifiers. Removes tenant tiers and per-lease renew / turn calls. `renewal-economics.md` Section 4 is now lease grouping.
- Lender skills and knowledge bases: property and loan analysis only. Guaranty form and enforceability are read from the documents; support for a guaranty is cited from the institution's own written conclusion and never computed.
- Acquisitions (version 1.8.5): `tenant-credit` is now Rent Roll Stability. It measures income stability, concentration, rollover and bad debt for the property, and no longer rates individual residents, uses credit scores or employers, or flags shared last names. Output keys changed: `portfolio_quality_score` is `income_stability_score`, `payment_risk_assessment` is `bad_debt_allowance`, `tenant_mix` is `lease_mix`. `rent-roll-analyst` now flags seller-affiliated leases from documents instead of inferring related residents from last names and employers.
- Financing, Legal and Closing; Development (version 1.8.5): removed guarantor net worth and liquidity checks and the minimum credit score line. Skills now record guaranty terms, the dollar exposure each guaranty covers and whether the lender has confirmed its own guarantor approval in writing. In `loan-doc-reviewer`, output key `guarantor_financial_requirements` is now `guarantor_covenants`.
- Capital Markets (version 1.8.5): workout and maturity material covers guaranty terms, exposure and the lender's written position. It no longer asks whether a guarantor is solvent or cooperative. Sponsor liquidity is replaced by the cash committed to the deal.
- Document checklists in `lender-outreach`, `lender-update-package-builder` and three Lender and Credit skills ask for borrowing-entity financials instead of sponsor financials. The lender's own sponsor package goes from the sponsor to the lender and is not collected or reviewed.
- Leftover wording removed: tenant screening in the Asset Management benchmarks, tenant background screening in `closing-coordinator`, tenant quality as an eviction-cost trigger in `opex-analyst`, and borrower character in `lender-criteria.md`. Acquisitions listing text now says rent roll stability instead of tenant credit.

### Removed

- `sponsor-and-guarantor-analyst` from the Lender and Credit plugin, which now ships 7 skills. The standalone file stays in `skills/lender-credit/`. Both validators list it as root-only and fail if it returns to a plugin.

## [1.8.4] - 2026-12-09

### Changed

- Asset Management plugin only (version 1.8.4; the other seven plugins are unchanged at 1.8.3). The Anthropic directory's policy check refused the plugin for scoring or flagging named people for a decision about them, which applies to the multifamily delinquency and renewal outputs. `rent-collection-delinquency-manager` and `renewal-decision-analyst` now work by unit with no resident names, mark every classification and action as a recommendation pending property manager review, leave non-renewal, notices, filings, write-offs and agency referrals as human decisions, and add a fair-housing rule (written payment-fact criteria applied alike, no protected characteristics). `renewal-economics.md` Tier D is now "Manager Review" rather than "Non-Renew / Decline", and `quarterly-asset-review-writer` reports chronic delinquency as counts and balances. Root copies and the pack mirror are identical.

## [1.8.3] - 2026-12-09

### Removed

- `.claude-plugin/icon.png` from all eight plugins. The directory's automated policy check refuses a plugin version that contains images it cannot read as code, and the listing icon is stored by the directory separately from the plugin files, so the plugins do not need their own copy.

## [1.8.2] - 2026-12-09

### Changed

- Reworded two knowledge-base table cells that the directory's static scanner read as a credential leaving the machine: "pass / adverse" in `regulatory-risk-rating-and-classification.md` (now "pass and adverse portions") and the "(<$50K)" / "(>$500K)" litigation buckets in `risk-scoring.md` (now "under" / "over"). Meaning unchanged. Applies to the root `knowledge/` copies and every pack mirror.

## [1.8.1] - 2026-12-09

### Added

- `PRIVACY.md`: the plugins collect, store and send nothing
- `privacyPolicyUrl`, `supportUrl` (GitHub Issues) and `documentationUrl` in each plugin manifest, shown as links on the directory listing

### Changed

- Each plugin README now lists three to six example prompts, at least one per included pack, and points to `templates/sample-inputs` for test data

## [1.8.0] - 2026-12-09

### Changed

- Split the single `cre-agent-skills` plugin into eight plugins under `plugins/`, because Anthropic's plugin directory accepts at most 500 KiB of text per plugin from unverified publishers and the bundle held about 2.8 MB: `aicn-cre-acquisitions`, `aicn-cre-financing-legal-closing`, `aicn-cre-asset-management`, `aicn-cre-development`, `aicn-cre-lender-credit`, `aicn-cre-retail`, `aicn-cre-office-industrial` and `aicn-cre-capital-markets`. Each has its own manifest, README, LICENSE, NOTICE and icon
- Plugin names carry the `aicn-` prefix; the directory refused `cre-agent-skills` as too close to an existing plugin name
- `.claude-plugin/marketplace.json` lists all eight plugins
- Pack READMEs no longer carry PowerShell install snippets, which the directory flagged as reading a variable from the user's machine
- Both validators and `scripts/add_attribution.py` find packs at `plugins/*/skills/*`

## [1.7.0] - 2026-12-09

### Added

- `plugins/cre-agent-skills/`, a single Claude plugin that bundles all 14 department skill packs, with its own manifest (`.claude-plugin/plugin.json`), README, LICENSE, NOTICE and icon, packaged for Anthropic's plugin directory
- `.claude-plugin/marketplace.json` at the repo root, so Claude Code can install the plugin straight from this repository: `/plugin install cre-agent-skills --marketplace ahacker-1/cre-agent-skills`

### Changed

- The department packs moved from `claude-code-plugins/` to `plugins/cre-agent-skills/skills/`. Copying a single pack into `~/.claude/skills` works as before from the new path
- Installed as a plugin, pack commands carry the plugin prefix, for example `/cre-agent-skills:cre-underwriting`
- README badge `Claude_Code_Plugins` renamed `Claude_Skill_Packs`; both validators and `scripts/add_attribution.py` follow the new layout

## [1.6.0] - 2026-09-01

### Added

- Retail Pack v1 release with 8 new U.S.-focused retail skills under `skills/retail/`
  - Retail Market and Trade Area Study
  - Retail Rent Roll and Tenant Mix Analyst
  - Retail Lease Abstract Reviewer
  - Retail Co-Tenancy and Anchor Risk Analyst
  - Retail CAM Reconciliation and Recovery Analyst
  - Retail Underwriting Model Builder
  - Retail Financing Fit
  - Retail IC Memo Writer
- 4 new retail knowledge bases under `knowledge/`
  - `retail-benchmarks.md` - retail format definitions, occupancy and leasing reference points, leasing capital, occupancy cost, recovery load, and e-commerce exposure
  - `retail-lease-structures.md` - retail lease forms, base and percentage rent, CAM / tax / insurance recovery, tenant control rights, REA / OEA and pads, assignment, estoppel, and SNDA
  - `retail-tenant-sales-and-occupancy-cost.md` - sales and occupancy-cost definitions, category frames, tenant credit tiers, distress signals, renewal and backfill economics, and STNL frameworks
  - `retail-lender-criteria.md` - retail lender lanes, core sizing tests, deterioration signals, reserves, holdbacks, and recourse posture
- 12 new companion research notes under `research/retail/` plus `research/retail/INDEX.md`
- New Claude Code plugin: `cre-retail` at `claude-code-plugins/cre-retail/`
- Lender / Credit Pack v1 release with 8 new U.S.-focused credit-side skills under `skills/lender-credit/`
  - Loan Request Screening and Sizing
  - Sponsor and Guarantor Analyst
  - Appraisal and Valuation Reviewer
  - Credit Memo Writer
  - Covenant Compliance and Watchlist Monitor
  - Annual Loan Review and Risk Rating
  - Problem Loan and Modification Analyst
  - CRE Portfolio Concentration and Stress Tester
- 4 new lender / credit knowledge bases under `knowledge/`
  - `lender-credit-policy-benchmarks.md` - CRE credit policy content, supervisory leverage ceilings and the exception basket, sizing frames by lender and property type, and pricing and reserve frames
  - `regulatory-risk-rating-and-classification.md` - supervisory classification definitions, criticized / classified / watchlist mapping, dual risk rating scales, nonaccrual, modification treatment, and rating migration reporting
  - `credit-memo-and-appraisal-review-standards.md` - credit approval memo structure, documentation and covenant checklists, policy exceptions and supervisory LTV limits, and appraisal review standards
  - `cre-concentration-and-stress-testing.md` - supervisory concentration screening criteria, book segmentation, stress-test design, and how results feed capital, ACL, and policy limits
- 12 new companion research notes under `research/lender-credit/` plus `research/lender-credit/INDEX.md`
- New Claude Code plugin: `cre-lender-credit` at `claude-code-plugins/cre-lender-credit/`
- Development and Construction Pack v1 release with 8 new U.S.-focused development skills under `skills/development/`
  - Site and Entitlement Screen
  - Development Budget and Yield on Cost Analyst
  - Construction Loan Sizing and Structure
  - Construction Draw and Cost-to-Complete Reviewer
  - GC Contract and Change Order Reviewer
  - Schedule and Delivery Risk Tracker
  - Lease-Up and Stabilization Pro Forma
  - Development IC Memo Writer
- 4 new development knowledge bases under `knowledge/`
  - `development-benchmarks.md` - development budget taxonomy, contingency and escalation, dated cost frames, yield on cost and development spread, residual land value, and schedule and lease-up durations
  - `construction-lending-criteria.md` - construction sizing tests, equity and HVCRE treatment, interest reserve and carry, guaranty posture, in-balance and draw controls, and extension / mini-perm / takeout paths
  - `construction-contracts-and-draw-controls.md` - contract families and risk allocation, money mechanics, change orders versus construction change directives, completion and retainage, draw packages, lien waivers, bonds, and insurance
  - `entitlement-and-site-risk.md` - approval pathways and their cost, exactions and impact fees, environmental site review, utilities and geotechnical obligations, and historic, design, and state environmental review
- 12 new companion research notes under `research/development/` plus `research/development/INDEX.md`
- New Claude Code plugin: `cre-development` at `claude-code-plugins/cre-development/`
- Cross-platform validation tooling: `scripts/validate_repo.py`, a Python port of `scripts/validate-repo.ps1` that checks the same invariants and runs with `python3 scripts/validate_repo.py --strict`
- Second CI job `validate-python` on `ubuntu-latest` in `.github/workflows/validate.yml`, alongside the unchanged Windows job
- New release notes:
  - `docs/releases/retail-v1.md`
  - `docs/releases/lender-credit-v1.md`
  - `docs/releases/development-v1.md`
  - `docs/releases/v1.6.0-pr-summary.md`

### Changed

- Updated README, HOW-TO-USE, SKILL-INDEX, and ROADMAP to position Retail v1, Lender / Credit v1, and Development and Construction v1 as the sixth, seventh, and eighth additive packs after Industrial v1, Brokerage Investment Sales v1, Asset Management v1, Office v1, and Capital Markets v1
- Updated README counts, badges, project structure, knowledge base table, example workflows, common workflows, and FAQ for 90 skills, 35 knowledge bases, 93 research notes, and 14 Claude Code plugins
- Updated `docs/ROADMAP.md` so the Retail / Self-Storage wave reads "Retail shipped in v1.6.0, self-storage deferred", and marked the capital-markets depth items "lender-side credit memo variants" and "construction-loan workouts" as shipped via the new packs
- Updated `.github/ISSUE_TEMPLATE/new-skill-request.yml` with Retail, Lender / Credit, and Development and Construction department options
- Updated `CONTRIBUTING.md` and `.github/PULL_REQUEST_TEMPLATE.md` so macOS / Linux contributors can run the Python validator as the equivalent of the PowerShell one

### New conventions introduced

- First release to ship three packs at once; release notes are written per pack with a single combined PR summary
- First lender-side pack in the repo. Every prior pack is borrower, owner, or seller side; Lender / Credit v1 is the credit-side mirror and states plainly that classification, nonaccrual, allowance, and regulatory reporting conclusions belong to the institution and its regulator
- Validation is now cross-platform: `scripts/validate_repo.py --strict` mirrors `scripts/validate-repo.ps1 -Strict` check for check, so contributors on macOS and Linux can run the same strict gate locally and CI runs both
- Development content covers the interval from site control to stabilization and hands off to the stabilized-operations packs rather than restating them
- Retail content separates reported tenant sales (unaudited landlord reporting) from lease-driven contract rent, and separates issuer-published occupancy cost statistics from underwritten recovery income

### Deferred to future releases

- Self-storage sector pack
- Leasing pack for landlord and tenant representation
- Equity / JV / investor relations pack for waterfalls, promotes, capital calls, and LP reporting
- Affordable and workforce housing overlays
- Hospitality pack
- Capital markets depth for agency-specific refinance overlays and note-sale bidding workflows

## [1.5.0] - 2026-06-16

### Added

- Capital Markets / Debt Maturity & Recap Pack v1 release with 8 new U.S.-focused cross-property capital markets skills under `skills/capital-markets/`
  - Debt Maturity Diagnostic
  - Refinance Proceeds Gap Analyzer
  - Extension / Workout Strategy Builder
  - Rescue Capital Comparator
  - Capital Stack Term Sheet Comparator
  - CMBS / Special Servicing Readiness Reviewer
  - Lender Update Package Builder
  - Recap IC Memo Writer
- 4 new capital markets knowledge bases under `knowledge/`
  - `capital-markets-benchmarks.md` - debt sizing, DSCR, debt yield, LTV, refinance gap, and capital-stack screening
  - `workout-and-extension-structures.md` - extensions, modifications, forbearance, A/B notes, DPOs, deeds-in-lieu, and lender give/get
  - `rescue-capital-and-pref-equity.md` - preferred equity, mezzanine, JV equity, bridge, note purchase, DPO, and rescue-capital comparison
  - `cmbs-servicing-and-default-playbook.md` - CMBS parties, transfer triggers, special-servicer package readiness, and borrower strategy
- 12 new companion research notes under `research/capital-markets/` plus `research/capital-markets/INDEX.md`
- New Claude Code plugin: `cre-capital-markets` at `claude-code-plugins/cre-capital-markets/`
- New release notes:
  - `docs/releases/capital-markets-v1.md`
  - `docs/releases/capital-markets-v1-pr-summary.md`

### Changed

- Updated README, HOW-TO-USE, SKILL-INDEX, and ROADMAP to position Capital Markets v1 as the fifth additive pack after Industrial v1, Brokerage Investment Sales v1, Asset Management v1, and Office v1
- Updated GitHub issue templates to include capital markets skills and knowledge bases

### New conventions introduced

- Cross-property packs can sit beside sector and role packs when the workflow applies across multiple property types
- Refinance and recap workflows should separate asset viability, supportable proceeds, reserve need, sponsor liquidity, lender consent, and exit feasibility
- Capital markets outputs must distinguish educational decision support from legal, tax, investment, or financing advice

### Deferred to future releases

- Retail and self-storage sector packs
- Affordable and workforce housing overlays
- Capital markets depth modules for agency-specific refinances, construction-loan workouts, lender-side credit memos, and note-sale bidding

## [1.4.0] - 2026-06-16

### Added

- Office Pack v1 release with 8 new U.S.-focused office acquisition, refinance, recapitalization, lease-up, tenant credit, TI/LC underwriting, financing-fit, and IC memo skills under `skills/office/`
  - Office Market and Flight-to-Quality Study
  - Office Rent Roll and Stacking Plan Analyst
  - Office Lease Abstract Reviewer
  - Office Rollover and Occupancy Cost Analyst
  - Office TI / LC Underwriting Model Builder
  - Office Tenant Credit and Exposure Analyst
  - Office Financing Fit
  - Office IC Memo Writer
- 4 new office knowledge bases under `knowledge/`
  - `office-benchmarks.md` - office market, quality-tier, vacancy, leasing, operating, and flight-to-quality guardrails
  - `office-lease-structures.md` - full-service, modified gross, base-year, expense-stop, NNN, BOMA, work-letter, option, and transfer-right guidance
  - `office-ti-lc-economics.md` - TI, LC, free rent, downtime, net effective rent, leasing-cost reserve, and renewal-vs-new-lease economics
  - `office-lender-criteria.md` - office lender lanes, sizing tests, reserves, recourse posture, and financing red flags
- 12 new companion research notes under `research/office/` plus `research/office/INDEX.md`
- New Claude Code plugin: `cre-office` at `claude-code-plugins/cre-office/`
- Strict repo validation tooling:
  - `scripts/validate-repo.ps1`
  - `.github/workflows/validate.yml`

### Changed

- Updated README, HOW-TO-USE, SKILL-INDEX, and ROADMAP to position Office v1 as the fourth additive pack after Industrial v1, Brokerage Investment Sales v1, and Asset Management v1
- Updated GitHub issue and PR templates so new sectors and validation are visible in contribution workflows
- Fixed legacy heading drift in document-ingestion and underwriting skill mirrors so root and plugin copies pass strict validation

### New conventions introduced

- README badges are now validated against actual repo counts for skills, knowledge bases, research notes, and Claude Code plugins
- Strict validation checks root/plugin mirror coverage, required skill headings, research indexes, and skill-backed research notes
- Office pack uses an explicit lease-driven framing: market quality, rollover, tenant credit, TI/LC drag, lender selectivity, and IC-level risk synthesis

### Deferred to future releases

- Retail and self-storage sector packs
- Affordable and workforce housing overlays

## [1.3.0] - 2026-04-24

### Added

- Asset Management Pack v1 release with 9 new U.S.-focused post-closing asset management skills under `skills/asset-management/`
  - Annual Operating Budget Builder
  - Monthly Variance Analyst
  - Rent Collection & Delinquency Manager
  - Renewal Decision Analyst
  - Lease-Up & Concessions Analyst
  - CapEx & Value-Add Execution Tracker
  - NOI Improvement Analyst
  - Hold/Sell/Refi Analyst
  - Quarterly Asset Review Writer (composite synthesizer)
- 3 new shared knowledge bases under `knowledge/`
  - `asset-management-benchmarks.md` — operational benchmarks (variance thresholds, A/R reserves, turnover costs, absorption, concession norms)
  - `renewal-economics.md` — retain-vs-replace framework plus hold/sell/refi economics
  - `asset-management-reporting-standards.md` — QAR structure, LP reporting cadence, mandatory KPI checklist
- 10 new research notes under `research/asset-management/` (1 taxonomy seed + 9 skill-backing notes + INDEX), 168+ cited sources, all meeting the >=10 total / >=6 Tier 1/2 thresholds
- 5 new input templates under `templates/sample-inputs/asset-management/`
- New Claude Code plugin: `cre-asset-management` at `claude-code-plugins/cre-asset-management/` (16 files: SKILL.md dispatcher + README + 9 mirrored skills + 5 mirrored KBs for standalone install)

### Changed

- `skills/closing/closing-coordinator.md` — added optional `stabilization_handoff` block to Output Format and downstream cross-reference to Budget Builder (+10 lines)
- `skills/brokerage/broker-opinion-of-value-builder.md` — accepts optional `disposition_handoff` from Hold/Sell/Refi Analyst (+2 lines)
- `skills/due-diligence/rent-roll-analyst.md` — added downstream cross-link (+1 line)
- `skills/due-diligence/opex-analyst.md` — added downstream cross-link (+1 line)
- `skills/underwriting/scenario-analyst.md` — added downstream cross-link (+1 line)
- `skills/underwriting/ic-memo-writer.md` — added downstream cross-link (+1 line)
- `docs/ROADMAP.md` — Wave 1 (Multifamily Depth) marked substantially complete (4 of 5 focus areas shipped); Wave 2 (Office) advanced to "next"

### New conventions introduced

Documented in `research/asset-management/_taxonomy-seed.md`:

- NOI/NCF split: AM pack computes NOI excluding Replacement Reserves; NCF = NOI − Replacement Reserves per Fannie Form 4660 convention (note: divergence from existing `underwriting-calc.md` treatment — transparent, documented)
- 12-section skill template (AM pack extension): adds `## Research Basis` and `## Structured Output` JSON block with `uncertainty_flags` and `red_flags` arrays
- Variance classification: Timing / Permanent / One-Time buckets with mechanically-applicable decision rules including mixed-variance and seasonal-weather rules
- A/R split-aging rule: apply action for oldest band with balance >= $100
- 8-section research note format with 5-column Source Table schema

### Deferred to v1.4.0+

- Affordable and workforce housing overlays (Wave 1, 5th focus area)

## [1.2.0] - 2026-04-22

### Added

- Brokerage Investment Sales v1 release with 8 new U.S.-focused seller-side brokerage skills
  - assignment intake manager
  - broker opinion of value builder
  - listing proposal builder
  - offering memorandum and teaser writer
  - buyer process and data room manager
  - call for offers and bid leveling analyst
  - deal term negotiation brief builder
  - PSA to close transaction coordinator
- 4 brokerage knowledge bases
  - brokerage investment sales process
  - broker opinion of value guidance
  - marketing confidentiality and buyer process
  - offer negotiation and closing playbook
- 12 brokerage companion research notes under `research/brokerage/`
- New Claude Code plugin: `cre-brokerage`
- New documentation:
  - `docs/releases/brokerage-v1.md`
  - `docs/releases/brokerage-v1-pr-summary.md`

### Changed

- Updated the public docs to position Brokerage Investment Sales v1 as an additive `v1.2.0` release on top of the original multifamily-first repo and the prior Industrial v1 release
- Extended usage and skill-index docs with role-based brokerage workflows
- Updated contributing guidance so role-based packs follow the same research-backed standard as sector packs

## [1.1.0] - 2026-04-22

### Added

- Industrial v1 sector expansion with 8 new U.S.-focused industrial acquisition skills
  - industrial market study
  - industrial lease roster analysis
  - industrial lease abstract review
  - industrial tenant credit analysis
  - industrial physical inspection
  - industrial underwriting model builder
  - industrial financing fit
  - industrial IC memo writer
- 3 industrial knowledge bases
  - industrial benchmarks
  - industrial lease structures
  - industrial lender criteria
- 11 industrial companion research notes under `research/industrial/`
- New Claude Code plugin: `cre-industrial`
- New documentation:
  - `docs/RESEARCH-STANDARDS.md`
  - `docs/ROADMAP.md`
  - `docs/releases/industrial-v1.md`
  - `docs/releases/industrial-v1-pr-summary.md`

### Changed

- Repositioned the repo as a broader U.S. CRE skill library spanning multifamily core, shared CRE workflows, and industrial v1
- Updated `README.md`, `docs/HOW-TO-USE.md`, and `docs/SKILL-INDEX.md` to reflect the new sector structure
- Updated `CONTRIBUTING.md` to require companion research notes for new sector content
- Added PowerShell plugin installation examples alongside existing Claude Code usage guidance
- Lightly broadened shared document-ingestion wording so intake workflows read cleanly for industrial and broader CRE use cases

## [1.0.0] - 2026-03-30

### Added

- 25 standalone CRE analysis skills extracted from [CRE Acquisition Orchestrator](https://github.com/ahacker-1/cre-acquisition-orchestrator)
  - 7 Due Diligence skills (rent roll, OpEx, market, physical, environmental, title, tenant credit)
  - 3 Underwriting skills (financial model, scenario analysis, IC memo)
  - 3 Financing skills (lender outreach, quote comparison, term sheet)
  - 6 Legal skills (PSA, title/survey, estoppels, loan docs, insurance, transfer docs)
  - 2 Closing skills (closing coordinator, funds flow)
  - 4 Document Ingestion skills (classifier, rent roll parser, financials parser, OM parser)
- 5 domain knowledge bases (underwriting calculations, risk scoring, multifamily benchmarks, lender criteria, legal checklist)
- 6 Claude Code plugins — one per department with SKILL.md entry points and bundled knowledge bases
- Sample input templates (rent roll CSV, T-12 CSV, deal summary template)
- Full documentation (README, HOW-TO-USE guide, SKILL-INDEX quick reference)
