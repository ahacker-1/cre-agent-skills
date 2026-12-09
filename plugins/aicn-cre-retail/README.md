# CRE Retail

Retail real estate analysis for Claude: trade area studies, rent roll and tenant mix, lease abstracts, co-tenancy and anchor risk, CAM reconciliation, lease-by-lease underwriting, financing fit and retail IC memos.

This plugin is one of eight from [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of commercial real estate skills by The AI Consulting Network. Each skill pack below has an entry skill that reads your request and routes it to the right specialist. The specialist instructions and the reference knowledge bases they cite ship inside the pack.

## What's included

| Skill | What it covers |
|---|---|
| `cre-retail` | Trade area, tenant sales and occupancy cost, co-tenancy, CAM, underwriting, financing fit, IC memo |

## Install

Add it from Claude's plugin directory, or install it in Claude Code from the repository:

```
/plugin install aicn-cre-retail --marketplace ahacker-1/cre-agent-skills
```

## How to use it

Ask Claude about the deal in front of you, for example "assess co-tenancy and anchor risk at this shopping center", and Claude picks the matching skill. In Claude Code you can also call a pack directly, such as `/aicn-cre-retail:cre-retail`.

## What the plugin runs

Nothing beyond Claude itself. Every file is plain markdown instructions and reference material. The plugin has no MCP servers, hooks, scripts or commands, makes no network requests, needs no API keys, and stores no data. What you share with Claude while using it stays in your Claude conversation.

## Disclaimer

These skills are educational and informational tools, not production software, and nothing they produce is financial, investment, legal or tax advice. Check every figure and conclusion against your own documents, and consult qualified professionals before you rely on an analysis. See the full [DISCLAIMER](https://github.com/ahacker-1/cre-agent-skills/blob/main/DISCLAIMER.md).

## Source and license

Built and maintained by Avi Hacker, J.D. of [The AI Consulting Network](https://www.theaiconsultingnetwork.com). Source, standalone skill files and research notes: [github.com/ahacker-1/cre-agent-skills](https://github.com/ahacker-1/cre-agent-skills). Licensed under the Apache License 2.0; see `LICENSE` and `NOTICE` in this folder.
