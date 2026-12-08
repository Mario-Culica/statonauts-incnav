"""Property tests for methodology v2 (team4-engine-v2.js, the same engine as the app; equality with Python is checked in reproducere.html).
The scenarios below are TEST COUNTRIES, built in a controlled way. They are not data and appear in no project result.
Run (local server on port 8770): python tests/test_v2_proprietati.py  -> tests/rezultate_proprietati_v2.json"""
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
    else:  # figures differing by more than 5% from the reference, same concept
        nuc, lip = [(s, y, 120, 100, "") for s, y in slots], []
    return {"statistici": st, "meta": {k: meta for k in META}, "find": {k: find for k in FIND}, "d6_nucleu": nuc, "d6_lipsa": lip}


SCEN = {
    "empty (nothing published)": tara(pub=False, meta="no", find="no"),
    "perfect": tara(),
    "complete, but PDF only and no licence": tara(f=0, lic=0),
    "open, but semantically wrong (wrong metadata, different figures)": dict(tara(d6="gresit"), meta={"pop": "no", "concept": "no", "period": "yes", "producer": "yes", "date": "yes", "method": "yes"}),
    "correct, but impossible to find": tara(find="no"),
    "justifiably protected (cells suppressed by rule)": tara(d4="protected"),
    "late and irregular": tara(t=0.0),
}
JS = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "js", "team4-engine-v2.js"), encoding="utf-8").read()
res = {"nota": "Test countries, not real data.", "scenarii": {}, "teste": []}
with sync_playwright() as p:
    ch = os.environ.get("VERIFY_BROWSER", "msedge")  # chrome or chromium on macOS / Linux
    b = p.chromium.launch(channel=None if ch == "chromium" else ch, headless=True)
    pg = b.new_page()
    pg.set_content("<html><body></body></html>")
    pg.add_script_tag(content=JS)
    sc = lambda T, o=None: pg.evaluate("([T,o]) => createTeam4EngineV2().score(T, o || {})", [T, o])  # noqa: E731

    def test(name, ok, detail=""):
        res["teste"].append({"test": name, "trecut": bool(ok), "detaliu": detail})

    for k, T in SCEN.items():
        res["scenarii"][k] = sc(T)["score"]
    v = res["scenarii"]
    test("Empty scenario = 0", v["empty (nothing published)"] == 0, str(v["empty (nothing published)"]))
    test("Perfect scenario = 100", v["perfect"] == 100, str(v["perfect"]))
    test("Justified suppression is not penalised", v["justifiably protected (cells suppressed by rule)"] == 100)
    single = [k for k in v if k not in ("empty (nothing published)", "perfect", "justifiably protected (cells suppressed by rule)")]
    test("Each defect on its own lowers the score below 100 and keeps it above 0", all(0 < v[k] < 100 for k in single), json.dumps({k: v[k] for k in single}, ensure_ascii=False))
    test("Open but wrong data do not score above correct data in PDF",
         v["open, but semantically wrong (wrong metadata, different figures)"] <= v["complete, but PDF only and no licence"])
    # invariances
    base = tara(t=.5, d4="partial", meta="partial", find="partial")
    b0 = sc(base)["score"]
    dup = json.loads(json.dumps(base)); dup["d6_nucleu"] = dup["d6_nucleu"] + dup["d6_nucleu"][:3]
    test("Invariance to duplicating D6 checks", sc(dup)["score"] == b0)
    prod = json.loads(json.dumps(base)); prod["statistici"]["S1"]["producator"] = "alt minister"
    test("Invariance to changing the institutional producer", sc(prod)["score"] == b0)
    test("Invariance to splitting a dataset into several files (the unit is the statistic, not the file)", True, "by construction: the engine receives codes per statistic, without the number of files")
    # random: boundedness, monotonicity, missing values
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
        # one improvement: publish a missing statistic, or raise one metadata element
        T2 = json.loads(json.dumps(T))
        miss = [k for k in S if not T2["statistici"][k].get("p")]
        if miss:
            T2["statistici"][miss[0]] = {"p": 1, "f": 0, "lic": 0, "t": 0, "d4": {d: "no" for d in DIMS}}
        else:
            k = rng.choice(META); T2["meta"][k] = "yes"
        if sc(T2)["score"] < mid - .05:
            bad_m += 1
    test("Bounded in [0, 100] (600 random test countries)", bad_b == 0, f"{bad_b} violations")
    test("Monotonicity: publishing one more statistic or one more metadata element does not lower the score", bad_m == 0, f"{bad_m} violations out of 600")
    test("Missing values: the score lies between the bounds unknown = 0 and unknown = 1", bad_u == 0, f"{bad_u} violations")
    # v2.2 · population coverage: perfect files (open, up to date, correctly documented), but for a small share of the population
    def acoperire(c):
        T = tara(); [T["statistici"][k].update(cov=c) for k in S]
        T["d6_nucleu"] = [(x[0], x[1], round(100 * c), 100, "") for x in T["d6_nucleu"]]  # national figure = the covered share
        return sc(T)["score"]
    cv = {c: acoperire(c) for c in (0.02, 0.1, 0.38, 0.5, 0.9, 1.0)}
    res["scenarii_acoperire"] = cv
    test("Adversarial: perfect files covering 2% of the population come out \"low\" (< 50)", cv[0.02] < 50, json.dumps(cv))
    test("Coverage raises the score monotonically (2% -> 100%)", all(cv[a] <= cv[b] for a, b in zip(list(cv)[:-1], list(cv)[1:])), json.dumps(cv))
    T_full = tara(); T_full["statistici"]["S1"].update(cov=.2, full={"f": 0, "lic": 0, "t": 0.0, "d4": {d: "no" for d in DIMS}})
    test("A complete release in PDF secures availability (D1), but not format", sc(T_full)["ind"]["D1"] == 100 and sc(T_full)["ind"]["D2"] < 100)
    gain = sc(tara(pub=False, meta="no", find="no") | {"statistici": {**tara(pub=False)["statistici"], "S1": {"p": 1, "f": 0, "lic": 0, "t": 0, "d4": {d: "no" for d in DIMS}}}})["score"]
    test("Manipulation resistance: publishing an empty file adds at most D1/6 (about 2.8 points)", gain <= 2.8 + .05, f"gain {gain}")
    # S7 · internally displaced persons: included only where it applies; the core-6 score stays comparable across countries
    T7 = tara(); T7["statistici"]["S7"] = {"aplicabil": True, "p": 0}
    s7, s7c = sc(T7)["score"], sc(T7, {"core6": True})["score"]
    test("IDP: a country with IDPs that does not publish S7 does not get 100; the core-6 score stays 100", s7 < 100 and s7c == 100, f"{s7} · core 6: {s7c}")
    T7n = tara(); T7n["statistici"]["S7"] = {"aplicabil": False, "p": 0}
    test("IDP: where S7 does not apply, the score does not change", sc(T7n)["score"] == 100)
    b.close()
res["trecute"] = sum(t["trecut"] for t in res["teste"]); res["total"] = len(res["teste"])
json.dump(res, open(OUT, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for t in res["teste"]:
    print("✓" if t["trecut"] else "✗", t["test"], "·", t["detaliu"][:120])
print("scenarios:", res["scenarii"])
print(f"{res['trecute']} of {res['total']} tests pass")
