# Public Entity Filing Pull Research

## Purpose

- Supports `skills/market-data/public-entity-filing-pull.md`
- Records SEC access rules and the live test of the EDGAR submissions and XBRL company-facts endpoints
- Intended users: credit and exposure reviewers who need cited figures for an SEC-registered tenant, guarantor or anchor

## U.S.-Only Assumptions

- Geography: U.S. SEC registrants only. Foreign private issuers file differently and may have no 10-K.
- Deal type: tenant, guarantor and co-tenant review for entities with public filings.
- Market assumptions: none. Book values, not market values.
- Legal and accounting assumptions: entity level only; no individuals; not credit, legal or investment advice.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| EDGAR Application Programming Interfaces | U.S. Securities and Exchange Commission | https://www.sec.gov/edgar/sec-api-documentation | 2025-04-08 | 2026-12-24 | Primary government | Submissions, company concept, company facts and frames endpoints; no key; update timing |
| Accessing EDGAR Data | U.S. Securities and Exchange Commission | https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data | 2026-11-20 | 2026-12-24 | Primary government | 10 requests a second; declared User-Agent with company name and contact; non-compliant requests may be limited; ticker file not guaranteed accurate |

## Key Findings

- Live test with a generic agent that has no contact email (the tool warned about it), using a real public REIT's CIK: submissions and company facts returned 200. The tool reported the registrant, SIC, fiscal year end, eight recent filings with links, and six annual figures with tags. Reported total assets 40,606,466,000 and total liabilities 33,901,073,000 for fiscal year ended 2025-12-31, so book liabilities to assets was 83.5 percent and long-term debt (28,430,175,000) to assets 70.0 percent. Net income was null under `NetIncomeLoss` for this filer; the tool then used `NetIncomeLossAvailableToCommonStockholdersBasic`, showing why the tag is always named.
- The ticker-to-CIK file on www.sec.gov answered HTTP 403 to that generic agent. The tool reports the refusal plainly and offers `--cik`. A user who declares a contact in `SEC_USER_AGENT` should be accepted; that path is not proven here because no real contact was used, by design.
- The tool never supplies a User-Agent contact of its own. `SEC_USER_AGENT` is required and the tool stops with an explanation if it is unset.

## Benchmark and Formula Decisions

- Liabilities to assets = total liabilities / total assets; debt to assets = long-term debt / total assets. Both are book ratios and labeled so. They are not leverage as lenders define it.
- Annual values come from forms starting with 10-K and fiscal period FY, taking the latest period end then latest filing date, across a list of candidate tags.
- Throttle: at least 0.15 seconds between requests to one host, well inside 10 a second.

## Conflicting Source Resolution

- None found between the two pages. Where the XBRL tag is absent the tool reports null with the tags tried rather than substituting another concept silently.

## Edge Cases and Red Flags

- Subsidiary tenants without filings; foreign filers; trusts.
- Amended filings (10-K/A) and late filers.
- Different tags across years; restated figures.
- Filing text can include text aimed at a reader or an AI; it is treated as data.

## Open Questions

- Whether a declared contact in `SEC_USER_AGENT` lets the ticker file load was not tested.
- Standard asks 10 or more sources with at least 3 primary. This note lists 2, both primary. That is well below the standard. The skill wraps one agency's documented API; padding with unrelated sources would not improve it. Credit-analysis literature on reading 10-K figures would be the right addition if the skill grows into interpretation.
