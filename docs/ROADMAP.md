# Roadmap

This roadmap reflects the intended direction of `cre-agent-skills` as a broader U.S. commercial real estate skills library.

## Current State

- Multifamily acquisitions toolkit
- Shared CRE legal, closing, and document-ingestion tools
- Research-backed Industrial v1 expansion
- Seller-side Brokerage Investment Sales v1 pack
- Post-acquisition Asset Management v1 pack
- Research-backed Office v1 expansion
- Cross-property Capital Markets v1 pack for maturities, refinance gaps, workouts, rescue capital, and recap decisions
- Research-backed Retail v1 expansion for trade area, tenant mix, co-tenancy, CAM recovery, underwriting, and financing fit
- Lender / Credit v1 pack - the first credit-side pack, covering screening and sizing, sponsor and appraisal review, credit memos, covenant and watchlist monitoring, annual review and risk rating, problem loans, and portfolio stress testing
- Development and Construction v1 pack for site and entitlement screening, budgets and yield on cost, construction loan sizing, draw and cost-to-complete review, GC contracts, schedule risk, lease-up pro formas, and development IC memos
- Investor Reporting v1 pack for JV waterfalls and promote structures, JV agreement economics, LP quarterly updates, capital call and distribution notices, and investor question responses (v1.9.0, unreleased)
- Leasing v1 pack for landlord and tenant representation: LOIs, proposal comparison, net effective rent, tenant space requirements, and pipeline and renewal briefs (v1.9.0, unreleased)
- Deal Sourcing v1 pack for buy boxes, broker email triage, deal screening, entity-level public-records research, and a sourcing pipeline (v1.9.0, unreleased)
- Hospitality v1 pack for STR reports, USALI statements, hotel underwriting on NOI after reserve, franchise and management agreements with PIP analysis, and hotel financing fit (v1.9.0, unreleased)
- Optional Market Data v1 pack (live public data), GitHub marketplace only (v1.9.0, unreleased)

## Next Planned Waves

### 1. Multifamily Depth

Status: Substantially complete (4 of 5 focus areas shipped in v1.3.0)

Focus areas:

- Asset management workflows — ✅ Shipped in v1.3.0 (Asset Management pack)
- Lease-up and concessions analysis — ✅ Shipped in v1.3.0 (Asset Management pack)
- Value-add execution tracking — ✅ Shipped in v1.3.0 (Asset Management pack)
- Renewal, collections, and delinquency review — ✅ Shipped in v1.3.0 (Asset Management pack)
- Affordable and workforce housing overlays - Deferred to a future release

### 2. Office

Status: Shipped in v1.4.0

Focus areas:

- Office lease abstraction - shipped
- TI/LC heavy underwriting - shipped
- Occupancy-cost and rollover analysis - shipped
- Flight-to-quality and submarket competition review - shipped
- Lender-fit guidance for office in a selective capital environment - shipped

### 3. Retail / Self-Storage

Status: Retail shipped in v1.6.0, self-storage deferred

Focus areas:

- Retail center leasing and tenant-mix risk - shipped in v1.6.0 (Retail pack)
- Co-tenancy, exclusives, and anchor analysis - shipped in v1.6.0 (Retail pack)
- Retail trade area, tenant sales, occupancy cost, and CAM recovery - shipped in v1.6.0 (Retail pack)
- Retail underwriting and lender criteria - shipped in v1.6.0 (Retail pack)
- Self-storage operating metrics and revenue management - deferred to a future release
- Self-storage underwriting and lender criteria - deferred to a future release

### 4. Capital Markets Depth

Status: Initial pack shipped in v1.5.0

Focus areas:

- Debt maturity diagnostics - shipped
- Refinance proceeds gap analysis - shipped
- Extension and workout strategy - shipped
- Rescue capital and preferred equity comparison - shipped
- CMBS special servicing readiness - shipped
- Lender-side credit memo variants - shipped in v1.6.0 (Lender / Credit pack)
- Construction-loan workouts - shipped in v1.6.0 via the Development and Construction pack (draw and cost-to-complete review, schedule and delivery risk) and the Lender / Credit pack (problem loan and modification analysis)
- Future depth: agency-specific refinance overlays and note-sale bidding workflows

### 5. Lender / Credit

Status: Shipped in v1.6.0

Focus areas:

- Loan request screening and sizing - shipped
- Sponsor and guarantor analysis, including global cash flow and global DSCR - shipped
- Appraisal and valuation review - shipped
- Credit approval memoranda - shipped
- Covenant compliance, watchlist, annual review, and risk rating - shipped
- Problem loans, modifications, and portfolio concentration and stress testing - shipped

### 6. Development and Construction

Status: Shipped in v1.6.0

Focus areas:

- Site and entitlement screening - shipped
- Development budget and yield on cost - shipped
- Construction loan sizing and structure - shipped
- Draw, cost-to-complete, and GC contract and change order review - shipped
- Schedule and delivery risk - shipped
- Lease-up and stabilization pro forma and development IC memos - shipped

### 7. Affordable / Workforce Housing Overlays

Status: Future wave

Focus areas:

- Rent restriction, AMI, and compliance review
- Subsidy, HAP, and regulatory agreement analysis
- Affordable refinancing and agency-lender fit
- Workforce housing operating and political-risk overlays

## Next Candidate Packs

In rough priority order after v1.6.0:

1. **Self-Storage** - operating metrics, revenue management, ECRI, and self-storage lender criteria
2. **Affordable / Workforce Housing** - rent restriction, AMI, subsidy, HAP, and agency-lender fit overlays

Shipped in v1.9.0 (unreleased) from the earlier candidate list: Leasing, Equity / JV / Investor Reporting, and Hospitality.

Follow-ups, not built:

- Investor Reporting: JV partner reporting dashboards and fund-level (multi-asset) LP reporting. Equity raise materials are deliberately not built because they need counsel-reviewed templates
- Leasing: gross-up and expense-cap modeling in the calculator, percentage rent for retail, state lease-clause libraries, and primary case law on LOI enforceability
- Hospitality: a hotel IC memo writer, a hotel development and PIP renovation budget skill, hotel valuation by DCF and rooms revenue multiplier, and a hotel ground lease reviewer
- Deal Sourcing: a link to the Market Data pack, and more states and counties in the public-records map
- Market Data: live tests of the keyed paths (Census ACS, FRED, HUD USER API, BLS v2), a documented Term SOFR source, a market-rent source beyond HUD and ACS, and state and local permit portals

## Guiding Principles

- Stay markdown-first
- Keep sector-specific research visible
- Preserve stable existing paths when possible
- Prefer reusable knowledge bases over duplicative prompt logic
