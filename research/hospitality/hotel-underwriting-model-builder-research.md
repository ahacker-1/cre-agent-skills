# Research Note: Hotel Underwriting Model Builder

## Purpose

Support the skill that builds a hotel pro forma from rooms revenue to NOI after reserve, values it, sizes debt, and computes levered returns with an exit on forward NOI.

## U.S.-Only Assumptions

U.S. hotels only (full service, select service, limited service, extended stay, resort). Rating agency criteria are the U.S. and Canadian sections. Short-term rentals and casinos are out of scope. STR / CoStar benchmark data is licensed; this note uses only published definitions and press releases, and every numeric example is synthetic.

Source count: 17 sources, of which 11 are primary or publisher-origin (standards bodies, SEC filings, rating agencies, regulators, peer-reviewed or publisher research). Law firm articles, broker guides, and vendor pages are labeled secondary in the table. Access date for every source: 2026-12-24.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| [S06] USALI 12th Revised Edition Frequently Asked Questions | HFTP | https://www.hftp.org/downloads/documents/usali/usali_faqs.pdf | 2025 (announced 2025-10-01) | 2026-12-24 | Standard body material | Replacement reserve as a notional non-GAAP line, EBITDA and asset management fees, summary statement ending. |
| [S17] Trends and Applications of Capitalization Rates and Room Revenue Multipliers for Limited-Service Hotels | HVS | https://www.hvs.com/article/10124-trends-and-applications-of-capitalization-rates-and-room-revenue-multipliers-for-limited-service-hotels | 2025-03-12 | 2026-12-24 | Industry research | Cap rate defined on EBITDA less replacement reserve; non-stabilized hotels need adjustment; direct cap, multiplier, DCF. |
| [S11] CMBS Global Property Evaluation Methodology | S&P Global Ratings | https://www.spglobal.com/ratings/en/regulatory/article/-/view/type/HTML/id/3448479 | 2025-08-21 | 2026-12-24 | Rating agency criteria | TTM basis for lodging; greater of market and contractual management fee; hotel FF&E reserve 4% to 5% full service, 5% to 6% limited service. |
| [S12] Presale: Atrium Hotel Portfolio Trust 2024-ATRM | S&P Global Ratings | https://www.spglobal.com/ratings/en/regulatory/article/-/view/type/HTML/id/3260265 | 2024-10-02 | 2026-12-24 | Rating agency presale | Worked hotel NCF, 12.5% haircut, 9.36% cap rate, 3.0% management and 5.6% franchise fee, 5.0% FF&E, $44.8M PIP deduction, $159,280 per room. |
| [S13] U.S. and Canadian Multiborrower CMBS Rating Criteria (effective 2026-01-30 to 2026-07-22) | Fitch Ratings | https://assets.fitchratings.com/downloadFile?reportType=report&sfReport=false&slug=structured-finance%2Fus-canadian-multiborrower-cmbs-rating-criteria-30-01-2026 | 2026-01-30 | 2026-12-24 | Rating agency criteria | Hotels use lesser of TTM or sustainable revenue; no full credit to PIP-based pro forma; management fee higher of contract and market, 3% to 6% of EGI; hotel replacement minimum 5% of revenue; lockbox treatment. A later version dated 2026-07-22 exists but its body text was not retrievable. |
| [S09] Host Hotels & Resorts Form 10-K for FY2025 | SEC (Host Hotels & Resorts, Inc.) | https://www.sec.gov/Archives/edgar/data/1070750/000107075026000054/hst-20251231.htm | 2026-02-25 | 2026-12-24 | SEC filing | Management fee 2% to 3% of gross revenues; incentive fee 10% to 20% of operating profit after priority return; FF&E 4% to 5%; license fees generally 5% of rooms and 2% of F&B; terms. |
| [S10] Apple Hospitality REIT Form 10-K for FY2025 | SEC (Apple Hospitality REIT, Inc.) | https://www.sec.gov/Archives/edgar/data/1418121/000119312526064008/aple-20251231.htm | 2026-02-23 | 2026-12-24 | SEC filing | 81% of 217 hotels on variable fee of 2.5% to 3.5% of gross revenues; franchise terms 10 to 30 years; royalty $62.6M in 2025. |
| [S21] How to Effectively Negotiate a Hotel Franchise License Agreement (Kopald) | Goodwin | https://www.goodwinlaw.com/en/insights/publications/2018/02/02_28_18-negotiate-a-hotel-franchise-license | 2018-02-28 | 2026-12-24 | Law firm article | Fee ranges, term 10 to 30 years, liquidated damages multiple, PIP, key money, fee ramps 2 to 4 years. |
| [S20] Hotel Management Handbook, United States | DLA Piper | https://www.dlapiperintelligence.com/hotelmanagement/countries/handbook.pdf?c=US | 2021-02-09 | 2026-12-24 | Law firm guide | Term ranges, base fee ranges, incentive subordination, two-prong performance test 80% to 95%, termination on sale, ROFO, Maryland law. |
| [S40] Hotel Occupancy: Is the Three-Year Stabilization Assumption Justified? (O'Neill) | Cornell Hospitality Quarterly (SAGE) | https://journals.sagepub.com/doi/10.1177/1938965510393733 | 2011-02-04 | 2026-12-24 | Peer-reviewed journal | 3,699 hotels; supports three-year build-up with variation by hotel type and location. |
| [S18] 2026 United States Hotel Development Cost Survey | HVS | https://www.hvs.com/Print/HVS-US-Hotel-Development-Cost-Survey-2026?id=10509 | 2026-07 | 2026-12-24 | Industry research | Median cost per room by product type from 2025 project budgets; survey caveats. |
| [S01] STR Benchmark Glossary | CoStar (STR) | https://www.costar.com/products/str-benchmark/resources/glossary | undated (page read 2026-12-24) | 2026-12-24 | Standard / publisher definitions | Occupancy, ADR, RevPAR, MPI, ARI, RGI, flow-through, flex, GOPPAR, comp set, full service (F&B above 5% of total revenue) and limited service (below 5%). |
| [S35] All lender types will check back into 2026 hotel financing | The Crittenden Report | https://crittendenreport.com/all-lender-types-will-check-back-into-2026-hotel-financing/ | 2026-01-26 | 2026-12-24 | Trade publication | Lane-by-lane leverage, coverage, debt yield, and rate expectations for 2026. |
| [S36] Hotel Loan Requirements 2026: DSCR, Debt Yield and LTV by Lender | Underwrote.ai | https://www.underwrote.ai/learn/hotel-loan-requirements-dscr-debt-yield-ltv | 2026-09-26 | 2026-12-24 | Secondary guide (vendor) | Compiled ranges by lender type with its own source list. |
| [S37] CMBS Loan for Hotel/Hospitality Financing: A Broker's Guide | Janover | https://janover.pro/guides/cmbs-loan-for-hotel-hospitality | 2026-06-24 | 2026-12-24 | Secondary guide (broker) | Typical CMBS hotel terms, PIP treatment, reserves. |
| [S38] Hotel CMBS Conduit non-Recourse loans | Scientific Capital | https://scicap.com/hotel-cmbs-conduit-loans/ | 2022-05-24 | 2026-12-24 | Secondary (lender-broker program page) | Debt yield sizing example after 4% FF&E reserve and 3% management fee; escrows; lockbox types. |
| [S14] KBRA Assigns Preliminary Ratings to SDR 2024-DSNY | KBRA | https://www.kbra.com/publications/MRPgPkzJ/kbra-assigns-preliminary-ratings-to-sdr-2024-dsny | 2024-04-15 | 2026-12-24 | Rating agency release | KNCF 7.1% below issuer NCF; value 24.9% below appraiser as-is; RevPAR $225.27; penetration indices 115.9, 121.5, 140.1. |

## Key Findings

Source IDs in parentheses, such as (S01), refer to the bracketed IDs in the first column of the source table.

- The hotel cap rate convention is EBITDA less replacement reserve divided by price or value (S17). USALI's final line is EBITDA less replacement reserve (S06).
- Lenders and agencies size on trailing cash flow after a market-or-contract management fee and a reserve (S11, S13), and haircut issuer cash flow: S&P took 12.5% off an issuer's NCF in the Atrium presale (S12) and KBRA 7.1% in SDR 2024-DSNY (S14). Fitch gives no full credit to pro forma income predicated on PIPs (S13).
- Published ranges for lender floors differ: CMBS debt yield 13.5%+ in one trade report (S35), about 9% to 11% in one compiled guide (S36), and 11% to 13% in one broker guide (S37). A lender program page example shows a loan falling from a $5.8M ceiling basis after deducting a 4% reserve and 3% management fee from NOI (S38).
- Fee and reserve inputs follow filings: management 2% to 3% (S09), 2.5% to 3.5% (S10); reserve 4% to 5% (S09); franchise fees per Goodwin (S21); performance tests per DLA Piper (S20).
- Ramp-up: three-year build-up supported empirically with variation (S40).
- HVS reports median development cost per room by product type from 2025 budgets (S18); used only as a sanity check on per-key price in the example (the example's $183,166 per key price sits inside the HVS 2026 median range for limited-service and midscale extended-stay development cost per room, $170,000 to $197,000, and below the select-service median of about $200,000; the synthetic hotel has 14.6% F&B revenue, so it matches no product type exactly and is a teaching case, not a market claim).
- The synthetic example's FF&E reserve (4%) is the low end of S&P's range for full service (S11); the skill reports a 5% sensitivity.

## Benchmark and Formula Decisions

- Value capped on forward EBITDA less replacement reserve; debt sized on trailing lender NCF; exit on Year N+1 NOI after reserve. Documented as conventions because sources show these are different NOIs.
- Cap rate of 9.00% and exit cap of 9.25% are synthetic teaching inputs. The S&P Atrium weighted cap rate of 9.36% (S12) is one dated data point and is not used as a default.
- Debt terms (6.75% rate, 30-year amortization, 65% LTV, 1.40x DSCR, 13.5% debt yield) are chosen inside published ranges (S35, S37) and labeled synthetic. The debt yield is at the high end so that the debt yield test binds; the skill says so.
- Annual cash flows are at year end. IRR by bisection, cross-checked with polynomial roots.

## Conflicting Source Resolution

- Debt yield floors: sources disagree (S35, S36, S37). The skill treats the span as the answer and uses one value for the example.
- FF&E: 4% (Host low end, S&P full service low end) vs 5% (Fitch, S&P for limited service). The example uses 4% and discloses the 5% sensitivity.

## Edge Cases and Red Flags

- A hotel with a PIP inside the hold has displacement revenue and may not have a representative trailing NOI.
- Ground lease hotels deduct rent before EBITDA.
- Affiliate manager fee below market.
- Seasonal hotels need monthly coverage tests.
- Ramp-up years must not be capitalized.

## Open Questions

- No hotel-specific default for incentive fee modeling is given; the example has no incentive fee. A model with an incentive fee needs the agreement's priority return definition.
- Debt fund pricing in 2026 is quoted from one trade report (S35); no second primary source was found.

## Verification Script and Output

The worked example in the skill was produced by the script below (Python 3, standard library only). The output was captured on 2026-12-24 and every figure in the skill's illustrative calculation matches it. Checks run: the levered IRR was recomputed with numpy polynomial roots (0.1611) and the NPV at the reported IRR is 0.0; the loan balance after 60 payments was computed by closed form and by a month-by-month loop (both $15,952,893); the monthly rooms revenue sums to the annual figure; the IRR bisection matches the root solution.

```python
"""Synthetic 150-key hotel: rooms revenue -> NOI after reserve -> value -> debt -> levered return.
All inputs are synthetic teaching values, not market data."""
KEYS = 150
DAYS = [31,28,31,30,31,30,31,31,30,31,30,31]
# Year 1 monthly profile (synthetic seasonality): occupancy, ADR
OCC = [0.58,0.62,0.70,0.74,0.78,0.82,0.84,0.83,0.77,0.74,0.66,0.58]
ADR = [150,152,160,165,170,178,182,180,170,168,158,155]

def rooms_year(occ_shift=0.0, adr_mult=1.0):
    avail = sold = rev = 0.0
    for d,o,a in zip(DAYS,OCC,ADR):
        av = KEYS*d; s = av*(o+occ_shift); r = s*a*adr_mult
        avail+=av; sold+=s; rev+=r
    return avail, sold, rev

def pnl(rooms_rev, avail, year_index, infl=0.03):
    """Departmental ratios fixed; undistributed 'fixed-ish' lines inflate; S&M and fees variable."""
    fb = 0.18*rooms_rev; oth = 0.04*rooms_rev; misc = 0.01*rooms_rev
    total = rooms_rev+fb+oth+misc
    dept_exp = 0.26*rooms_rev + 0.78*fb + 0.55*oth
    dept_profit = total-dept_exp
    f = (1+infl)**year_index
    # fixed-ish undistributed, $ per available room-night year-1 basis (annualised per key)
    ag  = 2200*KEYS*f   # A&G
    it  = 350*KEYS*f
    pom = 1500*KEYS*f
    util= 1300*KEYS*f
    sm  = 0.045*total   # sales & marketing (variable)
    fran= 0.08*rooms_rev  # royalty 5% + marketing/reservation 3% of rooms revenue
    gop = dept_profit-(ag+it+pom+util+sm+fran)
    mgmt= 0.03*total
    tax = 2600*KEYS*f; ins = 1100*KEYS*f; ground = 0
    ebitda = gop-mgmt-tax-ins-ground
    reserve= 0.04*total
    return dict(rooms=rooms_rev, fb=fb, oth=oth, misc=misc, total=total, dept_profit=dept_profit,
                undist=ag+it+pom+util+sm+fran, fran=fran, gop=gop, mgmt=mgmt, tax=tax, ins=ins,
                ebitda=ebitda, reserve=reserve, noi=ebitda-reserve)

def pmt(rate, n, pv): r=rate/12; return pv*r/(1-(1+r)**-n)*12
def bal(rate, n, pv, k):
    r=rate/12; p=pmt(rate,n,pv)/12
    return pv*(1+r)**k - p*((1+r)**k-1)/r
def irr(cfs):
    lo,hi=-0.9,1.0
    for _ in range(200):
        m=(lo+hi)/2; v=sum(c/(1+m)**i for i,c in enumerate(cfs))
        if v>0: lo=m
        else: hi=m
    return m

av,sold,rev1 = rooms_year()
print(f"Y1 avail {av:,.0f}  sold {sold:,.0f}  occ {sold/av:.4f}  ADR {rev1/sold:.2f}  RevPAR {rev1/av:.2f}  rooms rev {rev1:,.0f}")
simple_adr = sum(ADR)/12
print(f"simple-average ADR {simple_adr:.2f} vs weighted {rev1/sold:.2f}  (wrong by {simple_adr-rev1/sold:.2f})")
# monthly table
for i,(d,o,a) in enumerate(zip(DAYS,OCC,ADR)):
    print(f"m{i+1:02d} days {d} avail {KEYS*d:5d} occ {o:.2f} ADR {a} rooms rev {KEYS*d*o*a:10,.0f} RevPAR {o*a:.2f}")
# T-12 (year 0): occ -2.0pt, ADR -3%
av0,sold0,rev0 = rooms_year(-0.02,0.97)
y0 = pnl(rev0, av0, 0)
# forward years: year 1 = base; year 2.. grow occ +0.5pt/yr to 2 more pts, ADR +3%/yr
years = {}
for y in range(1,8):
    occ_shift = min(0.005*(y-1), 0.02)
    a_,s_,r_ = rooms_year(occ_shift, 1.03**(y-1))
    years[y]=pnl(r_, a_, y)
    years[y]['occ']=s_/a_; years[y]['adr']=r_/s_; years[y]['revpar']=r_/a_
Y1=years[1]
def show(lbl,p):
    print(f"\n{lbl}")
    for k in ['rooms','fb','oth','misc','total','dept_profit','undist','gop','mgmt','tax','ins','ebitda','reserve','noi']:
        print(f"  {k:12s} {p[k]:12,.0f}  {p[k]/p['total']*100:6.2f}% of total  {p[k]/KEYS:9,.0f}/key")
    print(f"  GOP margin {p['gop']/p['total']*100:.2f}%  EBITDA margin {p['ebitda']/p['total']*100:.2f}%")
show("T-12 (Year 0)", y0); show("Year 1 forward", Y1)
fl = (years[2]['gop']-Y1['gop'])/(years[2]['total']-Y1['total'])
print(f"\nFlow-through Y1->Y2 (change GOP / change total revenue): {fl*100:.2f}%")
print(f"TRevPAR Y1 {Y1['total']/av:.2f}  GOPPAR Y1 {Y1['gop']/av:.2f}")
# MPI/ARI/RGI illustration
comp_occ, comp_adr = 0.70, 168.0
occ1 = Y1['rooms'] and years[1]['occ']; adr1=years[1]['adr']
mpi=occ1/comp_occ*100; ari=adr1/comp_adr*100; rgi=(occ1*adr1)/(comp_occ*comp_adr)*100
print(f"MPI {mpi:.1f} ARI {ari:.1f} RGI {rgi:.1f}  MPI*ARI/100 {mpi*ari/100:.1f}")
# Value on forward NOI after reserve
CAP=0.09
price = Y1['noi']/CAP
print(f"\nPrice = Y1 NOI after reserve {Y1['noi']:,.0f} / {CAP:.2%} = {price:,.0f}  ({price/KEYS:,.0f}/key)")
print(f"EBITDA-based (wrong, before reserve) cap would show {Y1['ebitda']/price:.2%} on the same price")
# Lender NCF (T-12 based, after reserve at greater of actual or 4%, mgmt fee greater of actual or 3%) -- here actual=market, haircut: none; use T-12
ncf = y0['noi']
RATE=0.0675; AM=360; LTV=0.65; DSCR=1.40; DY=0.135
ds_const = pmt(RATE,AM,1)
l_ltv = LTV*price
l_dscr = ncf/DSCR/ds_const
l_dy = ncf/DY
loan = min(l_ltv,l_dscr,l_dy)
print(f"\nLender NCF (T-12 after fee and reserve) {ncf:,.0f}")
print(f"Loan by LTV {l_ltv:,.0f} | DSCR {l_dscr:,.0f} | DY {l_dy:,.0f} -> binding {loan:,.0f}")
print(f"Loan/value {loan/price:.2%}  Y1 debt yield {Y1['noi']/loan:.2%}  T-12 DY {ncf/loan:.2%}  const {ds_const:.4%}")
ds = pmt(RATE,AM,loan)
print(f"Annual debt service {ds:,.0f}")
# Uses and sources
close = 0.015*price; pip = 6000*KEYS
equity = price+close+pip-loan
print(f"Uses: price {price:,.0f} + closing {close:,.0f} + PIP {pip:,.0f} = {price+close+pip:,.0f}; equity {equity:,.0f}")
# 5-year hold, exit on Year 6 forward NOI after reserve
EXIT_CAP=0.0925; SELL=0.02
cfs=[-equity]; ucfs=[-(price+close+pip)]
for y in range(1,6):
    cf = years[y]['noi']-ds
    print(f"Y{y}: NOI after reserve {years[y]['noi']:,.0f} DS {ds:,.0f} CF {cf:,.0f} DSCR {years[y]['noi']/ds:.2f}x DY {years[y]['noi']/loan:.2%} cash-on-cash {cf/equity:.2%}")
    cfs.append(cf); ucfs.append(years[y]['noi'])
exit_val = years[6]['noi']/EXIT_CAP
net_sale = exit_val*(1-SELL)
balance = bal(RATE,AM,loan,60)
print(f"Y6 NOI after reserve {years[6]['noi']:,.0f}; exit value {exit_val:,.0f}; net of {SELL:.0%} costs {net_sale:,.0f}; loan balance {balance:,.0f}")
cfs[-1]+=net_sale-balance; ucfs[-1]+=net_sale
print(f"Levered IRR {irr(cfs):.2%}  multiple {sum(c for c in cfs[1:])/equity:.2f}x ; Unlevered IRR {irr(ucfs):.2%}")
print("Levered CFs", [round(c) for c in cfs])
print(f"Exit value / key {exit_val/KEYS:,.0f}")
# What if exit uses Year 5 (trailing) NOI instead -> shows convention matters
alt = years[5]['noi']/EXIT_CAP*(1-SELL)
print(f"Check: exit on trailing Y5 NOI would give net sale {alt:,.0f} (differs by {net_sale-alt:,.0f})")
# sensitivity
print(f"NOI before fee and reserve (EBITDA + fee): {Y1['ebitda']+Y1['mgmt']:,.0f}")
print(f"Value if EBITDA before reserve capped at {CAP:.2%}: {Y1['ebitda']/CAP:,.0f}  overstates by {(Y1['ebitda']/Y1['noi']-1):.2%}")
print(f"Loan if sized on forward Y1 NOI at the DY floor: {Y1['noi']/DY:,.0f}  vs T-12 sizing {ncf/DY:,.0f}")
print("\nTABLE")
print("Y0", round(y0['rooms']), round(y0['total']), round(y0['gop']), round(y0['ebitda']), round(y0['noi']))
for y in range(1,7):
    p=years[y]
    print(f"Y{y} occ {p['occ']:.4f} adr {p['adr']:.2f} revpar {p['revpar']:.2f} rooms {p['rooms']:,.0f} total {p['total']:,.0f} gop {p['gop']:,.0f} mgmt {p['mgmt']:,.0f} tax+ins {p['tax']+p['ins']:,.0f} ebitda {p['ebitda']:,.0f} res {p['reserve']:,.0f} noi {p['noi']:,.0f}")
p=Y1
print("Y1 detail: dept exp", round(p['total']-p['dept_profit']), "dept profit", round(p['dept_profit']), "undist", round(p['undist']), "fran", round(p['fran']))
f=1.03
print("Y1 fixed-ish: A&G",2200*KEYS*f,"IT",350*KEYS*f,"POM",1500*KEYS*f,"Util",1300*KEYS*f,"S&M",0.045*p['total'])
print("Y1 department profits: rooms", 0.74*p['rooms'], "fb", 0.22*p['fb'], "oth", 0.45*p['oth'], "misc", p['misc'])
# independent check with numpy IRR if available
try:
    import numpy as np
    from numpy.polynomial import polynomial as P
    cf=cfs
    r=np.roots(cf[::-1]); real=[1/x.real-1 for x in r if abs(x.imag)<1e-9 and x.real>0]
    print("numpy roots IRR candidates", [round(v,4) for v in real])
except Exception as e: print("numpy n/a", e)
# NPV at reported irr
m=irr(cfs); print("NPV at levered IRR", round(sum(c/(1+m)**i for i,c in enumerate(cfs)),4))
# amort check: balance after 60 months via loop
r=RATE/12; b=loan; pay=pmt(RATE,AM,loan)/12
for _ in range(60): b=b*(1+r)-pay
print("loop balance", round(b), "formula", round(balance))

```

Captured output (first lines of each block):

```text
Y1 avail 54,750  sold 39,542  occ 0.7222  ADR 167.02  RevPAR 120.62  rooms rev 6,604,053
simple-average ADR 165.67 vs weighted 167.02  (wrong by -1.35)
m01 days 31 avail  4650 occ 0.58 ADR 150 rooms rev    404,550 RevPAR 87.00
m02 days 28 avail  4200 occ 0.62 ADR 152 rooms rev    395,808 RevPAR 94.24
m03 days 31 avail  4650 occ 0.70 ADR 160 rooms rev    520,800 RevPAR 112.00
m04 days 30 avail  4500 occ 0.74 ADR 165 rooms rev    549,450 RevPAR 122.10
m05 days 31 avail  4650 occ 0.78 ADR 170 rooms rev    616,590 RevPAR 132.60
m06 days 30 avail  4500 occ 0.82 ADR 178 rooms rev    656,820 RevPAR 145.96
m07 days 31 avail  4650 occ 0.84 ADR 182 rooms rev    710,892 RevPAR 152.88
m08 days 31 avail  4650 occ 0.83 ADR 180 rooms rev    694,710 RevPAR 149.40
m09 days 30 avail  4500 occ 0.77 ADR 170 rooms rev    589,050 RevPAR 130.90
m10 days 31 avail  4650 occ 0.74 ADR 168 rooms rev    578,088 RevPAR 124.32
m11 days 30 avail  4500 occ 0.66 ADR 158 rooms rev    469,260 RevPAR 104.28
m12 days 31 avail  4650 occ 0.58 ADR 155 rooms rev    418,035 RevPAR 89.90

T-12 (Year 0)
  rooms           6,229,874   81.30% of total     41,532/key
  fb              1,121,377   14.63% of total      7,476/key
  oth               249,195    3.25% of total      1,661/key
  misc               62,299    0.81% of total        415/key
  total           7,662,744  100.00% of total     51,085/key
  dept_profit     5,031,246   65.66% of total     33,542/key
  undist          1,645,713   21.48% of total     10,971/key
  gop             3,385,532   44.18% of total     22,570/key
  mgmt              229,882    3.00% of total      1,533/key
  tax               390,000    5.09% of total      2,600/key
  ins               165,000    2.15% of total      1,100/key
  ebitda          2,600,650   33.94% of total     17,338/key
  reserve           306,510    4.00% of total      2,043/key
  noi             2,294,140   29.94% of total     15,294/key
  GOP margin 44.18%  EBITDA margin 33.94%

Year 1 forward
  rooms           6,604,053   81.30% of total     44,027/key
  fb              1,188,730   14.63% of total      7,925/key
  oth               264,162    3.25% of total      1,761/key
  misc               66,041    0.81% of total        440/key
  total           8,122,985  100.00% of total     54,153/key
  dept_profit     5,333,433   65.66% of total     35,556/key
  undist          1,720,434   21.18% of total     11,470/key
  gop             3,613,000   44.48% of total     24,087/key
  mgmt              243,690    3.00% of total      1,625/key
  tax               401,700    4.95% of total      2,678/key
  ins               169,950    2.09% of total      1,133/key
  ebitda          2,797,660   34.44% of total     18,651/key
  reserve           324,919    4.00% of total      2,166/key
  noi             2,472,741   30.44% of total     16,485/key
  GOP margin 44.48%  EBITDA margin 34.44%

Flow-through Y1->Y2 (change GOP / change total revenue): 46.42%
TRevPAR Y1 148.37  GOPPAR Y1 65.99
MPI 103.2 ARI 99.4 RGI 102.6  MPI*ARI/100 102.6

Price = Y1 NOI after reserve 2,472,741 / 9.00% = 27,474,896  (183,166/key)
EBITDA-based (wrong, before reserve) cap would show 10.18% on the same price

Lender NCF (T-12 after fee and reserve) 2,294,140
Loan by LTV 17,858,683 | DSCR 21,054,020 | DY 16,993,632 -> binding 16,993,632
Loan/value 61.85%  Y1 debt yield 14.55%  T-12 DY 13.50%  const 7.7832%
Annual debt service 1,322,645
Uses: price 27,474,896 + closing 412,123 + PIP 900,000 = 28,787,020; equity 11,793,387
Y1: NOI after reserve 2,472,741 DS 1,322,645 CF 1,150,096 DSCR 1.87x DY 14.55% cash-on-cash 9.75%
Y2: NOI after reserve 2,574,318 DS 1,322,645 CF 1,251,673 DSCR 1.95x DY 15.15% cash-on-cash 10.61%
Y3: NOI after reserve 2,679,764 DS 1,322,645 CF 1,357,120 DSCR 2.03x DY 15.77% cash-on-cash 11.51%
Y4: NOI after reserve 2,789,220 DS 1,322,645 CF 1,466,576 DSCR 2.11x DY 16.41% cash-on-cash 12.44%
Y5: NOI after reserve 2,902,832 DS 1,322,645 CF 1,580,188 DSCR 2.19x DY 17.08% cash-on-cash 13.40%
Y6 NOI after reserve 2,989,917; exit value 32,323,427; net of 2% costs 31,676,958; loan balance 15,952,893
Levered IRR 16.11%  multiple 1.91x ; Unlevered IRR 10.86%
Levered CFs [-11793387, 1150096, 1251673, 1357120, 1466576, 17304253]
Exit value / key 215,490
Check: exit on trailing Y5 NOI would give net sale 30,754,328 (differs by 922,630)
NOI before fee and reserve (EBITDA + fee): 3,041,350
Value if EBITDA before reserve capped at 9.00%: 31,085,112  overstates by 13.14%
Loan if sized on forward Y1 NOI at the DY floor: 18,316,598  vs T-12 sizing 16,993,632

TABLE
Y0 6229874 7662744 3385532 2600650 2294140
Y1 occ 0.7222 adr 167.02 revpar 120.62 rooms 6,604,053 total 8,122,985 gop 3,613,000 mgmt 243,690 tax+ins 571,650 ebitda 2,797,660 res 324,919 noi 2,472,741
Y2 occ 0.7272 adr 172.02 revpar 125.09 rooms 6,848,912 total 8,424,161 gop 3,752,809 mgmt 252,725 tax+ins 588,800 ebitda 2,911,284 res 336,966 noi 2,574,318
Y3 occ 0.7322 adr 177.17 revpar 129.73 rooms 7,102,518 total 8,736,097 gop 3,897,754 mgmt 262,083 tax+ins 606,463 ebitda 3,029,208 res 349,444 noi 2,679,764
Y4 occ 0.7372 adr 182.47 revpar 134.52 rooms 7,365,177 total 9,059,168 gop 4,048,019 mgmt 271,775 tax+ins 624,657 ebitda 3,151,587 res 362,367 noi 2,789,220
Y5 occ 0.7422 adr 187.94 revpar 139.49 rooms 7,637,203 total 9,393,760 gop 4,203,792 mgmt 281,813 tax+ins 643,397 ebitda 3,278,582 res 375,750 noi 2,902,832
Y6 occ 0.7422 adr 193.58 revpar 143.68 rooms 7,866,319 total 9,675,573 gop 4,329,906 mgmt 290,267 tax+ins 662,699 ebitda 3,376,940 res 387,023 noi 2,989,917
Y1 detail: dept exp 2789552 dept profit 5333433 undist 1720434 fran 528324
Y1 fixed-ish: A&G 339900.0 IT 54075.0 POM 231750.0 Util 200850.0 S&M 365534.33355
Y1 department profits: rooms 4886999.22 fb 261520.4988 oth 118872.954 misc 66040.53
numpy roots IRR candidates [np.float64(0.1611)]
NPV at levered IRR 0.0
loop balance 15952893 formula 15952893
```

