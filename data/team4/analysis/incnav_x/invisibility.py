"""IncNav-X · II. Statistical Invisibility Index.

Tensorul vizibilității: V[s, n, u, k] ∈ [0, 1] pentru statistica s, nevoia n (total sau o defalcare), profilul de utilizator u
și tipul de invizibilitate k (cele 10 tipuri). Măști explicite:
  M_app = 0 unde nevoia nu se aplică (de ex. cetățenia la apatrizi) → celula iese din calcul;
  M_conf = 1 unde lipsa e o suprimare justificată (cod „protected”) → nu e invizibilitate negativă, e raportată separat;
  M_unk  = 1 unde dovezile sunt insuficiente → celula intră cu limitele [0, 1] (identificare parțială), nu cu o valoare ghicită.
Invizibilitatea producției (k = 1) e raportată separat: ține de dimensiunea Data Production, nu de Data Dissemination.

Ce NU face indicele: nu estimează câte persoane sunt neacoperite. Asta cere un numitor populațional valid, și îl raportăm
doar unde există (§ persoane_neacoperite).
"""
import os
import random
import statistics

import core

TYPES = ["1 producție", "2 publicare", "3 acoperire", "4 semantică", "5 descoperire", "6 accesibilitate", "7 temporală", "8 granularitate", "9 reutilizare", "10 interpretare"]
STATE_PROD = {"publicat": 1.0, "publicat_partial": 1.0, "suprimat_justificat": 1.0, "produs_nepublicat": 1.0, "neprodus": 0.0, "nepublicat_productie_neverificata": None}


def kg_flags():
    """Alertele semantice ale grafului, pe statistică (folosite la tipurile 4 și 10)."""
    try:
        k = core.rd("incnav_x", "results", "kg.json")
    except Exception:
        return {}
    f = {}
    for a in k["alerte"]:
        f.setdefault(a["statistic"], set()).add(a["type"])
    return f


def cell(T, stare, s, n, u, flags, users=core.USERS):
    """Vizibilitatea pe fiecare tip, pentru o sarcină. Valori None = necunoscut (intră cu limite)."""
    st = T["statistici"][s]; prof = users[u]
    v = {t: 1.0 for t in TYPES}; mask = {"protejat": False, "necunoscut": []}
    v["1 producție"] = STATE_PROD.get(stare.get(s, "publicat"), None)
    if not st.get("p"):
        v["2 publicare"] = 0.0 if v["1 producție"] != 0.0 else 1.0  # neprodus → nu e o problemă de publicare
        for t in TYPES[2:]:
            v[t] = 0.0
        return v, mask
    rel = [st] + ([st["full"]] if st.get("full") else [])
    tri = {"yes": 1.0, "protected": 1.0, "partial": .5, "no": 0.0}

    def best(q, cov_w=True):
        return max(((st.get("cov", 1) if (r is st and cov_w) else 1.0) * q(r)) for r in rel)
    v["3 acoperire"] = max(st.get("cov", 1), 1.0 if st.get("full") else 0.0)
    sem = (tri.get(T["meta"]["pop"], .5) + tri.get(T["meta"]["concept"], .5)) / 2
    if "undeclared_subpopulation" in flags.get(s, set()):
        sem = min(sem, .5)
    v["4 semantică"] = sem
    v["5 descoperire"] = sum(tri.get(T["find"][k], .5) for k in core.FIND5) / 5 if hasattr(core, "FIND5") else sum(tri.get(T["find"][k], .5) for k in ("link", "portal", "calendar", "stable_site", "stable_portal")) / 5
    v["6 accesibilitate"] = (T.get("limba_straina", 0.0) if prof["lang"] == "străină" else 1.0) * (best(lambda r: float(r.get("f", 0)), False) if prof.get("accessible") else 1.0)
    tv = best(lambda r: r.get("t") if r.get("t") is not None else None if False else (r.get("t") if r.get("t") is not None else -1), False)
    if tv < 0:
        v["7 temporală"] = None; mask["necunoscut"].append("7 temporală")
    else:
        v["7 temporală"] = tv
    if n != "total":
        codes_ = [(r.get("d4") or {}).get(n, "no") for r in rel]
        if "protected" in codes_:
            mask["protejat"] = True
        v["8 granularitate"] = best(lambda r: tri.get((r.get("d4") or {}).get(n, "no"), .5))
    if prof["machine"]:
        lic = [r.get("lic") for r in rel]
        if all(x is None for x in lic) and not any(r.get("f") for r in rel):
            v["9 reutilizare"] = 0.0
        else:
            v["9 reutilizare"] = best(lambda r: (float(r.get("f", 0)) + (r.get("lic") if r.get("lic") is not None else .5)) / 2)
            if any(x is None for x in lic):
                mask["necunoscut"].append("9 reutilizare (licență)")
    v["10 interpretare"] = 0.5 if flags.get(s, set()) & {"concept_conflict", "definition_change"} else tri.get(T["meta"]["concept"], .5)
    return v, mask


def index(c, T=None):
    T = core.prep(T or core.country(c))
    diag = core.rd("v2", "rezultate_v2.json")["diagnostice_v2"]["tari"].get(c, {})
    stare = diag.get("stare", {}); flags = kg_flags() if c == "RO" else {}
    tasks = core.task_space(T)
    # statisticile nepublicate nu au defalcări codate: sarcinile lor se construiesc pe nevoile profilului
    rows = []
    for s, n, u in tasks:
        v, m = cell(T, stare, s, n, u, flags)
        rows.append((s, n, u, v, m))
    heat, heat_lo, heat_hi = {}, {}, {}
    for s in sorted({r[0] for r in rows}):
        for t in TYPES:
            vals = [r[3][t] for r in rows if r[0] == s and not (t == "8 granularitate" and r[4]["protejat"])]
            known = [x for x in vals if x is not None]
            if not vals:
                continue
            heat.setdefault(s, {})[t] = round(1 - (statistics.mean(known) if known else .5), 3)
            heat_lo.setdefault(s, {})[t] = round(1 - (sum(known) + (len(vals) - len(known))) / len(vals), 3)
            heat_hi.setdefault(s, {})[t] = round(1 - sum(known) / len(vals), 3)
    # cauza dominantă: primul tip (în ordinea traseului) la care sarcina pierde cel mai mult
    first = {t: 0 for t in TYPES}
    for s, n, u, v, m in rows:
        gaps = [(t, 1 - (v[t] if v[t] is not None else .5)) for t in TYPES[1:]]
        t, g = max(gaps, key=lambda x: x[1])
        if g > 0:
            first[t] += 1
    dissem = TYPES[1:]
    by_pop = {}
    for s, n, u, v, m in rows:
        x = [1 - (v[t] if v[t] is not None else .5) for t in dissem]
        by_pop.setdefault(core.POP_GROUP[s], []).append(1.0 if any(xx == 1 for xx in x) else 0.0)  # sarcină blocată
    pop = {k: round(100 * statistics.mean(x), 1) for k, x in by_pop.items()}
    # SII = ponderea nevoilor de informație complet blocate: cel puțin un tip de diseminare are vizibilitate 0 (sarcina nu poate reuși).
    # Limitele: necunoscutele ca 0 (blocate, sus) sau ca 1 (deblocate, jos). Profilul pe tipuri (harta) arată de ce.
    def blocked(v, u):
        return any((v[t] if v[t] is not None else u) == 0 for t in dissem)
    sii = 100 * statistics.mean(blocked(v, .5) for *_, v, m in rows) if rows else 0
    sii_lo = 100 * statistics.mean(blocked(v, 1.0) for *_, v, m in rows) if rows else 0
    sii_hi = 100 * statistics.mean(blocked(v, 0.0) for *_, v, m in rows) if rows else 0
    prof = {t: round(100 * statistics.mean(1 - (v[t] if v[t] is not None else .5) for *_, v, m in rows), 1) for t in TYPES} if rows else {}
    prod = [v["1 producție"] for *_, v, m in rows]
    return {"tara": c, "SII": round(sii, 1), "SII_limite": [round(sii_lo, 1), round(sii_hi, 1)], "sarcini": len(rows), "deficit_mediu_pe_tip": prof,
            "invizibilitate_productie_separat": {"sarcini_cu_productie_neverificata": sum(1 for x in prod if x is None), "sarcini_neproduse": sum(1 for x in prod if x == 0)},
            "harta": heat, "harta_limite": {"jos": heat_lo, "sus": heat_hi}, "cauza_dominanta": first, "pe_populatie": pop,
            "inegalitate_intre_populatii": round(max(pop.values()) - min(pop.values()), 1) if pop else None,
            "celule_protejate_excluse": sum(1 for *_, m in rows if m["protejat"])}


def inclusion_gap(c):
    """Statistical Inclusion Gap: disponibilitate nominală → acoperire → acces efectiv → interpretare corectă."""
    T = core.country(c); st = T["statistici"]; S6 = [k for k in core.engine()["S"]]
    nominal = 100 * sum(1 for k in S6 if st[k].get("p")) / 6
    covered = 100 * sum(max(st[k].get("cov", 1), 1 if st[k].get("full") else 0) for k in S6 if st[k].get("p")) / 6
    ei = core.effective_inclusion(T)
    pc = ei["P_cumulat"]
    return {"disponibilitate_nominala": round(nominal, 1), "acoperire_ajustata": round(covered, 1),
            "acces_efectiv_model (până la reutilizare)": round(100 * pc["R reutilizabil"], 1), "interpretat_corect_model": round(100 * pc["C interpretat corect"], 1),
            "decalaj_total": round(nominal - 100 * pc["C interpretat corect"], 1), "P_conditionat": ei["P_conditionat"], "blocaj_dominant": ei["blocaj_dominant"],
            "status": "model pe coduri; probabilitățile nu sunt calibrate pe utilizatori (pending_validation)"}


def persons_uncovered():
    """Doar unde există un numitor populațional valid (Eurostat sau UNHCR pentru aceeași populație și perioadă)."""
    R = core.rd("out", "results.json")
    s = R["series_asylum"]; ca = sum(r["igi_ca"] for r in s); tot = sum(r["es_total"] for r in s)
    tp = R["series_tp"][-1]
    return [{"statistica": "S1 cereri de azil", "perioada": f"{s[0]['month']}–{s[-1]['month']}", "in_publicarea_structurata": ca, "numitor_Eurostat": tot,
             "neacoperite_in_fisierul_structurat": tot - ca, "pondere": round(100 * (tot - ca) / tot, 1), "nota": "cererile apar doar în comunicate anuale, fără serie și defalcări"},
            {"statistica": "S5 protecție temporară (stoc)", "perioada": tp["month"], "in_publicarea_structurata": 0, "numitor_Eurostat": tp["es_stock"],
             "neacoperite_in_fisierul_structurat": tp["es_stock"], "pondere": 100.0, "nota": "fișierul deschis numără permise emise în lună (flux), nu persoanele aflate în protecție"},
            {"statistica": "S6 apatrizi", "perioada": "2021–2022", "in_publicarea_structurata": 61, "numitor_Eurostat": None, "neacoperite_in_fisierul_structurat": None,
             "pondere": None, "limite": [0, 297 - 61], "nota": "61 (recensământ, autodeclarare) vs 297 (INS→Eurostat, administrativ): concepte diferite; nu există un numitor unic, deci doar limite"}]


def added_value(n=3000, seed=20261202):
    """Aduce SII informație peste scorul v2.2? Pe stări obținute din codurile reale ale României prin subseturi aleatoare de intervenții:
    corelația Spearman S–SII și perechile cu scor v2.2 aproape egal (|ΔS| ≤ 1) dar SII foarte diferit (|ΔSII| ≥ 10)."""
    import adversarial
    rng = random.Random(seed); base = core.country("RO"); pts = []; v21 = []
    for _ in range(n):
        ids = [f for f in range(1, 19) if rng.random() < .5]
        T = core.apply_fixes(base, ids)
        if rng.random() < .3:
            T["limba_straina"] = 1.0
        pts.append((core.score(T)["scor"], index("RO", T)["SII"], ids, T.get("limba_straina", 0)))
        v21.append(adversarial.comp_v21(T))
    S_ = [p[0] for p in pts]; I_ = [p[1] for p in pts]

    def rank(x):
        o = sorted(range(len(x)), key=lambda i: x[i]); r = [0] * len(x)
        for k, i in enumerate(o):
            r[i] = k
        return r
    rs, ri = rank(S_), rank(I_)
    rho = 1 - 6 * sum((a - b) ** 2 for a, b in zip(rs, ri)) / (len(x := S_) * (len(x) ** 2 - 1))
    r21 = rank(v21); rho21 = 1 - 6 * sum((a - b) ** 2 for a, b in zip(r21, ri)) / (len(S_) * (len(S_) ** 2 - 1))
    near = disc = 0; ex = None
    for i in range(len(pts)):
        for j in range(i + 1, min(len(pts), i + 400)):  # perechi dintr-o fereastră fixă (eșantion de perechi, nu toate)
            if abs(pts[i][0] - pts[j][0]) <= 1:
                near += 1
                if abs(pts[i][1] - pts[j][1]) >= 10:
                    disc += 1
                    if ex is None:
                        ex = {"A": {"S": pts[i][0], "SII": pts[i][1], "interventii": pts[i][2], "traducere": pts[i][3]}, "B": {"S": pts[j][0], "SII": pts[j][1], "interventii": pts[j][2], "traducere": pts[j][3]}}
    return {"stari": n, "spearman_S_vs_SII": round(rho, 3), "spearman_v2.1_vs_SII": round(rho21, 3), "perechi_cu_S_apropiat (|ΔS| ≤ 1)": near, "dintre_ele_cu_SII_diferit (|ΔSII| ≥ 10)": disc, "pondere": round(disc / near, 3) if near else None, "exemplu": ex,
            "status": "simulated (subseturi de intervenții pe codurile reale)"}


def population_heatmap(c="RO"):
    """Populație × tip: deficitul mediu pe sarcinile fiecărei populații (refugiați, solicitanți, protecție temporară, apatrizi, IDP unde există)."""
    T = core.prep(core.country(c)); diag = core.rd("v2", "rezultate_v2.json")["diagnostice_v2"]["tari"].get(c, {}); flags = kg_flags() if c == "RO" else {}
    out = {}
    for s_, n, u in core.task_space(T):
        v, m = cell(T, diag.get("stare", {}), s_, n, u, flags)
        g = core.POP_GROUP[s_]
        for t in TYPES:
            if t == "8 granularitate" and m["protejat"]:
                continue
            out.setdefault(g, {}).setdefault(t, []).append(1 - (v[t] if v[t] is not None else .5))
    return {g: {t: round(statistics.mean(x), 3) for t, x in row.items()} for g, row in out.items()}


def sensitivity(c="RO"):
    """Sensibilitate și stabilitate: valoarea unui cod „parțial” (0,25 / 0,5 / 0,75), eliminarea câte unui profil și a câte unei statistici."""
    base = index(c)["SII"]; out = {"baza": base}
    orig = core._tri
    for pv in (.25, .75):
        core._tri = lambda v, pv=pv: {"yes": 1.0, "protected": 1.0, "partial": pv, "no": 0.0}.get(v, .5)
        out[f"cod parțial = {pv}"] = index(c)["SII"]
    core._tri = orig
    users = dict(core.USERS); lo = {}
    for u in list(users):
        keep = {k: v for k, v in users.items() if k != u}
        T = core.prep(core.country(c)); diag = core.rd("v2", "rezultate_v2.json")["diagnostice_v2"]["tari"].get(c, {})
        rows = [cell(T, diag.get("stare", {}), s_, n, uu, kg_flags() if c == "RO" else {}, keep)[0] for s_, n, uu in core.task_space(T, keep)]
        lo[u] = round(100 * statistics.mean(any((v[t] if v[t] is not None else .5) == 0 for t in TYPES[1:]) for v in rows), 1)
    out["fara_un_profil"] = lo
    out["interval_fara_un_profil"] = [min(lo.values()), max(lo.values())]
    los = {}
    for s_ in ("S1", "S2", "S3", "S4", "S5", "S6"):
        T = core.country(c); T["statistici"] = {k: v for k, v in T["statistici"].items() if k != s_}
        try:
            los[s_] = index(c, T)["SII"]
        except Exception as e:
            los[s_] = str(e)[:40]
    out["fara_o_statistica"] = los
    return out


def alt_aggregates():
    """Utilitatea agregatelor alternative, pe datele Eurostat arhivate (cereri lunare pe cetățenie, România, 2025):
    câte celule (cetățenie × perioadă) rămân publicabile peste pragul de 5 și cât din total rămâne atribuit unei cetățenii.
    Eurostat rotunjește deja la 5, deci riscul real al celulelor mici IGI nu se poate reconstitui de aici: măsurăm doar utilitatea păstrată."""
    import csv as _csv
    f = os.path.join(core.RAW, "eurostat_RO", "migr_asyappctzm_RO_linear.csv")
    if not os.path.exists(f):
        return {"status": "indisponibil: fișierul Eurostat arhivat nu e pe acest calculator"}
    cells = {}
    for r in _csv.DictReader(open(f, encoding="utf-8")):
        if r["sex"] == "T" and r["age"] == "TOTAL" and r["applicant"] == "TOTAL" and r["TIME_PERIOD"].startswith("2025") and r["citizen"] not in ("TOTAL", "EXT_EU27_2020", "EU27_2020_FOR", "EXT_EU28", "EU28_FOR", "UNK", "STLS") and len(r["citizen"]) == 2:
            v = float(r["OBS_VALUE"] or 0)
            if v > 0:
                cells[(r["citizen"], r["TIME_PERIOD"])] = v
    if not cells:
        return {"status": "nicio celulă găsită (filtrul applicant=TOTAL); de verificat"}
    tot = sum(cells.values())

    def stats(d, label):
        n = len(d); small = sum(1 for v in d.values() if v < 10)
        return {"varianta": label, "celule_nenule": n, "celule_sub_10": small, "pondere_celule_sub_10": round(small / n, 3) if n else None,
                "total_atribuit_unei_cetatenii": round(sum(v for k, v in d.items() if k[0] != "ALTELE") / tot, 3)}
    q = {}
    for (ct, m), v in cells.items():
        k = (ct, m[:4] + "-T" + str((int(m[5:7]) - 1) // 3 + 1)); q[k] = q.get(k, 0) + v
    yr = {}
    for (ct, m), v in cells.items():
        yr[(ct, "2025")] = yr.get((ct, "2025"), 0) + v
    top = sorted({ct for ct, _ in cells}, key=lambda ct: -sum(v for (c2, _), v in cells.items() if c2 == ct))[:10]
    grp = {}
    for (ct, m), v in cells.items():
        k = (ct if ct in top else "ALTELE", m); grp[k] = grp.get(k, 0) + v
    return {"status": "empirical (Eurostat arhivat) · utilitate, nu risc", "total_cereri_2025": tot,
            "variante": [stats(cells, "lunar × cetățenie (ca acum la Eurostat)"), stats(q, "trimestrial × cetățenie"), stats(yr, "anual × cetățenie"),
                         stats(grp, "lunar, primele 10 cetățenii + „altele”")],
            "citire": "o variantă bună păstrează mult din total atribuit unei cetățenii și are puține celule sub 10"}


def main():
    out = {"status": "empirical (coduri) · ai_assisted (coduri BG/PL, semantica din KG) · pending_validation", "tipuri": TYPES,
           "tari": {c: index(c) for c in ("RO", "BG", "PL")}, "inclusion_gap": {c: inclusion_gap(c) for c in ("RO", "BG", "PL")},
           "persoane_neacoperite": persons_uncovered(), "valoare_adaugata": added_value(),
           "harta_pe_populatii": {c: population_heatmap(c) for c in ("RO", "BG", "PL")}, "sensibilitate": sensitivity("RO"), "agregate_alternative": alt_aggregates(),
           "confidentialitate": {"regula": "o defalcare suprimată după o regulă publicată (cod „protected”) nu e invizibilitate; iese din harta de granularitate și e numărată separat",
                                 "alternative_agregate": ["rotunjire la 5 (ca Eurostat)", "trimestre în loc de luni pentru cetățeniile mici", "grupare pe regiuni de origine",
                                                          "defalcări marginale (sex, vârstă) în loc de tabele încrucișate cetățenie × sex × vârstă"],
                                 "nota": "utilitatea păstrată de fiecare alternativă nu e cuantificată: cere tabelele lunare complete, pe care IGI nu le publică"}}
    core.write("invisibility.json", out)
    for c, x in out["tari"].items():
        print(c, "SII", x["SII"], x["SII_limite"], "· pe populație", x["pe_populatie"], "· cauza dominantă", max(x["cauza_dominanta"], key=x["cauza_dominanta"].get))
    for c, g in out["inclusion_gap"].items():
        print(c, "gap", {k: v for k, v in g.items() if k not in ("P_conditionat", "status")})
    print("valoare adăugată", {k: v for k, v in out["valoare_adaugata"].items() if k != "exemplu"})
    print("sensibilitate", out["sensibilitate"]); print("agregate", out["agregate_alternative"])
    return out


if __name__ == "__main__":
    main()
