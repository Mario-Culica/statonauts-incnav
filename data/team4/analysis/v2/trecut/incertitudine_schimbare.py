"""Is the change from Nov 2024 to Nov 2026 larger than the method's own uncertainty?  Paired Monte Carlo.

Each of 20,000 scenarios draws the same methodological choices as the main Monte Carlo of methodology v2.2
(metodologie_v2.py, mc_once): lag thresholds shifted by U(-5, 5) days, D6 thresholds by U(-1, 1) (2 + b/2, 5 + b),
'partial' worth U(0.25, 0.75), indicator weights Dirichlet(1, 1, 1), and every unknown cell drawn U(0, 1).
The scenario is applied to both dates at once, and an unknown cell present at both dates gets the same draw at
both (paired), so the distribution is that of the change itself, not of two independent scores.
Seed 20261209. Writes incertitudine_schimbare.json.
"""
import copy, csv, json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
V2 = os.path.dirname(HERE)
sys.path.insert(0, V2)
import score_coding_sheet_v2 as sc  # noqa: E402

SHEETS = {"past": os.path.join(HERE, "coding_sheet_v2_RO_2024-11_main.csv"),
          "today": os.path.join(V2, "coding_sheet_v2_RO_BG_PL_human_adjudicated.csv")}
ROWS = {k: [r for r in csv.DictReader(open(p, encoding="utf-8-sig")) if r["country"] == "RO"] for k, p in SHEETS.items()}
NUMF = ["structured", "open_licence"]
TRIF = sc.DIMS
rng = random.Random(20261209)
U = {}            # draws of this scenario, keyed by (record_type, item, field): shared by both dates


def u(key):
    if key not in U:
        U[key] = rng.random()
    return U[key]


def fill(rows):
    """Replace every unknown cell by this scenario's draw for that cell."""
    out = []
    for r in rows:
        r = dict(r); k = (r["record_type"], r["item"])
        if r["record_type"] in ("statistic", "full_release") and r.get("published", "1") != "0":
            if (r["coverage_share"] or "").strip() == "unknown":
                r["coverage_share"] = str(u(k + ("coverage",)))
            for f in NUMF:
                if r[f].strip() in ("", "unknown"):
                    r[f] = str(u(k + (f,)))
            for f in TRIF:
                if (r[f] or "").strip() in ("", "unknown"):
                    r[f] = "u:%r" % u(k + (f,))
            if r["lag_days"].strip() == "" and (r["regularity_share"] or "").strip() not in ("0", "0.0"):
                r["_tim"] = u(k + ("timeliness",))
            elif (r["regularity_share"] or "").strip() == "":
                r["regularity_share"] = str(u(k + ("regularity",)))
        if r["record_type"] in ("metadata", "findability") and r["code"].strip() in ("", "unknown"):
            r["code"] = "u:%r" % u(k + ("code",))
        out.append(r)
    return out


def scenario():
    U.clear()
    a, b, part = rng.uniform(-5, 5), rng.uniform(-1, 1), rng.uniform(.25, .75)
    g = [rng.gammavariate(1, 1) for _ in range(3)]
    w = [x / sum(g) for x in g]
    sc.lag_score = lambda d, D: 1 if d <= D + a else 2 / 3 if d <= 2 * D + a else 1 / 3 if d <= 3 * D + a else 0
    base_tim, base_tri = ORIG["timeliness"], ORIG["tri"]
    sc.timeliness = lambda r, unk: r["_tim"] if "_tim" in r else base_tim(r, unk)
    sc.tri = lambda v, unk: float(v[2:]) if (v or "").startswith("u:") else (part if (v or "").strip() == "partial" else base_tri(v, unk))
    res = {}
    for k, rows in ROWS.items():
        r = sc.score_country(fill(rows))
        D = dict(r["components"])
        pts = 0.0
        for s in (x for x in rows if x["record_type"] == "d6_slot"):
            if s["status"].strip() == "checked":
                d = abs((float(s["national_value"]) - float(s["reference_value"])) / float(s["reference_value"]) * 100)
                pts += 1 if d <= 2 + b / 2 else .5 if d <= 5 + b else 0
        D["D6"] = 100 * pts / 6
        I = [(D["D1"] + D["D7"]) / 2, (D["D2"] + D["D5"] + D["D6"]) / 3, (D["D3"] + D["D4"]) / 2]
        res[k] = dict(D, score=sum(wi * x for wi, x in zip(w, I)))
    return res


ORIG = {"timeliness": sc.timeliness, "tri": sc.tri, "lag_score": sc.lag_score}
N = 20000
sims = [scenario() for _ in range(N)]
sc.timeliness, sc.tri, sc.lag_score = ORIG["timeliness"], ORIG["tri"], ORIG["lag_score"]


def q(xs, p):
    xs = sorted(xs); return round(xs[int(p * (len(xs) - 1))], 1)


out = {"method": __doc__.strip().split("\n\n")[1].replace("\n", " "), "n": N, "seed": 20261209}
for key in ["score", "D1", "D2", "D3", "D4", "D5", "D6", "D7"]:
    d = [s["today"][key] - s["past"][key] for s in sims]
    out[key] = {"past_90": [q([s["past"][key] for s in sims], .05), q([s["past"][key] for s in sims], .95)],
                "today_90": [q([s["today"][key] for s in sims], .05), q([s["today"][key] for s in sims], .95)],
                "change_median": q(d, .5), "change_90": [q(d, .05), q(d, .95)],
                "share_up": round(sum(x > 0 for x in d) / N, 3), "share_down": round(sum(x < 0 for x in d) / N, 3)}
    print(f"{key:5s} change median {out[key]['change_median']:+6.1f}  90% [{out[key]['change_90'][0]:+.1f}, {out[key]['change_90'][1]:+.1f}]"
          f"  up {out[key]['share_up']:.0%} down {out[key]['share_down']:.0%}")
json.dump(out, open(os.path.join(HERE, "incertitudine_schimbare.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
