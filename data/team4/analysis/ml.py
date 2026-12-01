"""Machine learning for the dissemination audit.

Run: analysis/.venv/bin/python analysis/ml.py
Outputs: analysis/ml/*.png, *.csv, ml_rezultate.json

M1  Change-point detection (PELT) in the relation between the IGI file and Eurostat
    → can an algorithm find the undocumented coverage change on its own? (validated on the known Jul–Aug 2026 break)
M2  Anomaly detection (Isolation Forest + robust MAD score) on the Eurostat citizenship × month matrix
    → automatic alerts for peaks that call for a methodological note
M3  Clustering of 31 countries by how they report the temporary-protection stock
    (KMeans with k chosen by silhouette, Ward, PCA) → where does Romania fit?
M4  Regimes in the monthly series of asylum applications (PELT on log) – context for the indicators
"""
import csv, json, os
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import ruptures as rpt
from scipy.cluster.hierarchy import dendrogram, linkage
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.ensemble import IsolationForest
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
OUT = "analysis/ml"
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e6eaec", "grid.linewidth": .8, "axes.edgecolor": "#8a959b",
                     "axes.titleweight": "bold", "axes.titlesize": 11, "figure.dpi": 150, "savefig.bbox": "tight"})
PAL = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"]
SEED = 2026
R = {}


def save(fig, name):
    fig.savefig(f"{OUT}/{name}")
    plt.close(fig)


RES = json.load(open("analysis/out/results.json", encoding="utf-8"))

# =========================================================================== M1 change point in the IGI–Eurostat relation
S = pd.DataFrame(RES["series_asylum"]).dropna()
S = S.set_index("month")
# 2D signal: log distance of the IGI file from each reference (0 = perfect match)
sig = np.column_stack([np.log1p(S.igi_ca) - np.log1p(S.es_ua), np.log1p(S.igi_ca) - np.log1p(S.es_total)])
n = len(sig)
sigma = np.median(np.abs(np.diff(sig, axis=0)), axis=0) / 0.6745 + 1e-6
pen = 2 * np.log(n) * sig.shape[1]  # BIC-like on standardised data
algo = rpt.Pelt(model="l2", min_size=1, jump=1).fit(sig / sigma)
bk = algo.predict(pen=pen)
segments = []
start = 0
for b in bk:
    seg = sig[start:b]
    segments.append({"de_la": S.index[start], "pana_la": S.index[b - 1], "luni": b - start,
                     "media_log_IGI_minus_UA": float(seg[:, 0].mean()), "media_log_IGI_minus_total": float(seg[:, 1].mean()),
                     "interpretare": "IGI ≈ ucraineni" if abs(seg[:, 0].mean()) < abs(seg[:, 1].mean()) else "IGI ≈ total"})
    start = b
known = {"2026-07"}
found = {s["de_la"] for s in segments[1:]}
R["M1"] = {"algoritm": "PELT, cost L2, penalizare 2·ln(n)·d pe semnal standardizat robust (MAD)", "n_luni": n,
           "rupturi": [S.index[b] for b in bk[:-1]], "segmente": segments,
           "ruptura_cunoscuta_iul_2026_detectata": bool(known & found)}
# robustness: different penalties
R["M1"]["sensibilitate_penalizare"] = {f"{p:.1f}": [S.index[b] for b in rpt.Pelt(model="l2", min_size=1, jump=1).fit(sig / sigma).predict(pen=p)[:-1]]
                                       for p in (pen / 2, pen, pen * 2, pen * 4)}
fig, ax = plt.subplots(2, 1, figsize=(11, 5.2), sharex=True)
x = np.arange(n)
ax[0].plot(x, S.es_total, color=PAL[0], label="Eurostat total"); ax[0].plot(x, S.es_ua, color=PAL[2], ls="--", label="Eurostat UA")
ax[0].plot(x, S.igi_ca, color=PAL[1], lw=2.2, marker="o", ms=3, label="IGI CA sheet"); ax[0].legend(frameon=False, ncol=3)
ax[0].set_title("M1. Automatic detection of the coverage change (PELT)")
ax[1].plot(x, sig[:, 0], color=PAL[2], label="log IGI − log UA"); ax[1].plot(x, sig[:, 1], color=PAL[0], label="log IGI − log total")
for b in bk[:-1]:
    for a in ax:
        a.axvline(b - .5, color=PAL[7], lw=1.5, ls="--")
ax[1].axhline(0, color="#8a959b", lw=1); ax[1].legend(frameon=False); ax[1].set_ylabel("log distance")
ax[1].set_xticks(x[::3]); ax[1].set_xticklabels(S.index[::3])
save(fig, "M1_changepoint_acoperire.png")

# =========================================================================== M2 anomalies by citizenship × month
app = pd.read_csv("eurostat_RO/migr_asyappctzm_RO_linear.csv", usecols=["citizen", "sex", "applicant", "age", "TIME_PERIOD", "OBS_VALUE"])
A = app[(app.sex == "T") & (app.age == "TOTAL") & (app.applicant == "TOTAL")]
AGG = {"TOTAL", "EXT_EU27_2020", "EU27_2020", "UNK", "RNC", "UK_OCT"}
M = A[~A.citizen.isin(AGG)].pivot_table(index="citizen", columns="TIME_PERIOD", values="OBS_VALUE").fillna(0)
M = M[M.sum(axis=1) >= 100]  # citizenships with enough volume
feat_rows = []
for c, row in M.iterrows():
    v = row.values.astype(float)
    med = pd.Series(v).rolling(7, center=True, min_periods=3).median().values
    mad = pd.Series(np.abs(v - med)).rolling(13, center=True, min_periods=5).median().values + 2.5
    for j, p in enumerate(M.columns):
        feat_rows.append({"citizen": c, "month": p, "value": v[j], "log_value": np.log1p(v[j]),
                          "log_ratio_to_median": np.log1p(v[j]) - np.log1p(med[j]),
                          "robust_z": (v[j] - med[j]) / (1.4826 * mad[j]),
                          "share_of_month": v[j] / max(1, M[p].sum())})
F = pd.DataFrame(feat_rows)
X = F[["log_value", "log_ratio_to_median", "robust_z", "share_of_month"]].values
iso = IsolationForest(n_estimators=500, contamination=0.01, random_state=SEED).fit(X)
F["iso_score"] = -iso.score_samples(X)
F["iso_flag"] = iso.predict(X) == -1
F["mad_flag"] = F.robust_z.abs() > 5
flags = F[F.iso_flag & F.mad_flag & (F.value >= 30)].sort_values("iso_score", ascending=False)
flags_out = [{"cetatenie": r.citizen, "luna": r.month, "valoare": int(r.value), "z_robust": round(r.robust_z, 1), "scor_IF": round(r.iso_score, 3)} for r in flags.itertuples()]
R["M2"] = {"celule_analizate": int(len(F)), "cetatenii": int(M.shape[0]), "alerte_ambele_metode": len(flags_out), "alerte": flags_out[:15],
           "acord_IF_vs_MAD_cohen_kappa": None}
# agreement between methods (Cohen's kappa)
a1, a2 = F.iso_flag.values, F.mad_flag.values
po = (a1 == a2).mean(); pe_ = a1.mean() * a2.mean() + (1 - a1.mean()) * (1 - a2.mean())
R["M2"]["acord_IF_vs_MAD_cohen_kappa"] = float((po - pe_) / (1 - pe_))
pd.DataFrame(flags_out).to_csv(f"{OUT}/M2_alerte_anomalii.csv", index=False)
fig, ax = plt.subplots(figsize=(11, 4.4))
top8 = M.sum(axis=1).nlargest(8).index
for i, c in enumerate(top8):
    ax.plot(pd.to_datetime(M.columns), M.loc[c].values, color=PAL[i], lw=1.4, label=c)
fl = flags[flags.citizen.isin(top8)]
ax.scatter(pd.to_datetime(fl.month), fl.value, s=90, facecolors="none", edgecolors="#132029", lw=1.8, zorder=5, label="alert (IF ∧ MAD)")
ax.set_title(f"M2. Automatically detected anomalies: {len(flags_out)} alerts in {len(F):,} citizenship × month cells"); ax.legend(frameon=False, ncol=5, fontsize=8)
ax.set_ylabel("applications / month")
save(fig, "M2_anomalii.png")

# =========================================================================== M3 clustering of countries (TP reporting)


def load_eu(path):
    d = defaultdict(dict)
    for r in csv.DictReader(open(path)):
        if r["OBS_VALUE"] and not r["geo"].startswith("EU"):
            d[r["geo"]][r["TIME_PERIOD"]] = float(r["OBS_VALUE"])
    return d


stock = load_eu("eurostat_RO/comparatie_UE/migr_asytpsm_UE_total.csv")
grant = load_eu("eurostat_RO/comparatie_UE/migr_asytpfm_UE_total.csv")
rows = []
for g in sorted(stock):
    ps = sorted(p for p in stock[g] if p >= "2023-01")
    s_ = np.array([stock[g][p] for p in ps])
    if len(s_) < 24:
        continue
    ch = np.diff(s_) / s_[:-1]
    common = [p for p in ps if p in grant.get(g, {})]
    cum = sum(grant[g][p] for p in common)
    dS = np.array([stock[g][b] - stock[g][a] for a, b in zip(common, common[1:])])
    G = np.array([grant[g][b] for b in common[1:]])
    exits = np.clip(G - dS, 0, None)
    rows.append({"tara": g,
                 "pondere_scaderi": float((np.diff(s_) < 0).mean()),
                 "volatilitate_lunara": float(np.std(ch)),
                 "crestere_2023_2026": float(s_[-1] / s_[0] - 1),
                 "max_drawdown": float(np.max(1 - s_ / np.maximum.accumulate(s_))),
                 "rata_iesire_lunara": float(np.median(exits / s_[1:len(exits) + 1])) if len(exits) else np.nan,
                 "corelatie_dS_acordari": float(np.corrcoef(dS, G)[0, 1]) if len(G) > 3 and G.std() > 0 else np.nan})
C = pd.DataFrame(rows).set_index("tara").dropna()
feats = ["pondere_scaderi", "volatilitate_lunara", "crestere_2023_2026", "max_drawdown", "rata_iesire_lunara", "corelatie_dS_acordari"]
Xc = StandardScaler().fit_transform(C[feats])
sil = {k: float(silhouette_score(Xc, KMeans(k, n_init=50, random_state=SEED).fit_predict(Xc))) for k in range(2, 7)}
kbest = max(sil, key=sil.get)
km = KMeans(kbest, n_init=50, random_state=SEED).fit(Xc)
C["cluster"] = km.labels_
pca = PCA(2, random_state=SEED).fit(Xc)
Z = pca.transform(Xc)
# stability: bootstrap – how often RO falls with the same countries
co = defaultdict(int)
B = 300
rng = np.random.default_rng(SEED)
ro_i = list(C.index).index("RO")
for _ in range(B):
    idx = rng.choice(len(C), len(C), replace=True)
    idx = np.unique(np.append(idx, ro_i))
    lab = KMeans(kbest, n_init=10, random_state=int(rng.integers(1e6))).fit_predict(Xc[idx])
    ro_lab = lab[list(idx).index(ro_i)]
    for j, t in zip(idx, lab):
        if t == ro_lab and j != ro_i:
            co[C.index[j]] += 1
appear = defaultdict(int)
R["M3"] = {"k_ales_silhouette": kbest, "silhouette": sil, "variatie_explicata_PCA": pca.explained_variance_ratio_.tolist(),
           "clustere": {int(k): sorted(C.index[C.cluster == k].tolist()) for k in sorted(C.cluster.unique())},
           "RO_cluster": int(C.loc["RO", "cluster"]), "RO_profil": C.loc["RO", feats].to_dict(),
           "mediana_tari": C[feats].median().to_dict(),
           "co_clusterizare_RO_bootstrap_top": dict(sorted(((k, v / B) for k, v in co.items()), key=lambda x: -x[1])[:8])}
C["PC1"], C["PC2"] = Z[:, 0], Z[:, 1]
C.to_csv(f"{OUT}/M3_tari_caracteristici_clustere.csv")
fig, ax = plt.subplots(1, 2, figsize=(12, 4.6))
for k in sorted(C.cluster.unique()):
    m = C.cluster.values == k
    ax[0].scatter(Z[m, 0], Z[m, 1], s=55, color=PAL[k], label=f"cluster {k}", alpha=.85)
for i, t in enumerate(C.index):
    ax[0].annotate(t, Z[i], xytext=(4, 3), textcoords="offset points", fontsize=8, fontweight="bold" if t == "RO" else "normal")
ax[0].scatter(*Z[ro_i], s=220, facecolors="none", edgecolors="#132029", lw=2)
ax[0].set_xlabel(f"PC1 ({pca.explained_variance_ratio_[0]:.0%})"); ax[0].set_ylabel(f"PC2 ({pca.explained_variance_ratio_[1]:.0%})")
ax[0].set_title(f"M3. 31 countries by TP stock dynamics (k={kbest}, silhouette={sil[kbest]:.2f})"); ax[0].legend(frameon=False, fontsize=8)
Lk = linkage(Xc, "ward")
dendrogram(Lk, labels=C.index.tolist(), ax=ax[1], color_threshold=None, leaf_font_size=8)
ax[1].set_title("Hierarchical clustering (Ward)"); ax[1].grid(False)
for lbl in ax[1].get_xticklabels():
    if lbl.get_text() == "RO":
        lbl.set_color(PAL[1]); lbl.set_fontweight("bold")
save(fig, "M3_clustere_tari.png")

# =========================================================================== M4 regimes in asylum applications
tot = A[A.citizen == "TOTAL"].set_index("TIME_PERIOD").OBS_VALUE.sort_index()
y = np.log1p(tot.values).reshape(-1, 1)
s4 = np.median(np.abs(np.diff(y[:, 0]))) / 0.6745
bk4 = rpt.Pelt(model="l2", min_size=3).fit(y / s4).predict(pen=2 * np.log(len(y)))
seg4 = []
st = 0
for b in bk4:
    seg4.append({"de_la": tot.index[st], "pana_la": tot.index[b - 1], "media_lunara": float(tot.values[st:b].mean())})
    st = b
R["M4"] = {"rupturi": [tot.index[b] for b in bk4[:-1]], "segmente": seg4}
fig, ax = plt.subplots(figsize=(11, 3.6))
ax.plot(pd.to_datetime(tot.index), tot.values, color=PAL[0])
for s_ in seg4:
    ax.hlines(s_["media_lunara"], pd.to_datetime(s_["de_la"]), pd.to_datetime(s_["pana_la"]), color=PAL[1], lw=2.5)
for b in bk4[:-1]:
    ax.axvline(pd.to_datetime(tot.index[b]), color=PAL[7], ls="--", lw=1.2)
ax.set_yscale("log"); ax.set_ylabel("applications / month (log)"); ax.set_title(f"M4. Regimes in asylum applications (PELT): {len(seg4)} segments")
save(fig, "M4_regimuri_cereri.png")

json.dump(R, open(f"{OUT}/ml_rezultate.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=float)
for k, v in R.items():
    print(k, json.dumps(v, ensure_ascii=False, default=float)[:1100])
