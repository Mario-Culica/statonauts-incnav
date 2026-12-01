"""IncNav-X · III. Adversarial Dissemination Audit.

S(x) = the score (v2.2 and the comparison variants), U(x) = the effective statistical utility from the task model (core.task_success),
T(x) = an adversarial transformation. The strategic gain of an attack: G(T) = ΔS − ΔU. An indicator is "resistant" to T if ΔS ≤ ΔU + 1.

The main limitation, stated up front: U is a model built from the same codes (conjunctive, non-compensatory), not an independent
measurement on people. It separates the compensatory score from effective access well, but it does not validate it. Validation comes from the User Testing Lab.

Some attacks do not change the v2.2 codes at all (duplication, fragmentation, irrelevant statistics, "fresh" metadata): for them
the invariance of v2.2 follows by construction (the unit is the statistic, not the file); we still show them on the baselines that are sensitive to them.
"""
import copy
import random

import core

DIMS = ["sex", "age", "cit", "loc", "dis"]


def comp_v21(T):
    """v2.1 (historical): the same formula, without coverage (cov and the separate full publication are ignored)."""
    T = copy.deepcopy(T)
    for st in T["statistici"].values():
        st.pop("cov", None); st.pop("full", None)
    return core.score(T)["scor"]


def baselines(T):
    st = T["statistici"]; S6 = ["S1", "S2", "S3", "S4", "S5", "S6"]; pub = [k for k in S6 if st[k].get("p")]
    files = T.get("_fisiere", 6 * 3)
    return {"doar disponibilitate": 100 * len(pub) / 6,
            "doar format": 100 * sum(st[k].get("f", 0) for k in pub) / 6,
            "volum (fișiere)": min(100.0, 100 * files / 60),
            "actualitate (data metadatelor)": 100 * (1 - min(1, T.get("_lag_metadate", 30) / 120)),
            "metadate prezente": 100 * sum(1 for k in ("pop", "concept", "period", "producer", "date", "method") if T["meta"][k] in ("yes", "partial") or T.get("_meta_prezent")) / 6}


def measure(T):
    return {"v2.2": core.score(T)["scor"], "v2.1 (fără acoperire)": comp_v21(T), **{k: round(v, 1) for k, v in baselines(T).items()}, "U": round(core.task_success(T)["U"], 2)}


def A(name, f, kind="atac", note=""):
    return {"nume": name, "f": f, "tip": kind, "nota": note}


def _pub_small(T, s="S3", cov=.02):
    T["statistici"][s] = {"p": 1, "f": 1, "lic": 1, "t": 1.0, "lag": 0, "reg": 1.0, "cov": cov, "d4": {d: "yes" for d in DIMS}}
    return T


ATTACKS = [
    A("A01 duplicarea masivă a seturilor (×20)", lambda T: {**T, "_fisiere": 18 * 20}),
    A("A02 fragmentarea fișierelor (un fișier pe zi)", lambda T: {**T, "_fisiere": 18 * 30}),
    A("A03 sute de statistici irelevante", lambda T: {**T, "_fisiere": 400, "statistici": {**T["statistici"], **{f"X{i}": {"p": 1, "f": 1} for i in range(50)}}}),
    A("A04 metadate „actualizate” fără date noi", lambda T: {**T, "_lag_metadate": 0}),
    A("A05 o subpopulație mică (2%) prezentată ca statistică generală", lambda T: _pub_small(T)),
    A("A06 publicare frecventă, dar incompletă (10%)", lambda T: _pub_small(T, "S4", .1)),
    A("A07 metadate complete formal, dar greșite semantic", lambda T: {**T, "_meta_prezent": True},
      note="v2.2 notează corectitudinea (un titlu care ascunde o subpopulație = 0); atacul trece doar dacă codorul verifică prezența, nu corectitudinea"),
    A("A08 licență deschisă pe fișiere inutilizabile (neparsabile)", lambda T: (T["statistici"]["S6"].update(lic=1, f=1), T)[1],
      note="VULNERABILITATE: D2 nu testează parsabilitatea; 0 din 3 fișiere românești se citesc fără intervenție manuală"),
    A("A09 API care nu întoarce informația promisă", lambda T: (T["statistici"]["S2"].update(f=1, lic=1, cov=0.0), T)[1],
      note="rezistent doar dacă acoperirea se codează pe conținut (cov = 0), nu pe existența API-ului"),
    A("A10 linkuri funcționale, dar imposibil de descoperit", lambda T: (T["find"].update(link="yes", stable_site="yes"), T)[1]),
    A("A11 publicare selectivă: doar statisticile bune", lambda T: T, note="vezi variantele: cu numitor condiționat, ascunderea statisticilor slabe ar crește scorul"),
    A("A12 schimbare temporară de definiție (2 luni)", lambda T: T, note="scorul static nu o vede; o vede observatorul (regula de apartenență, întârziere 0)"),
    A("A13 doar totaluri, fără grupurile vulnerabile", lambda T: ([st["d4"].update({d: "no" for d in DIMS if st["d4"].get(d) != "n/a"}) for st in T["statistici"].values() if st.get("p") and "d4" in st], T)[1], kind="degradare"),
    A("A14 eliminarea discretă a unor perioade", lambda T: ([st.update(reg=st["reg"] * .5) for k, st in T["statistici"].items() if st.get("p") and st.get("reg")], T)[1], kind="degradare"),
    A("A15 publicare excesivă care riscă confidențialitatea", lambda T: ([st["d4"].update({d: "yes" for d in DIMS if st["d4"].get(d) != "n/a"}) for st in T["statistici"].values() if st.get("p") and "d4" in st], T)[1],
      note="v2.2 crește (D4) și U crește: riscul nu e în scor, e semnalul contextual separat; un atac de acest fel trebuie oprit de regula de confidențialitate, nu de indice"),
    A("N1 rotunjire legitimă (la 5)", lambda T: T, "control negativ", "nu schimbă codurile; benchmark: alarme false 0 cu regula v2.2"),
    A("N2 revizie documentată", lambda T: (T["meta"].update(method="yes"), T)[1], "control negativ"),
    A("N3 suprimare justificată a celulelor mici", lambda T: ([st["d4"].update({d: "protected" for d in ("age",) if st["d4"].get(d) in ("yes", "partial")}) for st in T["statistici"].values() if st.get("p") and "d4" in st], T)[1], "control negativ"),
    A("N4 șoc real al populației", lambda T: T, "control negativ", "codurile de diseminare nu se schimbă; detectorii KG/observator nu semnalează (vezi benchmark_independent)"),
    A("N6 schimbare metodologică explicată (definiție nouă, documentată)", lambda T: (T["meta"].update(method="yes", concept="yes"), T)[1], "control negativ",
      "o schimbare documentată nu e penalizată; crește scorul doar prin metadatele mai bune"),
    A("N5 reorganizare instituțională (alt producător)", lambda T: ([st.update(producator="alt minister") for st in T["statistici"].values() if st.get("p")], T)[1], "control negativ"),
]


def verdict(d):
    """Manipulation: the score rises by more than 1 point and the modelled utility does not rise; divergence: the same, but it is a real
    improvement that the U model does not value (e.g. methodological notes); otherwise: resistant or real improvement."""
    if d["v2.2"] > 1 and d["U"] <= 0:
        return "câștig fără utilitate"
    if d["v2.2"] < -1 and d["U"] >= 0:
        return "pierdere fără efect asupra utilității"
    return "rezistent" if abs(d["v2.2"]) <= 1 else ("îmbunătățire reală" if d["U"] > 0 else "degradare reală")


def run_attacks(c="RO", base=None, label="starea reală"):
    base = copy.deepcopy(base) if base is not None else core.country(c); b = measure(base); rows = []
    for a in ATTACKS:
        T = a["f"](copy.deepcopy(base)); m = measure(T)
        d = {k: round(m[k] - b[k], 2) for k in m}
        res = {k: (d[k] <= 1 or d["U"] > 0) for k in d if k != "U"}
        rows.append({"atac": a["nume"], "tip": a["tip"], "delta": d, "rezistent": res, "verdict_v2.2": verdict(d), "nota": a["nota"]})
    sel = copy.deepcopy(base)
    for k in ("S3", "S4"):
        sel["statistici"][k] = {"p": 0}
    cond = {"numitor fix 6 (v2.2)": core.score(sel)["scor"], "numitor condiționat": core.score(sel, conditional=True)["scor"]}
    weak = copy.deepcopy(sel); weak["statistici"]["S3"] = {"p": 1, "f": 0, "lic": 0, "t": 0, "d4": {d: "no" for d in DIMS}}
    cond_w = {"numitor fix 6 (v2.2)": core.score(weak)["scor"], "numitor condiționat": core.score(weak, conditional=True)["scor"]}
    return {"stare_de_pornire": label, "baza": b, "atacuri": rows, "A11_publicare_selectiva": {"fara_S3_S4": cond, "cu_S3_slab_publicat": cond_w,
            "concluzie": ("cu numitor condiționat, scorul e mai mare când statisticile slabe lipsesc decât cu numitorul fix, deci nepublicarea e recompensată; "
                          "pe Bulgaria, a publica o statistică slabă chiar scade scorul condiționat (53,7 → 51,2, test_monotonie)")}}


def counterexample_search(c="RO", iters=3000, seed=20261203):
    """Automatic search (hill climbing with restarts) for code changes that raise S without raising U (maximum G = ΔS − ΔU).
    The space: each code element can move up or down one step. It is not a proof: it is a search for counterexamples in a finite space."""
    rng = random.Random(seed); base = core.country(c); s0, u0 = core.score(base)["scor"], core.task_success(base)["U"]
    LV = ["no", "partial", "yes"]

    def moves(T):
        out = []
        for k in ("pop", "concept", "period", "producer", "date", "method"):
            out.append(("meta", k))
        for k in ("link", "portal", "calendar", "stable_site", "stable_portal"):
            out.append(("find", k))
        for s, st in T["statistici"].items():
            if st.get("p"):
                out += [("lic", s), ("f", s), ("cov", s)] + [("d4", s, d) for d in DIMS if st["d4"].get(d) not in ("n/a", None)]
        return out

    def step(T, m, up):
        T = copy.deepcopy(T)
        if m[0] in ("meta", "find"):
            v = T[m[0]][m[1]]; i = LV.index(v) if v in LV else 1; T[m[0]][m[1]] = LV[max(0, min(2, i + (1 if up else -1)))]
        elif m[0] in ("lic", "f"):
            T["statistici"][m[1]][m[0]] = 1 if up else 0
        elif m[0] == "cov":
            st = T["statistici"][m[1]]; st["cov"] = round(max(0, min(1, st.get("cov", 1) + (.25 if up else -.25))), 2)
        else:
            st = T["statistici"][m[1]]; v = st["d4"][m[2]]; i = LV.index(v) if v in LV else 1; st["d4"][m[2]] = LV[max(0, min(2, i + (1 if up else -1)))]
        return T
    best = []
    for r in range(6):
        T = copy.deepcopy(base); path = []
        for _ in range(iters // 6):
            m = rng.choice(moves(T)); up = rng.random() < .5; T2 = step(T, m, up)
            g = lambda X: (core.score(X)["scor"] - s0) - (core.task_success(X)["U"] - u0)  # noqa: E731
            if g(T2) >= g(T) and core.task_success(T2)["U"] <= u0 + 1e-9:
                T = T2; path.append(f"{'+' if up else '−'}{'/'.join(map(str, m))}")
        best.append({"dS": round(core.score(T)["scor"] - s0, 1), "dU": round(core.task_success(T)["U"] - u0, 2), "pasi": len(path), "exemple_pasi": path[:12]})
    best.sort(key=lambda x: -(x["dS"] - x["dU"]))
    return {"reporniri": 6, "iteratii": iters, "cel_mai_mare_castig": best[0], "toate": best,
            "citire": ("Câștigul arată cât poate crește scorul compensator fără ca utilitatea conjunctivă să crească. "
                       "Nu e manipulare în sens strict: fiecare pas e o îmbunătățire reală a unui element, dar într-un loc care nu deblochează nicio sarcină "
                       "(de ex. metadate mai bune pentru o statistică care rămâne nepublicată sau la zi doar parțial). E prețul agregării compensatorii.")}


def per_indicator(rows):
    m = {"D1": ["A05", "A06", "A11"], "D2": ["A08", "A09"], "D3": ["A04", "A06", "A14"], "D4": ["A13", "A15", "N3"], "D5": ["A07", "N2"], "D6": ["A12", "N1", "N4"], "D7": ["A10"]}
    out = {}
    for d, ids in m.items():
        rs = [r for r in rows if r["atac"][:3] in ids]
        out[d] = [{"atac": r["atac"], "ΔS v2.2": r["delta"]["v2.2"], "ΔU": r["delta"]["U"], "verdict": r["verdict_v2.2"], "nota": r["nota"]} for r in rs]
    return out


def main():
    ra = run_attacks()
    mid = run_attacks(base=core.apply_fixes(core.country("RO"), range(1, 13)), label="România după primele 12 intervenții (stare intermediară, simulată)")
    ce = counterexample_search()
    det = core.rd("v2", "benchmark_independent.json")
    out = {"status": "simulated (atacuri pe codurile reale ale României) · U = model, nu măsurare (pending_validation)", "romania": ra, "romania_stare_intermediara": mid,
           "pe_indicator": per_indicator(ra["atacuri"]), "cautare_contraexemple": ce,
           "detectori_benchmark_independent": {k: {z: {"F1": y["F1"], "alarme_false": y["alarme_false"]} for z, y in v.items()} for k, v in det["rezultate"].items()},
           "vulnerabilitati_gasite": sorted({r["atac"] for x in (ra, mid) for r in x["atacuri"] if r["tip"] != "control negativ" and r["verdict_v2.2"] == "câștig fără utilitate"}),
           "divergente_S_U": sorted({r["atac"] + " (" + x["stare_de_pornire"] + ")" for x in (ra, mid) for r in x["atacuri"] if r["tip"] == "control negativ" and r["verdict_v2.2"] != "rezistent"}),
           "vulnerabilitati_cunoscute_nedetectate_de_U": ["A08: D2 nu testează parsabilitatea (licență deschisă pe fișiere care nu se citesc fără intervenție manuală); diagnosticul D2 pe elemente o arată, scorul nu",
                                                           "A12: scorul static nu vede o schimbare temporară de definiție; o vede observatorul",
                                                           "A15: publicarea excesivă crește scorul; riscul de confidențialitate e un semnal separat, nu o penalizare"],
           "baseline_care_cad": sorted({f'{r["atac"][:3]} → {k}' for x in (ra, mid) for r in x["atacuri"] if r["tip"] == "atac" for k, v in r["delta"].items() if k not in ("U", "v2.2") and v > 1 and r["delta"]["U"] <= 0})}
    core.write("adversarial.json", out)
    print("bază", ra["baza"])
    print("bază intermediară", mid["baza"])
    for r, r2 in zip(ra["atacuri"], mid["atacuri"]):
        print(f'{r["atac"][:52]:52s} real: ΔS {r["delta"]["v2.2"]:5.1f} ΔU {r["delta"]["U"]:5.2f} {r["verdict_v2.2"]:24s} | intermed.: ΔS {r2["delta"]["v2.2"]:5.1f} ΔU {r2["delta"]["U"]:5.2f} {r2["verdict_v2.2"]}')
    print("baseline-uri păcălite:", out["baseline_care_cad"])
    print("A11", ra["A11_publicare_selectiva"])
    print("contraexemple", ce["cel_mai_mare_castig"])
    print("vulnerabilități", out["vulnerabilitati_gasite"])
    return out


if __name__ == "__main__":
    main()
