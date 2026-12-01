"""Compares regenerated JSON results with the archived ones (reproduction on the 24.11.2026 snapshot).
Usage: python compara_reproducere.py <old_folder> <new_folder> > report.json
Reports, for each file, the number of numeric values that are identical, different (relative tolerance 1e-6) and missing."""
import json
import math
import sys

OLD, NEW = sys.argv[1], sys.argv[2]
FILES = ["out/results.json", "statistica/rezultate.json", "eda/eda_rezultate.json", "ml/ml_rezultate.json", "nlp/nlp_rezultate.json",
         "tari/tari_rezultate.json", "validitate/validitate_rezultate.json", "accesibilitate/accesibilitate_rezultate.json"]


def flat(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from flat(v, f"{p}.{k}" if p else str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from flat(v, f"{p}[{i}]")
    else:
        yield p, o


rep = {}
for f in FILES:
    try:
        a = dict(flat(json.load(open(f"{OLD}/{f}", encoding="utf-8"))))
        b = dict(flat(json.load(open(f"{NEW}/{f}", encoding="utf-8"))))
    except FileNotFoundError as e:
        rep[f] = {"lipsa": str(e)}
        continue
    same, diff, miss = 0, [], []
    for k, v in a.items():
        if k not in b:
            miss.append(k)
            continue
        w = b[k]
        if isinstance(v, (int, float)) and isinstance(w, (int, float)) and not isinstance(v, bool):
            if (math.isnan(v) and math.isnan(w)) or abs(v - w) <= 1e-6 * max(1, abs(v)):
                same += 1
            else:
                diff.append({"cheie": k, "vechi": v, "nou": w})
        elif v == w:
            same += 1
        else:
            diff.append({"cheie": k, "vechi": str(v)[:80], "nou": str(w)[:80]})
    rep[f] = {"identice": same, "diferite": len(diff), "lipsa_in_nou": len(miss), "chei_noi": len(set(b) - set(a)), "exemple_diferente": diff[:25]}
print(json.dumps(rep, ensure_ascii=False, indent=1))
