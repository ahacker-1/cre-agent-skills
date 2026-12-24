#!/usr/bin/env python3
"""Lease economics calculator for the CRE Agent Skills leasing pack.

Standard library only. Reads proposals as JSON, prints results as text or JSON.
No network calls, no file writes, no external services.

What it computes, for each lease proposal, from two points of view:

  Landlord view   net effective rent (NER) = base rent received, plus expense
                  recoveries, less the building's operating expenses for the space,
                  less TI, commissions and other landlord costs.
  Tenant view     effective occupancy cost = base rent paid, plus operating expense
                  payments, plus out-of-pocket fit-out and move costs not covered by
                  the landlord.

Each view is reported two ways:

  Straight-line   the undiscounted total, divided by the months in the lease,
                  expressed per rentable square foot (RSF) per year.
  Discounted      the present value of the monthly cash flows at the discount rate
                  you supply, restated as the level rent per RSF per year that has the
                  same present value over the same months (a level annuity).

Conventions (read before quoting a number):
  * Monthly model. Month m of the lease is paid at the start of the month, at time
    m-1 months. TI, commissions and other up-front items are paid at month 0 unless
    you set a timing field.
  * The discount rate is an effective annual rate converted to a monthly rate
    with (1 + r) ** (1 / 12) - 1. There is NO default rate. You must pass one for
    each view. The discount rate is a judgment, so show results at several rates.
  * Operating expenses (opex_psf) are the full building operating expense, taxes and
    insurance included, per RSF in lease year 1. The landlord is assumed to bear the
    whole amount for the space; recoveries come back as tenant payments.
  * Free rent abates base rent only unless free_rent_scope is "base_and_opex".
  * free_rent_position "inside" counts free months inside term_months. "outside"
    adds them before the term, so the lease runs from possession for
    free_rent_months + term_months. State which one the proposal means.
  * The commission is an input. There is no default rate, because practice varies
    by market. If you give no commission, the landlord result is overstated and the
    output says so.
  * Gross-up of base-year expenses, expense caps, audit adjustments, percentage rent
    and renewal options are NOT modeled. Model them outside this tool.

Proposal fields (JSON object; PSF means per rentable square foot per year unless
noted):

  name                      text label
  rentable_sf               number, or give usable_sf and load_factor instead
  usable_sf, load_factor    rentable = usable * load_factor (load factor = rentable / usable)
  term_months               integer
  rent_psf                  starting annual base rent PSF
  annual_escalation_pct     compounding step each lease year, for example 0.03
  annual_escalation_psf     flat dollar step each lease year (use one or the other)
  rent_schedule_psf         list of annual rent PSF by lease year (overrides the two above)
  escalation_anchor         "possession" (default) or "rent_commencement"
  free_rent_months          integer, default 0
  free_rent_position        "inside" (default) or "outside"
  free_rent_scope           "base" (default) or "base_and_opex"
  structure                 "gross", "base_year" or "nnn"
  opex_psf                  year-1 operating expenses PSF (needed for every structure)
  opex_growth_pct           annual growth of operating expenses, default 0
  base_year_opex_psf        base-year (or expense stop) PSF; default opex_psf
  ti_psf                    landlord TI allowance PSF
  ti_month                  month the landlord pays it, default 0
  amortized_ti_psf          extra landlord-funded TI repaid by the tenant with interest
  amortized_ti_rate         annual interest rate on it
  amortized_ti_months       payback months, default the lease length
  other_landlord_psf        other landlord up-front cost PSF (moving allowance, etc.)
  commission_pct            share of aggregate base rent paid as commissions, for example 0.04
  commission_psf            flat commission PSF (use instead of commission_pct)
  commission_at_signing     share paid at month 0, default 0.5; the rest is paid when
                            rent starts (month = free_rent_months if inside, else month
                            free_rent_months)
  tenant_fitout_cost_psf    tenant's total fit-out cost PSF (tenant view only)
  tenant_other_upfront_psf  tenant's moving, furniture, cabling PSF (tenant view only)

Run `python3 lease_economics.py --help`, `python3 lease_economics.py example counter` or
`python3 lease_economics.py example buildings`.
"""

import argparse
import copy
import json
import math
import sys

VERSION = "1.0.0"


class InputError(ValueError):
    """Raised when a proposal is missing a field or has an impossible value."""


# --------------------------------------------------------------------------
# Small math helpers
# --------------------------------------------------------------------------

def monthly_rate(annual_rate):
    """Effective annual rate to the equivalent monthly rate."""
    return (1.0 + annual_rate) ** (1.0 / 12.0) - 1.0


def annuity_due_factor(months, annual_rate):
    """PV of 1 per month paid at the start of each of `months` months."""
    i = monthly_rate(annual_rate)
    if abs(i) < 1e-15:
        return float(months)
    return (1.0 - (1.0 + i) ** (-months)) / i * (1.0 + i)


def present_value(flows, annual_rate):
    """flows: list of (time_in_months, amount)."""
    i = monthly_rate(annual_rate)
    return sum(amount / (1.0 + i) ** t for t, amount in flows)


# --------------------------------------------------------------------------
# Proposal normalisation
# --------------------------------------------------------------------------

def _num(p, key, default=None, minimum=None):
    if key not in p or p[key] is None:
        if default is None:
            raise InputError("proposal '%s' is missing '%s'" % (p.get("name", "?"), key))
        return default
    value = p[key]
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise InputError("proposal '%s': '%s' must be a number" % (p.get("name", "?"), key))
    if minimum is not None and value < minimum:
        raise InputError("proposal '%s': '%s' must be at least %s" % (p.get("name", "?"), key, minimum))
    return float(value)


def normalise(raw):
    """Validate a raw proposal dict and return a clean copy with derived areas."""
    p = copy.deepcopy(raw)
    name = p.get("name", "unnamed")
    p["name"] = name

    if p.get("rentable_sf") is not None:
        rsf = _num(p, "rentable_sf", minimum=1)
        usf = p.get("usable_sf")
        if usf is not None:
            usf = _num(p, "usable_sf", minimum=1)
            if usf > rsf:
                raise InputError("proposal '%s': usable_sf cannot exceed rentable_sf" % name)
    elif p.get("usable_sf") is not None and p.get("load_factor") is not None:
        usf = _num(p, "usable_sf", minimum=1)
        lf = _num(p, "load_factor", minimum=1.0)
        rsf = usf * lf
    else:
        raise InputError("proposal '%s': give rentable_sf, or usable_sf and load_factor" % name)
    p["rentable_sf"] = rsf
    p["usable_sf"] = usf
    p["load_factor_effective"] = (rsf / usf) if usf else None

    term = p.get("term_months")
    if not isinstance(term, int) or isinstance(term, bool) or term < 1:
        raise InputError("proposal '%s': term_months must be a positive integer" % name)

    free = p.get("free_rent_months", 0)
    if not isinstance(free, int) or isinstance(free, bool) or free < 0:
        raise InputError("proposal '%s': free_rent_months must be a whole number of months" % name)
    position = p.get("free_rent_position", "inside")
    if position not in ("inside", "outside"):
        raise InputError("proposal '%s': free_rent_position must be 'inside' or 'outside'" % name)
    if position == "inside" and free >= term:
        raise InputError("proposal '%s': free_rent_months must be shorter than term_months when inside the term" % name)
    scope = p.get("free_rent_scope", "base")
    if scope not in ("base", "base_and_opex"):
        raise InputError("proposal '%s': free_rent_scope must be 'base' or 'base_and_opex'" % name)
    anchor = p.get("escalation_anchor", "possession")
    if anchor not in ("possession", "rent_commencement"):
        raise InputError("proposal '%s': escalation_anchor must be 'possession' or 'rent_commencement'" % name)
    structure = p.get("structure")
    if structure not in ("gross", "base_year", "nnn"):
        raise InputError("proposal '%s': structure must be 'gross', 'base_year' or 'nnn'" % name)

    p["free_rent_months"] = free
    p["free_rent_position"] = position
    p["free_rent_scope"] = scope
    p["escalation_anchor"] = anchor
    p["total_months"] = term + (free if position == "outside" else 0)

    if "rent_schedule_psf" in p and p["rent_schedule_psf"] is not None:
        sched = p["rent_schedule_psf"]
        if not isinstance(sched, list) or not sched or any(
                isinstance(x, bool) or not isinstance(x, (int, float)) for x in sched):
            raise InputError("proposal '%s': rent_schedule_psf must be a list of numbers" % name)
        p["rent_schedule_psf"] = [float(x) for x in sched]
    else:
        p["rent_psf"] = _num(p, "rent_psf", minimum=0)
        pct = _num(p, "annual_escalation_pct", default=0.0)
        step = _num(p, "annual_escalation_psf", default=0.0)
        if pct and step:
            raise InputError("proposal '%s': use annual_escalation_pct or annual_escalation_psf, not both" % name)
        p["annual_escalation_pct"] = pct
        p["annual_escalation_psf"] = step

    p["opex_psf"] = _num(p, "opex_psf", minimum=0)
    p["opex_growth_pct"] = _num(p, "opex_growth_pct", default=0.0)
    p["base_year_opex_psf"] = _num(p, "base_year_opex_psf", default=p["opex_psf"], minimum=0)
    p["ti_psf"] = _num(p, "ti_psf", default=0.0, minimum=0)
    p["ti_month"] = int(_num(p, "ti_month", default=0, minimum=0))
    p["amortized_ti_psf"] = _num(p, "amortized_ti_psf", default=0.0, minimum=0)
    p["amortized_ti_rate"] = _num(p, "amortized_ti_rate", default=0.0, minimum=0)
    p["amortized_ti_months"] = int(_num(p, "amortized_ti_months", default=p["total_months"], minimum=1))
    p["other_landlord_psf"] = _num(p, "other_landlord_psf", default=0.0, minimum=0)
    p["commission_given"] = ("commission_pct" in p and p["commission_pct"] is not None) or (
        "commission_psf" in p and p["commission_psf"] is not None)
    p["commission_pct"] = _num(p, "commission_pct", default=0.0, minimum=0)
    p["commission_psf"] = _num(p, "commission_psf", default=0.0, minimum=0)
    if p["commission_pct"] and p["commission_psf"]:
        raise InputError("proposal '%s': use commission_pct or commission_psf, not both" % name)
    p["commission_at_signing"] = _num(p, "commission_at_signing", default=0.5, minimum=0)
    if p["commission_at_signing"] > 1:
        raise InputError("proposal '%s': commission_at_signing must be between 0 and 1" % name)
    p["tenant_fitout_cost_psf"] = _num(p, "tenant_fitout_cost_psf", default=0.0, minimum=0)
    p["tenant_other_upfront_psf"] = _num(p, "tenant_other_upfront_psf", default=0.0, minimum=0)
    return p


# --------------------------------------------------------------------------
# Cash flow construction
# --------------------------------------------------------------------------

def _rent_psf_for_year(p, lease_year):
    if p.get("rent_schedule_psf"):
        sched = p["rent_schedule_psf"]
        return sched[min(lease_year, len(sched)) - 1]
    base = p["rent_psf"]
    n = lease_year - 1
    if p["annual_escalation_pct"]:
        return base * (1.0 + p["annual_escalation_pct"]) ** n
    return base + p["annual_escalation_psf"] * n


def cash_flows(p):
    """Return a dict of monthly and up-front flows in TOTAL DOLLARS for the space.

    Keys:
      months                  number of lease months
      base_rent[m]            base rent paid in month m (index 0 = month 1, paid at time m-1)
      tenant_opex[m]          operating expense payments by the tenant
      amort_ti[m]             payments on amortized TI
      landlord_opex[m]        operating expense the landlord bears for the space
      upfront                 list of (time, amount, label, party) with party 'landlord' or 'tenant'
    """
    rsf = p["rentable_sf"]
    n = p["total_months"]
    free = p["free_rent_months"]
    base_rent, tenant_opex, landlord_opex, amort = [], [], [], []

    # Amortized TI level payment (monthly, in advance).
    amort_principal = p["amortized_ti_psf"] * rsf
    amort_payment = 0.0
    if amort_principal > 0:
        k = p["amortized_ti_months"]
        i = p["amortized_ti_rate"] / 12.0
        if i == 0:
            amort_payment = amort_principal / k
        else:
            amort_payment = amort_principal * i / (1.0 - (1.0 + i) ** (-k)) / (1.0 + i)

    for m in range(1, n + 1):
        opex_year = (m - 1) // 12 + 1
        if p["escalation_anchor"] == "rent_commencement" and m > free:
            rent_year = (m - free - 1) // 12 + 1
        elif p["escalation_anchor"] == "rent_commencement":
            rent_year = 1
        else:
            rent_year = opex_year
        in_free = m <= free
        rent = _rent_psf_for_year(p, rent_year) * rsf / 12.0
        base_rent.append(0.0 if in_free else rent)

        opex_total = p["opex_psf"] * (1.0 + p["opex_growth_pct"]) ** (opex_year - 1) * rsf / 12.0
        landlord_opex.append(opex_total)
        if p["structure"] == "nnn":
            paid = opex_total
        elif p["structure"] == "base_year":
            base_monthly = p["base_year_opex_psf"] * rsf / 12.0
            paid = max(0.0, opex_total - base_monthly)
        else:
            paid = 0.0
        if in_free and p["free_rent_scope"] == "base_and_opex":
            paid = 0.0
        tenant_opex.append(paid)

        k = p["amortized_ti_months"]
        amort.append(amort_payment if (amort_principal > 0 and m <= k) else 0.0)

    upfront = []
    if p["ti_psf"]:
        upfront.append((p["ti_month"], p["ti_psf"] * rsf, "TI allowance", "landlord"))
    if amort_principal:
        upfront.append((0, amort_principal, "Amortized TI funded", "landlord"))
    if p["other_landlord_psf"]:
        upfront.append((0, p["other_landlord_psf"] * rsf, "Other landlord costs", "landlord"))

    commission_total = p["commission_pct"] * sum(base_rent) + p["commission_psf"] * rsf
    if commission_total:
        at_signing = commission_total * p["commission_at_signing"]
        later = commission_total - at_signing
        rent_start = min(free, n - 1)
        if at_signing:
            upfront.append((0, at_signing, "Commission at signing", "landlord"))
        if later:
            upfront.append((rent_start, later, "Commission at rent start", "landlord"))

    tenant_fit_out_of_pocket = max(
        0.0, p["tenant_fitout_cost_psf"] - p["ti_psf"] - p["amortized_ti_psf"]) * rsf
    if tenant_fit_out_of_pocket:
        upfront.append((0, tenant_fit_out_of_pocket, "Tenant fit-out beyond landlord funding", "tenant"))
    if p["tenant_other_upfront_psf"]:
        upfront.append((0, p["tenant_other_upfront_psf"] * rsf, "Tenant moving and furniture", "tenant"))

    return {
        "months": n,
        "base_rent": base_rent,
        "tenant_opex": tenant_opex,
        "landlord_opex": landlord_opex,
        "amort_ti": amort,
        "upfront": upfront,
        "commission_total": commission_total,
    }


def _view_flows(cf, view):
    """Return (flows, total) where flows is a list of (time, signed dollars).

    Landlord view: inflows positive, outflows negative.
    Tenant view: costs are positive (a cost number), so the sign is flipped to costs.
    """
    flows = []
    n = cf["months"]
    if view == "landlord":
        for m in range(n):
            amount = (cf["base_rent"][m] + cf["tenant_opex"][m] + cf["amort_ti"][m]
                      - cf["landlord_opex"][m])
            flows.append((m, amount))
        for t, amount, _label, party in cf["upfront"]:
            if party == "landlord":
                flows.append((t, -amount))
    else:
        for m in range(n):
            flows.append((m, cf["base_rent"][m] + cf["tenant_opex"][m] + cf["amort_ti"][m]))
        for t, amount, _label, party in cf["upfront"]:
            if party == "tenant":
                flows.append((t, amount))
    return flows


def _rent_only_landlord_flows(cf):
    """Headline NER flows: base rent and amortized TI payments, less TI, commissions and other costs.

    Operating expense recoveries and the building's operating costs are both left out.
    """
    flows = [(m, cf["base_rent"][m] + cf["amort_ti"][m]) for m in range(cf["months"])]
    for t, amount, _label, party in cf["upfront"]:
        if party == "landlord":
            flows.append((t, -amount))
    return flows


def _summarise(flows, months, rsf, rate):
    """Straight-line and discounted results per RSF per year for a flow list."""
    total = sum(a for _t, a in flows)
    years = months / 12.0
    straight = total / years / rsf
    pv = present_value(flows, rate)
    level = pv / annuity_due_factor(months, rate) * 12.0 / rsf
    return {
        "total_dollars": total,
        "present_value_dollars": pv,
        "straight_line_psf_yr": straight,
        "discounted_psf_yr": level,
    }


# --------------------------------------------------------------------------
# Public analysis
# --------------------------------------------------------------------------

def analyse(raw, landlord_rate, tenant_rate):
    """Analyse one proposal. Rates are effective annual rates, for example 0.08."""
    if landlord_rate is None or tenant_rate is None:
        raise InputError("both landlord_rate and tenant_rate are required; there is no default")
    p = normalise(raw)
    cf = cash_flows(p)
    rsf = p["rentable_sf"]
    n = cf["months"]
    years = n / 12.0

    contract_rent_total = sum(cf["base_rent"])
    free_value = 0.0
    for m in range(min(p["free_rent_months"], n)):
        if p["escalation_anchor"] == "rent_commencement":
            ry = 1
        else:
            ry = m // 12 + 1
        free_value += _rent_psf_for_year(p, ry) * rsf / 12.0

    landlord_net = _summarise(_view_flows(cf, "landlord"), n, rsf, landlord_rate)
    landlord_rent_only = _summarise(_rent_only_landlord_flows(cf), n, rsf, landlord_rate)
    tenant = _summarise(_view_flows(cf, "tenant"), n, rsf, tenant_rate)

    # Face rent: average contract base rent per RSF per year over the whole lease,
    # with free months counted at zero (the average is "after free rent").
    # Starting rent is the first-year rate before any abatement.
    starting_rent = _rent_psf_for_year(p, 1)
    face_avg_before_free = (contract_rent_total + free_value) / years / rsf
    face_avg_after_free = contract_rent_total / years / rsf

    notes = []
    if not p["commission_given"]:
        notes.append("No commission supplied: landlord NER is overstated by the commission.")
    if p["structure"] != "nnn" and p["opex_psf"] == 0:
        notes.append("opex_psf is 0 on a gross or base-year structure: landlord net results ignore operating costs.")
    if (p["ti_psf"] or p["amortized_ti_psf"]) and not p["tenant_fitout_cost_psf"]:
        notes.append("No tenant_fitout_cost_psf supplied: the tenant view cannot show the value of the TI allowance. "
                     "Supply the tenant's total fit-out cost so the allowance offsets it.")
    if p["tenant_fitout_cost_psf"] and p["ti_psf"] + p["amortized_ti_psf"] > p["tenant_fitout_cost_psf"]:
        notes.append("TI funding exceeds the stated fit-out cost: the excess is treated as unused in the tenant view.")
    if p["free_rent_position"] == "outside" and p["free_rent_months"]:
        notes.append("Free rent is outside the term: the lease runs %d months from possession (%d free + %d term)."
                     % (n, p["free_rent_months"], p["term_months"]))

    usf = p["usable_sf"]
    result = {
        "name": p["name"],
        "structure": p["structure"],
        "rentable_sf": rsf,
        "usable_sf": usf,
        "load_factor": p["load_factor_effective"],
        "lease_months": n,
        "starting_rent_psf": starting_rent,
        "face_average_rent_psf_before_free_rent": face_avg_before_free,
        "face_average_rent_psf_after_free_rent": face_avg_after_free,
        "free_rent_value_dollars": free_value,
        "commission_total_dollars": cf["commission_total"],
        "landlord_rate": landlord_rate,
        "tenant_rate": tenant_rate,
        "landlord_ner_rent_only": landlord_rent_only,
        "landlord_ner_net_of_opex": landlord_net,
        "tenant_occupancy_cost": tenant,
        "notes": notes,
    }
    if usf:
        result["tenant_occupancy_cost_per_usf"] = {
            "straight_line_psf_yr": tenant["total_dollars"] / years / usf,
            "discounted_psf_yr": tenant["discounted_psf_yr"] * rsf / usf,
        }
    return result


def _pull(r, key_path):
    v = r
    for k in key_path:
        v = v[k]
    return v


def rank(results, key_path, higher_is_better):
    """Return {name: rank} for results by a nested key such as ('landlord_ner_net_of_opex', 'discounted_psf_yr')."""
    ordered = sorted(results, key=lambda r: _pull(r, key_path), reverse=higher_is_better)
    return {r["name"]: i + 1 for i, r in enumerate(ordered)}


def _same(values, tol=1e-9):
    return all(abs(v - values[0]) <= tol for v in values)


def compare(proposals, landlord_rate, tenant_rate):
    """Analyse several proposals and rank them under both methods and both views.

    Landlord rankings are only meaningful when every proposal is for the same
    rentable area (a proposal and counterproposals for one space), so they are
    skipped otherwise. Tenant rankings use cost per usable square foot when every
    proposal carries the same usable_sf (the tenant's requirement), else cost per
    rentable square foot when the rentable areas match, else they are skipped.
    """
    if len(proposals) < 2:
        raise InputError("compare needs at least two proposals")
    results = [analyse(p, landlord_rate, tenant_rate) for p in proposals]
    names = [r["name"] for r in results]
    if len(set(names)) != len(names):
        raise InputError("proposal names must be unique")

    notes = []
    same_rsf = _same([r["rentable_sf"] for r in results])
    usf_all = all(r["usable_sf"] for r in results)
    same_usf = usf_all and _same([r["usable_sf"] for r in results])

    rankings = {}
    if same_rsf:
        rankings["landlord_straight_line"] = rank(results, ("landlord_ner_net_of_opex", "straight_line_psf_yr"), True)
        rankings["landlord_discounted"] = rank(results, ("landlord_ner_net_of_opex", "discounted_psf_yr"), True)
    else:
        notes.append("Rentable areas differ, so these are proposals for different space: landlord rankings skipped.")
    if same_usf:
        tenant_basis = "per usable SF"
        sl_key, d_key = ("tenant_occupancy_cost_per_usf", "straight_line_psf_yr"), ("tenant_occupancy_cost_per_usf", "discounted_psf_yr")
    elif same_rsf:
        tenant_basis = "per rentable SF"
        sl_key, d_key = ("tenant_occupancy_cost", "straight_line_psf_yr"), ("tenant_occupancy_cost", "discounted_psf_yr")
    else:
        tenant_basis = None
        notes.append("Tenant rankings skipped: give every proposal the same usable_sf (the tenant's requirement) to compare buildings.")
    if tenant_basis:
        rankings["tenant_straight_line"] = rank(results, sl_key, False)
        rankings["tenant_discounted"] = rank(results, d_key, False)

    flips = []
    if "landlord_straight_line" in rankings and rankings["landlord_straight_line"] != rankings["landlord_discounted"]:
        flips.append("landlord view: straight-line and discounted rankings differ")
    if tenant_basis and rankings["tenant_straight_line"] != rankings["tenant_discounted"]:
        flips.append("tenant view: straight-line and discounted rankings differ")
    return {"results": results, "rankings": rankings, "ranking_flips": flips,
            "tenant_ranking_basis": tenant_basis, "comparison_notes": notes}


def sensitivity(proposals, rates, view):
    """Rank proposals at several discount rates for one view ('landlord' or 'tenant')."""
    table = []
    for r in rates:
        out = compare(proposals, r, r)
        key = "landlord_discounted" if view == "landlord" else "tenant_discounted"
        values = {}
        for res in out["results"]:
            if view == "landlord":
                values[res["name"]] = res["landlord_ner_net_of_opex"]["discounted_psf_yr"]
            elif out["tenant_ranking_basis"] == "per usable SF":
                values[res["name"]] = res["tenant_occupancy_cost_per_usf"]["discounted_psf_yr"]
            else:
                values[res["name"]] = res["tenant_occupancy_cost"]["discounted_psf_yr"]
        table.append({"rate": r, "values": values, "ranking": out["rankings"].get(key)})
    return table


# --------------------------------------------------------------------------
# Worked example (illustrative inputs, not market data)
# --------------------------------------------------------------------------

EXAMPLES = {
    # One space, two proposals: a landlord proposal and a counterproposal that trades
    # a lower face rent for lighter concessions. Straight-line favors A; discounting
    # favors B at every rate above about 1.1 percent. Illustrative inputs, not market data.
    "counter": [
        {
            "name": "A: higher rent, heavy concessions",
            "rentable_sf": 10000, "term_months": 120, "structure": "nnn",
            "opex_psf": 0, "rent_psf": 46.00, "annual_escalation_pct": 0.03,
            "free_rent_months": 10, "ti_psf": 85.00, "commission_pct": 0.05,
            "tenant_fitout_cost_psf": 95.00,
        },
        {
            "name": "B: lower rent, light concessions",
            "rentable_sf": 10000, "term_months": 120, "structure": "nnn",
            "opex_psf": 0, "rent_psf": 39.00, "annual_escalation_pct": 0.03,
            "free_rent_months": 3, "ti_psf": 40.00, "commission_pct": 0.05,
            "tenant_fitout_cost_psf": 95.00,
        },
    ],
    # One tenant requirement (10,000 usable SF), two buildings with different
    # structures and load factors. Both quote the same first-year occupancy cost
    # per rentable SF, yet the cost per usable SF and total dollars differ.
    "buildings": [
        {
            "name": "Tower 1: base-year, 18% load",
            "usable_sf": 10000, "load_factor": 1.18, "term_months": 120,
            "structure": "base_year", "rent_psf": 46.00, "annual_escalation_pct": 0.03,
            "opex_psf": 15.00, "base_year_opex_psf": 15.00, "opex_growth_pct": 0.03,
            "free_rent_months": 6, "ti_psf": 70.00, "commission_pct": 0.05,
            "tenant_fitout_cost_psf": 95.00, "tenant_other_upfront_psf": 12.00,
        },
        {
            "name": "Building 2: NNN, 12% load",
            "usable_sf": 10000, "load_factor": 1.12, "term_months": 120,
            "structure": "nnn", "rent_psf": 31.00, "annual_escalation_pct": 0.03,
            "opex_psf": 15.00, "opex_growth_pct": 0.03,
            "free_rent_months": 3, "ti_psf": 45.00, "commission_pct": 0.05,
            "tenant_fitout_cost_psf": 95.00, "tenant_other_upfront_psf": 12.00,
        },
    ],
}


# --------------------------------------------------------------------------
# Text output
# --------------------------------------------------------------------------

def _money(x):
    return "{:,.0f}".format(x)


def _psf(x):
    return "{:,.2f}".format(x)


def _fmt_rank(d):
    if not d:
        return "not ranked"
    return ", ".join("%s = %d" % (k, v) for k, v in sorted(d.items(), key=lambda kv: kv[1]))


def format_compare(out):
    lines = []
    res = out["results"]
    rk = out["rankings"]
    w = max(len(r["name"]) for r in res)
    lines.append("LANDLORD VIEW (net of the building's operating expenses for the space), $ per RSF per year")
    lines.append("  %-*s  %13s  %12s  %12s" % (w, "Proposal", "Straight-line", "Discounted", "Headline NER"))
    for r in res:
        lines.append("  %-*s  %13s  %12s  %12s" % (
            w, r["name"],
            _psf(r["landlord_ner_net_of_opex"]["straight_line_psf_yr"]),
            _psf(r["landlord_ner_net_of_opex"]["discounted_psf_yr"]),
            _psf(r["landlord_ner_rent_only"]["straight_line_psf_yr"])))
    lines.append("  (Headline NER = straight-line, base rent less TI, commissions and free rent; ignores operating expenses.)")
    lines.append("  Rank straight-line (highest = 1): %s" % _fmt_rank(rk.get("landlord_straight_line")))
    lines.append("  Rank discounted (highest = 1):    %s" % _fmt_rank(rk.get("landlord_discounted")))
    lines.append("")
    lines.append("TENANT VIEW (rent + operating expense payments + own fit-out and move costs), $ per RSF per year")
    lines.append("  %-*s  %13s  %12s  %14s" % (w, "Proposal", "Straight-line", "Discounted", "Total, nominal"))
    for r in res:
        t = r["tenant_occupancy_cost"]
        lines.append("  %-*s  %13s  %12s  %14s" % (
            w, r["name"], _psf(t["straight_line_psf_yr"]), _psf(t["discounted_psf_yr"]),
            _money(t["total_dollars"])))
    if any(r.get("tenant_occupancy_cost_per_usf") for r in res):
        lines.append("  Per USABLE SF per year (straight-line / discounted):")
        for r in res:
            u = r.get("tenant_occupancy_cost_per_usf")
            if u:
                lines.append("    %-*s  %s / %s   (load factor %.3f)" % (
                    w, r["name"], _psf(u["straight_line_psf_yr"]), _psf(u["discounted_psf_yr"]),
                    r["load_factor"]))
    basis = out.get("tenant_ranking_basis")
    lines.append("  Rank straight-line (lowest cost = 1, %s): %s" % (basis or "n/a", _fmt_rank(rk.get("tenant_straight_line"))))
    lines.append("  Rank discounted (lowest cost = 1, %s):    %s" % (basis or "n/a", _fmt_rank(rk.get("tenant_discounted"))))
    lines.append("")
    lines.append("FACE TERMS")
    for r in res:
        lines.append("  %s: starting rent %s, average face rent %s before free rent / %s after, free rent worth $%s, commissions $%s, %d months"
                     % (r["name"], _psf(r["starting_rent_psf"]),
                        _psf(r["face_average_rent_psf_before_free_rent"]),
                        _psf(r["face_average_rent_psf_after_free_rent"]),
                        _money(r["free_rent_value_dollars"]),
                        _money(r["commission_total_dollars"]), r["lease_months"]))
    lines.append("")
    lines.append("Landlord rate %.2f%%, tenant rate %.2f%% (inputs, not recommendations)."
                 % (res[0]["landlord_rate"] * 100, res[0]["tenant_rate"] * 100))
    if out["ranking_flips"]:
        lines.append("RANKING FLIP: " + "; ".join(out["ranking_flips"]) + ".")
    elif rk:
        lines.append("Straight-line and discounted rankings agree at these rates.")
    for n in out.get("comparison_notes", []):
        lines.append("NOTE: " + n)
    for r in res:
        for note in r["notes"]:
            lines.append("NOTE (%s): %s" % (r["name"], note))
    return "\n".join(lines)


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def _load(path):
    if path == "-":
        data = json.load(sys.stdin)
    else:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    if isinstance(data, dict) and "proposals" in data:
        data = data["proposals"]
    if not isinstance(data, list):
        raise InputError("input must be a JSON list of proposals, or an object with a 'proposals' list")
    return data


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Net effective rent and occupancy cost calculator (standard library only).")
    sub = ap.add_subparsers(dest="cmd")

    c = sub.add_parser("compare", help="compare two or more proposals from a JSON file ('-' for stdin)")
    c.add_argument("file")
    c.add_argument("--landlord-rate", type=float, required=True, help="effective annual discount rate, landlord view")
    c.add_argument("--tenant-rate", type=float, required=True, help="effective annual discount rate, tenant view")
    c.add_argument("--json", action="store_true", help="print JSON instead of text")
    c.add_argument("--sensitivity", type=str, default="",
                   help="comma-separated rates to rerun the discounted ranking at, for example 0.05,0.08,0.10")

    e = sub.add_parser("example", help="run a built-in illustrative example: 'counter' (one space) or 'buildings' (one requirement)")
    e.add_argument("which", nargs="?", default="counter", choices=sorted(EXAMPLES))
    e.add_argument("--landlord-rate", type=float, default=0.08, help="illustrative default for the example only")
    e.add_argument("--tenant-rate", type=float, default=0.08, help="illustrative default for the example only")
    e.add_argument("--json", action="store_true")
    e.add_argument("--sensitivity", type=str, default="", help="comma-separated rates, for example 0.03,0.05,0.08,0.10")

    args = ap.parse_args(argv)
    if args.cmd is None:
        ap.print_help()
        return 2
    try:
        proposals = EXAMPLES[args.which] if args.cmd == "example" else _load(args.file)
        out = compare(proposals, args.landlord_rate, args.tenant_rate)
        if args.sensitivity:
            rates = [float(x) for x in args.sensitivity.split(",") if x.strip()]
            out["sensitivity_landlord"] = sensitivity(proposals, rates, "landlord")
            out["sensitivity_tenant"] = sensitivity(proposals, rates, "tenant")
    except (InputError, OSError, json.JSONDecodeError, ValueError) as exc:
        sys.stderr.write("error: %s\n" % exc)
        return 1
    if args.json:
        print(json.dumps(out, indent=2))
    else:
        print(format_compare(out))
        for key, label in (("sensitivity_landlord", "LANDLORD discounted NER"),
                           ("sensitivity_tenant", "TENANT discounted cost")):
            if key in out:
                print("")
                print("SENSITIVITY, %s by discount rate ($ per RSF per year)" % label)
                for row in out[key]:
                    vals = "  ".join("%s %s" % (k, _psf(v)) for k, v in row["values"].items())
                    print("  %5.2f%%  %s  | ranks: %s" % (row["rate"] * 100, vals, _fmt_rank(row["ranking"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
