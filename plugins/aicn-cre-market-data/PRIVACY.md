# Privacy Statement: CRE Market Data plugin (aicn-cre-market-data)

Effective date: 2026-12-24 (proposed; takes effect when the plugin is published)

This statement covers only the `aicn-cre-market-data` plugin. The other plugins in CRE Agent Skills make no network requests; see the repository's [PRIVACY.md](https://github.com/ahacker-1/cre-agent-skills/blob/main/PRIVACY.md).

## What this plugin does with data

When you ask a question that needs live public data, the plugin's Python script runs on your own computer and sends requests to the U.S. government and Federal Reserve websites listed below, plus Esri's ArcGIS Online service, which hosts HUD's public rent layer. The plugin's authors run no server and receive nothing. We do not collect, store, sell or share your data, and the script writes nothing to disk.

## What is sent, and to whom

| Host (operator) | What it receives | When |
|---|---|---|
| geocoding.geo.census.gov (U.S. Census Bureau) | The street address or coordinates you give | Any location-based command |
| hazards.fema.gov (FEMA) | Latitude and longitude of the property point | Flood screen and snapshot |
| services.arcgis.com (Esri's ArcGIS Online, which hosts HUD's public rent layer) | Latitude and longitude of the property point | Rent benchmark and snapshot |
| api.bls.gov (U.S. Bureau of Labor Statistics) | County labor series IDs and a CPI series ID derived from the county code | Snapshot |
| www2.census.gov (U.S. Census Bureau) | A request for a public county permit file | Snapshot |
| api.census.gov (U.S. Census Bureau) | State, county and tract codes, and your Census key if you set one | ACS, only if you set a key |
| www.huduser.gov (HUD) | County codes and your HUD token if you set one | HUD API, only if you set a token |
| home.treasury.gov (U.S. Treasury) | A request for the public yield curve feed | Rates |
| markets.newyorkfed.org (Federal Reserve Bank of New York) | A request for published SOFR data | Rates |
| api.stlouisfed.org (Federal Reserve Bank of St. Louis) | Series IDs and your FRED key if you set one | FRED, only if you set a key |
| data.sec.gov and www.sec.gov (SEC) | A company CIK or ticker, and the User-Agent text you set | Filings |

Each operator may log requests under its own privacy and security policies. Like any web request, yours carries your network address to that operator. The plugin does not send your name or account details. If you choose to put an email address in `SEC_USER_AGENT`, it is sent to the SEC because the SEC requires it.

Run `python3 scripts/cre_data.py egress` in the pack folder to print this table from the code.

## What the plugin does not do

- No analytics, no telemetry, no tracking, no accounts.
- No keys stored. Keys are read from environment variables you set, are removed from any URL the plugin shows, and are never printed.
- No data written to disk, no cookies, and no hosts beyond the allowlist above (the code refuses any other host, any non-https address, and any redirect to either).

## Your conversation

What you and Claude type, and anything the script returns, is part of your Claude conversation and is handled under the terms and privacy policy of the Claude product you use, not by this plugin. Avoid putting data into a request that you would not want a government website to receive, such as a private owner's name in an address field.

## Changes

If the list of hosts or what is sent changes, this file and the plugin version change together. Contact: github.com/ahacker-1/cre-agent-skills/issues.
