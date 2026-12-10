"""Task A, checked by two professors from the University of Bucharest, Marian Necula and Viorel Mihăilă (annotator C): which sentences are statistical statements,
and how well the Data Use rule (data_use_rules.is_stat) finds them.

Run from the repository root:  python validare/calculeaza_A_profesor.py
Reads   validare/adnotari/C.json, validare/date/itemi_A.json, validare/date/referinta_A.json
Writes  validare/rezultate/A_profesor_vs_regula.json
Training items are excluded; "Nesigur" (unsure) answers are left out of precision and recall.
"""
import collections
import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "data", "team4", "analysis"))
from data_use_rules import is_stat  # noqa: E402


def wilson(k, n, z=1.96):
    if n == 0:
        return [0.0, 0.0]
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(max(0.0, c - h), 3), round(min(1.0, c + h), 3)]


def load(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as fh:
        return json.load(fh)


C = load("validare/adnotari/C.json")["raspunsuri"]
ITEMS = {i["id"]: i for i in load("validare/date/itemi_A.json")}
REF = load("validare/date/referinta_A.json")

items = []
for iid, a in C.items():
    if a.get("sarcina") != "A" or a.get("set") == "antrenament":
        continue
    it = ITEMS[iid]
    v = a["v"]
    items.append({"id": iid, "set": a["set"], "limba": it["limba"], "strat": it.get("strat", ""),
                  "document": it["document"], "raspuns": v["raspuns"],
                  "populatie": v.get("populatie") if v["raspuns"] == "Da" else None,
                  "motiv_nu": v.get("motiv_nu") if v["raspuns"] == "Nu" else None,
                  "regula": bool(is_stat(it["text"])),
                  "model_nlp": bool(REF.get(iid, {}).get("model_a_extras_afirmatie"))})


def confusion(sub):
    dec = [i for i in sub if i["raspuns"] in ("Da", "Nu")]
    tp = sum(i["raspuns"] == "Da" and i["regula"] for i in dec)
    fp = sum(i["raspuns"] == "Nu" and i["regula"] for i in dec)
    fn = sum(i["raspuns"] == "Da" and not i["regula"] for i in dec)
    tn = sum(i["raspuns"] == "Nu" and not i["regula"] for i in dec)
    pos = tp + fn
    return {"n": len(dec), "statistical_per_professor": pos, "TP": tp, "FP": fp, "FN": fn, "TN": tn,
            "precision": round(tp / (tp + fp), 3) if tp + fp else None,
            "recall": round(tp / pos, 3) if pos else None, "recall_95ci": wilson(tp, pos)}


ans = collections.Counter(i["raspuns"] for i in items)
dec = ans["Da"] + ans["Nu"]
out = {
    "note": ("Annotator C (two professors from the University of Bucharest, Marian Necula and Viorel Mihăilă) coded lab task A blind (the rule's and model's answers are shown only after locking), "
             "7 Dec 2026, 'essential' volume; answers corrected on 9 Dec 2026. Training items excluded. "
             "One annotator file: no agreement between two independent coders for task A."),
    "coded": len(items),
    "by_set": dict(collections.Counter(i["set"] for i in items)),
    "answers": dict(ans),
    "share_statistical": round(ans["Da"] / dec, 3),
    "share_statistical_95ci": wilson(ans["Da"], dec),
    "reasons_not_statistical": dict(collections.Counter(i["motiv_nu"] for i in items if i["motiv_nu"]).most_common()),
    "population_of_statistical": dict(collections.Counter(i["populatie"] for i in items if i["populatie"]).most_common()),
    "data_use_rule_all": confusion(items),
    "data_use_rule_romanian": confusion([i for i in items if i["limba"] == "ro"]),
    "data_use_rule_english": confusion([i for i in items if i["limba"] == "en"]),
    "rule_misses_romanian_by_population": dict(collections.Counter(
        i["populatie"] for i in items if i["limba"] == "ro" and i["raspuns"] == "Da" and not i["regula"]).most_common()),
    "nlp_extractor": {"extracted": sum(i["model_nlp"] for i in items),
                      "note": ("nlp.py extracts only asylum-application and temporary-protection counts; it extracted none of "
                               "the 111 task A sentences, so it cannot be scored on them.")},
    "items": items,
}
with open(os.path.join(ROOT, "validare/rezultate/A_profesor_vs_regula.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
r = out["data_use_rule_all"]
print(f"coded {out['coded']}: {dict(ans)}; statistical {ans['Da']}/{dec} = {out['share_statistical']:.1%} {out['share_statistical_95ci']}")
print(f"rule: precision {r['TP']}/{r['TP'] + r['FP']}, recall {r['TP']}/{r['statistical_per_professor']} = {r['recall']}; "
      f"RO {out['data_use_rule_romanian']['TP']}/{out['data_use_rule_romanian']['statistical_per_professor']}, "
      f"EN {out['data_use_rule_english']['TP']}/{out['data_use_rule_english']['statistical_per_professor']}")
