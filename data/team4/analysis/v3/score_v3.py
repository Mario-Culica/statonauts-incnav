"""IncNav Data Dissemination, methodology v3: "Can someone find out?"

The score is built from 12 questions a user asks about forcibly displaced and stateless persons
(questions.csv). For each question and channel, five checks are coded 0 / 0.5 / 1 (coding_v3.csv):

  A  Answered   an official source gives the number asked, with the breakdown asked
                (0.5: only for a subpopulation, another concept, or part of the breakdown)
  F  Findable   the source is linked from the producer's statistics page or listed on the national
                open-data portal (0.5: one of the two, or reachable only through a report or press release)
  O  Open       structured format (CSV, XLSX, JSON, API) and an open licence (0.5: one of the two)
  T  Timely     the latest period that could be expected at the snapshot is available, and releases are
                regular (ODIN majority rule) (0.5: one period behind, or available but irregular)
  D  Documented the population and concept are stated correctly, and the figure agrees with the reference
                source within 2% or the difference is explained (0.5: one of the two, or a 2-5% gap)

Question score q = A x mean(F, O, T, D): a release can only earn credit for how it is published in
proportion to how much of the question it answers (ODIN: an unpublished statistic scores 0 on every element).
Channel score = 100 x mean(q) over the 12 questions. No weights.

Run from the repository root:  python data/team4/analysis/v3/score_v3.py
Writes data/team4/analysis/v3/results_v3.json
"""
import csv
import json
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKS = ["A", "F", "O", "T", "D"]
SEED, B = 2026, 10000


def load():
    qs = list(csv.DictReader(open(os.path.join(HERE, "questions.csv"), encoding="utf-8")))
    rows = list(csv.DictReader(open(os.path.join(HERE, "coding_v3.csv"), encoding="utf-8")))
    for r in rows:
        for c in CHECKS:
            r[c] = float(r[c])
    return qs, rows


def q_score(r, partial=0.5, rule="gate"):
    v = {c: (partial if r[c] == 0.5 else r[c]) for c in CHECKS}
    if rule == "gate":
        return v["A"] * (v["F"] + v["O"] + v["T"] + v["D"]) / 4
    if rule == "mean":
        return sum(v.values()) / 5
    raise ValueError(rule)


def channel(rows, **kw):
    return 100 * sum(q_score(r, **kw) for r in rows) / len(rows)


def pct(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, max(0, int(round(p / 100 * (len(xs) - 1)))))]


def main():
    qs, rows = load()
    qids = [q["qid"] for q in qs]
    out = {"version": "v3 draft (question-based), provisional codes", "snapshot": "2026-11-24",
           "questions": qs, "countries": {}}
    rng = random.Random(SEED)
    for country in sorted({r["country"] for r in rows}):
        res = {}
        by_ch = {}
        for ch in ("national", "international"):
            rs = {r["qid"]: r for r in rows if r["country"] == country and r["channel"] == ch}
            if len(rs) != len(qids):
                continue
            rs = [rs[q] for q in qids]
            by_ch[ch] = rs
            qsc = [q_score(r) for r in rs]
            res[ch] = {
                "score": round(channel(rs), 1),
                "per_question": {r["qid"]: round(100 * s, 1) for r, s in zip(rs, qsc)},
                "answered_in_full": sum(1 for r in rs if all(r[c] == 1 for c in CHECKS)),
                "answered_at_least_partly": sum(1 for r in rs if r["A"] > 0),
                "check_profile": {c: round(100 * sum(r[c] for r in rs) / len(rs), 1) for c in CHECKS},
                "sensitivity": {
                    "partial = 0.25": round(channel(rs, partial=0.25), 1),
                    "partial = 0.75": round(channel(rs, partial=0.75), 1),
                    "no gate (mean of 5 checks)": round(channel(rs, rule="mean"), 1),
                },
            }
            # leave one check out (gate kept for A)
            loo = {}
            for c in ["F", "O", "T", "D"]:
                keep = [k for k in ["F", "O", "T", "D"] if k != c]
                loo["without " + c] = round(100 * sum(r["A"] * sum(r[k] for k in keep) / 3 for r in rs) / len(rs), 1)
            res[ch]["sensitivity"].update(loo)
            # bootstrap over questions: how much the score depends on which questions were chosen
            boots = [100 * sum(qsc[i] for i in idx) / len(idx)
                     for idx in ([rng.randrange(len(qsc)) for _ in qsc] for _ in range(B))]
            res[ch]["bootstrap_90"] = [round(pct(boots, 5), 1), round(pct(boots, 95), 1)]
        if len(by_ch) == 2:
            n = [q_score(r) for r in by_ch["national"]]
            i = [q_score(r) for r in by_ch["international"]]
            gaps = []
            for _ in range(B):
                idx = [rng.randrange(len(n)) for _ in n]
                gaps.append(100 * sum(i[k] - n[k] for k in idx) / len(idx))
            res["channel_gap"] = {"points": round(res["international"]["score"] - res["national"]["score"], 1),
                                  "bootstrap_90": [round(pct(gaps, 5), 1), round(pct(gaps, 95), 1)]}
        out["countries"][country] = res
    json.dump(out, open(os.path.join(HERE, "results_v3.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for c, res in out["countries"].items():
        for ch in ("national", "international"):
            if ch in res:
                x = res[ch]
                print(f"{c} {ch:13s} {x['score']:5.1f}  90% {x['bootstrap_90']}  full {x['answered_in_full']}/12  "
                      f"partly {x['answered_at_least_partly']}/12  profile {x['check_profile']}")
        if "channel_gap" in res:
            print(f"{c} gap {res['channel_gap']}")


if __name__ == "__main__":
    main()
