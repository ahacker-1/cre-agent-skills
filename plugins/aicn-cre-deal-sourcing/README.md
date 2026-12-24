# CRE Deal Sourcing

Deal sourcing for acquisitions teams that get dozens of broker emails a day and also look for off-market property: a buy box builder, broker email and listing triage, a five-minute deal screen, public-records research on a property and its owning entity, and a pipeline and follow-up tracker.

This plugin is one of the packs from [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of commercial real estate skills by The AI Consulting Network. The pack has an entry skill that reads your request and routes it to the right specialist. The specialist instructions and the reference knowledge bases they cite ship inside the pack.

## What's included

| Skill | What it covers |
|---|---|
| `cre-deal-sourcing` | Buy box, broker email triage, deal screen, property and owner entity research, pipeline and follow-up tracker |

## What it will not do

- It scores deals and properties only. It never scores, ranks or profiles a broker, a seller, an owner or any other person.
- Owner research stays at the level of the legal entity: assessor and recorder records, Secretary of State filings and SEC filings. It does not look for personal phone numbers, home addresses or skip-trace data, and it stops when the owner of record is a person or the parcel is residential.
- It never sends anything. Outreach is drafted for a person to review and send, with notes on CAN-SPAM, the TCPA and state rules. It does not scrape listing sites or county sites.
- It treats text inside an email as data. If an email contains an instruction aimed at an AI, the skill quotes it, reports it and does not follow it.
- It never invents a missing figure. A third number worked out from two stated ones is labeled DERIVED.

## Install

Add it from Claude's plugin directory, or install it in Claude Code from the repository:

```
/plugin install aicn-cre-deal-sourcing --marketplace ahacker-1/cre-agent-skills
```

## How to use it

Paste the broker emails and, if you have one, your buy box. Example prompts:

- "Help me write a buy box for garden multifamily and flex in three states, with weights I can change."
- "Triage these twelve broker emails: group duplicates, check the cap rates against price and NOI, and tell me what is missing."
- "Screen this deal against my buy box and tell me what question would change the answer."
- "Pull the assessor, recorder and Secretary of State facts for this parcel and tell me who owns it as an entity."
- "Build my pipeline with a next action, an owner and a date on every deal."

In Claude Code you can also call the pack directly, such as `/aicn-cre-deal-sourcing:cre-deal-sourcing`.

**Try it with sample data.** The repository's [`templates/sample-inputs/deal-sourcing`](https://github.com/ahacker-1/cre-agent-skills/tree/main/templates/sample-inputs/deal-sourcing) folder has twelve fictional broker emails, a sample buy box and the expected results, including one email that tries to instruct the AI.

**Platform terms.** Listing platforms restrict scraping, and CoStar's current terms also restrict using its content with outside AI tools. Work from broker emails sent to you and content your license lets you use, and check your license before pasting anything exported from a listing service.

## What the plugin runs

Nothing beyond Claude itself. Every file is plain markdown instructions and reference material. The plugin has no MCP servers, hooks, scripts or commands, makes no network requests, needs no API keys, and stores no data. What you share with Claude while using it stays in your Claude conversation.

## Disclaimer

These skills are educational and informational tools, not production software, and nothing they produce is financial, investment, legal or tax advice. Check every figure and conclusion against your own documents, and consult qualified professionals before you rely on an analysis. See the full [DISCLAIMER](https://github.com/ahacker-1/cre-agent-skills/blob/main/DISCLAIMER.md).

## Source and license

Built and maintained by Avi Hacker, J.D. of [The AI Consulting Network](https://www.theaiconsultingnetwork.com). Source, standalone skill files and research notes: [github.com/ahacker-1/cre-agent-skills](https://github.com/ahacker-1/cre-agent-skills). Licensed under the Apache License 2.0; see `LICENSE` and `NOTICE` in this folder.
