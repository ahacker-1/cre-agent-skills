# CRE Acquisitions: Due Diligence and Underwriting

Multifamily acquisition analysis for Claude: rent roll, operating expense, market, physical, environmental, title and rent roll stability due diligence, 5-year pro forma underwriting with 27-scenario stress tests, IC memos, and parsing of rent rolls, T-12s and offering memorandums.

This plugin is one of eight from [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of commercial real estate skills by The AI Consulting Network. Each skill pack below has an entry skill that reads your request and routes it to the right specialist. The specialist instructions and the reference knowledge bases they cite ship inside the pack.

## What's included

| Skill | What it covers |
|---|---|
| `cre-due-diligence` | Rent roll, operating expenses, market, physical, environmental, title, rent roll stability |
| `cre-underwriting` | 5-year pro forma, 27-scenario sensitivity, investment committee memo |
| `cre-document-ingestion` | Document classification and rent roll, financial statement and OM parsing |

## Install

Add it from Claude's plugin directory, or install it in Claude Code from the repository:

```
/plugin install aicn-cre-acquisitions --marketplace ahacker-1/cre-agent-skills
```

## How to use it

Ask Claude about the deal in front of you and it picks the matching skill. Attach the documents your request names (rent roll, T-12, lease, loan quote) or paste the numbers. Example prompts:

- "Analyze the attached rent roll for a 200-unit Class B multifamily property in Austin, TX: occupancy, loss-to-lease and lease expirations."
- "Benchmark these T-12 operating expenses against Class B multifamily."
- "Build a 5-year pro forma for this deal and run the scenario stress tests."
- "Write an investment committee memo summarizing this deal."
- "Parse this T-12 into structured income and expense lines."

In Claude Code you can also call a pack directly, such as `/aicn-cre-acquisitions:cre-due-diligence`.

**Try it with sample data.** To test it without a live deal, attach the sample rent roll (`rent-roll-sample.csv`) and sample T-12 (`t12-financials-sample.csv`) from [`templates/sample-inputs`](https://github.com/ahacker-1/cre-agent-skills/tree/main/templates/sample-inputs) to the prompts above.

## What the plugin runs

Nothing beyond Claude itself. Every file is plain markdown instructions and reference material. The plugin has no MCP servers, hooks, scripts or commands, makes no network requests, needs no API keys, and stores no data. What you share with Claude while using it stays in your Claude conversation.

## Disclaimer

These skills are educational and informational tools, not production software, and nothing they produce is financial, investment, legal or tax advice. Check every figure and conclusion against your own documents, and consult qualified professionals before you rely on an analysis. See the full [DISCLAIMER](https://github.com/ahacker-1/cre-agent-skills/blob/main/DISCLAIMER.md).

## Source and license

Built and maintained by Avi Hacker, J.D. of [The AI Consulting Network](https://www.theaiconsultingnetwork.com). Source, standalone skill files and research notes: [github.com/ahacker-1/cre-agent-skills](https://github.com/ahacker-1/cre-agent-skills). Licensed under the Apache License 2.0; see `LICENSE` and `NOTICE` in this folder.
