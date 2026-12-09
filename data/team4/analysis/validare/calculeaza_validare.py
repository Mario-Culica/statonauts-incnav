"""IncNav Human Validation Lab – automatic computation of the validation metrics (v1, 28.11.2026).

Run from the repository root:  python data/team4/analysis/validare/calculeaza_validare.py [A] [B]
Reads validare/adnotari/<A>.json, <B>.json and (optionally) adjudecare.json; the items and references from validare/date/.
Writes validare/rezultate/raport_validare.json and validare/rezultate/RAPORT_VALIDARE.md.

Keeps strictly apart: (1) human–human agreement; (2) human–model or human–team agreement; (3) model performance against the adjudicated labels.
If there is only one annotator, the report says explicitly that inter-rater reliability can NOT be established.
Confidence intervals: bootstrap over documents (clusters), 2,000 replicates, fixed seed.
No metric is reported without data: the field appears as “unavailable”."""
import json
import re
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
    """Quadratic-weighted kappa for ordinal codes."""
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
    """Krippendorff's alpha for two coders, with no missing values (pairs with a missing value are excluded first)."""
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


def gwet_ac2(a, b, cats):
    """Gwet's AC2 with quadratic weights (for ordinal codes): AC2 = (pa − pe) / (1 − pe), pa = Σ w_kl p_kl, pe = T_w / (q(q − 1)) Σ π_k (1 − π_k)."""
    n = len(a); q = len(cats)
    if n == 0 or q < 2:
        return None
    idx = {c: i for i, c in enumerate(cats)}
    if any(x not in idx or y not in idx for x, y in zip(a, b)):
        return None
    w = [[1 - ((k - l) / (q - 1)) ** 2 for l in range(q)] for k in range(q)]
    pa = sum(w[idx[x]][idx[y]] for x, y in zip(a, b)) / n
    pi = [(a.count(c) + b.count(c)) / (2 * n) for c in cats]
    Tw = sum(sum(r) for r in w)
    pe = Tw / (q * (q - 1)) * sum(p * (1 - p) for p in pi)
    return (pa - pe) / (1 - pe) if pe < 1 else None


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
    """Cluster bootstrap (documents)."""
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
        out["AC2_Gwet_patratic"] = r3(gwet_ac2(a, b, cats))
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


def confusion(a, b):
    """The a × b confusion matrix and P/R/F1 by class, with a as the reference (e.g. the adjudicated human against AI, or A against B)."""
    cls = sorted(set(a) | set(b), key=str)
    m = {x: {y: 0 for y in cls} for x in cls}
    for x, y in zip(a, b):
        m[x][y] += 1
    per = {}
    for c in cls:
        tp = m[c][c]; fp = sum(m[x][c] for x in cls if x != c); fn = sum(m[c][y] for y in cls if y != c)
        pr = tp / (tp + fp) if tp + fp else None; rc = tp / (tp + fn) if tp + fn else None
        per[c] = {"n_referinta": tp + fn, "precizie": r3(pr), "recall": r3(rc), "F1": r3(2 * pr * rc / (pr + rc)) if pr and rc else None}
    return {"clase": cls, "matrice": m, "pe_clasa": per}


def wilson_half(p, n, z=1.96):
    """Half-width of the 95% Wilson interval: how precisely an agreement or a proportion can be estimated on n items."""
    if not n:
        return None
    d = 1 + z * z / n
    return r3(z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** .5) / d)


V2_MAP_LIC = {"da, licență deschisă declarată": 1, "nu, nicio licență deschisă": 0}
V2_MAP_D4 = {"da (1)": "yes", "parțial (0,5)": "partial", "nu (0)": "no", "nu se aplică": "n/a"}


def _motor_v2():
    """The scoring functions from metodologie_v2.py (the same formula, not a copy): the module-level definitions are taken, without the long computations."""
    import ast
    src = open(os.path.join(ROOT, "data", "team4", "analysis", "v2", "metodologie_v2.py"), encoding="utf-8").read()
    keep = {"S", "DIMS", "META6", "FIND5", "TRI", "U", "LEG", "PRAG"}
    body = [n for n in ast.parse(src).body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef))
            or (isinstance(n, ast.Assign) and all(isinstance(t, ast.Name) and t.id in keep for t in n.targets))]
    ns = {}
    exec(compile(ast.Module(body=body, type_ignores=[]), "metodologie_v2 (funcții)", "exec"), ns)
    ns["TRI"] = dict(ns["TRI"], unk=.5)  # a breakdown marked “unknown” by the annotator = 0.5, like any unknown in v2
    return ns


def v2_score_from(ans_by_id):
    """Recomputes the v2.2 score for each country from one annotator's codes (task V), with the canonical engine.
    Codes not annotated stay as in coduri_v2.json; "unknown" stays unknown (0.5) and does not become the AI code."""
    import copy
    path = os.path.join(ROOT, "data", "team4", "analysis", "v2", "coduri_v2.json")
    if not os.path.exists(path):
        return None
    C = json.load(open(path, encoding="utf-8"))
    M = _motor_v2()
    out = {}
    cov_b = {"toată populația statisticii": 1.0, "alt concept (de ex. flux în loc de stoc)": 0.0}
    reg_b = {"toate perioadele": 1, "cel puțin trei sferturi": .875, "între un sfert și trei sferturi": .5, "sub un sfert": .125, "niciuna": 0}
    for c, T in C["tari"].items():
        T = copy.deepcopy(T); st = T["statistici"]; used = 0
        for s_, x in st.items():
            if not x.get("p"):
                continue
            D = M["PRAG"][C["periodicitate_legala"][s_]]
            lag_b = {f"≤ {D} de zile": D, f"{D + 1}–{2 * D} de zile": 2 * D, f"{2 * D + 1}–{3 * D} de zile": 3 * D, f"peste {3 * D} de zile": 3 * D + 1}
            for f in ("cov", "lic", "sex", "age", "cit", "loc", "dis", "lag", "reg"):
                a = ans_by_id.get(f"V-{c}-{s_}-{f}")
                if not a:
                    continue
                v = a.get("cod"); used += 1
                if v == "necunoscut":  # unknown ≠ 0 and not the AI code either: it becomes unknown (imputed as in v2, with bounds)
                    if f == "cov":
                        x["cov"] = .5
                    elif f == "lic":
                        x["lic"] = None
                    elif f in ("lag", "reg"):
                        x["t"] = None; x.pop("lag", None); x.pop("reg", None)
                    else:
                        x["d4"][f] = "unk"
                    continue
                if f == "cov":
                    # “a part”: we keep the part we measured if the AI code also says “a part”; otherwise unknown (0.5)
                    x["cov"] = cov_b[v] if v in cov_b else (x["cov"] if x.get("cov") is not None and 0 < x["cov"] < 1 else .5)
                elif f == "lic" and v in V2_MAP_LIC:
                    x["lic"] = V2_MAP_LIC[v]
                elif f in ("sex", "age", "cit", "loc", "dis") and v in V2_MAP_D4:
                    x["d4"][f] = V2_MAP_D4[v]
                elif f == "lag" and v in lag_b:
                    # the same interval as the exactly measured value → keep the exact value; otherwise the upper bound of the interval
                    if not (x.get("lag") is not None and M["lag_score"](x["lag"], D) == M["lag_score"](lag_b[v], D)):
                        x["lag"] = lag_b[v]
                elif f == "lag" and v == "nicio publicare în fereastră":
                    x["lag"] = None; x["reg"] = 0
                elif f == "reg" and v in reg_b:
                    rb = lambda q: 1 if q >= 1 else .875 if q >= .75 else .5 if q >= .25 else .125 if q > 0 else 0  # noqa: E731
                    if not (x.get("reg") is not None and rb(x["reg"]) == reg_b[v]):
                        x["reg"] = reg_b[v]
        r = M["comp"](T)  # the same function as the published score (coverage, thresholds by periodicity, D6 on 6 slots)
        out[c] = {"scor_v2": r["scor"], "componente": r["componente"], "coduri_adnotate_folosite": used}
    return out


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
    team = {"D3_necalculat": 100.0, "D6": 46.2}  # from analysis/out/results.json (D3 computed 100, capped at D1; D6 from the 13 checks)
    try:
        res = json.load(open(os.path.join(ROOT, "data", "team4", "analysis", "out", "results.json"), encoding="utf-8"))
        ind = {i["code"]: i["score"] for i in res["indicators"]}
        team = {"D3_necalculat": res.get("sensitivity", {}).get("d3_cap_odin", {}).get("d3_raw", 100.0), "D6": ind["D6"]}
    except Exception:
        pass
    pair = list(anns)[:2]
    for t in "ABUCDEFGPRVKIOQXZM":
        I = items(t)
        if not I:
            continue
        T = {"itemi_in_esantion": sum(1 for i in I.values() if i["set"] not in ("antrenament",))}
        per = {n: {iid: a for iid, a in A_["raspunsuri"].items() if a.get("sarcina") == t and a.get("set") != "antrenament" and a.get("blocat")} for n, A_ in anns.items()}
        T["completate"] = {n: len(v) for n, v in per.items()}
        T["nesigure"] = {n: sum(1 for a in v.values() if a.get("nesigur")) for n, v in per.items()}
        T["ghid_neclar"] = {n: sum(1 for a in v.values() if a.get("ghid_neclar")) for n, v in per.items()}
        T["secunde_mediane_pe_item"] = {n: (sorted(a.get("secunde_pe_item", 0) for a in v.values())[len(v) // 2] if v else None) for n, v in per.items()}
        main_key = {"A": "raspuns", "B": "atribuire", "U": "atribuire", "D": "verdict", "E": "cod", "F": "reusit", "P": "cod", "V": "cod", "K": "cod", "I": "cod", "O": "cod", "Q": "cod", "X": "cod", "Z": "cod", "M": "cod"}.get(t)
        if len(pair) == 2 and main_key:
            a_, b_ = per[pair[0]], per[pair[1]]
            common = [i for i in a_ if i in b_]
            xa = [a_[i]["v"].get(main_key, "(gol)") for i in common]; xb = [b_[i]["v"].get(main_key, "(gol)") for i in common]
            grp = [I.get(i, {}).get("doc_id", i) for i in common]
            if t in ("E", "P"):
                cells = [k for k in range(len(common)) if (common[k].startswith("E-S") if t == "E" else common[k].split("-")[2].startswith("S")) and xa[k][:1] in ORD_E and xb[k][:1] in ORD_E]
                elems = [k for k in range(len(common)) if k not in cells and xa[k] in ORD_EL and xb[k] in ORD_EL]
                T["om_om_celule_0_3"] = agree_block([int(xa[k][0]) for k in cells], [int(xb[k][0]) for k in cells], [common[k].split("-")[1] for k in cells], "ordinal", [0, 1, 2, 3])
                T["om_om_elemente_D4_D5_D7"] = agree_block([ORD_EL[xa[k]] for k in elems], [ORD_EL[xb[k]] for k in elems], [common[k].split("-")[1] for k in elems], "ordinal", [0.0, 0.5, 1.0])
                T["om_om_toate_optiunile_nominal"] = agree_block(xa, xb, grp)
                bystat = defaultdict(list)
                for k in cells:
                    bystat[common[k].split("-")[1]].append(xa[k][0] == xb[k][0])
                T["acord_pe_statistica"] = {s: round(sum(v) / len(v), 3) for s, v in sorted(bystat.items())}
            elif t in "KIOQXZM":
                # IncNav-X: nominal categories; human–human agreement on all variants (“insufficient evidence” included as a variant)
                T["om_om_nominal"] = agree_block(xa, xb, grp)
            elif t in ("B", "U"):
                ok = [k for k in range(len(common)) if xa[k] in ORD_B and xb[k] in ORD_B]
                T["om_om_atribuire_ordinal"] = agree_block([ORD_B[xa[k]] for k in ok], [ORD_B[xb[k]] for k in ok], [grp[k] for k in ok], "ordinal", [0, 1, 2, 3])
                T["om_om_nominal_toate"] = agree_block(xa, xb, grp)
            else:
                T["om_om"] = agree_block(xa, xb, grp)
            # disagreements for adjudication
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
        if t == "U":
            # Data Use rule out of sample (documents it was never tuned on): the rule against each human coder.
            # Statistical: any answer other than "not a statistical claim". Attributed: an identifiable publication or an exact source (levels 2-3).
            rf = ref("U")
            for n, v in per.items():
                ids = [i for i in v if i in rf and v[i]["v"].get("atribuire") not in (None, "Nesigur")]
                if not ids:
                    continue
                hs = {i: v[i]["v"]["atribuire"] != "Nu e o afirmație statistică" for i in ids}
                st_ids = [i for i in ids if hs[i]]
                T.setdefault("regula_vs_om", {})[n] = {
                    "itemi": len(ids), "statistice_dupa_om": len(st_ids),
                    "detectare_afirmatie_statistica": prf([hs[i] for i in ids], [bool(rf[i]["regula_statistica"]) for i in ids]),
                    "atribuire_pe_afirmatiile_statistice_ale_omului": prf([ORD_B.get(v[i]["v"]["atribuire"], 0) >= 2 for i in st_ids], [bool(rf[i]["regula_atribuita"]) for i in st_ids]) if st_ids else None,
                    "share_atribuit_dupa_om": r3(sum(ORD_B.get(v[i]["v"]["atribuire"], 0) >= 2 for i in st_ids) / len(st_ids)) if st_ids else None,
                    "share_atribuit_dupa_regula": r3(sum(bool(rf[i]["regula_atribuita"]) for i in st_ids) / len(st_ids)) if st_ids else None,
                    "nota": "All sentences in the frame are coded (p_includere = 1), so no weighting is needed. Frame and hashes: validare/date/cadru_esantionare_U.json."}
        if t == "E":
            rf = ref("E").get("celule", {})
            rel = ref("E").get("elemente_cod", {})
            for n, v in per.items():
                ids = [i for i in v if i in rf and (v[i]["v"].get("cod") or "")[:1] in ORD_E]
                if ids:
                    T.setdefault("om_vs_echipa_celule", {})[n] = agree_block([int(v[i]["v"]["cod"][0]) for i in ids], [int(rf[i]["nivel_echipa"]) for i in ids], [i.split("-")[1] for i in ids], "ordinal", [0, 1, 2, 3])
                ide = [i for i in v if i in rel and v[i]["v"].get("cod") in ORD_EL]
                if ide:
                    T.setdefault("om_vs_echipa_elemente_D4_D5_D7", {})[n] = agree_block([ORD_EL[v[i]["v"]["cod"]] for i in ide], [ORD_EL[rel[i]["cod_echipa"]] for i in ide], [i.split("-")[1] for i in ide], "ordinal", [0.0, 0.5, 1.0])
                sc = d_scores(anns[n]["raspunsuri"], team)
                if sc:
                    T.setdefault("scor_recalculat_din_codurile_omului", {})[n] = sc
            T["scor_echipa"] = {"D1": 66.7, "D2": 25.0, "D3": 66.7, "D4": 30.0, "D5": 64.3, "D6": 46.2, "D7": 50.0, "scor": 49.8, "categorie": "scăzut"}
            T["nota"] = "D3 și D6 nu sunt recodate de oameni (D3 vine din datele de publicare, D6 din cele 13 verificări numerice); în scorul recalculat se păstrează valorile echipei, cu plafonul ODIN aplicat la D1-ul codorului."
        if t == "P":
            rf = ref("P")
            T["nota"] = "Referința e codarea preliminară asistată de AI (Claude) din pilot_tari.json. Acordul om–AI arată cât de mult se poate baza pilotul pe ea; nu e acord între doi oameni."
            for n, v in per.items():
                for tara in ("BG", "PL"):
                    cid = [i for i in v if i.startswith(f"P-{tara}-S") and i in rf and (v[i]["v"].get("cod") or "")[:1] in ORD_E]
                    eid = [i for i in v if i.startswith(f"P-{tara}-D") and i in rf and v[i]["v"].get("cod") in ORD_EL]
                    blk = {}
                    if cid:
                        blk["celule"] = agree_block([int(v[i]["v"]["cod"][0]) for i in cid], [int(rf[i]["nivel_ai"]) for i in cid], [i.split("-")[2] for i in cid], "ordinal", [0, 1, 2, 3])
                        blk["celule_diferite"] = [i for i in cid if int(v[i]["v"]["cod"][0]) != int(rf[i]["nivel_ai"])]
                    if eid:
                        blk["elemente"] = agree_block([ORD_EL[v[i]["v"]["cod"]] for i in eid], [ORD_EL[rf[i]["cod_ai"]] for i in eid], [i.split("-")[2] for i in eid], "ordinal", [0.0, 0.5, 1.0])
                        blk["elemente_diferite"] = [i for i in eid if v[i]["v"]["cod"] != rf[i]["cod_ai"]]
                    if blk:
                        T.setdefault("om_vs_codarea_AI", {}).setdefault(n, {})[tara] = blk
        if t in "KIOQXZ":
            rf = ref(t)
            for n, v in per.items():
                ids = [i for i in v if i in rf and v[i]["v"].get("cod")]
                if ids:
                    dif = [i for i in ids if v[i]["v"]["cod"] != rf[i]["cod_ai"]]
                    T.setdefault("om_vs_IncNavX", {})[n] = {"n": len(ids), "acord": r3(1 - len(dif) / len(ids)), "diferite": dif}
        if t == "V":
            rf = ref("V")
            for n, v in per.items():
                for tara in ("RO", "BG", "PL"):
                    ids = [i for i in v if i in rf and i.split("-")[1] == tara and v[i]["v"].get("cod")]
                    if ids:
                        dif = [i for i in ids if v[i]["v"]["cod"] != rf[i]["cod_ai"]]
                        T.setdefault("om_vs_codarea_AI", {}).setdefault(n, {})[tara] = {"n": len(ids), "acord": r3(1 - len(dif) / len(ids)), "diferite": dif}
        if t == "R":
            # Recall on whole pages, chosen independently of the extractor. The model's target: asylum applications and TP beneficiaries.
            rf = ref("R")
            TINTA = {"solicitanți de azil", "beneficiari de protecție temporară"}
            num = lambda x: re.sub(r"\D", "", str(x or ""))  # noqa: E731
            for n, v in per.items():
                hum = tot = gas = gas_w = tot_w = 0.0
                pag = []
                for iid, a in v.items():
                    it = I.get(iid, {})
                    w = 1 / it["p_includere"] if it.get("p_includere") else 1.0
                    model = {num(x["valoare"]) for x in (rf.get(iid, {}) or {}).get("afirmatii_extrase_de_model", [])}
                    claims = [] if a["v"].get("niciuna") else a["v"].get("afirmatii") or []
                    tinta = [c for c in claims if c.get("populatie") in TINTA and num(c.get("valoare"))]
                    found = sum(1 for c in tinta if num(c.get("valoare")) in model)
                    hum += len(claims); tot += len(tinta); gas += found; tot_w += w * len(tinta); gas_w += w * found
                    pag.append({"item": iid, "afirmatii_om": len(claims), "tinta_om": len(tinta), "gasite_de_model": found, "extrase_de_model": len(model)})
                T.setdefault("recall_model", {})[n] = {"pagini": len(v), "afirmatii_statistice_gasite_de_om": int(hum), "afirmatii_pe_tinta_modelului": int(tot),
                                                       "gasite_si_de_model": int(gas), "recall": r3(gas / tot) if tot else None,
                                                       "recall_ponderat_1_pe_p_includere": r3(gas_w / tot_w) if tot_w else None, "pe_pagina": pag,
                                                       "nota": "Recall-ul se calculează doar pe mărimile pe care modelul le extrage (cereri de azil, beneficiari PT). Celelalte afirmații arată ce nu acoperă extractorul."}
            if len(pair) == 2:
                a_, b_ = per[pair[0]], per[pair[1]]
                common = [i for i in a_ if i in b_]
                cnt = lambda a: min(3, 0 if a["v"].get("niciuna") else len(a["v"].get("afirmatii") or []))  # noqa: E731
                T["om_om_numar_afirmatii_pe_pagina_0_3plus"] = agree_block([cnt(a_[i]) for i in common], [cnt(b_[i]) for i in common], [I.get(i, {}).get("doc_id", i) for i in common], "ordinal", [0, 1, 2, 3])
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
        # confusion matrices, P/R/F1 by class, and the precision the sample can support
        if len(pair) == 2 and main_key:
            a_, b_ = per[pair[0]], per[pair[1]]
            common = [i for i in a_ if i in b_ and a_[i]["v"].get(main_key) and b_[i]["v"].get(main_key)]
            if common:
                xa = [a_[i]["v"][main_key] for i in common]; xb = [b_[i]["v"][main_key] for i in common]
                T["matrice_confuzie_A_vs_B"] = confusion(xa, xb)
                po = sum(x == y for x, y in zip(xa, xb)) / len(common)
                T["precizia_acordului"] = {"n": len(common), "acord_brut": r3(po), "jumatate_interval_Wilson_95": wilson_half(po, len(common))}
        if t in ("E", "P", "V"):
            raw = ref(t) or {}
            flat = {**{k: v for k, v in raw.items() if isinstance(v, dict) and k not in ("celule", "elemente_cod", "elemente_nota")}, **raw.get("celule", {}), **raw.get("elemente_cod", {})}

            def prior(i):
                r = flat.get(i) or {}
                for k in ("nivel_echipa", "nivel_ai"):
                    if r.get(k) is not None:
                        return str(r[k])
                return r.get("cod_echipa") or r.get("cod_ai")
            for n, v in per.items():
                ids = [i for i in v if prior(i) is not None and v[i]["v"].get("cod")]
                if ids:
                    hum = [v[i]["v"]["cod"][:1] if prior(i).isdigit() else v[i]["v"]["cod"] for i in ids]
                    T.setdefault("om_ca_referinta_vs_codarea_anterioara", {})[n] = confusion(hum, [prior(i) for i in ids])
        if t == "V":
            T["scor_v2_recalculat_pe_adnotator"] = {n: v2_score_from({i: a["v"] for i, a in v.items()}) for n, v in per.items()}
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
