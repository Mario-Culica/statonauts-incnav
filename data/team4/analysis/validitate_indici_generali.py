"""Agreement of ranking with general open-data indices (three hand-coded countries).

Reads validitate/V2_indici_generali_surse.csv (values copied from the public sources named in each row,
with the access date) and v2/rezultate_v2.json. Writes validitate/V2_indici_generali.json.

With three countries this is an agreement of ranking (how many of the 3 country pairs are ordered the
same way), not a statistical correlation. Run from data/team4/analysis: python validitate_indici_generali.py
"""
import csv, itertools, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "validitate", "V2_indici_generali_surse.csv")
RES = os.path.join(HERE, "v2", "rezultate_v2.json")
OUT = os.path.join(HERE, "validitate", "V2_indici_generali.json")
C = ["PL", "RO", "BG"]


def order(v):
    return sorted(C, key=lambda c: -v[c])


def pairs_agree(a, b):
    ok = [f"{x}-{y}" for x, y in itertools.combinations(C, 2) if (a[x] - a[y]) * (b[x] - b[y]) > 0]
    return len(ok), ok


def main():
    t = json.load(open(RES, encoding="utf-8"))["tari"]
    ours = {"score": {c: t[c]["scor"] for c in C}}
    for i in ("I1", "I2", "I3"):
        ours[i] = {c: t[c]["indicatori"][i] for c in C}
    for d in ("D3", "D4", "D6"):
        ours[d] = {c: t[c]["componente"][d] for c in C}
    ext = {}
    for r in csv.DictReader(open(SRC, encoding="utf-8")):
        ext.setdefault(f'{r["index"]} {r["measure"]}', {})[r["country"]] = float(r["value"])
    out = {"note": "agreement of ranking over 3 country pairs, not a correlation; sources and access dates in V2_indici_generali_surse.csv",
           "ours": {k: {"values": v, "order": order(v)} for k, v in ours.items()},
           "external": {}}
    for k, v in ext.items():
        out["external"][k] = {"values": v, "order": order(v),
                              "pairs_agree_with_score": pairs_agree(v, ours["score"])[0],
                              "pairs_agree_with_I1": pairs_agree(v, ours["I1"])[0]}
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("ours score", order(ours["score"]), "| I1", order(ours["I1"]))
    for k, v in out["external"].items():
        print(f'{k:45s} {v["order"]}  pairs agree: score {v["pairs_agree_with_score"]}/3, I1 {v["pairs_agree_with_I1"]}/3')


if __name__ == "__main__":
    main()
