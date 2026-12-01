"""Scalability test: the same automated components of the indicators, applied to every European country.

Sources (public, no authentication):
  1) data.europa.eu – the European catalogue that harvests national open-data portals (DCAT-AP),
     with the official metadata quality score (MQA, 0–405).
  2) Eurostat SDMX – the latest published period and completeness, by country (migr_asyappctzm, migr_asytpsm).
Run: analysis/.venv/bin/python analysis/comparatie_tari.py   (after downloading the raw data, see REPLICATION)
Outputs: analysis/tari/*.csv, *.png, tari_rezultate.json
"""
import csv, json, os, re
from collections import Counter, defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
OUT = "analysis/tari"
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titleweight": "bold", "axes.titlesize": 11, "figure.dpi": 150, "savefig.bbox": "tight"})
ACCESS = pd.Timestamp("2026-11-24")
R = {}
EU_EFTA = ["AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "EL", "HU", "IE", "IT", "LV", "LT", "LU", "MT", "NL",
           "PL", "PT", "RO", "SK", "SI", "ES", "SE", "IS", "LI", "NO", "CH"]

# ------------------------------------------------------------------ 1. data.europa.eu
raw = json.load(open("comparatie_tari/data_europa_eu_rezultate_brute_accesat_2026-11-24.json"))


def en(t):
    return (t or {}).get("en") or next(iter((t or {}).values()), "")


FDP = re.compile(r"asylum|refugee|temporary protection|stateless|international protection|displaced", re.I)
NSO = re.compile(r"statisti|statistik|central statistics|office of statistics|στατιστικ|\bSCB\b|istat|\bINE\b|insee|\bCBS\b|statistikamt|statistisches", re.I)
MIG = re.compile(r"asyl|immigr|imigr|migra|interior|inneres|intérieur|home office|unutarnjih|notranje|ασύλου|ασυλου|μεταναστ|réfugiés|fremdenwesen|flucht|flüchtling", re.I)
EMERG = re.compile(r"urgen|emergency|civil protection|protecție civil", re.I)
CORE = {"cereri": re.compile(r"asylum (?:application|applicant|seeker|request|claim)|applications? for (?:asylum|international protection)|asylum[- ]seekers?", re.I),
        "decizii": re.compile(r"decision|recogni|granted|approval|rejection|refus", re.I),
        "protectie_temporara": re.compile(r"temporary protection", re.I),
        "refugiati_stoc": re.compile(r"beneficiar\w* of international protection|recognised refugees|refugee status|persons? (?:with|granted) (?:international )?protection|\bnumber of refugees|\brefugees? (?:by|population|stock|living|resident)", re.I),
        "apatrizi": re.compile(r"stateless", re.I)}
OPER = re.compile(r"centre|center|camp|transit|accommodation|shelter|housing|location|address|map\b|contact|amount|paid|payment|collected|settlement|decont|sums?\b", re.I)
MR = {"csv", "xlsx", "xls", "json", "xml", "ods", "sdmx", "api", "geojson", "parquet", "rdf", "tsv", "px", "json-ld", "jsonld"}
rows = []
for x in raw:
    t = en(x.get("title"))
    if not FDP.search(t):
        continue
    cc = ((x.get("country") or {}).get("id") or "").upper()
    cc = {"GR": "EL"}.get(cc, cc)
    pub = (x.get("publisher") or {}).get("name") or ""
    fmts = {re.sub(r"[^a-z\-]", "", str(((d.get("format") or {}).get("id") or "")).lower()) for d in (x.get("distributions") or [])}
    kind = "institut de statistică" if NSO.search(pub) else "autoritate de migrație/interne" if MIG.search(pub) else "situații de urgență" if EMERG.search(pub) else ("necunoscut" if not pub else "alte instituții")
    mod = pd.to_datetime(x.get("modified") or x.get("issued"), errors="coerce", utc=True)
    rows.append({"tara": cc, "titlu_en": t[:160], "editor": pub, "tip_editor": kind, "formate": "|".join(sorted(f for f in fmts if f)),
                 "machine_readable": bool(fmts & MR), "mqa": (x.get("quality_meas") or {}).get("scoring"),
                 "modificat": mod.tz_convert(None) if pd.notna(mod) else pd.NaT,
                 "operational": bool(OPER.search(t)),
                 **{k: (bool(rx.search(t)) and not OPER.search(t)) for k, rx in CORE.items()}})
DF = pd.DataFrame(rows)
DF.to_csv(f"{OUT}/T1_seturi_FDP_data_europa_eu.csv", index=False)
DF["recent_12l"] = DF.modificat >= ACCESS - pd.Timedelta(days=365)
prof = []
for c in EU_EFTA:
    s = DF[DF.tara == c]
    n = len(s)
    prof.append({"tara": c, "seturi": n,
                 "acoperire_statistici_baza": sum(s[k].any() for k in CORE) / len(CORE) if n else 0,
                 "pondere_machine_readable": s.machine_readable.mean() if n else np.nan,
                 "MQA_median_pct": (s.mqa >= 221).mean() * 100 if n and s.mqa.notna().any() else np.nan,  # % of datasets with MQA “good” or “excellent” (official threshold 221)
                 "zile_de_la_ultima_actualizare": (ACCESS - s.modificat.max()).days if n and s.modificat.notna().any() else np.nan,
                 "actualitate_scor": (lambda d: 100 if d <= 45 else 67 if d <= 90 else 33 if d <= 365 else 0)((ACCESS - s.modificat.max()).days) if n and s.modificat.notna().any() else np.nan,
                 "pondere_operational": s.operational.mean() if n else np.nan,
                 "institutul_de_statistica_publica": bool((s.tip_editor == "institut de statistică").any()),
                 "editori": s.editor.nunique() if n else 0,
                 "pondere_de_la_institutul_de_statistica": (s.tip_editor == "institut de statistică").mean() if n else np.nan})
PF = pd.DataFrame(prof).set_index("tara")
PF.to_csv(f"{OUT}/T2_profil_tari_portal.csv")
has = PF[PF.seturi > 0]
R["T1"] = {"seturi_brute": len(raw), "seturi_FDP_dupa_filtru_titlu": len(DF), "tari_EU_EFTA_cu_cel_putin_un_set": int((PF.seturi > 0).sum()),
           "tari_fara_niciun_set": PF.index[PF.seturi == 0].tolist(),
           "tari_unde_institutul_de_statistica_publica": PF.index[PF.institutul_de_statistica_publica].tolist(),
           "RO": PF.loc["RO"].to_dict(), "mediana_tari_cu_date": has.median(numeric_only=True).to_dict(),
           "RO_tip_editor": DF[DF.tara == "RO"].tip_editor.value_counts().to_dict(),
           "RO_rang_volum": int((PF.seturi > PF.loc["RO", "seturi"]).sum() + 1),
           "RO_rang_acoperire": int((has.acoperire_statistici_baza > PF.loc["RO", "acoperire_statistici_baza"]).sum() + 1),
           "corelatie_volum_acoperire_spearman": [float(v) for v in stats.spearmanr(has.seturi, has.acoperire_statistici_baza)]}

fig, ax = plt.subplots(1, 2, figsize=(13, 6), gridspec_kw={"width_ratios": [1, 1.5]})
o = PF.sort_values("seturi")
cols = {"institut de statistică": "#2a78d6", "autoritate de migrație/interne": "#eb6834", "situații de urgență": "#e34948", "alte instituții": "#1baf7a", "necunoscut": "#a9b3b8"}
left = np.zeros(len(o))
for k, col in cols.items():
    v = np.array([(DF[(DF.tara == c)].tip_editor == k).sum() for c in o.index])
    ax[0].barh(o.index, v, left=left, color=col, height=.7, label={"institut de statistică": "national statistical institute", "autoritate de migrație/interne": "migration / interior authority",
               "situații de urgență": "emergency services", "alte instituții": "other institutions", "necunoscut": "unknown"}[k])
    left += v
ax[0].set_xscale("symlog", linthresh=10); ax[0].set_xlabel("datasets (log scale)"); ax[0].legend(frameon=False, fontsize=8, loc="lower right")
ax[0].set_title("T1. Datasets on asylum, refugees and stateless persons\non national portals (data.europa.eu)")
for lbl in ax[0].get_yticklabels():
    if lbl.get_text() == "RO":
        lbl.set_color("#eb6834"); lbl.set_fontweight("bold")
H = has[["acoperire_statistici_baza", "pondere_machine_readable", "MQA_median_pct", "actualitate_scor"]].copy()
H[["acoperire_statistici_baza", "pondere_machine_readable"]] *= 100
H = H.sort_values("acoperire_statistici_baza", ascending=False)
im = ax[1].imshow(H.values, cmap="Blues", vmin=0, vmax=100, aspect="auto")
ax[1].set_yticks(range(len(H))); ax[1].set_yticklabels(H.index)
ax[1].set_xticks(range(4)); ax[1].set_xticklabels(["core statistics\ncoverage (D1)", "open format\n(D2)", "% MQA metadata\n≥ good (D5)", "last update\n(D3)"], fontsize=8.5)
for i in range(H.shape[0]):
    for j in range(H.shape[1]):
        v = H.values[i, j]
        ax[1].text(j, i, "–" if np.isnan(v) else f"{v:.0f}", ha="center", va="center", fontsize=7.5, color="white" if (not np.isnan(v) and v > 60) else "#132029")
for lbl in ax[1].get_yticklabels():
    if lbl.get_text() == "RO":
        lbl.set_color("#eb6834"); lbl.set_fontweight("bold")
ax[1].set_title("Automatic country profile (0–100), same rules as the pilot")
fig.savefig(f"{OUT}/T1_portaluri_nationale.png"); plt.close(fig)

# ------------------------------------------------------------------ 2. Eurostat: timeliness and completeness by country
def eu_series(path):
    d = defaultdict(dict)
    for r in csv.DictReader(open(path)):
        if r["OBS_VALUE"] != "":
            d[r["geo"]][r["TIME_PERIOD"]] = float(r["OBS_VALUE"])
    return d


app = eu_series("eurostat_RO/comparatie_UE/migr_asyappctzm_UE_total.csv")
tp = eu_series("eurostat_RO/comparatie_UE/migr_asytpsm_UE_total.csv")
er = []
for c in EU_EFTA:
    a, t = app.get(c, {}), tp.get(c, {})
    la, lt = (max(a) if a else None), (max(t) if t else None)
    exp_a = pd.period_range("2022-01", la, freq="M") if la else []
    er.append({"tara": c, "ultima_luna_cereri": la, "ultima_luna_PT": lt,
               "decalaj_luni_cereri": (pd.Period("2026-11", "M") - pd.Period(la, "M")).n if la else None,
               "decalaj_luni_PT": (pd.Period("2026-11", "M") - pd.Period(lt, "M")).n if lt else None,
               "completitudine_cereri_2022": len(a) / len(exp_a) if la else 0})
ER = pd.DataFrame(er).set_index("tara")
ER.to_csv(f"{OUT}/T3_eurostat_actualitate_tari.csv")
R["T3"] = {"RO": ER.loc["RO"].to_dict(), "distributie_decalaj_cereri": ER.decalaj_luni_cereri.value_counts().sort_index().to_dict(),
           "distributie_decalaj_PT": ER.decalaj_luni_PT.value_counts().sort_index().to_dict()}
fig, ax = plt.subplots(figsize=(11, 3.6))
o = ER.sort_values(["decalaj_luni_cereri", "decalaj_luni_PT"])
x = np.arange(len(o))
ax.bar(x - .2, o.decalaj_luni_cereri, .4, color="#2a78d6", label="asylum applications (migr_asyappctzm)")
ax.bar(x + .2, o.decalaj_luni_PT, .4, color="#eb6834", label="TP stock (migr_asytpsm)")
ax.set_xticks(x); ax.set_xticklabels(o.index, fontsize=8)
for lbl in ax.get_xticklabels():
    if lbl.get_text() == "RO":
        lbl.set_color("#eb6834"); lbl.set_fontweight("bold")
ax.set_ylabel("months between latest period and Nov 2026"); ax.legend(frameon=False); ax.set_title("T3. Timeliness on Eurostat, by country (same D3 rule, common source)")
fig.savefig(f"{OUT}/T3_eurostat_actualitate.png"); plt.close(fig)

json.dump(R, open(f"{OUT}/tari_rezultate.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
print(json.dumps(R, ensure_ascii=False, default=str)[:3000])
