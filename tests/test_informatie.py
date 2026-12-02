"""Tests for the information-loss model (analysis/informatie/informatie.py): properties of the measures on small tables,
then the published results file. Run from the repository root:  python tests/test_informatie.py"""
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "data", "team4", "analysis", "informatie"))
import informatie as I  # noqa: E402

ok = fail = 0


def check(name, cond):
    global ok, fail
    if cond:
        ok += 1
    else:
        fail += 1
        print("FAIL", name)


rng = np.random.default_rng(1)
T = rng.integers(0, 9, (6, 3, 4, 5)).astype(float)
T[0] += 20
check("entropy of a uniform table = log2(cells)", abs(I.H(np.ones(16)) - 4.0) < 1e-12)
check("KL of a table with itself = 0", abs(I.KL(T, T)) < 1e-12)
check("kept: the full table keeps 100%", abs(I.kept(T, T) - 1.0) < 1e-12)
check("kept: knowing nothing keeps 0%", I.kept(T, np.ones_like(T)) < 1e-9)
check("one-way tables keep no more than the two-way table", I.kept(T, I.one_way(T)) <= I.kept(T, I.two_way(T)) + 1e-9)
check("the two-way table keeps no more than the cross table", I.kept(T, I.two_way(T)) <= 1 + 1e-12)
check("one-way rebuild has the same monthly totals", np.allclose(I.one_way(T).sum(axis=(0, 1, 2)), T.sum(axis=(0, 1, 2))))
check("coarser citizenship grouping keeps less", I.kept(T, I.collapse(T, 2)) <= I.kept(T, I.collapse(T, 4)) + 1e-9)
check("rounding to 1 changes nothing", np.array_equal(I.rounded(T, 1), T))
Q, share = I.suppress(T, 5)
check("suppression keeps the monthly totals", np.allclose(Q.sum(axis=(0, 1, 2)), T.sum(axis=(0, 1, 2))))
check("small-cell share is in [0, 1]", 0 <= I.small_share(T) <= 1)
check("Jensen-Shannon is symmetric and bounded", abs(I.JS(T, T + 1) - I.JS(T + 1, T)) < 1e-12 and 0 <= I.JS(T, T + 1) <= 1)

R = json.load(open(os.path.join(ROOT, "data", "team4", "analysis", "informatie", "rezultate_informatie.json"), encoding="utf-8"))
A, B, C = R["A_levels"], R["B_information_loss"], R["C_privacy_utility"]
bits = [l["bits"] for l in A["levels"]]
check("A: information never grows along the chain", all(bits[i] >= bits[i + 1] for i in range(len(bits) - 1)))
check("B: plausible tables hold at least the published cells", B["plausible_tables"]["persons"]["median"] >= B["plausible_tables"]["published_cells_sum"])
check("B: coarser rounding keeps less", B["rounding"][0]["kept_pct"]["median"] >= B["rounding"][1]["kept_pct"]["median"] >= B["rounding"][2]["kept_pct"]["median"])
check("B: higher suppression threshold keeps less", B["suppression"][0]["kept_pct"]["median"] >= B["suppression"][1]["kept_pct"]["median"] >= B["suppression"][2]["kept_pct"]["median"])
check("C: utility and protection in [0, 1]", all(0 <= p["utility"] <= 1 and 0 <= p["protection"] <= 1 for p in C["policies"]))
check("C: no policy dominates a Pareto point", all(not any(q["utility"] >= p["utility"] and q["protection"] >= p["protection"] and (q["utility"] > p["utility"] or q["protection"] > p["protection"]) for q in C["policies"]) for p in C["pareto"]))
check("C: more suppression never lowers protection (cross table, no rounding)", [p["protection"] for p in C["policies"] if p["rounding"] == 1 and p["citizenships"] == "all" and p["structure"] == "cross"] == sorted([p["protection"] for p in C["policies"] if p["rounding"] == 1 and p["citizenships"] == "all" and p["structure"] == "cross"]))
print("%d of %d tests pass" % (ok, ok + fail))
sys.exit(1 if fail else 0)
