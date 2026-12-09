# CRE Development and Construction

Ground-up and heavy redevelopment analysis for Claude: site and entitlement screening, budgets and yield on cost, construction loan sizing, draw and cost-to-complete review, GC contracts and change orders, schedule risk, lease-up pro formas and development IC memos.

This plugin is one of eight from [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of commercial real estate skills by The AI Consulting Network. Each skill pack below has an entry skill that reads your request and routes it to the right specialist. The specialist instructions and the reference knowledge bases they cite ship inside the pack.

## What's included

| Skill | What it covers |
|---|---|
| `cre-development` | Site and entitlements, budget and yield on cost, construction loans, draws, GC contracts, schedule risk, lease-up |

## Install

Add it from Claude's plugin directory, or install it in Claude Code from the repository:

```
/plugin install aicn-cre-development --marketplace ahacker-1/cre-agent-skills
```

## How to use it

Ask Claude about the deal in front of you and it picks the matching skill. Attach the documents your request names (rent roll, T-12, lease, loan quote) or paste the numbers. Example prompts:

- "Screen this site for zoning fit and entitlement risk."
- "Test this development budget with untrended and trended yield on cost."
- "Size a construction loan for this ground-up project."
- "Review this month's draw package and the cost to complete."

In Claude Code you can also call a pack directly, such as `/aicn-cre-development:cre-development`.

**Try it with sample data.** Every prompt also works on a hypothetical deal you describe in the message, so you can test the plugin without documents. For a structured start, fill in the deal summary template in [`templates/sample-inputs`](https://github.com/ahacker-1/cre-agent-skills/tree/main/templates/sample-inputs).

## What the plugin runs

Nothing beyond Claude itself. Every file is plain markdown instructions and reference material. The plugin has no MCP servers, hooks, scripts or commands, makes no network requests, needs no API keys, and stores no data. What you share with Claude while using it stays in your Claude conversation.

## Disclaimer

These skills are educational and informational tools, not production software, and nothing they produce is financial, investment, legal or tax advice. Check every figure and conclusion against your own documents, and consult qualified professionals before you rely on an analysis. See the full [DISCLAIMER](https://github.com/ahacker-1/cre-agent-skills/blob/main/DISCLAIMER.md).

## Source and license

Built and maintained by Avi Hacker, J.D. of [The AI Consulting Network](https://www.theaiconsultingnetwork.com). Source, standalone skill files and research notes: [github.com/ahacker-1/cre-agent-skills](https://github.com/ahacker-1/cre-agent-skills). Licensed under the Apache License 2.0; see `LICENSE` and `NOTICE` in this folder.
