# CRE Hospitality

U.S. hotel analysis for Claude: STR report reading, USALI operating statements, hotel underwriting with value and debt on stated NOI definitions, franchise and management agreement review with PIP analysis, and hotel financing fit.

This plugin is one of the skill packs from [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of commercial real estate skills by The AI Consulting Network. Each skill pack has an entry skill that reads your request and routes it to the right specialist. The specialist instructions and the reference knowledge bases they cite ship inside the pack.

## What's included

| Skill | What it covers |
|---|---|
| `cre-hospitality` | Hotel market and STR report reading, USALI operating statement analysis, underwriting model, franchise and management agreements with PIP analysis, financing fit |

## Install

Add it from Claude's plugin directory, or install it in Claude Code from the repository:

```
/plugin install aicn-cre-hospitality --marketplace ahacker-1/cre-agent-skills
```

## How to use it

Ask Claude about the hotel in front of you and it picks the matching skill. Attach the documents your request names (STR report you are licensed to use, operating statements, franchise or management agreement, PIP, loan quote) or paste the numbers. Example prompts:

- "Read this benchmark report and tell me whether the RevPAR index can be underwritten."
- "Rebuild this hotel P&L in USALI order and walk it to EBITDA less replacement reserve."
- "Build a five-year model, value on forward NOI after reserve, and size debt on lender cash flow."
- "Abstract these franchise and management agreements and price the PIP."
- "Which lender lanes fit this hotel and what will they require at closing?"

In Claude Code you can also call a pack directly, such as `/aicn-cre-hospitality:cre-hospitality`.

**Try it with sample data.** Every prompt also works on a hypothetical hotel you describe in the message, so you can test the plugin without documents. The underwriting skill includes a fully worked synthetic example.

**Data note.** STR / CoStar benchmark report data is licensed. Use only reports you are entitled to use. The examples in this plugin are synthetic.

## What the plugin runs

Nothing beyond Claude itself. Every file is plain markdown instructions and reference material. The plugin has no MCP servers, hooks, scripts or commands, makes no network requests, needs no API keys, and stores no data. What you share with Claude while using it stays in your Claude conversation.

## Scope

U.S. hotels owned by investors or owner-operators. Short-term rentals and casinos are out of scope. Skills work at the hotel, agreement, and deal level; they do not evaluate any person's credit, net worth, or eligibility, and decisions stay with a human.

## Disclaimer

These skills are educational and informational tools, not production software, and nothing they produce is financial, investment, legal or tax advice. Check every figure and conclusion against your own documents, and consult qualified professionals before you rely on an analysis. See the full [DISCLAIMER](https://github.com/ahacker-1/cre-agent-skills/blob/main/DISCLAIMER.md).

## Source and license

Built and maintained by Avi Hacker, J.D. of [The AI Consulting Network](https://www.theaiconsultingnetwork.com). Source, standalone skill files and research notes: [github.com/ahacker-1/cre-agent-skills](https://github.com/ahacker-1/cre-agent-skills). Licensed under the Apache License 2.0; see `LICENSE` and `NOTICE` in this folder.
