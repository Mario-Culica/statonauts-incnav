"""How much does the choice of coder move the score? Scores Romania, Bulgaria and Poland three times:
with coder A's codes alone, with coder B's codes alone, and with the adjudicated codes.

Each variant goes through exactly the same steps as the published result:
    final codes (tasks E, V, P) -> fisa_din_coduri_umane.py rules -> coding sheet -> score_coding_sheet_v2.py
For "A only" every item takes A's code; for "B only" B's code; "adjudicated" is coduri_finale_umane.json as published
(agreed codes, adjudicated decisions and the team's window corrections of 9 Dec 2026). Items a coder skipped keep the
adjudicated code, and the script reports how many.

Inputs (none modified): validare/adnotari/A.json, B.json; validare/rezultate/coduri_finale_umane.json;
                        data/team4/analysis/v2/coding_sheet_v2_RO_BG_PL_ai_assisted.csv
Output: validare/rezultate/scor_pe_codor.json

Run:  python validare/scor_pe_codor.py
"""
import importlib.util
import json
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).absolute().parent
ROOT = HERE.parent
V2 = ROOT / "data" / "team4" / "analysis" / "v2"
OUT = HERE / "rezultate" / "scor_pe_codor.json"
PUBLISHED = V2 / "coding_sheet_v2_RO_BG_PL_human_adjudicated.csv"

sys.path.insert(0, str(HERE))
from aplica_adjudecare import code  # noqa: E402  (same reading of an answer as the adjudication)

spec = importlib.util.spec_from_file_location("scorer", V2 / "score_coding_sheet_v2.py")
scorer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scorer)


def build_sheet(final, dst):
    """Run fisa_din_coduri_umane.py unchanged, except that it reads `final` and writes `dst`."""
    src = (HERE / "fisa_din_coduri_umane.py").read_text(encoding="utf-8")
    src = src.replace('FINAL = json.loads((ROOT / "validare" / "rezultate" / "coduri_finale_umane.json").read_text(encoding="utf-8"))',
                      "FINAL = __FINAL__")
    src = src.replace('DST = V2 / "coding_sheet_v2_RO_BG_PL_human_adjudicated.csv"', "DST = __DST__")
    src = re.sub(r'\(ROOT / "validare" / "rezultate" / "fisa_umana_schimbari\.json"\)\.write_text\(',
                 "(lambda *a, **k: None)(", src)
    src = src.replace("DST.relative_to(ROOT)", "DST")
    assert "__FINAL__" in src and "__DST__" in src, "fisa_din_coduri_umane.py changed: update scor_pe_codor.py"
    g = {"__name__": "fisa", "__file__": str(HERE / "fisa_din_coduri_umane.py"), "__FINAL__": final, "__DST__": Path(dst)}
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(src, "fisa_din_coduri_umane.py", "exec"), g)
    g.clear()  # the script leaves its output file open; dropping the references closes and flushes it
    import gc
    gc.collect()


def score(sheet):
    import csv
    rows = list(csv.DictReader(open(sheet, encoding="utf-8-sig")))
    out = {}
    for c in ("RO", "BG", "PL"):
        rc = [r for r in rows if r["country"] == c]
        res = scorer.score_country(rc)
        out[c] = {"score": res["score"], "category": scorer.category(res["score"]), "indicators": res["indicators"],
                  "components": res["components"],
                  "bounds_for_unknowns": [scorer.score_country(rc, 0)["score"], scorer.score_country(rc, 1)["score"]]}
    return out


def main():
    adjudicated = json.loads((HERE / "rezultate" / "coduri_finale_umane.json").read_text(encoding="utf-8"))
    A = json.loads((HERE / "adnotari" / "A.json").read_text(encoding="utf-8"))["raspunsuri"]
    B = json.loads((HERE / "adnotari" / "B.json").read_text(encoding="utf-8"))["raspunsuri"]
    tmp = Path(tempfile.mkdtemp())
    report = {"metoda": __doc__.split("\n\n")[1].replace("\n", " "), "variante": {}}

    # sanity check: the adjudicated variant must reproduce the published sheet and scores exactly
    build_sheet(adjudicated, tmp / "adj.csv")
    if (tmp / "adj.csv").read_text(encoding="utf-8") != PUBLISHED.read_text(encoding="utf-8"):
        sys.exit("the adjudicated codes do not rebuild the published sheet; stop")
    report["variante"]["adjudecat"] = score(tmp / "adj.csv")

    for name, X in (("doar_A", A), ("doar_B", B)):
        final, kept = {}, 0
        for item, v in adjudicated.items():
            c = code(X.get(item)) if item in X else None
            if c is None:
                final[item] = v
                kept += 1
            else:
                final[item] = {"cod": c, "sarcina": v["sarcina"], "sursa": name}
        build_sheet(final, tmp / f"{name}.csv")
        report["variante"][name] = score(tmp / f"{name}.csv")
        report["variante"][name]["itemi_fara_raspuns_pastrati_adjudecat"] = kept

    report["rezumat"] = {}
    for c in ("RO", "BG", "PL"):
        s = {k: report["variante"][k][c]["score"] for k in ("doar_A", "doar_B", "adjudecat")}
        cats = {report["variante"][k][c]["category"] for k in s}
        report["rezumat"][c] = {"scoruri": s, "interval": [min(s.values()), max(s.values())],
                                "diferenta_maxima": round(max(s.values()) - min(s.values()), 1),
                                "aceeasi_categorie": len(cats) == 1, "categorii": sorted(cats)}
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    for c, r in report["rezumat"].items():
        print(f"{c}: A only {r['scoruri']['doar_A']}, B only {r['scoruri']['doar_B']}, adjudicated {r['scoruri']['adjudecat']}"
              f" -> spread {r['diferenta_maxima']}, categories {', '.join(r['categorii'])}")
    print(f"written {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
