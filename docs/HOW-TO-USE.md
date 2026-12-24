# How to Use CRE Agent Skills

This guide covers how to load these skill files into different AI platforms.

---

## Claude (Anthropic)

### Claude Projects (Recommended)

1. Open [claude.ai](https://claude.ai) and create a new Project
2. Click "Add knowledge" in the Project settings
3. Upload the `.md` skill file(s) you want to use
4. Optionally upload the recommended knowledge base files listed in the skill's "Related Knowledge Bases" section
5. Start a conversation in the project — Claude will automatically reference the loaded skills

**Tip:** Name your project by deal or task (e.g., "Parkview Apartments DD") and load the relevant subset of skills for that workflow.

### Claude Code (CLI)

If you're using Claude Code, you can reference skill files directly:

```bash
# Load a skill as context
claude "Using the skill in skills/due-diligence/rent-roll-analyst.md, analyze this rent roll: [data]"
```

Or add frequently-used skills to your CLAUDE.md file for automatic loading.

### Claude Code Plugins

The fastest route installs the packs as plugins, for example the office and industrial plugin:

```
/plugin install aicn-cre-office-industrial --marketplace ahacker-1/cre-agent-skills
```

The repository README lists all thirteen plugins. Installed this way, pack commands carry the plugin prefix, for example `/aicn-cre-office-industrial:cre-industrial`. To copy individual packs instead, use the examples below.

The repo still works well with individual skill files, and Claude Code now has additional packaged options on top of the original multifamily department plugins:

- original multifamily department plugins
- plus the new `/cre-industrial` plugin added in v1.1.0
- plus the new `/cre-brokerage` plugin added in v1.2.0
- plus the `/cre-asset-management` plugin added in v1.3.0
- plus the `/cre-office` plugin added in v1.4.0
- plus the `/cre-capital-markets` plugin added in v1.5.0
- plus the `/cre-retail`, `/cre-lender-credit`, and `/cre-development` plugins added in v1.6.0

PowerShell example for the new Industrial v1 plugin:

```powershell
git clone https://github.com/ahacker-1/cre-agent-skills.git
Set-Location .\cre-agent-skills

New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse .\plugins\aicn-cre-office-industrial\skills\cre-industrial "$HOME\.claude\skills\"
```

Bash example for the new Industrial v1 plugin:

```bash
git clone https://github.com/ahacker-1/cre-agent-skills.git
cd cre-agent-skills
mkdir -p ~/.claude/skills
cp -r ./plugins/aicn-cre-office-industrial/skills/cre-industrial ~/.claude/skills/
```

The original multifamily department plugins remain available exactly as before.

Brokerage v1 install example:

```powershell
git clone https://github.com/ahacker-1/cre-agent-skills.git
Set-Location .\cre-agent-skills

New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse .\plugins\aicn-cre-capital-markets\skills\cre-brokerage "$HOME\.claude\skills\"
```

Office v1 install example:

```powershell
git clone https://github.com/ahacker-1/cre-agent-skills.git
Set-Location .\cre-agent-skills

New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse .\plugins\aicn-cre-office-industrial\skills\cre-office "$HOME\.claude\skills\"
```

Capital Markets v1 install example:

```powershell
git clone https://github.com/ahacker-1/cre-agent-skills.git
Set-Location .\cre-agent-skills

New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse .\plugins\aicn-cre-capital-markets\skills\cre-capital-markets "$HOME\.claude\skills\"
```

Retail v1 install example:

```powershell
git clone https://github.com/ahacker-1/cre-agent-skills.git
Set-Location .\cre-agent-skills

New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse .\plugins\aicn-cre-retail\skills\cre-retail "$HOME\.claude\skills\"
```

Lender / Credit v1 install example:

```powershell
git clone https://github.com/ahacker-1/cre-agent-skills.git
Set-Location .\cre-agent-skills

New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse .\plugins\aicn-cre-lender-credit\skills\cre-lender-credit "$HOME\.claude\skills\"
```

Development and Construction v1 install example:

```powershell
git clone https://github.com/ahacker-1/cre-agent-skills.git
Set-Location .\cre-agent-skills

New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse .\plugins\aicn-cre-development\skills\cre-development "$HOME\.claude\skills\"
```

---

## ChatGPT (OpenAI)

### Custom GPT

1. Go to [chat.openai.com](https://chat.openai.com) → Explore GPTs → Create
2. In the "Instructions" field, paste the full content of the skill file
3. For knowledge bases, upload them as files in the GPT's "Knowledge" section
4. Save and use the GPT for that specific analysis task

### Conversation-Level

1. Start a new conversation
2. Paste the skill content as your first message: "Use the following skill instructions for our conversation: [paste skill content]"
3. Follow up with your analysis request and data

---

## Grok Build, Codex and Gemini CLI

Cursor became Grok Build on November 30, 2026.

### As Skill Packs

1. Pick a pack folder under `plugins/<plugin>/skills/` (for example, `plugins/aicn-cre-acquisitions/skills/cre-due-diligence`)
2. Copy the whole folder into your project's `.agents/skills/` (Codex, Gemini CLI, Grok Build desktop app) or `.grok/skills/` (Grok Build in the terminal)
3. The assistant can load the pack when your request matches it

Don't copy a single `.md` skill file into `.cursor/rules/`. The Grok Build desktop app ignores plain `.md` files there.

Grok Build in the terminal loads a project's skills only after you trust that folder, so say yes when it asks.

### As Context Files

1. Open or attach a single skill file
2. Reference it in your prompt: "Following the instructions in rent-roll-analyst.md, analyze this data..."

---

## Any LLM (API Usage)

Include the skill content in your system prompt:

```python
system_prompt = open("skills/due-diligence/rent-roll-analyst.md").read()

response = client.messages.create(
    model="claude-sonnet-4-20250514",
    system=system_prompt,
    messages=[
        {"role": "user", "content": "Analyze this rent roll: [data]"}
    ]
)
```

For richer analysis, concatenate the skill with its recommended knowledge bases:

```python
skill = open("skills/due-diligence/rent-roll-analyst.md").read()
knowledge = open("knowledge/multifamily-benchmarks.md").read()

system_prompt = f"{skill}\n\n---\n\nReference Knowledge:\n{knowledge}"
```

---

## Recommended Skill Combinations

Different tasks benefit from loading multiple skills together. Here are common combinations:

### Full Due Diligence Review
Load all 7 due diligence skills + Risk Scoring Framework + Multifamily Benchmarks

### Underwriting Package
- Financial Model Builder + Scenario Analyst + IC Memo Writer
- Knowledge: Underwriting Calculations + Multifamily Benchmarks

### Debt Sourcing
- Lender Outreach + Quote Comparator + Term Sheet Builder
- Knowledge: Lender Criteria + Underwriting Calculations

### Legal Review
- PSA Reviewer + Title & Survey Reviewer + Estoppel Tracker
- Knowledge: Legal Checklist

### Document Processing
- Document Classifier + Rent Roll Parser + Financials Parser + Offering Memo Parser
- These work well as a pipeline: classify first, then parse each document type

### Industrial v1 Acquisitions Core
- Industrial Market Study + Industrial Lease Roster Analyst + Industrial Lease Abstract Reviewer + Industrial Physical Inspection + Industrial Underwriting Model Builder + Industrial Financing Fit + Industrial IC Memo Writer
- Knowledge: Industrial Benchmarks + Industrial Lease Structures + Industrial Lender Criteria
- Research: use `research/industrial/` when you want the model to see the source-backed benchmark rationale behind the new industrial defaults

### Brokerage Investment Sales v1
- Assignment Intake Manager + Broker Opinion of Value Builder + Listing Proposal Builder + Offering Memorandum and Teaser Writer + Buyer Process and Data Room Manager + Call for Offers and Bid Leveling Analyst + Deal Term Negotiation Brief Builder + PSA to Close Transaction Coordinator
- Knowledge: Brokerage Investment Sales Process + Broker Opinion of Value Guidance + Marketing Confidentiality and Buyer Process + Offer Negotiation and Closing Playbook
- Research: use `research/brokerage/` when you want the model to see the source-backed brokerage process and valuation guidance behind the new pack

### Asset Management v1
- Annual Operating Budget Builder + Monthly Variance Analyst + Rent Collection & Delinquency Manager + Renewal Decision Analyst + Lease-Up & Concessions Analyst + CapEx & Value-Add Execution Tracker + NOI Improvement Analyst + Hold/Sell/Refi Analyst + Quarterly Asset Review Writer
- Knowledge: Asset Management Benchmarks + Asset Management Reporting Standards + Renewal Economics + Underwriting Calculations + Multifamily Benchmarks
- Research: use `research/asset-management/` when you want the model to see the source-backed benchmarks, variance-classification rules, A/R aging conventions, and institutional reporting standards behind the pack
- Note: this pack adopts a Fannie Form 4660 NOI / NCF split — NOI excludes Replacement Reserves; NCF = NOI − Replacement Reserves. See `research/asset-management/_taxonomy-seed.md` for full taxonomy.

### Office v1
- Office Market and Flight-to-Quality Study + Office Rent Roll and Stacking Plan Analyst + Office Lease Abstract Reviewer + Office Rollover and Occupancy Cost Analyst + Office TI / LC Underwriting Model Builder + Office Tenant Credit and Exposure Analyst + Office Financing Fit + Office IC Memo Writer
- Knowledge: Office Benchmarks + Office Lease Structures + Office TI/LC Economics + Office Lender Criteria + Underwriting Calculations + Risk Scoring Framework
- Research: use `research/office/` when you want the model to see the source-backed office market, leasing, TI/LC, and lender assumptions behind the pack
- Note: this pack is U.S.-focused and treats office as lease-driven, capital-intensive, and highly sensitive to building quality, rollover, tenant credit, and lender structure.

### Capital Markets v1
- Debt Maturity Diagnostic + Refinance Proceeds Gap Analyzer + Extension / Workout Strategy Builder + Rescue Capital Comparator + Capital Stack Term Sheet Comparator + CMBS / Special Servicing Readiness Reviewer + Lender Update Package Builder + Recap IC Memo Writer
- Knowledge: Capital Markets Benchmarks + Workout and Extension Structures + Rescue Capital and Preferred Equity + CMBS Servicing and Default Playbook + Underwriting Calculations + Risk Scoring Framework
- Research: use `research/capital-markets/` when you want the model to see the source-backed maturity, debt sizing, workout, rescue capital, and special servicing logic behind the pack
- Note: this pack is property-type-agnostic and works especially well with Office v1, Asset Management v1, Brokerage v1, and Financing skills.

### Retail v1
- Retail Market and Trade Area Study + Retail Rent Roll and Tenant Mix Analyst + Retail Lease Abstract Reviewer + Retail Co-Tenancy and Anchor Risk Analyst + Retail CAM Reconciliation and Recovery Analyst + Retail Underwriting Model Builder + Retail Financing Fit + Retail IC Memo Writer
- Knowledge: Retail Benchmarks + Retail Lease Structures + Retail Tenant Sales and Occupancy Cost + Retail Lender Criteria + Underwriting Calculations + Risk Scoring Framework
- Research: use `research/retail/` when you want the model to see the source-backed trade-area, tenant sales, co-tenancy, recovery, and lender assumptions behind the pack
- Note: this pack is U.S.-focused and treats retail as lease-driven and sales-driven - tenant sales, occupancy cost, anchor health, co-tenancy, exclusives, and CAM recovery structure control value.

### Lender / Credit v1
- Loan Request Screening and Sizing + Sponsor and Guarantor Analyst + Appraisal and Valuation Reviewer + Credit Memo Writer + Covenant Compliance and Watchlist Monitor + Annual Loan Review and Risk Rating + Problem Loan and Modification Analyst + CRE Portfolio Concentration and Stress Tester
- Knowledge: Lender Credit Policy Benchmarks + Regulatory Risk Rating and Classification + Credit Memo and Appraisal Review Standards + CRE Concentration and Stress Testing + Underwriting Calculations + Risk Scoring Framework
- Research: use `research/lender-credit/` when you want the model to see the source-backed credit policy, classification, appraisal review, and concentration guidance behind the pack
- Note: this is the only credit-side pack in the repo. Every other pack is borrower, owner, or seller side. Classification, nonaccrual, allowance, and regulatory reporting conclusions belong to your institution and its regulator.

### Development and Construction v1
- Site and Entitlement Screen + Development Budget and Yield on Cost Analyst + Construction Loan Sizing and Structure + Construction Draw and Cost-to-Complete Reviewer + GC Contract and Change Order Reviewer + Schedule and Delivery Risk Tracker + Lease-Up and Stabilization Pro Forma + Development IC Memo Writer
- Knowledge: Development Benchmarks + Construction Lending Criteria + Construction Contracts and Draw Controls + Entitlement and Site Risk + Underwriting Calculations + Risk Scoring Framework
- Research: use `research/development/` when you want the model to see the source-backed entitlement, cost, construction-lending, and draw-control basis behind the pack
- Note: this pack covers the interval from site control to stabilization. Once the asset is delivered and stabilized, hand off to the multifamily, industrial, office, retail, and asset management packs.

### Post-Acquisition Budget-to-QAR Combo
- Annual Operating Budget Builder → Monthly Variance Analyst → Quarterly Asset Review Writer
- Knowledge: Asset Management Benchmarks + Asset Management Reporting Standards
- Gets an operator from day-1 stabilization hand-off through monthly operations into a publication-ready quarterly LP memo

### Office Acquisition-to-IC Combo
- Office Market and Flight-to-Quality Study → Office Rent Roll and Stacking Plan Analyst → Office Lease Abstract Reviewer → Office TI / LC Underwriting Model Builder → Office Financing Fit → Office IC Memo Writer
- Knowledge: Office Benchmarks + Office Lease Structures + Office TI/LC Economics + Office Lender Criteria
- Gets an investor from office intake through lender-fit and committee-ready recommendation

### Maturity-to-Recap Combo
- Debt Maturity Diagnostic → Refinance Proceeds Gap Analyzer → Rescue Capital Comparator → Capital Stack Term Sheet Comparator → Lender Update Package Builder → Recap IC Memo Writer
- Knowledge: Capital Markets Benchmarks + Rescue Capital and Preferred Equity + Workout and Extension Structures
- Gets an owner from maturity risk through refinance gap, capital alternatives, lender package, and IC recommendation

### Workout / Special Servicing Combo
- Debt Maturity Diagnostic → Extension / Workout Strategy Builder → CMBS / Special Servicing Readiness Reviewer → Lender Update Package Builder
- Knowledge: Workout and Extension Structures + CMBS Servicing and Default Playbook
- Gets a borrower from maturity/default risk through lender-facing package readiness

### Quick Deal Screening
- Rent Roll Analyst + OpEx Analyst + Financial Model Builder
- Knowledge: Underwriting Calculations + Multifamily Benchmarks
- Gets you to a preliminary NOI and cap rate assessment fast

---

## Tips for Best Results

1. **Provide structured data when possible.** CSV or tabular data produces better analysis than unstructured text.

2. **Include the property address.** Many skills use web research to pull market comps, submarket data, and benchmarks. The more specific the location, the better.

3. **Load knowledge bases for deeper analysis.** Skills work on their own, but pairing them with the recommended knowledge files gives the AI access to formulas, benchmarks, and criteria it can reference during analysis.

4. **Trust the output format.** Each skill defines a structured output (JSON or Markdown). Let the AI follow that format — it makes results consistent and comparable across deals.

5. **Review the confidence scoring.** Every skill rates its own confidence (HIGH/MEDIUM/LOW) and flags data gaps. Pay attention to these — they tell you where the analysis is weakest.

6. **Iterate on data gaps.** If the skill flags missing data, provide additional information and re-run that section. The skills are designed to handle partial data gracefully.

7. **For Industrial v1, pass building specs whenever you can.** Clear height, dock count, truck court depth, trailer parking, office finish, and power materially affect the quality of the output.

8. **Treat research-backed benchmarks as directional, not universal.** The industrial research notes improve traceability, but local market conditions should still control real decisions.

9. **For Brokerage v1, separate business terms from legal terms.** The brokerage pack is designed for seller-side process control and negotiation support, not for replacing counsel.
