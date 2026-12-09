"""Builds and executes notebooks/IncNav_Dissemination_Romania.ipynb — the main analysis notebook.

Run:  analysis/.venv/bin/python analysis/build_notebook.py      (after bash run_all.sh has produced the outputs)
"""
import os
import nbformat as nbf
from nbclient import NotebookClient

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cells = []
md = lambda s: cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))
code = lambda s: cells.append(nbf.v4.new_code_cell(s.strip("\n")))

# =================================================================================================
md(r"""
# IncNav · Data Dissemination — Romania pilot
### UNHCR Datathon 2026 · Team 4

**Question.** Can users find official statistics on forcibly displaced and stateless persons in Romania, open them in an open format, get them on time and at the right level of detail, and **read them correctly**?

**What this notebook does**
1. Defines seven indicators (D1–D7) for the *Data Dissemination* dimension of UNHCR's Statistical Inclusion Navigator (IncNav).
2. Scores Romania from a public, evidence-linked coding sheet (333 sources).
3. Tests every claim behind the scores, with Holm correction for multiple testing.
4. Explores the underlying data (flows, composition, demography, recognition, backlog, seasonality) and applies machine learning: change-point detection, anomaly detection, clustering of 31 countries.
5. Runs the automatable parts on 31 European countries and checks validity against the World Bank Statistical Performance Indicators (SPI).
6. Stress-tests the score and ranks concrete fixes for Romania.
7. Provides working **tools**: an evidence search, a scoring lab, a fix simulator, a self-assessment for any country, and a country comparator.

**Conventions.** Light computations run here. Heavy collection steps (portal harvest, 116 PDFs, 144 XLSX files) were run by `analysis/*.py`; this notebook loads their outputs and names the script that produced each one. Public data only, accessed 24.11.2026. This is exploratory input to IncNav, not an official assessment of Romania.

| Part | Sections |
|---|---|
| **I · Data** | 1 Setup · 2 Evidence base · 3 Datasets used |
| **II · Indicators** | 4 Framework · 5 Coding sheet (D1, D2) · 6 D3–D7 and the Romania profile |
| **III · Findings** | 7 Undocumented subpopulation · 8 Temporary protection: two definitions · 9 Statelessness: three numbers · 10 Coherence · 11 Timeliness · 12 Disaggregation & disclosure · 13 Tables that do not add up |
| **IV · Data context & ML** | 14 Flows, composition & regimes · 15 Demography · 16 Recognition: composition vs real change · 17 Backlog · 18 Seasonality · 19 Anomaly detection · 20 Clustering 31 countries |
| **V · Scale & validity** | 21 31-country portal screen · 22 Eurostat timeliness by country · 23 Validity vs World Bank SPI · 24 Findability & accessibility · 25 Text mining of 116 publications |
| **VI · Robustness & decisions** | 26 All tests (Holm) · 27 Sensitivity · 28 Recommendations · 29 Bonus: Data Use & Participation |
| **VII · Tools** | 30 Evidence search · 31 Scoring lab · 32 Fix simulator · 33 Self-assessment for any country · 34 Country comparator · 35 The interactive app |
| **VIII · Closing** | 36 Withdrawn claims, limitations, replication |
""")
md(r"""
> **Current result: methodology v2.2 (primary, 1 Dec 2026).** Romania **47.2** out of 100, “low” (90% interval 31.3–67.6; I1 Availability and findability 77.5, I2 Open, documented format 39.6, I3 Timeliness and detail 24.4). Bulgaria 55.0, Poland 74.1. Earlier versions, kept for comparison: v1 49.8, v2 45.7, v2.1 43.7.
>
> **This notebook runs the v1 engine** (seven indicators D1–D7, dimension = equal-weight mean, D3 capped at D1). Every dimension score computed below, including 49.8, is the **v1 baseline**, not the v2.2 result. The v2.2 results are in `analysis/v2/rezultate_v2.json` (produced by `analysis/v2/metodologie_v2.py`) and are read in §6.
""")

# =================================================================================================
md("---\n# Part I · Data")
md("## 1 · Setup")
code(r"""
import json, csv, re, math, copy, zipfile, html, warnings
from pathlib import Path
from collections import Counter, defaultdict
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
from IPython.display import display, IFrame, Markdown
from scipy import stats
from scipy.cluster.hierarchy import linkage, dendrogram
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.proportion import proportion_confint
from statsmodels.tsa.seasonal import STL
from sklearn.ensemble import IsolationForest
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
import ruptures as rpt
warnings.filterwarnings("ignore")

ROOT = Path.cwd() if (Path.cwd() / "run_all.sh").exists() else Path.cwd().parent
OUT, ES = ROOT / "analysis" / "out", ROOT / "eurostat_RO"
SEED = 2026; RNG = np.random.default_rng(SEED)
pd.set_option("display.max_colwidth", 110); pd.set_option("display.width", 170); pd.set_option("display.max_rows", 60)
plt.rcParams.update({"figure.dpi": 110, "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": .7, "axes.titleweight": "bold",
                     "axes.titlesize": 11, "axes.titlelocation": "left", "legend.frameon": False})
BLUE, ORANGE, GREEN, RED, GREY, PURPLE, YELLOW = "#2a78d6", "#eb6834", "#1baf7a", "#d03b3b", "#9aa3a8", "#6250d6", "#eda100"
def wilson(k, n): return proportion_confint(k, n, method="wilson")
def cat(v): return "Very high" if v >= 75 else "High" if v >= 50 else "Low" if v >= 25 else "Very low"
AGG = {"TOTAL", "EXT_EU27_2020", "EU27_2020", "UNK", "RNC", "UK_OCT", "STLS"}
NAMES = {"UA": "Ukraine", "SY": "Syria", "BD": "Bangladesh", "PK": "Pakistan", "IN": "India", "NP": "Nepal", "AF": "Afghanistan",
         "IQ": "Iraq", "LK": "Sri Lanka", "TR": "Türkiye", "SO": "Somalia", "EG": "Egypt", "PS": "Palestine", "SD": "Sudan",
         "ET": "Ethiopia", "MA": "Morocco", "VN": "Viet Nam", "IR": "Iran", "RU": "Russia", "CM": "Cameroon", "MD": "Moldova"}
print("Project folder:", ROOT.name)
""")

md("## 2 · Evidence base")
code(r"""
inv = pd.read_csv(ROOT / "_evidenta/inventar_dovezi.csv", encoding="utf-8-sig")
inv["publisher"] = inv.source_org.str.split(r" \(| –").str[0]
status = inv.evidence_status.str.replace(" (la reîncercare)", " (on retry)")
print(f"{len(inv)} evidence records · {inv.publisher.nunique()} publishers · {inv.machine_readable_data.eq('YES').sum()} machine-readable")
fig, ax = plt.subplots(1, 3, figsize=(16, 3.8), gridspec_kw={"width_ratios": [1, 1.2, 1]})
status.value_counts().sort_values().plot.barh(ax=ax[0], color=BLUE); ax[0].set_title("Records by status")
inv.publisher.value_counts().head(12).sort_values().plot.barh(ax=ax[1], color=BLUE); ax[1].set_title("Top publishers")
inv.original_format.fillna("?").str.extract(r"^([A-Za-z]+)")[0].value_counts().head(8).sort_values().plot.barh(ax=ax[2], color=ORANGE); ax[2].set_title("Original formats")
plt.tight_layout(); plt.show()
display(inv[inv.evidence_status.str.startswith("NOT")][["product_title", "http_status", "notes"]].rename(columns={"product_title": "not obtained"}))
""")
md("Every record stores URL, access date, HTTP status, original format and how the file was saved. Failed accesses stay in the inventory: they are evidence for D7 (findability & access). Search the inventory yourself in §30.")

md("## 3 · Datasets used")
code(r"""
APP = pd.read_csv(ES / "migr_asyappctzm_RO_linear.csv", usecols=["citizen", "sex", "applicant", "age", "TIME_PERIOD", "OBS_VALUE"])
TP = pd.read_csv(ES / "migr_asytpsm_RO_linear.csv", usecols=["citizen", "sex", "age", "TIME_PERIOD", "OBS_VALUE"])
PEN = pd.read_csv(ES / "migr_asypenctzm_RO_linear.csv", usecols=["citizen", "sex", "age", "TIME_PERIOD", "OBS_VALUE"])
DEC = pd.read_csv(ES / "migr_asydcfstq_RO_linear.csv", usecols=["citizen", "sex", "age", "decision", "TIME_PERIOD", "OBS_VALUE"])
rel = pd.read_csv(OUT / "igi_opendata_releases.csv")
corpus = pd.read_csv(ROOT / "analysis/nlp/N1_corpus_documente.csv")
rows = []
for nm, df, src in [("Asylum applicants (monthly)", APP, "Eurostat migr_asyappctzm"), ("Temporary protection stock (monthly)", TP, "Eurostat migr_asytpsm"),
                    ("Pending applications (monthly)", PEN, "Eurostat migr_asypenctzm"), ("First-instance decisions (quarterly)", DEC, "Eurostat migr_asydcfstq")]:
    rows.append({"dataset": nm, "source": src, "rows": len(df), "from": df.TIME_PERIOD.min(), "to": df.TIME_PERIOD.max(),
                 "citizenships": df.citizen.nunique(), "share of zero cells": f"{(df.OBS_VALUE == 0).mean():.0%}"})
rows.append({"dataset": "IGI open-data releases", "source": "data.gov.ro (CKAN API)", "rows": len(rel), "from": rel.period_end.dropna().astype(str).min(), "to": rel.period_end.dropna().astype(str).max(), "citizenships": "—", "share of zero cells": "—"})
rows.append({"dataset": "Publication corpus (PDF)", "source": "IGI, strategies, AIDA, UNHCR, EUAA, FRA, UNICEF", "rows": len(corpus), "from": int(corpus.an_doc.min()), "to": int(corpus.an_doc.max()), "citizenships": "—", "share of zero cells": f"{corpus.pagini.sum():,} pages"})
display(pd.DataFrame(rows))
""")

# =================================================================================================
md("---\n# Part II · Indicators")
md(r"""
## 4 · Framework

Unit: the **national statistical system's own dissemination** of the EGRISS core statistics:
- S1 asylum applications;
- S2 first-instance decisions;
- S3 pending applications;
- S4 refugees & international-protection beneficiaries;
- S5 temporary protection;
- S6 stateless persons;
- S7 IDPs, where relevant.

National channels: INS (TEMPO database and 2021 Census), the IGI website, and the national open-data portal. Eurostat and UNHCR serve as reference sources only.

| | Indicator | Numerator | Denominator | Rule |
|---|---|---|---|---|
| D1 | Public availability | core statistics with ≥1 national release | applicable core statistics | share × 100 |
| D2 | Open, machine-readable format | Σ weights (full = 1, partial/subpopulation = 0.5) | applicable core statistics | best national channel |
| D3 | Timeliness & regularity | 0.5 × delay score + 0.5 × periods published/expected | last 12 / 24 months | ≤30 d = 1, ≤60 = ⅔, ≤90 = ⅓ |
| D4 | Disaggregation | sex, age (standard classes), citizenship, location, disability | 5 | + do-no-harm flag (cells < 5) |
| D5 | Metadata & clarity | population, concept, period, producer, date, licence, method | 7 | partial = 0.5 |
| D6 | Coherence | 1 (≤2%), 0.5 (2–5%), 0.25 (hidden definition), 0 (conflict) | cross-checks | concepts aligned first |
| D7 | Findability & access | producer page links, portal listing, NSO coverage, calendar, stable access ×2 | 6 | partial = 0.5 |

Categories (IncNav, non-ranking): very low < 25 ≤ low < 50 ≤ high < 75 ≤ very high.

**Anchors:** ODIN openness elements and 0–100 scale; World Bank SPI pillar 2; GSBPM 5.1 phase 7; EGRISS IRRS/IROSS; data.europa.eu MQA.

**Added by IncNav:**
- coverage of displacement population groups;
- a test of whether the *published definition matches the published number* (D5, D6);
- a do-no-harm flag.
""")

md("## 5 · Coding sheet → D1, D2")
code(r"""
cs = pd.read_csv(ROOT / "analysis/input/coding_sheet_core_statistics.csv")
CORE = ["S1", "S2", "S3", "S4", "S5", "S6"]
NATIONAL = ["INS_TEMPO", "INS_census", "IGI_web", "IGI_opendata"]
CHANNELS = NATIONAL + ["Eurostat", "UNHCR_RDF"]
lv = cs.assign(level=pd.to_numeric(cs.level, errors="coerce"))
M = lv.pivot_table(index="stat_id", columns="channel", values="level", aggfunc="max").reindex(index=CORE, columns=CHANNELS)
labels = {"S1": "Asylum applications", "S2": "First-instance decisions", "S3": "Pending applications", "S4": "Refugees & int. protection (stock)",
          "S5": "Temporary protection", "S6": "Stateless persons"}
fig, ax = plt.subplots(figsize=(11, 3.6))
cmap = plt.matplotlib.colors.ListedColormap(["#eceff0", "#9ec5f4", "#3987e5", "#0d366b"])
ax.imshow(M.values, cmap=cmap, vmin=-.5, vmax=3.5, aspect="auto")
for i in range(M.shape[0]):
    for j in range(M.shape[1]):
        v = M.iloc[i, j]; txt = "n/a" if np.isnan(v) else ["none", "text/PDF", "partial", "full"][int(v)]
        ax.text(j, i, txt, ha="center", va="center", fontsize=8.5, color="white" if v == 3 else "black")
ax.set_xticks(range(len(CHANNELS))); ax.set_xticklabels([c.replace("_", " ") for c in CHANNELS])
ax.set_yticks(range(len(CORE))); ax.set_yticklabels([f"{s} {labels[s]}" for s in CORE]); ax.grid(False)
ax.axvline(3.5, color="black", lw=1.5, ls="--"); ax.set_title("Best format by statistic and channel (left of dashed line: national; right: reference)")
plt.show()
best = lv[lv.channel.isin(NATIONAL)].groupby("stat_id")["level"].max().reindex(CORE)
D1 = 100 * (best >= 1).mean()
D2 = 100 * best.map({0: 0, 1: 0, 2: .5, 3: 1}).mean()
print(f"best national level per statistic: {best.astype(int).to_dict()}")
print(f"D1 = {D1:.1f}   D2 = {D2:.1f}")
display(cs[cs.channel.isin(NATIONAL)][["stat_id", "channel", "level", "evidence_file"]].head(24))
""")
md("""
Every cell links to an evidence file and a note in `analysis/input/coding_sheet_core_statistics.csv`. The reference columns show what is published about Romania internationally: almost everything. The national columns show how little of it the national system publishes itself.
""")

md("## 6 · D3–D7 and the Romania profile")
code(r"""
monthly = rel[rel.kind == "lunar"].sort_values("period_end")
reg = pd.read_csv(OUT / "igi_regularity_24m.csv")
med_lag = monthly.lag_days.tail(12).median()
lag_score = 1 if med_lag <= 30 else 2/3 if med_lag <= 60 else 1/3 if med_lag <= 90 else 0
regularity = (reg.status == "publicat").mean()
D3_raw = 100 * (0.5 * lag_score + 0.5 * regularity)
D3 = min(D3_raw, D1)  # ODIN rule: timeliness cannot exceed availability (D3 <= D1)
dims = {"sex": 1, "age (standard classes)": .5, "citizenship": 0, "sub-national location": 0, "disability": 0}
D4 = 100 * np.mean(list(dims.values()))
licence_share = rel[rel.published >= "2022"].license.fillna("").ne("").mean()
meta = {"population covered": 0, "concept (flow/stock)": .5, "reference period": 1, "producer": 1,
        "release date": 1, "open licence": round(licence_share, 2), "method / contact": 0}
D5 = 100 * np.mean(list(meta.values()))
coh = pd.read_csv(OUT / "coherence_checks.csv")
D6 = 100 * coh.puncte.mean()
find = {"producer page links to datasets": 0, "listed on national portal": 1, "statistics office publishes": .5,
        "release calendar": 0, "producer site stable on re-checks": .5, "portal stable": 1}
D7 = 100 * np.mean(list(find.values()))
scores = pd.Series({"D1": D1, "D2": D2, "D3": D3, "D4": D4, "D5": D5, "D6": D6, "D7": D7}).round(1)
NAMES_D = {"D1": "Public availability", "D2": "Open format", "D3": "Timeliness & regularity", "D4": "Disaggregation",
           "D5": "Metadata & clarity", "D6": "Coherence", "D7": "Findability & access"}
print(f"D3: median delay last 12 months = {med_lag:.0f} days → {lag_score:.2f}; periods published in 24 months = {regularity:.0%}")
display(pd.DataFrame({"D4 breakdowns": pd.Series(dims)}).T); display(pd.DataFrame({"D5 metadata": pd.Series(meta)}).T); display(pd.DataFrame({"D7 findability": pd.Series(find)}).T)

# Monte Carlo for uncertainty bars: Dirichlet weights, thresholds ±5, every partial code drawn in ±0.25
N = 20000; draws = np.zeros((N, 7))
for k in range(N):
    s = scores.values.copy()
    s[1] = 100 * RNG.uniform(.25, .75, 3).sum() / 6
    s[3] = 100 * (1 + RNG.uniform(.25, .75)) / 5
    s[4] = 100 * (RNG.uniform(.25, .75) + 3 + licence_share) / 7
    pts = [p if p in (0, 1) else RNG.uniform(max(0, p - .25), min(1, p + .25)) for p in coh.puncte]
    s[5] = 100 * np.mean(pts)
    s[6] = 100 * (2 + RNG.uniform(.25, .75, 2).sum()) / 6
    draws[k] = s
lo, hi = np.percentile(draws, 5, axis=0), np.percentile(draws, 95, axis=0)
dim_draws = (RNG.dirichlet(np.ones(7), N) * draws).sum(axis=1)
prof = pd.DataFrame({"indicator": [NAMES_D[k] for k in scores.index], "score": scores, "category": scores.map(cat),
                     "90% range": [f"{a:.0f}–{b:.0f}" for a, b in zip(lo, hi)]})
display(prof)
print(f"Dimension (equal weights) = {scores.mean():.1f} → {cat(scores.mean())}; Monte Carlo 90% interval {np.percentile(dim_draws,5):.1f}–{np.percentile(dim_draws,95):.1f}; P(high or above) = {(dim_draws >= 50).mean():.2f}")

fig = plt.figure(figsize=(15, 4.2)); ax = fig.add_subplot(1, 2, 1)
for a, b, c in [(0, 25, "#f6f6f6"), (25, 50, "#eeeeee"), (50, 75, "#f6f6f6"), (75, 100, "#eeeeee")]: ax.axvspan(a, b, color=c, zorder=0)
y = np.arange(7)[::-1]
ax.barh(y, scores.values, color=BLUE, height=.55, zorder=2)
ax.errorbar(scores.values, y, xerr=[scores.values - lo, hi - scores.values], fmt="none", ecolor="black", capsize=3, zorder=3)
for yi, v in zip(y, scores.values): ax.text(v + 1.5, yi + .22, f"{v:.0f}", fontsize=9)
ax.set_yticks(y); ax.set_yticklabels([f"{k} {NAMES_D[k]}" for k in scores.index]); ax.set_xlim(0, 105)
for x0, t in [(12.5, "very low"), (37.5, "low"), (62.5, "high"), (87.5, "very high")]: ax.text(x0, 7.1, t, ha="center", color=GREY, fontsize=9)
ax.set_title("Romania profile with 5th–95th Monte Carlo range"); ax.grid(axis="y", visible=False)
axr = fig.add_subplot(1, 2, 2, projection="polar"); ang = np.linspace(0, 2 * np.pi, 8)
axr.plot(ang, list(scores.values) + [scores.values[0]], color=BLUE, lw=2); axr.fill(ang, list(scores.values) + [scores.values[0]], color=BLUE, alpha=.15)
axr.set_xticks(ang[:-1]); axr.set_xticklabels(scores.index); axr.set_ylim(0, 100); axr.set_title("Profile shape", pad=14)
plt.tight_layout(); plt.show()

ref = pd.read_csv(OUT / "indicator_scores.csv").set_index("code").score
assert np.allclose(scores.values, ref.reindex(scores.index).values, atol=.05)
print("✓ identical to analysis/pipeline.py")
""")
md("""
**Reading (v1 baseline).** Under v1, Romania scores **49.8**, with D3 capped at D1 (ODIN rule; 54.6 without the cap), and sits on the low/high threshold: “high” in about half of the simulations. The profile carries more information than the single number:
- releases are fast and regular once you find them (D3);
- they are weak on open formats (D2), breakdowns (D4), coherence (D6) and findability (D7).

D2 and D4 carry the widest ranges because they depend most on partial codes.

The cell below reads the primary result (methodology v2.2) from `analysis/v2/rezultate_v2.json`. v2.2 scores three indicators from seven components and credits each release by the population it covers, so its D3 (timeliness) is much lower than v1's.
""")
code(r"""
# methodology v2.2 (primary): read from the v2 result file, not recomputed here
V22 = json.loads((ROOT / "analysis" / "v2" / "rezultate_v2.json").read_text(encoding="utf-8"))["tari"]
display(pd.DataFrame({c: {"v2.2 score": t["scor"], "I1": t["indicatori"]["I1"], "I2": t["indicatori"]["I2"], "I3": t["indicatori"]["I3"],
                          "90% interval": f"{t['monte_carlo_90'][0]:.1f}–{t['monte_carlo_90'][1]:.1f}", "v1 baseline": t["baseline_v1"]}
                      for c, t in V22.items()}).T.rename_axis("country"))
print(f"Romania, methodology v2.2: {V22['RO']['scor']} → {cat(V22['RO']['scor'])} · v1 baseline {V22['RO']['baseline_v1']}")
""")

# =================================================================================================
md("---\n# Part III · Findings")
md(r"""
## 7 · Finding A — an undocumented subpopulation in the national open data

IGI's monthly file on data.gov.ro, *“Temporary protection and asylum applications”*, has a sheet `CA` with asylum applications by sex and age. It does not say who is covered. A month *matches* a reference if it lies within ±2.5 of it, because Eurostat rounds to 5. Script: `analysis/statistica.py` (H1).
""")
code(r"""
R = json.load(open(OUT / "results.json", encoding="utf-8"))
A = pd.DataFrame(R["series_asylum"]).dropna().set_index("month")
m_ua, m_tot = (A.igi_ca - A.es_ua).abs() <= 2.5, (A.igi_ca - A.es_total).abs() <= 2.5
b, c = int((m_ua & ~m_tot).sum()), int((~m_ua & m_tot).sum())
p_mcn = stats.binomtest(b, b + c, .5, alternative="greater").pvalue
w = stats.wilcoxon((A.igi_ca - A.es_total).abs(), (A.igi_ca - A.es_ua).abs(), alternative="greater")
def ccc(x, y): return 2 * np.cov(x, y, bias=True)[0, 1] / (x.var() + y.var() + (x.mean() - y.mean()) ** 2)
display(pd.DataFrame({"reference": ["Eurostat · Ukrainian citizens", "Eurostat · all applicants"],
                      "months matching": [int(m_ua.sum()), int(m_tot.sum())],
                      "mean absolute gap": [(A.igi_ca - A.es_ua).abs().mean(), (A.igi_ca - A.es_total).abs().mean()],
                      "Lin's concordance": [ccc(A.igi_ca, A.es_ua), ccc(A.igi_ca, A.es_total)]}).round(2))
print(f"McNemar exact (discordant {b} vs {c}): p = {p_mcn:.1e} · Wilcoxon signed-rank on |gaps|: p = {w.pvalue:.1e}")
y25 = A.index.str.startswith("2025")
print(f"2025: files sum to {A.loc[y25, 'igi_ca'].sum():.0f} vs {A.loc[y25, 'es_total'].sum():.0f} lodged → undercount {1 - A.loc[y25, 'igi_ca'].sum() / A.loc[y25, 'es_total'].sum():.0%}")
display(A.assign(match=np.select([m_ua, m_tot], ["= Ukrainians", "= total"], "neither")).T)
""")
code(r"""
sig = np.column_stack([np.log1p(A.igi_ca) - np.log1p(A.es_ua), np.log1p(A.igi_ca) - np.log1p(A.es_total)])
scale = np.median(np.abs(np.diff(sig, axis=0)), axis=0) / 0.6745 + 1e-6
pen = 2 * np.log(len(sig)) * sig.shape[1]
rob = pd.DataFrame({"penalty": [f"×{k}" for k in (.25, .5, 1, 2, 4)],
                    "breaks found": [", ".join(A.index[i] for i in rpt.Pelt(model="l2", min_size=1, jump=1).fit(sig / scale).predict(pen=pen * k)[:-1]) or "none"
                                     for k in (.25, .5, 1, 2, 4)]})
display(rob)
fig, ax = plt.subplots(1, 3, figsize=(16, 3.9), gridspec_kw={"width_ratios": [1.3, 1, 1]})
x = np.arange(len(A))
ax[0].plot(x, A.es_total, color=BLUE, label="Eurostat · all applicants"); ax[0].plot(x, A.es_ua, color=GREEN, ls="--", label="Eurostat · Ukrainians")
ax[0].plot(x, A.igi_ca, color=ORANGE, lw=2.4, marker="o", ms=3, label="IGI file, sheet CA")
ax[0].set_xticks(x[::3]); ax[0].set_xticklabels(A.index[::3]); ax[0].set_title("Asylum applications per month"); ax[0].legend(fontsize=8)
for lab, ref_, col in [("vs Ukrainians", A.es_ua, GREEN), ("vs total", A.es_total, BLUE)]:
    d = A.igi_ca - ref_
    ax[1].scatter((A.igi_ca + ref_) / 2, d, color=col, s=20, label=f"{lab} (bias {d.mean():.0f})")
    for s_ in (1, -1): ax[1].axhline(d.mean() + s_ * 1.96 * d.std(), color=col, ls=":", lw=.8)
ax[1].axhline(0, color=GREY); ax[1].set_title("Bland–Altman: IGI − reference"); ax[1].legend(fontsize=8)
ax[2].plot(x, sig[:, 0], color=GREEN, label="distance to Ukrainians"); ax[2].plot(x, sig[:, 1], color=BLUE, label="distance to total")
ax[2].axvline(list(A.index).index("2026-07") - .5, color=RED, ls="--", label="PELT break")
ax[2].axhline(0, color=GREY); ax[2].set_xticks(x[::6]); ax[2].set_xticklabels(A.index[::6]); ax[2].set_title("Change-point on log-distance"); ax[2].legend(fontsize=8)
plt.tight_layout(); plt.show()
""")
md(r"""
**Finding A.** In 20 of 22 months the sheet equals Eurostat's figure for **Ukrainian citizens** (McNemar p ≈ 6·10⁻⁵; concordance 0.99, against 0.79 with the total).
- IGI's own 2025 report confirms this independently: it gives “37 applications by Ukrainian citizens”, which is the sum of the twelve files.
- In July–August 2026 the sheet switches to the total, with no notice.
- PELT finds the switch without supervision. The break is stable between 0.5× and 2× the BIC penalty.

Read as a total, the file undercounts 2025 by 97% and October 2026 by 44%.

*Affects D2 (partial), D5 (population not stated) and D6 (coherent only under a hidden definition).*
""")

md(r"""
## 8 · Finding B — temporary protection: one number, two definitions

Eurostat publishes `migr_asytpsm` as the stock **at the end of each month**. IGI's 2025 report gives the identical December 2025 value (201,890) as permits *“issued or re-issued since the start of the conflict”*. We test whether the series is cumulative against all 31 countries. Script: `analysis/statistica.py` (H2).
""")
code(r"""
def eu(path):
    d = defaultdict(dict)
    for r in csv.DictReader(open(path)):
        if r["OBS_VALUE"] and not r["geo"].startswith("EU"): d[r["geo"]][r["TIME_PERIOD"]] = float(r["OBS_VALUE"])
    return d
stock = eu(ES / "comparatie_UE/migr_asytpsm_UE_total.csv"); grant = eu(ES / "comparatie_UE/migr_asytpfm_UE_total.csv")
falls = pd.DataFrame({g: {"falls": int((np.diff([s[p] for p in sorted(s)]) < 0).sum()), "months": len(s) - 1} for g, s in stock.items()}).T
falls["share"] = falls.falls / falls.months
others = falls.drop("RO"); p_pool = others.falls.sum() / others.months.sum()
print(f"Romania: {falls.loc['RO','falls']} falls in {falls.loc['RO','months']} months · others {p_pool:.1%} → P(0 falls) = {stats.binom.cdf(0, falls.loc['RO','months'], p_pool):.4f}")
ps = sorted(p for p in stock["RO"] if p in grant["RO"])
dS = np.diff([stock["RO"][p] for p in ps]); G = np.array([grant["RO"][p] for p in ps[1:]])
ols = sm.OLS(dS, sm.add_constant(G)).fit()
print(f"OLS ΔStock = {ols.params[0]:.0f} + {ols.params[1]:.2f}·Grants · intercept 95% CI [{ols.conf_int()[0][0]:.0f}, {ols.conf_int()[0][1]:.0f}] → exits exist, not a pure cumulative")
ret = {}
for g in stock:
    if not grant.get(g): continue
    last = max(p for p in stock[g] if p in grant[g]); ret[g] = stock[g][last] / sum(v for p, v in grant[g].items() if p <= last)
ret = pd.Series(ret).sort_values()
print(f"stock-to-cumulative-grants ratio (final stock ÷ cumulative grants; not person-level retention): Romania {ret['RO']:.2f}, percentile {stats.percentileofscore(ret.drop('RO'), ret['RO']):.0f}")
ro = pd.Series(stock["RO"]).sort_index(); igi = {"2023-12": 146020, "2024-12": 162147, "2025-12": 201890, "2026-09": 223808}
fig, ax = plt.subplots(1, 4, figsize=(18, 3.9), gridspec_kw={"width_ratios": [1.2, 1, 1, 1]})
ax[0].plot(pd.to_datetime(ro.index), ro.values, color=BLUE, label="Eurostat · end-of-month stock")
ax[0].scatter(pd.to_datetime(list(igi)), list(igi.values()), color=ORANGE, zorder=3, s=40, label="figures published by IGI")
ax[0].set_title("Romania · temporary protection"); ax[0].legend(fontsize=8)
f2 = falls.sort_values("share"); ax[1].barh(f2.index, f2.share * 100, color=[ORANGE if g == "RO" else BLUE for g in f2.index])
ax[1].set_title("% of months in which the stock falls"); ax[1].tick_params(axis="y", labelsize=7)
ax[2].scatter(G, dS, color=ORANGE, s=18); xx = np.linspace(0, G.max(), 10)
ax[2].plot(xx, ols.params[0] + ols.params[1] * xx, color=ORANGE, label=f"fit: {ols.params[0]:.0f} + {ols.params[1]:.2f}x"); ax[2].plot(xx, xx, color=GREY, ls=":", label="pure cumulative")
ax[2].set_xlabel("grants in month"); ax[2].set_ylabel("Δ stock"); ax[2].set_title("Romania · Δstock vs grants"); ax[2].legend(fontsize=8)
ax[3].barh(ret.index, ret.values, color=[ORANGE if g == "RO" else BLUE for g in ret.index]); ax[3].tick_params(axis="y", labelsize=7); ax[3].set_title("Retention: stock ÷ cumulative grants")
plt.tight_layout(); plt.show()
display(pd.DataFrame([{"month": m, "IGI": v, "Eurostat": int(ro[m]), "gap %": round((v - ro[m]) / ro[m] * 100, 1)} for m, v in igi.items() if m in ro]))
""")
md(r"""
**Finding B.**
- The series never falls (p = 0.001 under a pooled binomial; P = 0.13 under a beta-binomial that lets countries differ, so this is exploratory).
- Even so, a pure cumulative count is **rejected** (joint test a = 0, b = 1: p = 1.7·10⁻⁸, robust to HAC errors). Aggregate data identify only G − ΔS ≈ 419 − 0.02·G a month: net exits after revisions, not exits as such.
- Romania’s stock-to-cumulative-grants ratio is high but not unique; Greece and Hungary also never fall.

What remains is a **definition conflict**: IGI calls the same figure cumulative, Eurostat calls it a month-end stock, and in 2024 the two sources differ by −9.8%.

*Affects D5 and D6.*
""")

md("## 9 · Finding C — three official numbers for stateless persons")
code(r"""
pop = pd.read_csv(ES / "migr_pop1ctz_RO_apatrizi.csv").query("citizen == 'STLS'").set_index("TIME_PERIOD").OBS_VALUE
unhcr = pd.read_csv(ROOT / "UNHCR/Refugee_Data_Finder/populatie_tara_azil_ROU_total_accesat_2026-11-24.csv").set_index("year").stateless
census = pd.read_excel(ROOT / "INS_TEMPO/recensamant_2021/Tabel-1.18_populatie_dupa_cetatenie.xls", header=None)
census_stls, suppressed = int(census.iloc[7, 23]), int((census.iloc[7:, 1:25].astype(str) == "*").sum().sum())
fig, ax = plt.subplots(1, 2, figsize=(13, 3.5), gridspec_kw={"width_ratios": [1, 1.3]})
vals = {"INS · Census 2021\n(self-declared)": census_stls, "INS → Eurostat\n1 Jan 2022": int(pop.loc[2022]), "UNHCR\nend 2021": int(unhcr.loc[2021])}
ax[0].bar(list(vals), list(vals.values()), color=[ORANGE, BLUE, GREEN]); [ax[0].text(i, v + 5, v, ha="center") for i, v in enumerate(vals.values())]
ax[0].set_title("Stateless persons in Romania, around end-2021")
ax[1].plot(pop.index, pop.values, marker="o", color=BLUE, label="INS (TEMPO POP105B, also sent to Eurostat)")
ax[1].plot(unhcr.index, unhcr.values, marker="s", color=GREEN, label="UNHCR"); ax[1].scatter([2021], [census_stls], color=ORANGE, s=60, zorder=3, label="Census 2021")
ax[1].set_title("Stateless persons over time"); ax[1].legend(fontsize=8); plt.tight_layout(); plt.show()
display(pd.DataFrame({"INS → Eurostat": pop, "UNHCR": unhcr}).dropna(how="all").T)
print(f"Census table 1.18 suppresses {suppressed} small cells with '*', the protection the IGI files lack (§12).")
""")
md(r"""
**Finding C.**
- INS **produces** an annual stateless count (268–319 since 2015) sends it to Eurostat and publishes it in TEMPO (matrix POP105B), with no release date.
- Its own census reports 61, and UNHCR reports 316.
- No publication explains the five-fold gap. IROSS notes that self-declared citizenship in censuses undercounts statelessness.

*Affects D1, D6 (checks C12 and C13) and D7.*
""")

md("## 10 · Coherence across sources (D6)")
code(r"""
show = coh.rename(columns={"comparatie": "comparison", "valoare_nationala": "national", "valoare_eurostat": "reference", "diferenta_pct": "diff %", "puncte": "points"})
display(show[["id", "comparison", "national", "reference", "diff %", "verdict", "points"]])
es_year = APP.query("citizen=='TOTAL' and sex=='T' and age=='TOTAL' and applicant=='TOTAL'").assign(y=lambda d: d.TIME_PERIOD.str[:4]).groupby("y").OBS_VALUE.sum()
rows = []
for y_, v in {"2022": 12369, "2023": 10157, "2024": 2467, "2025": 1199}.items():
    d = v - es_year[y_]; rows.append({"year": y_, "IGI annual report": v, "Eurostat Σ months": int(es_year[y_]), "gap": int(d), "z (σ=5)": round(d / 5, 1),
                                       "p": 2 * stats.norm.sf(abs(d / 5)), "beyond max rounding (±24, integer values)?": abs(d) > 24})
display(pd.DataFrame(rows).style.format({"p": "{:.1e}"}))
fig, ax = plt.subplots(figsize=(10, 3.8))
cc = coh.dropna(subset=["diferenta_pct"]).copy(); cc["capped"] = cc.diferenta_pct.clip(-20, 20)
ax.barh(cc.id, cc.capped, color=cc.puncte.map({1: GREEN, .5: YELLOW, .25: ORANGE, 0: RED}).fillna(GREY)); ax.axvline(0, color="black", lw=.8)
for i, (v, cl) in enumerate(zip(cc.diferenta_pct, cc.capped)): ax.text(cl + (1 if cl >= 0 else -1), i, f"{v:+.1f}%", va="center", ha="left" if cl >= 0 else "right", fontsize=8)
ax.set_xlim(-26, 26); ax.set_title("National figure vs reference, % difference (capped at ±20; green ≤2%, yellow 2–5%, orange hidden definition, red conflict)"); plt.show()
""")
md(r"""
**Finding.** Headline asylum totals agree within 3%. But in 2023 and 2024 the gaps exceed the largest error rounding could produce, so they are real. Eurostat's metadata explains their direction, not their size. Six of 13 checks fail or rest on a definition the user cannot see, which gives **D6 = 46**.
""")

md("## 11 · Timeliness and regularity (D3)")
code(r"""
wk, mo = rel[rel.kind == "săptămânal"], rel[rel.kind == "lunar"]
mw = stats.mannwhitneyu(wk.lag_days, mo.lag_days, alternative="greater")
cliff = np.sign(np.subtract.outer(wk.lag_days.values, mo.lag_days.values)).mean()
hl = np.median(np.subtract.outer(wk.lag_days.values, mo.lag_days.values))
we = pd.to_datetime(wk.period_end); exp_w = (we.max() - we.min()).days // 7 + 1
fe = stats.fisher_exact([[we.nunique(), exp_w - we.nunique()], [len(mo), 0]], alternative="less")
kt = stats.kendalltau(np.arange(len(mo)), mo.sort_values("period_end").lag_days)
display(pd.DataFrame({"weekly 2022–24": [len(wk), wk.lag_days.median(), f"{(wk.lag_days <= 30).mean():.0%}", f"{we.nunique()}/{exp_w}", wk.published.nunique()],
                      "monthly 2024–26": [len(mo), mo.lag_days.median(), f"{(mo.lag_days <= 30).mean():.0%}", f"{len(mo)}/{len(mo)}", mo.published.nunique()]},
                     index=["releases", "median delay (days)", "published ≤30 days", "periods covered", "distinct upload days"]))
print(f"faster? Mann–Whitney p = {mw.pvalue:.2f}, Hodges–Lehmann shift {hl:.0f} days, Cliff's δ = {cliff:.2f} · more regular? Fisher p = {fe.pvalue:.3f} · trend in monthly delays: Kendall τ = {kt.statistic:.2f} (p = {kt.pvalue:.2f})")
bul = pd.read_csv(OUT / "igi_bulletins_timeline.csv")
fig, ax = plt.subplots(1, 3, figsize=(18, 4), gridspec_kw={"width_ratios": [1.2, .9, 1]})
ax[0].scatter(pd.to_datetime(wk.period_end), wk.lag_days, s=12, color=BLUE, label="weekly"); ax[0].scatter(pd.to_datetime(mo.period_end), mo.lag_days, s=22, color=ORANGE, label="monthly")
ax[0].axhline(30, color=GREY, ls="--"); ax[0].set_title("Days from period end to publication on data.gov.ro"); ax[0].legend()
r24 = reg.copy(); r24["ok"] = (r24.status == "publicat").astype(int)
mat = r24.ok.values.reshape(-1, 12) if len(r24) % 12 == 0 else r24.ok.values[None, :]
ax[1].imshow(mat, cmap=plt.matplotlib.colors.ListedColormap([RED, GREEN]), vmin=0, vmax=1, aspect="auto"); ax[1].grid(False)
ax[1].set_yticks(range(mat.shape[0])); ax[1].set_yticklabels([str(r24.iloc[i * 12, 0])[:4] for i in range(mat.shape[0])]); ax[1].set_xticks(range(12)); ax[1].set_xticklabels(range(1, 13))
ax[1].set_title("Last 24 months: published (green) / missing (red)")
for i, r in bul.iterrows():
    f, u = pd.to_datetime(r.file_created), pd.to_datetime(r.upload + "-15")
    ax[2].plot([f, u], [i, i], color=ORANGE if r.issue_year == 2024 else GREY, lw=2 if r.issue_year == 2024 else 1)
    ax[2].scatter([f], [i], color=BLUE, s=14, zorder=3); ax[2].scatter([u], [i], color=ORANGE, s=14, zorder=3)
ax[2].set_yticks(range(len(bul))); ax[2].set_yticklabels([f"No. {a}/{b}" for a, b in zip(bul.issue, bul.issue_year)], fontsize=8)
ax[2].set_title("IGI bulletin: PDF created (blue) → online (orange)"); plt.tight_layout(); plt.show()
""")
md(r"""
**Finding.**
- Every month since August 2024 has been published, with a median delay of about two weeks (D3 computed as 100, capped at D1 = 66.7).
- The monthly regime is **not significantly faster** than the weekly one (p = 0.27), and the gain in regularity is borderline.
- Weekly files were uploaded in batches: 83 files on 22 days.
- The three 2024 bulletins were finished in 2024 but went online only in April 2025.
""")

md("## 12 · Disaggregation and disclosure risk (D4 + do-no-harm flag)")
code(r"""
def xlsx_values(path, sheet):
    z = zipfile.ZipFile(path); ss = [html.unescape(re.sub("<[^>]+>", "", x)) for x in re.findall(r"<si>(.*?)</si>", z.read("xl/sharedStrings.xml").decode(), re.S)]
    try: x = z.read(f"xl/worksheets/sheet{sheet}.xml").decode()
    except KeyError: return []
    c = {ref: (ss[int(v)] if 't="s"' in a else v) for ref, a, v in re.findall(r'<c r="([A-Z]+\d+)"([^>]*)>(?:<f>.*?</f>)?<v>([^<]*)</v>', x)}
    out = []
    for ref, v in c.items():
        col, row = re.match(r"([A-Z]+)(\d+)", ref).groups()
        if col in "AC" and v not in ("Grand Total", "Sex", "Interval varsta", "Varsta", "") and not v.startswith("Luna"):
            try: out.append(int(float(c.get(("B" if col == "A" else "D") + row))))
            except (TypeError, ValueError): pass
    return out
cellv = {"CA (asylum)": [], "PT (temporary protection)": []}
for f in mo.file.dropna():
    p = ROOT / "IGI/5_data_gov_ro_XLSX" / f
    if p.exists(): cellv["PT (temporary protection)"] += xlsx_values(p, 1); cellv["CA (asylum)"] += xlsx_values(p, 2)
tab = []
for k, v in cellv.items():
    v = np.array(v); nz = v[v > 0]; small = int(((nz >= 1) & (nz <= 4)).sum()); lo_, hi_ = wilson(small, len(nz))
    tab.append({"sheet": k, "cells": len(v), "non-zero": len(nz), "1–4 persons": small, "share": f"{small/len(nz):.0%}", "95% CI": f"{lo_:.0%}–{hi_:.0%}"})
display(pd.DataFrame(tab))
fig, ax = plt.subplots(1, 2, figsize=(14, 3.3), gridspec_kw={"width_ratios": [1, 1.2]})
ax[0].hist(np.clip(np.array(cellv["CA (asylum)"]), 0, 30), bins=range(0, 32), color=ORANGE); ax[0].axvspan(.5, 4.5, color=RED, alpha=.12)
ax[0].set_title("Asylum sheet: size of published cells (capped at 30; red = 1–4)")
for i, bands in enumerate([[(0, 15), (15, 18), (18, 36), (36, 56), (56, 80)], [(0, 14), (14, 18), (18, 35), (35, 65), (65, 80)], [(0, 5), (5, 12), (12, 18), (18, 60), (60, 80)]]):
    for a, b_ in bands: ax[1].barh(i, b_ - a, left=a, color=[ORANGE, BLUE, GREEN][i], edgecolor="white", height=.6); ax[1].text(a + .5, i, str(a), va="center", fontsize=7, color="white")
ax[1].set_yticks(range(3)); ax[1].set_yticklabels(["IGI file", "Eurostat / IRRS", "UNHCR RDF"]); ax[1].set_xlabel("age")
ax[1].set_title("Age classes do not line up"); plt.tight_layout(); plt.show()
display(pd.DataFrame({"IGI open data": ["yes", "non-standard", "no", "no", "no"], "Eurostat": ["yes", "yes", "yes", "no", "no"],
                      "UNHCR RDF": ["yes", "non-standard", "yes", "no", "no"], "INS census (stateless)": ["yes", "no", "—", "yes (county)", "no"]},
                     index=["sex", "age", "citizenship", "sub-national location", "disability"]))
""")
md(r"""
**Finding.** The national files carry only sex and non-standard age classes (D4 = 30), and **81%** of non-zero asylum cells hold 1–4 people. Eurostat rounds to 5 and the census suppresses small cells, but the IGI files do neither. The **do-no-harm flag** beside D4 ensures that adding breakdowns is never scored as an improvement if it exposes identifiable groups.
""")

md("## 13 · Published tables that do not add up")
code(r"""
t = APP.query("sex=='T' and age=='TOTAL' and applicant=='TOTAL'")
months_ = t.TIME_PERIOD.unique()
parts = t[~t.citizen.isin(AGG)].groupby("TIME_PERIOD").OBS_VALUE.sum().reindex(months_).fillna(0) + t[t.citizen.isin({"STLS", "UNK", "RNC"})].groupby("TIME_PERIOD").OBS_VALUE.sum().reindex(months_).fillna(0)
gap_c = (t[t.citizen == "TOTAL"].set_index("TIME_PERIOD").OBS_VALUE - parts).dropna()
sx = APP.query("age=='TOTAL' and applicant=='TOTAL'").pivot_table(index=["citizen", "TIME_PERIOD"], columns="sex", values="OBS_VALUE")
sx = sx[sx["T"] > 0]; gap_s = sx["T"] - sx[["F", "M", "UNK"]].fillna(0).sum(axis=1)
ag = APP.query("sex=='T' and applicant=='TOTAL'").pivot_table(index=["citizen", "TIME_PERIOD"], columns="age", values="OBS_VALUE")
ag = ag[ag.TOTAL > 0]; gap_a = ag.TOTAL - ag[[c_ for c_ in ["Y_LT14", "Y14-17", "Y18-34", "Y35-64", "Y_GE65", "UNK"] if c_ in ag]].fillna(0).sum(axis=1)
print(f"values that are multiples of 5: {(APP.OBS_VALUE % 5 == 0).mean():.0%}")
display(pd.DataFrame({"check": ["Σ citizenships = total (per month)", "F + M + unknown = total", "Σ age groups = total"],
                      "fails in": [f"{(g != 0).mean():.0%}" for g in (gap_c, gap_s, gap_a)], "max gap": [g.abs().max() for g in (gap_c, gap_s, gap_a)]}))
fig, ax = plt.subplots(1, 3, figsize=(15, 2.9))
for a_, g, ttl in [(ax[0], gap_c, "Total − Σ citizenships (per month)"), (ax[1], gap_s, "T − (F + M + unknown)"), (ax[2], gap_a, "Total − Σ age groups")]:
    vc = g.value_counts().sort_index(); a_.bar(vc.index, vc.values, width=3.5, color=BLUE); a_.set_title(ttl, fontsize=10)
plt.tight_layout(); plt.show()
""")
md("Rounding protects confidentiality, but a user who adds up the published parts will not get the published total, and nothing warns them. We add *“rounding and non-additivity note”* to the D5 checklist.")

# =================================================================================================
md("---\n# Part IV · Data context and machine learning\nScripts: `analysis/eda.py` (E1–E10) and `analysis/ml.py` (M1–M4); recomputed here.")
md("## 14 · Flows, composition and regimes")
code(r"""
T = APP.query("sex=='T' and age=='TOTAL' and applicant=='TOTAL'").copy(); T["date"] = pd.to_datetime(T.TIME_PERIOD); T["year"] = T.date.dt.year
tot = T[T.citizen == "TOTAL"].set_index("date").OBS_VALUE.sort_index()
cit = T[~T.citizen.isin(AGG)]
top7 = cit.groupby("citizen").OBS_VALUE.sum().nlargest(7).index
piv = cit.assign(c=np.where(cit.citizen.isin(top7), cit.citizen.map(NAMES).fillna(cit.citizen), "Other")).pivot_table(index="date", columns="c", values="OBS_VALUE", aggfunc="sum").fillna(0)
piv = piv[[NAMES.get(c_, c_) for c_ in top7] + ["Other"]]
top10 = cit.groupby("citizen").OBS_VALUE.sum().nlargest(10).index
ct = cit.assign(c=np.where(cit.citizen.isin(top10), cit.citizen.map(NAMES).fillna(cit.citizen), "Other")).pivot_table(index="year", columns="c", values="OBS_VALUE", aggfunc="sum").fillna(0)
chi2, p, dof, exp = stats.chi2_contingency(ct.values); V = np.sqrt(chi2 / (ct.values.sum() * (min(ct.shape) - 1)))
hhi = cit.groupby("year").apply(lambda g: ((g.groupby("citizen").OBS_VALUE.sum() / g.OBS_VALUE.sum()) ** 2).sum())
print(f"total {tot.sum():,.0f} applications · by year {tot.groupby(tot.index.year).sum().to_dict()}")
print(f"year × citizenship: χ² = {chi2:,.0f}, df = {dof}, Cramér's V = {V:.2f} · concentration (HHI) {hhi.round(2).to_dict()}")
# regimes in total applications (M4)
ly = np.log1p(tot.values)[:, None]; brk = rpt.Pelt(model="l2", min_size=3).fit((ly - ly.mean()) / ly.std()).predict(pen=2 * np.log(len(ly)))[:-1]
reg_tab = pd.DataFrame([{"regime": f"{tot.index[a].strftime('%Y-%m')} → {tot.index[b - 1].strftime('%Y-%m')}", "months": b - a, "mean per month": round(tot.iloc[a:b].mean())}
                        for a, b in zip([0] + brk, brk + [len(tot)])])
display(reg_tab)
fig, ax = plt.subplots(1, 3, figsize=(19, 4.2), gridspec_kw={"width_ratios": [1.4, 1, 1]})
ax[0].stackplot(piv.index, piv.T.values, labels=piv.columns, colors=[BLUE, ORANGE, GREEN, YELLOW, "#e87ba4", "#008300", PURPLE, GREY])
ax[0].legend(ncol=4, fontsize=8, loc="upper right"); ax[0].set_title("Asylum applications per month by citizenship")
res = (ct.values - exp) / np.sqrt(exp)
im = ax[1].imshow(res, cmap="RdBu_r", norm=TwoSlopeNorm(0, -30, 30), aspect="auto"); ax[1].grid(False)
ax[1].set_xticks(range(ct.shape[1])); ax[1].set_xticklabels(ct.columns, rotation=45, ha="right", fontsize=8); ax[1].set_yticks(range(len(ct))); ax[1].set_yticklabels(ct.index)
plt.colorbar(im, ax=ax[1], label="standardised residual"); ax[1].set_title(f"Composition shifts (Cramér's V = {V:.2f})")
ax[2].plot(tot.index, tot.values, color=BLUE)
for a, b in zip([0] + brk, brk + [len(tot)]): ax[2].hlines(tot.iloc[a:b].mean(), tot.index[a], tot.index[b - 1], color=ORANGE, lw=2.5)
for b_ in brk: ax[2].axvline(tot.index[b_], color=RED, ls="--", lw=.8)
ax[2].set_title("Regimes in total applications (PELT)"); plt.tight_layout(); plt.show()
""")

md("## 15 · Demography of applicants and of temporary-protection beneficiaries")
code(r"""
def cochran_armitage(k, n, x):
    k, n, x = map(np.asarray, (k, n, x)); p_ = k.sum() / n.sum()
    z = np.sum(x * (k - n * p_)) / np.sqrt(p_ * (1 - p_) * (np.sum(n * x ** 2) - np.sum(n * x) ** 2 / n.sum())); return z, 2 * stats.norm.sf(abs(z))
S_ = APP.query("citizen=='TOTAL' and applicant=='TOTAL'").assign(year=lambda d: d.TIME_PERIOD.str[:4].astype(int))
sxy = S_.query("age=='TOTAL'").pivot_table(index="year", columns="sex", values="OBS_VALUE", aggfunc="sum")
agy = S_.query("sex=='T'").pivot_table(index="year", columns="age", values="OBS_VALUE", aggfunc="sum")
zf, pf = cochran_armitage(sxy.F, sxy.F + sxy.M, sxy.index); zm, pm = cochran_armitage(agy.Y_LT18, agy.TOTAL, agy.index)
print(f"Cochran–Armitage trend: women z = {zf:.1f} (p = {pf:.1e}), minors z = {zm:.1f} (p = {pm:.1e})")
tps = TP.query("citizen=='TOTAL'"); tsx = tps.query("age=='TOTAL'").pivot_table(index="TIME_PERIOD", columns="sex", values="OBS_VALUE")
tag = tps.query("sex=='T'").pivot_table(index="TIME_PERIOD", columns="age", values="OBS_VALUE")
uam = pd.read_csv(ES / "migr_asyunaa_RO.csv").groupby("TIME_PERIOD").OBS_VALUE.max()
last = tag.index.max(); bands = [c_ for c_ in ["Y_LT14", "Y14-17", "Y18-34", "Y35-64", "Y_GE65"] if c_ in tag]
fig, ax = plt.subplots(1, 4, figsize=(19, 3.6))
for k_, n_, lab, col in [(sxy.F, sxy.F + sxy.M, "women", PURPLE), (agy.Y_LT18, agy.TOTAL, "minors", GREEN)]:
    ci = np.array([wilson(a, b) for a, b in zip(k_, n_)]); r_ = k_ / n_
    ax[0].errorbar(r_.index, r_ * 100, yerr=np.clip([(r_ - ci[:, 0]) * 100, (ci[:, 1] - r_) * 100], 0, None), marker="o", capsize=3, color=col, label=lab)
ax[0].set_xticks(sxy.index); ax[0].set_title("Asylum applicants: % women and % minors (95% CI)"); ax[0].legend()
idx = pd.to_datetime(tsx.index)
ax[1].plot(idx, tsx.F / tsx["T"] * 100, color=PURPLE, label="% women"); ax[1].plot(idx, tag.Y_LT18 / tag.TOTAL * 100, color=GREEN, label="% minors")
ax[1].set_ylim(0, 70); ax[1].set_title("Temporary protection beneficiaries"); ax[1].legend()
ax[2].bar([b_.replace("Y_", "").replace("Y", "") for b_ in bands], tag.loc[last, bands], color=BLUE); ax[2].set_title(f"TP beneficiaries by age, {last}")
ax[3].bar(uam.index.astype(str), uam.values, color=ORANGE); ax[3].set_title("Unaccompanied minors applying (annual)")
plt.tight_layout(); plt.show()
print("These swings follow the citizenship mix (§14). Sex and age shares cannot be interpreted without citizenship, which is why D4 asks for all three together.")
""")

md("## 16 · Recognition rates: change in who applies, or real change?")
code(r"""
d = DEC.query("sex=='T' and age=='TOTAL' and decision in ['TOTAL','POS'] and citizen not in @AGG")
d = d.pivot_table(index=["citizen", "TIME_PERIOD"], columns="decision", values="OBS_VALUE").reset_index().fillna(0)
vol = d.groupby("citizen").TOTAL.sum(); keep = vol[vol >= 100].index
g = d[d.citizen.isin(keep) & (d.TOTAL > 0)].assign(year=lambda x: x.TIME_PERIOD.str[:4].astype(int),
                                                  pos=lambda x: x.POS.clip(upper=x.TOTAL), neg=lambda x: x.TOTAL - x.POS.clip(upper=x.TOTAL))
crude = smf.glm("pos + neg ~ year", data=g, family=sm.families.Binomial()).fit(scale="X2")
glm = smf.glm("pos + neg ~ C(citizen) + year", data=g, family=sm.families.Binomial()).fit(scale="X2")   # quasi-binomial
rate_c = g.groupby("citizen").pos.sum() / g.groupby("citizen").TOTAL.sum()
by = g.groupby(["year", "citizen"]).TOTAL.sum().unstack(fill_value=0)
mix_only = (by.div(by.sum(axis=1), axis=0) * rate_c).sum(axis=1)
actual = g.groupby("year").pos.sum() / g.groupby("year").TOTAL.sum()
display(pd.DataFrame({"decisions": g.groupby("year").TOTAL.sum(), "actual recognition rate": actual, "expected from citizenship mix only": mix_only}).round(3))
display(pd.DataFrame({"model": ["crude (year only)", f"within citizenship ({len(keep)} citizenships ≥100 decisions)"],
                      "OR per year": [np.exp(crude.params["year"]), np.exp(glm.params["year"])],
                      "95% CI": [f"{np.exp(crude.conf_int().loc['year'][0]):.2f}–{np.exp(crude.conf_int().loc['year'][1]):.2f}", f"{np.exp(glm.conf_int().loc['year'][0]):.2f}–{np.exp(glm.conf_int().loc['year'][1]):.2f}"],
                      "p": [crude.pvalues["year"], glm.pvalues["year"]], "dispersion": [crude.scale, glm.scale]}).round(3))
rr = g.groupby("citizen")[["pos", "TOTAL"]].sum().assign(rate=lambda x: x.pos / x.TOTAL).loc[vol.nlargest(12).index].sort_values("rate")
fig, ax = plt.subplots(1, 2, figsize=(14, 3.9))
ax[0].plot(actual.index, actual * 100, marker="o", color=BLUE, label="actual"); ax[0].plot(mix_only.index, mix_only * 100, marker="s", ls="--", color=ORANGE, label="mix only")
ax[0].set_xticks(actual.index); ax[0].set_title("Recognition rate: actual vs explained by who applies"); ax[0].legend(); ax[0].set_ylabel("% positive")
ci = np.array([wilson(a, b) for a, b in zip(rr.pos, rr.TOTAL)])
ax[1].barh([f"{NAMES.get(c_, c_)} (n={int(n)})" for c_, n in zip(rr.index, rr.TOTAL)], rr.rate * 100, xerr=np.clip([(rr.rate - ci[:, 0]) * 100, (ci[:, 1] - rr.rate) * 100], 0, None), color=BLUE, capsize=2)
ax[1].set_title("Recognition rate by citizenship, 2022–2026 (95% CI)"); plt.tight_layout(); plt.show()
""")
md(r"""
**Finding.** The headline recognition rate roughly doubled, and the change in citizenship mix alone reproduces that rise. Within citizenships there is **no trend** (OR ≈ 1.00 per year, p ≈ 0.9).

*Correction:* an earlier version reported a within-citizenship rise (OR 1.12). That result came from two problems:
- an arbitrary top-10 cut, where Sudan and Sri Lanka tie at 330 decisions with recognition rates of 67% and 0%;
- an over-dispersed binomial model.

For dissemination the lesson is that a headline rate published without a citizenship breakdown invites the wrong conclusion.
""")

md("## 17 · Backlog of pending applications")
code(r"""
P_ = PEN.query("citizen=='TOTAL' and sex=='T' and age=='TOTAL'").assign(date=lambda d: pd.to_datetime(d.TIME_PERIOD)).set_index("date").OBS_VALUE.sort_index()
ratio = (P_ / tot.rolling(12, min_periods=6).mean()).dropna()
kt = stats.kendalltau(np.arange(len(ratio)), ratio.values); ts = stats.theilslopes(ratio.values, np.arange(len(ratio)))
print(f"pending {P_.iloc[0]:.0f} → {P_.iloc[-1]:.0f} · backlog in months of inflow {ratio.iloc[0]:.2f} → {ratio.iloc[-1]:.2f} · Kendall τ = {kt.statistic:.2f} (p = {kt.pvalue:.1e}), Theil–Sen {ts.slope:+.3f}/month")
pc = PEN.query("sex=='T' and age=='TOTAL' and citizen not in @AGG"); lastp = pc.TIME_PERIOD.max()
pc = pc[pc.TIME_PERIOD == lastp].nlargest(8, "OBS_VALUE")
fig, ax = plt.subplots(1, 3, figsize=(17, 3.4))
ax[0].plot(P_.index, P_.values, color=BLUE, label="pending (stock)"); ax[0].plot(tot.index, tot.values, color=ORANGE, label="new applications (flow)"); ax[0].legend(); ax[0].set_title("Pending vs new")
ax[1].plot(ratio.index, ratio.values, color=GREEN); ax[1].set_title("Backlog in months of inflow")
ax[2].barh([NAMES.get(c_, c_) for c_ in pc.citizen][::-1], pc.OBS_VALUE.values[::-1], color=BLUE); ax[2].set_title(f"Pending by citizenship, {lastp}")
plt.tight_layout(); plt.show()
""")

md("## 18 · Seasonality")
code(r"""
y = np.log1p(tot.asfreq("MS")); stl = STL(y, period=12, robust=True).fit()
Fs = max(0, 1 - np.var(stl.resid) / np.var(stl.resid + stl.seasonal)); Ft = max(0, 1 - np.var(stl.resid) / np.var(stl.resid + stl.trend))
kw = stats.kruskal(*[(y - stl.trend)[y.index.month == m].values for m in range(1, 13)])
print(f"STL strength: trend {Ft:.2f}, seasonal {Fs:.2f} · Kruskal–Wallis across calendar months p = {kw.pvalue:.2f} → no clear seasonality (limited power)")
fig, ax = plt.subplots(4, 1, figsize=(11, 6.5), sharex=True)
ax[0].plot(y.index, np.expm1(y), color=BLUE); ax[0].set_title("Applications, STL decomposition (fitted on log scale)")
ax[1].plot(y.index, np.expm1(stl.trend), color=ORANGE); ax[1].set_ylabel("trend")
ax[2].bar(y.index, stl.seasonal, width=20, color=GREEN); ax[2].set_ylabel("seasonal"); ax[3].bar(y.index, stl.resid, width=20, color=GREY); ax[3].set_ylabel("residual")
plt.tight_layout(); plt.show()
""")
md("No clear seasonal pattern in applications was detected; with few years the test has limited power. Publication delays were not modelled against workload, so this does not explain or excuse them (relevant to D3).")

md("## 19 · Anomaly detection: months that should carry an explanatory note")
code(r"""
Mx = cit.pivot_table(index="citizen", columns="TIME_PERIOD", values="OBS_VALUE").fillna(0); Mx = Mx[Mx.sum(axis=1) >= 100]
feats = []
for cc_, row in Mx.iterrows():
    v = row.values.astype(float); med = pd.Series(v).rolling(7, center=True, min_periods=3).median().values
    mad = pd.Series(np.abs(v - med)).rolling(13, center=True, min_periods=5).median().values + 2.5
    for j, mth in enumerate(Mx.columns):
        feats.append({"citizen": cc_, "month": mth, "value": v[j], "lv": np.log1p(v[j]), "lr": np.log1p(v[j]) - np.log1p(med[j]),
                      "z": (v[j] - med[j]) / (1.4826 * mad[j]), "share": v[j] / max(1, Mx[mth].sum())})
F_ = pd.DataFrame(feats); X_ = F_[["lv", "lr", "z", "share"]].values
iso = IsolationForest(n_estimators=500, contamination=.01, random_state=SEED).fit(X_)
F_["if_flag"], F_["mad_flag"], F_["score"] = iso.predict(X_) == -1, F_.z.abs() > 5, -iso.score_samples(X_)
po = (F_.if_flag == F_.mad_flag).mean(); pe_ = F_.if_flag.mean() * F_.mad_flag.mean() + (1 - F_.if_flag.mean()) * (1 - F_.mad_flag.mean())
alerts = F_[F_.if_flag & F_.mad_flag & (F_.value >= 30)].sort_values("score", ascending=False)
print(f"{len(F_):,} citizenship × month cells · {F_.if_flag.sum()} flagged by Isolation Forest, {F_.mad_flag.sum()} by robust z · agreement κ = {(po - pe_) / (1 - pe_):.2f}")
display(alerts.assign(citizenship=alerts.citizen.map(NAMES).fillna(alerts.citizen))[["citizenship", "month", "value", "z", "score"]].round(2))
fig, ax = plt.subplots(1, 2, figsize=(17, 3.8), gridspec_kw={"width_ratios": [1.6, 1]})
for i, c_ in enumerate(Mx.sum(axis=1).nlargest(6).index): ax[0].plot(pd.to_datetime(Mx.columns), Mx.loc[c_], lw=1.3, label=NAMES.get(c_, c_), color=[BLUE, ORANGE, GREEN, YELLOW, PURPLE, RED][i])
ax[0].scatter(pd.to_datetime(alerts.month), alerts.value, s=110, facecolors="none", edgecolors="black", lw=1.6, label="alert (both methods)")
ax[0].legend(ncol=4, fontsize=8); ax[0].set_title("Flagged months")
ax[1].scatter(F_.z.clip(-20, 60), F_.score, s=6, c=np.where(F_.if_flag & F_.mad_flag, RED, np.where(F_.if_flag | F_.mad_flag, YELLOW, GREY)))
ax[1].axvline(5, color=GREY, ls="--"); ax[1].set_xlabel("robust z (capped)"); ax[1].set_ylabel("Isolation Forest score"); ax[1].set_title("Two detectors (red = both)")
plt.tight_layout(); plt.show()
""")
md("A publisher can use these alerts as a checklist: each flagged month should carry a one-line note on what happened (a new arrival corridor, a correction, a procedural change).")

md("## 20 · Clustering 31 countries by how their temporary-protection stock behaves")
code(r"""
rows = []
for g_ in sorted(stock):
    p_ = sorted(p for p in stock[g_] if p >= "2023-01"); s_ = np.array([stock[g_][p] for p in p_])
    if len(s_) < 24: continue
    com = [p for p in p_ if p in grant.get(g_, {})]
    if len(com) < 3: continue
    dS_ = np.array([stock[g_][b2] - stock[g_][a2] for a2, b2 in zip(com, com[1:])]); G_ = np.array([grant[g_][b2] for b2 in com[1:]])
    s_c = np.array([stock[g_][b2] for b2 in com[1:]])
    rows.append({"country": g_, "share of falls": (np.diff(s_) < 0).mean(), "volatility": np.std(np.diff(s_) / s_[:-1]), "growth 2023–26": s_[-1] / s_[0] - 1,
                 "max drawdown": np.max(1 - s_ / np.maximum.accumulate(s_)), "exit rate": np.median(np.clip(G_ - dS_, 0, None) / s_c),
                 "corr(Δstock, grants)": np.corrcoef(dS_, G_)[0, 1] if G_.std() > 0 and dS_.std() > 0 else np.nan})
C_ = pd.DataFrame(rows).set_index("country").dropna(); Xc = StandardScaler().fit_transform(C_)
sil = {k: silhouette_score(Xc, KMeans(k, n_init=50, random_state=SEED).fit_predict(Xc)) for k in range(2, 7)}
k_ = max(sil, key=sil.get); C_["cluster"] = KMeans(k_, n_init=50, random_state=SEED).fit_predict(Xc)
pca = PCA(2, random_state=SEED).fit(Xc); Z = pca.transform(Xc)
print(f"{len(C_)} countries · silhouette by k: { {k: round(float(v), 2) for k, v in sil.items()} } → k = {k_}; PCA explains {pca.explained_variance_ratio_.sum():.0%}")
print("Romania's cluster:", sorted(C_.index[C_.cluster == C_.loc["RO", "cluster"]]))
ri = list(C_.index).index("RO"); dist = pd.Series(np.linalg.norm(Xc - Xc[ri], axis=1), index=C_.index).drop("RO").nsmallest(4)
print("Romania's nearest neighbours (standardised features):", dist.round(2).to_dict())
display(C_.groupby("cluster").median().round(3).assign(countries=C_.groupby("cluster").size()))
display(pd.concat([C_.loc[["RO"]].drop(columns="cluster"), C_.drop(columns="cluster").median().to_frame("median, all").T]).round(3))
fig, ax = plt.subplots(1, 2, figsize=(15, 4.4))
for k2 in range(k_):
    m_ = C_.cluster.values == k2; ax[0].scatter(Z[m_, 0], Z[m_, 1], s=45, label=f"cluster {k2}", color=[BLUE, ORANGE, GREEN, PURPLE, RED, GREY][k2])
for i, c_ in enumerate(C_.index): ax[0].annotate(c_, Z[i], xytext=(3, 3), textcoords="offset points", fontsize=8, fontweight="bold" if c_ == "RO" else "normal")
ax[0].set_title("PCA of stock dynamics"); ax[0].legend(fontsize=8)
dendrogram(linkage(Xc, "ward"), labels=C_.index.tolist(), ax=ax[1], leaf_font_size=8); ax[1].grid(False); ax[1].set_title("Ward hierarchical clustering")
plt.tight_layout(); plt.show()
""")
md("**Finding.** Romania's series is unusual: it has no falls, very low exits, and Δstock tracks grants. But it is not unique. It sits in a large cluster of countries with steadily growing stocks, and its nearest neighbours are Greece and Hungary, whose stocks also never fall. That is why we report a definition conflict rather than a data error.")

# =================================================================================================
md("---\n# Part V · Scale and validity")
md(r"""
## 21 · The same rules on 31 countries (portal screen)

Script: `analysis/comparatie_tari.py`. It harvested data.europa.eu (4,166 records, 1,278 relevant after a title filter), classified publishers, and excluded operational datasets such as transit centres and payments. For D5 it uses the portal's official metadata-quality score (MQA, “good” ≥ 221).
""")
code(r"""
PF = pd.read_csv(ROOT / "analysis/tari/T2_profil_tari_portal.csv", index_col=0)
H_ = PF[PF.seturi > 0].assign(D1=lambda x: x.acoperire_statistici_baza * 100, D2=lambda x: x.pondere_machine_readable * 100,
                              D5=lambda x: x.MQA_median_pct, D3=lambda x: x.actualitate_scor)[["seturi", "D1", "D2", "D3", "D5", "pondere_operational", "institutul_de_statistica_publica"]]
H_ = H_.sort_values(["D1", "seturi"], ascending=False)
print(f"{len(H_)}/31 countries have ≥1 relevant dataset · none: {sorted(PF.index[PF.seturi == 0])}")
print(f"volume vs coverage: Spearman ρ = {stats.spearmanr(H_.seturi, H_.D1).statistic:.2f} (countries that publish more datasets also cover more core statistics)")
fig, ax = plt.subplots(1, 2, figsize=(15, 7.5), gridspec_kw={"width_ratios": [1, 1]})
im = ax[0].imshow(H_[["D1", "D2", "D3", "D5"]].values.astype(float), cmap="Blues", vmin=0, vmax=100, aspect="auto"); ax[0].grid(False)
for i in range(len(H_)):
    for j, col in enumerate(["D1", "D2", "D3", "D5"]):
        v = H_.iloc[i][col]; ax[0].text(j, i, "–" if pd.isna(v) else f"{v:.0f}", ha="center", va="center", fontsize=8, color="white" if (not pd.isna(v) and v > 60) else "black")
ax[0].set_xticks(range(4)); ax[0].set_xticklabels(["D1 coverage", "D2 open", "D3 recency", "D5 MQA≥good %"])
ax[0].set_yticks(range(len(H_))); ax[0].set_yticklabels([f"{c_} ({int(n)})" for c_, n in zip(H_.index, H_.seturi)])
for t_ in ax[0].get_yticklabels():
    if t_.get_text().startswith("RO"): t_.set_color(ORANGE); t_.set_fontweight("bold")
ax[0].set_title("Automated portal profile (number of datasets in brackets)")
ax[1].scatter(np.log10(H_.seturi), H_.D1, color=BLUE)
for c_, r_ in H_.iterrows(): ax[1].annotate(c_, (np.log10(r_.seturi), r_.D1), fontsize=8, xytext=(3, 2), textcoords="offset points", color=ORANGE if c_ == "RO" else "black")
ax[1].set_xlabel("log10(datasets on portal)"); ax[1].set_ylabel("D1 coverage of core statistics"); ax[1].set_title("Volume vs coverage")
plt.tight_layout(); plt.show()
""")

md("## 22 · Eurostat timeliness by country (same D3 rule, common source)")
code(r"""
T3 = pd.read_csv(ROOT / "analysis/tari/T3_eurostat_actualitate_tari.csv", index_col=0).sort_values(["decalaj_luni_cereri", "decalaj_luni_PT"])
fig, ax = plt.subplots(figsize=(14, 3.2)); ax = [ax]; x_ = np.arange(len(T3))
ax[0].bar(x_ - .2, T3.decalaj_luni_cereri, .4, color=BLUE, label="asylum applications"); ax[0].bar(x_ + .2, T3.decalaj_luni_PT, .4, color=ORANGE, label="TP stock")
ax[0].set_xticks(x_); ax[0].set_xticklabels(T3.index, fontsize=8); ax[0].set_ylabel("months behind Nov 2026"); ax[0].legend(); ax[0].set_title("Latest period available on Eurostat")
plt.tight_layout(); plt.show()
print("completeness of 2022 monthly asylum series: min", T3.completitudine_cereri_2022.min(), "· Romania", T3.loc["RO", "completitudine_cereri_2022"])
print("Romania:", T3.loc["RO", ["ultima_luna_cereri", "ultima_luna_PT"]].to_dict(), "— in line with most countries")
""")

md("## 23 · Validity: does the score measure something general capacity indices miss?")
code(r"""
V_ = pd.read_csv(ROOT / "analysis/validitate/V1_tari_incnav_vs_SPI.csv", index_col=0)
def boot(a, b, B=5000):
    a, b = np.asarray(a, float), np.asarray(b, float); m = ~(np.isnan(a) | np.isnan(b)); a, b = a[m], b[m]; bs = []
    for _ in range(B):
        i = RNG.integers(0, len(a), len(a))
        if a[i].std() > 0 and b[i].std() > 0: bs.append(stats.spearmanr(a[i], b[i]).statistic)
    return stats.spearmanr(a, b).statistic, np.percentile(bs, [2.5, 97.5]), len(a)
tab = []
for col, lab in [("IQ.SPI.PIL2", "Pillar 2 · data services (convergent)"), ("IQ.SPI.PIL3", "Pillar 3 · data products"), ("IQ.SPI.OVRL", "Overall SPI"), ("IQ.SPI.PIL4", "Pillar 4 · data sources (discriminant)")]:
    if col not in V_: continue
    r_, ci, n_ = boot(V_.compozit, V_[col]); tab.append({"SPI component": lab, "n": n_, "Spearman ρ": round(r_, 2), "95% bootstrap CI": f"[{ci[0]:+.2f}, {ci[1]:+.2f}]"})
display(pd.DataFrame(tab))
print(f"SD across countries: SPI overall {V_['IQ.SPI.OVRL'].std():.1f} vs IncNav automated score {V_.compozit.std():.1f}")
fig, ax = plt.subplots(1, 2, figsize=(14, 4))
ax[0].scatter(V_["IQ.SPI.PIL2"], V_.compozit, color=BLUE, s=28)
for c_, r_ in V_.iterrows():
    if r_.compozit > 0 or c_ == "RO": ax[0].annotate(c_, (r_["IQ.SPI.PIL2"], r_.compozit), fontsize=8, xytext=(3, 2), textcoords="offset points", color=ORANGE if c_ == "RO" else "black")
ax[0].set_xlabel("World Bank SPI · data services (2024)"); ax[0].set_ylabel("IncNav automated score"); ax[0].set_title("General capacity vs dissemination for displaced and stateless people")
ax[1].boxplot([V_["IQ.SPI.OVRL"].dropna(), V_.compozit.dropna()], labels=["SPI overall", "IncNav automated"]); ax[1].set_title("Spread across the same countries")
plt.tight_layout(); plt.show()
""")
md(r"""
**Finding.** The score is unrelated to the SPI data-services pillar. SPI barely varies across Europe, while our score spans 0–82: countries with equally strong statistical systems differ widely in how they disseminate statistics on displaced and stateless people. This is the gap IncNav fills.

**Convergent validity is not shown.** Countries with nothing on the European portal score 0 even if they publish elsewhere. The cross-country score is therefore a *screen*, and manual coding remains the assessment.
""")

md("## 24 · Findability and accessibility (D7)\nScript: `analysis/accesibilitate.py`.")
code(r"""
ACC = json.load(open(ROOT / "analysis/accesibilitate/accesibilitate_rezultate.json", encoding="utf-8"))
Fd = pd.DataFrame(ACC["A2"]["detalii"])
fig, ax = plt.subplots(1, 2, figsize=(15, 3.9))
Fd["rr"] = Fd.pozitia_primului_set_IGI.apply(lambda p: 0 if pd.isna(p) else 1 / p); Fd = Fd.sort_values("rr")
ax[0].barh(Fd.cautare, Fd.rr, color=[GREEN if v >= .5 else YELLOW if v > 0 else RED for v in Fd.rr])
for i, (p_, n_) in enumerate(zip(Fd.pozitia_primului_set_IGI, Fd.rezultate)): ax[0].text(.02 if pd.isna(p_) else Fd.rr.iloc[i] + .02, i, f"not in top 50 ({n_} results)" if pd.isna(p_) else f"rank {int(p_)} of {n_}", va="center", fontsize=8)
ax[0].set_xlim(0, 1.4); ax[0].set_title(f"User searches on data.gov.ro · mean reciprocal rank = {ACC['A2']['MRR']:.2f}")
pg = pd.DataFrame(ACC["A1"]["pe_grup"]).T
cols = [c_ for c_ in ["etichetat", "limba_declarata", "titlu_metadate", "strat_text"] if c_ in pg]
pg = pg[cols].astype(float) * 100; pg.columns = [{"etichetat": "tagged", "limba_declarata": "language set", "titlu_metadate": "title in metadata", "strat_text": "text layer"}[c_] for c_ in cols]
pg.T.plot.bar(ax=ax[1], rot=0, color=[BLUE, ORANGE, GREEN, PURPLE][:len(pg)]); ax[1].set_title("PDF accessibility checks by publisher group (%)")
plt.tight_layout(); plt.show()
display(Fd[["cautare", "rezultate", "pozitia_primului_set_IGI"]].rename(columns={"cautare": "search", "rezultate": "results", "pozitia_primului_set_IGI": "rank of first IGI dataset"}))
""")
md("**Finding.** *Refugiați* (“refugees”), the word users reach for, returns 482 results and no IGI statistics in the top 50: transit-centre datasets crowd them out. National PDFs are technically accessible but rarely titled in their metadata. The IGI site returned HTTP 502 for about 15 minutes and recovered on retry, so stable access scores 0.5.")

md(r"""
## 25 · Text mining of 116 publications

Script: `analysis/nlp.py`. The corpus is 116 PDFs from IGI, national strategies, AIDA, UNHCR, EUAA, FRA and UNICEF (3,654 pages). The pipeline:
1. rule-based extraction of figures on asylum applications and temporary protection;
2. a scope classifier (subgroup, procedure, centre, other country, partial period);
3. year attribution;
4. comparison with Eurostat;
5. hand validation of 40 random extractions.
""")
code(r"""
NLP = json.load(open(ROOT / "analysis/nlp/nlp_rezultate.json", encoding="utf-8"))
cl = pd.read_csv(ROOT / "analysis/nlp/N2_N3_afirmatii_extrase_si_verificate.csv")
val = pd.read_csv(ROOT / "analysis/nlp/N6_validare_manuala_etichetata.csv")
display(corpus.groupby("grup").agg(documents=("doc_id", "count"), pages=("pagini", "sum"), words=("cuvinte", "sum"), language=("limba", lambda s: "/".join(sorted(set(s))))).sort_values("pages", ascending=False))
funnel = pd.Series({"figures extracted": len(cl), "about a subgroup / other country": cl.verdict.str.startswith("necomparabil (sub").sum(),
                    "partial period, cumulative or no year": cl.verdict.str.match(r"necomparabil \((an|fără|valoare)").sum(),
                    "numerically a sub-total": ((~cl.verdict.str.startswith("necomparabil")) & cl.posibil_subtotal).sum(),
                    "comparable with Eurostat": NLP["N3"]["comparabile"]})
fig, ax = plt.subplots(1, 2, figsize=(15, 3.4))
ax[0].barh(funnel.index[::-1], funnel.values[::-1], color=[GREEN, GREY, GREY, GREY, BLUE]); ax[0].set_title("From extracted figures to comparable claims")
for i, v in enumerate(funnel.values[::-1]): ax[0].text(v + 2, i, v, va="center", fontsize=8)
vv = pd.Series(NLP["N3"]["verdicte"]).rename(lambda k: k.replace("coerent", "coherent").replace("diferență minoră", "minor difference").replace("în intervalul stocului din an", "within the year's stock range").replace("incoerent", "incoherent")); ax[1].bar(vv.index, vv.values, color=BLUE); ax[1].tick_params(axis="x", labelsize=8, rotation=15); ax[1].set_title("Verdicts of comparable figures")
plt.tight_layout(); plt.show()
KAP = json.load(open(ROOT / "analysis/statistica/kappa_validare.json", encoding="utf-8"))
print(f"hand validation (n={len(val)}), coder 1: value correct {val.valoare_corecta.mean():.0%}, year correct {val.an_corect.dropna().mean():.0%}, audit decision correct {val.decizie_audit_corecta.mean():.1%}")
display(pd.DataFrame({k: v for k, v in KAP["N6_extraction"].items() if k in ("value_correct", "year_correct", "audit_decision_correct")}).T.rename_axis("coder 1 vs coder 2"))
print("Coder 2:", KAP["coder2"]); print("Reading:", KAP["N6_extraction"]["reading"])
display(cl[~cl.verdict.str.startswith("necomparabil") & ~cl.posibil_subtotal][["grup", "an", "valoare", "dif_pct", "verdict"]].rename(columns={"grup": "document group", "an": "year", "valoare": "figure", "dif_pct": "diff % vs Eurostat"}).round(1))
cit_ = pd.read_csv(ROOT / "analysis/nlp/N4_citari_per_10k_cuvinte.csv", index_col=0)
fig, ax = plt.subplots(figsize=(10, 4.6)); im = ax.imshow(np.log1p(cit_.values), cmap="Blues", aspect="auto"); ax.grid(False)
for i in range(cit_.shape[0]):
    for j in range(cit_.shape[1]): ax.text(j, i, f"{cit_.values[i, j]:.1f}", ha="center", va="center", fontsize=8, color="white" if np.log1p(cit_.values[i, j]) > 2.5 else "black")
ax.set_xticks(range(cit_.shape[1])); ax.set_xticklabels(cit_.columns, rotation=30, ha="right"); ax.set_yticks(range(len(cit_))); ax.set_yticklabels(cit_.index)
ax.set_title("Who is cited: mentions per 10,000 words (the national open-data portal is never cited)"); plt.show()
display(pd.DataFrame({k: [", ".join(v[:6])] for k, v in NLP["N5"]["en"]["topicuri"].items()}, index=["top terms (English corpus, NMF)"]).T)
print("Romanian-corpus topics are in analysis/nlp/N5_topicuri_ro.png; one of them is made of personal names from a document's author list, so it is not shown here.")
""")
md("**Finding.** Every national headline figure that can be compared is within 5% of Eurostat. About half of all figures describe a subgroup with no total beside them, and the national open-data portal is cited **zero** times. On its first run the extractor flagged dozens of false “incoherences”: footnote numbers, other countries and subgroups. The scope classifier built in response is part of the method.")

# =================================================================================================
md("---\n# Part VI · Robustness and decisions")
md("## 26 · All 8 tests, Holm-corrected (H1 is post-hoc)\nScript: `analysis/statistica.py` (H1–H7).")
code(r"""
Hh = pd.read_csv(ROOT / "analysis/statistica/teste_primare_holm.csv")
Hh["test"] = Hh.test.replace({"H2a binomial zero scăderi (pooled)": "H2a binomial: zero falls in TP stock (pooled)", "H3 Mann–Whitney întârziere": "H3 Mann–Whitney: publication delay",
    "H3 Fisher regularitate (lunar vs săptămânal)": "H3 Fisher: regularity (monthly vs weekly)", "H4 z rotunjire 2024": "H4 rounding z-test, 2024", "H5 binomial celule mici > 0": "H5 binomial: small cells > 0",
    "H6 Fisher atribuire": "H6 Fisher: source attribution", "H1 Wilcoxon |dif|": "H1 Wilcoxon on |gaps|"})
Hh["verdict"] = np.where(Hh["respins_H0_la_0.05"], "supported", "not supported")
display(Hh[["test", "p", "p_holm", "verdict"]].style.format({"p": "{:.1e}", "p_holm": "{:.1e}"}))
fig, ax = plt.subplots(figsize=(10, .35 * len(Hh) + 1))
ax.barh(Hh.test.str[:60], -np.log10(Hh.p_holm.clip(lower=1e-300)), color=[GREEN if v else GREY for v in Hh["respins_H0_la_0.05"]])
ax.axvline(-np.log10(.05), color=RED, ls="--", label="α = 0.05"); ax.set_xlabel("−log10(Holm-adjusted p)"); ax.legend(); ax.set_title("Strength of evidence per test"); plt.show()
""")

md("## 27 · Sensitivity of the dimension score (v1 baseline)")
code(r"""
schemes = {"equal weights": np.ones(7), "users first (D1, D2, D5 ×2)": np.array([2, 2, 1, 1, 2, 1, 1]),
           "core only (D1–D4)": np.array([1, 1, 1, 1, 0, 0, 0]), "quality first (D5, D6 ×2)": np.array([1, 1, 1, 1, 2, 2, 1]),
           "ODIN-like (D2, D5 ×2)": np.array([1, 2, 1, 1, 2, 1, 1]), "geometric mean (non-compensatory)": None}
tab = []
for k, w in schemes.items():
    v = float(np.exp(np.mean(np.log(np.maximum(scores.values, 1))))) if w is None else float((w * scores.values).sum() / w.sum())
    tab.append({"aggregation": k, "score": round(v, 1), "category": cat(v)})
tab += [{"aggregation": f"leave out {k}", "score": round(scores.drop(k).mean(), 1), "category": cat(scores.drop(k).mean())} for k in scores.index]
display(pd.DataFrame(tab))
W_ = RNG.dirichlet(np.ones(7), N); dd = W_ @ scores.values; th = RNG.uniform(-5, 5, N)
cats = np.select([dd >= 75 + th, dd >= 50 + th, dd >= 25 + th], ["Very high", "High", "Low"], "Very low")
print("category shares (random weights + thresholds ±5):", pd.Series(cats).value_counts(normalize=True).round(3).to_dict())
sens = pd.Series({k: stats.spearmanr(W_[:, i], dd).statistic for i, k in enumerate(scores.index)})
fig, ax = plt.subplots(1, 2, figsize=(15, 3.2))
ax[0].hist(dd, bins=40, color=BLUE)
for v in (25, 50, 75): ax[0].axvline(v, color=GREY, ls="--")
ax[0].set_title("Dimension score under 20,000 random weightings")
ax[1].barh(sens.index, sens.values, color=[GREEN if v > 0 else RED for v in sens.values]); ax[1].axvline(0, color="black", lw=.8)
ax[1].set_title("Spearman ρ: weight of each indicator vs dimension score"); plt.tight_layout(); plt.show()
""")
md("The category flips between low and high depending on the weights, and, with D3 capped at D1, no single indicator dominates: the weight given to D2 moves the score most. Without the cap D3 would drive the result, although its improvement is not statistically supported (§11). We therefore lead with the **profile**, not the single category.")

md(r"""
## 28 · Recommendations for Romania, ranked by score gain

The scoring engine below is the same as the app's (v1). It is defined once and reused by the tools in Part VII, so all gains and scores in §28 and §31–34 are on the v1 baseline scale.
""")
code(r"""
LEVEL_W = {0: 0, 1: 0, 2: .5, 3: 1}
def score_state(st):
    # st: core {stat: [levels per national channel]}, lag_days, regularity, dims, meta, coh [points], find
    b_ = {k: max(v) if len(v) else 0 for k, v in st["core"].items()}
    lag = st["lag_days"]; ls_ = 1 if lag <= 30 else 2/3 if lag <= 60 else 1/3 if lag <= 90 else 0
    parts = [100 * np.mean([x >= 1 for x in b_.values()]), 100 * np.mean([LEVEL_W[int(x)] for x in b_.values()]), 100 * (.5 * ls_ + .5 * st["regularity"]),
             100 * np.mean(list(st["dims"].values())), 100 * np.mean(list(st["meta"].values())), 100 * np.mean(st["coh"]) if len(st["coh"]) else 0,
             100 * np.mean(list(st["find"].values()))]
    parts[2] = min(parts[2], parts[0])  # ODIN rule: D3 <= D1
    parts = [round(x, 1) for x in parts]
    return round(float(np.mean(parts)), 1), dict(zip(["D1", "D2", "D3", "D4", "D5", "D6", "D7"], parts))
BASE = {"core": {s: [int(lv.loc[(lv.stat_id == s) & (lv.channel == c_), "level"].max()) for c_ in NATIONAL] for s in CORE},
        "lag_days": float(med_lag), "regularity": float(regularity), "dims": dict(dims), "meta": dict(meta), "coh": list(coh.puncte), "find": dict(find)}
assert score_state(BASE)[0] == round(scores.mean(), 1)
ids = list(coh.id)
def ok(st, *cs_):
    for c_ in cs_: st["coh"][ids.index(c_)] = 1
def setlvl(st, s, ch, v): st["core"][s][NATIONAL.index(ch)] = v
FIXES = {
    "F01": ("IGI", "Publish asylum applications for all citizenships as open data, by citizenship, sex and standard age", lambda s: (setlvl(s, "S1", "IGI_opendata", 3), s["dims"].update({"citizenship": 1, "age (standard classes)": 1}))),
    "F02": ("IGI", "Publish the stock of refugees and international-protection beneficiaries as open data", lambda s: setlvl(s, "S4", "IGI_opendata", 3)),
    "F03": ("IGI", "Publish pending asylum cases (stock) as monthly open data", lambda s: setlvl(s, "S3", "IGI_opendata", 3)),
    "F04": ("IGI", "Publish first-instance decisions (positive/negative by citizenship) as open data", lambda s: setlvl(s, "S2", "IGI_opendata", 3)),
    "F05": ("IGI", "Add a definitions sheet to every file: who is covered, flow or stock, rounding", lambda s: (s["meta"].update({"population covered": 1, "concept (flow/stock)": 1}), ok(s, "C06", "C07"))),
    "F06": ("INS", "Publish in TEMPO the stateless count already sent to Eurostat; explain the census gap", lambda s: (setlvl(s, "S6", "INS_TEMPO", 3), s["find"].update({"statistics office publishes": 1}), ok(s, "C12", "C13"))),
    "F07": ("IGI + Eurostat", "Publish the TP stock, state stock vs cumulative, reconcile the 2024 gap", lambda s: (setlvl(s, "S5", "IGI_opendata", 3), ok(s, "C09", "C10", "C11"))),
    "F08": ("IGI", "Add a county or region breakdown", lambda s: s["dims"].update({"sub-national location": 1})),
    "F09": ("IGI + INS", "Collect and publish disability (Washington Group short set)", lambda s: s["dims"].update({"disability": 1})),
    "F10": ("IGI", "Link the open datasets from igi.mai.gov.ro/statistici and cite them", lambda s: s["find"].update({"producer page links to datasets": 1})),
    "F11": ("IGI", "Announce a release calendar", lambda s: s["find"].update({"release calendar": 1})),
    "F12": ("IGI", "Add a methodology and contact note to each dataset", lambda s: s["meta"].update({"method / contact": 1})),
    "F13": ("IGI / MAI", "Keep the statistics pages reliably reachable", lambda s: s["find"].update({"producer site stable on re-checks": 1})),
}
for c_ in ["C06", "C07", "C09", "C10", "C11", "C12", "C13"]: assert c_ in ids, c_
def apply(fix_ids, base=BASE):
    st = copy.deepcopy(base)
    for f in fix_ids: FIXES[f][2](st)
    return st
b0, base_parts = score_state(BASE)
recs = pd.DataFrame([{"id": f, "who": w, "fix": t, "gain (points)": round(score_state(apply([f]))[0] - b0, 1)} for f, (w, t, _) in FIXES.items()])
recs = recs.sort_values("gain (points)", ascending=False).reset_index(drop=True); recs.index += 1
display(recs)
# cumulative path: apply fixes greedily in ranked order
path, done_ = [b0], []
for f in recs.id: done_.append(f); path.append(score_state(apply(done_))[0])
a0, all_parts = score_state(apply(list(FIXES)))
fig, ax = plt.subplots(1, 2, figsize=(16, 3.6), gridspec_kw={"width_ratios": [1.2, 1]}); x_ = np.arange(7)
ax[0].bar(x_ - .2, list(base_parts.values()), .4, color=GREY, label=f"today ({b0:.1f})"); ax[0].bar(x_ + .2, list(all_parts.values()), .4, color=GREEN, label=f"after all fixes ({a0:.1f})")
ax[0].set_xticks(x_); ax[0].set_xticklabels([f"{k}\n{NAMES_D[k]}" for k in scores.index], fontsize=8); ax[0].legend(); ax[0].set_title("Romania profile: today vs after all fixes")
ax[1].step(range(len(path)), path, where="post", color=BLUE, lw=2); ax[1].set_xticks(range(len(path))); ax[1].set_xticklabels(["today"] + list(recs.id), rotation=60, fontsize=8)
for v in (50, 75): ax[1].axhline(v, color=GREY, ls="--")
ax[1].set_title("Cumulative score as fixes are applied in ranked order"); plt.tight_layout(); plt.show()
print("Before any new breakdown: round or suppress cells under 5 people (do-no-harm flag).")
""")
md("The highest-value fixes are documentation and links, not new data collection. The cheapest is for INS: publish nationally the stateless count it already sends to Eurostat.")

md("## 29 · Bonus: extension to Data Use and Meaningful Participation")
code(r"""
du = pd.DataFrame(R["data_use"]).T[["stat_sentences", "attributed", "eurostat_in_statements", "ins_in_statements"]].astype(int)
du["share attributed"] = du.attributed / du.stat_sentences
du["95% CI"] = [f"{a:.0%}–{b:.0%}" if n else "—" for (a, b), n in zip((wilson(k, max(n, 1)) for k, n in zip(du.attributed, du.stat_sentences)), du.stat_sentences)]
display(du.rename(columns={"stat_sentences": "statistical statements", "attributed": "naming a source"}))
a1, n1 = du.loc["SNI 2021–2024", ["attributed", "stat_sentences"]]; a2, n2 = du.loc["SNI 2026–2030", ["attributed", "stat_sentences"]]
print(f"all four documents: {du.attributed.sum()} of {du.stat_sentences.sum()} statistical statements name a source ({du.attributed.sum() / du.stat_sentences.sum():.0%}); statements citing Eurostat {du.eurostat_in_statements.sum()}, INS {du.ins_in_statements.sum()}")
h6k = KAP["H6_data_use"]
display(pd.DataFrame({"rule v1 · attributed": h6k["rule_v1_attributed_vs_coder2"], "rule v2 · statistical statement": h6k["rule_v2_statistical_vs_coder2"],
                      "rule v2 · attributed": h6k["rule_v2_attributed_vs_coder2"]}).T.rename_axis("automated rule vs coder 2 (50 sentences)"))
print(f"rule v1: {h6k['rule_v1_false_positives']} false attributions; coder 2 found {h6k['coder2_statistical_statements']} statistical statements in 50 sentences. {h6k['reading']}")
fig, ax = plt.subplots(figsize=(9, 2.6)); ci = np.array([wilson(k, n) for k, n in zip(du.attributed, du.stat_sentences)])
ax.barh(du.index, du["share attributed"] * 100, xerr=np.clip([(du["share attributed"] - ci[:, 0]) * 100, (ci[:, 1] - du["share attributed"]) * 100], 0, None), color=BLUE, capsize=3)
ax.set_xlabel("% of statistical statements naming a source (95% CI)"); ax.set_title("Data Use: how often policy documents say where their numbers come from"); plt.show()
""")
md(r"""
**Data Use.** The national policy documents contain few statistical statements about displaced and stateless people: 24 across four documents. Only 4 name where the figure comes from (IGI 3, Eurostat 1), and none cites INS. *Correction, 3 Dec 2026:* the printed outputs above predate a fix of the source rule; it had missed “Conform EUROSTAT, …” in the AMIF Programme and counted the words “Eurostat” and “INS” anywhere in a document (INS appears only in lists of institutions). Re-running the notebook gives 4 of 24.

*Correction after second coding:* an earlier rule reported 56% attribution in the 2021–2024 strategy against 8% in the 2026–2030 one (Fisher p < 10⁻⁹). Second coding of 50 sentences showed it was an artefact. Every “attributed” sentence was an action-plan field, *“Responsabil: MAI prin IGI”*, and only 4 of the 50 were statistical statements. The corrected rule (`analysis/data_use_rules.py`) finds a single statistical statement in the 2021–2024 annex, so no comparison between the strategies is possible.

Proposed indicators:
- **U1** statistical grounding: statistical statements per 10,000 words;
- **U2** source traceability: share of statements that name a source;
- **U3** reliance on official statistics: share citing the national statistical system or Eurostat;
- **U4** monitoring link: share of action-plan targets with a quantified indicator and a named source.

The coded sample is `analysis/statistica/H6_esantion_dubla_codare.csv`. The corrected rule was tuned on that same sample, so a fresh sample is needed before U2 is reported as a measurement.

**Meaningful Participation (readout).** The AMIF Monitoring Committee member list (v3, 2023) has UNHCR Romania as a full member, but **no refugee-led or community-based organisation**, and not the statistics office. A Participation indicator can code the formal seats held by representative organisations, by statistical operation and life-cycle stage, on the same 0–3 scale.
""")

# =================================================================================================
md("---\n# Part VII · Tools\nThe interactive app's features, as functions you can call. Change the arguments and re-run the cell.")
md("## 30 · Evidence search\n`evidence(query, status=None, publisher=None)` searches all 333 evidence records (title, publisher, notes, URL).")
code(r"""
def evidence(query="", status=None, publisher=None, n=15):
    m = inv[["product_title", "source_org", "notes", "url"]].fillna("").agg(" ".join, axis=1).str.contains(query, case=False, regex=False)
    if status: m &= inv.evidence_status.str.contains(status, case=False)
    if publisher: m &= inv.source_org.str.contains(publisher, case=False)
    r = inv[m][["id", "source_org", "product_title", "original_format", "http_status", "evidence_status", "url"]]
    print(f"{len(r)} records match '{query}'" + (f" · status~{status}" if status else "") + (f" · publisher~{publisher}" if publisher else ""))
    return r.head(n)
display(evidence("stateless"))
display(evidence("", status="NOT"))
display(evidence("buletin", publisher="IGI", n=8))
""")

md("## 31 · Scoring lab\n`lab(weights=..., thresholds=...)` recomputes the dimension score and category under your own weights and category cut-offs.")
code(r"""
def lab(weights=None, thresholds=(25, 50, 75), indicator_scores=None):
    s = scores if indicator_scores is None else pd.Series(indicator_scores)
    w = pd.Series(1.0, index=s.index) if weights is None else pd.Series(weights, dtype=float).reindex(s.index).fillna(0)
    v = float((w * s).sum() / w.sum()); t1, t2, t3 = thresholds
    c_ = "Very high" if v >= t3 else "High" if v >= t2 else "Low" if v >= t1 else "Very low"
    contrib = (w * s / w.sum()).round(1)
    print(f"score = {v:.1f} → {c_}   (thresholds {thresholds})")
    return pd.DataFrame({"indicator": [NAMES_D[k] for k in s.index], "score": s, "weight": w, "contribution": contrib})
display(lab())
display(lab(weights={"D1": 2, "D2": 2, "D3": .5, "D4": 1, "D5": 2, "D6": 1, "D7": 1}))
display(lab(thresholds=(30, 55, 80)))
""")

md("## 32 · Fix simulator\n`simulate([...fix ids...])` shows the profile after any subset of the fixes in §28.")
code(r"""
def simulate(fix_ids, base=BASE, plot=True):
    after, parts = score_state(apply(fix_ids, base)); before, bparts = score_state(base)
    print(f"{before:.1f} ({cat(before)}) → {after:.1f} ({cat(after)}) with {', '.join(fix_ids) or 'no fixes'}")
    df = pd.DataFrame({"today": bparts, "after": parts}); df["change"] = df.after - df.today
    if plot:
        fig, ax = plt.subplots(figsize=(9, 2.6)); x_ = np.arange(7)
        ax.bar(x_ - .2, df.today, .4, color=GREY, label="today"); ax.bar(x_ + .2, df.after, .4, color=GREEN, label="after")
        ax.set_xticks(x_); ax.set_xticklabels(df.index); ax.legend(); ax.set_title(f"Fixes {', '.join(fix_ids)}"); plt.show()
    return df
# the three cheapest, documentation-only fixes
display(simulate(["F05", "F06", "F10"]))
# minimum set of fixes that reaches "very high" (greedy search)
chosen = []
while score_state(apply(chosen))[0] < 75 and len(chosen) < len(FIXES):
    chosen.append(max((f for f in FIXES if f not in chosen), key=lambda f: score_state(apply(chosen + [f]))[0]))
print(f"greedy path to 'very high' (≥75): {chosen} → {score_state(apply(chosen))[0]}")
""")

md(r"""
## 33 · Self-assessment for any country

The app's *Assess a country* form, as a function. Fill the blank `analysis/input/TEMPLATE_coding_sheet.csv` (one row per statistic × channel, `level(0-3)`), then pass it with your D3–D7 answers. The function returns the profile, category, and **ranked gaps**: each item not yet at its maximum, with the points gained by fixing it.

It uses the v1 engine. Below it is run on Romania, which reproduces the v1 baseline of 49.8, and on a hypothetical country to show the output.
""")
code(r"""
def assess(coding_sheet, lag_days, regularity, dims, meta, coherence_points, find, name="country"):
    cs_ = coding_sheet.copy()
    lvl = "level(0-3)" if "level(0-3)" in cs_ else "level"
    cs_[lvl] = pd.to_numeric(cs_[lvl], errors="coerce").fillna(0).astype(int)
    if "applies(yes/no)" in cs_: cs_ = cs_[cs_["applies(yes/no)"].fillna("yes").str.lower().ne("no")]
    if "channel_type" in cs_: cs_ = cs_[cs_.channel_type.fillna("national").eq("national")]
    core = cs_.groupby("stat_id")[lvl].apply(list).to_dict()
    st = {"core": core, "lag_days": lag_days, "regularity": regularity, "dims": dict(dims), "meta": dict(meta), "coh": list(coherence_points), "find": dict(find)}
    total, parts = score_state(st)
    gaps = []
    for s, levels in core.items():
        if max(levels) < 3:
            t = copy.deepcopy(st); t["core"][s][int(np.argmax(levels))] = 3; gaps.append(("D1/D2", f"{s}: publish as full open data", score_state(t)[0] - total))
    for grp, lab_ in [("dims", "D4"), ("meta", "D5"), ("find", "D7")]:
        for k, v in st[grp].items():
            if v < 1: t = copy.deepcopy(st); t[grp][k] = 1; gaps.append((lab_, k, score_state(t)[0] - total))
    for i, v in enumerate(st["coh"]):
        if v < 1: t = copy.deepcopy(st); t["coh"][i] = 1; gaps.append(("D6", f"cross-check #{i + 1}", score_state(t)[0] - total))
    if lag_days > 30: t = copy.deepcopy(st); t["lag_days"] = 30; gaps.append(("D3", "publish within 30 days", score_state(t)[0] - total))
    if regularity < 1: t = copy.deepcopy(st); t["regularity"] = 1; gaps.append(("D3", "publish every period", score_state(t)[0] - total))
    g = pd.DataFrame(gaps, columns=["indicator", "gap", "gain (points)"]).sort_values("gain (points)", ascending=False).round(1).reset_index(drop=True); g.index += 1
    print(f"{name}: {total:.1f} → {cat(total)} · " + " · ".join(f"{k} {v:.0f}" for k, v in parts.items()))
    return parts, g
cs_ro = cs[cs.channel.isin(NATIONAL)]
_, gaps_ro = assess(cs_ro, med_lag, regularity, dims, meta, coh.puncte, find, name="Romania")
display(gaps_ro.head(10))

tpl = pd.read_csv(ROOT / "analysis/input/TEMPLATE_coding_sheet.csv")
demo = tpl.copy(); demo["applies(yes/no)"] = "yes"
demo["level(0-3)"] = [RNG.choice([0, 1, 2, 3], p=[.3, .2, .2, .3]) for _ in range(len(demo))]   # hypothetical answers
parts_x, gaps_x = assess(demo, lag_days=75, regularity=.6, dims={"sex": 1, "age": 1, "citizenship": 1, "location": 0, "disability": 0},
                         meta={k: 1 for k in meta} | {"method / contact": .5}, coherence_points=[1, 1, .5, 0], find={k: .5 for k in find}, name="Hypothetical country X")
display(gaps_x.head(8))
""")

md("## 34 · Country comparator\n`compare(*countries)` puts any countries side by side on everything measured automatically: portal profile, Eurostat timeliness, TP-stock behaviour, and the World Bank SPI.")
code(r"""
def compare(*countries):
    cols = {}
    for c_ in countries:
        r = {}
        if c_ in PF.index:
            p_ = PF.loc[c_]; r.update({"datasets on portal": p_.seturi, "D1 coverage": round(p_.acoperire_statistici_baza * 100, 0), "D2 open %": round(p_.pondere_machine_readable * 100, 0),
                                       "D3 recency": p_.actualitate_scor, "D5 MQA≥good %": p_.MQA_median_pct, "NSO publishes": p_.institutul_de_statistica_publica})
        if c_ in T3.index: r.update({"Eurostat lag, applications (months)": T3.loc[c_, "decalaj_luni_cereri"], "Eurostat lag, TP (months)": T3.loc[c_, "decalaj_luni_PT"]})
        if c_ in C_.index: r.update({"TP: share of falls": round(C_.loc[c_, "share of falls"], 2), "TP: exit rate": round(C_.loc[c_, "exit rate"], 3), "TP cluster": int(C_.loc[c_, "cluster"])})
        if c_ in V_.index: r.update({"IncNav automated": round(V_.loc[c_, "compozit"], 1), "SPI overall": round(V_.loc[c_, "IQ.SPI.OVRL"], 1)})
        cols[c_] = r
    df = pd.DataFrame(cols)
    num = df.loc[[i for i in ["D1 coverage", "D2 open %", "D3 recency", "D5 MQA≥good %"] if i in df.index]].apply(pd.to_numeric, errors="coerce")
    if len(num):
        fig, ax = plt.subplots(figsize=(9, 2.8)); num.plot.bar(ax=ax, rot=0, color=[ORANGE if c_ == "RO" else col for c_, col in zip(num.columns, [BLUE, GREEN, PURPLE, YELLOW, GREY, RED, BLUE, GREEN])]); ax.set_ylim(0, 105); ax.set_title(f"Portal profile: {', '.join(countries)}"); plt.show()
    return df
display(compare("RO", "PL", "BG", "HU", "DE"))
""")

md("## 35 · The interactive app\nThe same results as a web app: score gauge with a today/after-fixes toggle, ranked fixes, evidence explorer, scoring lab, comparator and self-assessment. Online: https://claude.ai/artifact/7GRWWUyLRga6uwRNKGe5ef · local file: `analysis/app/index.html`.")
code(r"""
IFrame("../analysis/app/index.html", width="100%", height=700)
""")

# =================================================================================================
md("---\n# Part VIII · Closing")
md(r"""
## 36 · Withdrawn claims, limitations, replication

**Claims we withdrew after testing**

| Claim | Why it was withdrawn | § |
|---|---|---|
| The temporary-protection series is cumulative | exits are significant | 8 |
| Publication became faster after 2024 | not significant | 11 |
| INS publishes nothing on these populations | the census publishes stateless persons | 9 |
| National PDFs are less accessible | they are as good or better | 24 |
| Recognition rose within citizenships | artefact of a top-10 cut and over-dispersion | 16 |
| The change-point is stable up to 4× the penalty | it holds only up to 2× | 7 |
| The 2026–2030 strategy names sources far less often than the 2021–2024 one (56% vs 8%) | the rule counted “Responsabil: MAI prin IGI” as a source (second coding, κ = 0) | 29 |

**Limitations**
- Coding levels 1–2 involves judgement; partial codes are varied in the Monte Carlo.
- The second coder for the NLP validation (40 figures) and the Data Use sample (50 sentences) was an AI-assisted pass (Claude), not a second human. Agreement on year (κ = 1.0) and audit decision (κ = 0.66) is good. Agreement on “value correct” is low (κ = 0.25) because the two coders read that criterion differently. A human coder on a fresh sample remains the recommended check.
- Samples are small (22 months, 27 monthly files, 4 years). We use exact and non-parametric tests.
- Portal coverage differs by country: 8 of 31 countries have no relevant dataset on data.europa.eu.
- Eurostat values are rounded and may be revised after the access date.
- Ukrainian citizenship is never used as a proxy for protection status.

**Applying it to another country:** see §33, then `deliverables/4_REPLICATION.md`.
1. List the applicable EGRISS core statistics.
2. Map the national channels.
3. Code each statistic per channel in `analysis/input/TEMPLATE_coding_sheet.csv`, with two coders and Cohen's κ.
4. Harvest release dates from the national CKAN portal.
5. Cross-check figures with Eurostat or the UNHCR Refugee Data Finder (RDF).
6. Run `analysis/pipeline.py`, then this notebook.

**Reproduce everything**
```bash
bash run_all.sh
```
Python 3.12.10 (the only version tested), packages pinned in `analysis/requirements-lock-py312-windows.txt`, seed 2026.
""")

nb = nbf.v4.new_notebook(cells=cells, metadata={"kernelspec": {"name": "incnav-venv", "display_name": "IncNav (analysis/.venv)", "language": "python"},
                                                 "language_info": {"name": "python"}})
os.makedirs(os.path.join(ROOT, "notebooks"), exist_ok=True)
path = os.path.join(ROOT, "notebooks", "IncNav_Dissemination_Romania.ipynb")
try:
    NotebookClient(nb, timeout=1800, kernel_name="incnav-venv", resources={"metadata": {"path": os.path.join(ROOT, "notebooks")}}).execute()
finally:
    nbf.write(nb, path)
print("written and executed:", path)
