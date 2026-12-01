"""IncNav-X · V. Statistical Dissemination Digital Twin (prototype: a scenario simulator, not a calibrated digital twin).

The state x = the country's v2.2 codes (from coduri_v2.json, structured semantically in the KG). An intervention is a transformation of the state
(the 18 of metodologie_v2.fx, plus two new levers: P19 translation into Ukrainian/English, P20 protection of small cells).
Results for each plan (subset of interventions):
  S = the v2.2 score (the canonical engine), U = the modelled effective access (core.task_success), R = the disclosure risk (hypothetical index),
  C = the cost (HYPOTHETICAL normalised units: no real costs are published; we treat them as uncertainty).
Exact enumeration of the 2^18 plans for interventions 1–18 (P19 and P20 are orthogonal: P19 changes only the language stage of U,
P20 only R), and therefore of the 2^20 plans. Budget optimisation is exact (exhaustive search; ILP is not needed at this size).
What it does NOT do: it has no calibrated time dynamics (we have no series of real interventions), and it does not demonstrate causal effects.
"""
import base64
import itertools
import json
import math
import multiprocessing as mp
import random

import numpy as np

import core

N = 18
COST = {"diseminare": (1.0, 0.5, 2.0), "tabulare nouă": (2.0, 1.0, 4.0), "colectare nouă": (4.0, 2.0, 8.0)}  # (mean, min, max), hypothetical
EXTRA = {19: ("Rezumate și metadate în ucraineană și engleză (IGI, INS)", "diseminare", (1.0, .5, 2.0)),
         20: ("Protecția celulelor mici (rotunjire la 5, suprimare secundară) (IGI)", "diseminare", (1.5, 1.0, 3.0))}
SENS = ("age", "cit", "loc", "dis")


def risk(T, sdc):
    """HYPOTHETICAL disclosure-risk index: the share of sensitive breakdowns published without protection, on the monthly flow statistics
    (where small cells are frequent: 81% of the non-zero cells of the CA sheet have 1–4 persons). Protection (P20) reduces it by 80% (hypothetical)."""
    st = T["statistici"]; cells = 0; exp = 0
    for s in ("S1", "S2", "S5"):
        if st[s].get("p"):
            for d in SENS:
                v = st[s]["d4"].get(d)
                if v in ("n/a", None):
                    continue
                cells += 1; exp += {"yes": 1, "partial": .5}.get(v, 0)
    r = 100 * exp / cells if cells else 0
    return r * (0.2 if sdc else 1.0)


def eval_mask(m):
    ids = [i + 1 for i in range(N) if m >> i & 1]
    T = core.apply_fixes(_BASE, ids)
    s = core.score(T)["scor"]
    u0 = core.task_success(T)["U"]
    T1 = dict(T); T1["limba_straina"] = 1.0
    u1 = core.task_success(T1)["U"]
    return m, s, u0, u1, risk(T, False)


def _init(c):
    global _BASE
    _BASE = core.country(c)


def enumerate_all(c="RO", procs=None):
    procs = procs or max(1, mp.cpu_count() - 1)
    S = np.zeros(2 ** N, np.float32); U0 = np.zeros(2 ** N, np.float32); U1 = np.zeros(2 ** N, np.float32); R = np.zeros(2 ** N, np.float32)
    with mp.Pool(procs, initializer=_init, initargs=(c,)) as pool:
        for m, s, u0, u1, r in pool.imap_unordered(eval_mask, range(2 ** N), chunksize=512):
            S[m], U0[m], U1[m], R[m] = s, u0, u1, r
    return S, U0, U1, R


def shapley(v, n):
    """Exact Shapley: φ_i = Σ_{S ⊆ N∖{i}} |S|!(n−|S|−1)!/n! · (v(S ∪ {i}) − v(S)); v is an array indexed by bit mask."""
    idx = np.arange(2 ** n); size = np.array([bin(x).count("1") for x in range(2 ** n)])
    w = np.array([math.factorial(k) * math.factorial(n - k - 1) / math.factorial(n) for k in range(n)])
    phi = []
    for i in range(n):
        without = idx[(idx >> i) & 1 == 0]
        phi.append(float(np.sum(w[size[without]] * (v[without | (1 << i)] - v[without]))))
    return phi


def banzhaf_interaction(v, n):
    """The mean (Banzhaf) interaction of the pair (i, j) over all contexts: the mean of v(S∪ij) − v(S∪i) − v(S∪j) + v(S). > 0 synergy, < 0 redundancy."""
    idx = np.arange(2 ** n); out = {}
    for i, j in itertools.combinations(range(n), 2):
        S_ = idx[((idx >> i) & 1 == 0) & ((idx >> j) & 1 == 0)]
        out[(i, j)] = float(np.mean(v[S_ | (1 << i) | (1 << j)] - v[S_ | (1 << i)] - v[S_ | (1 << j)] + v[S_]))
    return out


def dependencies(v, n, tol=1e-6):
    """i depends on j if i adds nothing when j is absent but adds something when j is present (on the mean over contexts)."""
    idx = np.arange(2 ** n); dep = []
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            a = idx[((idx >> i) & 1 == 0) & ((idx >> j) & 1 == 0)]; b = idx[((idx >> i) & 1 == 0) & ((idx >> j) & 1 == 1)]
            g0 = float(np.mean(v[a | (1 << i)] - v[a])); g1 = float(np.mean(v[b | (1 << i)] - v[b]))
            if abs(g0) < tol and g1 > tol:
                dep.append({"interventie": i + 1, "depinde_de": j + 1, "castig_fara": round(g0, 3), "castig_cu": round(g1, 3)})
    return dep


def costs(draw=None, rng=None):
    c = np.zeros(N + 2, np.float32)
    for i in range(N):
        m, lo, hi = COST[core.FIX_KIND[i + 1]]
        c[i] = m if rng is None else rng.uniform(lo, hi)
    for k, (_, _, (m, lo, hi)) in EXTRA.items():
        c[k - 1] = m if rng is None else rng.uniform(lo, hi)
    return c


def plan_cost(masks, c):
    bits = ((masks[:, None] >> np.arange(N)) & 1).astype(np.float32)
    return bits @ c[:N]


def pareto(x_cost, y, z=None):
    o = np.lexsort((-y, x_cost)); best = -1e9; front = []
    for k in o:
        if y[k] > best + 1e-9:
            front.append(int(k)); best = y[k]
    return front


def main():
    S, U0, U1, R = enumerate_all()
    masks = np.arange(2 ** N)
    c0 = costs()
    base_cost = plan_cost(masks, c0)
    # 20 levers: P19 (translation) and P20 (protection) combine orthogonally
    plans = {}
    for tr in (0, 1):
        for sdc in (0, 1):
            cost = base_cost + tr * c0[18] + sdc * c0[19]
            U = U1 if tr else U0; Rk = R * (0.2 if sdc else 1)
            plans[(tr, sdc)] = (cost, U, Rk)
    # exact Shapley: S over 18 players; U over 19 (18 + translation); R over 19 (18 + protection)
    Uv = np.concatenate([U0, U1]); Rv = np.concatenate([R, R * .2])
    phS = shapley(S.astype(np.float64), N) + [0.0, 0.0]
    phU = shapley(Uv.astype(np.float64), N + 1); phU = phU[:N] + [phU[N], 0.0]
    phR = shapley(Rv.astype(np.float64), N + 1); phR = phR[:N] + [0.0, phR[N]]
    names = {**core.FIX_NAMES, **{k: v[0] for k, v in EXTRA.items()}}
    shap = [{"interventie": i + 1, "nume": names[i + 1], "tip": core.FIX_KIND.get(i + 1, EXTRA.get(i + 1, ("", "diseminare"))[1]),
             "Shapley_S": round(phS[i], 2), "Shapley_U": round(phU[i], 2), "Shapley_risc": round(phR[i], 2),
             "cost_ipotetic": float(c0[i])} for i in range(N + 2)]
    inter = banzhaf_interaction(Uv[:2 ** N].astype(np.float64), N)
    top = sorted(inter.items(), key=lambda kv: -abs(kv[1]))[:12]
    deps = dependencies(Uv[:2 ** N].astype(np.float64), N)
    # budget: exact optimum by S and by U, at the mean costs; then robustness over 400 cost draws
    budgets = {"redus": 4, "mediu": 8, "ridicat": 16}
    opt = {}
    for bn, B in budgets.items():
        res = {}
        for obj in ("S", "U"):
            best = None
            for (tr, sdc), (cost, U, Rk) in plans.items():
                val = S if obj == "S" else U
                ok = cost <= B + 1e-6
                if not ok.any():
                    continue
                k = int(np.argmax(np.where(ok, val - 1e-4 * cost, -1e9)))
                cand = (float(val[k]), k, tr, sdc)
                if best is None or cand[0] > best[0] + 1e-9:
                    best = cand
            v_, k, tr, sdc = best
            ids = [i + 1 for i in range(N) if k >> i & 1] + ([19] if tr else []) + ([20] if sdc else [])
            res[obj] = {"plan": ids, "S": round(float(S[k]), 1), "U": round(float((U1 if tr else U0)[k]), 1), "risc": round(float(R[k] * (.2 if sdc else 1)), 1),
                        "cost": round(float(plans[(tr, sdc)][0][k]), 1)}
        opt[bn] = res
    rng = np.random.default_rng(20261204); freq = np.zeros(N + 2); draws = 400; B = budgets["mediu"]
    for _ in range(draws):
        cd = costs(rng=random.Random(int(rng.integers(1e9))))
        bc = plan_cost(masks, cd); best = (-1, 0, 0, 0)
        for tr in (0, 1):
            for sdc in (0, 1):
                cost = bc + tr * cd[18] + sdc * cd[19]; U = U1 if tr else U0
                ok = cost <= B
                if ok.any():
                    k = int(np.argmax(np.where(ok, U, -1e9)))
                    if U[k] > best[0]:
                        best = (float(U[k]), k, tr, sdc)
        _, k, tr, sdc = best
        for i in range(N):
            if k >> i & 1:
                freq[i] += 1
        freq[18] += tr; freq[19] += sdc
    robust = [{"interventie": i + 1, "nume": names[i + 1], "frecventa_in_planul_optim_U": round(float(freq[i] / draws), 3)} for i in range(N + 2)]
    # Pareto frontiers (mean costs): cost–U and cost–S, with translation included as an option
    allc = np.concatenate([plans[(0, 0)][0], plans[(1, 0)][0]]); allU = np.concatenate([U0, U1]); allS = np.concatenate([S, S])
    fU = pareto(allc, allU); fS = pareto(allc, allS)

    def lab(k):
        tr = k >= 2 ** N; m = k % (2 ** N)
        return {"plan": [i + 1 for i in range(N) if m >> i & 1] + ([19] if tr else []), "cost": round(float(allc[k]), 1), "U": round(float(allU[k]), 1), "S": round(float(allS[k]), 1)}
    # shock scenarios, applied to the robust plan (mean budget, by U) and to the optimal plan by S
    shock = {}
    planU = opt["mediu"]["U"]["plan"]; planS = opt["mediu"]["S"]["plan"]

    def evalp(plan, f):
        T = core.apply_fixes(core.country("RO"), [i for i in plan if i <= N])
        if 19 in plan:
            T["limba_straina"] = 1.0
        T = f(T)
        return {"S": core.score(T)["scor"], "U": round(core.task_success(T)["U"], 1)}

    def portal_down(T):
        T["find"].update(portal="no", stable_portal="no"); return T

    def delays(T):
        for st in T["statistici"].values():
            if st.get("p") and st.get("lag") is not None:
                st["lag"] += 60
        return T

    def defchange(T):
        T["meta"]["concept"] = "no"; return T

    def strict_conf(T):
        for st in T["statistici"].values():
            if st.get("p"):
                for d in ("age", "cit"):
                    if st["d4"].get(d) in ("yes", "partial"):
                        st["d4"][d] = "protected"
        return T
    for nm, f in {"fără șoc": lambda T: T, "portal căzut": portal_down, "întârzieri administrative (+60 de zile)": delays,
                  "schimbare de definiție nedocumentată": defchange, "confidențialitate mai strictă": strict_conf}.items():
        shock[nm] = {"plan_optim_U": evalp(planU, f), "plan_optim_S": evalp(planS, f)}
    agree = len(set(planU) & set(planS)) / max(1, len(set(planU) | set(planS)))
    out = {"status": "simulated (codurile reale ale României) · hypothetical (costuri, risc) · pending_validation (U)",
           "enumerare": {"planuri": int(2 ** N), "cu_P19_P20": int(2 ** (N + 2)), "S_min_max": [float(S.min()), float(S.max())], "U_min_max": [round(float(U0.min()), 2), round(float(U1.max()), 2)]},
           "shapley": shap, "interactiuni_top": [{"pereche": [i + 1, j + 1], "interactiune_U": round(x, 3), "tip": "sinergie" if x > 0 else "redundanță"} for (i, j), x in top],
           "dependente": deps, "optim_buget": opt, "robustete_buget_mediu": robust, "suprapunere_planuri_S_vs_U": round(agree, 2),
           "pareto_cost_U": [lab(k) for k in fU], "pareto_cost_S": [lab(k) for k in fS], "socuri": shock,
           "nota_costuri": "unități ipotetice: diseminare 1 (0,5–2), tabulare nouă 2 (1–4), colectare nouă 4 (2–8); nu sunt costuri reale",
           "fara_cauzalitate": "scenariile sunt contrafactuale pe modelul de coduri; nu sunt efecte cauzale demonstrate"}
    core.write("twin.json", out)
    enc = lambda a, sc: base64.b64encode(np.round(a * sc).astype(np.uint16).tobytes()).decode()  # noqa: E731
    core.write("twin_tables.json", {"N": N, "S_x10": enc(S, 10), "U0_x100": enc(U0, 100), "U1_x100": enc(U1, 100), "R_x10": enc(R, 10),
                                    "costuri_medii": [float(x) for x in c0], "nume": {str(k): v for k, v in names.items()},
                                    "tip": {str(i + 1): core.FIX_KIND.get(i + 1, "diseminare") for i in range(N + 2)}})
    print("enumerare", out["enumerare"])
    for x in sorted(shap, key=lambda r: -r["Shapley_U"])[:8]:
        print(f'P{x["interventie"]:2d} φS {x["Shapley_S"]:5.2f} φU {x["Shapley_U"]:5.2f} φR {x["Shapley_risc"]:6.2f} {x["nume"][:60]}')
    print("optim:", json.dumps(opt, ensure_ascii=False))
    print("suprapunere S/U:", out["suprapunere_planuri_S_vs_U"], "· dependențe:", len(deps), deps[:4])
    print("interacțiuni:", out["interactiuni_top"][:5])
    print("șocuri:", json.dumps(shock, ensure_ascii=False))
    return out


if __name__ == "__main__":
    main()
