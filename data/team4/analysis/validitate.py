"""Validity of the indicators: do they measure what they claim? (criterion 1 of the scoring sheet)

Convergent validity: our automated cross-country score for FDP dissemination should correlate POSITIVELY,
  but not perfectly, with the general performance of the statistical system (World Bank SPI, pillar 2 "data services").
Discriminant validity: the correlation should be weaker with pillars unrelated to dissemination
  (pillar 4 "data sources") than with pillar 2.
IncNav added value: countries with a strong general statistical system can still disseminate poorly for
  displaced persons – exactly what SPI does not see.
Run: analysis/.venv/bin/python analysis/validitate.py   (after analysis/comparatie_tari.py)
"""
import csv, json, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
OUT = "analysis/validitate"
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e6eaec", "axes.titleweight": "bold", "axes.titlesize": 11,
                     "figure.dpi": 150, "savefig.bbox": "tight"})
RNG = np.random.default_rng(2026)
ISO = {"AT": "AUT", "BE": "BEL", "BG": "BGR", "HR": "HRV", "CY": "CYP", "CZ": "CZE", "DK": "DNK", "EE": "EST", "FI": "FIN", "FR": "FRA",
       "DE": "DEU", "EL": "GRC", "HU": "HUN", "IE": "IRL", "IT": "ITA", "LV": "LVA", "LT": "LTU", "LU": "LUX", "MT": "MLT", "NL": "NLD",
       "PL": "POL", "PT": "PRT", "RO": "ROU", "SK": "SVK", "SI": "SVN", "ES": "ESP", "SE": "SWE", "IS": "ISL", "LI": "LIE", "NO": "NOR", "CH": "CHE"}

P = pd.read_csv("analysis/tari/T2_profil_tari_portal.csv", index_col=0)
E = pd.read_csv("analysis/tari/T3_eurostat_actualitate_tari.csv", index_col=0)
spi = pd.read_csv("comparatie_tari/worldbank_SPI_31_tari_accesat_2026-11-24.csv")
spi = spi[spi.an == spi[spi.valoare.notna()].an.max()].pivot_table(index="iso3", columns="indicator", values="valoare")
an_spi = int(pd.read_csv("comparatie_tari/worldbank_SPI_31_tari_accesat_2026-11-24.csv").query("valoare == valoare").an.max())

# automatic IncNav composite score (0–100): the mean of the available components; countries with no dataset get 0 on coverage
X = pd.DataFrame(index=P.index)
X["D1_acoperire"] = P.acoperire_statistici_baza * 100
X["D2_format"] = P.pondere_machine_readable * 100
X["D3_actualitate"] = P.actualitate_scor
X["D5_MQA"] = P.MQA_median_pct
X["NSO_publica"] = P.institutul_de_statistica_publica.astype(int)
X["compozit"] = X[["D1_acoperire", "D2_format", "D3_actualitate", "D5_MQA"]].mean(axis=1, skipna=True)
X.loc[P.seturi == 0, "compozit"] = 0.0
X["iso3"] = [ISO[c] for c in X.index]
D = X.join(spi, on="iso3").dropna(subset=["IQ.SPI.OVRL"])
D.to_csv(f"{OUT}/V1_tari_incnav_vs_SPI.csv")


def rho_ci(a, b, B=5000):
    a, b = np.asarray(a), np.asarray(b)
    r = stats.spearmanr(a, b)
    bs = []
    for _ in range(B):
        i = RNG.integers(0, len(a), len(a))
        if np.std(a[i]) > 0 and np.std(b[i]) > 0:
            bs.append(stats.spearmanr(a[i], b[i]).statistic)
    return float(r.statistic), float(r.pvalue), [float(x) for x in np.percentile(bs, [2.5, 97.5])]


R = {"an_SPI": an_spi, "n_tari": int(len(D))}
res = {}
for col, lab in [("IQ.SPI.PIL2", "SPI pilonul 2 – servicii de date (convergent)"), ("IQ.SPI.OVRL", "SPI general"),
                 ("IQ.SPI.PIL3", "SPI pilonul 3 – produse de date"), ("IQ.SPI.PIL4", "SPI pilonul 4 – surse de date (discriminant)"),
                 ("IQ.SPI.PIL1", "SPI pilonul 1 – utilizarea datelor")]:
    r, p, ci = rho_ci(D.compozit, D[col])
    res[col] = {"eticheta": lab, "rho": r, "p": p, "CI95_bootstrap": ci}
R["corelatii_compozit"] = res
# componente individuale vs pilonul 2
R["componente_vs_PIL2"] = {c: dict(zip(["rho", "p", "CI95"], rho_ci(D[c].fillna(0), D["IQ.SPI.PIL2"]))) for c in ["D1_acoperire", "D2_format", "D3_actualitate", "D5_MQA"]}
# NSO publishes vs SPI
a = D[D.NSO_publica == 1]["IQ.SPI.OVRL"]; b = D[D.NSO_publica == 0]["IQ.SPI.OVRL"]
mw = stats.mannwhitneyu(a, b, alternative="greater")
R["NSO_publica_vs_SPI"] = {"n_da": int(len(a)), "n_nu": int(len(b)), "median_SPI_da": float(a.median()), "median_SPI_nu": float(b.median()), "MW_p_unilateral": float(mw.pvalue)}
# added value: residuals – countries where FDP dissemination is well below what SPI would predict
fit = np.polyfit(D["IQ.SPI.PIL2"], D.compozit, 1)
D["rezidual"] = D.compozit - np.polyval(fit, D["IQ.SPI.PIL2"])
R["regresie_compozit_pe_PIL2"] = {"panta": float(fit[0]), "intercept": float(fit[1])}
R["RO"] = {"compozit": float(D.loc["RO", "compozit"]), "SPI_OVRL": float(D.loc["RO", "IQ.SPI.OVRL"]), "SPI_PIL2": float(D.loc["RO", "IQ.SPI.PIL2"]),
           "rezidual": float(D.loc["RO", "rezidual"]),
           "rang_SPI_OVRL": int((D["IQ.SPI.OVRL"] > D.loc["RO", "IQ.SPI.OVRL"]).sum() + 1),
           "rang_compozit": int((D.compozit > D.loc["RO", "compozit"]).sum() + 1)}
R["tari_SPI_peste_90_si_compozit_sub_25"] = D[(D["IQ.SPI.OVRL"] >= 90) & (D.compozit < 25)].index.tolist()
json.dump(R, open(f"{OUT}/validitate_rezultate.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

fig, ax = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1.3, 1], "wspace": .5})
ax[0].scatter(D["IQ.SPI.PIL2"], D.compozit, s=50, color="#2a78d6", alpha=.8, zorder=3)
for c, r in D.iterrows():
    ax[0].annotate(c, (r["IQ.SPI.PIL2"], r.compozit), xytext=(4, 3), textcoords="offset points", fontsize=8,
                   fontweight="bold" if c == "RO" else "normal", color="#eb6834" if c == "RO" else "#132029")
xx = np.linspace(D["IQ.SPI.PIL2"].min(), D["IQ.SPI.PIL2"].max(), 10)
ax[0].plot(xx, np.polyval(fit, xx), color="#8a959b", ls="--")
ax[0].set_xlabel(f"World Bank SPI – pillar 2, data services ({an_spi})"); ax[0].set_ylabel("automatic IncNav FDP dissemination score (0–100)")
c2 = res["IQ.SPI.PIL2"]
ax[0].set_title(f"V1. Convergent validity: ρ = {c2['rho']:.2f} [{c2['CI95_bootstrap'][0]:.2f}, {c2['CI95_bootstrap'][1]:.2f}]")
LAB_EN = {"IQ.SPI.PIL2": "pillar 2 – data services", "IQ.SPI.OVRL": "overall", "IQ.SPI.PIL3": "pillar 3 – data products",
          "IQ.SPI.PIL4": "pillar 4 – data sources", "IQ.SPI.PIL1": "pillar 1 – data use"}  # chart labels only (JSON keeps "eticheta")
labs = [LAB_EN[k] for k in res]
rv = [res[k]["rho"] for k in res]; lo = [res[k]["rho"] - res[k]["CI95_bootstrap"][0] for k in res]; hi = [res[k]["CI95_bootstrap"][1] - res[k]["rho"] for k in res]
ax[1].barh(labs, rv, xerr=[lo, hi], color=["#2a78d6", "#6da7ec", "#6da7ec", "#eb6834", "#6da7ec"], height=.55, capsize=3)
ax[1].axvline(0, color="#8a959b"); ax[1].set_xlabel("Spearman ρ with IncNav score\n(95% bootstrap CI)"); ax[1].set_title("Convergent vs discriminant")
fig.savefig(f"{OUT}/V1_validitate_SPI.png"); plt.close(fig)
print(json.dumps(R, ensure_ascii=False, indent=1)[:2500])
