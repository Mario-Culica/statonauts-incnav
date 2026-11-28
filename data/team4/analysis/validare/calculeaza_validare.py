"""IncNav Human Validation Lab – calculul automat al metricilor de validare (v1, 28.11.2026).

Rulare din rădăcina repository-ului:  python data/team4/analysis/validare/calculeaza_validare.py [A] [B]
Citește validare/adnotari/<A>.json, <B>.json și (opțional) adjudecare.json; itemii și referințele din validare/date/.
Scrie validare/rezultate/raport_validare.json și validare/rezultate/RAPORT_VALIDARE.md.

Separă strict: (1) acordul om–om; (2) acordul om–model sau om–echipă; (3) performanța modelului față de etichetele adjudecate.
Dacă există un singur adnotator, raportul spune explicit că fiabilitatea între evaluatori NU poate fi stabilită.
Intervalele de încredere: bootstrap pe documente (clustere), 2.000 de replici, sămânță fixă.
Nu se raportează nicio metrică pentru care nu există date: câmpul apare ca „indisponibil”."""
import json
import math
import os
import random
import sys
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
DATA, SAVE, OUT = (os.path.join(ROOT, "validare", d) for d in ("date", "adnotari", "rezultate"))
os.makedirs(OUT, exist_ok=True)
rng = random.Random(20261128)
ORD_E = {"0": 0, "1": 1, "2": 2, "3": 3}
ORD_EL = {"nu (0)": 0.0, "parțial (0,5)": 0.5, "da (1)": 1.0}
ORD_B = {"Nicio sursă": 0, "Instituție menționată, sursa neclară": 1, "Publicație sau set de date identificabil": 2, "Sursă statistică exactă, verificabilă": 3}


def load(name):
    p = os.path.join(SAVE, name + ".json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None


def items(t):
    p = os.path.join(DATA, f"itemi_{t}.json")
    return {i["id"]: i for i in json.load(open(p, encoding="utf-8"))} if os.path.exists(p) else {}


def ref(t):
    p = os.path.join(DATA, f"referinta_{t}.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


# ------------------------------------------------------------------ metrici
def cohen(a, b):
    n = len(a)
    if n == 0:
        return None
    cats = sorted(set(a) | set(b), key=str)
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = Counter(a), Counter(b)
    pe = sum(pa[c] * pb[c] for c in cats) / n / n
    return None if pe == 1 else (po - pe) / (1 - pe)


def weighted_kappa(a, b, cats):
    """Kappa ponderat pătratic pentru coduri ordinale."""
    n = len(a)
    if n == 0:
        return None
    k = len(cats); idx = {c: i for i, c in enumerate(cats)}
    w = [[((i - j) ** 2) / ((k - 1) ** 2) for j in range(k)] for i in range(k)]
    O = [[0] * k for _ in range(k)]
    for x, y in zip(a, b):
        O[idx[x]][idx[y]] += 1
    ra = [sum(r) for r in O]; cb = [sum(O[i][j] for i in range(k)) for j in range(k)]
    num = sum(w[i][j] * O[i][j] for i in range(k) for j in range(k))
    den = sum(w[i][j] * ra[i] * cb[j] / n for i in range(k) for j in range(k))
    return None if den == 0 else 1 - num / den


def kripp_alpha(a, b, level="nominal", cats=None):
    """Alpha Krippendorff pentru doi codori, fără valori lipsă (perechile cu lipsă sunt excluse înainte)."""
    pairs = list(zip(a, b))
    if not pairs:
        return None
    vals = cats or sorted(set(a) | set(b), key=str)
    idx = {v: i for i, v in enumerate(vals)}
    k = len(vals)
    o = [[0.0] * k for _ in range(k)]
    for x, y in pairs:
        o[idx[x]][idx[y]] += 1; o[idx[y]][idx[x]] += 1
    nc = [sum(r) for r in o]; n = sum(nc)
    if n <= 1:
        return None

    def d(c, kk):
        if level == "nominal":
            return 0.0 if c == kk else 1.0
        lo, hi = min(c, kk), max(c, kk)
        s = sum(nc[g] for g in range(lo, hi + 1)) - (nc[lo] + nc[hi]) / 2
        return s * s
    Do = sum(o[c][kk] * d(c, kk) for c in range(k) for kk in range(k))
    De = sum(nc[c] * nc[kk] * d(c, kk) for c in range(k) for kk in range(k)) / (n - 1)
    return None if De == 0 else 1 - Do / De


def gwet_ac1(a, b):
    n = len(a)
    if n == 0:
        return None
    cats = sorted(set(a) | set(b), key=str); q = len(cats)
    if q < 2:
        return 1.0
    po = sum(x == y for x, y in zip(a, b)) / n
    pi = {c: (a.count(c) + b.count(c)) / (2 * n) for c in cats}
    pe = sum(p * (1 - p) for p in pi.values()) / (q - 1)
    return (po - pe) / (1 - pe)


def boot_ci(pairs, stat, groups):
    """Bootstrap pe clustere (documente)."""
    by = defaultdict(list)
    for p, g in zip(pairs, groups):
        by[g].append(p)
    keys = list(by)
    if len(keys) < 3:
        return None
    vals = []
    for _ in range(2000):
        s = [p for g in (rng.choice(keys) for _ in keys) for p in by[g]]
        v = stat([x for x, _ in s], [y for _, y in s])
        if v is not None and not math.isnan(v):
            vals.append(v)
    if len(vals) < 100:
        return None
    vals.sort()
    return [round(vals[int(0.025 * len(vals))], 3), round(vals[int(0.975 * len(vals)) - 1], 3)]


def agree_block(a, b, groups, level="nominal", cats=None):
    if not a:
        return {"n": 0, "stare": "indisponibil"}
    out = {"n": len(a), "acord_brut": round(sum(x == y for x, y in zip(a, b)) / len(a), 3), "kappa_Cohen": r3(cohen(a, b)),
           "AC1_Gwet": r3(gwet_ac1(a, b)), "alpha_Krippendorff": r3(kripp_alpha(a, b, "nominal" if level == "nominal" else "ordinal", cats)),
           "IC95_kappa_bootstrap_pe_documente": boot_ci(list(zip(a, b)), cohen, groups)}
    if level == "ordinal" and cats:
        out["kappa_ponderat_patratic"] = r3(weighted_kappa(a, b, cats))
    return out


def r3(x):
    return None if x is None else round(x, 3)


def prf(y_true, y_pred, positive=True, weights=None):
    w = weights or [1.0] * len(y_true)
    tp = sum(wi for t, p, wi in zip(y_true, y_pred, w) if t == positive and p == positive)
    fp = sum(wi for t, p, wi in zip(y_true, y_pred, w) if t != positive and p == positive)
    fn = sum(wi for t, p, wi in zip(y_true, y_pred, w) if t == positive and p != positive)
    tn = sum(wi for t, p, wi in zip(y_true, y_pred, w) if t != positive and p != positive)
    pr = tp / (tp + fp) if tp + fp else None; rc = tp / (tp + fn) if tp + fn else None
    f1 = 2 * pr * rc / (pr + rc) if pr and rc else None
    spec = tn / (tn + fp) if tn + fp else None
    bal = (rc + spec) / 2 if rc is not None and spec is not None else None
    return {"VP": round(tp, 2), "FP": round(fp, 2), "FN": round(fn, 2), "VN": round(tn, 2), "precizie": r3(pr), "recall": r3(rc), "F1": r3(f1), "acuratete_echilibrata": r3(bal)}


# ------------------------------------------------------------------ D1–D7 recalculate din codurile unui codor
def d_scores(ans, team_components):
    core = defaultdict(list)
    el = defaultdict(dict)
    for iid, a in ans.items():
        if a.get("sarcina") != "E" or not a.get("blocat"):
            continue
        cod = (a.get("v") or {}).get("cod", "")
        if iid.startswith("E-S"):
            _, s, ch = iid.split("-", 2)
            if cod[:1] in ORD_E:
                core[s].append(int(cod[0]))
        else:
            _, comp, k = iid.split("-", 2)
            if cod in ORD_EL:
                el[comp][k] = ORD_EL[cod]
    if not core:
        return None
    best = {s: max(v) for s, v in core.items()}
    n = len(best)
    D1 = 100 * sum(b >= 1 for b in best.values()) / n
    D2 = 100 * sum({0: 0, 1: 0, 2: .5, 3: 1}[b] for b in best.values()) / n
    out = {"D1": D1, "D2": D2, "statistici_codate": n}
    for comp, tot in (("D4", 5), ("D5", 7), ("D7", 6)):
        out[comp] = 100 * sum(el[comp].values()) / tot if len(el[comp]) == tot else None
    out["D3"] = min(team_components["D3_necalculat"], D1)
    out["D6"] = team_components["D6"]
    vals = [out[k] for k in ("D1", "D2", "D3", "D4", "D5", "D6", "D7") if out[k] is not None]
    out["scor"] = sum(vals) / len(vals) if len(vals) == 7 else None
    out["categorie"] = None if out["scor"] is None else ("foarte ridicat" if out["scor"] >= 75 else "ridicat" if out["scor"] >= 50 else "scăzut" if out["scor"] >= 25 else "foarte scăzut")
    return {k: (round(v, 1) if isinstance(v, float) else v) for k, v in out.items()}


# ------------------------------------------------------------------ raport
def main():
    names = sys.argv[1:] or ["A", "B"]
    anns = {n: load(n) for n in names}
    anns = {n: a for n, a in anns.items() if a}
    adj = load("adjudecare")
    R = {"adnotatori_gasiti": list(anns), "avertisment": None, "sarcini": {}}
    if len(anns) < 2:
        R["avertisment"] = "Există mai puțin de doi adnotatori umani: fiabilitatea între evaluatori NU poate fi stabilită. Rezultatele de mai jos sunt doar descriptive."
    team = {"D3_necalculat": 100.0, "D6": 46.2}  # din analysis/out/results.json (D3 calculat 100, plafonat la D1; D6 din cele 13 verificări)
    try:
        res = json.load(open(os.path.join(ROOT, "data", "team4", "analysis", "out", "results.json"), encoding="utf-8"))
        ind = {i["code"]: i["score"] for i in res["indicators"]}
        team = {"D3_necalculat": res.get("sensitivity", {}).get("d3_cap_odin", {}).get("d3_raw", 100.0), "D6": ind["D6"]}
    except Exception:
        pass
    pair = list(anns)[:2]
    for t in "ABCDEFG":
        I = items(t)
        if not I:
            continue
        T = {"itemi_in_esantion": sum(1 for i in I.values() if i["set"] not in ("antrenament",))}
        per = {n: {iid: a for iid, a in A_["raspunsuri"].items() if a.get("sarcina") == t and a.get("set") != "antrenament" and a.get("blocat")} for n, A_ in anns.items()}
        T["completate"] = {n: len(v) for n, v in per.items()}
        T["nesigure"] = {n: sum(1 for a in v.values() if a.get("nesigur")) for n, v in per.items()}
        T["ghid_neclar"] = {n: sum(1 for a in v.values() if a.get("ghid_neclar")) for n, v in per.items()}
        T["secunde_mediane_pe_item"] = {n: (sorted(a.get("secunde_pe_item", 0) for a in v.values())[len(v) // 2] if v else None) for n, v in per.items()}
        main_key = {"A": "raspuns", "B": "atribuire", "D": "verdict", "E": "cod", "F": "reusit"}.get(t)
        if len(pair) == 2 and main_key:
            a_, b_ = per[pair[0]], per[pair[1]]
            common = [i for i in a_ if i in b_]
            xa = [a_[i]["v"].get(main_key, "(gol)") for i in common]; xb = [b_[i]["v"].get(main_key, "(gol)") for i in common]
            grp = [I.get(i, {}).get("doc_id", i) for i in common]
            if t == "E":
                cells = [k for k in range(len(common)) if common[k].startswith("E-S") and xa[k][:1] in ORD_E and xb[k][:1] in ORD_E]
                elems = [k for k in range(len(common)) if not common[k].startswith("E-S") and xa[k] in ORD_EL and xb[k] in ORD_EL]
                T["om_om_celule_0_3"] = agree_block([int(xa[k][0]) for k in cells], [int(xb[k][0]) for k in cells], [common[k].split("-")[1] for k in cells], "ordinal", [0, 1, 2, 3])
                T["om_om_elemente_D4_D5_D7"] = agree_block([ORD_EL[xa[k]] for k in elems], [ORD_EL[xb[k]] for k in elems], [common[k].split("-")[1] for k in elems], "ordinal", [0.0, 0.5, 1.0])
                T["om_om_toate_optiunile_nominal"] = agree_block(xa, xb, grp)
                bystat = defaultdict(list)
                for k in cells:
                    bystat[common[k].split("-")[1]].append(xa[k][0] == xb[k][0])
                T["acord_pe_statistica"] = {s: round(sum(v) / len(v), 3) for s, v in sorted(bystat.items())}
            elif t == "B":
                ok = [k for k in range(len(common)) if xa[k] in ORD_B and xb[k] in ORD_B]
                T["om_om_atribuire_ordinal"] = agree_block([ORD_B[xa[k]] for k in ok], [ORD_B[xb[k]] for k in ok], [grp[k] for k in ok], "ordinal", [0, 1, 2, 3])
                T["om_om_nominal_toate"] = agree_block(xa, xb, grp)
            else:
                T["om_om"] = agree_block(xa, xb, grp)
            # dezacorduri pentru adjudecare
            T["dezacorduri"] = sum(x != y for x, y in zip(xa, xb))
        if t == "C" and len(pair) == 2:
            a_, b_ = per[pair[0]], per[pair[1]]
            common = [i for i in a_ if i in b_]
            fields = ["valoare", "an", "populatie", "concept", "unitate", "sursa"]
            acc = {}
            for f in fields:
                same = [((a_[i]["v"].get("afirmatii") or [{}])[0].get(f, "").replace(" ", "").lower() == (b_[i]["v"].get("afirmatii") or [{}])[0].get(f, "").replace(" ", "").lower()) for i in common]
                acc[f] = round(sum(same) / len(same), 3) if same else None
            T["om_om_acord_pe_camp_prima_afirmatie"] = acc
        if t == "A":
            rf = ref("A")
            gold_src = adj["decizii"] if adj else None
            for n, v in per.items():
                ids = [i for i in v if i in rf and v[i]["v"].get("raspuns") in ("Da", "Nu")]
                if not ids:
                    continue
                y = [v[i]["v"]["raspuns"] == "Da" for i in ids]; p = [bool(rf[i]["model_a_extras_afirmatie"]) for i in ids]
                w = [1 / I[i]["p_includere"] if I[i].get("p_includere") else 1.0 for i in ids]
                T.setdefault("model_vs_om", {})[n] = {"neponderat": prf(y, p), "ponderat_cu_1_pe_p_includere": prf(y, p, weights=w),
                                                       "nota": "Modelul (nlp.py) extrage doar cereri de azil și beneficiari PT; recall-ul mic pe afirmații statistice generale e așteptat și nu e o eroare de implementare."}
        if t == "E":
            rf = ref("E").get("celule", {})
            for n, v in per.items():
                ids = [i for i in v if i in rf and (v[i]["v"].get("cod") or "")[:1] in ORD_E]
                if ids:
                    T.setdefault("om_vs_echipa_celule", {})[n] = agree_block([int(v[i]["v"]["cod"][0]) for i in ids], [int(rf[i]["nivel_echipa"]) for i in ids], [i.split("-")[1] for i in ids], "ordinal", [0, 1, 2, 3])
                sc = d_scores(anns[n]["raspunsuri"], team)
                if sc:
                    T.setdefault("scor_recalculat_din_codurile_omului", {})[n] = sc
            T["scor_echipa"] = {"D1": 66.7, "D2": 25.0, "D3": 66.7, "D4": 30.0, "D5": 64.3, "D6": 46.2, "D7": 50.0, "scor": 49.8, "categorie": "scăzut"}
            T["nota"] = "D3 și D6 nu sunt recodate de oameni (D3 vine din datele de publicare, D6 din cele 13 verificări numerice); în scorul recalculat se păstrează valorile echipei, cu plafonul ODIN aplicat la D1-ul codorului."
        if t == "G":
            rf = ref("G")
            for n, v in per.items():
                acc = Counter()
                for i, a in v.items():
                    g = rf.get(i, {})
                    acc["celule_mici"] += (a["v"].get("celule_mici") == "da") == g.get("are_celule_mici_vizibile", False)
                    acc["suprimate"] += (a["v"].get("suprimate") == "da") == g.get("are_suprimate", False)
                    acc["rotunjite"] += (a["v"].get("rotunjite") == "da") == g.get("rotunjit", False)
                    acc["n"] += 1
                if acc["n"]:
                    T.setdefault("acuratete_fata_de_adevarul_sintetic", {})[n] = {k: round(acc[k] / acc["n"], 3) for k in ("celule_mici", "suprimate", "rotunjite")} | {"n": acc["n"]}
        if t == "F":
            for n, v in per.items():
                T.setdefault("pilot_utilizabilitate", {})[n] = [{"item": i, "rezultat": a["v"].get("reusit"), "secunde": a["v"].get("secunde"), "clicuri": a["v"].get("clicuri"), "sursa": a["v"].get("sursa")} for i, a in sorted(v.items())]
        R["sarcini"][t] = T
    if adj:
        R["adjudecare"] = {"decizii": len(adj.get("decizii", {})), "cauze": Counter(d.get("cauza", "") for d in adj["decizii"].values())}
    json.dump(R, open(os.path.join(OUT, "raport_validare.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    md = ["# Raport de validare umană (generat automat)", "", f"Adnotatori: {', '.join(R['adnotatori_gasiti']) or 'niciunul'}.", ""]
    if R["avertisment"]:
        md += [f"> **{R['avertisment']}**", ""]
    for t, T in R["sarcini"].items():
        md.append(f"## Sarcina {t}")
        md.append("")
        md.append("```json"); md.append(json.dumps(T, ensure_ascii=False, indent=1, default=str)[:6000]); md.append("```"); md.append("")
    open(os.path.join(OUT, "RAPORT_VALIDARE.md"), "w", encoding="utf-8").write("\n".join(md))
    print("scris:", os.path.relpath(os.path.join(OUT, "RAPORT_VALIDARE.md"), ROOT), "| adnotatori:", R["adnotatori_gasiti"], "|", R["avertisment"] or "doi adnotatori")


if __name__ == "__main__":
    main()
