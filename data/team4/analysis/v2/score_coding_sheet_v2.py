"""Score any country from a filled v2.2 coding sheet (CSV), without editing code.

Usage (from data/team4/):
    python analysis/v2/score_coding_sheet_v2.py analysis/v2/coding_sheet_v2_blank.csv          # after filling it in
    python analysis/v2/score_coding_sheet_v2.py analysis/v2/coding_sheet_v2_RO_BG_PL_ai_assisted.csv --check

The rules are those of methodology v2.2 (analysis/v2/metodologie_v2.py), restated here on the sheet's columns:
- D1 = 100 x sum over published statistics of max(coverage_share, 1 if a full_release row exists) / N
- D2 = 100 x sum of credit((structured + open_licence) / 2) / N
- D3 = 100 x sum of credit(0.5 x lag score + 0.5 x regularity_share) / N; lag score 1 / 2/3 / 1/3 / 0 at D, 2D, 3D days,
       D = 30 (monthly), 45 (quarterly), 90 (annual); no release in the window (lag blank, regularity 0) = 0
- D4 = 100 x sum of credit(mean of the applicable breakdowns: yes or protected 1, partial 0.5, no 0) / N
- D5 = 100 x mean of the 6 metadata codes; D7 = 100 x mean of the 5 findability codes (yes 1, partial 0.5, no 0)
- D6 = 100 x points over 6 fixed slots (S1, S2, S5 x 2 years): |difference| <= 2% = 1, <= 5% = 0.5, else 0;
       not_published or not_comparable = 0; not_checked = 0.5 (unknown)
- credit(q) = max(coverage_share x q(statistic row), q(full_release row)); unknown values (blank, or the word "unknown"
  in a breakdown, metadata, findability or coverage cell) = 0.5, and 0 or 1 for the bounds; a blank coverage_share = 1
- I1 = mean(D1, D7); I2 = mean(D2, D5, D6); I3 = mean(D3, D4); score = mean(I1, I2, I3)
- N = 6, or 7 where an S7 row (IDPs) is present; the core-6 score is then also reported.
With --check, the scores are compared with analysis/v2/rezultate_v2.json (written by metodologie_v2.py).
"""
import csv
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CORE = ["S1", "S2", "S3", "S4", "S5", "S6"]
DIMS = ["sex", "age", "citizenship", "location", "disability"]
META6 = ["pop", "concept", "period", "producer", "date", "method"]
FIND5 = ["link", "portal", "calendar", "stable_site", "stable_portal"]
TRI = {"yes": 1, "protected": 1, "partial": .5, "no": 0}
PRAG = {"monthly": 30, "quarterly": 45, "annual": 90}


def rh(x):
    """Round half up to one decimal, as the JavaScript engine does."""
    return math.floor(x * 10 + .5 + 1e-9) / 10


def num(v):
    v = (v or "").strip()
    return None if v in ("", "unknown") else float(v)


def tri(v, unknown):
    v = (v or "unknown").strip()
    return unknown if v == "unknown" else TRI[v]


def cov_of(r, unknown):
    """coverage_share: blank = the whole population (1); "unknown" = not established by the coders."""
    v = (r["coverage_share"] or "").strip()
    return unknown if v == "unknown" else 1 if v == "" else float(v)


def lag_score(d, D):
    return 1 if d <= D else 2 / 3 if d <= 2 * D else 1 / 3 if d <= 3 * D else 0


def timeliness(r, unknown):
    lag, reg = num(r["lag_days"]), num(r["regularity_share"])
    if lag is None and reg == 0:
        return 0.0
    if lag is None or reg is None:
        return unknown
    return .5 * lag_score(lag, PRAG[r["periodicity"]]) + .5 * reg


def breakdowns(r, unknown=.5):
    app = [d for d in DIMS if (r[d] or "").strip() != "n/a"]
    return sum(tri(r[d], unknown) for d in app) / len(app) if app else 0


def score_country(rows, unknown=.5, core6=False):
    stat = {r["item"]: r for r in rows if r["record_type"] == "statistic"}
    full = {r["item"]: r for r in rows if r["record_type"] == "full_release"}
    items = CORE + (["S7"] if ("S7" in stat and not core6) else [])
    N = len(items)
    pub = [k for k in items if num(stat[k]["published"]) == 1]

    def val(r, field):
        v = num(r[field])
        return unknown if v is None else v

    def credit(k, q):
        best = cov_of(stat[k], unknown) * q(stat[k])
        return max(best, q(full[k])) if k in full else best

    fmt = lambda r: (val(r, "structured") + val(r, "open_licence")) / 2
    tim = lambda r: timeliness(r, unknown)
    cov1 = lambda k: max(cov_of(stat[k], unknown), 1 if k in full else 0)
    code = {r["item"]: r["code"].strip() for r in rows if r["record_type"] in ("metadata", "findability")}
    slots = [r for r in rows if r["record_type"] == "d6_slot"]
    if len(slots) != 6:
        raise ValueError(f"{rows[0]['country']}: D6 needs exactly 6 slots, found {len(slots)}")
    d6 = 0.0
    for s in slots:
        st = s["status"].strip()
        if st == "checked":
            n, ref = num(s["national_value"]), num(s["reference_value"])
            d = abs((n - ref) / ref * 100)
            d6 += 1 if d <= 2 else .5 if d <= 5 else 0
        elif st == "not_checked":
            d6 += unknown
    D = {"D1": 100 * sum(cov1(k) for k in pub) / N,
         "D2": 100 * sum(credit(k, fmt) for k in pub) / N,
         "D3": 100 * sum(credit(k, tim) for k in pub) / N,
         "D4": 100 * sum(credit(k, lambda r: breakdowns(r, unknown)) for k in pub) / N,
         "D5": 100 * sum(tri(code[m], unknown) for m in META6) / 6,
         "D6": 100 * d6 / 6,
         "D7": 100 * sum(tri(code[f], unknown) for f in FIND5) / 5}
    D = {k: rh(v) for k, v in D.items()}
    I = {"I1": rh((D["D1"] + D["D7"]) / 2), "I2": rh((D["D2"] + D["D5"] + D["D6"]) / 3), "I3": rh((D["D3"] + D["D4"]) / 2)}
    return {"components": D, "indicators": I, "score": rh(sum(I.values()) / 3)}


D4_FLOOR = 25  # disaggregation floor: "very high" needs D4 >= 25 (EGRISS treats breakdowns as essential)


def category(x, d4=None):
    """IncNav band of a score. With D4 given, a score of 75 or more with D4 below the floor is capped at "high":
    the mean is compensatory, so open, timely totals with no breakdowns would otherwise reach "very high".
    The cap changes the band only, never the score."""
    if x >= 75 and d4 is not None and d4 < D4_FLOOR:
        return "high"
    return "very high" if x >= 75 else "high" if x >= 50 else "low" if x >= 25 else "very low"


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")))
    countries = sorted({r["country"] for r in rows if r["country"] and not r["country"].startswith("<")})
    out, ok = {}, True
    ref = json.load(open(os.path.join(HERE, "rezultate_v2.json"), encoding="utf-8"))["tari"] if "--check" in sys.argv else {}
    for c in countries:
        rc = [r for r in rows if r["country"] == c]
        res = score_country(rc)
        res["bounds_for_unknowns"] = [score_country(rc, 0)["score"], score_country(rc, 1)["score"]]
        if any(r["record_type"] == "statistic" and r["item"] == "S7" for r in rc):
            res["score_core6"] = score_country(rc, core6=True)["score"]
        res["category"] = category(res["score"], res["components"]["D4"])
        out[c] = res
        line = f"{c}: score {res['score']} ({res['category']}), unknowns {res['bounds_for_unknowns']} · {res['indicators']} · {res['components']}"
        if c in ref:
            same = ref[c]["scor"] == res["score"] and ref[c]["componente"] == res["components"]
            ok &= same
            line += "  [matches rezultate_v2.json]" if same else f"  [DIFFERS from rezultate_v2.json: {ref[c]['scor']} {ref[c]['componente']}]"
        print(line)
    dest = os.path.splitext(sys.argv[1])[0] + "_scores.json"
    json.dump(out, open(dest, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("written", os.path.relpath(dest))
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
