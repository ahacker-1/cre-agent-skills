# Privacy

This policy covers the CRE Agent Skills plugins for Claude (`aicn-cre-acquisitions`, `aicn-cre-financing-legal-closing`, `aicn-cre-asset-management`, `aicn-cre-development`, `aicn-cre-lender-credit`, `aicn-cre-retail`, `aicn-cre-office-industrial`, `aicn-cre-capital-markets`, `aicn-cre-investor-reporting`, `aicn-cre-leasing`, `aicn-cre-deal-sourcing`, `aicn-cre-hospitality` and `aicn-cre-market-data`) and the standalone skill files in this repository. The `aicn-cre-market-data` plugin works differently from the rest and has its own statement, summarized below and set out in full in [plugins/aicn-cre-market-data/PRIVACY.md](plugins/aicn-cre-market-data/PRIVACY.md).

## What the plugins collect

Nothing. Every plugin except `aicn-cre-market-data` is plain markdown: instructions for Claude and reference material such as benchmarks, lease structures and checklists. These plugins have no MCP servers, hooks or commands, make no network requests, need no API keys or accounts, and store no data. One of them, `aicn-cre-leasing`, also includes a small offline Python calculator that runs only when you or Claude run it, makes no network requests and writes no files.

## Where your data goes

Documents and deal details you share while using a skill go to Claude, and are handled under your own agreement with Anthropic. Neither the plugins nor The AI Consulting Network receive, see or keep any of it.

## The Market Data plugin

`aicn-cre-market-data` includes a Python script that runs on your own computer when you ask for live public data. It sends requests to a fixed list of websites: the U.S. Census Bureau, the Bureau of Labor Statistics, FEMA, HUD, the Treasury, the New York Fed, the St. Louis Fed (only if you set a FRED key), the SEC, and a HUD data layer hosted on Esri's ArcGIS Online. The street address you give goes to the Census Geocoder; later lookups send coordinates, county or tract codes, or fixed series names, not the address. It may use free keys you set in environment variables, and never prints or stores them. It writes nothing to disk, has no analytics, and sends nothing to The AI Consulting Network. Each of those sites may log requests under its own policies. This plugin is distributed through this repository's GitHub marketplace only.

## Changes

If a future version of a plugin ever reads, stores or sends data, this policy and the plugin's README will say so before that version is published. The Market Data plugin's statement changes together with its list of hosts.

## Contact

Questions about this policy: open an issue at [github.com/ahacker-1/cre-agent-skills/issues](https://github.com/ahacker-1/cre-agent-skills/issues).
