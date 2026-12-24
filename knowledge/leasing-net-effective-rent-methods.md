# Leasing Net Effective Rent Methods

Last updated: 2026-12-24

Scope: U.S. office, industrial, and retail lease proposals, seen from the landlord side and the tenant side. This is an educational reference for comparing lease economics, not legal, tax, accounting, investment, or brokerage advice. Residential leasing is out of scope. The companion calculator is `tools/leasing/lease_economics.py` (standard library only).

> **What this is / How to use it.** The definitions, formulas, conventions, and traps behind "net effective rent" (NER) and effective occupancy cost. Load it before comparing two proposals, before quoting an NER, and before choosing between a straight-line and a discounted figure. It does not give a market rent, a discount rate, or a commission rate: those are inputs the user supplies and labels.

---

## Current Context

Dated observations. Re-verify before use, and treat none of them as a default for a specific deal.

- BOMA's standards page, read 2026-12-24, lists ANSI/BOMA Z65.1-2024 for office, Z65.2-2025 for industrial, Z65.3-2024 for gross areas, Z65.5-2025 for retail, and Z65.6-2026 for mixed-use. Cite the full number and year in a lease or a model, not "the latest BOMA".
- CBRE Econometric Advisors' effective rent series uses a net present value approach with a discount rate tied to the long-run NCREIF office return, and counts free rent, tenant improvements, and escalations. Their 2024-03-08 article put national office effective rent about 40% below asking and about 33% below their modeled taking rent. Those are CBRE's own figures from their own series, not a rule of thumb for a deal.
- Mohr Partners (2026-10-19) wrote that about three months of free rent on 5 to 7 year industrial deals was increasingly achievable. Oxford Partners' Houston industrial report (Q3 2026 edition) reported, from its verified comps of 2025 deals, new-lease averages of 2.4 months free and $3.95 per SF of TI against 1.0 month and $2.28 per SF for renewals. The Oxford numbers are one metro and one year of deals.
- OMB Memorandum M-26-09 (2026-03-06) lists nominal Treasury discount rates for 2026 from 3.4% (3-year) to 4.1% (30-year). They exist for federal cost-effectiveness analysis and are a risk-free reference, not a landlord's or tenant's required return.

---

## Core Definitions

| Term | Meaning in this pack | Notes |
|---|---|---|
| Asking rent | Starting base rent the landlord advertises | Usually before any concession |
| Taking rent | Starting base rent in a signed or negotiated deal | Whether concessions are inside it varies by source; ask |
| Effective rent | Rent after concessions | CREDA's glossary gives two meanings: rent after concessions, and a discounted, normalized rent. Always say which |
| Net effective rent, straight-line | Total rent paid, less landlord costs (free rent, TI, commissions, other), divided by lease months, stated per RSF per year | Undiscounted average. What most broker comparisons mean |
| Net effective rent, discounted | The level rent per RSF per year whose present value over the same months equals the present value of the net cash flows | Needs a discount rate. Penalizes up-front costs and rewards back-loaded rent |
| Effective occupancy cost (tenant) | Base rent plus operating expense payments plus the tenant's own fit-out and move costs not covered by the landlord, per RSF or per usable SF | The tenant-side mirror of NER |
| GAAP straight-line rent | An accounting convention under ASC 842 for recognizing lease income evenly | **Not the same as straight-line NER.** PwC's leases guide (July 2026) says an operating lease results in lease income recognized on a straight-line basis. That is an accounting treatment, not a concession analysis |
| Load factor | Rentable area divided by usable area (CREDA glossary) | Office quoted this way; see the BOMA section |

Two uses of "straight-line" travel in the same meeting. Say "undiscounted average NER" when you mean the broker comparison, and reserve "GAAP straight-line" for the accounting entry.

---

## Formulas and Conventions

All conventions below match the calculator. State them with any number you quote.

### Monthly model

- Month m of the lease is paid at the start of the month, at time m-1 months.
- TI, commissions, and other up-front items are paid at month 0 unless the proposal says otherwise.
- An effective annual discount rate r is converted to a monthly rate i = (1 + r)^(1/12) - 1.
- The discounted figure is the level annuity-due rent with the same present value over the same months: monthly level rent = PV of net flows / a, where a = (1 - (1 + i)^-n) / i x (1 + i) for n months. Multiply by 12 and divide by RSF to get dollars per RSF per year.

### Landlord view

NER (landlord) = base rent received + expense recoveries - the building's operating expenses for the space - TI - commissions - other landlord costs, divided by months, per RSF per year. Working the operating expense line through is what normalizes gross, base-year, and NNN deals onto one basis. The calculator also reports a "headline NER" that ignores operating expenses, because that is what many broker comparisons quote.

### Tenant view

Effective occupancy cost = base rent paid + operating expense payments (nothing under a gross deal until a pass-through applies, the increase over base under a base-year deal, everything under NNN) + any landlord-funded TI repaid with interest + the tenant's own fit-out cost beyond the allowance + moving and other up-front cost. TI the landlord pays reduces the tenant's out-of-pocket only if a fit-out cost is entered: with no fit-out cost the TI value disappears from the tenant view, and the calculator says so.

### Free rent: inside or outside the term

| Position | What it means | Effect |
|---|---|---|
| Inside | The free months are the first months of a lease whose length is the stated term | Fewer paying months |
| Outside | The free months come first and the stated term follows, so the lease runs from possession for free months plus term | Same paying months, longer lease |

A check with the calculator on one case: 10,000 RSF, 120 months, $40 flat rent, six free months, no TI or commission, 8% landlord rate. Inside gives straight-line NER $38.00 and discounted $37.19. Outside gives $38.10 and $37.28, because all 120 term months pay rent and the average runs over 126 months, against 114 paying months over 120 months when the free rent is inside. The quote "six months free" does not say which one is meant, so ask. Also state the scope: free rent usually abates base rent only, and whether it also abates operating expense payments is negotiated.

### Escalation anchor

Say whether annual steps run from possession or from rent commencement. A 3% step anchored to possession arrives sooner than one anchored to rent commencement when free rent is outside the term.

### Expense structures

| Structure | Landlord's operating cost position | Normalization step |
|---|---|---|
| Gross | Landlord pays operating costs inside the rent | Subtract the full operating expense per RSF from rent to compare with NNN |
| Base year or expense stop | Landlord pays operating costs up to the base; tenant pays increases | Subtract the base-year expense from rent; model tenant payments on growth above it |
| NNN | Tenant pays its share of operating costs | Landlord net equals rent, apart from vacancy and non-recoverable items |

Gross-up clauses change the base-year result. A Lowndes article (2023-08-09) explains that a gross-up adjusts variable operating expenses to a stated occupancy level, often described as 95 to 100%, and not fixed expenses; confirm the percentage in the lease. The calculator does not model gross-up. Neither does it model expense caps, audits, percentage rent, or renewal options.

### Load factor and area

BOMA's office standard (Z65.1-2024) offers two methods: a floor-by-floor approach and a single building-wide load factor, and the owner picks one per building. The descriptions of what changed in the 2024 edition are from Stevenson Systems, a software vendor whose staff took part in the standard; BOMA's page does not list them. Use these only as pointers and read the standard.

The practical rule: two buildings that quote the same dollars per RSF can cost a tenant different amounts per usable SF, because a higher load factor means more RSF paid for each usable SF the tenant can occupy. The calculator takes usable area and load factor and reports tenant cost per usable SF. Landlord rankings are only computed when the proposals cover the same RSF, since landlord NER per RSF across different spaces is not a like-for-like contest.

---

## Worked Examples (calculator output, run 2026-12-24)

### Example 1: higher rent with heavy concessions against lower rent with light concessions

One 10,000 RSF space, 120 months, NNN, 3% annual escalations, 5% of aggregate base rent as commission, tenant fit-out $95 per RSF. All figures are dollars per RSF per year, 8% for both parties (an illustration, not a recommendation).

| Proposal | Terms | Landlord straight-line | Landlord discounted | Tenant straight-line | Tenant discounted |
|---|---|---|---|---|---|
| A | $46 rent, 10 months free, $85 TI | 37.96 | 30.90 | 49.90 | 47.86 |
| B | $39 rent, 3 months free, $40 TI | 37.55 | 33.69 | 49.23 | 50.36 |

Straight-line favors A for the landlord, discounted favors B. For the tenant it reverses: B is cheaper undiscounted, A is cheaper discounted. A front-loads costs (ten free months, $85 TI) that a discounted view weighs more heavily. The landlord's crossover sits near a 1.1% rate: at 0% and 1% A leads, from 2% up B leads. In this example the answer depends on the discount rate, so show the user a sensitivity table, not one number.

### Example 2: base-year tower against NNN building

Usable 10,000 SF each, 120 months, 3% escalations, operating expenses $15 growing 3%, tenant fit-out $95, other up-front $12, commissions 5%.

| Proposal | Terms | Tenant cost per usable SF, straight-line | Tenant cost per usable SF, discounted | Landlord headline NER | Landlord NER net of operating expenses (straight-line) |
|---|---|---|---|---|---|
| Tower 1 | Base-year, load 1.18, $46 rent, 6 months free, $70 TI | 66.47 | 65.71 | 40.91 | 25.91 |
| Building 2 | NNN, load 1.12, $31 rent, 3 months free, $45 TI | 65.14 | 66.66 | 28.52 | 28.52 |

Both proposals quote the same first-year occupancy cost of $46 per RSF. The headline NER of 40.91 for Tower 1 overstates the landlord's economics by the operating expense it carries. The tenant ranking flips between methods: Building 2 is cheaper straight-line, Tower 1 is cheaper discounted, and at a 5% rate the two are nearly tied (65.96 against 66.03). Present that as a sensitivity result. Landlord ranks are not produced because the RSF differs.

---

## Choosing a Discount Rate

There is no default, because the right rate depends on the party's cost of capital and the question being asked.

| Reference | What it is | Use |
|---|---|---|
| GSA Request for Lease Proposals template R100 (June 2025), present value evaluation | The government evaluates offers by discounting gross price at 5% annually and escalating operating expenses at 2.5%; lump sums are not discounted | One public-sector example of a fixed evaluation convention. Not a market rate |
| OMB M-26-09 (2026-03-06) nominal Treasury rates | 3.4% to 4.1% by maturity for 2026 | A risk-free floor reference. A tenant or landlord would normally use more |
| CBRE EA effective rent method (2024-03-08) | A long-run NCREIF office return as the discount rate | An institutional-research convention for a national series |

Show at least three rates and say where the ranking changes. If the ranking does not change across the range, say so: that is the strongest finding.

---

## Commissions

The calculator treats commission as an input with no default. A leasing brokerage practitioner page (Ardor CRE, undated) describes a percentage of aggregate base rent, a split between landlord and tenant representatives, and a reduced rate or tail for renewals, all negotiated by market and asset. A broker may only claim compensation if licensed where the property sits; New York's Real Estate License Law section 442-d is one example of a state rule that bars suit for compensation without proof of a license. Do not state any rate as standard. Ask for the commission agreement, and flag any proposal analysis that ran without one.

---

## Red Flags

- An NER quoted with no statement of which kind (straight-line or discounted), the discount rate, and whether operating expenses are in.
- "Free rent" with no stated position (inside or outside the term) or scope (base only or base plus operating expenses).
- A per-RSF comparison across buildings with different load factors and no per-usable-SF view.
- A base-year deal compared to an NNN deal on rent alone.
- A commission, TI, or operating expense number that was assumed rather than taken from a proposal or agreement.
- A discounted ranking presented without a sensitivity range.
- "Straight-line" used for both the broker comparison and the ASC 842 entry in the same document.

---

## Scope Limitations

- Not modeled: expense gross-up, caps, audits, percentage rent, renewal options, termination fees, holdover, landlord work value beyond a dollar allowance, taxes, and the time value of the tenant's own fit-out financing.
- U.S. conventions. BOMA, ASC 842, and the state license example are U.S. references.
- Market data above is dated and local where stated; it cannot support a rent conclusion for a specific space. Signed comparable leases do.
- Not legal, tax, or accounting advice.

---

## Related Research

- [Leasing Net Effective Rent Methods Research](research/leasing/leasing-net-effective-rent-methods-research.md)
- Skills: [Net Effective Rent and Lease Economics Analyst](skills/leasing/net-effective-rent-and-lease-economics-analyst.md), [Lease Proposal and Counterproposal Comparator](skills/leasing/lease-proposal-and-counterproposal-comparator.md)
- Simple undiscounted NER in the office context: [Office TI and LC Economics](knowledge/office-ti-lc-economics.md)
