"""Statistical analysis – hypotheses about the dissemination of statistics on displaced persons (Romania).

Run (from the project folder, after analysis/pipeline.py):
    analysis/.venv/bin/python analysis/statistica.py
Dependencies: numpy, scipy, statsmodels, matplotlib, PyMuPDF (in analysis/.venv).
Outputs: analysis/statistica/*.csv, *.png, rezultate.json

Hypotheses (H0 = the null hypothesis):
 H1  The IGI open-data file (sheet CA) measures the subpopulation of Ukrainians, not total asylum applications.
 H2  Romania's Eurostat series on temporary protection (TP), defined as a stock, behaves like a cumulative count.
 H3  The move from weekly to monthly series reduced the publication delay.
 H4  The annual totals published by IGI differ from Eurostat beyond the rounding error.
 H5  The IGI files publish small cells (1–4 persons) without protection.
 H6  (Data Use extension) Source attribution in the national strategies fell between SNI 2021–2024 and SNI 2026–2030.
 H7  Which indicator drives the dimension category (global sensitivity).
"""
import csv, glob, html, json, math, os, re, zipfile
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.proportion import proportion_confint

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
OUT = "analysis/statistica"
os.makedirs(OUT, exist_ok=True)
RES = json.load(open("analysis/out/results.json", encoding="utf-8"))
REPORT = {}
RNG = np.random.default_rng(2026)

# stil grafic comun
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e6eaec", "grid.linewidth": .8, "axes.edgecolor": "#8a959b",
                     "axes.titleweight": "bold", "axes.titlesize": 11, "figure.dpi": 150, "savefig.bbox": "tight"})
C1, C2, C3, CR, CG = "#2a78d6", "#eb6834", "#1baf7a", "#d03b3b", "#8a959b"


def save(fig, name):
    fig.savefig(f"{OUT}/{name}")
    plt.close(fig)


def wcsv(name, rows):
    with open(f"{OUT}/{name}", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def wilson(k, n):
    lo, hi = proportion_confint(k, n, alpha=.05, method="wilson")
    return float(lo), float(hi)


# =====================================================================================
# H1 – undocumented subpopulation in the IGI open-data file
# =====================================================================================
S = [r for r in RES["series_asylum"] if r["igi_ca"] is not None]
months = [r["month"] for r in S]
igi = np.array([r["igi_ca"] for r in S], float)
tot = np.array([r["es_total"] for r in S], float)
ua = np.array([r["es_ua"] for r in S], float)
d_tot, d_ua = igi - tot, igi - ua


def lin_ccc(x, y):
    mx, my = x.mean(), y.mean()
    vx, vy = x.var(), y.var()
    cov = ((x - mx) * (y - my)).mean()
    return 2 * cov / (vx + vy + (mx - my) ** 2)


def boot_ccc(x, y, B=10000):
    n = len(x)
    idx = RNG.integers(0, n, (B, n))
    v = np.array([lin_ccc(x[i], y[i]) for i in idx])
    return np.percentile(v, [2.5, 97.5])


# Eurostat rounds to multiples of 5 → the true value lies in [v-2.5, v+2.5] (for v=0: 0..2)
tol = 2.5
match_ua = np.abs(d_ua) <= tol
match_tot = np.abs(d_tot) <= tol
# exact McNemar on discordant pairs
b = int(np.sum(match_ua & ~match_tot))
c = int(np.sum(~match_ua & match_tot))
p_mcnemar = stats.binomtest(b, b + c, .5, alternative="greater").pvalue if b + c else 1.0
w = stats.wilcoxon(np.abs(d_tot), np.abs(d_ua), alternative="greater", zero_method="wilcox")
ccc_ua, ccc_tot = lin_ccc(igi, ua), lin_ccc(igi, tot)
ci_ua, ci_tot = boot_ccc(igi, ua), boot_ccc(igi, tot)
ba = {k: {"bias": float(d.mean()), "loa_low": float(d.mean() - 1.96 * d.std(ddof=1)), "loa_high": float(d.mean() + 1.96 * d.std(ddof=1))}
      for k, d in (("vs_ua", d_ua), ("vs_total", d_tot))}
anomalies = [m for m, a, t in zip(months, match_ua, match_tot) if t and not a]
REPORT["H1"] = {
    "n_luni": len(S), "potriviri_cu_UA": int(match_ua.sum()), "potriviri_cu_total": int(match_tot.sum()),
    "mcnemar_exact_p": p_mcnemar, "mcnemar_b_c": [b, c],
    "wilcoxon_W": float(w.statistic), "wilcoxon_p": float(w.pvalue),
    "MAE_vs_UA": float(np.abs(d_ua).mean()), "MAE_vs_total": float(np.abs(d_tot).mean()),
    "CCC_UA": float(ccc_ua), "CCC_UA_CI95": ci_ua.tolist(), "CCC_total": float(ccc_tot), "CCC_total_CI95": ci_tot.tolist(),
    "bland_altman": ba, "luni_care_urmeaza_totalul": anomalies,
    "subestimare_2025_pct": float((1 - igi[[m.startswith("2025") for m in months]].sum() / tot[[m.startswith("2025") for m in months]].sum()) * 100),
}
wcsv("H1_serie_lunara.csv", [{"luna": m, "igi_CA": int(i), "eurostat_total": int(t), "eurostat_UA": int(u),
                              "dif_vs_total": int(i - t), "dif_vs_UA": int(i - u), "potrivire_UA": bool(a), "potrivire_total": bool(tt)}
                             for m, i, t, u, a, tt in zip(months, igi, tot, ua, match_ua, match_tot)])

fig, ax = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw={"width_ratios": [1.5, 1]})
x = np.arange(len(months))
ax[0].plot(x, tot, color=C1, lw=2, label="Eurostat – total")
ax[0].plot(x, ua, color=C3, lw=2, ls="--", label="Eurostat – UA citizens")
ax[0].plot(x, igi, color=C2, lw=2.4, marker="o", ms=3.5, label="IGI open-data asylum sheet (CA)")
ax[0].set_xticks(x[::3]); ax[0].set_xticklabels([months[i] for i in x[::3]], rotation=0)
ax[0].set_ylabel("asylum applications / month"); ax[0].set_title("H1. What does the CA sheet measure?"); ax[0].legend(frameon=False, loc="upper left")
mean_ua = (igi + ua) / 2
ax[1].scatter(mean_ua, d_ua, color=C3, s=22, label=f"vs UA (bias {ba['vs_ua']['bias']:.1f})", zorder=3)
ax[1].scatter((igi + tot) / 2, d_tot, color=C1, s=22, label=f"vs total (bias {ba['vs_total']['bias']:.1f})", zorder=3)
for k, col in (("vs_ua", C3), ("vs_total", C1)):
    for q in ("loa_low", "loa_high"):
        ax[1].axhline(ba[k][q], color=col, lw=.8, ls=":")
ax[1].axhline(0, color=CG, lw=1)
ax[1].set_xlabel("mean of the two sources"); ax[1].set_ylabel("IGI − Eurostat"); ax[1].set_title("Bland–Altman"); ax[1].legend(frameon=False, fontsize=8)
save(fig, "H1_subpopulatie.png")

# =====================================================================================
# H2 – does the TP “stock” behave like a cumulative count?
# =====================================================================================
def load_eu(path):
    d = defaultdict(dict)
    for r in csv.DictReader(open(path)):
        if r["OBS_VALUE"]:
            d[r["geo"]][r["TIME_PERIOD"]] = float(r["OBS_VALUE"])
    return d


stock = load_eu("eurostat_RO/comparatie_UE/migr_asytpsm_UE_total.csv")
grant = load_eu("eurostat_RO/comparatie_UE/migr_asytpfm_UE_total.csv")
rows = []
for g in sorted(stock):
    if g.startswith("EU"):
        continue
    ps = sorted(stock[g])
    ch = [stock[g][b2] - stock[g][a2] for a2, b2 in zip(ps, ps[1:])]
    neg = sum(c2 < 0 for c2 in ch)
    common = [p for p in ps if p in grant.get(g, {})]
    last = common[-1] if common else None
    cum = sum(v for p, v in grant.get(g, {}).items() if last and p <= last)
    ratio = stock[g][last] / cum if last and cum else float("nan")
    rows.append({"tara": g, "luni": len(ps), "tranzitii": len(ch), "scaderi": neg, "pondere_scaderi": neg / len(ch) if ch else float("nan"),
                 "stoc_ultima_luna": stock[g][last] if last else "", "cumul_acordari": cum, "raport_stoc_cumul": ratio, "ultima_luna": last})
wcsv("H2_tari_stoc_vs_cumul.csv", rows)
others = [r for r in rows if r["tara"] != "RO"]
ro = next(r for r in rows if r["tara"] == "RO")
p_pool = sum(r["scaderi"] for r in others) / sum(r["tranzitii"] for r in others)
p_med = float(np.median([r["pondere_scaderi"] for r in others]))
p_binom_pool = stats.binom.cdf(ro["scaderi"], ro["tranzitii"], p_pool)
p_binom_med = stats.binom.cdf(ro["scaderi"], ro["tranzitii"], p_med)
zero_neg = [r["tara"] for r in rows if r["scaderi"] == 0]
ratios = np.array([r["raport_stoc_cumul"] for r in others if not math.isnan(r["raport_stoc_cumul"])])
# regression ΔStock ~ Grants (RO)
ps = sorted(p for p in stock["RO"] if p in grant["RO"])
dS = np.array([stock["RO"][b2] - stock["RO"][a2] for a2, b2 in zip(ps, ps[1:])])
G = np.array([grant["RO"][b2] for b2 in ps[1:]])
ols = sm.OLS(dS, sm.add_constant(G)).fit()
# the same regression for the other countries (the slope) – comparison
slopes = []
for g in [r["tara"] for r in others]:
    p2 = sorted(p for p in stock[g] if p in grant.get(g, {}))
    if len(p2) < 12:
        continue
    y2 = np.array([stock[g][b2] - stock[g][a2] for a2, b2 in zip(p2, p2[1:])])
    x2 = np.array([grant[g][b2] for b2 in p2[1:]])
    f2 = sm.OLS(y2, sm.add_constant(x2)).fit()
    slopes.append({"tara": g, "panta": f2.params[1], "R2": f2.rsquared})
REPORT["H2"] = {
    "RO_tranzitii": ro["tranzitii"], "RO_scaderi": ro["scaderi"], "p_scadere_pooled_altele": p_pool, "p_scadere_mediana_altele": p_med,
    "P_zero_scaderi_sub_H0_pooled": float(p_binom_pool), "P_zero_scaderi_sub_H0_mediana": float(p_binom_med),
    "tari_fara_nicio_scadere": zero_neg,
    "RO_raport_stoc_cumul": ro["raport_stoc_cumul"], "altele_raport_mediana": float(np.median(ratios)),
    "altele_raport_IQR": np.percentile(ratios, [25, 75]).tolist(),
    "RO_percentila_raport": float(stats.percentileofscore(ratios, ro["raport_stoc_cumul"])),
    "RO_OLS_panta": float(ols.params[1]), "RO_OLS_panta_CI95": ols.conf_int()[1].tolist(), "RO_OLS_intercept": float(ols.params[0]),
    "RO_OLS_intercept_CI95": ols.conf_int()[0].tolist(), "RO_OLS_R2": float(ols.rsquared), "RO_OLS_n": int(ols.nobs),
    "altele_panta_mediana": float(np.median([s2["panta"] for s2 in slopes])), "altele_R2_mediana": float(np.median([s2["R2"] for s2 in slopes])),
}
wcsv("H2_regresie_tari.csv", [{"tara": s2["tara"], "panta": round(s2["panta"], 3), "R2": round(s2["R2"], 3)} for s2 in slopes]
     + [{"tara": "RO", "panta": round(ols.params[1], 3), "R2": round(ols.rsquared, 3)}])

fig, ax = plt.subplots(1, 3, figsize=(13, 4.2))
srt = sorted(rows, key=lambda r: r["pondere_scaderi"])
ax[0].barh([r["tara"] for r in srt], [r["pondere_scaderi"] * 100 for r in srt], color=[C2 if r["tara"] == "RO" else C1 for r in srt], height=.7)
ax[0].set_xlabel("% of months in which the “stock” falls"); ax[0].set_title("H2a. Monthly falls in the TP stock"); ax[0].tick_params(axis="y", labelsize=7)
srt2 = sorted([r for r in rows if not math.isnan(r["raport_stoc_cumul"])], key=lambda r: r["raport_stoc_cumul"])
ax[1].barh([r["tara"] for r in srt2], [r["raport_stoc_cumul"] for r in srt2], color=[C2 if r["tara"] == "RO" else C1 for r in srt2], height=.7)
ax[1].axvline(1, color=CR, lw=1, ls="--"); ax[1].set_xlabel("final stock ÷ Σ monthly grants"); ax[1].set_title("H2b. Stock vs cumulative grants"); ax[1].tick_params(axis="y", labelsize=7)
ax[2].scatter(G, dS, color=C2, s=20, zorder=3)
xx = np.linspace(0, G.max() * 1.05, 10)
ax[2].plot(xx, ols.params[0] + ols.params[1] * xx, color=C2, lw=1.5, label=f"RO: slope {ols.params[1]:.2f}, R² {ols.rsquared:.2f}")
ax[2].plot(xx, xx, color=CG, lw=1, ls=":", label="ΔStock = grants (pure cumulative)")
ax[2].set_xlabel("TP grants in month t"); ax[2].set_ylabel("Δ stock in month t"); ax[2].set_title("H2c. Romania: Δstock vs grants"); ax[2].legend(frameon=False, fontsize=8)
save(fig, "H2_stoc_cumul.png")

# =====================================================================================
# H3 – timeliness: weekly vs monthly regime
# =====================================================================================
rel = list(csv.DictReader(open("analysis/out/igi_opendata_releases.csv", encoding="utf-8")))
wk = np.array([float(r["lag_days"]) for r in rel if r["kind"] == "săptămânal"])
mo = np.array([float(r["lag_days"]) for r in rel if r["kind"] == "lunar"])
mw = stats.mannwhitneyu(wk, mo, alternative="greater")
hl = float(np.median(np.subtract.outer(wk, mo)))  # Hodges–Lehmann
bs = [np.median(np.subtract.outer(RNG.choice(wk, len(wk)), RNG.choice(mo, len(mo)))) for _ in range(3000)]
cliff = (np.sum(np.sign(np.subtract.outer(wk, mo)))) / (len(wk) * len(mo))
k_w, k_m = int((wk <= 30).sum()), int((mo <= 30).sum())
fe = stats.fisher_exact([[k_m, len(mo) - k_m], [k_w, len(wk) - k_w]], alternative="greater")
pub_dates_w = [r["published"] for r in rel if r["kind"] == "săptămânal"]
batch = len(pub_dates_w) / len(set(pub_dates_w))
mo_order = [float(r["lag_days"]) for r in sorted([r for r in rel if r["kind"] == "lunar"], key=lambda r: r["period_end"])]
kt = stats.kendalltau(np.arange(len(mo_order)), mo_order)
ts = stats.theilslopes(mo_order, np.arange(len(mo_order)))
import datetime as _dt
_we = sorted(_dt.date.fromisoformat(r["period_end"]) for r in rel if r["kind"] == "săptămânal")
exp_w = (_we[-1] - _we[0]).days // 7 + 1
got_w = len(set(_we))
_me = sorted(r["period_end"] for r in rel if r["kind"] == "lunar")
exp_m = len(_me)  # the monthly series is continuous Aug 2024 – Oct 2026 (checked in the pipeline)
fe_reg = stats.fisher_exact([[got_w, exp_w - got_w], [exp_m, 0]], alternative="less")
REPORT["H3"] = {"saptamani_asteptate": exp_w, "saptamani_publicate": got_w, "luni_asteptate": exp_m, "luni_publicate": exp_m,
    "acoperire_saptamanal": got_w / exp_w, "acoperire_saptamanal_CI95": wilson(got_w, exp_w), "acoperire_lunar_CI95": wilson(exp_m, exp_m),
    "fisher_regularitate_p": float(fe_reg.pvalue),

    "n_saptamanal": len(wk), "n_lunar": len(mo), "mediana_saptamanal": float(np.median(wk)), "mediana_lunar": float(np.median(mo)),
    "mann_whitney_U": float(mw.statistic), "mann_whitney_p": float(mw.pvalue), "hodges_lehmann_zile": hl,
    "HL_CI95_bootstrap": np.percentile(bs, [2.5, 97.5]).tolist(), "cliffs_delta": float(cliff),
    "pondere_sub30_saptamanal": k_w / len(wk), "pondere_sub30_lunar": k_m / len(mo),
    "CI95_sub30_saptamanal": wilson(k_w, len(wk)), "CI95_sub30_lunar": wilson(k_m, len(mo)),
    "fisher_OR": float(fe.statistic), "fisher_p": float(fe.pvalue),
    "seturi_per_data_publicare_saptamanal": batch, "date_distincte_saptamanal": len(set(pub_dates_w)),
    "kendall_tau_lunar": float(kt.statistic), "kendall_p_lunar": float(kt.pvalue), "theil_sen_zile_per_luna": float(ts.slope),
    "theil_sen_CI95": [float(ts.low_slope), float(ts.high_slope)],
}
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
parts = ax[0].violinplot([wk, mo], showmedians=True, widths=.8)
for pc, col in zip(parts["bodies"], (C1, C2)):
    pc.set_facecolor(col); pc.set_alpha(.35)
ax[0].scatter(np.full(len(wk), 1) + RNG.uniform(-.12, .12, len(wk)), wk, s=10, color=C1, zorder=3)
ax[0].scatter(np.full(len(mo), 2) + RNG.uniform(-.12, .12, len(mo)), mo, s=10, color=C2, zorder=3)
ax[0].axhline(30, color=CG, ls="--", lw=1); ax[0].set_xticks([1, 2]); ax[0].set_xticklabels([f"weekly\n(n={len(wk)})", f"monthly\n(n={len(mo)})"])
ax[0].set_ylabel("days after the end of the reference period"); ax[0].set_title(f"H3. Publication delay (Mann–Whitney p={mw.pvalue:.1e})")
ax[1].plot(range(len(mo_order)), mo_order, "o-", color=C2, ms=4)
ax[1].plot(range(len(mo_order)), ts.intercept + ts.slope * np.arange(len(mo_order)), color=CG, ls="--", label=f"Theil–Sen {ts.slope:+.2f} days/month")
ax[1].set_xlabel("order of the monthly files (Aug 2024 → Oct 2026)"); ax[1].set_ylabel("days"); ax[1].set_title(f"Monthly trend (Kendall τ={kt.statistic:.2f}, p={kt.pvalue:.2f})"); ax[1].legend(frameon=False)
save(fig, "H3_actualitate.png")

# =====================================================================================
# H4 – annual coherence beyond the rounding error
# =====================================================================================
es_year = defaultdict(float)
for r in csv.DictReader(open("eurostat_RO/migr_asyappctzm_RO_linear.csv")):
    if r["citizen"] == "TOTAL" and r["sex"] == "T" and r["age"] == "TOTAL" and r["applicant"] == "TOTAL" and r["OBS_VALUE"]:
        es_year[r["TIME_PERIOD"][:4]] += float(r["OBS_VALUE"])
un_year = defaultdict(float)
for r in csv.DictReader(open("UNHCR/Refugee_Data_Finder/cereri_azil_ROU_pe_origine_accesat_2026-11-24.csv")):
    try:
        un_year[r["year"]] += float(r["applied"])
    except (ValueError, TypeError):
        pass
igi_year = {"2022": (12369, "IGI Analiza 2023"), "2023": (10157, "IGI Analiza 2023"), "2024": (2467, "IGI Evaluare 2024"), "2025": (1199, "IGI Analiza 2025")}
SD_ROUND = math.sqrt(12 * 5 ** 2 / 12)  # 12 valori lunare, eroare U(-2.5, 2.5) → sd = 5
h4 = []
for y, (v, src) in igi_year.items():
    e = es_year[y]; u = un_year.get(y)
    z = (v - e) / SD_ROUND
    h4.append({"an": y, "IGI": v, "sursa_IGI": src, "Eurostat_suma_lunara": int(e), "UNHCR_RDF": int(u) if u else "",
               "dif_IGI_Eurostat": int(v - e), "dif_pct": round((v - e) / e * 100, 2), "z_rotunjire": round(z, 2),
               "p_doua_cozi": float(2 * stats.norm.sf(abs(z))), "limita_max_rotunjire": 30,
               "dif_IGI_UNHCR_pct": round((v - u) / u * 100, 2) if u else ""})
tp_pairs = [("2023-12", 146020, "Analiza 2023"), ("2024-12", 162147, "Evaluare 2024"), ("2025-12", 201890, "Analiza 2025")]
tp_rows = [{"luna": m, "IGI": v, "sursa": s2, "Eurostat_stoc": int(stock["RO"][m]), "dif": int(v - stock["RO"][m]),
            "dif_pct": round((v - stock["RO"][m]) / stock["RO"][m] * 100, 2), "peste_rotunjire": abs(v - stock["RO"][m]) > 2.5} for m, v, s2 in tp_pairs]
wcsv("H4_coerenta_anuala.csv", h4)
wcsv("H4_coerenta_PT.csv", tp_rows)
REPORT["H4"] = {"azil": h4, "PT": tp_rows, "sd_rotunjire_anual": SD_ROUND}
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
yrs = list(igi_year)
xi = np.arange(len(yrs))
ax[0].bar(xi - .27, [igi_year[y][0] for y in yrs], .26, color=C2, label="IGI (reports)")
ax[0].bar(xi, [es_year[y] for y in yrs], .26, color=C1, label="Eurostat (Σ monthly)")
ax[0].bar(xi + .27, [un_year.get(y, 0) for y in yrs], .26, color=C3, label="UNHCR RDF")
ax[0].set_xticks(xi); ax[0].set_xticklabels(yrs); ax[0].set_ylabel("asylum applications / year"); ax[0].set_title("H4. Three sources, one indicator"); ax[0].legend(frameon=False)
ax[1].axhspan(-2, 2, color=C3, alpha=.15, label="±2σ rounding")
ax[1].scatter(xi, [r["z_rotunjire"] for r in h4], color=[CR if abs(r["z_rotunjire"]) > 2 else C3 for r in h4], s=60, zorder=3)
for i2, r in enumerate(h4):
    ax[1].annotate(f"{r['dif_IGI_Eurostat']:+d}", (i2, r["z_rotunjire"]), xytext=(8, 0), textcoords="offset points", va="center")
ax[1].set_xticks(xi); ax[1].set_xticklabels(yrs); ax[1].set_ylabel("z = (IGI − Eurostat) / σ_rounding"); ax[1].set_title("IGI − Eurostat difference, in rounding-error units"); ax[1].legend(frameon=False)
save(fig, "H4_coerenta.png")

# =====================================================================================
# H5 – celule mici
# =====================================================================================
def xlsx_cells(path, idx):
    z = zipfile.ZipFile(path)
    ss = [html.unescape(re.sub("<[^>]+>", "", x)) for x in re.findall(r"<si>(.*?)</si>", z.read("xl/sharedStrings.xml").decode(), re.S)]
    try:
        x = z.read(f"xl/worksheets/sheet{idx}.xml").decode()
    except KeyError:
        return []
    c = {}
    for ref, a, v in re.findall(r'<c r="([A-Z]+\d+)"([^>]*)>(?:<f>.*?</f>)?<v>([^<]*)</v>', x):
        c[ref] = ss[int(v)] if 't="s"' in a else v
    vals = []
    for ref, v in c.items():
        col, row = re.match(r"([A-Z]+)(\d+)", ref).groups()
        if col in ("A", "C") and v not in ("Grand Total", "Sex", "Interval varsta", "Varsta", "") and not v.startswith("Luna"):
            other = c.get(("B" if col == "A" else "D") + row)
            try:
                vals.append(int(float(other)))
            except (TypeError, ValueError):
                pass
    return vals


cells = {"PT": [], "CA": []}
for r in rel:
    if r["kind"] == "lunar" and r["file"]:
        f = "IGI/5_data_gov_ro_XLSX/" + r["file"]
        cells["PT"] += xlsx_cells(f, 1)
        cells["CA"] += xlsx_cells(f, 2)
h5 = {}
for k, v in cells.items():
    v = np.array(v); nz = v[v > 0]
    small = int(((nz >= 1) & (nz <= 4)).sum())
    h5[k] = {"celule": int(len(v)), "nenule": int(len(nz)), "mici_1_4": small, "pondere_mici_din_nenule": small / len(nz) if len(nz) else 0,
             "CI95": wilson(small, len(nz)) if len(nz) else [0, 0], "zero": int((v == 0).sum())}
ft = stats.fisher_exact([[h5["CA"]["mici_1_4"], h5["CA"]["nenule"] - h5["CA"]["mici_1_4"]], [h5["PT"]["mici_1_4"], h5["PT"]["nenule"] - h5["PT"]["mici_1_4"]]])
all_nz = h5["CA"]["nenule"] + h5["PT"]["nenule"]; all_small = h5["CA"]["mici_1_4"] + h5["PT"]["mici_1_4"]
REPORT["H5"] = {"pe_foi": h5, "total_nenule": all_nz, "total_mici": all_small, "pondere_totala": all_small / all_nz,
                "CI95_total": wilson(all_small, all_nz), "binom_p_vs_0": float(stats.binomtest(all_small, all_nz, 0.0001, alternative="greater").pvalue),
                "fisher_CA_vs_PT_OR": float(ft.statistic), "fisher_CA_vs_PT_p": float(ft.pvalue)}
fig, ax = plt.subplots(figsize=(7, 3.2))
labs = ["CA sheet (asylum)", "PT sheet (temporary protection)"]
pr = [h5["CA"]["pondere_mici_din_nenule"] * 100, h5["PT"]["pondere_mici_din_nenule"] * 100]
err = [[pr[0] - h5["CA"]["CI95"][0] * 100, pr[1] - h5["PT"]["CI95"][0] * 100], [h5["CA"]["CI95"][1] * 100 - pr[0], h5["PT"]["CI95"][1] * 100 - pr[1]]]
ax.barh(labs, pr, xerr=err, color=[C2, C1], height=.5, capsize=4)
ax.set_xlabel("% of non-zero cells with 1–4 persons (95% Wilson CI)"); ax.set_title("H5. Small cells published without protection")
save(fig, "H5_celule_mici.png")

# =====================================================================================
# H6 – (Data Use) source attribution in the national strategies
# =====================================================================================
import fitz  # noqa: E402


def stat_sentences(path, key):
    if not os.path.exists(path):
        # Open-data package only: rebuild the counts from analysis/out/results.json (same v2 rules, same PDF);
        # the sentence texts are only needed for the coding sample, which is kept in H6_esantion_dubla_codare.csv.
        du = RES["data_use"][key]
        print(f"  [no PDF] {path}: H6 counts taken from analysis/out/results.json")
        return [("", True)] * du["attributed"] + [("", False)] * (du["stat_sentences"] - du["attributed"])
    t = " ".join(" ".join(p.get_text() for p in fitz.open(path)).split())
    from data_use_rules import split_sentences, is_stat, is_attributed  # v2 rules (v1 withdrawn after second coding)
    return [(s, is_attributed(s)) for s in split_sentences(t) if is_stat(s)]


docs = {"SNI 2021–2024": "DATA_USE/Strategii_nationale/SNI_2021-2024_Anexa1_Strategia_accesat_2026-11-24.pdf",
        "SNI 2026–2030": "DATA_USE/Strategii_nationale/SNI_2026-2030_Anexa_1.pdf"}
H6S = {k: stat_sentences(v, k) for k, v in docs.items()}
a1 = sum(x for _, x in H6S["SNI 2021–2024"]); n1 = len(H6S["SNI 2021–2024"])
a2 = sum(x for _, x in H6S["SNI 2026–2030"]); n2 = len(H6S["SNI 2026–2030"])
fe6 = stats.fisher_exact([[a1, n1 - a1], [a2, n2 - a2]], alternative="greater")
rd = a1 / n1 - a2 / n2
# Newcombe CI (method 10) for the difference of proportions
l1, u1 = wilson(a1, n1); l2, u2 = wilson(a2, n2)
p1, p2 = a1 / n1, a2 / n2
rd_lo = rd - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2)
rd_hi = rd + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)
REPORT["H6"] = {"SNI_2021_atribuite": a1, "SNI_2021_n": n1, "SNI_2026_atribuite": a2, "SNI_2026_n": n2,
                "p_2021": p1, "p_2026": p2, "CI_2021": [l1, u1], "CI_2026": [l2, u2], "diferenta": rd, "diferenta_CI95_Newcombe": [rd_lo, rd_hi],
                "fisher_OR": float(fe6.statistic), "fisher_p": float(fe6.pvalue)}
# sample for human double coding (validation – Cohen's kappa)
sample = []
for k, lst in H6S.items():
    idx = RNG.choice(len(lst), size=min(25, len(lst)), replace=False)
    for i in sorted(idx):
        sample.append({"document": k, "id": f"{k[:8]}-{i}", "propozitie": lst[i][0][:400], "clasificare_automata_atribuita": int(lst[i][1]),
                       "codor1_statistica_FDP(0/1)": "", "codor1_sursa_publica(0/1)": "", "codor2_statistica_FDP(0/1)": "", "codor2_sursa_publica(0/1)": ""})
if not os.path.exists(os.path.join(OUT, "H6_esantion_dubla_codare.csv")):  # keep the coded sample (drawn with v1 rules)
    wcsv("H6_esantion_dubla_codare.csv", sample)
fig, ax = plt.subplots(figsize=(7, 3))
ax.barh(list(docs), [p1 * 100, p2 * 100], xerr=[[(p1 - l1) * 100, (p2 - l2) * 100], [(u1 - p1) * 100, (u2 - p2) * 100]], color=[C1, C2], height=.5, capsize=4)
for i2, (a, n) in enumerate([(a1, n1), (a2, n2)]):
    ax.annotate(f"{a}/{n}", (0, i2), xytext=(4, 0), textcoords="offset points", va="center", color="white", fontweight="bold")
ax.set_xlabel("% of statistical claims with a named source (95% CI)"); ax.set_title(f"H6. Source attribution (Fisher p={fe6.pvalue:.1e})")
save(fig, "H6_data_use.png")

# =====================================================================================
# H7 – global sensitivity: which weight drives the category?
# =====================================================================================
ind = RES["indicators"]; base = np.array([i["score"] for i in ind])
N = 20000
W = RNG.dirichlet(np.ones(len(ind)), N)
score = (W * base).sum(axis=1)
src = []
for j, i in enumerate(ind):
    r_ = stats.spearmanr(W[:, j], score).statistic
    src.append({"indicator": i["code"], "scor": i["score"], "spearman_pondere_vs_scor_dimensiune": round(float(r_), 3)})
p_high = float((score >= 50).mean())
REPORT["H7"] = {"P_categorie_high_sau_peste": p_high, "corelatii": src, "scor_p05_p95": np.percentile(score, [5, 95]).tolist()}
wcsv("H7_sensibilitate.csv", src)
fig, ax = plt.subplots(figsize=(7, 3.4))
srt3 = sorted(src, key=lambda r: r["spearman_pondere_vs_scor_dimensiune"])
ax.barh([r["indicator"] for r in srt3], [r["spearman_pondere_vs_scor_dimensiune"] for r in srt3],
        color=[C1 if r["spearman_pondere_vs_scor_dimensiune"] > 0 else C2 for r in srt3], height=.6)
ax.axvline(0, color=CG); ax.set_xlabel("Spearman ρ: indicator weight vs dimension score")
ax.set_title("H7. What pushes the score up or down")
save(fig, "H7_sensibilitate.png")

# =====================================================================================
# Correction for multiple testing (Holm) – the primary confirmatory tests
# =====================================================================================
primary = [("H1 McNemar exact (UA vs total)", REPORT["H1"]["mcnemar_exact_p"]),
           ("H1 Wilcoxon |dif|", REPORT["H1"]["wilcoxon_p"]),
           ("H2a binomial zero scăderi (pooled)", REPORT["H2"]["P_zero_scaderi_sub_H0_pooled"]),
           ("H3 Mann–Whitney întârziere", REPORT["H3"]["mann_whitney_p"]),
           ("H3 Fisher regularitate (lunar vs săptămânal)", REPORT["H3"]["fisher_regularitate_p"]),
           ("H4 z rotunjire 2024", next(r["p_doua_cozi"] for r in h4 if r["an"] == "2024")),
           ("H5 binomial celule mici > 0", REPORT["H5"]["binom_p_vs_0"]),
           ("H6 Fisher atribuire", REPORT["H6"]["fisher_p"])]
rej, padj, _, _ = multipletests([p for _, p in primary], alpha=.05, method="holm")
REPORT["holm"] = [{"test": t, "p": p, "p_holm": float(pa), "respins_H0_la_0.05": bool(r)} for (t, p), pa, r in zip(primary, padj, rej)]
wcsv("teste_primare_holm.csv", REPORT["holm"])

json.dump(REPORT, open(f"{OUT}/rezultate.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=float)
for k, v in REPORT.items():
    if k != "holm":
        print(k, json.dumps(v, ensure_ascii=False, default=float)[:900])
print("\nHolm:")
for r in REPORT["holm"]:
    print(f"  {r['test']:<38} p={r['p']:.2e}  p_holm={r['p_holm']:.2e}  {'RESPINS' if r['respins_H0_la_0.05'] else 'nu'}")
