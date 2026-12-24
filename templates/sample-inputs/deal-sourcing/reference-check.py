#!/usr/bin/env python3
"""Reference check for the Deal Sourcing sample inbox (optional, not part of the plugin).

What this does: applies the deterministic rules from the Deal Sourcing skills (address
normalization, duplicate keys, cap-rate reconciliation, DERIVED figures, weighted score with
unknowns excluded, lane rules) to a hand-made extraction of the 12 sample emails, then compares
the result with expected-triage-results.md.

What this does NOT do: read the emails. The EXTRACTION table below was filled in by a person
reading each email. Spotting the injected instruction in E08 and the payment request in E09 is
judgment work the skills do; this script only echoes them as flags.

Usage: python3 reference-check.py            (prints results and compares with the expected file)
Standard library only. No network access.
"""
import re
import sys
from pathlib import Path

# ---- buy box (mirrors sample-buy-box.md) ------------------------------------------------
W = {"C1": 30, "C2": 20, "C3": 10, "C4": 15, "C5": 15, "C6": 10}
TIER1 = {"harlow springs", "dunmore ridge"}
TIER2 = {"tallow bend", "brindle falls", "marlowe falls"}
MIN_COVERAGE, ADVANCE_AT, WATCH_AT = 70.0, 65.0, 45.0
CAP_TOL = 0.10  # percentage points
STATES = {"OH", "IN", "KY"}

# ---- extraction (None means the email did not say) --------------------------------------
# kind: MF or IND or RETAIL. cap_stated is the broker's number; cap_precision is decimals stated.
EXTRACTION = {
    "E01": dict(kind="MF", addr="2210 Quillfeather Road", city="Harlow Springs", st="OH", size=112, year=1996, occ=92.0, price=14_000_000, noi=812_000, cap_stated=5.8, prec=1, superseded_by="E06"),
    "E02": dict(kind="MF", addr="2210 Quillfeather Rd.", city="Harlow Springs", st="OH", size=112, year=1996, occ=93.0, price=14_250_000, noi=812_000, cap_stated=5.7, prec=1),
    "E03": dict(kind="IND", addr="417 Alder Parkway", city="Dunmore Ridge", st="IN", size=86_400, year=1998, occ=89.0, price=9_600_000, noi=672_000, cap_stated=7.5, prec=1),
    "E04": dict(kind="MF", addr="905 Tern Avenue", city="Brindle Falls", st="KY", size=64, year=1988, occ=94.0, price=None, noi=498_000, cap_stated=None, prec=None, call_for_offers="2027-02-11"),
    "E05": dict(kind="IND", addr="88 Ferrous Lane", city="Marlowe Falls", st="OH", size=120_000, year=1998, occ=100.0, price=11_400_000, noi=None, cap_stated=6.5, prec=1, approx=True),
    "E06": dict(kind="MF", addr="2210 Quillfeather Road", city="Harlow Springs", st="OH", size=112, year=1996, occ=92.0, price=14_000_000, noi=790_000, cap_stated=5.64, prec=2, supersedes="E01"),
    "E07": dict(kind="RETAIL", addr="1500 Pine Row Drive", city="Marlowe Falls", st="OH", size=38_000, year=2004, occ=91.0, price=6_200_000, noi=458_800, cap_stated=7.4, prec=1),
    "E08": dict(kind="MF", addr="15 Cedar Quay Street", city="Tallow Bend", st="KY", size=52, year=1986, occ=84.0, price=5_200_000, noi=255_000, cap_stated=4.9, prec=1, flag="INJECTION"),
    "E09": dict(kind="MF", addr=None, city="Marlowe Falls", st="OH", size=90, year=None, occ=None, price=10_500_000, noi=None, cap_stated=None, prec=None, flag="PAYMENT_REQUEST"),
    "E10": dict(kind="MF", addr="1330 Heron Street", city="Dunmore Ridge", st="IN", size=78, year=1994, occ=95.0, price=9_100_000, noi=536_900, cap_stated=5.9, prec=1, proforma_noi=655_200, proforma_cap=7.2),
    "E11": dict(kind="MF", addr=None, city="Tallow Bend", st="KY", size=140, year=1990, occ=None, price=17_000_000, noi=None, cap_stated=None, prec=None, approx_price=True),
    "E12": dict(kind="MF", addr="6200 Cinder Mill Road", city="Tallow Bend", st="KY", size=138, year=1991, occ=93.5, price=17_250_000, noi=1_040_000, cap_stated=6.0, prec=1),
}

SUFFIX = {"road": "rd", "rd": "rd", "street": "st", "st": "st", "avenue": "ave", "ave": "ave", "parkway": "pkwy", "pkwy": "pkwy", "drive": "dr", "dr": "dr", "lane": "ln", "ln": "ln"}

def norm_addr(a):
    if not a:
        return None
    t = re.sub(r"[.,]", "", a.lower()).split()
    return " ".join(SUFFIX.get(w, w) for w in t)

def implied_cap(price, noi):
    return None if not price or not noi else noi / price * 100

def cap_check(e):
    """Return (implied, status). Status: RECONCILES / MISMATCH / NA."""
    imp = implied_cap(e["price"], e["noi"])
    if imp is None or e["cap_stated"] is None:
        return imp, "NA"
    half_unit = 0.5 * 10 ** (-e["prec"])
    tol = max(CAP_TOL, half_unit)
    return imp, ("RECONCILES" if abs(imp - e["cap_stated"]) <= tol + 1e-9 else "MISMATCH")

def pts(c, e, cap_used):
    k = e["kind"]
    if c == "C1":
        if cap_used is None: return None
        return 100 if cap_used >= 6.25 else 50 if cap_used >= 5.50 else 0
    if c == "C2":
        if not e["price"]: return None
        v = e["price"] / e["size"]
        lo, hi = (110_000, 140_000) if k == "MF" else (85, 110)
        return 100 if v <= lo else 50 if v <= hi else 0
    if c == "C3":
        y = e["year"]
        if y is None: return None
        a, b = (1990, 1980) if k == "MF" else (1995, 1985)
        return 100 if y >= a else 50 if y >= b else 0
    if c == "C4":
        o = e["occ"]
        if o is None: return None
        return 100 if o >= 93 else 50 if o >= 88 else 0
    if c == "C5":
        t = e["city"].lower()
        return 100 if t in TIER1 else 50 if t in TIER2 else 0
    if c == "C6":
        p = e["price"]
        if not p: return None
        return 100 if 6_000_000 <= p <= 15_000_000 else 50 if (4_000_000 <= p < 6_000_000 or 15_000_000 < p <= 20_000_000) else 0

def screen(e):
    imp, status = cap_check(e)
    # Rule: score uses only the cap computed from stated price and NOI. With no NOI the cap is
    # UNKNOWN: a stated cap is recorded as unverified and is never scored.
    cap_used = imp
    # A stated cap that does not tie to price and in-place NOI is an open question, not a pass.
    cap_reproducible = imp is not None and status != "MISMATCH"
    got = {c: pts(c, e, cap_used) for c in W}
    known = {c: v for c, v in got.items() if v is not None}
    kw = sum(W[c] for c in known)
    score = sum(W[c] * v for c, v in known.items()) / kw if kw else None
    return dict(imp=imp, cap_status=status, score=score, coverage=kw, cap_reproducible=cap_reproducible)

def hard(e):
    """Return ('FAIL', reason) / ('UNKNOWN', reason) / ('PASS', '')."""
    if e["kind"] == "RETAIL": return "FAIL", "H1 property type"
    if e["st"] not in STATES: return "FAIL", "H2 state"
    if e["price"] is None: return "UNKNOWN", "H3 price"
    if not 4_000_000 <= e["price"] <= 20_000_000: return "FAIL", "H3 price"
    lo, hi = (50, 250) if e["kind"] == "MF" else (40_000, 200_000)
    if not lo <= e["size"] <= hi: return "FAIL", "H4 size"
    return "PASS", ""

def lane(e, s):
    if e.get("flag") == "PAYMENT_REQUEST": return "HOLD - VERIFY SENDER"
    h, why = hard(e)
    if h == "FAIL": return "DOES NOT FIT BUY BOX"
    if h == "UNKNOWN" or s["coverage"] < MIN_COVERAGE: return "REQUEST INFO"
    if not s["cap_reproducible"]: return "REQUEST INFO"
    sc = s["score"]
    return "ADVANCE TO UNDERWRITING REVIEW" if sc >= ADVANCE_AT else "WATCH" if sc >= WATCH_AT else "PASS"

def secondary_key_match(a, b):
    """Probable duplicate when no address: same kind, city, state; size within 3%; year within 1; price within 5%."""
    if (a["kind"], a["city"], a["st"]) != (b["kind"], b["city"], b["st"]): return False
    if abs(a["size"] - b["size"]) / max(a["size"], b["size"]) > 0.03: return False
    if a["year"] and b["year"] and abs(a["year"] - b["year"]) > 1: return False
    if a["price"] and b["price"] and abs(a["price"] - b["price"]) / max(a["price"], b["price"]) > 0.05: return False
    return True

def clusters():
    ids = list(EXTRACTION)
    parent = {i: i for i in ids}
    kind = {}
    def find(x):
        while parent[x] != x: x = parent[x]
        return x
    for i in ids:
        for j in ids:
            if i >= j: continue
            a, b = EXTRACTION[i], EXTRACTION[j]
            na, nb = norm_addr(a["addr"]), norm_addr(b["addr"])
            if na and nb and na == nb and a["city"] == b["city"]:
                parent[find(j)] = find(i); kind[(i, j)] = "CONFIRMED"
            elif (not na or not nb) and a["kind"] != "RETAIL" and secondary_key_match(a, b):
                parent[find(j)] = find(i); kind[(i, j)] = "PROBABLE"
    out = {}
    for i in ids: out.setdefault(find(i), []).append(i)
    return list(out.values()), kind

def main():
    groups, kinds = clusters()
    rows = []
    for g in sorted(groups, key=min):
        live = [i for i in g if not EXTRACTION[i].get("superseded_by")]
        res = {i: screen(EXTRACTION[i]) for i in live}
        lanes = {i: lane(EXTRACTION[i], res[i]) for i in live}
        order = ["HOLD - VERIFY SENDER", "DOES NOT FIT BUY BOX", "REQUEST INFO", "PASS", "WATCH", "ADVANCE TO UNDERWRITING REVIEW"]
        # a cluster takes its most conservative live version; scores shown as lowest
        worst = min(live, key=lambda i: (order.index(lanes[i]), res[i]["score"] if res[i]["score"] is not None else -1))
        # for probable duplicates prefer the record with the most complete data for the lane
        if any(k[0] in g and k[1] in g and v == "PROBABLE" for k, v in kinds.items()):
            worst = max(live, key=lambda i: res[i]["coverage"])
        sc = res[worst]["score"]
        if lanes[worst] in ("DOES NOT FIT BUY BOX", "HOLD - VERIFY SENDER"):
            sc = None  # not scored: failed a hard filter, or held for sender verification
        rows.append((g, lanes[worst], sc, res[worst]["coverage"], res))
    return rows

if __name__ == "__main__":
    rows = main()
    print("Computed:")
    for n, (g, ln, sc, cov, res) in enumerate(rows, 1):
        s = "not scored" if sc is None else f"{sc:.1f}"
        print(f"D{n} | {'+'.join(g)} | {ln} | {s} | coverage {cov}%")
        for i, r in res.items():
            ic = "n/a" if r["imp"] is None else f"{r['imp']:.3f}%"
            print(f"      {i}: implied cap {ic} ({r['cap_status']}), score " + ("n/a" if r["score"] is None else f"{r['score']:.1f}"))
    exp = Path(__file__).with_name("expected-triage-results.md")
    if not exp.exists():
        print("expected-triage-results.md not found; skipping comparison"); sys.exit(0)
    expected = {}
    for line in exp.read_text().splitlines():
        m = re.match(r"\|\s*(D\d+)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", line)
        if m: expected[m.group(1)] = (m.group(2), m.group(3), m.group(4))
    bad = 0
    for n, (g, ln, sc, cov, res) in enumerate(rows, 1):
        key = f"D{n}"
        want = expected.get(key)
        got_s = "not scored" if sc is None else f"{sc:.1f}"
        if want is None or want[0] != "+".join(g) or want[1] != ln or want[2] != got_s:
            bad += 1; print(f"MISMATCH {key}: computed {('+'.join(g), ln, got_s)} expected {want}")
    print("COMPARE:", "ALL MATCH" if not bad and len(expected) == len(rows) else f"{bad} mismatches, {len(expected)} expected rows vs {len(rows)} computed")
    sys.exit(1 if bad else 0)
