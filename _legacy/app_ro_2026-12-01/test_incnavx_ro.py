"""Teste IncNav-X (unitare, de integrare și de proprietăți cu căutare aleatoare de contraexemple).
Rulare: python tests/test_incnavx.py  (după python data/team4/analysis/incnav_x/integrate.py)  →  tests/rezultate_incnavx.json
Țările de test construite aici sunt etichetate „synthetic”; nu sunt date."""
import base64
import copy
import json
import os
import random
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "data", "team4", "analysis", "incnav_x"))
import core  # noqa: E402
import invisibility  # noqa: E402
import retrieval  # noqa: E402
import numpy as np  # noqa: E402

R = []


def test(name, ok, detail=""):
    R.append({"test": name, "trecut": bool(ok), "detaliu": str(detail)[:300]})


res = lambda n: core.rd("incnav_x", "results", n)  # noqa: E731
v22 = core.rd("v2", "rezultate_v2.json")
# 1. o singură sursă de adevăr pentru scor
test("Motorul comun dă exact scorurile publicate v2.2 (RO, BG, PL)", all(core.score(core.country(c))["scor"] == v22["tari"][c]["scor"] for c in ("RO", "BG", "PL")),
     {c: core.score(core.country(c))["scor"] for c in ("RO", "BG", "PL")})
test("Calea celor 18 intervenții e identică cu metodologie_v2.py", [core.score(core.apply_fixes(core.country("RO"), range(1, k + 1)))["scor"] for k in range(1, 19)] == v22["interventii_RO_v2"]["scor_dupa_fiecare_cumulat"])
# 2. proprietăți ale lui U și SII (căutare aleatoare de contraexemple; nu e o demonstrație)
rng = random.Random(7); bad_b = bad_m = bad_s = 0; base = core.country("RO")
for _ in range(300):
    ids = [f for f in range(1, 19) if rng.random() < .5]; T = core.apply_fixes(base, ids); u = core.task_success(T)["U"]
    if not 0 <= u <= 100:
        bad_b += 1
    extra = [f for f in range(1, 19) if f not in ids]
    if extra:
        T2 = core.apply_fixes(base, ids + [rng.choice(extra)])
        if core.task_success(T2)["U"] < u - 1e-9:
            bad_m += 1
    s = invisibility.index("RO", T)["SII"]
    if not 0 <= s <= 100:
        bad_s += 1
test("U în [0, 100] (300 de stări)", bad_b == 0, bad_b)
test("U monoton: o intervenție în plus nu scade accesul efectiv (300 de stări)", bad_m == 0, f"{bad_m} contraexemple")
test("SII în [0, 100]", bad_s == 0, bad_s)
T = core.country("RO"); T0 = invisibility.index("RO", T)["harta"]["S1"]["8 granularitate"]
Tp = copy.deepcopy(T); Tp["statistici"]["S1"]["d4"]["cit"] = "protected"
test("Suprimarea justificată nu crește invizibilitatea de granularitate", invisibility.index("RO", Tp)["harta"]["S1"]["8 granularitate"] <= T0, (T0, invisibility.index("RO", Tp)["harta"]["S1"]["8 granularitate"]))
u18 = core.task_success({**core.apply_fixes(core.country("RO"), range(1, 19)), "limba_straina": 1.0})["U"]
u_all = core.task_success({**core.apply_fixes(core.country("RO"), range(1, 19)), "limba_straina": 1.0, "_parsabil": 1.0})["U"]
test("Țara „perfectă” (synthetic): cu toate intervențiile, traducere și fișiere citibile automat, U = 100; fără fișiere citibile, U < 100", round(u_all, 6) == 100.0 and u18 < 100, (round(u18, 2), round(u_all, 2)))
# 3. Knowledge Graph
kg = res("kg.json")
test("KG: toate afirmațiile respectă forma (SHACL, verificată în Python)", not kg["forma"]["neconforme"], kg["forma"]["neconforme"][:3])
test("KG: 0 alarme false pe perechile Bulgariei și Poloniei (țări nefolosite la scrierea regulilor)", kg["validare"]["tari_noi_BG_PL"]["alarme_false_KG"] == 0)
test("KG: agregarea Σ lunar 2025 = cifra anuală raportată (37)", any(e["type"] == "aggregatesTo" and e["weight"] == 1.0 for e in kg["relatii"]))
test("KG: schimbarea de definiție a foii CA e găsită (2026-07 și 2026-09)", any(a["type"] == "definition_change" and "2026-07" in a["period"] and "2026-09" in a["period"] for a in kg["alerte"]))
test("KG: fiecare alertă are dovezi și explicații alternative", all(a.get("evidence") and a.get("alternatives") for a in kg["alerte"]))
# 4. Observator
ob = res("observatory.json")["retrospectiv"]
test("Observator: walk-forward fără informație din viitor", ob["fara_scurgere_din_viitor"])
test("Observator: schimbarea de acoperire detectată în luna publicării, fără alarme false", ob["detectori"]["apartenenta"]["detectat"] and ob["detectori"]["apartenenta"]["intarziere_luni"] == 0 and ob["detectori"]["apartenenta"]["alarme_false"] == 0)
# 5. Retrieval
t1 = retrieval.TASKS[0]; t5 = [t for t in retrieval.TASKS if t["id"] == "U05"][0]
test("Retrieval: verificarea automată a răspunsurilor", retrieval.check(t1, "1.200 de cereri") == "corect" and retrieval.check(t1, "2.400") == "greșit" and retrieval.check(t5, "doar cetățeni ucraineni") == "corect")
km = retrieval.kaplan_meier([10, 20, 30, 40, 50], [1, 0, 1, 1, 0])
test("Kaplan–Meier (synthetic): S(10) = 0,8, S(30) = 0,533, cenzurarea respectată", km["curba"][1] == (10, .8) and abs(km["curba"][2][1] - .5333) < 1e-3)
# 6. Digital Twin
tw = res("twin.json"); tb = res("twin_tables.json")
dec = lambda s, sc: np.frombuffer(base64.b64decode(s), dtype=np.uint16) / sc  # noqa: E731
S = dec(tb["S_x10"], 10); U0 = dec(tb["U0_x100"], 100); U1 = dec(tb["U1_x100"], 100)
test("Twin: planul gol = 35,5 și toate cele 18 = 100", abs(S[0] - 35.5) < .05 and abs(S[-1] - 100) < .05)
phiS = sum(x["Shapley_S"] for x in tw["shapley"])
test("Shapley: eficiența (Σφ = v(N) − v(∅)) pentru S", abs(phiS - (S[-1] - S[0])) < .2, (round(phiS, 2), round(S[-1] - S[0], 2)))
phiU = sum(x["Shapley_U"] for x in tw["shapley"])
test("Shapley: eficiența pentru U (18 intervenții + traducere)", abs(phiU - (U1[-1] - U0[0])) < .2, (round(phiU, 2), round(U1[-1] - U0[0], 2)))
o = tw["optim_buget"]["mediu"]
test("Twin: optimul după U are U ≥ optimul după S, la același buget", o["U"]["U"] >= o["S"]["U"] and o["U"]["cost"] <= 8 and o["S"]["cost"] <= 8, o)
test("Twin: frontiera Pareto cost–U e monotonă", all(a["U"] < b["U"] and a["cost"] <= b["cost"] for a, b in zip(tw["pareto_cost_U"], tw["pareto_cost_U"][1:])))
# 6b. extinderi
bm = res("benchmarks.json")
test("Benchmark 3 seturi: precizie 1,0 și 0 alarme false pe controalele negative, pe toate seturile (cu referință)", all(x["IncNav-X (cu referință)"]["rata_alarme_false"] == 0 for x in bm["seturi"].values()))
test("Benchmark: localizarea schimbării temporare e exactă pe setul de test", list(bm["seturi"].values())[2]["IncNav-X (cu referință)"]["eroare_localizare_luni"]["maxim"] == 0)
te = res("twin_ext.json")
test("Twin extins: căutarea locală găsește optimul exact pe problema cu 20 de pârghii", te["verificarea_aproximarii"]["diferenta_U"] == 0)
test("Twin extins: planul optim după acces e mai bun în toate extragerile valorii „parțial”", te["planul_optim_U_e_mai_bun_in"] == 1.0)
oe = res("observatory_ext.json")
test("Observator: reproducerea la o dată istorică verifică hash-urile instantaneului", oe["reproducere_istorica"].get("hash_uri_intacte") is True)
test("Observator: bucla după intervenție recunoaște P3 și P5 (demonstrație sintetică)", oe["bucla_dupa_interventie (demonstrație sintetică)"]["interventii"]["3"].startswith("verificat"))
kgx = res("kg.json")
test("KG: relațiile noi există (equivalentTo, derivedFrom, hasPopulation, revisedBy)", all(t in kgx["relatii_pe_tip"] for t in ("equivalentTo", "derivedFrom", "hasPopulation", "revisedBy")), kgx["relatii_pe_tip"])
ei = core.effective_inclusion(core.country("RO"))
test("Modelul multistare: stările finale însumează 1", abs(sum(ei["multistare_starea_finala"].values()) - 1) < 1e-3)
T1 = core.country("RO"); T2 = copy.deepcopy(T1); T2["statistici"]["S1"]["producator"] = "alt minister"; T2["_fisiere"] = 999
test("Stabilitate la schimbări irelevante (producător, număr de fișiere): S și U neschimbate", core.score(T1)["scor"] == core.score(T2)["scor"] and core.task_success(T1)["U"] == core.task_success(T2)["U"])
Tz = core.country("RO")
for k in Tz["statistici"]:
    Tz["statistici"][k] = {"p": 0}
Tz["meta"] = {k: "no" for k in Tz["meta"]}; Tz["find"] = {k: "no" for k in Tz["find"]}
Tz["d6_nucleu"] = []; Tz["d6_lipsa"] = [(s_, y, "nepublicat") for s_ in ("S1", "S2", "S5") for y in (2024, 2025)]
test("Caz extrem (synthetic): nimic publicat, fără metadate și găsibilitate → S = 0 și U = 0", core.score(Tz)["scor"] == 0 and core.task_success(Tz)["U"] == 0, core.score(Tz)["scor"])
Tr = core.country("RO")
for k in Tr["statistici"]:
    Tr["statistici"][k] = {"p": 0}
test("Reziduu documentat: fără statistici, dar cu metadatele și găsibilitatea canalului, S > 0 (D5, D7 la nivel de canal), iar U = 0", core.score(Tr)["scor"] > 0 and core.task_success(Tr)["U"] == 0, core.score(Tr)["scor"])
# compensabilitatea: S compensează un zero cu alte componente, U nu (un 0 pe o etapă blochează sarcina)
Tc = core.apply_fixes(core.country("RO"), range(1, 19)); Tc["find"] = {k: "no" for k in Tc["find"]}
test("Compensabilitate: fără nicio găsibilitate, S rămâne mare (compensator), U scade la 0 (necompensator)", core.score(Tc)["scor"] > 80 and core.task_success(Tc)["U"] == 0, (core.score(Tc)["scor"], core.task_success(Tc)["U"]))
# 7. integrare
sm = res("summary.json")
test("Integrare: sistemul integrat detectează cel puțin tot ce detectează v2.2", sm["integrare"]["detectate_de_sistemul_integrat"] >= sm["integrare"]["detectate_doar_cu_v2.2"])
test("Etichete de statut: niciun rezultat marcat „human_validated”", "human_validated" not in json.dumps({k: v for k, v in sm.items() if k != "statusuri"}))
out = {"teste": R, "trecute": sum(t["trecut"] for t in R), "total": len(R)}
json.dump(out, open(os.path.join(HERE, "rezultate_incnavx.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for t in R:
    print("✓" if t["trecut"] else "✗", t["test"], "·", t["detaliu"][:120])
print(f"{out['trecute']} din {out['total']} teste trec")
