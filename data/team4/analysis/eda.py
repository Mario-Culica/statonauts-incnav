"""EDA + statistical tests on Eurostat data for Romania (2022–2026).

Run: analysis/.venv/bin/python analysis/eda.py
Outputs: analysis/eda/*.png, *.csv, eda_rezultate.json

E1  Asylum applications over time and their composition by citizenship
E2  Change in composition by year: chi-square, Cramér's V, standardised residuals, HHI
E3  Demographic structure (sex, minors): Cochran–Armitage trend, Wilson CI
E4  Subsequent applications vs first applications
E5  Decisions: recognition rate by quarter and by citizenship; binomial GLM
E6  Pending cases (backlog): stock / monthly flow ratio, Theil–Sen trend
E7  Temporary protection: composition by sex and age, share of UA citizens
E8  Seasonality: STL decomposition, Kruskal–Wallis by month
E9  Quality of the disseminated data: rounding, additivity (parts ≠ total)
E10 TP stock vs the cumulative count reported by IGI (comparison at fixed dates)
"""
import json, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.stats.proportion import proportion_confint
from statsmodels.tsa.seasonal import STL

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
OUT = "analysis/eda"
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e6eaec", "grid.linewidth": .8, "axes.edgecolor": "#8a959b",
                     "axes.titleweight": "bold", "axes.titlesize": 11, "figure.dpi": 150, "savefig.bbox": "tight"})
PAL = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"]
GREY = "#a9b3b8"
R = {}
AGG = {"TOTAL", "EXT_EU27_2020", "EU27_2020", "UNK", "RNC", "UK_OCT"}
NAMES = {"UA": "Ucraina", "SY": "Siria", "BD": "Bangladesh", "PK": "Pakistan", "IN": "India", "NP": "Nepal", "AF": "Afganistan",
         "IQ": "Irak", "LK": "Sri Lanka", "TR": "Turcia", "SO": "Somalia", "EG": "Egipt", "PS": "Palestina", "SD": "Sudan",
         "ET": "Etiopia", "MA": "Maroc", "VN": "Vietnam", "IR": "Iran", "RU": "Rusia", "MD": "Rep. Moldova", "STLS": "Apatrizi"}
nm = lambda c: NAMES.get(c, c)
# chart labels only (NAMES above stays: it feeds JSON keys)
NAMES_EN = {"UA": "Ukraine", "SY": "Syria", "BD": "Bangladesh", "PK": "Pakistan", "IN": "India", "NP": "Nepal", "AF": "Afghanistan",
            "IQ": "Iraq", "LK": "Sri Lanka", "TR": "Türkiye", "SO": "Somalia", "EG": "Egypt", "PS": "Palestine", "SD": "Sudan",
            "ET": "Ethiopia", "MA": "Morocco", "VN": "Viet Nam", "IR": "Iran", "RU": "Russia", "MD": "Rep. of Moldova", "STLS": "Stateless",
            "Altele": "Other"}
nm_en = lambda c: NAMES_EN.get(c, c)


def save(fig, name):
    fig.savefig(f"{OUT}/{name}")
    plt.close(fig)


def wilson(k, n):
    lo, hi = proportion_confint(k, n, alpha=.05, method="wilson")
    return float(lo), float(hi)


def cramers_v(tab):
    chi2, p, dof, exp = stats.chi2_contingency(tab)
    n = tab.sum()
    r, k = tab.shape
    return chi2, p, dof, np.sqrt(chi2 / (n * (min(r, k) - 1))), exp


# ------------------------------------------------------------------ loading
app = pd.read_csv("eurostat_RO/migr_asyappctzm_RO_linear.csv", usecols=["citizen", "sex", "applicant", "age", "TIME_PERIOD", "OBS_VALUE"])
app["date"] = pd.to_datetime(app.TIME_PERIOD)
app["year"] = app.date.dt.year
dec = pd.read_csv("eurostat_RO/migr_asydcfstq_RO_linear.csv", usecols=["citizen", "sex", "age", "decision", "TIME_PERIOD", "OBS_VALUE"])
tp = pd.read_csv("eurostat_RO/migr_asytpsm_RO_linear.csv", usecols=["citizen", "sex", "age", "TIME_PERIOD", "OBS_VALUE"])
pen = pd.read_csv("eurostat_RO/migr_asypenctzm_RO_linear.csv", usecols=["citizen", "sex", "age", "TIME_PERIOD", "OBS_VALUE"])

A = app[(app.sex == "T") & (app.age == "TOTAL") & (app.applicant == "TOTAL")]
tot_m = A[A.citizen == "TOTAL"].set_index("date").OBS_VALUE.sort_index()
cit = A[~A.citizen.isin(AGG)]

# ------------------------------------------------------------------ E1 trend + composition
top = cit.groupby("citizen").OBS_VALUE.sum().nlargest(7).index.tolist()
piv = cit.assign(c=np.where(cit.citizen.isin(top), cit.citizen, "Altele")).pivot_table(index="date", columns="c", values="OBS_VALUE", aggfunc="sum").fillna(0)
piv = piv[top + ["Altele"]]
fig, ax = plt.subplots(figsize=(11, 4.2))
ax.stackplot(piv.index, piv.T.values, labels=[nm_en(c) for c in piv.columns], colors=PAL[:7] + [GREY], alpha=.9)
ax.set_title("E1. Monthly asylum applications, Romania, by citizenship (Eurostat)"); ax.set_ylabel("applications / month")
ax.legend(ncol=8, frameon=False, fontsize=8, loc="upper center", bbox_to_anchor=(.5, -.08))
save(fig, "E1_cereri_cetatenii.png")
R["E1"] = {"total_2022_2026": int(tot_m.sum()), "pe_an": {int(k): int(v) for k, v in tot_m.groupby(tot_m.index.year).sum().items()},
           "top7": {nm(c): int(cit[cit.citizen == c].OBS_VALUE.sum()) for c in top},
           "maxim_lunar": [str(tot_m.idxmax().date()), int(tot_m.max())]}

# ------------------------------------------------------------------ E2 composition by year: chi-square
top10 = cit.groupby("citizen").OBS_VALUE.sum().nlargest(10).index
ct = cit.assign(c=np.where(cit.citizen.isin(top10), cit.citizen, "Altele")).pivot_table(index="year", columns="c", values="OBS_VALUE", aggfunc="sum").fillna(0)
chi2, p, dof, V, exp = cramers_v(ct.values)
resid = (ct.values - exp) / np.sqrt(exp)
hhi = {int(y): float(((g.groupby("citizen").OBS_VALUE.sum() / g.OBS_VALUE.sum()) ** 2).sum()) for y, g in cit.groupby("year")}
R["E2"] = {"chi2": float(chi2), "df": int(dof), "p": float(p), "cramers_V": float(V), "HHI_pe_an": hhi,
           "nr_cetatenii_cu_cereri_pe_an": {int(y): int((g.groupby("citizen").OBS_VALUE.sum() > 0).sum()) for y, g in cit.groupby("year")}}
fig, ax = plt.subplots(1, 2, figsize=(12, 4.2), gridspec_kw={"width_ratios": [1.6, 1]})
im = ax[0].imshow(resid, cmap="RdBu_r", vmin=-30, vmax=30, aspect="auto")
ax[0].set_xticks(range(ct.shape[1])); ax[0].set_xticklabels([nm_en(c) for c in ct.columns], rotation=45, ha="right")
ax[0].set_yticks(range(ct.shape[0])); ax[0].set_yticklabels(ct.index)
ax[0].grid(False); plt.colorbar(im, ax=ax[0], label="standardised residual")
ax[0].set_title(f"E2. Year × citizenship: χ²={chi2:,.0f}, df={dof}, Cramér's V={V:.2f}")
ax[1].plot(list(hhi), list(hhi.values()), "o-", color=PAL[0]); ax[1].set_title("Concentration (HHI) across citizenships"); ax[1].set_ylabel("HHI (1 = a single citizenship)")
save(fig, "E2_compozitie_chi2.png")

# ------------------------------------------------------------------ E3 demografie
S = app[(app.citizen == "TOTAL") & (app.applicant == "TOTAL")]
sex_y = S[S.age == "TOTAL"].pivot_table(index="year", columns="sex", values="OBS_VALUE", aggfunc="sum")
age_y = S[S.sex == "T"].pivot_table(index="year", columns="age", values="OBS_VALUE", aggfunc="sum")
fem = sex_y["F"] / (sex_y["F"] + sex_y["M"])
minors = age_y["Y_LT18"] / age_y["TOTAL"]
# Cochran–Armitage test for trend in proportions (standard implementation)


def cochran_armitage(k, n, x):
    k, n, x = map(np.asarray, (k, n, x))
    p = k.sum() / n.sum()
    T = np.sum(x * (k - n * p))
    var = p * (1 - p) * (np.sum(n * x ** 2) - np.sum(n * x) ** 2 / n.sum())
    z = T / np.sqrt(var)
    return float(z), float(2 * stats.norm.sf(abs(z)))


yrs = sex_y.index.values
zf, pf = cochran_armitage(sex_y["F"].values, (sex_y["F"] + sex_y["M"]).values, yrs)
zm, pm = cochran_armitage(age_y["Y_LT18"].values, age_y["TOTAL"].values, yrs)
R["E3"] = {"pondere_femei": {int(y): float(v) for y, v in fem.items()}, "trend_femei_z": zf, "trend_femei_p": pf,
           "pondere_minori": {int(y): float(v) for y, v in minors.items()}, "trend_minori_z": zm, "trend_minori_p": pm}
fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
for a_, ser, kk, nn, lab, col in ((ax[0], fem, sex_y["F"], sex_y["F"] + sex_y["M"], "women", PAL[4]), (ax[1], minors, age_y["Y_LT18"], age_y["TOTAL"], "minors (<18)", PAL[2])):
    ci = np.array([wilson(min(k, n), n) for k, n in zip(kk, nn)])
    a_.errorbar(ser.index, ser.values * 100, yerr=[np.clip((ser.values - ci[:, 0]) * 100, 0, None), np.clip((ci[:, 1] - ser.values) * 100, 0, None)], fmt="o-", color=col, capsize=3)
    a_.set_ylabel(f"% {lab} among applicants"); a_.set_xticks(ser.index)
ax[0].set_title(f"E3. Share of women (Cochran–Armitage z={zf:.1f}, p={pf:.1e})")
ax[1].set_title(f"Share of minors (z={zm:.1f}, p={pm:.1e})")
save(fig, "E3_demografie.png")

# ------------------------------------------------------------------ E4 cereri ulterioare
F = app[(app.citizen == "TOTAL") & (app.sex == "T") & (app.age == "TOTAL")].pivot_table(index="year", columns="applicant", values="OBS_VALUE", aggfunc="sum")
R["E4"] = {"pondere_ulterioare": {int(y): float(r["SSEQ"] / r["TOTAL"]) if r["TOTAL"] else 0 for y, r in F.iterrows()},
           "ulterioare_total": int(F["SSEQ"].sum()), "prima_total": int(F["FRST"].sum())}

# ------------------------------------------------------------------ E5 decisions and recognition rate
D = dec[(dec.sex == "T") & (dec.age == "TOTAL")]
Dt = D[D.citizen == "TOTAL"].pivot_table(index="TIME_PERIOD", columns="decision", values="OBS_VALUE")
Dt["rr"] = Dt["POS"] / Dt["TOTAL"]
ci = np.array([wilson(min(p_, t_), t_) for p_, t_ in zip(Dt.POS, Dt.TOTAL)])
Dc = D[~D.citizen.isin(AGG)].pivot_table(index="citizen", columns="decision", values="OBS_VALUE", aggfunc="sum").fillna(0)
Dc = Dc[Dc.TOTAL >= 100].sort_values("TOTAL", ascending=False)
Dc["rr"] = Dc.POS / Dc.TOTAL
Dc["rfg_share_of_pos"] = Dc.POS_RFG / Dc.POS.replace(0, np.nan)
# quasi-binomial GLM (over-dispersion): recognition rate ~ citizenship + year, ALL citizenships with >=100 decisions
# (a top-10 cut is unstable: SD and LK have the same volume, 330, but rates of 67% vs 0%)
_d = D[~D.citizen.isin(AGG | {"STLS"}) & D.decision.isin(["TOTAL", "POS"])].pivot_table(index=["citizen", "TIME_PERIOD"], columns="decision", values="OBS_VALUE").reset_index().fillna(0)
_keep = _d.groupby("citizen").TOTAL.sum(); _keep = _keep[_keep >= 100].index
glm_df = _d[_d.citizen.isin(_keep) & (_d.TOTAL > 0)].assign(year=lambda x: x.TIME_PERIOD.str[:4].astype(int),
                                                           pos=lambda x: x.POS.clip(upper=x.TOTAL), neg=lambda x: x.TOTAL - x.POS.clip(upper=x.TOTAL),
                                                           cit=lambda x: x.citizen)
glm = smf.glm("pos + neg ~ C(cit) + year", data=glm_df, family=sm.families.Binomial()).fit(scale="X2")
null = smf.glm("pos + neg ~ year", data=glm_df, family=sm.families.Binomial()).fit(scale="X2")
lr = 2 * (glm.llf - null.llf)
lr_df = glm.df_model - null.df_model
chi2r, pr, dofr, Vr, _ = cramers_v(Dc.loc[Dc.index[:10], ["POS"]].assign(NEG=Dc.TOTAL - Dc.POS).values)
R["E5"] = {"rata_recunoastere_trimestrial": {k: float(v) for k, v in Dt.rr.items()},
           "rata_globala": float(Dt.POS.sum() / Dt.TOTAL.sum()),
           "pe_cetatenie_top": {nm(c): {"decizii": int(r.TOTAL), "rr": float(r.rr), "statut_refugiat_din_pozitive": None if np.isnan(r.rfg_share_of_pos) else float(r.rfg_share_of_pos)} for c, r in Dc.head(12).iterrows()},
           "chi2_cetatenie": float(chi2r), "p_chi2": float(pr), "V_cramer": float(Vr),
           "GLM_LR_cetatenie": float(lr), "GLM_df": float(lr_df), "GLM_p": float(stats.chi2.sf(lr, lr_df)),
           "GLM_coef_an": float(glm.params["year"]), "GLM_an_OR": float(np.exp(glm.params["year"])), "GLM_an_p": float(glm.pvalues["year"]),
           "GLM_an_OR_CI95": np.exp(glm.conf_int().loc["year"]).tolist(), "GLM_dispersie": float(glm.scale), "GLM_n_cetatenii": int(len(_keep))}
fig, ax = plt.subplots(1, 3, figsize=(15, 4.2), gridspec_kw={"width_ratios": [1.2, 1, 1.1], "wspace": .55})
xq = np.arange(len(Dt))
ax[0].bar(xq, Dt.POS_RFG, color=PAL[0], label="refugee status")
ax[0].bar(xq, Dt.POS_SPROT, bottom=Dt.POS_RFG, color=PAL[2], label="subsidiary protection")
ax[0].bar(xq, Dt.NEG, bottom=Dt.POS_RFG + Dt.POS_SPROT, color=GREY, label="rejections")
ax[0].set_xticks(xq[::2]); ax[0].set_xticklabels(Dt.index[::2], rotation=45); ax[0].set_title("E5. First-instance decisions by quarter"); ax[0].legend(frameon=False, fontsize=8, loc="upper right")
ax[1].plot(xq, Dt.rr * 100, color=PAL[1], marker="o", ms=3); ax[1].fill_between(xq, ci[:, 0] * 100, ci[:, 1] * 100, color=PAL[1], alpha=.15)
ax[1].set_ylim(0, 100); ax[1].set_ylabel("% positive decisions (95% CI)"); ax[1].set_xticks(xq[::2]); ax[1].set_xticklabels(Dt.index[::2], rotation=45)
ax[1].set_title(f"Recognition rate (GLM: OR/year={np.exp(glm.params['year']):.2f})")
top_rr = Dc.head(12).sort_values("rr")
ci2 = np.array([wilson(min(p_, t_), t_) for p_, t_ in zip(top_rr.POS, top_rr.TOTAL)])
ax[2].barh([f"{nm_en(c)} (n={int(t_)})" for c, t_ in zip(top_rr.index, top_rr.TOTAL)], top_rr.rr * 100,
           xerr=[np.clip((top_rr.rr.clip(upper=1) - ci2[:, 0]) * 100, 0, None), np.clip((ci2[:, 1] - top_rr.rr.clip(upper=1)) * 100, 0, None)], color=PAL[0], capsize=3, height=.6)
ax[2].set_xlabel("% positive decisions (95% CI)"); ax[2].set_title(f"By citizenship (Cramér's V={Vr:.2f})")
save(fig, "E5_decizii_recunoastere.png")

# ------------------------------------------------------------------ E6 backlog
P = pen[(pen.citizen == "TOTAL") & (pen.sex == "T") & (pen.age == "TOTAL")].assign(date=lambda d: pd.to_datetime(d.TIME_PERIOD)).set_index("date").OBS_VALUE.sort_index()
flow12 = tot_m.rolling(12, min_periods=6).mean()
ratio = (P / flow12).dropna()
ts = stats.theilslopes(ratio.values, np.arange(len(ratio)))
kt = stats.kendalltau(np.arange(len(ratio)), ratio.values)
R["E6"] = {"cereri_in_curs_ultima": [str(P.index[-1].date()), int(P.iloc[-1])], "cereri_in_curs_prima": [str(P.index[0].date()), int(P.iloc[0])],
           "luni_de_flux_in_backlog_prima": float(ratio.iloc[0]), "luni_de_flux_in_backlog_ultima": float(ratio.iloc[-1]),
           "theil_sen_panta_pe_luna": float(ts.slope), "kendall_tau": float(kt.statistic), "kendall_p": float(kt.pvalue)}
fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
ax[0].plot(P.index, P.values, color=PAL[0], label="pending applications (stock)"); ax[0].plot(tot_m.index, tot_m.values, color=PAL[1], label="new applications (monthly flow)")
ax[0].legend(frameon=False); ax[0].set_title("E6. Pending vs new applications")
ax[1].plot(ratio.index, ratio.values, color=PAL[2]); ax[1].set_ylabel("months of inflow equal to the stock")
ax[1].set_title(f"Relative backlog (Kendall τ={kt.statistic:.2f}, p={kt.pvalue:.1e})")
save(fig, "E6_backlog.png")

# ------------------------------------------------------------------ E7 temporary protection – structure
T_ = tp[tp.citizen == "TOTAL"]
tsx = T_[T_.age == "TOTAL"].pivot_table(index="TIME_PERIOD", columns="sex", values="OBS_VALUE")
tag = T_[T_.sex == "T"].pivot_table(index="TIME_PERIOD", columns="age", values="OBS_VALUE")
ua_share = tp[(tp.sex == "T") & (tp.age == "TOTAL") & (tp.citizen == "UA")].set_index("TIME_PERIOD").OBS_VALUE / tsx["T"]
R["E7"] = {"femei_pct_ultima": float(tsx["F"].iloc[-1] / tsx["T"].iloc[-1]), "minori_pct_ultima": float(tag["Y_LT18"].iloc[-1] / tag["TOTAL"].iloc[-1]),
           "barbati_18_64_pct_ultima": None, "ua_pct_ultima": float(ua_share.iloc[-1]),
           "femei_pct_prima": float(tsx["F"].iloc[0] / tsx["T"].iloc[0]), "minori_pct_prima": float(tag["Y_LT18"].iloc[0] / tag["TOTAL"].iloc[0])}
male_adult = None
fig, ax = plt.subplots(figsize=(11, 3.8))
idx = pd.to_datetime(tsx.index)
ax.plot(idx, tsx["F"] / tsx["T"] * 100, color=PAL[4], label="% women")
ax.plot(idx, tag["Y_LT18"] / tag["TOTAL"] * 100, color=PAL[2], label="% minors")
ax.plot(idx, ua_share.reindex(tsx.index).values * 100, color=PAL[0], label="% UA citizens")
ax.set_ylim(0, 105); ax.legend(frameon=False); ax.set_title("E7. Profile of temporary protection beneficiaries (Eurostat)")
save(fig, "E7_PT_structura.png")

# ------------------------------------------------------------------ E8 seasonality (STL on log)
y = np.log1p(tot_m.asfreq("MS"))
stl = STL(y, period=12, robust=True).fit()
resid_season = (y - stl.trend)
kw = stats.kruskal(*[resid_season[resid_season.index.month == m].values for m in range(1, 13)])
strength_season = max(0, 1 - np.var(stl.resid) / np.var(stl.resid + stl.seasonal))
strength_trend = max(0, 1 - np.var(stl.resid) / np.var(stl.resid + stl.trend))
R["E8"] = {"forta_sezonalitate": float(strength_season), "forta_trend": float(strength_trend), "kruskal_H": float(kw.statistic), "kruskal_p": float(kw.pvalue)}
fig, ax = plt.subplots(3, 1, figsize=(11, 6), sharex=True)
ax[0].plot(y.index, np.expm1(y), color=PAL[0]); ax[0].set_title(f"E8. STL: trend (F_T={strength_trend:.2f}) and seasonality (F_S={strength_season:.2f}), Kruskal p={kw.pvalue:.2f}")
ax[1].plot(y.index, np.expm1(stl.trend), color=PAL[1]); ax[1].set_ylabel("trend")
ax[2].bar(y.index, stl.seasonal, width=20, color=PAL[2]); ax[2].set_ylabel("seasonal (log)")
save(fig, "E8_STL.png")

# ------------------------------------------------------------------ E9 data quality: rounding and additivity
mult5 = float((app.OBS_VALUE % 5 == 0).mean())
At = app[(app.age == "TOTAL") & (app.applicant == "TOTAL")]
sx = At.pivot_table(index=["citizen", "TIME_PERIOD"], columns="sex", values="OBS_VALUE", aggfunc="sum")
sx["gap"] = sx["T"] - (sx["F"] + sx["M"] + sx["UNK"])
ag = app[(app.sex == "T") & (app.applicant == "TOTAL")].pivot_table(index=["citizen", "TIME_PERIOD"], columns="age", values="OBS_VALUE", aggfunc="sum")
ag["gap"] = ag["TOTAL"] - ag[["Y_LT14", "Y14-17", "Y18-34", "Y35-64", "Y_GE65", "UNK"]].sum(axis=1)
cs = A[~A.citizen.isin(AGG | {"STLS"})].groupby("TIME_PERIOD").OBS_VALUE.sum()
cgap = (A[A.citizen == "TOTAL"].set_index("TIME_PERIOD").OBS_VALUE - cs - A[A.citizen.isin({"STLS", "UNK", "RNC"})].groupby("TIME_PERIOD").OBS_VALUE.sum().reindex(cs.index).fillna(0))
nz_sx = sx[sx["T"] > 0]
R["E9"] = {"valori_multiplu_5": mult5, "celule_zero_pct": float((app.OBS_VALUE == 0).mean()),
           "sex_neaditiv_pct": float((nz_sx.gap != 0).mean()), "sex_gap_max": int(nz_sx.gap.abs().max()),
           "varsta_neaditiv_pct": float((ag[ag.TOTAL > 0].gap != 0).mean()), "varsta_gap_max": int(ag.gap.abs().max()),
           "cetatenii_luni_neaditive_pct": float((cgap != 0).mean()), "cetatenii_gap_max_lunar": int(cgap.abs().max()),
           "rotunjire_total_2025_dif_IGI": "vezi H4"}
fig, ax = plt.subplots(1, 3, figsize=(12, 3.4))
for a_, g, t_ in ((ax[0], nz_sx.gap, "T − (F+M+UNK)"), (ax[1], ag[ag.TOTAL > 0].gap, "Total − Σ age groups"), (ax[2], cgap, "Total − Σ citizenships (monthly)")):
    vc = g.value_counts().sort_index()
    a_.bar(vc.index.astype(int), vc.values, width=3.5, color=PAL[0]); a_.set_title(t_, fontsize=10); a_.set_xlabel("difference (persons)")
fig.suptitle("E9. The published tables do not add up (effect of rounding to 5)", fontweight="bold", y=1.04)
save(fig, "E9_aditivitate.png")

# ------------------------------------------------------------------ E10 stoc PT Eurostat vs cumulul IGI
ua_stock = tp[(tp.sex == "T") & (tp.age == "TOTAL") & (tp.citizen == "UA")].set_index("TIME_PERIOD").OBS_VALUE
R["E10"] = {"IGI_14_sep_2026_total_cumulat": 223808, "IGI_14_sep_2026_UA_cumulat": 220881,
            "Eurostat_stoc_total_aug_2026": int(tsx["T"].get("2026-08")), "Eurostat_stoc_total_sep_2026": int(tsx["T"].get("2026-09")),
            "Eurostat_stoc_UA_aug_2026": int(ua_stock.get("2026-08")), "Eurostat_stoc_UA_sep_2026": int(ua_stock.get("2026-09")),
            "IGI_dec_2025_emise_cumulat": 201890, "Eurostat_stoc_dec_2025": int(tsx["T"].get("2025-12")),
            "nota": "Un stoc la final de lună nu poate depăși cumulul înregistrărilor de la începutul conflictului dacă ambele măsoară același univers."}
json.dump(R, open(f"{OUT}/eda_rezultate.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=float)
for k, v in R.items():
    print(k, json.dumps(v, ensure_ascii=False, default=float)[:700])
