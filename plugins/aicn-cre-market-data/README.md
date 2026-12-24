# CRE Market Data (live public data)

An optional pack for [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills) that pulls free public U.S. data for a property's location, so market studies start from dated, cited figures instead of web searches. The other plugins in the library are plain markdown with no code and no network access. This one is different, and this page says how.

**Distribution: GitHub only, for now.** This plugin is for the CRE Agent Skills GitHub marketplace. It is not built for, or submitted to, Anthropic's plugin directory. Anthropic's Software Directory Policy (October 27, 2026), section 3.F, says developers must verify that they own or control any API endpoint their software connects to, and lets plugins connect to Connectors approved in the directory. This pack connects directly to federal websites it does not own and that are not directory Connectors, so it does not obviously meet that rule. It also falls under section 3.A, which requires a privacy policy for software that connects to a remote service. All network code lives inside this plugin, so no other plugin in the library inherits it.

## What's included

| Skill | What it does |
|---|---|
| `market-data-snapshot` | Census geography, county labor force and CPI, county residential permits, HUD fair market rents, and ACS demographics with a free key |
| `flood-and-hazard-screen` | FEMA flood zone, panel, effective date and base flood elevation at a point |
| `rates-and-debt-cost-snapshot` | Treasury par yield curve, SOFR, optional FRED series, and transparent debt-cost arithmetic |
| `public-entity-filing-pull` | SEC filings and reported annual figures for public companies and REITs, entity level only |
| `area-rent-and-income-benchmark` | HUD and Census area rent and income benchmarks, never any person's eligibility |

Each skill has a no-code route: the official page to open and what to paste back. That route works in ChatGPT and any chat tool with no code execution.

## Install

In Claude Code, from the library's GitHub marketplace:

```
/plugin install aicn-cre-market-data --marketplace ahacker-1/cre-agent-skills
```

Python 3.8 or newer is the only requirement. There is nothing to `pip install`.

## What the plugin runs

One script, `skills/cre-market-data/scripts/cre_data.py`, standard library only. It runs only when you ask a question that needs it. It prints JSON to your terminal and writes nothing to disk.

- It can contact only these hosts: `geocoding.geo.census.gov`, `api.census.gov`, `www2.census.gov`, `api.bls.gov`, `hazards.fema.gov`, `services.arcgis.com` (Esri's ArcGIS Online, hosting HUD's public rent layer), `www.huduser.gov`, `home.treasury.gov`, `markets.newyorkfed.org`, `api.stlouisfed.org`, `data.sec.gov` and `www.sec.gov`. Any other host is refused in code.
- It sends what each lookup needs. The street address goes to the Census Geocoder, which is a federal service. After that, flood and rent lookups send only the latitude and longitude, and the other sources get state, county or tract codes, or fixed series names, never your address. Run `python3 scripts/cre_data.py egress` for the exact table.
- Every request has a timeout and a small retry limit, and every figure carries its source, URL, geography, period and retrieval time. A figure the source did not publish is `null` with a reason. It is never zero and never estimated.
- Text returned by a website is treated as data. If any of it reads like an instruction, the skills tell Claude not to follow it.

See [PRIVACY.md](PRIVACY.md) for the privacy statement.

## Keys

Most of it needs no key. Four sources need or use one. Keys are read from environment variables, never printed, never stored, and the plugin never asks you to type one into chat.

| Variable | Needed for | How to get it |
|---|---|---|
| `CENSUS_API_KEY` | ACS demographics and rents (the Census Data API now requires a key) | Free, request at api.census.gov/data/key_signup.html |
| `FRED_API_KEY` | FRED series | Free, create a FRED account at fred.stlouisfed.org and request an API key |
| `HUD_API_TOKEN` | HUD USER API (income limits, county FMR) | Free account at huduser.gov, see the FMR API page |
| `BLS_API_KEY` | Higher BLS limits (optional) | Free registration at bls.gov/developers |
| `SEC_USER_AGENT` | SEC EDGAR (required for the filings skill) | Your own organization name and contact email, as the SEC requires. The plugin never fills in a contact for you |

The key-gated paths (ACS, FRED, HUD API, BLS v2) are **not live-tested** in this repository, because no keys were registered. They are tested offline against saved fixtures, and the ACS fixture is synthetic. See `tests/`.

## Tested

- Live, 2026-12-24, keyless: Census Geocoder, Census permit files, BLS v1, FEMA NFHL, HUD rent layer, Treasury, New York Fed, SEC data endpoints, against two addresses in different states, a bad address, and a simulated outage.
- Offline: 37 unit tests, `python3 -m unittest discover -s plugins/aicn-cre-market-data/tests`.

## Limits worth knowing

- Results are public data at county, tract or point level. They are not a market verdict, a flood determination, an appraisal or advice. County figures are not submarket figures.
- Government services have no uptime promise. The tool reports which section failed and keeps the rest.
- The HUD rent layer does not say which fiscal year it holds. On 2026-12-24 its values matched HUD's FY2026 tables, while FY2027 tables were already published, so confirm the year at huduser.gov before using a rent.
- The plugin evaluates properties, places and entities. It never scores, ranks or flags a person or household.

## Disclaimer

These skills are educational and informational tools, not production software, and nothing they produce is financial, investment, legal, tax or flood-insurance advice. Check every figure against the publisher and consult qualified professionals before you rely on an analysis. See the full [DISCLAIMER](https://github.com/ahacker-1/cre-agent-skills/blob/main/DISCLAIMER.md).

## Source and license

Built and maintained by Avi Hacker, J.D. of [The AI Consulting Network](https://www.theaiconsultingnetwork.com). Source, standalone skill files and research notes: [github.com/ahacker-1/cre-agent-skills](https://github.com/ahacker-1/cre-agent-skills). Licensed under the Apache License 2.0; see `LICENSE` and `NOTICE` in this folder.
