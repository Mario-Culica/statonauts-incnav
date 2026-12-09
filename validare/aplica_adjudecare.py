"""Applies the human adjudication of the A-B disagreements (tasks E, V, P) and reports the result.

Inputs, none of them modified:
    validare/adnotari/A.json, B.json      the two blind codings
    validare/adnotari/adjudecare.json     decisions saved from validare/adjudecare.html
    validare/date/referinta_{E,V,P}.json  the AI-assisted codes used in the pipeline

Output: validare/rezultate/adjudecare_rezultat.json, validare/rezultate/coduri_finale_umane.json (the final human code
of every item: the shared code where A and B agree, the adjudicated decision where they differ, and the team's window
corrections of 9 Dec 2026, see "corectii_fereastra" in adjudecare.json), and a short summary on screen:
    - agreement and Cohen's kappa between A and B (unchanged by adjudication, reported for reference)
    - how many disagreements are decided, and why they arose
    - how often the AI-assisted code matches the final human code, per task

Run:  python validare/aplica_adjudecare.py
Items still without a decision are listed; the final-code accuracy is computed only on decided items.
"""
import collections
import json
import random
from pathlib import Path

HERE = Path(__file__).absolute().parent
SAVE = HERE / "adnotari"
OUT = HERE / "rezultate" / "adjudecare_rezultat.json"
TASKS = "EVP"


def code(ans):
    if not ans or ans.get("sarit"):
        return None
    v = ans.get("v")
    return v.get("cod") if isinstance(v, dict) else v


def norm(c):
    """Same code written two ways ('0 nepublicat' and 0, 'da (1)' and '1') compares as equal."""
    if c is None:
        return None
    s = str(c).strip().lower()
    for word, num in (("da (1)", "1"), ("nu (0)", "0"), ("parțial (0,5)", "0.5")):
        if s == word:
            return num
    if s[:1].isdigit():
        return s.split()[0]
    return s


def kappa(pairs):
    n = len(pairs)
    if not n:
        return None
    po = sum(a == b for a, b in pairs) / n
    ca, cb = collections.Counter(a for a, _ in pairs), collections.Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in ca) / n / n
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def kappa_ci(pairs, reps=2000, seed=7):
    rnd = random.Random(seed)
    vals = sorted(k for k in (kappa([rnd.choice(pairs) for _ in pairs]) for _ in range(reps)) if k is not None)
    return [round(vals[int(0.025 * len(vals))], 3), round(vals[int(0.975 * len(vals)) - 1], 3)]


def ai_code(ref, item_id):
    cell = ref.get("celule", ref).get(item_id) if isinstance(ref, dict) else None
    if not cell:
        return None
    for k in ("cod_ai", "nivel_ai", "nivel_echipa"):
        if k in cell:
            return cell[k]
    return None


def main():
    A = json.loads((SAVE / "A.json").read_text(encoding="utf-8"))["raspunsuri"]
    B = json.loads((SAVE / "B.json").read_text(encoding="utf-8"))["raspunsuri"]
    adj_path = SAVE / "adjudecare.json"
    ADJ = json.loads(adj_path.read_text(encoding="utf-8")).get("decizii", {}) if adj_path.exists() else {}

    report = {"sarcini": {}}
    FINAL = {}
    for t in TASKS:
        ref = json.loads((HERE / "date" / f"referinta_{t}.json").read_text(encoding="utf-8"))
        ids = sorted(i for i in A if A[i]["sarcina"] == t and A[i].get("set") != "antrenament" and i in B)
        # raw codes for agreement and kappa, as in the published figures; norm() only for the AI comparison
        pairs = [(str(code(A[i])), str(code(B[i]))) for i in ids]
        dis = [i for i, (a, b) in zip(ids, pairs) if a != b]
        decided = [i for i in dis if ADJ.get(i, {}).get("decizie")]
        final, raw = {}, {}
        for i, (a, b) in zip(ids, pairs):
            if a == b:
                raw[i] = ADJ[i]["decizie"] if ADJ.get(i, {}).get("tip") == "corectie_cod_convenit" else code(A[i])
            elif i in decided:
                raw[i] = ADJ[i]["decizie"]
            if i in raw:
                final[i] = norm(raw[i])
        FINAL.update({i: {"cod": raw[i], "sarcina": t, "sursa": ("corectie_fereastra" if ADJ.get(i, {}).get("corectie_fereastra")
                                                                 else "adjudecare" if i in decided else "acord_A_B")} for i in raw})
        ai_hits = [(norm(ai_code(ref, i)) == final[i]) for i in final if ai_code(ref, i) is not None]
        report["sarcini"][t] = {
            "itemi": len(ids),
            "acord_A_B": round(1 - len(dis) / len(ids), 3) if ids else None,
            "kappa_A_B": round(kappa(pairs), 3) if ids else None,
            "kappa_IC95": kappa_ci(pairs) if ids else None,
            "dezacorduri": len(dis),
            "adjudecate": len(decided),
            "neadjudecate": sorted(set(dis) - set(decided)),
            "cauze": dict(collections.Counter(ADJ[i].get("cauza") or "nespecificat" for i in decided)),
            "decizia_e_A": sum(norm(ADJ[i]["decizie"]) == norm(code(A[i])) for i in decided),
            "decizia_e_B": sum(norm(ADJ[i]["decizie"]) == norm(code(B[i])) for i in decided),
            "decizia_e_alta": sum(norm(ADJ[i]["decizie"]) not in (norm(code(A[i])), norm(code(B[i]))) for i in decided),
            "decizii_care_au_acceptat_propunerea_AI": sum(bool(ADJ[i].get("a_acceptat_propunerea_AI")) for i in decided),
            "decizii_care_au_schimbat_propunerea_AI": sum(ADJ[i].get("a_acceptat_propunerea_AI") is False for i in decided),
            "cod_AI_corect_fata_de_final": f"{sum(ai_hits)}/{len(ai_hits)}",
            "corectii_fereastra": sorted(i for i in final if ADJ.get(i, {}).get("corectie_fereastra")),
        }
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT.parent / "coduri_finale_umane.json").write_text(json.dumps(FINAL, ensure_ascii=False, indent=1), encoding="utf-8")

    total = sum(r["dezacorduri"] for r in report["sarcini"].values())
    done = sum(r["adjudecate"] for r in report["sarcini"].values())
    print(f"Disagreements decided: {done} of {total}")
    for t, r in report["sarcini"].items():
        print(f"  {t}: {r['itemi']} items, A-B agreement {r['acord_A_B']:.1%}, kappa {r['kappa_A_B']} "
              f"(95% CI {r['kappa_IC95'][0]}-{r['kappa_IC95'][1]}), decided {r['adjudecate']}/{r['dezacorduri']}, "
              f"AI proposal accepted {r['decizii_care_au_acceptat_propunerea_AI']}, changed {r['decizii_care_au_schimbat_propunerea_AI']}; "
              f"AI code = final human code on {r['cod_AI_corect_fata_de_final']} items with a final human code")
    print(f"Written: {OUT.relative_to(HERE.parent)}")


if __name__ == "__main__":
    main()
