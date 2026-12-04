"""Elicited indicator weights: what the score becomes when the weights come from users instead of the team.

Input:  validare/adnotari/ponderi_<code>.json, written by validare/ponderi.html (each respondent shares 100 points
        among I1, I2 and I3). Trial runs and unfinished answers are left out. Team members are kept apart: the main
        result uses people outside the team only; the team is reported as a sensitivity check.
Output: analysis/v2/ponderi_elicitate.json and a short printed summary.

What is computed (standard library only, seed 2026):
- per indicator: mean and median weight, with a bootstrap 95% interval for the mean (5,000 resamples);
- agreement between respondents on the ranking of the indicators: Kendall's W with the tie correction;
- the score of Romania, Bulgaria and Poland under the mean elicited weights, the range of scores across respondents
  and the share of respondents whose weights put each country at 50 or above;
- a Dirichlet distribution fitted to the weights by the method of moments, and P(score >= 50) when only the weights
  vary (codes, thresholds and partial values fixed), compared with the Dirichlet(1) the method uses today.

Nothing here fills in answers: with no files the script says so and writes no results. Below 5 respondents outside
the team, the output is marked as a pilot that should not be reported as a result.
"""
import glob
import json
import os
import random
import statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
ANS = os.environ.get("PONDERI_DIR", os.path.join(ROOT, "validare", "adnotari"))
OUT = os.environ.get("PONDERI_OUT", os.path.join(HERE, "ponderi_elicitate.json"))
KEYS = ["I1", "I2", "I3"]
SEED, B, DRAWS, MIN_N = 2026, 5000, 20000, 5


def load():
    ext, team, skipped = [], [], 0
    for p in sorted(glob.glob(os.path.join(ANS, "ponderi_*.json"))):
        d = json.load(open(p, encoding="utf-8"))
        pts = d.get("puncte")
        if d.get("test") or not d.get("consimtamant") or not pts or any(pts.get(k) is None for k in KEYS) or sum(pts[k] for k in KEYS) != 100:
            skipped += 1
            continue
        r = {"cod": d.get("cod"), "profil": d.get("profil") or "not stated", "w": [pts[k] / 100 for k in KEYS], "incredere": d.get("incredere")}
        (team if d.get("echipa") == "da" else ext).append(r)
    return ext, team, skipped


def ranks(w):
    # higher weight = rank 1; ties get the average rank
    order = sorted(range(3), key=lambda i: -w[i])
    r, i = [0.0] * 3, 0
    while i < 3:
        j = i
        while j + 1 < 3 and w[order[j + 1]] == w[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def kendall_w(ws):
    m, n = len(ws), 3
    if m < 2:
        return None
    R = [ranks(w) for w in ws]
    tot = [sum(r[i] for r in R) for i in range(n)]
    mean = sum(tot) / n
    S = sum((t - mean) ** 2 for t in tot)
    T = 0.0
    for r in R:  # tie correction
        for v in set(r):
            t = r.count(v)
            if t > 1:
                T += t ** 3 - t
    den = m ** 2 * (n ** 3 - n) - m * T
    return round(12 * S / den, 3) if den > 0 else None


def score(I, w):
    return sum(I[k] * w[i] for i, k in enumerate(KEYS))


def dirichlet_mom(ws):
    m = [st.mean(w[i] for w in ws) for i in range(3)]
    v = [st.pvariance([w[i] for w in ws]) for i in range(3)]
    est = [m[i] * (1 - m[i]) / v[i] - 1 for i in range(3) if v[i] > 0 and 0 < m[i] < 1]
    if not est:
        return None
    a0 = max(st.mean(est), 0.5)
    return [round(a0 * x, 3) for x in m]


def p_high(I, alpha, rng):
    hit = 0
    for _ in range(DRAWS):
        g = [rng.gammavariate(a, 1) for a in alpha]
        s = sum(g)
        hit += score(I, [x / s for x in g]) >= 50
    return round(hit / DRAWS, 3)


def summarise(rs, countries, rng):
    ws = [r["w"] for r in rs]
    res = {"n": len(rs), "profiles": {}, "weights": {}}
    for r in rs:
        res["profiles"][r["profil"]] = res["profiles"].get(r["profil"], 0) + 1
    for i, k in enumerate(KEYS):
        xs = [w[i] for w in ws]
        boot = sorted(st.mean(rng.choice(xs) for _ in xs) for _ in range(B)) if len(xs) > 1 else None
        res["weights"][k] = {"mean": round(st.mean(xs), 3), "median": round(st.median(xs), 3),
                             "ci95_mean": [round(boot[int(.025 * B)], 3), round(boot[int(.975 * B) - 1], 3)] if boot else None}
    res["kendall_w"] = kendall_w(ws)
    mw = [res["weights"][k]["mean"] for k in KEYS]
    s = sum(mw)
    mw = [x / s for x in mw]
    alpha = dirichlet_mom(ws) if len(ws) > 1 else None
    res["dirichlet_alpha_fitted"] = dict(zip(KEYS, alpha)) if alpha else None
    res["countries"] = {}
    for c, I in countries.items():
        per = [score(I, w) for w in ws]
        res["countries"][c] = {
            "score_equal_weights": round(score(I, [1 / 3] * 3), 1),
            "score_mean_elicited_weights": round(score(I, mw), 1),
            "score_range_across_respondents": [round(min(per), 1), round(max(per), 1)],
            "share_of_respondents_with_score_ge_50": round(sum(x >= 50 for x in per) / len(per), 3),
            "p_ge_50_weights_only_dirichlet1": p_high(I, [1, 1, 1], rng),
            "p_ge_50_weights_only_elicited": p_high(I, alpha, rng) if alpha else None,
        }
    return res


def main():
    res_v2 = json.load(open(os.path.join(HERE, "rezultate_v2.json"), encoding="utf-8"))
    countries = {c: res_v2["tari"][c]["indicatori"] for c in res_v2["tari"]}
    ext, team, skipped = load()
    if not ext and not team:
        print(f"No completed answers in {ANS} (left out: {skipped}). Nothing to compute; no results written.")
        return
    rng = random.Random(SEED)
    out = {
        "source": "validare/ponderi.html answers; script analysis/v2/ponderi_elicitate.py",
        "status": "result" if len(ext) >= MIN_N else f"pilot: fewer than {MIN_N} respondents outside the team, do not report as a result",
        "left_out": skipped,
        "note": "P(score >= 50) here varies the weights only, with the codes fixed; the full Monte Carlo in rezultate_v2.json also varies thresholds, tolerances, partial and unknown codes.",
        "outside_team": summarise(ext, countries, rng) if ext else None,
        "team_sensitivity": summarise(team, countries, rng) if team else None,
    }
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    main_ = out["outside_team"] or out["team_sensitivity"]
    print(f"{out['status']} · outside the team {len(ext)}, team {len(team)}, left out {skipped}")
    print("mean weights:", {k: v["mean"] for k, v in main_["weights"].items()}, "· Kendall's W:", main_["kendall_w"])
    for c, v in main_["countries"].items():
        print(f"{c}: equal {v['score_equal_weights']} · elicited {v['score_mean_elicited_weights']} · range {v['score_range_across_respondents']}")
    print("written:", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
