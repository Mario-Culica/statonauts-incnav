"""Romania two years earlier: the coding sheet as of 24 Nov 2024 (window Nov 2022 - Oct 2024).

Same codebook (v2.2), same scorer, same conventions as the adjudicated sheet of today (snapshot 24 Nov 2026,
window Nov 2024 - Oct 2026). Only items with dated evidence for the earlier window are changed; every change
is listed in CHANGES with its source. Items that cannot be dated for the earlier window keep today's code.

Two variants:
  main          dated evidence used where we have it (S2 lag and regularity from the upload date of the IGI 2023 analysis)
  like_for_like items coded "unknown" today stay "unknown" in the past too (S2 lag and regularity)

Sources (all in this folder): ckan_igi_2026-12-09.json (data.gov.ro upload dates), ../../out/igi_opendata_releases.csv
(per-file periods and lags, archived 24 Nov 2026), wp_*.json (IGI WordPress API: post and PDF dates),
eurostat_*.json; press releases and the two IGI analyses are listed with URL, date and SHA-256 in SURSE_trecut.csv
(kept in the private snapshot, like the other third-party files).
Run from data/team4/analysis/v2:  python trecut/build_past_sheet.py
"""
import csv, json, os, statistics, subprocess, sys
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
V2 = os.path.dirname(HERE)
SRC = os.path.join(V2, "coding_sheet_v2_RO_BG_PL_human_adjudicated.csv")
REL = os.path.join(V2, "..", "out", "igi_opendata_releases.csv")
REF, W0, W1, D0 = pd.Timestamp("2024-11-24"), "2022-11", "2024-10", pd.Timestamp("2023-11-01")


from weekly_calendar import calendar, month_stats   # noqa: E402  (same folder)

CAL = calendar()
# the rule must reproduce today's adjudicated codes before it is applied to the past
_, reg_now, lag_now, _, _ = month_stats(CAL, pd.Timestamp("2026-11-24"), "2024-11", "2026-10", pd.Timestamp("2025-11-01"))
assert (reg_now, lag_now) == (1.0, 14.0), (reg_now, lag_now)
MONTHS, reg, lag, nm, nt = month_stats(CAL, REF, W0, W1, D0)
MISSING = ", ".join(pd.Period(m).strftime("%b %Y") for m in MONTHS[~MONTHS.released].month)


# press releases with asylum applications, Nov 2022 - Oct 2024 (IGI WordPress API, dates of posting)
S1_PR = [  # (posted, period, kind, value)
    ("2023-01-17", "2022", "annual", 12368), ("2023-04-10", "2023 Q1", "cumulative", None),
    ("2023-07-13", "2023 H1", "cumulative", None), ("2023-10-09", "2023 Jan-Sep", "cumulative", None),
    ("2024-01-26", "2023", "annual", 10157), ("2024-03-13", "2024-02", "monthly", 267),
    ("2024-05-13", "2024-04", "monthly", 225), ("2024-08-08", "2024 H1", "cumulative", 1312)]
END = {"2023": "2023-12-31", "2024-02": "2024-02-29", "2024-04": "2024-04-30", "2024 H1": "2024-06-30"}
lags_pr = [(pd.Timestamp(p) - pd.Timestamp(END[k])).days for p, k, _, _ in S1_PR if pd.Timestamp(p) >= D0 and k in END]
pr_lag = statistics.median(lags_pr)                      # 26, 13, 13, 39 -> 19.5
pr_reg = sum(1 for _, _, kind, _ in S1_PR if kind == "monthly") / 24   # cumulative totals are not monthly periods

A23 = ("2024-06-21", 173)  # Analiza IGI 2023: posted 21 Jun 2024 (WordPress media date = PDF creation date), 173 days after 2023

CHANGES = {
    ("statistic", "S1"): dict(lag_days=lag, regularity_share=round(reg, 4),
        evidence=f"data.gov.ro, weekly PT/CA files (CC-BY-4.0): a month counts when every day of it is covered by files uploaded by 24 Nov 2024; "
                 f"{nm} of {nt} months (missing: {MISSING}); lag of a month = upload of its last file minus month end, median {lag:g} days "
                 f"over Nov 2023-Oct 2024; same sheets and breakdowns as today"),
    ("full_release", "S1"): dict(lag_days=pr_lag, regularity_share=round(pr_reg, 4),
        evidence="IGI press releases: 2022 total 12,368 (17.01.2023), 2023 total 10,157 (26.01.2024), February 2024: 267 (13.03.2024), "
                 "April 2024: 225 (13.05.2024), H1 2024: 1,312 (08.08.2024); quarterly cumulatives in 2023; top citizenships named, coded 'no' as in today's adjudicated sheet; "
                 "monthly periods 2 of 24; median lag 19.5 days (26, 13, 13, 39) over Nov 2023-Oct 2024"),
    ("statistic", "S2"): dict(lag_days=A23[1], regularity_share=0.125,
        evidence="Analiza IGI 2023 (PDF posted 21.06.2024): 933 positive first-instance decisions (491 refugee, 442 subsidiary), by type only; "
                 "1 of 8 expected quarters; lag 173 days. The 2022 analysis (13.06.2023) gives no decisions"),
    ("statistic", "S4"): dict(status="produced_not_published", published="0", coverage_share="", structured="", open_licence="",
        periodicity="annual", lag_days="", regularity_share="", sex="", age="", citizenship="", location="", disability="",
        evidence="no stock of international-protection beneficiaries found for Nov 2022-Oct 2024: IGI posts searched (4 queries) and both annual analyses",
        notes="Today's figure (4,634, press release 17.07.2026) is the first one found"),
    ("statistic", "S5"): dict(lag_days=lag, regularity_share=round(reg, 4),
        evidence="data.gov.ro, PT sheet of the weekly files: permits issued, not the stock (as today)"),
    ("full_release", "S5"): dict(lag_days=A23[1], regularity_share=round(2 / 24, 4),
        evidence="stock only in the IGI annual analyses: 101,077 (end 2022, posted 13.06.2023) and 146,020 (end 2023, posted 21.06.2024); "
                 "2 of 24 months; lag 173 days for the one in Nov 2023-Oct 2024"),
}
D6 = [  # item, national (IGI), reference (Eurostat), note
    ("S1 2022", 12368, 12355, "IGI 17.01.2023; Eurostat migr_asyappctza TOTAL applicants"),
    ("S1 2023", 10157, 10095, "IGI 26.01.2024 (10,102 in the release of 01.01.2024, also within 2%); Eurostat TOTAL"),
    ("S2 2022", 1013, 1025, "Analiza IGI 2023 table: 467 refugee + 546 subsidiary for 2022; Eurostat migr_asydcfsta POS"),
    ("S2 2023", 933, 965, "Analiza IGI 2023: 933; Eurostat POS"),
    ("S5 2022", 101077, 100955, "Analiza IGI 2022, Ukraine section: residence permits issued in 2022 (monthly series 1,991 ... 11,350), "
                                "a cumulative count, not the end-year stock; not_comparable as S5 2025 today (C10). "
                                "Variant s5_2022_checked compares it with Eurostat migr_asytpsm Dec 2022 (+0.1%), as today's S5 2024 slot is compared"),
    ("S5 2023", 146020, 145850, "Analiza IGI 2023 (146,020 TP beneficiaries); Eurostat migr_asytpsm Dec 2023"),
]
VARIANTS = ("main", "like_for_like", "s5_2022_checked")
LABEL = {"S1": "Asylum applications (flow)", "S2": "First-instance decisions", "S5": "Temporary protection"}


def build(variant):
    rows = [r for r in csv.DictReader(open(SRC, encoding="utf-8")) if r["country"] == "RO"]
    fields = list(rows[0].keys())
    out = []
    for r in rows:
        if r["record_type"] == "d6_slot":
            continue
        r = dict(r)
        ch = CHANGES.get((r["record_type"], r["item"]))
        if ch:
            r.update({k: ("" if v is None else str(v)) for k, v in ch.items()})
            if variant == "like_for_like" and (r["record_type"], r["item"]) == ("statistic", "S2"):
                r["lag_days"], r["regularity_share"] = "", ""   # unknown today, unknown here
        out.append(r)
    for item, nat, ref, note in D6:
        d = {k: "" for k in fields}
        st = "not_comparable" if (item == "S5 2022" and variant != "s5_2022_checked") else "checked"
        d.update(record_type="d6_slot", country="RO", item=item, label=LABEL[item[:2]], status=st,
                 national_value=str(nat) if st == "checked" else "", reference_value=str(ref) if st == "checked" else "", notes=note)
        out.append(d)
    if not any(r["record_type"] == "statistic" and r["item"] == "S4" for r in out):
        raise SystemExit("S4 row missing")
    path = os.path.join(HERE, f"coding_sheet_v2_RO_2024-11_{variant}.csv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(out)
    return path


if __name__ == "__main__":
    print(f"rule check today: regularity {reg_now:.3f}, lag {lag_now:g} (matches the adjudicated sheet)")
    print(f"past window: {nm}/{nt} months, median lag {lag:g}; press releases: lag {pr_lag}, regularity {pr_reg:.3f}")
    for v in VARIANTS:
        print("wrote", os.path.relpath(build(v), V2))


def compare():
    """Score today's adjudicated sheet and both past variants with the same scorer; write comparatie_2024_2026.json."""
    sys.path.insert(0, V2)
    import score_coding_sheet_v2 as sc
    def sc_rows(path):
        rc = [r for r in csv.DictReader(open(path, encoding="utf-8-sig")) if r["country"] == "RO"]
        res = sc.score_country(rc)
        res["bounds_for_unknowns"] = [sc.score_country(rc, 0)["score"], sc.score_country(rc, 1)["score"]]
        return res
    now = sc_rows(SRC)
    out = {"note": "Romania scored with the same codebook v2.2 and scorer for two reference dates: 24 Nov 2024 (window Nov 2022-Oct 2024) "
                   "and 24 Nov 2026 (window Nov 2024-Oct 2026). Past codes are AI-assisted from dated public sources and not yet checked "
                   "by a person; items without dated evidence keep today's code.",
           "today_2026_11": now, "changes": {f"{k[0]} {k[1]}": v.get("evidence", "") for k, v in CHANGES.items()}}
    for v in VARIANTS:
        p = sc_rows(os.path.join(HERE, f"coding_sheet_v2_RO_2024-11_{v}.csv"))
        out[f"past_2024_11_{v}"] = p
        out[f"delta_{v}"] = {"score": round(now["score"] - p["score"], 1),
                             **{k: round(now["components"][k] - p["components"][k], 1) for k in now["components"]}}
    json.dump(out, open(os.path.join(HERE, "comparatie_2024_2026.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("past (main)", out["past_2024_11_main"]["score"], "| today", now["score"], "| delta", out["delta_main"])


compare()
