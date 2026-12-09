# CRE Agent Skills

Commercial real estate analysis skills for Claude. The plugin bundles 14 department skill packs that cover a deal from first look to closing, plus the work that follows it: asset management, refinancing, lending and sector-specific underwriting.

Each pack has one entry skill that reads your request and routes it to the right specialist. The specialist instructions and the reference knowledge bases they cite (benchmarks, lease structures, lender criteria, checklists) ship inside the pack.

## What's included

| Skill | What it covers |
|---|---|
| `cre-due-diligence` | Rent roll, operating expenses, market, physical, environmental, title, tenant credit |
| `cre-underwriting` | 5-year pro forma, 27-scenario sensitivity, investment committee memo |
| `cre-financing` | Lender outreach, quote comparison, term sheet review |
| `cre-legal` | PSA, title and survey, estoppels, loan documents, insurance, transfer documents |
| `cre-closing` | Closing coordination and funds flow |
| `cre-document-ingestion` | Document classification and rent roll, financial statement and OM parsing |
| `cre-asset-management` | Budgets, variance, collections, renewals, lease-up, capex, NOI improvement, hold/sell/refi, quarterly reviews |
| `cre-brokerage` | Investment sales from assignment intake and BOV through bid leveling and PSA-to-close |
| `cre-capital-markets` | Debt maturities, refinance gaps, extensions and workouts, rescue capital, CMBS special servicing |
| `cre-lender-credit` | Loan screening and sizing, sponsors, appraisal review, credit memos, covenants, risk ratings, problem loans |
| `cre-industrial` | Industrial market, leases, tenant credit, underwriting, financing fit, IC memo |
| `cre-office` | Office market, stacking plans, rollover, TI/LC underwriting, financing fit, IC memo |
| `cre-retail` | Trade area, tenant sales and occupancy cost, co-tenancy, CAM, underwriting, IC memo |
| `cre-development` | Site and entitlements, budget and yield on cost, construction loans, draws, GC contracts, lease-up |

## Install

Add it from the plugin directory in Claude, or install it in Claude Code from this repository:

```
/plugin install cre-agent-skills --marketplace ahacker-1/cre-agent-skills
```

## How to use it

Ask Claude about the deal in front of you, for example "underwrite this 120-unit multifamily acquisition" or "abstract this office lease", and Claude picks the matching skill. In Claude Code you can also call a pack directly, such as `/cre-agent-skills:cre-underwriting`.

## What the plugin runs

Nothing beyond Claude itself. Every file is plain markdown instructions and reference material. The plugin has no MCP servers, hooks, scripts or commands, makes no network requests, needs no API keys, and stores no data. What you share with Claude while using it stays in your Claude conversation.

## Disclaimer

These skills are educational and informational tools, not production software, and nothing they produce is financial, investment, legal or tax advice. Check every figure and conclusion against your own documents, and consult qualified professionals before you rely on an analysis. See the full [DISCLAIMER](https://github.com/ahacker-1/cre-agent-skills/blob/main/DISCLAIMER.md).

## Source and license

Built and maintained by Avi Hacker, J.D. of [The AI Consulting Network](https://www.theaiconsultingnetwork.com). Source, standalone skill files and research notes: [github.com/ahacker-1/cre-agent-skills](https://github.com/ahacker-1/cre-agent-skills). Licensed under the Apache License 2.0; see `LICENSE` and `NOTICE` in this folder.
