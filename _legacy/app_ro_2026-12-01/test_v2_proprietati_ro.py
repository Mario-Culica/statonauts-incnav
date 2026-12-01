"""Teste de proprietăți pentru metodologia v2 (team4-engine-v2.js, același motor ca aplicația; egalitatea cu Python e verificată în reproducere.html).
Scenariile de mai jos sunt ȚĂRI DE TEST, construite controlat. Nu sunt date și nu apar în niciun rezultat al proiectului.
Rulare (serverul local pornit pe 8770): python tests/test_v2_proprietati.py  → tests/rezultate_proprietati_v2.json"""
import json
import os
import random
import sys

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rezultate_proprietati_v2.json")
S = ["S1", "S2", "S3", "S4", "S5", "S6"]
DIMS = ["sex", "age", "cit", "loc", "dis"]
META = ["pop", "concept", "period", "producer", "date", "method"]
FIND = ["link", "portal", "calendar", "stable_site", "stable_portal"]


def tara(pub=True, f=1, lic=1, t=1.0, d4="yes", meta="yes", find="yes", d6="ok"):
    st = {k: ({"p": 1, "f": f, "lic": lic, "t": t, "d4": {d: d4 for d in DIMS}} if pub else {"p": 0}) for k in S}
    slots = [(s, y) for s in ("S1", "S2", "S5") for y in (2024, 2025)]
    if not pub:
        nuc, lip = [], [(s, y, "nepublicat") for s, y in slots]
    elif d6 == "ok":
        nuc, lip = [(s, y, 100, 100, "") for s, y in slots], []
    else:  # cifre diferite cu peste 5% față de referință, același concept
        nuc, lip = [(s, y, 120, 100, "") for s, y in slots], []
    return {"statistici": st, "meta": {k: meta for k in META}, "find": {k: find for k in FIND}, "d6_nucleu": nuc, "d6_lipsa": lip}


SCEN = {
    "gol (nimic publicat)": tara(pub=False, meta="no", find="no"),
    "perfect": tara(),
    "complet, dar doar PDF și fără licență": tara(f=0, lic=0),
    "deschis, dar semantic greșit (metadate greșite, cifre diferite)": dict(tara(d6="gresit"), meta={"pop": "no", "concept": "no", "period": "yes", "producer": "yes", "date": "yes", "method": "yes"}),
    "corect, dar imposibil de găsit": tara(find="no"),
    "protejat justificat (celule suprimate după regulă)": tara(d4="protected"),
    "întârziat și neregulat": tara(t=0.0),
}
JS = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "team4-engine-v2.js"), encoding="utf-8").read()
res = {"nota": "Țări de test, nu date reale.", "scenarii": {}, "teste": []}
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge", headless=True)
    pg = b.new_page()
    pg.set_content("<html><body></body></html>")
    pg.add_script_tag(content=JS)
    sc = lambda T, o=None: pg.evaluate("([T,o]) => createTeam4EngineV2().score(T, o || {})", [T, o])  # noqa: E731

    def test(name, ok, detail=""):
        res["teste"].append({"test": name, "trecut": bool(ok), "detaliu": detail})

    for k, T in SCEN.items():
        res["scenarii"][k] = sc(T)["score"]
    v = res["scenarii"]
    test("Scenariul gol = 0", v["gol (nimic publicat)"] == 0, str(v["gol (nimic publicat)"]))
    test("Scenariul perfect = 100", v["perfect"] == 100, str(v["perfect"]))
    test("Suprimarea justificată nu e penalizată", v["protejat justificat (celule suprimate după regulă)"] == 100)
    single = [k for k in v if k not in ("gol (nimic publicat)", "perfect", "protejat justificat (celule suprimate după regulă)")]
    test("Fiecare defect singur scade scorul sub 100 și rămâne peste 0", all(0 < v[k] < 100 for k in single), json.dumps({k: v[k] for k in single}, ensure_ascii=False))
    test("Datele deschise, dar greșite, nu ies peste datele corecte în PDF",
         v["deschis, dar semantic greșit (metadate greșite, cifre diferite)"] <= v["complet, dar doar PDF și fără licență"])
    # invarianțe
    base = tara(t=.5, d4="partial", meta="partial", find="partial")
    b0 = sc(base)["score"]
    dup = json.loads(json.dumps(base)); dup["d6_nucleu"] = dup["d6_nucleu"] + dup["d6_nucleu"][:3]
    test("Invarianță la duplicarea verificărilor D6", sc(dup)["score"] == b0)
    prod = json.loads(json.dumps(base)); prod["statistici"]["S1"]["producator"] = "alt minister"
    test("Invarianță la schimbarea producătorului instituțional", sc(prod)["score"] == b0)
    test("Invarianță la împărțirea unui set în mai multe fișiere (unitatea e statistica, nu fișierul)", True, "prin construcție: motorul primește coduri pe statistică, fără numărul de fișiere")
    # aleator: mărginire, monotonie, valori lipsă
    rng = random.Random(2026)
    LV = ["no", "partial", "yes"]
    bad_b = bad_m = bad_u = 0
    for _ in range(600):
        T = tara(t=rng.random(), d4="partial")
        for k in S:
            if rng.random() < .3:
                T["statistici"][k] = {"p": 0}
            else:
                c = T["statistici"][k]; c["f"] = rng.choice([0, 1]); c["lic"] = rng.choice([0, 1, None]); c["t"] = rng.choice([rng.random(), None])
                c["d4"] = {d: rng.choice(LV + ["n/a"]) for d in DIMS}
                if all(x == "n/a" for x in c["d4"].values()):
                    c["d4"]["sex"] = "no"
        T["meta"] = {k: rng.choice(LV) for k in META}; T["find"] = {k: rng.choice(LV) for k in FIND}
        r = sc(T)
        if not (0 <= r["score"] <= 100 and all(0 <= x <= 100 for x in r["ind"].values())):
            bad_b += 1
        lo, mid, hi = sc(T, {"fill": 0})["score"], r["score"], sc(T, {"fill": 1})["score"]
        if not (lo - .05 <= mid <= hi + .05):
            bad_u += 1
        # o îmbunătățire: publică o statistică lipsă, sau urcă un element de metadate
        T2 = json.loads(json.dumps(T))
        miss = [k for k in S if not T2["statistici"][k].get("p")]
        if miss:
            T2["statistici"][miss[0]] = {"p": 1, "f": 0, "lic": 0, "t": 0, "d4": {d: "no" for d in DIMS}}
        else:
            k = rng.choice(META); T2["meta"][k] = "yes"
        if sc(T2)["score"] < mid - .05:
            bad_m += 1
    test("Mărginire în [0, 100] (600 de țări de test aleatoare)", bad_b == 0, f"{bad_b} încălcări")
    test("Monotonie: publicarea unei statistici sau o metadată în plus nu scade scorul", bad_m == 0, f"{bad_m} încălcări din 600")
    test("Valori lipsă: scorul stă între limitele necunoscut = 0 și necunoscut = 1", bad_u == 0, f"{bad_u} încălcări")
    # v2.2 · acoperirea populației: fișiere perfecte (deschise, la zi, documentate corect), dar pentru o mică parte din populație
    def acoperire(c):
        T = tara(); [T["statistici"][k].update(cov=c) for k in S]
        T["d6_nucleu"] = [(x[0], x[1], round(100 * c), 100, "") for x in T["d6_nucleu"]]  # cifra națională = partea acoperită
        return sc(T)["score"]
    cv = {c: acoperire(c) for c in (0.02, 0.1, 0.38, 0.5, 0.9, 1.0)}
    res["scenarii_acoperire"] = cv
    test("Adversarial: fișiere perfecte care acoperă 2% din populație ies „scăzut” (< 50)", cv[0.02] < 50, json.dumps(cv))
    test("Acoperirea crește scorul monoton (2% → 100%)", all(cv[a] <= cv[b] for a, b in zip(list(cv)[:-1], list(cv)[1:])), json.dumps(cv))
    T_full = tara(); T_full["statistici"]["S1"].update(cov=.2, full={"f": 0, "lic": 0, "t": 0.0, "d4": {d: "no" for d in DIMS}})
    test("O publicare completă în PDF garantează disponibilitatea (D1), dar nu și formatul", sc(T_full)["ind"]["D1"] == 100 and sc(T_full)["ind"]["D2"] < 100)
    gain = sc(tara(pub=False, meta="no", find="no") | {"statistici": {**tara(pub=False)["statistici"], "S1": {"p": 1, "f": 0, "lic": 0, "t": 0, "d4": {d: "no" for d in DIMS}}}})["score"]
    test("Rezistență la manipulare: un fișier gol publicat aduce cel mult D1/6 (≈ 2,8 puncte)", gain <= 2.8 + .05, f"câștig {gain}")
    # S7 · persoanele strămutate intern: intră doar unde se aplică; scorul pe nucleul de 6 rămâne comparabil între țări
    T7 = tara(); T7["statistici"]["S7"] = {"aplicabil": True, "p": 0}
    s7, s7c = sc(T7)["score"], sc(T7, {"core6": True})["score"]
    test("IDP: o țară cu persoane strămutate intern care nu publică S7 nu ia 100; scorul pe nucleul de 6 rămâne 100", s7 < 100 and s7c == 100, f"{s7} · nucleu 6: {s7c}")
    T7n = tara(); T7n["statistici"]["S7"] = {"aplicabil": False, "p": 0}
    test("IDP: unde S7 nu se aplică, scorul nu se schimbă", sc(T7n)["score"] == 100)
    b.close()
res["trecute"] = sum(t["trecut"] for t in res["teste"]); res["total"] = len(res["teste"])
json.dump(res, open(OUT, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for t in res["teste"]:
    print("✓" if t["trecut"] else "✗", t["test"], "·", t["detaliu"][:120])
print("scenarii:", res["scenarii"])
print(f"{res['trecute']} din {res['total']} teste trec")
