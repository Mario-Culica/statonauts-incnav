"""IncNav-X · V. Digital Twin, the extension: the model of the institutional system, new levers, constraints, opportunity cost,
additional scenarios, distributions and the tables for Bulgaria and Poland.

- The system: a graph built from the Knowledge Graph (publishers, producers) and from the coded channels: institutions → databases → portals →
  flows → users. A bottleneck = a flow that reaches Eurostat but not the national public.
- New levers (P21–P25), on top of the 18 + P19, P20: API, improved portal search, accessible PDFs, alternative aggregates with protection,
  automation of the flows (up-to-date monthly publication). With 25 levers, exact enumeration (2^25) is no longer feasible: we use Shapley via
  permutation sampling (with standard error) and local search for the budget optimum; the approximation is checked on the problem with 18
  levers, where we know the exact optimum.
- Constraints: budget (hypothetical), institutional capacity (number of interventions per institution), time (hypothetical durations per type, ≤ 12 months per institution).
"""
import copy
import json
import random

import numpy as np

import core
import digital_twin as dt

DUR = {"diseminare": 3, "tabulare nouă": 6, "colectare nouă": 12}  # months, hypothetical
EXTRA = {21: ("API pentru seriile lunare (IGI, data.gov.ro)", "diseminare", 1.5), 22: ("Căutare îmbunătățită: metadate și cuvinte-cheie pe portal (data.gov.ro)", "diseminare", .5),
         23: ("PDF-uri accesibile (etichetate) pentru publicările complete (IGI, INS)", "diseminare", 1.0),
         24: ("Agregate alternative cu protecție: trimestre și grupuri de cetățenii (IGI)", "tabulare nouă", 1.5),
         25: ("Automatizarea fluxului de publicare: lunar, la zi (IGI)", "diseminare", 2.0),
         26: ("Fișiere ordonate, citibile automat: un tabel pe foaie, antetul pe primul rând (IGI, INS)", "diseminare", .5)}


def inst(i):
    n = core.FIX_NAMES.get(i) or dt.EXTRA.get(i, ("",))[0] or EXTRA.get(i, ("",))[0]
    return "INS" if "(INS)" in n else "IGI, INS" if "IGI, INS" in n else "data.gov.ro" if "data.gov.ro)" in n and "IGI" not in n else "IGI"


def kind(i):
    return core.FIX_KIND.get(i) or (dt.EXTRA[i][1] if i in dt.EXTRA else EXTRA[i][1])


def cost(i):
    if i in EXTRA:
        return EXTRA[i][2]
    if i in dt.EXTRA:
        return dt.EXTRA[i][2][0]
    return dt.COST[core.FIX_KIND[i]][0]


def apply(T, plan):
    T = core.apply_fixes(T, [i for i in plan if i <= 18])
    st = T["statistici"]
    if 19 in plan:
        T["limba_straina"] = 1.0
    if 20 in plan or 24 in plan:
        T["_sdc"] = True
    if 21 in plan:
        for k in ("S1", "S5"):
            if st[k].get("p"):
                st[k]["f"] = 1
        T["find"]["portal"] = "yes"
    if 22 in plan:
        T["find"]["portal"] = "yes"; T["find"]["stable_portal"] = "yes"
    if 23 in plan:
        for c in st.values():
            if c.get("full"):
                c["full"]["accesibil"] = 1
            if c.get("p") and not c.get("f"):
                c["accesibil"] = 1
    if 24 in plan:
        for k in ("S1", "S2", "S5"):
            if st[k].get("p"):
                for d in ("cit", "age"):
                    if st[k]["d4"].get(d) == "no":
                        st[k]["d4"][d] = "protected"
    if 26 in plan:
        T["_parsabil"] = 1.0  # addresses vulnerability A08 (0 of 3 Romanian files can be read without manual intervention)
    if 25 in plan:
        for k, c in st.items():
            if c.get("p") and c.get("f") and k in ("S1", "S3", "S5"):
                c["lag"] = min(c.get("lag") or 30, 15); c["reg"] = 1.0
    return T


def U_of(T):
    return core.task_success(T)["U"]


def system_graph(c="RO"):
    kg = core.rd("incnav_x", "results", "kg.json")
    T = core.country(c); st = T["statistici"]
    nodes = {"IGI": "instituție producătoare", "INS": "instituție producătoare", "Eurostat": "publicator internațional", "UNHCR": "publicator internațional",
             "data.gov.ro": "portal național", "igi.mai.gov.ro": "site instituțional", "INS (recensământ, Tempo)": "site instituțional",
             "baza IGI (registrul de azil și imigrare)": "bază de date administrativă", "utilizatori naționali": "utilizatori"}
    flows = []
    for s in ("S1", "S2", "S3", "S4", "S5"):
        flows.append({"de_la": "baza IGI (registrul de azil și imigrare)", "la": "Eurostat", "statistica": s, "exista": True, "sursa": "Reg. 862/2007; seriile Eurostat RO"})
        nat = st[s].get("p")
        flows.append({"de_la": "baza IGI (registrul de azil și imigrare)", "la": "data.gov.ro" if st[s].get("f") else "igi.mai.gov.ro", "statistica": s, "exista": bool(nat),
                      "acoperire": st[s].get("cov", 1) if nat else 0})
    flows.append({"de_la": "INS", "la": "INS (recensământ, Tempo)", "statistica": "S6", "exista": bool(st["S6"].get("p"))})
    flows.append({"de_la": "INS", "la": "Eurostat", "statistica": "S6", "exista": True})
    for f in flows:
        f["la_utilizatori"] = f["la"] in ("data.gov.ro", "igi.mai.gov.ro", "INS (recensământ, Tempo)") and f["exista"]
    pubs = sorted({x["publisher"] for x in kg["afirmatii"] if x.get("publisher")})
    block = [f"{f['statistica']}: ajunge la Eurostat, nu ajunge la public" for f in flows if f["la"] in ("data.gov.ro", "igi.mai.gov.ro") and not f["exista"]]
    block += [f"{f['statistica']}: publicat structurat doar pentru {round(100 * f['acoperire'])}% din populație" for f in flows if f.get("acoperire") is not None and 0 <= f["acoperire"] < 1 and f["exista"]]
    deps = [{"interventie": 17, "cere": 10, "motiv": "găsită automat (twin.json): fără P10, P17 nu aduce nimic"},
            {"interventie": 16, "cere": "3 sau 4", "motiv": "cetățenia pentru S3/S4 are sens doar dacă S3/S4 sunt publicate"},
            {"interventie": 24, "cere": 20, "motiv": "agregatele alternative au sens doar cu o regulă de protecție"},
            {"interventie": 21, "cere": "datele structurate (2, 5)", "motiv": "un API peste fișiere incomplete transmite aceeași acoperire"}]
    return {"tara": c, "noduri": nodes, "fluxuri": flows, "blocaje": block, "dependente": deps, "publicatori_din_KG": pubs,
            "status": "empirical (fluxuri din coduri și KG) · structura instituțională simplificată"}


def shapley_perm(base, levers, n_perm=600, seed=11):
    """Shapley via permutation sampling (Castro et al. 2009): φ_i = the mean marginal contribution of i in random order; the standard error is reported."""
    rng = random.Random(seed); contrib = {i: [] for i in levers}; cache = {}

    def v(sset):
        k = tuple(sorted(sset))
        if k not in cache:
            cache[k] = U_of(apply(copy.deepcopy(base), k))
        return cache[k]
    for _ in range(n_perm):
        order = levers[:]; rng.shuffle(order); cur = []; prev = v(cur)
        for i in order:
            cur.append(i); val = v(cur); contrib[i].append(val - prev); prev = val
    return {i: {"phi_U": round(float(np.mean(x)), 2), "eroare_standard": round(float(np.std(x) / np.sqrt(len(x))), 2)} for i, x in contrib.items()}


def local_search(base, levers, B, starts=8, seed=5, cap=None, months=None):
    """Approximate budget optimum (and optionally capacity and time): greedy start by U/cost + local search (add, remove, swap)."""
    rng = random.Random(seed)

    def feas(P):
        if sum(cost(i) for i in P) > B + 1e-9:
            return False
        if cap:
            for ins, k in cap.items():
                if sum(1 for i in P if ins in inst(i)) > k:
                    return False
        if months:
            for ins in ("IGI", "INS"):
                if sum(DUR[kind(i)] for i in P if ins in inst(i)) > months:
                    return False
        return True
    cache = {}

    def val(P):
        k = tuple(sorted(P))
        if k not in cache:
            cache[k] = U_of(apply(copy.deepcopy(base), k))
        return cache[k]
    best = (val([]), [])
    for s in range(starts):
        P = []
        cand = levers[:]; rng.shuffle(cand)
        improved = True
        while improved:
            improved = False
            for i in sorted(cand, key=lambda i: -(val(P + [i]) - val(P)) / cost(i)):
                if i not in P and feas(P + [i]) and val(P + [i]) > val(P) + 1e-9:
                    P = P + [i]; improved = True; break
        for _ in range(60):
            moves = [P + [i] for i in levers if i not in P] + [[x for x in P if x != j] for j in P] + [[x for x in P if x != j] + [i] for j in P for i in levers if i not in P]
            moves = [m for m in moves if feas(m)]
            if not moves:
                break
            m = max(moves, key=val)
            if val(m) > val(P) + 1e-9:
                P = m
            else:
                break
        if val(P) > best[0]:
            best = (val(P), sorted(P))
    return {"plan": best[1], "U": round(best[0], 1), "cost": round(sum(cost(i) for i in best[1]), 1), "S": core.score(apply(copy.deepcopy(base), best[1]))["scor"]}


def main():
    base = core.country("RO"); tw = core.rd("incnav_x", "results", "twin.json")
    out = {"status": "simulated · costuri, durate și capacități ipotetice · U = model necalibrat", "sistem": {c: system_graph(c) for c in ("RO", "BG", "PL")}}
    # check of the approximation: local search on the problem with 18 levers + P19, P20 against the known exact optimum
    exact = tw["optim_buget"]["mediu"]["U"]
    approx18 = local_search(base, list(range(1, 21)), 8)
    out["verificarea_aproximarii"] = {"exact (enumerare)": exact, "cautare_locala": approx18, "diferenta_U": round(exact["U"] - approx18["U"], 1)}
    levers = list(range(1, 27))
    out["shapley_26_parghii (permutări)"] = {str(i): dict(v, nume=(core.FIX_NAMES.get(i) or dt.EXTRA.get(i, (EXTRA.get(i, ("",))[0],))[0]), tip=kind(i), institutie=inst(i))
                                             for i, v in shapley_perm(base, levers).items()}
    out["optim_26_parghii"] = {bn: local_search(base, levers, B) for bn, B in (("redus", 4), ("mediu", 8), ("ridicat", 16))}
    out["constrangeri"] = {"capacitate IGI ≤ 4 intervenții": local_search(base, levers, 8, cap={"IGI": 4}),
                           "timp: ≤ 12 luni de lucru pe instituție": local_search(base, levers, 8, months=12),
                           "ambele": local_search(base, levers, 8, cap={"IGI": 4}, months=12)}
    oS, oU = tw["optim_buget"]["mediu"]["S"], tw["optim_buget"]["mediu"]["U"]
    out["cost_de_oportunitate"] = {"planul_optim_dupa_scor": {"U": oS["U"], "U_pierdut_fata_de_optimul_dupa_acces": round(oU["U"] - oS["U"], 1), "la_acelasi_buget": oS["cost"]},
                                   "pe_interventie (U pierdut dacă bugetul ei mergea la cea mai bună alternativă)": {}}
    phi = out["shapley_26_parghii (permutări)"]; best_rate = max(v["phi_U"] / cost(int(i)) for i, v in phi.items())
    for i, v in phi.items():
        out["cost_de_oportunitate"]["pe_interventie (U pierdut dacă bugetul ei mergea la cea mai bună alternativă)"][i] = round(best_rate * cost(int(i)) - v["phi_U"], 2)
    # additional scenarios, on the optimal plan by access (mean budget, 25 levers)
    plan = out["optim_26_parghii"]["mediu"]["plan"]

    def ev(T):
        return {"S": core.score(T)["scor"], "U": round(U_of(T), 1)}

    def surge(T):  # hypothetical: a sudden rise in applications delays the monthly publication by 30 days
        for c in T["statistici"].values():
            if c.get("p") and c.get("lag") is not None:
                c["lag"] += 30
        return T

    def law(T):  # a new statistic becomes mandatory (like S7): the denominator grows, and the statistic is not yet published
        T["statistici"]["S7"] = {"aplicabil": True, "p": 0}; return T
    out["scenarii_suplimentare"] = {"fără șoc": ev(apply(core.country("RO"), plan)), "creștere bruscă a cererilor (+30 de zile întârziere, ipotetic)": ev(surge(apply(core.country("RO"), plan))),
                                    "modificare legislativă: o statistică nouă obligatorie": ev(law(apply(core.country("RO"), plan)))}
    # distributions: the uncertainty of the "partial" value (0.35–0.65) for the two optimal plans (18 levers)
    orig = core._tri; rng = random.Random(3); dist = {"plan_optim_U": [], "plan_optim_S": []}
    for _ in range(150):
        pv = rng.uniform(.35, .65); core._tri = lambda v, pv=pv: {"yes": 1.0, "protected": 1.0, "partial": pv, "no": 0.0}.get(v, .5)
        dist["plan_optim_U"].append(U_of(dt_apply(oU["plan"]))); dist["plan_optim_S"].append(U_of(dt_apply(oS["plan"])))
    core._tri = orig
    q = lambda x: [round(float(np.percentile(x, p)), 1) for p in (5, 50, 95)]  # noqa: E731
    out["distributii_U (P5, mediana, P95; cod parțial 0,35–0,65)"] = {k: q(v) for k, v in dist.items()}
    out["planul_optim_U_e_mai_bun_in"] = round(float(np.mean([a > b for a, b in zip(dist["plan_optim_U"], dist["plan_optim_S"])])), 3)
    core.write("twin_ext.json", out)
    # the tables for Bulgaria and Poland (interventions 1–18, formulated for Romania, applied mechanically)
    for c in ("BG", "PL"):
        S, U0, U1, R = dt.enumerate_all(c)
        import base64
        enc = lambda a, sc: base64.b64encode(np.round(a * sc).astype(np.uint16).tobytes()).decode()  # noqa: E731
        tb = core.rd("incnav_x", "results", "twin_tables.json")
        core.write(f"twin_tables_{c}.json", {**{k: tb[k] for k in ("N", "costuri_medii", "nume", "tip")}, "S_x10": enc(S, 10), "U0_x100": enc(U0, 100), "U1_x100": enc(U1, 100), "R_x10": enc(R, 10),
                                              "nota": "intervențiile au fost formulate pentru România și aplicate mecanic; pentru o țară reală ar trebui reformulate"})
        print(c, "S", float(S.min()), "→", float(S.max()), "· U", round(float(U0.min()), 1), "→", round(float(U1.max()), 1))
    print("aproximare:", out["verificarea_aproximarii"]["diferenta_U"], "· optim 26:", {k: (v["plan"], v["U"]) for k, v in out["optim_26_parghii"].items()})
    print("constrângeri:", {k: (v["plan"], v["U"]) for k, v in out["constrangeri"].items()})
    print("scenarii:", out["scenarii_suplimentare"]); print("distribuții:", out["distributii_U (P5, mediana, P95; cod parțial 0,35–0,65)"], out["planul_optim_U_e_mai_bun_in"])
    print("blocaje RO:", out["sistem"]["RO"]["blocaje"])
    return out


def dt_apply(plan):
    return apply(core.country("RO"), plan)


if __name__ == "__main__":
    main()
