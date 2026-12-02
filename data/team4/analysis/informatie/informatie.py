"""Statonauts · information loss in dissemination (A, B, C).

A conceptual model with empirical inputs: how much of the information that is produced about asylum applicants in Romania
reaches the public, and what each publishing choice costs in information and in protection. Measured in bits.

Inputs (Eurostat migr_asyappctzm, first-time applicants, Romania, monthly since 2022-01, downloaded 5 Dec 2026):
  input/migr_asyappctzm_RO_citizen_sex_age.json   citizenship x sex x age x month
  input/migr_asyappctzm_RO_citizen_totals.json    citizenship x month (sex and age summed)
  ../v2/coduri_v2.json                             what Romania publishes nationally for S1
The data are sent by IGI under Regulation (EC) 862/2007: independent evidence that the full table is produced.
Eurostat rounds every published value to a multiple of 5. In the cross table that sends every cell of 1 or 2 people to 0.

Plausible tables (simulated). Because the published cells are rounded, the people behind them are not known exactly.
Each Monte Carlo draw rebuilds a plausible unrounded 2025 table that agrees with what is published: a cell published as n > 0
holds n-2 .. n+2 people; the people missing from a citizenship's monthly total are placed in that citizenship's cells published
as 0 (at most 2 each), in proportion to the overall sex x age profile. Every result is the median of the draws with a 90% interval.

Measures
  information of a table    H = Shannon entropy of the distribution of people over cells (bits per person)
  loss of a publishing form KL(true || what a reader can rebuild from it), the reader using the published totals and spreading
                            any unknown evenly (maximum entropy); kept = 1 - KL / KL(true || uniform), so 0% means no better
                            than knowing nothing and 100% means the full table
  protection                share of people who are not in a published non-zero cell below 5
  delay                     mutual information between this month's total and the total L months earlier (Gaussian, log counts)

A  levels for S1 (asylum applications): produced -> published nationally -> findable -> reusable; and the cost of misreading.
B  rounding, grouping citizenships, suppressing small cells, one-way tables instead of the cross table, delay.
C  privacy-utility frontier: 72 publishing policies; the Pareto-optimal ones and the best utility at each protection floor.
   Justified protection is counted as protection, never as a gap.

Run from data/team4:  python analysis/informatie/informatie.py  ->  analysis/informatie/rezultate_informatie.json
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "input", "migr_asyappctzm_RO_citizen_sex_age.json")
SRC_TOT = os.path.join(HERE, "input", "migr_asyappctzm_RO_citizen_totals.json")
CODES = os.path.join(HERE, "..", "v2", "coduri_v2.json")
OUT = os.path.join(HERE, "rezultate_informatie.json")
SEED = 20261205
DRAWS = 200
AGGREGATES = {"TOTAL", "EU27_2020", "EXT_EU27_2020"}
YEAR = "2025"
SMALL = 5


# ---------- reading ----------
def jsonstat(path):
    d = json.load(open(path, encoding="utf-8"))
    ids, size = d["id"], d["size"]
    arr = np.zeros(size)
    flat = arr.reshape(-1)
    for k, v in d["value"].items():
        flat[int(k)] = float(v or 0)
    names = {k: [c for c, _ in sorted(d["dimension"][k]["category"]["index"].items(), key=lambda x: x[1])] for k in ids}
    keep = [i for i, k in enumerate(ids) if size[i] > 1 or k in ("citizen", "time")]
    arr = arr.reshape([size[i] for i in range(len(ids))])
    arr = arr.squeeze(axis=tuple(i for i in range(len(ids)) if i not in keep and size[i] == 1))
    return arr, names, d.get("updated")


def load():
    X, names, updated = jsonstat(SRC)            # citizen, sex, age, time
    R, nt, _ = jsonstat(SRC_TOT)                  # citizen, time
    assert nt["citizen"] == names["citizen"] and nt["time"] == names["time"]
    keep = [i for i, c in enumerate(names["citizen"]) if c not in AGGREGATES]
    return X[keep], R[keep], {**names, "citizen": [names["citizen"][i] for i in keep]}, updated


# ---------- information measures ----------
def H(a):
    a = np.asarray(a, float).ravel()
    t = a.sum()
    if t <= 0:
        return 0.0
    p = a[a > 0] / t
    return float(-(p * np.log2(p)).sum())


def KL(P, Q):
    P, Q = np.asarray(P, float).ravel(), np.asarray(Q, float).ravel()
    m = P > 0
    p = P[m] / P.sum()
    q = np.maximum(Q[m] / Q.sum(), 1e-15)
    return float((p * np.log2(p / q)).sum())


def JS(P, Q):
    P, Q = np.asarray(P, float).ravel(), np.asarray(Q, float).ravel()
    p, q = P / P.sum(), Q / Q.sum()
    m = (p + q) / 2
    f = lambda a: float((a[a > 0] * np.log2(a[a > 0] / m[a > 0])).sum())
    return 0.5 * f(p) + 0.5 * f(q)


def kept(P, Q):
    """Share of the information kept by a reader's rebuild Q of the true table P (0 = knows nothing, 1 = full table)."""
    k0 = np.log2(P.size) - H(P)  # KL(P || uniform)
    return max(0.0, 1.0 - KL(P, Q) / k0) if k0 > 0 else 1.0


def with_totals(Q, P):
    """A reader also knows the published monthly totals: whatever the cells miss is spread over the cells shown as 0."""
    Q = Q.astype(float).copy()
    tot, shown = P.sum(axis=(0, 1, 2)), Q.sum(axis=(0, 1, 2))
    for t in range(P.shape[3]):
        miss = tot[t] - shown[t]
        z = Q[..., t] == 0
        if miss > 0 and z.any():
            Q[..., t][z] = miss / z.sum()
    return Q


def rounded(X, base):
    return X.copy() if base <= 1 else np.where(X - np.floor(X / base) * base >= base / 2, np.floor(X / base) * base + base, np.floor(X / base) * base)


def one_way(X):
    nt = X.sum(axis=(0, 1, 2))
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.nan_to_num(X.sum(axis=(1, 2))[:, None, None, :] * X.sum(axis=(0, 2))[None, :, None, :] * X.sum(axis=(0, 1))[None, None, :, :] / (nt ** 2))


def two_way(X):
    nt = X.sum(axis=(0, 1, 2))
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.nan_to_num(X.sum(axis=(1, 2))[:, None, None, :] * X.sum(axis=0)[None, :, :, :] / nt)


def total_only(X):
    return np.broadcast_to(X.sum(axis=(0, 1, 2)) / (X.shape[0] * X.shape[1] * X.shape[2]), X.shape).copy()


def collapse(X, top):
    if not top:
        return X.copy()
    order = np.argsort(-X.sum(axis=(1, 2, 3)))
    Q = X.copy()
    hid = order[top:]
    Q[hid] = X[hid].sum(axis=0) / max(1, len(hid))
    return Q


def suppress(X, k):
    if k <= 0:
        return X.copy(), 0.0
    m = (X > 0) & (X < k)
    lost = np.where(m, X, 0)
    Q = np.where(m, 0.0, X)
    lt, ct = lost.sum(axis=(0, 1, 2)), m.sum(axis=(0, 1, 2))
    fill = np.divide(lt, ct, out=np.zeros_like(lt), where=ct > 0)
    return np.where(m, fill[None, None, None, :], Q), float(lost.sum() / max(1.0, X.sum()))


def small_share(c, threshold=SMALL):
    c = np.asarray(c, float).ravel()
    t = c.sum()
    return float(c[(c > 0) & (c < threshold)].sum() / t) if t else 0.0


# ---------- plausible unrounded tables ----------
def plausible(Xr, Rr, rng):
    """One draw of a plausible unrounded table consistent with the published cells and citizenship totals."""
    T = np.where(Xr > 0, np.maximum(1, Xr + rng.integers(-2, 3, Xr.shape)), 0).astype(float)
    prof = Xr.sum(axis=(0, 3)) + 1e-9
    prof = prof / prof.sum()
    C, S, A, M = Xr.shape
    for c in range(C):
        for t in range(M):
            miss = int(round(Rr[c, t] - T[c, :, :, t].sum()))
            if miss <= 0:
                continue
            z = np.argwhere(Xr[c, :, :, t] == 0)
            if not len(z):
                continue
            w = prof[z[:, 0], z[:, 1]]
            w = w / w.sum()
            for _ in range(miss):
                i = rng.choice(len(z), p=w)
                s, a = z[i]
                if T[c, s, a, t] < 2:
                    T[c, s, a, t] += 1
    return T


def summ(vals):
    v = np.sort(np.asarray(vals, float))
    n = len(v)
    return {"median": round(float(np.median(v)), 4), "MC90": [round(float(v[int(0.05 * n)]), 4), round(float(v[int(0.95 * n) - 1]), 4)]}


# ---------- B and C over the draws ----------
POLICIES = [(b, k, top, st) for b in (1, 5, 10) for k in (0, 3, 5, 10) for top in (0, 20, 10) for st in ("cross", "one-way")]


def evaluate(T):
    """All measures for one plausible table."""
    r = {"H": H(T), "persons": float(T.sum()), "small_share": small_share(T)}
    r["round"] = {b: kept(T, with_totals(rounded(T, b), T)) for b in (5, 10, 25)}
    r["round_zero"] = {b: float(T[rounded(T, b) == 0].sum() / T.sum()) for b in (5, 10, 25)}
    r["cit"] = {k: kept(T, collapse(T, k)) for k in (20, 10, 5, 1)}
    sup = {}
    for k in (3, 5, 10):
        Q, share = suppress(T, k)
        sup[k] = (kept(T, Q), share)
    r["sup"] = sup
    r["struct"] = {"two-way": kept(T, two_way(T)), "one-way": kept(T, one_way(T)), "total": kept(T, total_only(T))}
    r["tc"] = H(T.sum(axis=(1, 2, 3))) + H(T.sum(axis=(0, 2, 3))) + H(T.sum(axis=(0, 1, 3))) + H(T.sum(axis=(0, 1, 2))) - r["H"]
    r["mi_cit_sexage"] = H(T.sum(axis=(1, 2, 3))) + H(T.sum(axis=(0, 3))) - H(T.sum(axis=3))
    pol = []
    for b, k, top, st in POLICIES:
        G = collapse(T, top)
        if st == "cross":
            # published: the cross table with small cells suppressed (marked) and the rest rounded; the reader spreads the
            # suppressed and rounded-away people of each month over the marked and zero cells (published monthly totals)
            mask = (G > 0) & (G < k) if k else np.zeros(G.shape, bool)
            pub = rounded(np.where(mask, 0.0, G), b)
            rebuild, _ = suppress(G, k)
            view = with_totals(np.where(mask, rebuild, pub), T)
            risk = small_share(pub)
        else:
            # published: three one-way tables by month, each with its own small cells suppressed and rounded
            tabs = [G.sum(axis=(1, 2)), G.sum(axis=(0, 2)), G.sum(axis=(0, 1))]
            pubs = [rounded(np.where((t > 0) & (t < k), 0.0, t) if k else t, b) for t in tabs]
            risk = sum(small_share(p) for p in pubs) / 3
            nt = np.maximum(T.sum(axis=(0, 1, 2)), 1e-9)
            c_, s_, a_ = [p / np.maximum(p.sum(axis=0, keepdims=True), 1e-9) * nt for p in pubs]
            view = c_[:, None, None, :] * (s_[None, :, None, :] / nt) * (a_[None, None, :, :] / nt)
            view = with_totals(view, T)
        pol.append((kept(T, view), 1 - risk))
    r["pol"] = pol
    return r


def part_bc(Xr, Rr, series):
    rng = np.random.default_rng(SEED)
    runs = [evaluate(plausible(Xr, Rr, rng)) for _ in range(DRAWS)]
    pct = lambda vals: {k: (round(100 * v, 2) if not isinstance(v, list) else [round(100 * x, 2) for x in v]) for k, v in summ(vals).items()}
    B = {"plausible_tables": {"draws": DRAWS, "persons": summ([r["persons"] for r in runs]), "published_cells_sum": float(Xr.sum()), "published_total": float(Rr.sum()),
                              "rule": "cell published as n > 0 holds n-2..n+2 people; people missing from each citizenship's monthly total go to its cells published as 0 (at most 2 each)"},
         "H_full_bits": summ([r["H"] for r in runs]),
         "people_in_cells_of_1_to_4_pct": pct([r["small_share"] for r in runs]),
         "rounding": [{"base": b, "kept_pct": pct([r["round"][b] for r in runs]), "people_in_cells_rounded_to_0_pct": pct([r["round_zero"][b] for r in runs])} for b in (5, 10, 25)],
         "citizenship_detail": [{"top": k, "kept_pct": pct([r["cit"][k] for r in runs])} for k in (20, 10, 5, 1)],
         "suppression": [{"threshold": k, "kept_pct": pct([r["sup"][k][0] for r in runs]), "people_in_suppressed_cells_pct": pct([r["sup"][k][1] for r in runs])} for k in (3, 5, 10)],
         "structure": [{"structure": "cross table (citizenship x sex x age x month)", "kept_pct": {"median": 100.0, "MC90": [100.0, 100.0]}},
                       {"structure": "citizenship x month + sex x age x month", "kept_pct": pct([r["struct"]["two-way"] for r in runs])},
                       {"structure": "one-way tables by month (citizenship, sex, age)", "kept_pct": pct([r["struct"]["one-way"] for r in runs])},
                       {"structure": "monthly total only", "kept_pct": pct([r["struct"]["total"] for r in runs])}],
         "total_correlation_bits": summ([r["tc"] for r in runs]),
         "mutual_information_citizenship_sexage_bits": summ([r["mi_cit_sexage"] for r in runs])}
    xs = np.log(np.asarray(series, float) + 1)
    mu, var = xs.mean(), xs.var()
    delay = []
    for L in (1, 2, 3, 6, 12):
        cov = float(((xs[L:] - mu) * (xs[:-L] - mu)).mean())
        rho = max(-0.9999, min(0.9999, cov / var if var else 0.0))
        delay.append({"lag_months": L, "rho": round(rho, 3), "MI_bits": round(float(-0.5 * np.log2(1 - rho * rho)), 4)})
    for d in delay:
        d["kept_vs_1_month_pct"] = round(100 * d["MI_bits"] / delay[0]["MI_bits"], 1)
    B["delay"] = {"series": "monthly total of first-time applicants, %s to %s" % (len(series), "months"), "lags": delay}
    # C: the frontier on the median over draws
    pts = []
    for j, (b, k, top, st) in enumerate(POLICIES):
        U = [r["pol"][j][0] for r in runs]
        P = [r["pol"][j][1] for r in runs]
        pts.append({"rounding": b, "suppress_below": k, "citizenships": top or "all", "structure": st,
                    "utility": round(float(np.median(U)), 4), "utility_MC90": summ(U)["MC90"], "protection": round(float(np.median(P)), 4), "protection_MC90": summ(P)["MC90"]})
    front = [p for p in pts if not any(q["utility"] >= p["utility"] and q["protection"] >= p["protection"] and (q["utility"] > p["utility"] or q["protection"] > p["protection"]) for q in pts)]
    seen, pareto = set(), []
    for p in sorted(front, key=lambda p: (p["protection"], -p["utility"])):
        if (p["utility"], p["protection"]) not in seen:
            seen.add((p["utility"], p["protection"]))
            pareto.append(p)
    pick = lambda **kw: next(p for p in pts if all(p[x] == v for x, v in kw.items()))
    best = []
    for tau in (0.5, 0.7, 0.9, 0.95, 1.0):
        ok = [p for p in pts if p["protection"] >= tau]
        if ok:
            best.append({"protection_at_least": tau, **max(ok, key=lambda p: p["utility"])})
    C = {"policies": pts, "pareto": pareto, "best_at_protection": best,
         "reference_points": {"full detail, no rounding, no suppression (as in the IGI files, which publish cells of 1 to 4 people)": pick(rounding=1, suppress_below=0, citizenships="all", structure="cross"),
                              "Eurostat practice (rounding to 5)": pick(rounding=5, suppress_below=0, citizenships="all", structure="cross"),
                              "suppress cells below 5, keep the cross table": pick(rounding=1, suppress_below=5, citizenships="all", structure="cross")},
         "problem": "maximise utility U(policy) and protection P(policy); for each floor tau: max U subject to P >= tau",
         "limits": "primary suppression only: in a real release, secondary suppression is also needed so that a hidden cell cannot be recovered from the totals; protection is measured as the share of people outside small published cells, not as a full disclosure-risk model",
         "note": "utility = share of the information a reader can rebuild (with the published monthly totals); protection = share of people not in a published non-zero cell below 5; medians and 90%% intervals over %d plausible tables" % DRAWS}
    return B, C, runs


# ---------- A: levels of the dissemination chain (S1) ----------
def part_a(Xr, Rr, names, runs_H):
    codes = json.load(open(CODES, encoding="utf-8"))["tari"]["RO"]
    s1, find = codes["statistici"]["S1"], codes["find"]
    iu = names["citizen"].index("UA")
    p_ua = float(Rr[iu].sum() / Rr.sum())
    H0 = float(np.median(runs_H))
    h_cit = H(Rr.sum(axis=1))
    minors = [i for i, a in enumerate(names["age"]) if a in ("Y_LT14", "Y14-17")]
    adults = [i for i, a in enumerate(names["age"]) if a in ("Y18-34", "Y35-64", "Y_GE65")]
    unk = [i for i, a in enumerate(names["age"]) if a == "UNK"]
    coarse = lambda A: np.stack([A[:, minors].sum(axis=1), A[:, adults].sum(axis=1), A[:, unk].sum(axis=1)], axis=1)
    sheet = coarse(Xr[iu])
    L1 = min(H0, p_ua * (h_cit + H(sheet)))
    vals = {"yes": 1.0, "partial": 0.5, "no": 0.0}
    p_find = sum(vals.get(v, 0) for v in find.values()) / len(find)
    p_reuse = (1.0 if s1.get("f") else 0.0) * (1.0 if s1.get("lic") else 0.5)
    L2, L3 = L1 * p_find, L1 * p_find * p_reuse
    levels = [{"level": "L0 produced", "bits": round(H0, 3), "basis": "Eurostat migr_asyappctzm, sent by IGI under Reg. 862/2007: independent evidence that the full table is produced"},
              {"level": "L1 published nationally", "bits": round(L1, 3), "basis": "data.gov.ro CA sheet: %.1f%% of 2025 applicants (Ukrainians), by sex and partly by age, monthly; the press releases give totals only" % (100 * p_ua)},
              {"level": "L2 findable", "bits": round(L2, 3), "basis": "x %.2f: findability elements of D7 (link from the producer, portal, calendar, stable site, stable portal)" % p_find},
              {"level": "L3 machine-readable and reusable", "bits": round(L3, 3), "basis": "x %.2f: structured format and open licence" % p_reuse}]
    misread = JS(coarse(Xr.sum(axis=0)), sheet)
    return {"statistic": "S1 asylum applications, %s" % YEAR, "levels": levels,
            "kept_pct": {l["level"]: round(100 * l["bits"] / H0, 1) for l in levels},
            "misreading": {"JS_bits_sex_age_month": round(misread, 4), "undercount_if_read_as_total_pct": round(100 * (1 - p_ua), 1),
                           "note": "the sheet does not say it covers Ukrainian applicants only (D5: population 'no'); read as the total, it misses %.1f%% of applicants and gives a different sex, age and month profile (Jensen-Shannon divergence, 0 = same, 1 = disjoint)" % (100 * (1 - p_ua))},
            "definition": "information per applicant = H(citizenship, sex, age, month), median over the plausible tables; L1 = p(UA) x [H(citizenship) + H(sex, age class, month | UA)]; L2 = L1 x p(find); L3 = L2 x p(reuse). Information counts as produced only where independent evidence shows it exists.",
            "produced_not_published": [{"statistic": "S3 pending applications", "evidence": "Eurostat migr_asypenctzm"},
                                       {"statistic": "S4 beneficiaries of international protection (stock)", "evidence": "Eurostat migr_resvalid"}]}


def main():
    X, R, names, updated = load()
    ty = [i for i, t in enumerate(names["time"]) if t.startswith(YEAR)]
    Xr, Rr = X[..., ty], R[:, ty]
    series = R.sum(axis=0).tolist()
    B, C, runs = part_bc(Xr, Rr, series)
    A = part_a(Xr, Rr, names, [r["H"] for r in runs])
    out = {"status": "conceptual model on empirical inputs; the unrounded tables are simulated (plausible, consistent with the published figures); not an official estimate",
           "source": {"files": ["analysis/informatie/input/migr_asyappctzm_RO_citizen_sex_age.json", "analysis/informatie/input/migr_asyappctzm_RO_citizen_totals.json"],
                      "eurostat_updated": updated, "reference_year": YEAR, "months": [names["time"][0], names["time"][-1]], "citizenships": len(names["citizen"]),
                      "published_cross_table_sum": float(Xr.sum()), "published_total": float(Rr.sum())},
           "A_levels": A, "B_information_loss": B, "C_privacy_utility": C}
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("published cross-table sum %d vs total %d" % (Xr.sum(), Rr.sum()))
    print("A kept:", A["kept_pct"])
    print("B one-way kept:", B["structure"][2]["kept_pct"], "| rounding 5 kept:", B["rounding"][0]["kept_pct"])
    print("C Pareto:", len(C["pareto"]), "of", len(C["policies"]))


if __name__ == "__main__":
    main()
