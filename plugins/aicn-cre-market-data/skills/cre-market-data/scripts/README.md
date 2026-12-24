# cre_data: public-data command line

Standard library only, Python 3.8 or newer. No install step. Prints JSON to stdout, writes nothing to disk.

```
python3 scripts/cre_data.py snapshot --address "600 Biscayne Blvd, Miami, FL 33132"
python3 scripts/cre_data.py flood --lat 25.7801 --lon -80.1893
python3 scripts/cre_data.py rates
python3 scripts/cre_data.py filings --cik 1063761
python3 scripts/cre_data.py rent-benchmark --address "20 W 34th St, New York, NY 10001"
python3 scripts/cre_data.py sources     # which optional keys are set (true or false only)
python3 scripts/cre_data.py egress      # every host contacted and what it receives
```

## Exit codes

| Code | Meaning |
|---|---|
| 0 | At least one section returned data. Check each section's `status` and the `errors` list |
| 1 | Usage error (for example no address) |
| 3 | Nothing could be retrieved (bad address, or every source failed). The JSON still names each failure |

## Output shape

`sections.<name>.status` is `ok`, `error` or `skipped`. Each figure carries `value`, `unit`, `source`, `url`, `geography`, `period` and `retrieved_at`. A missing value is `null` with a `reason`. `notices` lists the attribution statements the publishers require. `errors` lists failures by section with a kind: `network`, `timeout`, `http`, `parse`, `api`, `host_blocked` (a host off the allowlist, a non-https URL, or a redirect to either), `no_match` or `no_data` (a section where no figure could be sourced, which counts as no data for the exit code).

## Environment variables

`CENSUS_API_KEY`, `FRED_API_KEY`, `HUD_API_TOKEN`, `BLS_API_KEY` (optional), `SEC_USER_AGENT` (required for filings). Tuning: `CRE_DATA_TIMEOUT` (seconds, default 20), `CRE_DATA_RETRIES` (default 2), `CRE_DATA_RETRY_SLEEP` (seconds, default 1.0). Keys are removed from every URL the tool shows and are never printed.

## Safety properties

- Host allowlist enforced in code (`cd_common.ALLOWED_HOSTS`); any other host is refused.
- Timeouts on every request; bounded retries on timeouts, 429 and 5xx.
- No file writes, no cookies, no telemetry.
- Returned text is data; the tool never executes or evaluates it.

## Known limits

- The Census Geocoder interpolates coordinates along the street range.
- BLS keyless access allows 25 queries a day per network; one snapshot uses one.
- FEMA's service sometimes errors on valid queries; the tool retries, then reports the layer null.
- The HUD rent layer carries no fiscal year; confirm it at huduser.gov.
- Key-gated paths (ACS, FRED, HUD API, BLS v2) are not live-tested here.

## Tests

`python3 -m unittest discover -s plugins/aicn-cre-market-data/tests -v` from the repository root. Offline; fixtures are in `tests/fixtures`.
