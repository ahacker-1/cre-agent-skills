# CRE Asset Management

Post-acquisition multifamily asset management for Claude: annual budgets, monthly variance, collections and delinquency, renewals, lease-up, capex and value-add tracking, NOI improvement, hold/sell/refi analysis and quarterly asset review memos.

This plugin is one of eight from [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of commercial real estate skills by The AI Consulting Network. Each skill pack below has an entry skill that reads your request and routes it to the right specialist. The specialist instructions and the reference knowledge bases they cite ship inside the pack.

## What's included

| Skill | What it covers |
|---|---|
| `cre-asset-management` | Budgets, variance, collections, renewals, lease-up, capex, NOI improvement, hold/sell/refi, quarterly reviews |

## Install

Add it from Claude's plugin directory, or install it in Claude Code from the repository:

```
/plugin install aicn-cre-asset-management --marketplace ahacker-1/cre-agent-skills
```

## How to use it

Ask Claude about the deal in front of you and it picks the matching skill. Attach the documents your request names (rent roll, T-12, lease, loan quote) or paste the numbers. Example prompts:

- "Build next year's operating budget from this T-12 and rent roll."
- "Review this month's budget-vs-actual and classify each variance as timing, permanent or one-time."
- "Size the bad-debt reserve from this A/R aging report and list which units need collection follow-up."
- "Compare hold, refinance and sale for this asset, with IRR and equity multiple for each path."
- "Write the quarterly asset review for our LPs."

In Claude Code you can also call a pack directly, such as `/aicn-cre-asset-management:cre-asset-management`.

**Try it with sample data.** To test it without a live asset, attach the sample T-12 (`t12-financials-sample.csv`) from [`templates/sample-inputs`](https://github.com/ahacker-1/cre-agent-skills/tree/main/templates/sample-inputs), or fill in one of the asset management templates in its `asset-management` folder (T-12 actuals, budget vs actual, capex tracker, rent roll with A/R aging).

## What the plugin runs

Nothing beyond Claude itself. Every file is plain markdown instructions and reference material. The plugin has no MCP servers, hooks, scripts or commands, makes no network requests, needs no API keys, and stores no data. What you share with Claude while using it stays in your Claude conversation.

## Disclaimer

These skills are educational and informational tools, not production software, and nothing they produce is financial, investment, legal or tax advice. Check every figure and conclusion against your own documents, and consult qualified professionals before you rely on an analysis. See the full [DISCLAIMER](https://github.com/ahacker-1/cre-agent-skills/blob/main/DISCLAIMER.md).

## Source and license

Built and maintained by Avi Hacker, J.D. of [The AI Consulting Network](https://www.theaiconsultingnetwork.com). Source, standalone skill files and research notes: [github.com/ahacker-1/cre-agent-skills](https://github.com/ahacker-1/cre-agent-skills). Licensed under the Apache License 2.0; see `LICENSE` and `NOTICE` in this folder.
