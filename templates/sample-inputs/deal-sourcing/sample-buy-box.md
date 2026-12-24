# Sample Buy Box (Fictional)

FICTIONAL SAMPLE for testing the Deal Sourcing skills. This is not investment advice or a real buyer's criteria. It follows the output format of [Buy Box Builder](../../../skills/deal-sourcing/buy-box-builder.md). Edit any value or weight and re-run the screen.

Buyer label: Sample Buyer (fictional)
Version: 1, dated 2026-12-21
Owner of this document: the acquisitions lead (a person decides; this file does not)

## Hard filters (pass or fail)

| # | Filter | Rule | Applies to |
|---|---|---|---|
| H1 | Property type | Multifamily garden or low-rise, or light industrial / flex | All |
| H2 | State | OH, IN or KY | All |
| H3 | Price | $4,000,000 to $20,000,000 | All |
| H4 | Size | Multifamily 50 to 250 units; industrial / flex 40,000 to 200,000 SF | By type |

A hard filter whose input is missing is UNKNOWN, never pass and never fail.

## Weighted criteria (weights are editable and sum to 100)

| # | Criterion | Weight | Score 100 when | Score 50 when | Score 0 otherwise |
|---|---|---:|---|---|---|
| C1 | Going-in cap rate, in-place NOI over price | 30 | 6.25% or higher | 5.50% to 6.249% | below 5.50% |
| C2 | Price per unit (multifamily) or per SF (industrial / flex) | 20 | MF $110,000 or less; industrial $85 or less | MF $110,001 to $140,000; industrial $85.01 to $110 | above the 50 band |
| C3 | Vintage (year built) | 10 | MF 1990 or later; industrial 1995 or later | MF 1980 to 1989; industrial 1985 to 1994 | older |
| C4 | In-place occupancy | 15 | 93% or higher | 88% to 92.99% | below 88% |
| C5 | Submarket priority (user list) | 15 | Tier 1: Harlow Springs, Dunmore Ridge | Tier 2: Tallow Bend, Brindle Falls, Marlowe Falls | not on the list |
| C6 | Price band | 10 | $6,000,000 to $15,000,000 | $4,000,000 to $5,999,999 or $15,000,001 to $20,000,000 | outside |

## Thresholds (editable)

| Setting | Value |
|---|---|
| Minimum coverage (share of total weight that is known) | 70% |
| ADVANCE TO UNDERWRITING REVIEW at or above | 65 |
| WATCH at or above | 45 |
| Cap-rate reconciliation tolerance | 0.10 percentage points, or the rounding half-unit of the stated cap if larger |
| Duplicate price window (probable match, no address) | 5% |
| Duplicate size window (probable match, no address) | 3% of units or SF |

## Notes

- Score only properties. Never record a score for a broker, a firm or an owner.
- Unknown criteria are left out of the score and lower coverage; they are never scored as zero.
