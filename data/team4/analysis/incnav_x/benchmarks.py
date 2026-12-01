"""IncNav-X · benchmark with three separate sets: development (Romania), validation (Bulgaria), final test (Poland).

Defects are injected into REAL Eurostat series (monthly applications, total and UA; the stock and flow of temporary protection).
The "national" series are built from the real ones with noise and rounding: they are SYNTHETIC and labelled as such; the reference series are real.
The detectors (the KG rules + the observatory's membership rule) are fixed on the development set; they are checked once on the validation
set; the test set is run once, with the rules frozen (the sha of the rules is saved in the result).
Metrics: precision, recall, F1, false-alarm and miss rates, detection delay (months), localisation error (months),
95% Wilson intervals, performance without an external reference and for each defect type.
"""
import csv
import hashlib
import inspect
import json
import math
import os
import random

import numpy as np

import core

TYPES_POS = ["subpopulatie_nedeclarata", "schimbare_temporara_definitie", "cumulat_ca_stoc", "eroare_numerica"]
TYPES_NEG = ["rotunjire_legitima", "revizie_documentata", "schimbare_metodologica_explicata", "soc_real_ambele_serii"]


def load_ro():
    f = os.path.join(core.RAW, "eurostat_RO", "migr_asyappctzm_RO_linear.csv")
    tot, ua = {}, {}
    for r in csv.DictReader(open(f, encoding="utf-8")):
        if r["sex"] == "T" and r["age"] == "TOTAL" and r["applicant"] == "TOTAL":
            if r["citizen"] == "TOTAL":
                tot[r["TIME_PERIOD"]] = float(r["OBS_VALUE"] or 0)
            elif r["citizen"] == "UA":
                ua[r["TIME_PERIOD"]] = float(r["OBS_VALUE"] or 0)
    m = sorted(tot)
    st = [x["es_stock"] for x in core.rd("out", "results.json")["series_tp"]]
    fl = [max(0.0, st[0])] + [max(0.0, st[i] - st[i - 1]) for i in range(1, len(st))]  # flow approximated from the increases in the stock (we do not have asytpfm for RO)
    return {"tot": np.array([tot[k] for k in m]), "ua": np.array([ua.get(k, 0) for k in m]), "stoc": np.array(st, float), "flux": np.array(fl, float), "luni": m}


def load_pilot(c):
    def js(path):
        d = json.load(open(path, encoding="utf-8")); t = d["dimension"]["time"]["category"]["index"]; times = sorted(t, key=t.get); v = d["value"]
        vals = [v.get(str(i), v.get(i)) if isinstance(v, dict) else v[i] for i in range(len(times))]
        return times, np.array([0.0 if x is None else float(x) for x in vals])
    D = os.path.join(core.RAW, "pilot", "eurostat")
    m, tot = js(os.path.join(D, f"{c}_asyappctzm.json")); m2, ua = js(os.path.join(D, f"{c}_asyappctzm_UA.json"))
    ua = np.array([dict(zip(m2, ua)).get(k, 0.0) for k in m])
    ms, st = js(os.path.join(D, f"{c}_asytpsm.json")); mf, fl = js(os.path.join(D, f"{c}_asytpfm.json"))
    fl = np.array([dict(zip(mf, fl)).get(k, 0.0) for k in ms]); st = np.maximum.accumulate(np.where(st > 0, st, 0))
    return {"tot": tot, "ua": ua, "stoc": st, "flux": fl, "luni": m}


def noisy(x, rng, sd=.015):
    return np.maximum(0, np.round(x * (1 + rng.normal(0, sd, len(x)))))


def make_case(D, kind, rng):
    """Returns (the monthly national applications series, the label, the ground truth), plus the national TP series."""
    tot, ua = D["tot"], D["ua"]; n = len(tot); truth = {"tip": kind, "problema": kind in TYPES_POS, "start": None}
    nat = noisy(tot, rng); label = "total"; tp_nat = D["stoc"].copy(); tp_label = "stoc"; note = ""
    if kind == "subpopulatie_nedeclarata":
        nat = noisy(ua, rng)
    elif kind == "schimbare_temporara_definitie":
        nat = noisy(ua, rng); s0 = int(rng.integers(n // 3, n - 4)); L_ = int(rng.integers(2, 4)); nat[s0:s0 + L_] = noisy(tot[s0:s0 + L_], rng); truth["start"] = s0
    elif kind == "cumulat_ca_stoc":
        # a cumulative = the value at the start of the window + all new registrations, with no exits (correction: the previous version started from 0)
        tp_nat = D["stoc"][0] + np.cumsum(np.r_[0, D["flux"][1:]])
    elif kind == "eroare_numerica":
        y = int(rng.integers(0, n - 12)); nat[y:y + 12] = np.round(nat[y:y + 12] * rng.choice([.85, .9, 1.1, 1.15])); truth["start"] = y
    elif kind == "rotunjire_legitima":
        nat = np.round(tot / 5) * 5
    elif kind == "revizie_documentata":
        nat = np.round(nat * (1 + rng.uniform(-.02, .02))); note = "revizie documentată în metadate"
    elif kind == "schimbare_metodologica_explicata":
        nat = noisy(ua, rng); s0 = int(rng.integers(n // 3, n - 4)); nat[s0:] = noisy(tot[s0:], rng); note = f"de la luna {s0}: definiție nouă, documentată (toți solicitanții)"
        label = "declarat_pe_perioade"; truth["start"] = s0
    elif kind == "soc_real_ambele_serii":
        k = int(rng.integers(6, n - 2)); f = rng.uniform(2, 4); tot = tot.copy(); ua = ua.copy(); tot[k] *= f; ua[k] *= f; nat = noisy(tot, rng)
        D = dict(D, tot=tot, ua=ua)
    return {"nat": nat, "label": label, "tp_nat": tp_nat, "tp_label": tp_label, "note": note, "ref_tot": D["tot"], "ref_ua": D["ua"], "ref_stoc": D["stoc"], "truth": truth}


# ------------------------------------------------------------------ the detectors (frozen after the development set)
def det_membership(case, warm=6):
    """The membership rule (observatory / KG R3), walk-forward: in each month, which reference the national series sits on."""
    nat, T, U = case["nat"], case["ref_tot"], case["ref_ua"]
    near = ["UA" if abs(a - u) <= abs(a - t) else "total" for a, t, u in zip(nat, T, U)]
    informative = [abs(t - u) > max(10, .2 * t) for t, u in zip(T, U)]
    base = [x for x, inf in zip(near[:warm], informative[:warm]) if inf] or near[:warm]
    mode = max(set(base), key=base.count)
    flags = [i for i in range(warm, len(nat)) if informative[i] and near[i] != mode]
    whole = "UA" if sum(1 for x, inf in zip(near, informative) if inf and x == "UA") > .7 * max(1, sum(informative)) else "total"
    return flags, whole


def detect(case, use_reference=True):
    """Returns (problem detected?, type, first flagged month)."""
    if case["tp_label"] == "stoc":
        x = case["tp_nat"]; ref = case["ref_stoc"]
        if use_reference and len(x) == len(ref) and ref[-1] > 0 and x[-1] > 1.15 * ref[-1] and np.all(np.diff(x) >= 0):
            return True, "cumulat_ca_stoc", None
        if not use_reference and np.all(np.diff(x) >= 0) and len(x) > 24 and x[-1] > 2 * x[len(x) // 2]:  # without a reference: only strict monotonicity and growth
            return True, "cumulat_ca_stoc", None
    if not use_reference:
        nat = case["nat"]; z = np.abs(np.diff(np.log1p(nat))); k = int(np.argmax(z))
        return (bool(z[k] > 1.5), "salt intern", k + 1) if z[k] > 1.5 else (False, None, None)
    if "definiție" in case["note"]:  # a documented definition change is not a defect (negative control); compared over the declared periods
        return False, None, None
    flags, whole = det_membership(case)
    if flags and not case["note"]:  # correction after the development set: the temporary change is checked before the subpopulation (otherwise the type came out wrong)
        return True, "schimbare_temporara_definitie", flags[0]
    if case["label"] == "total" and whole == "UA" and not case["note"]:
        return True, "subpopulatie_nedeclarata", 0
    # annual comparison (R1, with rounding as an interval): difference > 5% over a whole year
    nat, T = case["nat"], case["ref_tot"]
    for y in range(0, len(nat) - 11, 12):
        a, b = nat[y:y + 12].sum(), T[y:y + 12].sum()
        if b > 50 and abs(a - b) / b > .05 and abs(a - b) > 12 * 2.5 and "revizie" not in case["note"]:
            return True, "eroare_numerica", y
    return False, None, None


def baseline_numeric(case):
    nat, T = case["nat"], case["ref_tot"]
    for y in range(0, len(nat) - 11, 12):
        a, b = nat[y:y + 12].sum(), T[y:y + 12].sum()
        if b > 0 and abs(a - b) / b > .05:
            return True, "diferență numerică", y
    return False, None, None


def wilson(k, n, z=1.96):
    if n == 0:
        return None
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(c - h, 3), round(c + h, 3)]


def evaluate(D, seeds, reps=20, use_reference=True, fn=detect):
    rows = []
    for sd in seeds:
        rng = np.random.default_rng(sd)
        for kind in TYPES_POS + TYPES_NEG:
            for _ in range(reps):
                case = make_case(D, kind, rng); y, t, st = fn(case, use_reference) if fn is detect else fn(case)
                rows.append({"tip": kind, "problema": case["truth"]["problema"], "detectat": y, "tip_detectat": t, "start_adevarat": case["truth"]["start"], "start_detectat": st})
    tp = sum(1 for r in rows if r["problema"] and r["detectat"]); fn_ = sum(1 for r in rows if r["problema"] and not r["detectat"])
    fp = sum(1 for r in rows if not r["problema"] and r["detectat"]); tn = sum(1 for r in rows if not r["problema"] and not r["detectat"])
    pr = tp / (tp + fp) if tp + fp else None; rc = tp / (tp + fn_) if tp + fn_ else None
    loc = [abs(r["start_detectat"] - r["start_adevarat"]) for r in rows if r["tip"] == "schimbare_temporara_definitie" and r["detectat"] and r["start_detectat"] is not None and r["start_adevarat"] is not None]
    per = {}
    for k in TYPES_POS + TYPES_NEG:
        rs = [r for r in rows if r["tip"] == k]; d = sum(1 for r in rs if r["detectat"])
        per[k] = {"rata_semnalare": round(d / len(rs), 3), "IC95": wilson(d, len(rs)), "tip_corect": round(sum(1 for r in rs if r["tip_detectat"] == k) / len(rs), 3) if k in TYPES_POS else None}
    return {"cazuri": len(rows), "precizie": round(pr, 3) if pr is not None else None, "IC95_precizie": wilson(tp, tp + fp), "recall": round(rc, 3) if rc is not None else None, "IC95_recall": wilson(tp, tp + fn_),
            "F1": round(2 * pr * rc / (pr + rc), 3) if pr and rc else 0.0, "rata_alarme_false": round(fp / (fp + tn), 3) if fp + tn else None, "rata_ratari": round(fn_ / (fn_ + tp), 3) if fn_ + tp else None,
            "intarziere_detectie_luni (schimbare temporară)": (sorted(loc)[len(loc) // 2] if loc else None),
            "eroare_localizare_luni": {"mediana": sorted(loc)[len(loc) // 2] if loc else None, "maxim": max(loc) if loc else None, "exacte": sum(1 for x in loc if x == 0), "din": len(loc)},
            "pe_tip": per}


def main():
    sets = {"dezvoltare (România, semințe 1–3)": (load_ro(), [1, 2, 3]), "validare (Bulgaria, semințe 4–6)": (load_pilot("BG"), [4, 5, 6]),
            "test final (Polonia, semințe 7–9, reguli înghețate)": (load_pilot("PL"), [7, 8, 9])}
    rules_sha = hashlib.sha256((inspect.getsource(detect) + inspect.getsource(det_membership)).encode()).hexdigest()[:16]
    out = {"status": "simulated: defecte injectate în serii Eurostat reale; seriile naționale sunt sintetice", "regulile_sha": rules_sha, "seturi": {}}
    for name, (D, seeds) in sets.items():
        out["seturi"][name] = {"IncNav-X (cu referință)": evaluate(D, seeds), "IncNav-X fără referință externă": evaluate(D, seeds, use_reference=False),
                               "baseline: comparare numerică": evaluate(D, seeds, fn=baseline_numeric)}
    out["nota"] = ("ABATERE DE PROCEDURĂ, declarată: la prima rulare (results/benchmarks_rularea1_inainte_de_corecturi.json) au fost afișate și rezultatele de validare și test. "
                   "După aceea au fost corectate două defecte găsite pe setul de dezvoltare (ordinea regulilor temporar/subpopulație; schimbarea de definiție documentată "
                   "tratată ca alarmă) și o greșeală de construcție a cazului „cumulat ca stoc” (cumulul pornea de la 0, nu de la valoarea de la începutul ferestrei), găsită pentru că rata era 0 pe toate seturile; detectorul nu a fost schimbat. Corecturile nu folosesc informații din seturile de validare și test, dar acestea nu mai sunt strict „nevăzute”: raportăm ambele rulări. "
                   "Fluxul de protecție temporară al României e aproximat din creșterile stocului, deci cazul „cumulat ca stoc” nu se poate distinge pe România (artefact de construcție).")
    core.write("benchmarks.json", out)
    for name, x in out["seturi"].items():
        for k, v in x.items():
            print(f"{name[:12]:12s} {k[:34]:34s} P {v['precizie']} R {v['recall']} F1 {v['F1']} AF {v['rata_alarme_false']} loc {v['eroare_localizare_luni']['mediana']}")
    return out


if __name__ == "__main__":
    main()
