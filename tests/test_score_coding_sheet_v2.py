"""Checks the coding-sheet scorer against the v2.2 engine, and on two synthetic countries.
Run from the repository root: python tests/test_score_coding_sheet_v2.py"""
import csv
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V2 = os.path.join(ROOT, "data", "team4", "analysis", "v2")
sys.path.insert(0, V2)
if os.name == "nt":  # Windows: paths over 260 characters need the \\?\ form
    V2 = "\\\\?\\" + os.path.abspath(V2)
from score_coding_sheet_v2 import CORE, FIND5, META6, category, score_country  # noqa: E402

# the sheet the scores use since 09.12.2026: AI-assisted codes replaced by the two coders' adjudicated codes
rows = list(csv.DictReader(open(os.path.join(V2, "coding_sheet_v2_RO_BG_PL_human_adjudicated.csv"), encoding="utf-8-sig")))
ref = json.load(open(os.path.join(V2, "rezultate_v2.json"), encoding="utf-8"))["tari"]
fails = 0
for c in ("RO", "BG", "PL"):
    rc = [r for r in rows if r["country"] == c]
    got = score_country(rc)
    ok = got["score"] == ref[c]["scor"] and got["components"] == ref[c]["componente"] \
        and [score_country(rc, 0)["score"], score_country(rc, 1)["score"]] == list(ref[c]["limite_necunoscute"].values())
    print(("PASS" if ok else "FAIL"), c, got["score"], "vs", ref[c]["scor"])
    fails += not ok

# the earlier AI-assisted sheet still scores as published before the human check (kept for the record)
ai = list(csv.DictReader(open(os.path.join(V2, "coding_sheet_v2_RO_BG_PL_ai_assisted.csv"), encoding="utf-8-sig")))
for c, want in (("RO", 45.8), ("BG", 43.0), ("PL", 68.3)):
    got = score_country([r for r in ai if r["country"] == c])["score"]
    print(("PASS" if got == want else "FAIL"), c, "AI-assisted sheet", got)
    fails += got != want

# a coverage coded "unknown" by the coders takes 0.5, and 0 or 1 for the bounds
u = [dict(r) for r in rows if r["country"] == "PL"]
for r in u:
    if r["record_type"] == "statistic" and r["item"] == "S1":
        r["coverage_share"] = "unknown"
lo, mid, hi = (score_country(u, x)["score"] for x in (0, .5, 1))
print(("PASS" if lo <= mid <= hi and lo < hi else "FAIL"), "unknown coverage bounds", lo, mid, hi)
fails += not (lo <= mid <= hi and lo < hi)

cols = rows[0].keys()


def synthetic(perfect):
    out = []
    blank = dict.fromkeys(cols, "")
    for s, per in zip(CORE, ["monthly", "quarterly", "monthly", "annual", "monthly", "annual"]):
        r = dict(blank, record_type="statistic", country="X", item=s, periodicity=per)
        if perfect:
            r.update(published="1", coverage_share="1", structured="1", open_licence="1", lag_days="1", regularity_share="1",
                     sex="yes", age="yes", citizenship="yes", location="yes", disability="yes")
        else:
            r.update(published="0")
        out.append(r)
    for m in META6:
        out.append(dict(blank, record_type="metadata", country="X", item=m, code="yes" if perfect else "no"))
    for f in FIND5:
        out.append(dict(blank, record_type="findability", country="X", item=f, code="yes" if perfect else "no"))
    for s in ("S1 2024", "S1 2025", "S2 2024", "S2 2025", "S5 2024", "S5 2025"):
        out.append(dict(blank, record_type="d6_slot", country="X", item=s, status="checked" if perfect else "not_published",
                        national_value="100" if perfect else "", reference_value="100" if perfect else ""))
    return out


for name, perfect, expected in (("perfect country", True, 100.0), ("empty country", False, 0.0)):
    got = score_country(synthetic(perfect))["score"]
    print(("PASS" if got == expected else "FAIL"), name, got)
    fails += got != expected
# disaggregation floor: open, timely, documented totals with no breakdowns score >= 75 but stay "high"
totals = synthetic(True)
for r in totals:
    if r["record_type"] == "statistic":
        r.update(sex="no", age="no", citizenship="no", location="no", disability="no")
res = score_country(totals)
band = category(res["score"], res["components"]["D4"])
ok = res["score"] >= 75 and res["components"]["D4"] < 25 and band == "high" and category(res["score"]) == "very high"
print(("PASS" if ok else "FAIL"), "disaggregation floor", res["score"], band)
fails += not ok
sys.exit(1 if fails else 0)
