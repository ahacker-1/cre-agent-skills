# CRE Leasing

Commercial leasing analysis for Claude, from the landlord side and the tenant side, across office, industrial and retail: lease LOIs, proposal and counterproposal comparison, net effective rent and occupancy cost, tenant space requirements, and leasing pipeline and renewal negotiation briefs.

This plugin is part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of commercial real estate skills by The AI Consulting Network. The entry skill reads your request and routes it to the right specialist. The specialist instructions and the reference knowledge bases they cite ship inside the pack.

## What's included

| Skill | What it covers |
|---|---|
| `cre-leasing` | Lease LOI drafting, proposal comparison, net effective rent (undiscounted and discounted), tenant space requirements and occupancy cost, pipeline and renewal negotiation briefs |

## Install

Add it from Claude's plugin directory, or install it in Claude Code from the repository:

```
/plugin install aicn-cre-leasing --marketplace ahacker-1/cre-agent-skills
```

## How to use it

Ask Claude about the lease in front of you and it picks the matching skill. Paste the proposal terms or attach the LOI or counter. Example prompts:

- "Draft an LOI for 12,000 SF of flex space and mark every open term."
- "Compare these two office proposals and tell me where the ranking changes with the discount rate."
- "What is the net effective rent of this offer from the landlord's side and the tenant's side?"
- "Prepare our brief for the renewal meeting."

In Claude Code you can also call the pack directly, as `/aicn-cre-leasing:cre-leasing`.

**Try it with sample data.** The calculator ships two worked examples. From the pack folder, run `python3 tools/leasing/lease_economics.py example counter` or `python3 tools/leasing/lease_economics.py example buildings`.

## What the plugin runs

Almost nothing beyond Claude itself. The skills and knowledge bases are plain markdown. This plugin differs from the others in the library in one way: it ships one standard-library Python script, `tools/leasing/lease_economics.py`, with its unit tests. The script makes no network requests, writes no files, needs no API keys and no third-party packages, and runs only when Claude or you run it. The plugin has no MCP servers, hooks, or commands, and stores no data. What you share with Claude while using it stays in your Claude conversation.

## Scope

- Office, industrial and retail leases, U.S. conventions. Residential leasing and tenant screening are out of scope.
- LOIs are generally meant to be non-binding except for named provisions. Whether any part is enforceable varies by state and by wording. Counsel should review every LOI. Nothing produced here is legal advice.
- Commission practice varies by market, so the pack states no commission rate. Discount rates are inputs, not defaults.

## Disclaimer

These skills are educational and informational tools, not production software, and nothing they produce is financial, investment, legal or tax advice. Check every figure and conclusion against your own documents, and consult qualified professionals before you rely on an analysis. See the full [DISCLAIMER](https://github.com/ahacker-1/cre-agent-skills/blob/main/DISCLAIMER.md).

## Source and license

Built and maintained by Avi Hacker, J.D. of [The AI Consulting Network](https://www.theaiconsultingnetwork.com). Source, standalone skill files and research notes: [github.com/ahacker-1/cre-agent-skills](https://github.com/ahacker-1/cre-agent-skills). Licensed under the Apache License 2.0; see `LICENSE` and `NOTICE` in this folder.
