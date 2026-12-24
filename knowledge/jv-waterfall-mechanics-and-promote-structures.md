# JV Waterfall Mechanics and Promote Structures

Last updated: 2026-12-24

Scope: how U.S. commercial real estate joint ventures and sponsor-led equity vehicles split distributable cash between a capital partner (LP), a sponsor (GP) and, where one exists, the sponsor's own co-invest. This is an educational reference, not legal, tax, accounting or investment advice. The governing agreement decides every definition below. Rates, splits and tier counts in practice are negotiated; nothing here is a market default. For the reporting side, see [Investor Reporting Standards and Securities Guardrails](knowledge/investor-reporting-standards-and-securities-guardrails.md). For IRR and equity multiple formulas used elsewhere in the repo, see [Underwriting Calculations](knowledge/underwriting-calc.md).

---

## The Standard Order of Cash

Practitioner and law-firm descriptions agree on the sequence. Debt service, operating expenses and reserves come first. Then partner capital is returned, then a preferred return is paid, then an optional catch-up, then splits that step up at hurdles (Bradley, Oct 2023; Crowdfund Lawyer, Apr 2026). The agreement may blend or reorder these steps, so the first job is to find the exact words.

| Step | Plain meaning | What the agreement must say |
|---|---|---|
| Distributable cash | Cash the agreement allows to be distributed | Who decides reserves, what is deducted first, whether sponsor fees come off before this line |
| Return of capital | Investors get contributions back | Whether it means original contributions or the current capital balance, and whether interim distributions reduce it |
| Preferred return (pref) | Priority return on capital | Rate, simple or compounding, accrual base, start date, cumulative or not, what happens during a subscription facility |
| Catch-up | Sponsor receives extra cash after the pref until it holds its promote share of profit | Percentage of cash to sponsor in the catch-up, the profit it is measured against, gross or net of fees and reserves |
| Promote tiers | Sponsor's share rises at each hurdle | The hurdle in each tier (IRR, equity multiple or both), the split, and who the hurdle is measured on |
| Residual | Everything above the last hurdle | The final split |

---

## Term Map: Capture Every Convention Before Modeling

A waterfall modeled on assumed conventions can be off by tens of thousands of dollars on a modest deal. Fill this map from the agreement, label each row STATED, ASSUMED or MISSING, and quote the section number.

| Term | Options | Why it matters |
|---|---|---|
| Pref accrual | Simple (on unreturned capital only) or compounding | At 8% over two years on 1,000,000 the pref is 160,000 simple or 166,400 compounding annually |
| Compounding frequency | Annual, quarterly, monthly | Changes the effective rate. The reference calculator uses an effective annual rate with actual/365 days |
| Accrual start | Closing, deployment, each contribution date, date a credit line funded | Moves the whole hurdle schedule |
| Cumulative or not | Unpaid pref carries forward or lapses | Non-cumulative pref can disappear |
| Order inside the pref tier | Pref first then capital, or capital first | Affects simple-pref accrual after interim distributions. With a compounding pref the order does not change the total |
| Hurdle measure | Investor IRR, equity multiple, both, either | See the section below |
| Hurdle owner | LP only, or LP plus sponsor co-invest | Decides whether the co-invest bears promote |
| Catch-up | None, full, split, partial; profit-based or IRR-based | Changes the sponsor's share between the pref and the first split |
| Promote basis | After fees or before, net of reserves or not | Moves the profit number |
| Operating promote | Promote paid from operating cash (American) or only after all capital and pref are back (European) | Drives clawback risk |
| Scope | Deal-by-deal or whole-deal (whole-fund for a multi-asset vehicle) | Drives clawback and timing |
| Clawback | None, partial, full, with or without a cap, tax adjustment, guarantee or escrow | Real clawbacks are negotiated; see below |
| Fees outside the waterfall | Acquisition, asset management, development, construction management, disposition, leasing | Paid from cash before the waterfall, so they reduce what everyone shares |

Typical-range statements in the sources are practitioner-reported. One law-firm article cites preferred returns "in the range of six to eight percent" and says the rate rises when interest rates rise (Bradley, Oct 2023). Treat any rate as an input the user supplies, never a default.

---

## Hurdles: IRR Against Equity Multiple

An IRR hurdle rewards speed. An equity-multiple hurdle (also called an investment multiple or total value to paid-in capital multiple) rewards size and ignores time. Many agreements use one for each tier, or require both.

- **IRR hurdle.** Track an investor balance that grows at the hurdle rate (effective annual, actual days / 365, the same convention as Excel XIRR per Microsoft's documentation), is increased by each contribution and reduced by each distribution to the investor class. The hurdle is cleared when the balance reaches zero. If the investor class is over-distributed, the negative balance keeps earning the rate.
- **Equity multiple hurdle.** Cleared when cumulative investor distributions reach multiple times cumulative investor contributions.
- **Both.** Cash keeps flowing at the earlier tier's split until the larger remaining requirement is met.
- **Either.** The tier ends when the smaller remaining requirement is met.

Which one binds depends on hold length. At one year a 12% IRR hurdle needs 1.12 times capital, so a 1.5x multiple hurdle is the larger requirement. At five years 12% IRR needs about 1.76 times capital and the IRR hurdle is larger. A model that shows only IRR hides this.

**Measure the hurdle on the investor's cash flows after promote, not on the deal's cash flows.** A deal IRR of 12% does not mean the investor earned 12% once the sponsor's promote is taken out. This is the convention the reference calculator uses. It is a modeling choice that follows from defining the hurdle on what the investor receives, so confirm that the agreement defines the hurdle the same way and, if it measures on project cash flows, say so and model it separately.

---

## Catch-Up Math

After the pref tier, the sponsor receives a share `c` of each dollar (100% is a full catch-up) until its cumulative promote equals the target share `p` of cumulative profit. Profit means cumulative distributions to the investor class and the sponsor, less cumulative contributions.

With `P` of profit already distributed to investors when the catch-up starts, the catch-up tier size `X` solves `c * X = p * (P + X)`:

`X = p * P / (c - p)`, and the sponsor receives `c * X`.

The share `c` must exceed `p`. For a full catch-up (`c = 1`) with `p = 20%` and `P = 166,400`, `X = 0.2 * 166,400 / 0.8 = 41,600`, all to the sponsor. After that, a standard 80/20 split leaves the sponsor with exactly 20% of total profit. The A.CRE catch-up model uses a profit-based catch-up and handles an IRR-based catch-up in a different model, so confirm which one the agreement describes.

---

## GP Co-Invest

A sponsor that contributes capital alongside the LP normally receives its pro rata share of every distribution on that capital pari passu, and does not pay promote to itself on its own dollars. The reference calculator therefore runs the waterfall on LP capital only and pays the co-invest share straight through. An option treats the co-invest as part of the investor class (it then bears the promote, which returns to the sponsor) for agreements written that way. If the sponsor funds a different share of different contributions, the ratio is not constant and a custom model is needed.

Check by scaling: with a 10% co-invest, the LP's dollars in a deal that otherwise matches a no-co-invest case equal 90% of the no-co-invest LP total, and the sponsor takes 10% straight through plus promote on the LP's 90%.

---

## Whole-Deal Against Deal-by-Deal, and Clawback

In a multi-asset vehicle a deal-by-deal waterfall pays promote asset by asset, and a whole-fund waterfall pays promote only after all contributions and pref across assets are returned. ILPA's Principles 3.0 state that a whole-of-fund model is best practice and that where a deal-by-deal model is used, unrealized investments should be valued at the lower of cost or market, accrued carry should be held in escrow with significant reserves (the document cites 30% or more), and clawback liabilities should be disclosed and survive the fund term (ILPA Principles 3.0, 2019). Those Principles were written for private equity funds, so apply them to a two-party JV as a checklist of questions, not as law.

A simple screening measure of the cost of a deal-by-deal structure is the promote paid deal-by-deal in excess of what a pooled waterfall would pay. Worked example: asset A returns 1,500,000 on 1,000,000 after two years and pays a promote of 66,720 on an 8% pref and an 80/20 split. Asset B returns 600,000 on 1,000,000 and pays none. Pooled, 2,100,000 against 2,332,800 needed to clear the pref pays no promote. The 66,720 is the clawback exposure on a whole-fund test.

The reference calculator's single-deal clawback screen is narrower: if the investor class has not reached its pref hurdle at the as-of date, the sponsor returns the lesser of the promote it received and the shortfall. Worked example: 1,000,000 contributed, 1,200,000 distributed after one year (the pref of 1,080,000 first, then 120,000 split 80/20, so the sponsor receives 24,000), then 500,000 called a year later and 400,000 distributed the following year. The investor balance is then 28,025.60 short and the screen shows a 24,000 clawback. The agreement's own clawback clause (cap, tax treatment, timing, guarantee) controls the real number. ILPA also states that clawback amounts should generally be gross of taxes where the principles apply, and that the period should extend beyond the fund term.

---

## Fees Outside the Waterfall

Sponsor fees paid from property or JV cash before the waterfall (acquisition, asset management, development, construction management, disposition and similar) are not distributions and are not promote. They reduce distributable cash. A model must show them on a separate line, tie them to the fee schedule in the agreement, and reconcile gross cash to distributable cash to the waterfall. Practitioner commentary lists a sponsor drawing fees ahead of distributions as a warning sign when the agreement does not cap or subordinate them. State the question; do not conclude misconduct from a fee line.

---

## Worked Examples (Verified by the Repo Test Suite)

All use contributions of 1,000,000 on 2025-03-01 and a sale on 2027-03-01 (exactly 730 days, so the year count is exactly 2). Each result is a hand calculation reproduced by `tests/test_jv_waterfall.py` and by running `python3 scripts/jv_waterfall.py`. The same logic is described step by step in the modeler skill so it can be reproduced without code.

**A. Pref, two promote tiers, no catch-up.** Pref 8% compounding, tier 1 at 20% promote until the investor reaches 12% IRR, residual at 30%. Sale 2,000,000.
- Pref hurdle: 1,000,000 x 1.08^2 = 1,166,400. Tier 1 hurdle: 1,000,000 x 1.12^2 = 1,254,400.
- Band 1: 1,166,400 to the LP.
- Band 2: the LP still needs 1,254,400 - 1,166,400 = 88,000 at an 80% share, so the band holds 88,000 / 0.8 = 110,000. LP 88,000, sponsor 22,000.
- Residual: 2,000,000 - 1,276,400 = 723,600 at 30%. Sponsor 217,080, LP 506,520.
- LP total 1,760,920. Sponsor promote 239,080. Sum 2,000,000.

**B. Full catch-up.** Pref 8% compounding, full catch-up to 20%, then 80/20. Sale 1,400,000. Profit when the catch-up starts is 166,400, so the catch-up is 41,600 to the sponsor. Residual 192,000 splits 38,400 to the sponsor, 153,600 to the LP. Sponsor total 80,000 is 20% of the 400,000 profit. LP total 1,320,000.

**C. Never clears the pref.** Same pref, sale 1,100,000. The LP takes all of it. Pref shortfall 66,400. No promote and no clawback.

**D. Equity multiple tier.** Pref 8%, tier 1 at 20% promote until the investor has 1.5 times capital back (1,500,000), residual 30%. Sale 2,000,000. Band 1 is 1,166,400. Band 2 holds (1,500,000 - 1,166,400) / 0.8 = 417,000 (sponsor 83,400). Residual 416,600 (sponsor 124,980). Sponsor promote 208,380 against 239,080 with the 12% IRR hurdle in example A, because over two years the multiple hurdle is the larger requirement.

**E. Mid-hold capital call.** 1,000,000 in at the start. At one year a 200,000 call and a 100,000 distribution. Sale of 2,000,000 at two years. Pref 8%, then 80/20. Investor balance at one year: 1,080,000 + 200,000 - 100,000 = 1,180,000. At two years: 1,180,000 x 1.08 = 1,274,400. Band 1 is 1,274,400. Residual 725,600: sponsor 145,120, LP 580,480. LP total including the interim 100,000 is 1,954,880.

**F. Simple pref.** Pref 8% simple, sale 1,500,000. Pref band is 1,160,000 (not 1,166,400). Residual 340,000: sponsor 68,000, LP 272,000.

**G. Fees outside.** Gross cash 2,100,000 less a 100,000 sponsor fee leaves 2,000,000 distributable and the A results. The report shows fees on their own line.

---

## Algorithm (for Reproducing Without Code)

For each dated event in order (contributions before distributions on the same date):
1. Grow each IRR balance by (1 + rate)^(days / 365). For a simple pref, add rate x years x unreturned capital to accrued pref.
2. Add any contribution (investor-class share) to every balance and to unreturned capital.
3. Take distributable cash = gross cash - fees outside. Pay the co-invest's share straight through unless it bears promote.
4. Band 1: pay the investor class min(cash, remaining pref hurdle). Reduce every balance by the amount paid to investors.
5. Catch-up if any: size X from the formula above, pay it, split c to the sponsor and 1 - c to investors.
6. Each tier: pay min(cash, remaining hurdle / (1 - promote)). Sponsor gets promote x that amount. Reduce every balance by the investor share.
7. Residual: pay the rest at the last split.
8. Check: LP + sponsor co-invest + promote + fees = gross cash for the event.

---

## Calculator Input Fields

`python3 scripts/jv_waterfall.py deal.json` reads one JSON object; `--example` runs a built-in case.
- `pref`: `rate` (effective annual), `compounding` (true or false), `simple_pay_order` (`pref_first` or `capital_first`, simple pref only), and optionally `multiple` with `logic` (irr, multiple, both or either; `logic` is required when `multiple` is given). If `pref` or `rate` is left out the script assumes 8% compounding, so always supply the agreement's rate.
- `tiers`: ordered list of `{"promote": 0.20, "hurdle_irr": 0.12, "hurdle_multiple": 1.5, "logic": "both"}`. Use one or both hurdles; `logic` is required when both are given. The last tier is the residual: a `promote` and no hurdle.
- `catch_up`: `{"share": 1.0, "target_promote": 0.20}`. The target defaults to the first tier's promote.
- `gp_coinvest_pct` (0 to under 1) and `coinvest_bears_promote` (true or false).
- `events`: dated entries `{"date": "YYYY-MM-DD", "contribution": n, "gross_cash": n, "fees_outside": n}`. Contributions on a date are processed before distributions on that date. The LP multiple is total LP distributions over total LP contributions.

---

## Reporting Definitions That Must Agree With the Model

- **Pref hurdle balance** (capital plus accrued pref still owed to investors) is the number the model tracks. A report that separates "accrued unpaid pref" from unreturned capital needs the agreement's pay order to split it. Say which one is shown.
- **Promote paid to date** and **promote earned but held back or escrowed** are different numbers. Report both where an escrow exists.
- **LP IRR and multiple** are after promote and after fees borne by the LP. Say whether they are gross or net and which fees are in. NCREIF PREA's reporting standards require disclosing the gross or net level of any IRR shown (see the standards knowledge base).

---

## Edge Cases and When to Stop

- Agreement language that defines a tier by reference to another tier that refers back (circular), or leaves the profit base undefined. Report it as an ambiguity and model both readings.
- Preferred equity or mezzanine tranches inside the equity stack, a promote that resets on a recapitalization, or sponsor loans. These need a custom model.
- Tax allocations, target capital accounts, withholding and carried-interest holding-period rules. Out of scope; send to tax counsel and the fund accountant.
- Subscription or capital-call credit lines that fund investments before capital is called. Pref start date is a negotiated term; ILPA's Principles say the pref should run from the date capital is at risk (the facility draw). Check the agreement.
- Any case where the model result disagrees with the administrator's by more than rounding. Reconcile the term map first, then the math.

---

## Related Research

- [JV Waterfall Mechanics and Promote Structures Research](research/investor-reporting/jv-waterfall-mechanics-and-promote-structures-research.md)
