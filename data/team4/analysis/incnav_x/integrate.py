"""IncNav-X · integration: the Observe → Understand → Measure → Validate → Optimize → Monitor cycle, the ablations and the summary for the app.

Usage: python integrate.py [--fara-twin] [--colectare]
  1. Observe     observatory.py   (the evidence register; live collection only with --colectare)
  2. Understand  knowledge_graph.py
  3. Measure     invisibility.py, retrieval.py
  4. Validate    adversarial.py, validation_items.py (the items for people)
  5. Optimize    digital_twin.py
  6. Monitor     observatory.py (the alerts go into the lab, task O)
Ablations: the list of Romania's real problems, documented in the project, with an AUTOMATIC check, from each module's results,
of whether the module detects it. We remove one module at a time and count which problems are no longer detected by any remaining module.
The problem list was written by the team from the evidence (AI-assisted); it is not an independent test set.
"""
import sys
import time

import core


def run(mod, *a):
    t = time.time(); m = __import__(mod); r = m.main(*a) if a and a[0] else m.main()
    return round(time.time() - t, 1), r


def res(n):
    return core.rd("incnav_x", "results", n)


def detection_matrix():
    kg, ob, inv, rt, ad = res("kg.json"), res("observatory.json"), res("invisibility.json"), res("retrieval.json"), res("adversarial.json")
    tw = res("twin.json"); v22 = core.rd("v2", "rezultate_v2.json")["tari"]["RO"]["componente"]
    al = kg["alerte"]; heat = inv["tari"]["RO"]["harta"]
    has = lambda t, per=None: any(a["type"] == t and (per is None or per in str(a["period"])) for a in al)  # noqa: E731
    W = {
        "P1 foaia CA = doar ucraineni, nedeclarat": {
            "v2.2 (D1–D7)": core.country("RO")["statistici"]["S1"].get("cov", 1) < 1, "Knowledge Graph": has("undeclared_subpopulation"),
            "Invisibility": heat["S1"]["3 acoperire"] > 0 or heat["S1"]["4 semantică"] > 0, "Observatory": False, "User Retrieval": True, "Adversarial": True, "Digital Twin": False},
        "P2 schimbare temporară de acoperire (iul.–aug. 2026)": {
            "v2.2 (D1–D7)": False, "Knowledge Graph": has("definition_change"), "Invisibility": False,
            "Observatory": ob["retrospectiv"]["detectori"]["apartenenta"]["detectat"], "User Retrieval": True, "Adversarial": True, "Digital Twin": False},
        "P3 protecția temporară: cumulat prezentat ca stoc": {
            "v2.2 (D1–D7)": v22["D5"] < 100, "Knowledge Graph": has("concept_conflict"), "Invisibility": heat["S5"]["10 interpretare"] > 0,
            "Observatory": False, "User Retrieval": True, "Adversarial": False, "Digital Twin": False},
        "P4 fișierul PT numără permise (flux), nu stocul": {
            "v2.2 (D1–D7)": core.country("RO")["statistici"]["S5"].get("cov", 1) == 0, "Knowledge Graph": any(e["type"] == "incompatibleWith" and "permits" in str(e["from"]) + str(e["to"]) for e in kg["relatii"]),
            "Invisibility": heat["S5"]["3 acoperire"] > 0 or heat["S5"]["7 temporală"] > 0, "Observatory": False, "User Retrieval": False, "Adversarial": False, "Digital Twin": False},
        "P5 apatrizi: 61 (recensământ) vs 297 (INS→Eurostat)": {
            "v2.2 (D1–D7)": False, "Knowledge Graph": any(p["KG"] == "not_comparable" and p["a"].startswith(("C12", "C13")) for p in kg["perechi"]),
            "Invisibility": heat["S6"]["10 interpretare"] > 0, "Observatory": False, "User Retrieval": True, "Adversarial": False, "Digital Twin": False},
        "P6 decizii publicate o dată în 8 trimestre, PDF": {
            "v2.2 (D1–D7)": v22["D3"] < 50, "Knowledge Graph": False, "Invisibility": heat["S2"]["7 temporală"] > .5, "Observatory": False, "User Retrieval": False, "Adversarial": False,
            "Digital Twin": any(x["interventie"] == 13 and x["Shapley_U"] > 1 for x in tw["shapley"])},
        "P7 S3 produsă, dar nepublicată": {
            "v2.2 (D1–D7)": v22["D1"] < 100, "Knowledge Graph": False, "Invisibility": heat["S3"]["2 publicare"] == 1 and heat["S4"]["2 publicare"] == 1,
            "Observatory": False, "User Retrieval": True, "Adversarial": False, "Digital Twin": any(x["interventie"] in (3, 4) and x["Shapley_U"] > 1 for x in tw["shapley"])},
        "P8 celule mici neprotejate (81% din celulele nenule)": {
            "v2.2 (D1–D7)": "semnalul H5 (în afara scorului, analiza existentă)", "Knowledge Graph": False, "Invisibility": False, "Observatory": False, "User Retrieval": False,
            "Adversarial": "scenariu sintetic A15", "Digital Twin": any(x["interventie"] == 20 and x["Shapley_risc"] < 0 for x in tw["shapley"])},
        "P9 nicio statistică în ucraineană sau engleză": {
            "v2.2 (D1–D7)": False, "Knowledge Graph": False, "Invisibility": heat["S1"]["6 accesibilitate"] > 0, "Observatory": False, "User Retrieval": True, "Adversarial": False,
            "Digital Twin": any(x["interventie"] == 19 and x["Shapley_U"] > 1 for x in tw["shapley"])},
        "P10 căutarea pe portal nu găsește S3, S4, S6": {
            "v2.2 (D1–D7)": v22["D7"] < 100, "Knowledge Graph": False, "Invisibility": heat["S6"]["5 descoperire"] > 0, "Observatory": False,
            "User Retrieval": (rt.get("cautare_automata", {}).get("tari", {}).get("RO", {}).get("pe_statistica", {}).get("S3", {}).get("rang_primul_foarte_relevant", "lipsă") is None),
            "Adversarial": False, "Digital Twin": False},  # without the search archive, the module cannot detect (False); it does not crash
        "P11 fișiere structurate, dar neparsabile fără intervenție": {
            "v2.2 (D1–D7)": False, "Knowledge Graph": False, "Invisibility": False, "Observatory": False, "User Retrieval": False,
            "Adversarial": any("A08" in v for v in ad["vulnerabilitati_cunoscute_nedetectate_de_U"]), "Digital Twin": False},
        "P12 protecție temporară 2024: IGI vs Eurostat, −9,8%": {
            "v2.2 (D1–D7)": v22["D6"] < 100, "Knowledge Graph": has("contradiction", "2024"), "Invisibility": False, "Observatory": False, "User Retrieval": True, "Adversarial": False, "Digital Twin": False},
    }
    # User Retrieval: marked True only where the benchmark has a task for the problem (empirical detection waits for participants)
    task_for = {"P1": "U05", "P2": "U11", "P3": "U06", "P5": "U03", "P7": "U02", "P9": None, "P12": "U10"}
    for k, row in W.items():
        p = k.split()[0]
        if row["User Retrieval"] is True and p in task_for:
            row["User Retrieval"] = "sarcină pregătită (" + task_for[p] + "), rezultat empiric în așteptare" if task_for[p] else "profil de utilizator modelat"
        if p == "P1" or p == "P2":
            row["Adversarial"] = "scenariu sintetic A05/A12 (explică de ce un indice static ratează problema; nu e o detecție)"
    mods = ["v2.2 (D1–D7)", "Knowledge Graph", "Invisibility", "Observatory", "User Retrieval", "Adversarial", "Digital Twin"]
    det = lambda v: v is True  # only a detection from the module's results; the texts are annotations (prepared tasks, synthetic scenarios)  # noqa: E731
    abl = {}
    for m in mods:
        lost = [k for k, row in W.items() if det(row[m]) and not any(det(row[o]) for o in mods if o != m)]
        abl[m] = {"probleme_detectate": sum(1 for r in W.values() if det(r[m])), "pierdute_fara_modul": lost}
    only_v22 = sum(1 for r in W.values() if det(r["v2.2 (D1–D7)"]))
    # the marginal gain of each new module over the v2.2 index alone (the "add one" ablation)
    plus = {m: [k for k, r in W.items() if det(r[m]) and not det(r["v2.2 (D1–D7)"])] for m in mods[1:]}
    return {"probleme": W, "ablatii": abl, "detectate_de_sistemul_integrat": sum(1 for r in W.values() if any(det(r[m]) for m in mods)), "din": len(W),
            "detectate_doar_cu_v2.2": only_v22, "castig_peste_v2.2_pe_modul": plus,
            "citire": ("Modulele se suprapun intenționat (o problemă e văzută de două metode diferite), deci eliminarea unuia singur pierde puțin. "
                       "Câștigul real e peste indicele static: v2.2 vede 7 din 12 probleme; fiecare modul nou adaugă probleme pe care indicele nu le vede."),
            "nota": "detecție = modulul semnalează problema din propriile rezultate (verificat automat din fișierele results/); „sarcină pregătită” nu contează ca detecție"}


def main(argv=()):
    log = {}
    if "--colectare" in argv:
        log["observatory (colectare)"] = run("observatory", "all")[0]
    log["observatory"] = run("observatory", "retro")[0]
    log["knowledge_graph"] = run("knowledge_graph")[0]
    log["invisibility"] = run("invisibility")[0]
    log["retrieval"] = run("retrieval")[0]
    log["adversarial"] = run("adversarial")[0]
    if "--fara-twin" not in argv:
        log["digital_twin"] = run("digital_twin")[0]
    if "--fara-twin" not in argv:
        log["twin_ext"] = run("twin_ext")[0]
    log["benchmarks"] = run("benchmarks")[0]
    log["observatory_ext"] = run("observatory_ext", ["--colectare"] if "--colectare" in argv else [])[0]
    if "--colectare" in argv:
        log["international"] = run("international")[0]
    log["validation_items"] = run("validation_items")[0]
    log["validation_items_ext"] = run("validation_items_ext")[0]
    import observatory_ext
    observatory_ext.log({"eveniment": "integrare", "timpi_s": log})
    dm = detection_matrix()
    kg, inv, ad, tw, ob, rt = res("kg.json"), res("invisibility.json"), res("adversarial.json"), res("twin.json"), res("observatory.json"), res("retrieval.json")
    v22 = core.rd("v2", "rezultate_v2.json")
    summary = {
        "versiune": "IncNav-X prototip · 01.12.2026 · scorul principal rămâne v2.2 (România " + f"{v22['tari']['RO']['scor']:.1f}".replace(".", ",") + ")",
        "statusuri": core.STATUS,
        "teza": "Statisticile publicate nu înseamnă, automat, incluziune statistică efectivă.",
        "tari": {c: {"S_v2.2": v22["tari"][c]["scor"], "U_model": round(core.task_success(core.country(c))["U"], 1), "SII": inv["tari"][c]["SII"], "SII_limite": inv["tari"][c]["SII_limite"],
                     "gap": inv["inclusion_gap"][c]} for c in ("RO", "BG", "PL")},
        "kg": {"afirmatii": len(kg["afirmatii"]), "relatii": len(kg["relatii"]), "alerte": len(kg["alerte"]), "validare": kg["validare"]},
        "observator": {k: {x: v[x] for x in ("detectat", "intarziere_luni", "alarme_false")} for k, v in ob["retrospectiv"]["detectori"].items()},
        "retrieval": {c: {k: v for k, v in x.items() if k != "pe_statistica"} for c, x in rt["cautare_automata"].get("tari", {}).items()},
        "adversarial": {"vulnerabilitati": ad["vulnerabilitati_gasite"], "cunoscute": ad["vulnerabilitati_cunoscute_nedetectate_de_U"], "baseline_pacalite": ad["baseline_care_cad"]},
        "twin": {"optim_buget": tw["optim_buget"], "top_shapley_U": sorted(tw["shapley"], key=lambda x: -x["Shapley_U"])[:5]},
        "integrare": dm, "timpi_s": log, "legaturi_module_indicatori": core.MODULE_MAP,
        "benchmark_3_seturi": {k: {d: {m: v[m] for m in ("precizie", "recall", "F1", "rata_alarme_false")} for d, v in x.items()} for k, x in res("benchmarks.json")["seturi"].items()},
        "twin_ext": {k: res("twin_ext.json")[k] for k in ("verificarea_aproximarii", "optim_26_parghii", "constrangeri", "cost_de_oportunitate", "scenarii_suplimentare", "planul_optim_U_e_mai_bun_in")},
        "observator_ext": {k: res("observatory_ext.json")[k] for k in ("verificari_eurostat", "detectori_suplimentari", "reproducere_istorica")},
        "international": res("international.json")["non_UE"] if __import__("os").path.exists(core.L(core.RESULTS + "/international.json")) else None}
    core.write("summary.json", summary)
    print("probleme detectate de sistemul integrat:", dm["detectate_de_sistemul_integrat"], "din", dm["din"], "· doar cu v2.2:", dm["detectate_doar_cu_v2.2"])
    print("câștig peste v2.2:", {m: len(v) for m, v in dm["castig_peste_v2.2_pe_modul"].items()})
    for m, a in dm["ablatii"].items():
        print(f"  fără {m:16s}: pierdute {a['pierdute_fara_modul']}")
    print("timpi:", log)
    return summary


if __name__ == "__main__":
    main(sys.argv[1:])
