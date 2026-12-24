---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Hotel Franchise and Management Agreement Reviewer

Abstract a hotel's franchise (license) agreement, management agreement, and property improvement plan (PIP), price their economic drag, and rank the terms that change value, financing, or exit.

---

## When to Use This Skill

Use this skill when acquiring, refinancing, or selling a branded or managed U.S. hotel and the user has the franchise agreement or franchise disclosure document extracts, the management agreement, the PIP, and any key money, comfort letter, or subordination, non-disturbance, and attornment agreement (SNDA). It also applies to a change of brand, a change of manager, or a lender's review of the agreements before closing.

This skill spots issues and quantifies economics. It does not give legal advice and does not tell anyone to sign. Hotel agreements are state-law and brand specific, and the actual documents control. Counsel reviews every agreement before signing. Operating statement normalization is [Hotel Operating Statement Analyst](skills/hospitality/hotel-operating-statement-analyst.md). The model is [Hotel Underwriting Model Builder](skills/hospitality/hotel-underwriting-model-builder.md). Lender conditions are [Hotel Financing Fit](skills/hospitality/hotel-financing-fit.md). General lease review lives in `skills/legal/`; this skill covers hotel franchise, management, and PIP documents only.

---

## What You'll Need to Provide

- The franchise or license agreement (or the brand's franchise disclosure document extracts) with all exhibits, including the PIP, fee schedule, and any addenda
- The management agreement, with exhibits, operating budget process, and owner approval rights
- Any key money agreement, operating profit guarantee, fee ramp or fee waiver letter
- The PIP: scope, deadlines, cost estimate, and any brand-approved deviations
- SNDA, comfort letter, or manager recognition agreement drafts or forms
- The hotel's TTM rooms revenue and total revenue, keys, and current fee payments
- The planned hold or sale timeline and any lender conditions
- The USALI edition each agreement references, if stated

---

## Mission

Produce an agreement abstract and an economic and risk read that tells a human:

1. What the agreements require, charge, and restrict
2. What those terms cost per year and per key, now and after any ramp
3. What happens on a sale, a refinance, a default, and a foreclosure
4. Which terms a lender will look for
5. What the PIP costs, when, and what it must earn to pay back
6. Which issues to resolve before price, which to negotiate, and which to note

---

## Strategy

### Step 1: Abstract the franchise agreement

Capture, with section references:

- Brand, chain scale, licensor, licensee, hotel, and keys covered
- Initial term and renewal rights. Franchise terms commonly run 10 to 30 years and the term length is often not negotiable (Goodwin, 2018; Apple Hospitality FY2025 10-K); Carlton Fields (2020) puts a standard term at 20 to 25 years
- Fees: application fee, royalty (percent of rooms revenue), F&B fee if any, marketing and reservation fees, loyalty program fees, technology and other system fees, and any minimum or cap. Published ranges: license 3% to 6% of room sales, F&B 2% to 5%, marketing 1% to 3% (Goodwin, 2018); Host reports license fees generally 5% of room revenue and generally 2% of F&B (FY2025 10-K)
- Fee ramps for new, converted, or renovated hotels, which are commonly phased out over 2 to 4 years (Goodwin, 2018)
- Brand standards, standards updates, and renovation cycles. Soft goods commonly renew in about 5 to 6 years and case goods in about 10 to 12 years in one law firm summary (Carlton Fields, 2020); the brand's own standards control
- PIP: scope, deadlines, who approves changes, remedies for delay, and any right to have the PIP waived or deferred
- Termination rights (franchisor and franchisee), cure periods, and liquidated damages. Liquidated damages are usually based on a multiple (for example 2 to 5 years) of trailing 12-month fees (Goodwin, 2018)
- Transfer and change of control: consent, transfer fee, new agreement on sale, brand right of first refusal or first offer
- Area protection or encroachment rights, loyalty program terms, and operating covenants
- Reserve or FF&E requirements the franchisor sets
- Guaranty requirements as written in the agreement. Carlton Fields (2020) says major brands commonly require a personal guaranty. Record the scope, trigger, and release terms as document terms. This skill does not assess any person's finances
- Key money: amount, amortization over the term, repayment on early termination, and whether a successor can assume it (Goodwin, 2018)

### Step 2: Abstract the management agreement

- Manager, owner, hotel, term, renewal options and who holds them (DLA Piper: branded initial terms 20 to 30 years, renewals extending total term 20 to 50 years more; non-branded 10 to 20 years)
- Base fee percent and basis (total revenue or gross revenues); published ranges: generally 2% to 3% for brand-managed hotels (Host FY2025 10-K); DLA Piper: 2% to 3% for non-branded third-party management and 2.5% to 4% for branded
- Incentive fee: basis (GOP, adjusted GOP, or net operating income), percentage, and the owner's priority return definition; typically a share of operating profit after the owner's priority return (Host, 10% to 20%)
- Reimbursable expenses, centralized services, and chargebacks; mandatory brand and operator charges collected in USALI 12th edition Schedule 16
- Reserve: contribution percentage, who controls the account, and the approval process for spending
- Budget and approval rights: operating budget, capital budget, major contracts, and leases
- Performance test: the metric (GOP versus budget, RevPAR index versus comp set, or both), the percentage (typically 80% to 95% in DLA Piper's summary), the commencement year (most often year 4 in the HVS 2020 excerpt, with tests usually starting 3 to 4 years after opening), the test period, cure rights, and excusable events (HVS: force majeure, renovation, owner default, closure of a comp set hotel)
- Termination: for cause, performance, sale, and foreclosure; termination on sale is non-standard, normally negotiated, and carries a termination fee based on lost management fees for the remaining term (DLA Piper)
- Operator rights of first refusal or first offer on a sale where the owner has a termination-on-sale right (DLA Piper)
- Choice of law: DLA Piper notes that Maryland statute requires adherence to management agreement terms and most hotel companies require Maryland law
- USALI edition language: "then-current edition" versus a named edition affects how GOP, fees, and tests are computed because many contractual definitions originate in USALI (HFTP presentation, 2024)

### Step 3: Price the fee drag

Compute annually, for the TTM and for the underwriting year:

- Franchise fees = royalty x rooms revenue + F&B fee x F&B revenue + marketing, reservation, and loyalty fees
- Management fee = base percent x revenue + incentive fee in dollars
- Total as a percent of total revenue and per key, before and after any ramp
- Net after fees, as GOP minus management fee and the cost of reserve required by each agreement

Compare to the published context in `knowledge/hotel-operating-metrics-and-usali.md`. Do not call a fee "high" or "low" without naming the comparison set and date.

Illustration with the synthetic hotel from the underwriting skill: TTM rooms revenue $6,229,874, brand charges 8% of rooms revenue = $498,390 a year. A liquidated damages multiple of 2 to 5 years of fees would be $996,780 to $2,491,950. The real number depends on the agreement's formula.

### Step 4: Sale, refinance, and foreclosure map

Walk each event and state the documented outcome or "silent":

| Event | Franchise agreement | Management agreement |
|---|---|---|
| Sale of the hotel (asset sale) | Usually terminates or requires consent; buyer typically signs a new franchise agreement and may face a new PIP (Goodwin 2018; Seyfarth, May 2025 slides); seller's liquidated damages are often waived when the buyer signs a new one | Transfers only if the buyer meets the transferee criteria; termination on sale is a negotiated right with a fee |
| Sale of ownership interests (change of control) | Check consent and fee provisions; some agreements allow the brand to change terms on a sale (Dentons, March 2025, general not U.S.-specific) | Same |
| Refinance | Lender may require comfort letter or consent to the mortgage | SNDA or manager recognition agreement; lender liability limits and cure rights (Sidley, May 2025) |
| Lender foreclosure | Franchise agreement may terminate; lender needs a replacement path | Whether the manager's non-disturbance survives foreclosure; branded managers usually negotiate non-disturbance and third-party managers more often face termination rights (myLawCLE program description for a 2025 Sidley and Holland & Knight SNDA course) |
| Owner default | Brand cure periods and remedies | Manager rights to suspend or terminate |

### Step 5: PIP analysis

For each PIP item or the PIP as a whole:

- **Cost.** Total cost, cost per key, and per renovated room. The PIP is a scope document without cost estimates (Akerman); obtain a contractor estimate. A dated example: S&P's 2024 Atrium presale cites planned brand-mandated PIPs of $126.1 million, or $34,466 per renovated room, on 14 of 24 hotels, with $40.0 million reserved at closing. It is one portfolio, not a benchmark.
- **Timing.** Deadlines, rooms out of service, and the seasons affected. Displacement revenue = rooms out x days x occupancy x ADR.
- **Funding.** Source: owner equity, loan holdback or upfront reserve, key money, or a brand contribution.
- **Return test.** Required incremental NOI after reserve = PIP cost x target unlevered yield. Required incremental rooms revenue = required NOI / contribution of an incremental rooms revenue dollar to NOI after fees and reserve. Illustration with the worked example's ratios (rooms department margin 74%, less 8% brand fees, 3% management fee, 4% reserve, 4.5% sales and marketing leaves a 54.5% contribution): a $6,000 per key PIP on 150 keys ($900,000) at a 9.0% target yield needs $81,000 of incremental NOI, or $148,624 of incremental rooms revenue, which is 2.25% of Year 1 rooms revenue, or about $2.71 of RevPAR. Compare the needed lift to what the comp set index history says is plausible. Do not assume lift without a funded plan.
- **Brand negotiation.** Items that might be deferred, phased, exempted, or satisfied by recent renovation (Goodwin, 2018; Dentons, March 2025 says PIPs can be negotiated).
- **Lender view.** Fitch does not typically give full credit for pro forma income predicated on PIPs; lenders hold PIP reserves or deduct unreserved PIP from value (S&P Atrium).

### Step 6: Rank issues

| Rank | Meaning |
|---|---|
| Resolve before price | The term changes value or can block closing (open PIP not in the price, sale requires brand consent not yet obtained, expiring franchise inside the loan term, no performance test with an underperforming manager) |
| Negotiate | The term has a market alternative (fee ramp, PIP phasing, termination on sale, performance test thresholds, owner approval rights) |
| Note | Standard in published sources and low cost |

Write each issue with section reference, what it does, dollar effect, and who must act.

### Step 7: Lender conditions list

List what a lender is likely to ask for and whether the documents provide it: franchise comfort letter, manager SNDA, assignment of agreements, performance test, term beyond loan maturity, cure rights for the lender, reserve control, and the PIP reserve. The Sidley article (2025) says the importance of a tightly negotiated SNDA has increased with more hotel loans reaching maturity without a refinance path.

### Step 8: Questions for counsel

End with a list of specific questions for the owner's counsel and, if a lender is involved, for lender's counsel. The list does not draft contract language and does not predict a negotiation outcome.

---

## Output Format

```
HOTEL AGREEMENT REVIEW - [Hotel], [City, State]
Documents reviewed: [list with dates] | Not reviewed: [list] | Not legal advice; counsel reviews before signing.

1. FRANCHISE ABSTRACT (table, section references)
2. MANAGEMENT ABSTRACT (table, section references)
3. ECONOMICS
Annual fee drag in dollars, % of revenue and per key; ramp schedule; incentive fee case; reserve; liquidated damages exposure formula and illustration.
4. EVENT MAP: sale, refinance, foreclosure, default
5. PIP ANALYSIS
Scope, cost, per key, timing, displacement, funding, return test, items to negotiate.
6. ISSUE RANKING
Resolve before price / Negotiate / Note, each with section, effect, action owner.
7. LENDER CONDITIONS CHECKLIST
8. QUESTIONS FOR COUNSEL
9. OPEN ITEMS AND CONFIDENCE
```

---

## Quality Checks

1. Every abstracted term has a document and section reference, or "not found".
2. Fees are recomputed from TTM revenue, not taken from the seller's summary.
3. Percentages are tied to the right base (rooms revenue, total revenue, or gross operating profit).
4. The PIP total, per-key cost, and displacement are shown separately.
5. Termination on sale and foreclosure are covered even when the agreement is silent; "silent" is stated.
6. Published ranges are used only as context, with source and date. Negotiated outcomes are never promised.
7. USALI edition language is checked in fee and test definitions.
8. The output flags documents not reviewed and treats missing exhibits as open items.
9. No legal conclusion is stated as settled. Items needing a lawyer are labeled.
10. No individual person is evaluated. Guarantor and sponsor terms, where mentioned, are read as document terms only.

---

## When Data is Missing

- **Only a brand FDD summary.** State that the actual agreement and PIP control. Do not conclude about transfer, termination, or liquidated damages.
- **No PIP.** Treat the hotel's PIP exposure as unscoped. Show a per-key sensitivity and block any brand-standard revenue assumption.
- **Management agreement missing.** Do not assume termination rights. Mark the lender SNDA path as unknown.
- **Edition language unknown.** Flag it for counsel and compute fees on the latest edition only as a placeholder.
- **Redacted fees.** Compute the range from published context and label it "not from the agreement".

---

## Confidence Scoring

- **High:** Full agreements and exhibits reviewed, PIP scoped with a contractor estimate, fee payments reconcile to the books.
- **Medium:** Agreements reviewed without the PIP estimate, or one agreement missing exhibits.
- **Low:** Summaries only, or a document set that does not tie to fees actually paid.

---

## Red Flags & Dealbreakers

- A franchise agreement that expires inside the loan term or the hold period
- An open PIP at closing that is not in the price or the sources and uses
- No termination right on sale or foreclosure, and no performance test, with a manager the owner may need to replace
- Liquidated damages or termination fees larger than the equity at stake, without a buyer-assumption path
- A management fee reset on sale, or an incentive fee base that is hard to verify
- Unsettled consent: the brand's approval of the buyer has not been requested and the closing date depends on it
- A fee ramp that ends inside the underwriting year with no step-up in the model
- Key money repayable on sale with no assumption right
- Agreements that refer to a USALI edition that changes the base of a fee or test with no clarification

---

## Related Knowledge Bases

- `knowledge/hotel-operating-metrics-and-usali.md`: published fee, reserve, and term ranges; USALI edition changes
- `knowledge/hotel-lender-criteria.md`: reserves, PIP treatment, SNDA, ground lease conditions

---

## Research Basis

Franchise terms and PIP mechanics: Goodwin (2018-02-28), Carlton Fields (2020), Akerman, Seyfarth (2025-05-08), Dentons (2025-03-25 and 2025-03-07). Management agreement terms and performance tests: DLA Piper Hotel Management Handbook, U.S. (2021), HVS Guide to Hotel Management Contracts excerpt (2020). Fee ranges from public filings: Host and Apple Hospitality FY2025 10-Ks. SNDA: Sidley (2025-05-01). USALI language: HFTP (2024). Full source table: `research/hospitality/hotel-franchise-and-management-agreement-reviewer-research.md`.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
