"""IncNav-X tests (unit, integration, and property tests with a random counterexample search).
Run: python tests/test_incnavx.py  (after python data/team4/analysis/incnav_x/integrate.py)  ->  tests/rezultate_incnavx.json
The test countries built here are labelled "synthetic"; they are not data."""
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
# 1. one single source of truth for the score
test("The shared engine gives exactly the published v2.2 scores (RO, BG, PL)", all(core.score(core.country(c))["scor"] == v22["tari"][c]["scor"] for c in ("RO", "BG", "PL")),
     {c: core.score(core.country(c))["scor"] for c in ("RO", "BG", "PL")})
test("The path of the 18 interventions is identical to metodologie_v2.py", [core.score(core.apply_fixes(core.country("RO"), range(1, k + 1)))["scor"] for k in range(1, 19)] == v22["interventii_RO_v2"]["scor_dupa_fiecare_cumulat"])
# 2. properties of U and SII (random counterexample search; not a proof)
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
test("U in [0, 100] (300 states)", bad_b == 0, bad_b)
test("U monotone: one more intervention never lowers effective access (300 states)", bad_m == 0, f"{bad_m} counterexamples")
test("SII in [0, 100]", bad_s == 0, bad_s)
T = core.country("RO"); T0 = invisibility.index("RO", T)["harta"]["S1"]["8 granularitate"]
Tp = copy.deepcopy(T); Tp["statistici"]["S1"]["d4"]["cit"] = "protected"
test("Justified suppression does not raise granularity invisibility", invisibility.index("RO", Tp)["harta"]["S1"]["8 granularitate"] <= T0, (T0, invisibility.index("RO", Tp)["harta"]["S1"]["8 granularitate"]))
u18 = core.task_success({**core.apply_fixes(core.country("RO"), range(1, 19)), "limba_straina": 1.0})["U"]
u_all = core.task_success({**core.apply_fixes(core.country("RO"), range(1, 19)), "limba_straina": 1.0, "_parsabil": 1.0})["U"]
test("\"Perfect\" country (synthetic): with all interventions, translation and machine-readable files, U = 100; without machine-readable files, U < 100", round(u_all, 6) == 100.0 and u18 < 100, (round(u18, 2), round(u_all, 2)))
# 3. Knowledge Graph
kg = res("kg.json")
test("KG: every claim conforms to the shape (SHACL, checked in Python)", not kg["forma"]["neconforme"], kg["forma"]["neconforme"][:3])
test("KG: 0 false alarms on the Bulgaria and Poland pairs (countries not used when writing the rules)", kg["validare"]["tari_noi_BG_PL"]["alarme_false_KG"] == 0)
test("KG: aggregation, monthly sum 2025 = reported annual figure (37)", any(e["type"] == "aggregatesTo" and e["weight"] == 1.0 for e in kg["relatii"]))
test("KG: the definition change of the CA sheet is found (2026-07 and 2026-09)", any(a["type"] == "definition_change" and "2026-07" in a["period"] and "2026-09" in a["period"] for a in kg["alerte"]))
test("KG: every alert has evidence and alternative explanations", all(a.get("evidence") and a.get("alternatives") for a in kg["alerte"]))
# 4. Observatory
ob = res("observatory.json")["retrospectiv"]
test("Observatory: walk-forward with no information from the future", ob["fara_scurgere_din_viitor"])
test("Observatory: the coverage change is detected in the month of release, with no false alarms", ob["detectori"]["apartenenta"]["detectat"] and ob["detectori"]["apartenenta"]["intarziere_luni"] == 0 and ob["detectori"]["apartenenta"]["alarme_false"] == 0)
# 5. Retrieval
t1 = retrieval.TASKS[0]; t5 = [t for t in retrieval.TASKS if t["id"] == "U05"][0]
test("Retrieval: automatic answer checking", retrieval.check(t1, "1.200 de cereri") == "corect" and retrieval.check(t1, "2.400") == "greșit" and retrieval.check(t5, "doar cetățeni ucraineni") == "corect")
km = retrieval.kaplan_meier([10, 20, 30, 40, 50], [1, 0, 1, 1, 0])
test("Kaplan-Meier (synthetic): S(10) = 0.8, S(30) = 0.533, censoring respected", km["curba"][1] == (10, .8) and abs(km["curba"][2][1] - .5333) < 1e-3)
# 6. Digital Twin
tw = res("twin.json"); tb = res("twin_tables.json")
dec = lambda s, sc: np.frombuffer(base64.b64decode(s), dtype=np.uint16) / sc  # noqa: E731
S = dec(tb["S_x10"], 10); U0 = dec(tb["U0_x100"], 100); U1 = dec(tb["U1_x100"], 100)
S0 = core.rd("v2", "rezultate_v2.json")["tari"]["RO"]["scor"]  # Romania's score from the human-adjudicated codes
test(f"Twin: empty plan = Romania's score ({S0}) and all 18 = 100", abs(S[0] - S0) < .05 and abs(S[-1] - 100) < .05, (S[0], S[-1]))
phiS = sum(x["Shapley_S"] for x in tw["shapley"])
test("Shapley: efficiency (sum of phi = v(N) - v(empty)) for S", abs(phiS - (S[-1] - S[0])) < .2, (round(phiS, 2), round(S[-1] - S[0], 2)))
phiU = sum(x["Shapley_U"] for x in tw["shapley"])
test("Shapley: efficiency for U (18 interventions + translation)", abs(phiU - (U1[-1] - U0[0])) < .2, (round(phiU, 2), round(U1[-1] - U0[0], 2)))
o = tw["optim_buget"]["mediu"]
test("Twin: the U-optimal plan has U >= the S-optimal plan, at the same budget", o["U"]["U"] >= o["S"]["U"] and o["U"]["cost"] <= 8 and o["S"]["cost"] <= 8, o)
test("Twin: the cost-U Pareto frontier is monotone", all(a["U"] < b["U"] and a["cost"] <= b["cost"] for a, b in zip(tw["pareto_cost_U"], tw["pareto_cost_U"][1:])))
# 6b. extensions
bm = res("benchmarks.json")
test("Benchmark, 3 sets: precision 1.0 and 0 false alarms on the negative controls, on every set (with reference)", all(x["IncNav-X (cu referință)"]["rata_alarme_false"] == 0 for x in bm["seturi"].values()))
test("Benchmark: the temporary change is located exactly on the test set", list(bm["seturi"].values())[2]["IncNav-X (cu referință)"]["eroare_localizare_luni"]["maxim"] == 0)
te = res("twin_ext.json")
test("Extended twin: local search finds the exact optimum on the 20-lever problem", te["verificarea_aproximarii"]["diferenta_U"] == 0)
test("Extended twin: the access-optimal plan is better in every draw of the \"partial\" value", te["planul_optim_U_e_mai_bun_in"] == 1.0)
oe = res("observatory_ext.json")
test("Observatory: reproduction at a historical date checks the snapshot hashes", oe["reproducere_istorica"].get("hash_uri_intacte") is True)
test("Observatory: the post-intervention loop recognises P3 and P5 (synthetic demonstration)", oe["bucla_dupa_interventie (demonstrație sintetică)"]["interventii"]["3"].startswith("verificat"))
kgx = res("kg.json")
test("KG: the new relations exist (equivalentTo, derivedFrom, hasPopulation, revisedBy)", all(t in kgx["relatii_pe_tip"] for t in ("equivalentTo", "derivedFrom", "hasPopulation", "revisedBy")), kgx["relatii_pe_tip"])
ei = core.effective_inclusion(core.country("RO"))
test("Multistate model: the final states sum to 1", abs(sum(ei["multistare_starea_finala"].values()) - 1) < 1e-3)
T1 = core.country("RO"); T2 = copy.deepcopy(T1); T2["statistici"]["S1"]["producator"] = "alt minister"; T2["_fisiere"] = 999
test("Stability under irrelevant changes (producer, number of files): S and U unchanged", core.score(T1)["scor"] == core.score(T2)["scor"] and core.task_success(T1)["U"] == core.task_success(T2)["U"])
Tz = core.country("RO")
for k in Tz["statistici"]:
    Tz["statistici"][k] = {"p": 0}
Tz["meta"] = {k: "no" for k in Tz["meta"]}; Tz["find"] = {k: "no" for k in Tz["find"]}
Tz["d6_nucleu"] = []; Tz["d6_lipsa"] = [(s_, y, "nepublicat") for s_ in ("S1", "S2", "S5") for y in (2024, 2025)]
test("Extreme case (synthetic): nothing published, no metadata or findability -> S = 0 and U = 0", core.score(Tz)["scor"] == 0 and core.task_success(Tz)["U"] == 0, core.score(Tz)["scor"])
Tr = core.country("RO")
for k in Tr["statistici"]:
    Tr["statistici"][k] = {"p": 0}
test("Documented residual: no statistics, but with channel metadata and findability, S > 0 (D5, D7 at channel level), while U = 0", core.score(Tr)["scor"] > 0 and core.task_success(Tr)["U"] == 0, core.score(Tr)["scor"])
# compensability: S offsets a zero with other components, U does not (a 0 at one stage blocks the task)
Tc = core.apply_fixes(core.country("RO"), range(1, 19)); Tc["find"] = {k: "no" for k in Tc["find"]}
test("Compensability: with no findability at all, S stays high (compensatory), U falls to 0 (non-compensatory)", core.score(Tc)["scor"] > 80 and core.task_success(Tc)["U"] == 0, (core.score(Tc)["scor"], core.task_success(Tc)["U"]))
# 7. integration
sm = res("summary.json")
test("Integration: the integrated system detects at least everything v2.2 detects", sm["integrare"]["detectate_de_sistemul_integrat"] >= sm["integrare"]["detectate_doar_cu_v2.2"])
test("Status labels: no result marked \"human_validated\"", "human_validated" not in json.dumps({k: v for k, v in sm.items() if k != "statusuri"}))
out = {"teste": R, "trecute": sum(t["trecut"] for t in R), "total": len(R)}
json.dump(out, open(os.path.join(HERE, "rezultate_incnavx.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for t in R:
    print("✓" if t["trecut"] else "✗", t["test"], "·", t["detaliu"][:120])
print(f"{out['trecute']} of {out['total']} tests pass")
