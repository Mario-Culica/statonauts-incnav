"""IncNav-X · sensitivity analyses for the new modules (those for the v2.2 score, Monte Carlo and Sobol, are in metodologie_v2.py).

  KG: the coherence thresholds (1.5/3 %, 2/5 % baseline, 3/7 %) → alerts and F1 on the development pairs;
  Observatory: the informativeness threshold and the warm-up window of the membership rule → detection, delay, false alarms;
  U: the value of a "partial" code (0.35 / 0.5 / 0.65) → U per country and the stability of the country ranking;
  SII: already in invisibility.json (insensitive to the "partial" value: it depends only on zeros).
"""
import math

import core
import knowledge_graph as kgm
import observatory as ob


def kg_thresholds():
    out = {}
    orig = kgm.classify
    for lo, hi in ((1.5, 3), (2, 5), (3, 7)):
        def cl(a, b, lo=lo, hi=hi):
            k, why = orig(a, b)
            if k in ("coherent", "minor", "contradiction"):
                d = abs(kgm.diff_pct(a, b))
                k = "coherent" if d <= lo else "minor" if d <= hi else "contradiction"
            return k, why
        kgm.classify = cl
        C, gt = kgm.build(); E, al, pairs = kgm.infer(C, gt)
        for p in pairs:
            if p["eticheta_referinta"] == "coherent_or_rounding":
                p["eticheta_referinta"] = "coherent"
        out[f"{lo}% / {hi}%"] = {"alerte": len(al), "F1": kgm.metrics(pairs, "KG")["F1"], "rata_alarme_false": kgm.metrics(pairs, "KG")["rata_alarme_false"]}
        kgm.EXT.clear()
    kgm.classify = orig
    return out


def observatory_params():
    R = core.rd("out", "results.json"); s = R["series_asylum"]; months = [r["month"] for r in s]; truth = {"2026-07", "2026-08"}; out = {}
    for warm in (4, 6, 8):
        for thr in (5, 10, 20):
            fl = []
            base = [("UA" if abs(x["igi_ca"] - x["es_ua"]) <= abs(x["igi_ca"] - x["es_total"]) else "total") for x in s[:warm]]
            mode = max(set(base), key=base.count)
            for t in range(warm, len(s)):
                r = s[t]; near = "UA" if abs(r["igi_ca"] - r["es_ua"]) <= abs(r["igi_ca"] - r["es_total"]) else "total"
                if near != mode and abs(r["es_total"] - r["es_ua"]) > thr:
                    fl.append(months[t])
            tp = [m for m in fl if m in truth]
            out[f"încălzire {warm} luni, prag {thr}"] = {"detectat": bool(tp), "intarziere": (months.index(min(tp)) - months.index("2026-07")) if tp else None, "alarme_false": len([m for m in fl if m not in truth])}
    return out


def partial_value():
    orig = core._tri; out = {}
    for pv in (.35, .5, .65):
        core._tri = lambda v, pv=pv: {"yes": 1.0, "protected": 1.0, "partial": pv, "no": 0.0}.get(v, .5)
        out[str(pv)] = {c: round(core.task_success(core.country(c))["U"], 2) for c in ("RO", "BG", "PL")}
    core._tri = orig
    orders = {k: sorted(v, key=v.get) for k, v in out.items()}
    return {"U_pe_tara": out, "ordinea_tarilor_stabila": len({tuple(x) for x in orders.values()}) == 1, "ordinea": orders}


def main():
    out = {"status": "simulated (variații ale parametrilor pe datele reale)", "KG_praguri": kg_thresholds(), "observator_parametri": observatory_params(), "U_valoarea_partial": partial_value()}
    core.write("sensitivity.json", out)
    print("KG:", out["KG_praguri"]); print("observator:", {k: (v["detectat"], v["alarme_false"]) for k, v in out["observator_parametri"].items()}); print("U:", out["U_valoarea_partial"])
    return out


if __name__ == "__main__":
    main()
