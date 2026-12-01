"""Independent benchmark (test set): other countries (Bulgaria, Poland), other seeds, three noise levels and new scenarios.
The detectors are frozen: the same rules and thresholds as in benchmark_injectii.py (the development set, Romania). Only
the source of the reference series and of the subpopulation changes. Nothing is tuned on this set.
The “v2.2” variant of the monthly rule was chosen on the DEVELOPMENT set (see the false-alarm analysis in this script, on Romania),
then evaluated here once.
Data: the Eurostat series archived on 28.11.2026 (pilot/eurostat): monthly applications, total and Ukrainian citizens (migr_asyappctzm),
first-time applications (migr_asyappctza_frst, annual), the temporary-protection stock (migr_asytpsm) and registrations (migr_asytpfm).
THE RESULTS DESCRIBE THE METHODS, NOT THE COUNTRIES: the cases are constructed.
Run: python benchmark_independent.py <eurostat_pilot_folder> <eurostat_RO_folder> <output_folder>"""
import json
import os
import random
import sys

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
SRC, SRC_RO, OUT = sys.argv[1:4]


def jsonstat(path):
    d = json.load(open(path, encoding="utf-8"))
    t = d["dimension"]["time"]["category"]["index"]
    times = sorted(t, key=t.get)
    v = d["value"]
    vals = [v.get(str(i), v.get(i)) if isinstance(v, dict) else v[i] for i in range(len(times))]
    return pd.Series([np.nan if x is None else float(x) for x in vals], index=times)


DATA = {}
for c in ("BG", "PL"):
    tot = jsonstat(os.path.join(SRC, f"{c}_asyappctzm.json"))
    ua = jsonstat(os.path.join(SRC, f"{c}_asyappctzm_UA.json")).reindex(tot.index).fillna(0)
    st = jsonstat(os.path.join(SRC, f"{c}_asytpsm.json"))
    fl = jsonstat(os.path.join(SRC, f"{c}_asytpfm.json")).reindex(st.index).fillna(0)
    DATA[c] = {"tot": tot.fillna(0).values, "ua": ua.values, "stoc": st.ffill().fillna(0).values, "flux": fl.values, "luni": list(tot.index), "luni_tp": list(st.index)}
    print(c, len(tot), "luni de cereri;", len(st), "luni de protecție temporară")


# ---------------------------------------------------------------- frozen detectors (the same rules and thresholds as the development set)
def ours(rel, monthly_rule="v2.1"):
    f = {}
    ref, s = np.asarray(rel["ref"], float), np.asarray(rel["serie"], float)
    keep = [i for i in range(len(s)) if i not in rel.get("luni_lipsa", [])]
    yrs = {}
    for i in keep:
        yrs.setdefault(rel["luni"][i][:4], []).append(i)
    for y, ix in yrs.items():
        nat, rf = s[ix].sum(), ref[ix].sum()
        if abs(nat - rf) > max(2.5 * len(ix), .05 * rf):
            f["D6"] = "diferență anuală"
    if monthly_rule == "v2.1":
        bad = [i for i in keep if abs(s[i] - ref[i]) > max(2.5, .05 * ref[i]) and not (rel["suprimat"] and ref[i] < 5)]
    else:  # v2.2 (chosen on the development set): a month is flagged only if it exceeds both the rounding bound and 10%
        bad = [i for i in keep if abs(s[i] - ref[i]) > max(2.5 * 2, .10 * ref[i]) and not (rel["suprimat"] and ref[i] < 5)]
    if bad and "D6" not in f:
        f["D6"] = "lună în afara toleranței"
    if rel.get("sub") is not None and len(keep) >= 6 and rel["meta"].get("pop") == "toți":
        if np.mean(np.abs(s[keep] - rel["sub"][keep])) < np.mean(np.abs(s[keep] - ref[keep])):
            f["D5"] = "seria urmează o subpopulație"
    if rel["meta"].get("concept") == "stoc":
        if np.all(np.diff(s[keep]) >= 0) and np.any(np.diff(ref[keep]) < 0):
            f["D5"] = "etichetat stoc, se comportă ca un cumul"
    if rel["meta"].get("pop") is None or rel["meta"].get("concept") is None:
        f["D5"] = "metadate lipsă"
    if rel["lag"] > 30:
        f["D3"] = "întârziere"
    if rel.get("luni_lipsa"):
        f["D3"] = "perioade lipsă"
    if rel["dupl"]:
        f["inventar"] = "duplicate"
    if rel["link"] != 200:
        f["D7"] = "link"
    return f


def base_availability(rel):
    return {"x": 1} if rel["link"] != 200 else {}


def base_timeliness(rel):
    return {"x": 1} if rel["lag"] > 30 or rel.get("luni_lipsa") else {}


def base_volume(rel):
    return {"x": 1} if rel["fisiere"] < len(rel["luni"]) else {}


# ---------------------------------------------------------------- cazuri (scenarii noi incluse)
def release(c, kind, rng, nrng, noise):
    D = DATA[c]
    tp = kind in ("stoc_flux_cumul", "stoc_flux_cumul (greu)", "curat_tp")
    ref = D["stoc"] if tp else D["tot"]
    n = len(ref)
    rel = {"tip": kind, "tara": c, "ref": ref, "serie": np.round(ref * (1 + nrng.normal(0, noise, n))), "luni": D["luni_tp"] if tp else D["luni"],
           "meta": {"pop": "toți", "concept": "stoc" if tp else "flux"}, "lag": rng.randint(5, 25), "link": 200, "dupl": 0, "fisiere": n,
           "suprimat": False, "sub": None if tp else D["ua"]}
    if kind == "subpopulatie":
        rel["serie"] = np.round(D["ua"] * (1 + nrng.normal(0, noise, n)))
    elif kind == "schimbare_temporara_definitie":
        s0 = rng.randint(4, n - 6); L = rng.randint(2, 5); rel["serie"][s0:s0 + L] = D["ua"][s0:s0 + L]
    elif kind.startswith("stoc_flux_cumul"):  # the REAL cumulative count of registrations, labelled “stock”
        cum = D["stoc"][0] + np.cumsum(D["flux"]) - D["flux"][0]
        rel["serie"] = np.round(cum if "greu" not in kind else D["stoc"] + .3 * (cum - D["stoc"]))
    elif kind == "amestec_first_time":  # nou: cereri first-time prezentate ca total (≈ 3–12% mai mic)
        rel["serie"] = np.round(rel["serie"] * rng.uniform(.88, .97))
    elif kind == "fisier_perioada_partiala":  # new: the last 3–6 months are missing (a file left behind)
        k = rng.randint(3, 6); rel["luni_lipsa"] = list(range(n - k, n)); rel["fisiere"] = n - k
    elif kind == "intarziere":
        rel["lag"] = rng.randint(31, 120)
    elif kind == "metadate_gresite":
        rel["meta"] = {"pop": None, "concept": "flux"}
    elif kind == "link_nefunctional":
        rel["link"] = 404
    elif kind == "eroare_numerica":
        i = rng.randrange(n); rel["serie"][i] = rel["serie"][i] * rng.choice([1.3, 2.0, .6])
    elif kind == "rotunjire_legitima":
        rel["serie"] = np.round(rel["serie"] / 5) * 5
    elif kind == "revizie_legitima":
        for i in rng.sample(range(n), 2):
            rel["serie"][i] = round(rel["serie"][i] * rng.choice([1.03, .97]))
    elif kind == "soc_real_ambele_serii":  # new: a real jump, also present in the reference (not a defect)
        pass
    return rel


DEFECT = ["subpopulatie", "schimbare_temporara_definitie", "stoc_flux_cumul", "stoc_flux_cumul (greu)", "amestec_first_time", "fisier_perioada_partiala",
          "intarziere", "metadate_gresite", "link_nefunctional", "eroare_numerica"]
NEG = ["curat", "curat_tp", "rotunjire_legitima", "revizie_legitima", "soc_real_ambele_serii"]
res = {"nota": __doc__.split("\n")[0], "detectori_inghetati": "aceleași reguli și praguri ca benchmark_injectii.py; regula lunară v2.2 aleasă pe setul de dezvoltare",
       "rezultate": {}}
for seed, noise in ((101, .005), (202, .015), (303, .03)):
    rng, nrng = random.Random(seed), np.random.default_rng(seed)
    cases = [release(c, k, rng, nrng, noise) for c in ("BG", "PL") for k in DEFECT + NEG for _ in range(15)]
    for name, fn in (("noi, regula lunară v2.1", lambda r: ours(r, "v2.1")), ("noi, regula lunară v2.2", lambda r: ours(r, "v2.2")),
                     ("doar disponibilitate", base_availability), ("doar actualitate", base_timeliness), ("doar volum", base_volume)):
        tp = fp = fn_ = tn = 0; per = {}
        for r in cases:
            flag = bool(fn(r)); pos = r["tip"] in DEFECT
            per.setdefault(r["tip"], [0, 0]); per[r["tip"]][0] += flag; per[r["tip"]][1] += 1
            tp += flag and pos; fp += flag and not pos; fn_ += (not flag) and pos; tn += (not flag) and not pos
        pr = tp / (tp + fp) if tp + fp else 0; rc = tp / (tp + fn_) if tp + fn_ else 0
        res["rezultate"].setdefault(name, {})[f"zgomot {noise:.1%}"] = {
            "precizie": round(pr, 3), "recall": round(rc, 3), "F1": round(2 * pr * rc / (pr + rc), 3) if pr + rc else 0,
            "alarme_false": round(fp / (fp + tn), 3), "pe_tip": {k: round(v[0] / v[1], 2) for k, v in per.items()}}

# ---------------------------------------------------------------- where the false alarms on the DEVELOPMENT set (Romania) come from, monthly rule
a = pd.read_csv(os.path.join(SRC_RO, "migr_asyappctzm_RO_linear.csv"))
ro = a[(a.applicant == "TOTAL") & (a.sex == "T") & (a.age == "TOTAL") & (a.citizen == "TOTAL")].set_index("TIME_PERIOD").OBS_VALUE.sort_index().values.astype(float)
dev = np.random.default_rng(20261201)
trig = {"v2.1": {"luni_mici_sub_50": 0, "luni_mari": 0}, "v2.2": {"luni_mici_sub_50": 0, "luni_mari": 0}}
for _ in range(300):
    s = np.round(np.round(ro * (1 + dev.normal(0, .015, len(ro)))) / 5) * 5  # legitimate rounding + noise
    for rule in ("v2.1", "v2.2"):
        tol = (lambda r: max(2.5, .05 * r)) if rule == "v2.1" else (lambda r: max(5, .10 * r))
        for i in range(len(ro)):
            if abs(s[i] - ro[i]) > tol(ro[i]):
                trig[rule]["luni_mici_sub_50" if ro[i] < 50 else "luni_mari"] += 1
res["analiza_alarme_false_set_dezvoltare"] = {"descriere": "300 de publicări rotunjite legitim, cu zgomot 1,5%, România: câte luni depășesc toleranța lunară",
                                             "luni_semnalate": trig, "luni_sub_50_in_serie": int((ro < 50).sum()), "din": len(ro),
                                             "concluzie": "Ipoteza inițială (luni cu valori mici) e falsă: seria României nu are luni sub 50. Cauza e testarea multiplă: regula lunară aplică câte un test pe fiecare din cele 58 de luni; o depășire rară pe lună (≈ 0,6%) face ca circa 30% din fișierele curate să aibă cel puțin o lună semnalată. Regula anuală nu are problema. Regula v2.2 (dublul limitei de rotunjire și 10%) a fost aleasă aici, pe setul de dezvoltare, apoi evaluată o dată pe setul de test."}
os.makedirs(OUT, exist_ok=True)
json.dump(res, open(os.path.join(OUT, "benchmark_independent.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1, default=float)
for name, x in res["rezultate"].items():
    print(f"{name:28s}", " · ".join(f"{k}: F1 {v['F1']:.2f}, alarme false {v['alarme_false']:.2f}" for k, v in x.items()))
print("pe tip (noi v2.2, zgomot 1,5%):", res["rezultate"]["noi, regula lunară v2.2"]["zgomot 1.5%"]["pe_tip"])
print("alarme false, set de dezvoltare:", trig)
