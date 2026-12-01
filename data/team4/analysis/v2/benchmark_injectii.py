"""Experimental benchmark: dissemination problems injected under control into clean real data.
The clean data: Romania's Eurostat series (monthly asylum applications by citizenship, migr_asyappctzm; the temporary-protection stock,
migr_asytpsm), 2022–2026. On top of them we simulate “national publications” with known defects and with negative controls (legitimate
rounding and suppression, clean publications). THE RESULTS ARE ABOUT METHODS, NOT ABOUT ROMANIA: the cases are constructed.

We compare the detectors of our methodology (the D3, D5, D6, D7 rules and the H1/H2 tests) with baseline assessments that look only at
availability, format, volume or timeliness. Measures: precision, recall, F1, the false-alarm rate on negative controls,
the localisation error of the definition change (PELT).
Run: python benchmark_injectii.py <eurostat_RO_folder> <output_folder>"""
import json
import os
import random
import sys

import numpy as np
import pandas as pd
import ruptures as rpt

sys.stdout.reconfigure(encoding="utf-8")
SRC, OUT = sys.argv[1], sys.argv[2]
rng = random.Random(20261201)
np_rng = np.random.default_rng(20261201)

# ---------------------------------------------------------------- date curate
a = pd.read_csv(os.path.join(SRC, "migr_asyappctzm_RO_linear.csv"))
a = a[(a.applicant == "TOTAL") & (a.sex == "T") & (a.age == "TOTAL")]
tot = a[a.citizen == "TOTAL"].set_index("TIME_PERIOD").OBS_VALUE.sort_index()
cit = a[~a.citizen.isin(["TOTAL", "EXT_EU27_2020", "EU27_2020_FOR", "EU27_2020", "UNK", "STLS"])].pivot_table(index="TIME_PERIOD", columns="citizen", values="OBS_VALUE", aggfunc="sum").reindex(tot.index).fillna(0)
big = cit.sum().sort_values(ascending=False)
top = list(big.index[:8])
months = list(tot.index)
t = pd.read_csv(os.path.join(SRC, "migr_asytpsm_RO_linear.csv"))
t = t[(t.sex == "T") & (t.age == "TOTAL") & (t.citizen == "TOTAL")]
tp = t.groupby("TIME_PERIOD").OBS_VALUE.sum().sort_index()
print(f"date curate: {len(months)} luni de cereri ({months[0]}–{months[-1]}), {len(big)} cetățenii; protecție temporară {len(tp)} luni")


def r5(x):
    return np.round(np.asarray(x, float) / 5) * 5


def release(kind, hard=False):
    """A simulated publication + the truth about it (which defect it has)."""
    rel = {"tip": kind, "serie": tot.values.astype(float).copy(), "luni": months[:], "meta": {"pop": "toți solicitanții", "concept": "flux"},
           "lag": rng.randint(5, 25), "link": 200, "fisiere": len(months), "dupl": 0, "format": "xlsx", "suprimat": False, "stoc": False,
           "start_def": None}
    n = len(months)
    # realistic noise between national publication and Eurostat (revisions, Dublin cases, different extraction dates): ≈ 1.5%
    noise = 1 + np_rng.normal(0, .015, n)
    rel["serie"] = np.round(rel["serie"] * noise)
    if kind == "revizie_legitima":  # negative control: 1–2 months revised by 3–4%, with a published revision note
        for i in rng.sample(range(n), rng.randint(1, 2)):
            rel["serie"][i] = round(rel["serie"][i] * rng.choice([1.03, 1.04, .97, .96]))
        rel["meta"]["revizii"] = "notă de revizie publicată"
    if kind == "subpopulatie":  # a single citizenship, labelled as the total
        # hard: the dominant citizenship (≈ the total in months with a single large group)
        c = top[0] if hard else rng.choice(top[:3]); rel["serie"] = cit[c].values.astype(float)
    elif kind == "cetatenii_eliminate":
        pool = list(big.index[10:25]) if hard else top[:6]  # hard: small citizenships
        k = rng.randint(1, 3); cs = rng.sample(pool, k); rel["serie"] = tot.values - cit[cs].sum(axis=1).values
    elif kind == "schimbare_temporara_definitie":
        s0 = rng.randint(8, n - 14); L = 2 if hard else rng.randint(4, 12); c = rng.choice(top[:3])
        rel["serie"][s0:s0 + L] = cit[c].values[s0:s0 + L]; rel["start_def"] = s0
    elif kind == "stoc_flux_cumul":  # temporary protection: a cumulative count is published, labelled “stock”
        # cumulative registrations = the stock + everyone who left the system; the monthly exit rate is a benchmark parameter
        st = tp.values.astype(float); rate = rng.uniform(.002, .006) if hard else rng.uniform(.01, .03)
        rel["serie"] = st + np.cumsum(rate * st); rel["ref_stoc"] = st; rel["stoc"] = True; rel["meta"]["concept"] = "stoc"; rel["luni"] = list(tp.index)
    elif kind == "intarziere":
        rel["lag"] = rng.randint(31, 36) if hard else rng.randint(45, 160)
    elif kind == "perioade_lipsa":
        k = rng.randint(2, 6); drop = sorted(rng.sample(range(n), k))
        rel["luni_lipsa"] = drop; rel["fisiere"] = n - k
    elif kind == "metadate_gresite":
        rel["meta"] = rng.choice([{"pop": None, "concept": "flux"}, {"pop": "toți solicitanții", "concept": "stoc"}, {"pop": None, "concept": None}])
    elif kind == "fisiere_duplicate":
        rel["dupl"] = rng.randint(3, 20); rel["fisiere"] = n + rel["dupl"]
    elif kind == "link_nefunctional":
        rel["link"] = rng.choice([404, 500, 503])
    elif kind == "eroare_numerica":
        i = rng.randrange(n); rel["serie"][i] = rel["serie"][i] * (rng.choice([1.08, 1.12, 0.9]) if hard else rng.choice([2.0, 3.0, 0.3, 10.0])) + (0 if hard else 7); rel["eroare_luna"] = i
    elif kind == "rotunjire_legitima":  # negative control: rounding to 5, documented
        rel["serie"] = r5(rel["serie"]); rel["meta"]["rotunjire"] = "la 5"
    elif kind == "suprimare_legitima":  # negative control: values under 5 suppressed by a published rule
        rel["suprimat"] = True; rel["meta"]["confidentialitate"] = "celule < 5 suprimate"
    return rel


DEFECT = {"subpopulatie", "cetatenii_eliminate", "schimbare_temporara_definitie", "stoc_flux_cumul", "intarziere", "perioade_lipsa",
          "metadate_gresite", "fisiere_duplicate", "link_nefunctional", "eroare_numerica"}
NEG = {"curat", "rotunjire_legitima", "suprimare_legitima", "revizie_legitima"}


# ---------------------------------------------------------------- detectori
def ours(rel):
    """The rules of our methodology: returns the set of flagged problems and the component that scores them."""
    f = {}
    ref = rel.get("ref_stoc", tot.values.astype(float))
    stoc_caz = "ref_stoc" in rel
    s = np.asarray(rel["serie"], float)
    keep = [i for i in range(len(s)) if i not in rel.get("luni_lipsa", [])]
    s_, r_ = s[keep], ref[keep]
    # D6: the annual total against the reference, with the rounding tolerance (±2.5 a month) and 5%
    yrs = {}
    for i in keep:
        yrs.setdefault(rel["luni"][i][:4], []).append(i)
    for y, ix in yrs.items():
        nat, rf = s[ix].sum(), ref[ix].sum()
        bound = 2.5 * len(ix)
        if abs(nat - rf) > max(bound, .05 * rf):
            f["D6"] = "diferență anuală peste rotunjire și 5%"
    # monthly D6, with the rounding bound: locates point errors
    bad = [i for i in keep if abs(s[i] - ref[i]) > max(2.5, .05 * ref[i]) and not (rel["suprimat"] and ref[i] < 5)]
    if bad and "D6" not in f and len(bad) >= 1:
        f["D6"] = "lună în afara toleranței"
    # H1 (subpopulation): the series follows one citizenship better than the total
    if len(keep) >= 6 and not stoc_caz:
        err_tot = np.mean(np.abs(s_ - tot.values[keep]))
        err_best = min(np.mean(np.abs(s_ - cit[c].values[keep])) for c in top)
        if err_best < err_tot and rel["meta"].get("pop") == "toți solicitanții":
            f["D5"] = "titlul spune „toți”, dar seria urmează o subpopulație"
    # H2 (stock vs cumulative): labelled a stock, but never falls, although the reference stock falls
    if rel["meta"].get("concept") == "stoc":
        if np.all(np.diff(s_) >= 0) and np.any(np.diff(r_) < 0):
            f["D5"] = "etichetat stoc, dar se comportă ca un cumul"
        elif not rel.get("stoc"):
            f["D5"] = "concept declarat (stoc) diferit de seria publicată (flux)"
    if rel["meta"].get("pop") is None or rel["meta"].get("concept") is None:
        f["D5"] = "metadate lipsă"
    if rel["lag"] > 30:
        f["D3"] = "întârziere peste 30 de zile"
    if rel.get("luni_lipsa"):
        f["D3"] = "perioade lipsă"
    if rel["dupl"]:
        f["calitatea_inventarului"] = "fișiere identice (amprentă SHA-256): semnalate, fără efect pe scor"
    if rel["link"] != 200:
        f["D7"] = f"link HTTP {rel['link']}"
    return f


def ours_no_reference(rel):
    """The same rules, but without an external reference (as outside the EU): only the internal checks remain."""
    f = {k: v for k, v in ours(rel).items() if k in ("D3", "D7", "calitatea_inventarului")}
    m = rel["meta"]
    if m.get("pop") is None or m.get("concept") is None:
        f["D5"] = "metadate lipsă"
    s = np.asarray(rel["serie"], float)
    if m.get("concept") == "stoc" and len(s) > 12 and np.all(np.diff(s) >= 0):
        f["D5"] = "„stoc” care nu scade niciodată: posibil cumul (de confirmat cu producătorul)"
    ls = np.log1p(np.maximum(s, 0)); d = np.diff(ls)
    mad = np.median(np.abs(d - np.median(d))) or 1e-9
    if np.any(np.abs(d - np.median(d)) / (1.4826 * mad) > 6):  # salt intern extrem (z robust > 6)
        f["D6_intern"] = "salt lunar extrem în propria serie"
    return f


def base_availability(rel):
    return {"disponibilitate": "lipsă"} if rel["link"] != 200 else {}


def base_format(rel):
    return {"format": "nu e structurat"} if rel["format"] not in ("csv", "xlsx", "json") else {}


def base_volume(rel):
    return {"volum": "mai puține fișiere decât luni"} if rel["fisiere"] < len(months) else {}


def base_timeliness(rel):
    f = {}
    if rel["lag"] > 30:
        f["actualitate"] = "întârziere"
    if rel.get("luni_lipsa"):
        f["actualitate"] = "lipsă"
    return f


DET = {"metodologia noastră": ours, "metodologia noastră fără referință externă": ours_no_reference, "doar disponibilitate": base_availability, "doar format": base_format, "doar volum": base_volume, "doar actualitate": base_timeliness}

# ---------------------------------------------------------------- cazuri
N_EACH = 30
HARD = {"subpopulatie", "cetatenii_eliminate", "schimbare_temporara_definitie", "stoc_flux_cumul", "intarziere", "eroare_numerica"}
cases = [release(k) for k in sorted(DEFECT | NEG - {"curat"}) for _ in range(N_EACH)] + [release("curat") for _ in range(60)]
hard_cases = [dict(release(k, hard=True), tip=k + " (greu)") for k in sorted(HARD) for _ in range(N_EACH)]
for c in hard_cases:
    DEFECT.add(c["tip"])
cases += hard_cases
res = {"cazuri_grele": len(hard_cases), "nota": "Benchmark cu probleme injectate controlat în seriile Eurostat reale ale României. Cazurile sunt construite: rezultatele descriu metodele, nu România.",
       "cazuri": len(cases), "pe_tip": {k: N_EACH for k in sorted(DEFECT | NEG - {"curat"})} | {"curat": 60}, "detectori": {}}
for name, fn in DET.items():
    per = {}
    tp = fp = fn_ = tn = 0
    for c in cases:
        flag = bool(fn(c)) if c["tip"] != "fisiere_duplicate" or name != "metodologia noastră" else bool(fn(c))
        pos = c["tip"] in DEFECT
        per.setdefault(c["tip"], [0, 0])
        per[c["tip"]][0] += flag; per[c["tip"]][1] += 1
        tp += flag and pos; fp += flag and not pos; fn_ += (not flag) and pos; tn += (not flag) and not pos
    pr = tp / (tp + fp) if tp + fp else 0; rc = tp / (tp + fn_) if tp + fn_ else 0
    res["detectori"][name] = {"precizie": round(pr, 3), "recall": round(rc, 3), "F1": round(2 * pr * rc / (pr + rc), 3) if pr + rc else 0,
                              "rata_alarmelor_false": round(fp / (fp + tn), 3) if fp + tn else 0,
                              "rata_de_detectie_pe_tip": {k: round(v[0] / v[1], 2) for k, v in sorted(per.items())}}

# locating the definition change: PELT on the published / reference ratio
errs = []
for c in [x for x in cases if x["tip"] == "schimbare_temporara_definitie"]:
    ratio = np.asarray(c["serie"], float) / np.maximum(tot.values.astype(float), 1)
    bk = rpt.Pelt(model="l2", min_size=2).fit(ratio.reshape(-1, 1)).predict(pen=0.5)
    first = bk[0] if bk and bk[0] < len(ratio) else None
    if first is not None:
        errs.append(abs(first - c["start_def"]))
res["localizare_schimbare_definitie_PELT"] = {"cazuri": N_EACH, "detectate": len(errs), "eroare_mediana_luni": float(np.median(errs)) if errs else None,
                                              "eroare_max_luni": int(max(errs)) if errs else None, "exact_in_luna": int(sum(e == 0 for e in errs))}
# what only our methodology catches
only = {k: v for k, v in res["detectori"]["metodologia noastră"]["rata_de_detectie_pe_tip"].items()
        if k in DEFECT and all(res["detectori"][b]["rata_de_detectie_pe_tip"].get(k, 0) == 0 for b in DET if not b.startswith("metodologia"))}
res["detectate_doar_de_metodologia_noastra"] = only
os.makedirs(OUT, exist_ok=True)
json.dump(res, open(os.path.join(OUT, "benchmark_injectii.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for k, v in res["detectori"].items():
    print(f"{k:44s} P {v['precizie']:.2f} R {v['recall']:.2f} F1 {v['F1']:.2f} alarme false {v['rata_alarmelor_false']:.2f}")
print("pe tip (noi):", res["detectori"]["metodologia noastră"]["rata_de_detectie_pe_tip"])
print("pe tip (fără referință):", res["detectori"]["metodologia noastră fără referință externă"]["rata_de_detectie_pe_tip"])
print("PELT:", res["localizare_schimbare_definitie_PELT"])
print("doar noi:", only)
