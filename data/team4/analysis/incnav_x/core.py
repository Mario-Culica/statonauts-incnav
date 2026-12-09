"""IncNav-X · the shared core (the contract between modules).

A single source of truth:
  - the v2.2 score comes from the functions in analysis/v2/metodologie_v2.py (comp, fx, d6, ...), loaded through ast, not copied;
  - the evidence comes from files the project has already produced (coduri_v2.json, results.json, nlp/, v2/cautare_portaluri.json ...);
  - every result carries a status label (STATUS), so that empirical results are not confused with simulated ones.

The statistical task model (task_space, task_success) is defined here once and is used by Invisibility,
Adversarial and Digital Twin. It is a MODEL of effective access built from the codes, not a measurement on users:
the empirical measurement comes from the User Testing Lab (retrieval.py), when there are participants.
"""
import ast
import copy
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ANALYSIS = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(ANALYSIS, "..", "..", ".."))
RESULTS = os.path.join(HERE, "results")
# the raw-data snapshot (the project release); the same variable as validare/server.py
RAW = os.environ.get("INCNAV_RAW", os.path.join(os.path.expanduser("~"), "stw"))

STATUS = {
    "empirical": "calculat din dovezi reale arhivate",
    "ai_assisted": "codat sau etichetat cu asistență AI; neverificat de oameni",
    "preliminary": "adjudecat de oameni (codurile RO, BG, PL după 8–9.12.2026)",
    "simulated": "scenariu simulat pe codurile reale; nu e un efect cauzal demonstrat",
    "synthetic": "țară sau date de test construite controlat; nu sunt date",
    "hypothetical": "parametri ipotetici (de ex. costuri normalizate); nu sunt valori reale",
    "pending_validation": "așteaptă validare umană sau experiment cu utilizatori",
    "human_validated": "validat de doi oameni independenți (încă niciun rezultat nu are această etichetă)",
    "historical": "rezultat dintr-o versiune metodologică anterioară, păstrat",
}


def L(p):
    """Absolute path with the Windows long-path prefix (the project exceeds MAX_PATH)."""
    a = os.path.abspath(p)
    return (chr(92) * 2 + "?" + chr(92) + a) if os.name == "nt" and not a.startswith(chr(92) * 2) else a


def rd(*parts):
    return json.load(open(L(os.path.join(ANALYSIS, *parts)), encoding="utf-8"))


def write(name, obj):
    os.makedirs(L(RESULTS), exist_ok=True)
    p = os.path.join(RESULTS, name)
    json.dump(obj, open(L(p), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    return p


def sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


# ------------------------------------------------------------------ the scoring engine (canonical)
_M = None


def engine():
    """The module-level functions of metodologie_v2.py (comp, fx, d6, refresh_t, ...), without the long computations (MC, Sobol)."""
    global _M
    if _M is None:
        src = open(L(os.path.join(ANALYSIS, "v2", "metodologie_v2.py")), encoding="utf-8").read()
        keep = {"S", "DIMS", "META6", "FIND5", "TRI", "U", "LEG", "PRAG"}
        body = [n for n in ast.parse(src).body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef))
                or (isinstance(n, ast.Assign) and all(isinstance(t, ast.Name) and t.id in keep for t in n.targets))]
        ns = {}
        exec(compile(ast.Module(body=body, type_ignores=[]), "metodologie_v2 (funcții)", "exec"), ns)
        _M = ns
    return _M


def codes():
    return rd("v2", "coduri_v2.json")


def country(c):
    T = copy.deepcopy(codes()["tari"][c]); T["_tara"] = c
    return T


def score(T, **kw):
    return engine()["comp"](copy.deepcopy(T), **kw)


def apply_fixes(T, ids):
    """Interventions 1–18 (the numbering of metodologie_v2.fx), applied in index order, as in the app."""
    fx = engine()["fx"]
    for f in sorted(ids):
        T = fx(T, f)
    return T


FIX_NAMES = {1: "Definiții și populație declarate corect (IGI)", 2: "Cererile de azil pentru toate cetățeniile, cu vârstă (IGI)",
             3: "Publicarea stocului de beneficiari de protecție internațională (IGI)", 4: "Publicarea cererilor în curs (IGI)",
             5: "Stocul de protecție temporară ca date deschise, declarat stoc (IGI)", 6: "Linkuri directe către fișiere (IGI)",
             7: "Calendar de publicare (IGI)", 8: "Note metodologice (IGI)", 9: "Defalcare pe județ (IGI)",
             10: "Apatrizii: licență și publicare la zi (INS)", 11: "Site stabil (IGI)", 12: "Defalcare pe dizabilitate (IGI)",
             13: "Deciziile trimestriale, structurate, pe cetățenie (IGI)", 14: "Cererile reconciliate cu Eurostat (IGI)",
             15: "Toate tabelele pe sex și clase de vârstă (IGI)", 16: "Cereri în curs și stocuri pe cetățenie (IGI)",
             17: "Apatrizii pe vârstă (INS)", 18: "Deciziile reconciliate cu Eurostat (IGI)"}
# the type of each intervention: dissemination only (the data exist, e.g. at Eurostat), new tabulation, or new collection
FIX_KIND = {1: "diseminare", 2: "diseminare", 3: "diseminare", 4: "diseminare", 5: "diseminare", 6: "diseminare", 7: "diseminare",
            8: "diseminare", 9: "tabulare nouă", 10: "diseminare", 11: "diseminare", 12: "colectare nouă", 13: "diseminare",
            14: "diseminare", 15: "diseminare", 16: "tabulare nouă", 17: "tabulare nouă", 18: "diseminare"}

# ------------------------------------------------------------------ the statistical task space
POP = {"S1": "solicitanți de azil (cereri, flux)", "S2": "decizii în primă instanță", "S3": "solicitanți de azil (cereri în curs, stoc)",
       "S4": "beneficiari de protecție internațională (stoc)", "S5": "beneficiari de protecție temporară (stoc)", "S6": "apatrizi (stoc)",
       "S7": "persoane strămutate intern (stoc)"}
POP_GROUP = {"S1": "solicitanți de azil", "S3": "solicitanți de azil", "S2": "solicitanți de azil", "S4": "refugiați și protecție subsidiară",
             "S5": "protecție temporară", "S6": "apatrizi", "S7": "IDP"}
NEED = {"total": "cifra totală, la zi", "serie": "seria în timp (tendința pe 24 de luni)", "sex": "pe sex", "age": "pe vârstă", "cit": "pe cetățenie", "loc": "pe județ (geografie)", "dis": "pe dizabilitate"}
SENSITIVE = {"cit", "age", "loc", "dis"}  # breakdowns where small cells can identify persons (the confidentiality requirement)
# parsable without manual intervention (the pandas test on the real files, Romania's D2 diagnosis); unknown elsewhere
PARSE = {"RO": 0.0}
# the user profiles: what they ask for, not who they are (we do not claim representativeness)
USERS = {
    "cercetător": {"needs": ["total", "serie", "sex", "age", "cit"], "machine": True, "lang": "național", "tehnic": "ridicat"},
    "student": {"needs": ["total", "serie"], "machine": False, "lang": "național", "tehnic": "mediu"},
    "decident public": {"needs": ["total", "loc"], "machine": False, "lang": "național", "tehnic": "mediu"},
    "jurnalist": {"needs": ["total", "serie"], "machine": False, "lang": "național", "tehnic": "mediu"},
    "ONG local": {"needs": ["total", "loc", "age"], "machine": False, "lang": "național", "tehnic": "scăzut"},
    "utilizator fără competențe tehnice": {"needs": ["total"], "machine": False, "lang": "național", "tehnic": "scăzut"},
    "persoană strămutată (nu vorbește limba națională)": {"needs": ["total"], "machine": False, "lang": "străină", "tehnic": "scăzut"},
    "utilizator cu nevoi de accesibilitate": {"needs": ["total"], "machine": False, "lang": "național", "accessible": True, "tehnic": "mediu"},
}
# the formal links between modules, the pathway stages and the D1–D7 components
MODULE_MAP = {
    "Observatory": {"etape": ["A disponibil", "T la zi"], "D": ["D1", "D3", "D7"], "produce": "dovezi versionate, schimbări, alerte"},
    "Knowledge Graph": {"etape": ["Cov acoperă populația", "C interpretat corect"], "D": ["D5", "D6"], "produce": "concepte, comparabilitate, contradicții"},
    "Invisibility": {"etape": "toate", "D": ["D1", "D2", "D3", "D4", "D5", "D7"], "produce": "unde și de ce o nevoie de informație e blocată"},
    "User Retrieval": {"etape": ["F găsibil", "Acc accesibil", "C interpretat corect"], "D": ["D7"], "produce": "măsurarea empirică a etapelor (calibrarea lui U)"},
    "Adversarial": {"etape": "—", "D": ["D1", "D2", "D3", "D4", "D5", "D6", "D7"], "produce": "unde scorul și accesul diverg; vulnerabilități"},
    "Digital Twin": {"etape": "toate", "D": ["D1", "D2", "D3", "D4", "D5", "D6", "D7"], "produce": "planuri de intervenție după acces, scor, risc, cost"},
}
STAGES = ["A disponibil", "Cov acoperă populația", "F găsibil", "Acc accesibil", "R reutilizabil", "T la zi", "C interpretat corect"]


def covv(st):
    """Coverage of a statistic's structured release: missing = 1; None (a human code 'unknown') = 0.5, as in the score."""
    return .5 if ("cov" in st and st["cov"] is None) else st.get("cov", 1)


def _tri(v):
    return {"yes": 1.0, "protected": 1.0, "partial": .5, "no": 0.0}.get(v, .5)


def prep(T):
    """Copy of the state with timeliness recomputed from delay and regularity (refresh_t), as in the score: U and S see the same state."""
    T = copy.deepcopy(T); engine()["refresh_t"](T)
    return T


def risk_flag(T, s, n):
    """The confidentiality requirement: a sensitive breakdown published "da" (not "protected") on a monthly flow statistic."""
    st = T["statistici"].get(s, {})
    return n in SENSITIVE and s in ("S1", "S2", "S5") and (st.get("d4") or {}).get(n) == "yes" and not T.get("_sdc")


def task_space(T, users=USERS):
    """All tasks (statistic × need × user) applicable to country T. A breakdown need coded 'n/a' is not a task."""
    out = []
    for s in [k for k in POP if k in T["statistici"]]:
        st = T["statistici"][s]
        if s == "S7" and not st.get("aplicabil"):
            continue
        for u, prof in users.items():
            for n in prof["needs"]:
                if n not in ("total", "serie"):
                    d4 = st.get("d4") or {}
                    if d4.get(n) == "n/a":
                        continue
                out.append((s, n, u))
    return out


def stage_values(T, s, n, u, users=USERS, lang_ok=None):
    """The probability (in the sense of an average over the evidence, NOT calibrated on people) of passing each stage, conditional on the previous stages.
    The stages are conjunctive: a task that fails at A cannot go on to F. The 0.5 values come from "partial" or unknown codes."""
    st = T["statistici"][s]; prof = users[u]
    if lang_ok is None:
        lang_ok = T.get("limba_straina", 0.0)  # C5: statistics also published in Ukrainian or English (Romania: 0 of 8)
    rel = [st] + ([st["full"]] if st.get("full") else [])

    def best(q):  # the best publication for property q, weighted by coverage (as in v2.2)
        vals = [(covv(st) if r is st else 1.0) * q(r) for r in rel]
        return max(vals) if vals else 0.0
    A = 1.0 if st.get("p") else 0.0
    if not A:
        return dict(zip(STAGES, [0.0] * 7)), "A"
    cov = max(covv(st), 1.0 if st.get("full") else 0.0)
    if n in ("total", "serie"):
        detail = 1.0
    else:
        detail = best(lambda r: _tri((r.get("d4") or {}).get(n, "no")))
    Cov = cov * detail if n not in ("total", "serie") else cov
    F = sum(_tri(T["find"][k]) for k in ("link", "portal", "calendar", "stable_site", "stable_portal")) / 5
    Acc = 1.0
    if prof["lang"] == "străină":
        Acc = lang_ok
    if prof.get("accessible"):
        Acc = best(lambda r: max(float(r.get("f", 0)), float(r.get("accesibil", 0))))  # untagged PDF = barrier; structured or accessible PDF (P23) = accessible
    if prof.get("tehnic") == "scăzut" and n != "total" and st.get("f"):
        # without technical skills, a breakdown in a file that needs manual processing is not accessible
        pz = T["_parsabil"] if T.get("_parsabil") is not None else PARSE.get(T.get("_tara"), .5)
        Acc = min(Acc, pz)
    R = best(lambda r: (float(r.get("f", 0)) + (r.get("lic") if r.get("lic") is not None else .5)) / 2) if prof["machine"] else 1.0
    if n == "serie":  # a trend needs regularity, not just an up-to-date latest publication
        Tm = best(lambda r: r.get("reg") if r.get("reg") is not None else (r.get("t") if r.get("t") is not None else .5))
    else:
        Tm = best(lambda r: r.get("t") if r.get("t") is not None else .5)
    C = (_tri(T["meta"]["pop"]) + _tri(T["meta"]["concept"])) / 2
    v = dict(zip(STAGES, [A, Cov, F, Acc, R, Tm, C]))
    first_fail = next((k for k in STAGES if v[k] == 0), None)
    return v, first_fail


def task_success(T, users=USERS, lang_ok=None):
    """U(T): the mean, over all tasks, of the product of the stages (conjunctive, non-compensatory model). Plus the losses per stage."""
    T = prep(T); tasks = task_space(T, users)
    tot, by_stage_loss, by_user, by_pop = 0.0, {k: 0.0 for k in STAGES}, {}, {}
    for s, n, u in tasks:
        v, _ = stage_values(T, s, n, u, users, lang_ok)
        p = 1.0
        for k in STAGES:
            before = p; p *= v[k]; by_stage_loss[k] += before - p
        tot += p
        by_user.setdefault(u, []).append(p); by_pop.setdefault(POP_GROUP[s], []).append(p)
    N = len(tasks) or 1
    return {"U": 100 * tot / N, "n_sarcini": len(tasks),
            "pierdere_pe_etapa": {k: round(100 * x / N, 2) for k, x in by_stage_loss.items()},
            "pe_utilizator": {k: round(100 * sum(x) / len(x), 1) for k, x in by_user.items()},
            "pe_populatie": {k: round(100 * sum(x) / len(x), 1) for k, x in by_pop.items()}}


def effective_inclusion(T, users=USERS):
    """The chain A → F → R → C, with empirical conditional probabilities over the task space (does not assume the stages are independent):
    P(A∩Cov∩F∩Acc∩R∩T∩C) = P(A) · P(Cov|A) · P(F|A,Cov) · ... ; the conditionals are ratios of cumulative products."""
    T = prep(T); tasks = task_space(T, users); N = len(tasks) or 1
    cum = [0.0] * (len(STAGES) + 1); cum[0] = N
    for s, n, u in tasks:
        v, _ = stage_values(T, s, n, u, users)
        p = 1.0
        for i, k in enumerate(STAGES):
            p *= v[k]; cum[i + 1] += p
    cond = {STAGES[i]: (cum[i + 1] / cum[i] if cum[i] else 0.0) for i in range(len(STAGES))}
    # the multi-state representation (absorbing Markov chain): state k → k+1 with P_cond(k), otherwise absorption into "blocked at k".
    stop = {"blocat la " + STAGES[i]: round((cum[i] - cum[i + 1]) / N, 4) for i in range(len(STAGES))}
    stop["incluziune efectivă"] = round(cum[-1] / N, 4)
    risky = sum(1 for s, n, u in tasks if risk_flag(T, s, n))
    return {"P_cumulat": {STAGES[i]: round(cum[i + 1] / N, 4) for i in range(len(STAGES))},
            "P_conditionat": {k: round(x, 4) for k, x in cond.items()},
            "blocaj_dominant": min(cond, key=cond.get), "multistare_starea_finala": stop,
            "etape_parcurse_in_medie": round(sum(cum[1:]) / N, 3),
            "sarcini_cu_risc_de_confidentialitate": {"n": risky, "din": N, "nota": "o defalcare sensibilă publicată fără protecție pe o statistică lunară"}}
