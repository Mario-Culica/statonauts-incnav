"""Builds the human-adjudicated coding sheet from the final human codes of tasks E, V and P.

Input:  data/team4/analysis/v2/coding_sheet_v2_RO_BG_PL_ai_assisted.csv   the AI-assisted sheet (starting point)
        validare/rezultate/coduri_finale_umane.json                     written by aplica_adjudecare.py
Output: data/team4/analysis/v2/coding_sheet_v2_RO_BG_PL_human_adjudicated.csv  (read by metodologie_v2.py)
        validare/rezultate/fisa_umana_schimbari.json                    every cell changed, with the item behind it

Run:  python validare/aplica_adjudecare.py && python validare/fisa_din_coduri_umane.py

Where a human code exists for a cell, it replaces the AI-assisted code. The conversion rules:
- coverage: whole population = 1; part of it = the measured share if the sheet has one below 1, else 0.5;
  another concept (a flow instead of a stock) = 0; unknown = "unknown" (0.5 in the score, with bounds 0 and 1).
- licence: open licence declared = 1; none = 0; unknown = blank.
- breakdowns, metadata, findability: da = yes, parțial = partial, nu = no, nu se aplică = n/a,
  necunoscut and temporar inaccesibil = unknown.
- lag and regularity are coded in classes. The sheet keeps its measured value when it falls in the human class
  (the class decides the lag score anyway); otherwise it takes a value inside the class: lag 1, 1.5, 2.5 or 3 periods
  plus 30 days; regularity 1, 0.75, 0.5 or 0.125 (the lower edge of "at least three quarters", the middle of the others).
  "No release in the window" = lag blank and regularity 0; unknown = blank.
- channel levels (tasks E and P): a statistic is published if any channel has level 1 or more, structured if any has 2 or
  more. A statistic that only a human found (a PDF) gets coverage 1, structured 0 and unknown licence, timeliness and
  breakdowns, since the humans did not code those.
- Task V checked Romania's stateless statistic (S6) on the 2021 census table; the score uses INS TEMPO POP105B, which task E
  confirmed as structured and complete (E-S6-INS_TEMPO). The V codes for RO S6 are therefore reported, not applied.
- Country-level D4 items of tasks E and P are not applied: task V codes the same breakdowns statistic by statistic.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).absolute().parent.parent
V2 = ROOT / "data" / "team4" / "analysis" / "v2"
SRC = V2 / "coding_sheet_v2_RO_BG_PL_ai_assisted.csv"
DST = V2 / "coding_sheet_v2_RO_BG_PL_human_adjudicated.csv"
FINAL = json.loads((ROOT / "validare" / "rezultate" / "coduri_finale_umane.json").read_text(encoding="utf-8"))

TRI = {"da (1)": "yes", "parțial (0,5)": "partial", "nu (0)": "no", "nu se aplică": "n/a", "necunoscut": "unknown",
       "temporar inaccesibil": "unknown"}
D4COL = {"sex": "sex", "age": "age", "cit": "citizenship", "loc": "location", "dis": "disability"}
PER = {"monthly": 30, "quarterly": 45, "annual": 90}
SKIP = {("RO", "S6"): "task V checked the 2021 census table; the score uses INS TEMPO POP105B (task E: structured, complete)"}

rows = list(csv.DictReader(open(SRC, encoding="utf-8-sig")))
FIELDS = list(rows[0].keys())
changes, notes = [], []


def row(c, rt, item):
    for r in rows:
        if (r["country"], r["record_type"], r["item"]) == (c, rt, item):
            return r
    return None


def put(r, col, val, why):
    a, b = num(r[col]), num(val)
    if r[col] != val and not (a is not None and b is not None and a == b):
        changes.append({"tara": r["country"], "rand": f'{r["record_type"]} {r["item"]}', "coloana": col, "inainte": r[col], "dupa": val, "item": why})
        r[col] = val


def num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def lag_value(code, cur, D):
    lo_hi = [(0, D), (D + 1, 2 * D), (2 * D + 1, 3 * D), (3 * D + 1, 10 ** 6)]
    labels = [f"≤ {D} de zile", f"{D + 1}–{2 * D} de zile", f"{2 * D + 1}–{3 * D} de zile", f"peste {3 * D} de zile"]
    if code not in labels:
        return None
    k = labels.index(code)
    if cur is not None and lo_hi[k][0] <= cur <= lo_hi[k][1]:
        return cur
    return [D, 1.5 * D, 2.5 * D, 3 * D + 30][k]


def reg_value(code, cur):
    cls = {"toate perioadele": (1, 1, 1), "cel puțin trei sferturi": (.75, .999999, .75),
           "între un sfert și trei sferturi": (.25, .749999, .5), "sub un sfert": (1e-9, .249999, .125), "niciuna": (0, 0, 0)}
    lo, hi, rep = cls[code]
    return cur if cur is not None and lo <= cur <= hi else rep


def fmt(x):
    return "" if x is None else (str(int(x)) if float(x).is_integer() else repr(float(x)))


# --- task V: per-statistic codes
for item, v in sorted(FINAL.items()):
    if v["sarcina"] != "V":
        continue
    _, c, s, field = item.split("-")
    code = v["cod"]
    if (c, s) in SKIP:
        notes.append(f"{item} = {code}: reported, not applied ({SKIP[(c, s)]})")
        continue
    r = row(c, "statistic", s)
    if field == "cov":
        cur = num(r["coverage_share"])
        val = {"toată populația statisticii": "1", "alt concept (de ex. flux în loc de stoc)": "0", "necunoscut": "unknown"}.get(code)
        if val is None:  # part of the population
            val = fmt(cur) if cur is not None and cur < 1 else "0.5"
        put(r, "coverage_share", val, item)
    elif field == "lic":
        put(r, "open_licence", {"da, licență deschisă declarată": "1", "nu, nicio licență deschisă": "0"}.get(code, ""), item)
    elif field in D4COL:
        put(r, D4COL[field], TRI[code], item)
    elif field == "lag":
        if code == "nicio publicare în fereastră":
            put(r, "lag_days", "", item); put(r, "regularity_share", "0", item)
        elif code == "necunoscut":
            put(r, "lag_days", "", item)
        else:
            put(r, "lag_days", fmt(lag_value(code, num(r["lag_days"]), PER[r["periodicity"]])), item)
    elif field == "reg":
        put(r, "regularity_share", "" if code == "necunoscut" else fmt(reg_value(code, num(r["regularity_share"]))), item)

# --- tasks E (Romania) and P (Bulgaria, Poland): channel levels, metadata, findability
levels = {}
for item, v in FINAL.items():
    if v["sarcina"] not in "EP":
        continue
    parts = item.split("-")
    c = "RO" if v["sarcina"] == "E" else parts[1]
    key, sub = (parts[1], parts[2]) if v["sarcina"] == "E" else (parts[2], parts[3])
    code = v["cod"]
    if key in ("D5", "D7"):
        rt = "metadata" if key == "D5" else "findability"
        r = row(c, rt, sub)
        if r is not None:  # D5 'licence' and D7 'nso' are not scored items
            put(r, "code", TRI[code], item)
    elif key.startswith("S"):
        lvl = int(code[0]) if code[:1].isdigit() else None
        levels.setdefault((c, key), []).append((lvl, item))

for (c, s), lv in sorted(levels.items()):
    r = row(c, "statistic", s)
    best = max((x for x, _ in lv if x is not None), default=None)
    why = ", ".join(i for _, i in lv)
    if best is None or (best == 0 and r["published"] == "0"):
        continue
    if best >= 1 and r["published"] != "1":
        put(r, "published", "1", why); put(r, "status", "published", why)
        put(r, "coverage_share", "1", why); put(r, "structured", "1" if best >= 2 else "0", why)
        put(r, "open_licence", "", why); put(r, "lag_days", "", why); put(r, "regularity_share", "", why)
        for col in D4COL.values():
            put(r, col, "n/a" if (col == "citizenship" and s in ("S5", "S6")) else "unknown", why)
    elif best == 0 and r["published"] == "1":
        notes.append(f"{c} {s}: every human channel code is 0 but the sheet has a release ({why}); left as published, check")
    elif r["published"] == "1" and best >= 2 and r["structured"] != "1" and not row(c, "full_release", s):
        put(r, "structured", "1", why)

# the note of RO S5 said "citizenship does not apply"; the adjudication coded it "no" (no breakdown), so the note follows
for r in rows:
    if r["record_type"] == "statistic" and r["country"] == "RO" and r["item"] == "S5" and r["citizenship"] == "no":
        for f in ("evidence", "notes"):
            r[f] = r[f].replace("cetățenia nu se aplică", "fără defalcare pe cetățenie (adjudecare 08.12.2026: «nu», nu «nu se aplică»)")
w = csv.DictWriter(open(DST, "w", encoding="utf-8", newline=""), FIELDS)
w.writeheader()
w.writerows(rows)
(ROOT / "validare" / "rezultate" / "fisa_umana_schimbari.json").write_text(
    json.dumps({"schimbari": changes, "note": notes}, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(changes)} cells changed; written {DST.relative_to(ROOT)}")
for x in changes:
    print(f'  {x["tara"]} {x["rand"]:22} {x["coloana"]:16} {x["inainte"]!r:>10} -> {x["dupa"]!r:10} ({x["item"]})')
for n in notes:
    print("  note:", n)
