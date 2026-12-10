"""Anchor profiles for the IncNav bands (very low < 25 ≤ low < 50 ≤ high < 75 ≤ very high).

The bands are IncNav conventions. This script shows what kind of national publication falls in each band: it builds
synthetic coding sheets for typical publishing practices and scores them with the published scorer
(score_coding_sheet_v2.py), the same code that gives Romania 47.2. Nothing here is fitted to Romania; the profiles are
written from the rules alone.

Output: rezultate_profiluri_ancora.json (next to this file).
Run:    python data/team4/analysis/v2/profiluri_ancora.py
"""
import csv
import importlib.util
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("scorer", os.path.join(HERE, "score_coding_sheet_v2.py"))
sc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sc)

TEMPLATE = [r for r in csv.DictReader(open(os.path.join(HERE, "coding_sheet_v2_RO_BG_PL_human_adjudicated.csv"), encoding="utf-8-sig"))
            if r["country"] == "RO" and r["record_type"] != "full_release"]
PER = {"S1": "monthly", "S2": "quarterly", "S3": "monthly", "S4": "annual", "S5": "monthly", "S6": "annual"}
NA = {("S5", "citizenship"), ("S6", "citizenship")}  # not applicable by definition (Ukraine-only TP, stateless)
DIMS = ("sex", "age", "citizenship", "location", "disability")


def sheet(published, structured, licence, lag_periods, regularity, breakdown, metadata, findability, coherent):
    """One synthetic country. lag_periods: delay in multiples of the periodicity threshold (1 = on time);
    breakdown / metadata / findability: 'yes', 'partial' or 'no' for every element; coherent: share of D6 slots within 2%."""
    rows = []
    thr = {"monthly": 30, "quarterly": 45, "annual": 90}
    n_pub = 0
    for r in TEMPLATE:
        r = dict(r, country="XX", evidence="synthetic profile", notes="")
        rt, it = r["record_type"], r["item"]
        if rt == "statistic":
            on = n_pub < published
            n_pub += on
            r.update(status="published" if on else "produced_not_published", published="1" if on else "0",
                     coverage_share="1", structured="1" if structured else "0", open_licence="1" if licence else "0",
                     periodicity=PER[it], lag_days=str(int(thr[PER[it]] * lag_periods)), regularity_share=str(regularity))
            for d in DIMS:
                r[d] = "n/a" if (it, d) in NA else breakdown
        elif rt == "metadata":
            r["code"] = metadata
        elif rt == "findability":
            r["code"] = findability
        elif rt == "d6_slot":
            r.update(status="checked", national_value="1000", reference_value="1000" if coherent >= 1 else "1100")
        rows.append(r)
    return rows


PROFILES = [
    ("nothing published nationally (data sent to Eurostat only)",
     dict(published=0, structured=False, licence=False, lag_periods=4, regularity=0, breakdown="no", metadata="no", findability="no", coherent=0)),
    ("two of six statistics, in PDF reports, late and irregular, little metadata",
     dict(published=2, structured=False, licence=False, lag_periods=2.5, regularity=0.25, breakdown="no", metadata="partial", findability="partial", coherent=0)),
    ("all six statistics, but only as PDF reports, late and irregular, no breakdowns",
     dict(published=6, structured=False, licence=False, lag_periods=2.5, regularity=0.5, breakdown="no", metadata="partial", findability="partial", coherent=0)),
    ("all six as PDF reports, on time and regular, totals only, documented",
     dict(published=6, structured=False, licence=False, lag_periods=1, regularity=1, breakdown="no", metadata="yes", findability="yes", coherent=1)),
    ("all six as open structured files, late (within 2× the deadline), totals only",
     dict(published=6, structured=True, licence=True, lag_periods=2, regularity=0.75, breakdown="no", metadata="partial", findability="partial", coherent=1)),
    ("all six as open structured files, on time, totals only, documented",
     dict(published=6, structured=True, licence=True, lag_periods=1, regularity=1, breakdown="no", metadata="yes", findability="yes", coherent=1)),
    ("all six as open structured files, on time, with every breakdown, documented",
     dict(published=6, structured=True, licence=True, lag_periods=1, regularity=1, breakdown="yes", metadata="yes", findability="yes", coherent=1)),
]


def main():
    out = {"metoda": "synthetic coding sheets scored with score_coding_sheet_v2.py; bands: very low < 25 ≤ low < 50 ≤ high < 75 ≤ very high; \"very high\" also needs D4 ≥ 25 (disaggregation floor)",
           "profiluri": []}
    for name, p in PROFILES:
        res = sc.score_country(sheet(**p))
        out["profiluri"].append({"profil": name, "parametri": p, "scor": res["score"], "categorie": sc.category(res["score"], res["components"]["D4"]),
                                 "indicatori": res["indicators"]})
        print(f"{res['score']:5.1f}  {sc.category(res['score'], res['components']['D4']):9s}  {name}")
    json.dump(out, open(os.path.join(HERE, "rezultate_profiluri_ancora.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
