"""Statonauts – corrected and extended analyses requested by the 28.11.2026 audit (v2).

It replaces no existing analysis: the original scripts (pipeline.py, statistica.py, eda.py, ml.py, nlp.py,
validitate.py) stay unchanged, and their old results are kept in _legacy/2026-11-27_inainte_de_audit/.
This script adds, on the same data:
  A1  H1: models with no change / a permanent / temporary / multiple change, CUSUM, sensitivity to the pseudocount and the penalty
  A2  H2: the stock–flow identity, joint test a = 0 and b = 1, HAC Newey–West, Breusch–Pagan, Ljung–Box, Cook, break scan
  A3  H3: bootstrap on publication dates (batches), file-level vs batch-level comparison
  A4  H5: synthetic confidentiality–utility experiment (no real data about persons)
  A5  H7: thresholds, Dirichlet concentrations, variance decomposition by source of uncertainty
  A6  E5: Kitagawa decomposition of the change in the crude recognition rate, with bootstrap
  A7  E6: the pending stock / monthly flow ratio (not a "waiting time"), the assumptions of Little's law
  A8  M2: sensitivity of Isolation Forest to contamination; M3: silhouette, bootstrap ARI, leave-one-country-out
  A9  N5: NMF stability across seeds and numbers of topics, UMass coherence
  A10 Python–JavaScript consistency (the components in results.json vs the app engine, via audit_results.json)
Run (from the data folder):  python analysis/audit_v2.py   → analysis/audit/audit_v2_rezultate.json
"""
import json
import math
import os
import runpy
import traceback
import warnings
from collections import defaultdict

import numpy as np
import pandas as pd
from scipy import stats

warnings.filterwarnings("ignore")
SEED = 20261128
OUT = "analysis/audit"
os.makedirs(OUT, exist_ok=True)
R = {"note": "Analize v2 (audit 28.11.2026). Rezultatele sintetice sunt marcate SINTETIC.", "erori": {}}
RES = json.load(open("analysis/out/results.json", encoding="utf-8"))


def section(name):
    def deco(fn):
        try:
            R[name] = fn()
        except Exception as e:  # a failed section does not stop the others; the error is reported
            R["erori"][name] = f"{type(e).__name__}: {e}"
            traceback.print_exc()
        return fn
    return deco


def load_eu(path):
    d = defaultdict(dict)
    for r in pd.read_csv(path).itertuples():
        if pd.notna(r.OBS_VALUE) and not str(r.geo).startswith("EU"):
            d[r.geo][r.TIME_PERIOD] = float(r.OBS_VALUE)
    return d


# =========================================================================== A1 H1
@section("A1_H1_modele_schimbare")
def a1():
    S = pd.DataFrame(RES["series_asylum"]).dropna().set_index("month")
    out = {}
    for pc in (0.5, 1.0, 5.0):
        lg = lambda x: np.log(x + pc)
        d = (np.abs(lg(S.igi_ca) - lg(S.es_ua)) - np.abs(lg(S.igi_ca) - lg(S.es_total))).values  # >0: mai aproape de total
        n = len(d)

        def sse(seg):
            return float(((seg - seg.mean()) ** 2).sum()) if len(seg) else 0.0

        models = {}
        s0 = sse(d); models["fara_schimbare"] = {"k": 1, "sse": s0}
        best1 = min(((sse(d[:t]) + sse(d[t:]), t) for t in range(2, n - 1)), key=lambda x: x[0])
        models["schimbare_permanenta"] = {"k": 3, "sse": best1[0], "ruptura": S.index[best1[1]]}
        best2 = min(((sse(np.r_[d[:a], d[b:]]) + sse(d[a:b]), a, b) for a in range(1, n - 1) for b in range(a + 1, n + 1) if b - a <= n - 2), key=lambda x: x[0])
        models["schimbare_temporara"] = {"k": 4, "sse": best2[0], "fereastra": [S.index[best2[1]], S.index[best2[2] - 1]]}
        best3 = min(((sse(d[:a]) + sse(d[a:b]) + sse(d[b:]), a, b) for a in range(2, n - 2) for b in range(a + 2, n - 1)), key=lambda x: x[0])
        models["doua_rupturi_trei_regimuri"] = {"k": 5, "sse": best3[0], "rupturi": [S.index[best3[1]], S.index[best3[2]]]}
        for m in models.values():
            m["BIC"] = n * math.log(max(m["sse"], 1e-12) / n) + m["k"] * math.log(n)
        bestm = min(models, key=lambda k: models[k]["BIC"])
        # CUSUM on the standardised signal
        z = (d - np.median(d)) / (1.4826 * np.median(np.abs(d - np.median(d))) + 1e-9)
        cs = np.cumsum(z)
        out[f"pseudocount_{pc}"] = {"modele": {k: {kk: (round(vv, 3) if isinstance(vv, float) else vv) for kk, vv in v.items()} for k, v in models.items()},
                                    "model_ales_BIC": bestm, "CUSUM_max_luna": S.index[int(np.argmax(cs))], "CUSUM_max": round(float(cs.max()), 2),
                                    "luni_semnal_pozitiv": S.index[d > 0].tolist()}
    try:
        import ruptures as rpt
        sig = np.column_stack([np.log1p(S.igi_ca) - np.log1p(S.es_ua), np.log1p(S.igi_ca) - np.log1p(S.es_total)])
        sigma = np.median(np.abs(np.diff(sig, axis=0)), axis=0) / 0.6745 + 1e-6
        base_pen = 2 * np.log(len(sig)) * 2
        out["PELT_sensibilitate"] = {f"pen_{m}x_min{ms}": [S.index[b] for b in rpt.Pelt(model="l2", min_size=ms, jump=1).fit(sig / sigma).predict(pen=base_pen * m)[:-1]]
                                     for m in (0.25, 0.5, 1, 2) for ms in (1, 2, 3)}
    except Exception as e:
        out["PELT_sensibilitate"] = f"indisponibil: {e}"
    bin_ = (S.apply(lambda r: abs(r.igi_ca - r.es_total) < abs(r.igi_ca - r.es_ua), axis=1)).astype(int).values
    out["indicator_binar_mai_aproape_de_total"] = {"luni_1": S.index[bin_ == 1].tolist(), "luni": int(len(bin_)),
        "model_fereastra_temporara_SSE": 0.0 if bin_.sum() and (np.diff(np.flatnonzero(bin_)) == 1).all() else None}
    out["interpretare"] = ("Pe semnalul de mărime, BIC alege două rupturi (iulie și septembrie 2026): un episod iulie–august apropiat de total, apoi un regim din nou apropiat de "
                           "cererile ucrainenilor, dar cu ponderea ucrainenilor mult mai mare decât înainte. Pe indicatorul binar (mai aproape de total decât de UA), "
                           "doar iulie și august sunt 1: o fereastră temporară de două luni. O singură ruptură PELT descrie greșit episodul ca permanent.")
    return out


# =========================================================================== A2 H2
@section("A2_H2_stoc_flux")
def a2():
    import statsmodels.api as sm
    from statsmodels.stats.diagnostic import het_breuschpagan, acorr_ljungbox
    stock = load_eu("eurostat_RO/comparatie_UE/migr_asytpsm_UE_total.csv")
    grant = load_eu("eurostat_RO/comparatie_UE/migr_asytpfm_UE_total.csv")
    ps = sorted(p for p in stock["RO"] if p in grant["RO"])
    dS = np.array([stock["RO"][b] - stock["RO"][a] for a, b in zip(ps, ps[1:])])
    G = np.array([grant["RO"][b] for b in ps[1:]])
    X = sm.add_constant(G)
    f = sm.OLS(dS, X).fit()
    ft = f.f_test("const = 0, x1 = 1")
    out = {"n": int(f.nobs), "a": float(f.params[0]), "b": float(f.params[1]), "IC95_a": f.conf_int()[0].tolist(), "IC95_b": f.conf_int()[1].tolist(),
           "test_comun_F": float(np.squeeze(ft.fvalue)), "test_comun_p": float(np.squeeze(ft.pvalue))}
    for L in (1, 3, 6):
        fh = sm.OLS(dS, X).fit(cov_type="HAC", cov_kwds={"maxlags": L})
        w = fh.wald_test("const = 0, x1 = 1", scalar=True)
        out[f"HAC_lag{L}"] = {"se_a": float(fh.bse[0]), "se_b": float(fh.bse[1]), "wald": float(w.statistic), "p": float(w.pvalue)}
    bp = het_breuschpagan(f.resid, X)
    lb = acorr_ljungbox(f.resid, lags=[6, 12], return_df=True)
    infl = f.get_influence(); cook = infl.cooks_distance[0]
    out["Breusch_Pagan_p"] = float(bp[1])
    out["Ljung_Box_p"] = {str(k): float(v) for k, v in zip(lb.index, lb.lb_pvalue)}
    out["Cook_max"] = {"luna": ps[1:][int(np.argmax(cook))], "D": float(cook.max()), "prag_4_n": 4 / len(dS)}
    # without the influential observations (Cook > 4/n)
    keep = cook <= 4 / len(dS)
    f2 = sm.OLS(dS[keep], X[keep]).fit()
    out["fara_influente"] = {"n": int(keep.sum()), "a": float(f2.params[0]), "b": float(f2.params[1]), "p_comun": float(np.squeeze(f2.f_test("const = 0, x1 = 1").pvalue))}
    # break scan (Chow-type sup-F, 15% trimming); the asymptotic p-value is not computed: only the statistic is reported
    n = len(dS); best = None
    for t in range(int(.15 * n), int(.85 * n)):
        s1 = sm.OLS(dS[:t], X[:t]).fit().ssr + sm.OLS(dS[t:], X[t:]).fit().ssr
        Fc = ((f.ssr - s1) / 2) / (s1 / (n - 4))
        if best is None or Fc > best[0]:
            best = (Fc, ps[1:][t])
    out["sup_F_Chow"] = {"F": float(best[0]), "luna": best[1], "nota": "valoare critică Andrews (5%, 2 parametri, 15%) ≈ 11,7"}
    out["identitate"] = "S_t = S_{t−1} + G_t − E_t + A_t. Datele agregate identifică doar G_t − ΔS_t = E_t − A_t (ieșiri nete de ajustări), nu ieșirile separat."
    out["interpretare"] = ("Testul comun respinge modelul de cumul pur (a = 0, b = 1) și cu erori HAC. Asta e dovadă împotriva unui cumul pur, nu dovada "
                           "unei erori de date: diferența medie de ~419/lună poate fi ieșiri reale, revizuiri sau ajustări administrative.")
    # beta-binomial with ML estimation for falls across countries
    cnt = []
    for g, s_ in stock.items():
        if g == "RO":
            continue
        p_ = sorted(s_)
        neg = sum(s_[b] < s_[a] for a, b in zip(p_, p_[1:]))
        if len(p_) > 1:
            cnt.append((len(p_) - 1, neg))
    from scipy.special import betaln, gammaln
    nn = np.array([c[0] for c in cnt]); kk = np.array([c[1] for c in cnt])

    def nll(th):
        a_, b_ = np.exp(th)
        return -np.sum(gammaln(nn + 1) - gammaln(kk + 1) - gammaln(nn - kk + 1) + betaln(kk + a_, nn - kk + b_) - betaln(a_, b_))
    from scipy.optimize import minimize
    th = minimize(nll, [0, 1], method="Nelder-Mead").x
    a_, b_ = np.exp(th)
    roN = len(stock["RO"]) - 1
    p0 = math.exp(betaln(a_, roN + b_) - betaln(a_, b_))
    out["beta_binomial_ML"] = {"alpha": float(a_), "beta": float(b_), "tari": len(cnt), "P_zero_scaderi_RO": float(p0),
                               "binomial_pooled_P": float(stats.binom.pmf(0, roN, kk.sum() / nn.sum())),
                               "interpretare": "Cu eterogenitatea dintre țări modelată, zero scăderi în 54 de luni nu mai e un eveniment rar; H2a se slăbește de la „puternic” la „exploratoriu”."}
    return out


# =========================================================================== A3 H3
@section("A3_H3_loturi")
def a3():
    rel = pd.read_csv("analysis/out/igi_opendata_releases.csv")
    rel = rel[rel.kind.isin(["săptămânal", "lunar"]) & rel.lag_days.notna()].copy()
    w = rel[rel.kind == "săptămânal"]; m = rel[rel.kind == "lunar"]
    rng = np.random.default_rng(SEED)
    dates_w = w.published.unique(); grp = {d: w[w.published == d].lag_days.values for d in dates_w}
    diffs = []
    for _ in range(5000):
        bw = np.concatenate([grp[d] for d in rng.choice(dates_w, len(dates_w), replace=True)])
        bm = rng.choice(m.lag_days.values, len(m), replace=True)
        diffs.append(np.median(bw) - np.median(bm))
    batch = w.groupby("published").lag_days.median()
    mw_file = stats.mannwhitneyu(w.lag_days, m.lag_days)
    mw_batch = stats.mannwhitneyu(batch.values, m.lag_days)
    return {"fisiere_saptamanale": int(len(w)), "date_distincte": int(len(dates_w)), "fisiere_lunare": int(len(m)),
            "dif_mediane_saptamanal_minus_lunar": float(np.median(w.lag_days) - np.median(m.lag_days)),
            "IC95_bootstrap_pe_loturi": [float(np.percentile(diffs, 2.5)), float(np.percentile(diffs, 97.5))],
            "MW_nivel_fisier_p": float(mw_file.pvalue), "MW_nivel_lot_p": float(mw_batch.pvalue), "n_loturi": int(len(batch)),
            "interpretare": "Cele 83 de fișiere săptămânale vin în 22 de loturi; testul pe fișiere tratează loturile ca observații independente (pseudoreplicare). "
                            "Pe loturi, diferența rămâne nesemnificativă, iar intervalul include 0: nu putem spune că publicarea săptămânală e mai lentă, dar nici că e la fel de rapidă."}


# =========================================================================== A4 H5 (SINTETIC)
@section("A4_H5_confidentialitate_utilitate_SINTETIC")
def a4():
    rng = np.random.default_rng(SEED)
    res = {}
    for name, lam in (("tabel_mic_ca_foaia_CA", 2.0), ("tabel_mare_ca_foaia_PT", 400.0)):
        acc = defaultdict(list)
        for _ in range(500):
            T = rng.poisson(lam * rng.gamma(2, .5, size=(6, 9)))  # 6 categorii × 9 luni
            small = (T > 0) & (T < 5)
            rowt, colt = T.sum(1), T.sum(0)
            # 1. raw publication
            acc["brut_celule_mici_publicate"].append(small.sum())
            # 2. primary suppression (<5) without complementary suppression: suppressed cells are recovered from totals when alone in a row
            sup = T.astype(float).copy(); sup[small] = np.nan
            recov = 0
            for i in range(6):
                if np.isnan(sup[i]).sum() == 1:
                    recov += 1
            for j in range(9):
                if np.isnan(sup[:, j]).sum() == 1:
                    recov += 1
            acc["suprimare_primara_celule_recuperabile_din_totaluri"].append(recov)
            # 3. suppression + complementary suppression (the smallest unsuppressed cell in the row/column with a single suppression)
            sc = sup.copy()
            for i in range(6):
                if np.isnan(sc[i]).sum() == 1:
                    row = np.where(np.isnan(sc[i]), np.inf, sc[i]); sc[i, int(np.argmin(row))] = np.nan
            for j in range(9):
                if np.isnan(sc[:, j]).sum() == 1:
                    col = np.where(np.isnan(sc[:, j]), np.inf, sc[:, j]); sc[int(np.argmin(col)), j] = np.nan
            acc["complementara_pondere_celule_pierdute"].append(np.isnan(sc).mean())
            # 4. rounding to 5 (deterministic) and unbiased random rounding to 5
            r5 = 5 * np.round(T / 5)
            low = 5 * np.floor(T / 5); pr = (T - low) / 5; rr = low + 5 * (rng.random(T.shape) < pr)
            acc["rotunjire5_MAE_celula"].append(np.abs(r5 - T).mean())
            acc["rotunjire5_eroare_total_rand"].append(np.abs(r5.sum(1) - rowt).mean())
            acc["rotunjire_aleatoare_MAE_celula"].append(np.abs(rr - T).mean())
            acc["rotunjire_aleatoare_eroare_total_rand"].append(np.abs(rr.sum(1) - rowt).mean())
            acc["rotunjire5_celule_mici_exacte"].append(int(((r5 == T) & small).sum()))
        res[name] = {k: round(float(np.mean(v)), 3) for k, v in acc.items()}
    res["ETICHETA"] = "SINTETIC: tabele generate (Poisson–Gamma), fără nicio legătură cu persoane reale."
    res["interpretare"] = ("Suprimarea primară singură lasă celule recuperabile din totaluri; complementara le protejează, dar pierde o parte mare din tabel când valorile sunt mici. "
                           "Rotunjirea la 5 protejează celulele mici cu pierdere mică pe tabele mari, dar mare relativ pe tabele mici; rotunjirea aleatoare e nedeplasată pe totaluri. "
                           "Pragul de 5 e un criteriu de triere, nu un prag universal.")
    return res


# =========================================================================== A5 H7
@section("A5_H7_incertitudine")
def a5():
    ind = {i["code"]: i["score"] for i in RES["indicators"]}
    d = np.array([ind[k] for k in ["D1", "D2", "D3", "D4", "D5", "D6", "D7"]], float)
    rng = np.random.default_rng(SEED)
    out = {"componente": ind}
    W = rng.dirichlet(np.ones(7), 20000); s = W @ d
    out["praguri"] = {f"prag_{t}": float((s >= t).mean()) for t in (45, 47.5, 50, 52.5, 55)}
    # sources of uncertainty: weights vs partial coding (±0.25 on the partial codes → approximated as ±σ on the components)
    # σ per component from the intervals reported by the pipeline (indicator_p05/p95 from the original simulation)
    p05 = np.array(RES.get("sensitivity", {}).get("indicator_p05", [np.nan] * 7), float)
    p95 = np.array(RES.get("sensitivity", {}).get("indicator_p95", [np.nan] * 7), float)
    sd = (p95 - p05) / (2 * 1.645)
    sd[2] = 0.0  # capped D3: it does not vary as long as D1 does not vary
    C = d + rng.normal(0, 1, (20000, 7)) * sd
    s_w = W @ d; s_c = C.mean(1); s_wc = np.einsum("ij,ij->i", W, C)
    out["varianta"] = {"doar_ponderi": float(s_w.var()), "doar_codare": float(s_c.var()), "ambele": float(s_wc.var()),
                       "pondere_ponderi": float(s_w.var() / s_wc.var()), "pondere_codare": float(s_c.var() / s_wc.var())}
    out["nota"] = ("Corelațiile Spearman pondere–scor nu sunt contribuții cauzale independente: ponderile Dirichlet sunt dependente (suma 1). "
                   "Descompunerea de mai sus e aproximativă (interacțiunile intră în „ambele”). Intervalul 39,7–58,9 e un interval de incertitudine metodologică, nu un interval de încredere statistic.")
    return out


# =========================================================================== A6 E5 Kitagawa
@section("A6_E5_Kitagawa")
def a6():
    dec = pd.read_csv("eurostat_RO/migr_asydcfstq_RO_linear.csv", usecols=["citizen", "sex", "age", "decision", "TIME_PERIOD", "OBS_VALUE"])
    AGG = {"TOTAL", "EXT_EU27_2020", "EU27_2020", "UNK", "RNC", "UK_OCT", "STLS"}
    D = dec[(dec.sex == "T") & (dec.age == "TOTAL") & dec.decision.isin(["TOTAL", "POS"]) & ~dec.citizen.isin(AGG)].copy()
    D["year"] = D.TIME_PERIOD.str[:4].astype(int)
    Y = D.pivot_table(index=["citizen", "year"], columns="decision", values="OBS_VALUE", aggfunc="sum").fillna(0).reset_index()
    years = sorted(Y.year.unique()); y0, y1 = years[0], years[-2] if Y[Y.year == years[-1]].TOTAL.sum() < 0.5 * Y[Y.year == years[-2]].TOTAL.sum() else years[-1]

    def decomp(Yd):
        a = Yd[Yd.year == y0].set_index("citizen"); b = Yd[Yd.year == y1].set_index("citizen")
        idx = a.index.union(b.index)
        a = a.reindex(idx).fillna(0); b = b.reindex(idx).fillna(0)
        ca, cb = a.TOTAL / a.TOTAL.sum(), b.TOTAL / b.TOTAL.sum()
        ra = (a.POS.clip(upper=a.TOTAL) / a.TOTAL.replace(0, np.nan)); rb = (b.POS.clip(upper=b.TOTAL) / b.TOTAL.replace(0, np.nan))
        # missing rates (citizenship absent in a year): the other year's rate is used (rate contribution 0)
        ra2, rb2 = ra.fillna(rb).fillna(0), rb.fillna(ra).fillna(0)
        crude_a, crude_b = float((ca * ra2).sum()), float((cb * rb2).sum())
        comp = float(((cb - ca) * (ra2 + rb2) / 2).sum()); rate = float(((rb2 - ra2) * (ca + cb) / 2).sum())
        return crude_a, crude_b, comp, rate
    ca_, cb_, comp, rate = decomp(Y)
    rng = np.random.default_rng(SEED); bs = []
    for _ in range(2000):
        Yb = Y.copy(); Yb["POS"] = rng.binomial(Yb.TOTAL.astype(int), (Yb.POS.clip(upper=Yb.TOTAL) / Yb.TOTAL.replace(0, np.nan)).fillna(0))
        bs.append(decomp(Yb)[2:])
    bs = np.array(bs)
    return {"ani": [int(y0), int(y1)], "rata_bruta": [ca_, cb_], "schimbare": cb_ - ca_, "efect_compozitie": comp, "efect_rate_in_cetatenii": rate,
            "IC95_compozitie": np.percentile(bs[:, 0], [2.5, 97.5]).tolist(), "IC95_rate": np.percentile(bs[:, 1], [2.5, 97.5]).tolist(),
            "nota": "Descompunere Kitagawa simetrică (medii ale celor doi ani). Bootstrap binomial în fiecare celulă; nu include incertitudinea compoziției. "
                    "Un coeficient anual nesemnificativ în GLM nu înseamnă că toată schimbarea vine din compoziție."}


# =========================================================================== A7 E6
@section("A7_E6_backlog")
def a7():
    pen = pd.read_csv("eurostat_RO/migr_asypenctzm_RO_linear.csv", usecols=["citizen", "sex", "age", "TIME_PERIOD", "OBS_VALUE"])
    app = pd.read_csv("eurostat_RO/migr_asyappctzm_RO_linear.csv", usecols=["citizen", "sex", "applicant", "age", "TIME_PERIOD", "OBS_VALUE"])
    P = pen[(pen.citizen == "TOTAL") & (pen.sex == "T") & (pen.age == "TOTAL")].groupby("TIME_PERIOD").OBS_VALUE.sum().sort_index()
    A = app[(app.citizen == "TOTAL") & (app.sex == "T") & (app.age == "TOTAL") & (app.applicant == "TOTAL")].groupby("TIME_PERIOD").OBS_VALUE.sum().sort_index()
    J = pd.concat([P, A], axis=1, keys=["pending", "inflow"]).dropna()
    ratio = J.pending / J.inflow.rolling(3, min_periods=1).mean()
    cv_in = float(J.inflow.tail(24).std() / J.inflow.tail(24).mean())
    return {"denumire_corecta": "raport stoc în așteptare / flux mediu lunar (luni de flux), nu timp de așteptare observat",
            "ultima_luna": J.index[-1], "raport_ultima": float(ratio.iloc[-1]), "CV_flux_24_luni": cv_in,
            "ipoteze_Little": "Legea lui Little (L = λW) cere un sistem staționar, cu flux de intrare egal cu cel de ieșire pe termen lung. "
                              f"Coeficientul de variație al fluxului lunar pe 24 de luni e {cv_in:.2f} și există un episod de cerere (august 2026), deci ipoteza e discutabilă; raportul nu se citește ca durată."}


# =========================================================================== A8 M2, M3
@section("A8_ML_sensibilitate")
def a8():
    from sklearn.ensemble import IsolationForest
    from sklearn.cluster import KMeans
    from sklearn.metrics import silhouette_score, adjusted_rand_score
    from sklearn.preprocessing import StandardScaler
    out = {}
    app = pd.read_csv("eurostat_RO/migr_asyappctzm_RO_linear.csv", usecols=["citizen", "sex", "applicant", "age", "TIME_PERIOD", "OBS_VALUE"])
    A = app[(app.sex == "T") & (app.age == "TOTAL") & (app.applicant == "TOTAL")]
    AGG = {"TOTAL", "EXT_EU27_2020", "EU27_2020", "UNK", "RNC", "UK_OCT"}
    M = A[~A.citizen.isin(AGG)].pivot_table(index="citizen", columns="TIME_PERIOD", values="OBS_VALUE").fillna(0)
    M = M[M.sum(axis=1) >= 100]
    rows = []
    for c, row in M.iterrows():
        v = row.values.astype(float)
        med = pd.Series(v).rolling(7, center=True, min_periods=3).median().values
        mad = pd.Series(np.abs(v - med)).rolling(13, center=True, min_periods=5).median().values + 2.5
        for j, p in enumerate(M.columns):
            rows.append([c, p, v[j], np.log1p(v[j]), np.log1p(v[j]) - np.log1p(med[j]), (v[j] - med[j]) / (1.4826 * mad[j]), v[j] / max(1, M[p].sum())])
    F = pd.DataFrame(rows, columns=["c", "m", "v", "lv", "lr", "z", "sh"])
    X = F[["lv", "lr", "z", "sh"]].values
    sets = {}
    for cont in (0.005, 0.01, 0.02, 0.05):
        fl = IsolationForest(n_estimators=500, contamination=cont, random_state=0).fit(X).predict(X) == -1
        both = fl & (F.z.abs() > 5).values & (F.v >= 30).values
        sets[cont] = set(F[both].c + "|" + F[both].m)
    base = sets[0.01]
    out["M2_contaminare"] = {str(k): {"alerte": len(v), "Jaccard_vs_0.01": (len(v & base) / len(v | base)) if (v | base) else 1.0} for k, v in sets.items()}
    out["M2_nota"] = "Acordul IF–MAD nu dovedește că alertele sunt erori: ele sunt anomalii statistice; unele sunt evenimente reale (de ex. august 2026)."
    # M3
    Cdf = pd.read_csv("analysis/ml/M3_tari_caracteristici_clustere.csv", index_col=0)
    feats = ["pondere_scaderi", "volatilitate_lunara", "crestere_2023_2026", "max_drawdown", "rata_iesire_lunara", "corelatie_dS_acordari"]
    Xc = StandardScaler().fit_transform(Cdf[feats])
    sil = {k: float(silhouette_score(Xc, KMeans(k, n_init=50, random_state=0).fit_predict(Xc))) for k in range(2, 7)}
    kb = max(sil, key=sil.get); full = KMeans(kb, n_init=50, random_state=0).fit_predict(Xc)
    rng = np.random.default_rng(SEED); aris = []
    for _ in range(300):
        idx = np.unique(rng.choice(len(Xc), len(Xc), replace=True))
        lab = KMeans(kb, n_init=10, random_state=int(rng.integers(1e6))).fit_predict(Xc[idx])
        aris.append(adjusted_rand_score(full[idx], lab))
    loco = []
    for i in range(len(Xc)):
        m_ = np.arange(len(Xc)) != i
        lab = KMeans(kb, n_init=20, random_state=0).fit_predict(Xc[m_])
        loco.append(adjusted_rand_score(full[m_], lab))
    km = KMeans(kb, n_init=50, random_state=0).fit(Xc); ro = list(Cdf.index).index("RO")
    dist = np.linalg.norm(Xc[ro] - km.cluster_centers_, axis=1)
    out["M3"] = {"silhouette": sil, "k": kb, "ARI_bootstrap_median": float(np.median(aris)), "ARI_bootstrap_IC90": np.percentile(aris, [5, 95]).tolist(),
                 "ARI_leave_one_country_out_min": float(min(loco)), "ARI_LOCO_median": float(np.median(loco)),
                 "RO_distanta_la_centroizi": dist.round(3).tolist(), "corelatii_mari_intre_caracteristici": {f"{a}~{b}": round(float(Cdf[a].corr(Cdf[b])), 2) for ai, a in enumerate(feats) for b in feats[ai + 1:] if abs(Cdf[a].corr(Cdf[b])) > 0.6},
                 "nota": "Clusterele sunt descriptive; fără validare externă nu sunt „regimuri de raportare” stabilite."}
    return out


# =========================================================================== A9 NMF
@section("A9_N5_stabilitate_NMF")
def a9():
    import glob as _glob
    if not _glob.glob("IGI/1_Buletin_Migratia_si_Azilul/*.pdf"):
        # open-data package only: the NLP corpus (institutions' PDFs) is missing, so keep the saved A9 result
        saved = json.load(open(f"{OUT}/audit_v2_rezultate.json", encoding="utf-8"))["A9_N5_stabilitate_NMF"]
        print("  [no PDF] A9: NLP corpus missing, result reused from audit_v2_rezultate.json")
        return dict(saved, reused_from_saved_results=True)
    from sklearn.decomposition import NMF
    from sklearn.feature_extraction.text import TfidfVectorizer
    g = runpy.run_path("analysis/nlp.py", run_name="nlp_for_audit")  # re-runs nlp.py (deterministic) to get the pages
    P, RO_STOP = g["P"], g["RO_STOP"]
    out = {}
    for lang, stop in (("ro", RO_STOP), ("en", "english")):
        sub = P[P.limba == lang]
        vec = TfidfVectorizer(max_df=.6, min_df=4, stop_words=stop, token_pattern=r"(?u)\b[^\W\d_]{4,}\b", max_features=6000)
        X = vec.fit_transform(sub.text); Xb = (X > 0).astype(int)
        res = {}
        for k in (5, 6, 7, 8, 9, 10):
            comps = []
            for seed in range(5):
                comps.append(NMF(k, random_state=seed, init="random", max_iter=600).fit(X).components_)
            def match(A_, B_):
                An = A_ / np.linalg.norm(A_, axis=1, keepdims=True); Bn = B_ / np.linalg.norm(B_, axis=1, keepdims=True)
                return float((An @ Bn.T).max(axis=1).mean())
            stab = np.mean([match(comps[i], comps[j]) for i in range(5) for j in range(5) if i != j])
            # UMass coherence on the top 10 terms
            df = np.asarray(Xb.sum(0)).ravel()
            coh = []
            for c in comps[0]:
                top = np.argsort(c)[::-1][:10]
                s = 0
                for a in range(1, len(top)):
                    for b in range(a):
                        co = Xb[:, top[a]].multiply(Xb[:, top[b]]).sum()
                        s += math.log((co + 1) / max(df[top[b]], 1))
                coh.append(s)
            res[str(k)] = {"stabilitate_cosinus": round(float(stab), 3), "coerenta_UMass_medie": round(float(np.mean(coh)), 2)}
        out[lang] = res
    out["nota"] = "Topicurile rămân exploratorii. 8 topicuri calculate pe limbă; în RO, T7 conține nume de persoane și e retras, deci 7 raportate."
    return out


# =========================================================================== A10 Python–JS
@section("A10_consistenta_Python_JS")
def a10():
    p = "analysis/audit/audit_results.json"
    ind = {i["code"]: round(i["score"], 1) for i in RES["indicators"]}
    if not os.path.exists(p):
        return {"stare": "audit_results.json lipsește (rulează scripts/run_audit.sh)", "python": ind}
    js = json.load(open(p, encoding="utf-8"))["scor"]["componente"]
    same = all(abs(ind[k] - js[k]) < 0.05 for k in ind)
    return {"python": ind, "javascript": js, "identice": bool(same),
            "scor_python": round(sum(ind.values()) / 7, 3), "scor_js": js and round(sum(js.values()) / 7, 3)}


# =========================================================================== A11 portalul UNHCR vs Eurostat (date noi, accesate 28.11.2026)
@section("A11_portal_UNHCR_vs_Eurostat")
def a11():
    u = json.load(open("analysis/audit/input/unhcr_portal_recorded_RO_accesat_2026-11-28.json", encoding="utf-8"))
    U = pd.Series({m: float(v) for m, v in u["ts"]})
    st_ = load_eu("eurostat_RO/comparatie_UE/migr_asytpsm_UE_total.csv")["RO"]
    E = pd.Series(st_)
    J = pd.concat([U.rename("UNHCR_portal"), E.rename("Eurostat_stoc_PT")], axis=1).dropna()
    J["dif"] = J.UNHCR_portal - J.Eurostat_stoc_PT
    J["dif_pct"] = J.dif / J.Eurostat_stoc_PT * 100
    J.round(2).to_csv(f"{OUT}/A11_portal_UNHCR_vs_Eurostat.csv")
    # the break: the largest month-on-month relative change in the portal series
    ch = U.sort_index().pct_change()
    brk = ch.abs().idxmax()
    before, after = J[J.index < brk], J[J.index >= brk]
    months_all = pd.period_range(U.index.min(), U.index.max(), freq="M").astype(str)
    return {"sursa": u["url"], "indicator": u["indicator"], "accesat": u["accesed"] if "accesed" in u else u["accessed"],
            "luni_in_serie": int(len(U)), "luni_lipsa": [m for m in months_all if m not in U.index],
            "ruptura": brk, "salt_relativ": float(ch[brk]), "valori_in_jurul_rupturii": U.sort_index().loc[:brk].tail(2).to_dict() | {brk: float(U[brk])},
            "dif_pct_inainte_mediana": float(before.dif_pct.median()), "dif_pct_inainte_min": float(before.dif_pct.min()),
            "dif_pct_dupa_max_abs": float(after.dif_pct.abs().max()), "dif_pct_din_2025_max_abs": float(J[J.index >= "2025-01"].dif_pct.abs().max()),
            "scaderi_lunare_portal": int((U.sort_index().diff() < 0).sum()),
            "interpretare": "Până în iunie 2024 seria portalului măsoară altceva decât stocul de protecție temporară (ajunge la −50% față de Eurostat și scade în multe luni); din iulie 2024 sare de la ~81 mii la ~162 mii și urmează stocul Eurostat (sub 2,5%, iar din 2025 sub 0,8%). Pe pagina României nu apare o notă despre ruptură, iar nota explicativă generală a portalului e din iunie 2023. E o schimbare de definiție nesemnalată pe canalul internațional, de același tip ca H1 pe canalul național."}


# =========================================================================== A12 the same series, 6 countries (new data, accessed 28.11.2026)
@section("A12_portal_UNHCR_6_tari")
def a12():
    u = json.load(open("analysis/audit/input/unhcr_portal_recorded_6tari_accesat_2026-11-28.json", encoding="utf-8"))
    e = pd.read_csv("eurostat_RO/comparatie_UE/migr_asytpsm_UE_total.csv")
    out, rows = {}, []
    for c, d in u["countries"].items():
        U = pd.Series({m: float(v) for m, v in d["ts"]}).sort_index()
        E = e[e.geo == c].set_index("TIME_PERIOD").OBS_VALUE
        J = pd.concat([U.rename("UNHCR_portal"), E.rename("Eurostat_stoc_PT")], axis=1).dropna()
        J["dif_pct"] = (J.UNHCR_portal / J.Eurostat_stoc_PT - 1) * 100
        ch = U.pct_change()
        jumps = {k: round(float(v) * 100, 1) for k, v in ch[ch.abs() > 0.2].items()}
        out[c] = {"luni": int(len(U)), "salturi_peste_20pct": jumps, "dif_pct_mediana": round(float(J.dif_pct.median()), 1),
                  "dif_pct_min": round(float(J.dif_pct.min()), 1), "dif_pct_max": round(float(J.dif_pct.max()), 1),
                  "dif_pct_din_2025_max_abs": round(float(J[J.index >= "2025-01"].dif_pct.abs().max()), 1)}
        for m, r_ in J.iterrows():
            rows.append({"tara": c, "luna": m, "UNHCR_portal": r_.UNHCR_portal, "Eurostat_stoc_PT": r_.Eurostat_stoc_PT, "dif_pct": round(r_.dif_pct, 2)})
    pd.DataFrame(rows).to_csv(f"{OUT}/A12_portal_UNHCR_6_tari.csv", index=False)
    out["tari_cu_salturi"] = sum(1 for c in u["countries"] if out[c]["salturi_peste_20pct"])
    out["interpretare"] = ("Seria „Refugees from Ukraine recorded” a portalului UNHCR are salturi de peste 20% într-o singură lună în 5 din 6 țări "
                           "(Polonia −38% și Cehia −34% în iunie 2023, Ungaria +49% în aprilie 2023, Bulgaria mai multe, România +101% în iulie 2024; Slovacia niciunul). "
                           "Cauza nu e documentată pe paginile de țară. Seria nu poate fi folosită pentru comparații în timp sau între țări fără note de ruptură. "
                           "Din 2025, România e cea mai apropiată de stocul PT Eurostat (sub 1%); Ungaria diferă încă cu până la 66%.")
    return out


json.dump(R, open(f"{OUT}/audit_v2_rezultate.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=float)
print("scris", f"{OUT}/audit_v2_rezultate.json", "| erori:", R["erori"] or "niciuna")
