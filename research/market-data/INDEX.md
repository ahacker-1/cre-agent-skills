# Market Data Research Index

This folder supports the optional Market Data pack. The pack pulls free public U.S. data for a property's location through a small standard-library Python tool, and ships no-code fallbacks for users without code execution. The rest of the library stays plain markdown with no keys and no network access.

## Skill Research Notes

- [Market Data Snapshot Research](market-data-snapshot-research.md)
- [Flood and Hazard Screen Research](flood-and-hazard-screen-research.md)
- [Rates and Debt Cost Snapshot Research](rates-and-debt-cost-snapshot-research.md)
- [Public Entity Filing Pull Research](public-entity-filing-pull-research.md)
- [Area Rent and Income Benchmark Research](area-rent-and-income-benchmark-research.md)

## Knowledge Base Research Notes

- [Public Data Source Register Research](public-data-source-register-research.md)
- [Public Data Interpretation Guide Research](public-data-interpretation-guide-research.md)

## Shared Source Themes

- Three of the sources the brief named need a key: the Census Data API (ACS), FRED and the HUD USER API. Verified 2026-12-24: the Census Data API now redirects keyless requests to a missing-key page. These paths are optional, read the key from an environment variable, and are not live-tested.
- Keyless and live-tested 2026-12-24: Census Geocoder, Census Building Permits Survey county files, BLS v1 API, FEMA NFHL, HUD's public fair market rent layer, Treasury par yield curve, New York Fed SOFR and SEC EDGAR data endpoints (with a generic agent).
- Required notices differ by publisher (Census, BLS, New York Fed, FRED). The tool prints each in its output and the Source Register lists them.
- Source traps found in live use: FEMA's service answers valid queries with errors at times; Treasury omits tags for missing values; BLS months can be missing; the HUD layer carries no fiscal year; the SEC ticker file refuses agents with no declared contact.

## Evidence Standard

- The standard asks 10 or more cited sources and at least 3 primary per note. Notes that fall short say so in their Open Questions and were not padded: Flood and Hazard Screen (4 sources), Rates (8), Public Entity Filing Pull (2) and Area Rent and Income Benchmark (8). All sources in every note are primary government or central bank publications.

## Distribution Note

- This pack makes direct HTTPS calls to federal and Federal Reserve hosts the library's maintainers do not control. It is built for the library's own GitHub marketplace. See the plugin README for why it is not submitted to Anthropic's plugin directory.
