# CRE Investor Reporting

Investor reporting and joint venture economics for Claude: waterfall and promote modeling, JV agreement economics review, LP quarterly updates, capital call and distribution notices, and investor question responses.

This plugin is part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of commercial real estate skills by The AI Consulting Network. The pack has an entry skill that reads your request and routes it to the right specialist. The specialist instructions and the reference knowledge bases they cite ship inside the pack.

## What's included

| Skill | What it covers |
|---|---|
| `cre-investor-reporting` | JV waterfalls and promotes, agreement economics, LP updates, capital call and distribution notices, investor questions |

## Install

Add it from Claude's plugin directory, or install it in Claude Code from the repository:

```
/plugin install aicn-cre-investor-reporting --marketplace ahacker-1/cre-agent-skills
```

## How to use it

Ask Claude about the deal in front of you and it picks the matching skill. Attach the documents your request names (the JV or LPA agreement, cash flow dates and amounts, financial statements, prior investor letters) or paste the numbers. Example prompts:

- "Run this waterfall with an 8% compounding pref, a 12% IRR tier at 20% promote and a residual split of 30%. Contributions and distributions are below."
- "Read this JV agreement and list every term that affects distributions, in the agreement's own words."
- "Draft the Q4 update to our investors from these statements. Every number must trace to a source I gave you."
- "Draft a capital call notice from this agreement section. Do not include any bank details."

**Scope.** The pack helps with reporting to existing investors. It does not draft offering materials or marketing, and it does not help solicit new investors. Have your securities counsel review any offering or marketing communication, and any communication that states performance, targets or projections.

**Payments.** Notices drafted with this pack never contain bank or wire details and never ask for them. Deliver payment instructions through a verified channel, and confirm any change by calling a number already on file.

**Try it with sample data.** Every prompt also works on a hypothetical deal you describe in the message, so you can test the plugin without documents. For a structured start, fill in the deal summary template in [`templates/sample-inputs`](https://github.com/ahacker-1/cre-agent-skills/tree/main/templates/sample-inputs).

## What the plugin runs

Nothing beyond Claude itself. Every file is plain markdown instructions and reference material. The plugin has no MCP servers, hooks, scripts or commands, makes no network requests, needs no API keys, and stores no data. What you share with Claude while using it stays in your Claude conversation. The repository also holds a standard-library Python waterfall calculator and its tests (`scripts/jv_waterfall.py`); the plugin does not ship it, and the modeler skill works without it.

## Disclaimer

These skills are educational and informational tools, not production software, and nothing they produce is financial, investment, legal or tax advice. Check every figure and conclusion against your own documents, and consult qualified professionals before you rely on an analysis. See the full [DISCLAIMER](https://github.com/ahacker-1/cre-agent-skills/blob/main/DISCLAIMER.md).
