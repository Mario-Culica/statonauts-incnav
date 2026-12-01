"""Accesibilitatea și găsibilitatea produselor publicate (componente automate pentru D2 și D7).

A1  Audit tehnic de accesibilitate pentru PDF-uri (proxy pentru WCAG / PDF-UA):
    structură etichetată (StructTreeRoot / MarkInfo), limbă declarată (/Lang), titlu în metadate,
    strat de text (caractere/pagină), dimensiune (MB/pagină). Producători naționali vs internaționali.
A2  Test de găsibilitate pe portalul național (CKAN data.gov.ro): pentru căutări pe care le-ar face un utilizator,
    în ce poziție apare primul set IGI cu statistici de azil / protecție temporară? (reciprocal rank)
Rulare: analysis/.venv/bin/python analysis/accesibilitate.py
"""
import glob, json, os, re, urllib.parse, urllib.request

import fitz
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.proportion import proportion_confint

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
OUT = "analysis/accesibilitate"
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titleweight": "bold", "axes.titlesize": 11, "figure.dpi": 150, "savefig.bbox": "tight"})
R = {}

GROUPS = {
    "național": ["IGI/1_Buletin_Migratia_si_Azilul/*.pdf", "IGI/2_Analize_anuale/*.pdf", "DATA_USE/Strategii_nationale/SNI_2026*.pdf",
                 "DATA_USE/Integrare_ANOFM_Educatie/*.pdf"],
    "internațional": ["UNHCR/rapoarte/*.pdf", "DATA_USE/UNHCR/*.pdf", "DATA_USE/AIDA/*.pdf", "Surse_complementare/EUAA*.pdf",
                      "Surse_complementare/EC_*.pdf", "Surse_complementare/Lot3_evaluari_si_sondaje/*.pdf", "EGRISS/*.pdf"],
}
rows = []
for grp, pats in GROUPS.items():
    for pat in pats:
        for f in sorted(glob.glob(pat)):
            if "accesat" in f or "pagina" in f:
                continue  # PDF-uri generate de noi din HTML – excluse
            try:
                d = fitz.open(f)
            except Exception:
                continue
            cat = d.pdf_catalog()
            tagged = d.xref_get_key(cat, "StructTreeRoot")[0] != "null"
            marked = "true" in d.xref_get_key(cat, "MarkInfo")[1].lower() or d.xref_get_key(cat, "MarkInfo/Marked")[1] == "true"
            lang = d.xref_get_key(cat, "Lang")[1].strip("()")
            n = len(d)
            chars = sum(len(p.get_text()) for p in d[: min(n, 15)]) / min(n, 15)
            rows.append({"grup": grp, "fisier": f, "pagini": n, "MB_per_pagina": os.path.getsize(f) / 1e6 / n,
                         "etichetat": bool(tagged), "marked": bool(marked), "limba_declarata": lang not in ("null", ""),
                         "titlu_metadate": bool((d.metadata or {}).get("title", "").strip()),
                         "caractere_pe_pagina": chars, "strat_text": chars > 200,
                         "producator": (d.metadata or {}).get("producer", "")[:40]})
A = pd.DataFrame(rows)
A.to_csv(f"{OUT}/A1_audit_pdf.csv", index=False)
crit = ["etichetat", "limba_declarata", "titlu_metadate", "strat_text"]
A["scor_accesibilitate"] = A[crit].mean(axis=1) * 100
summ = {}
for g, s in A.groupby("grup"):
    summ[g] = {"n": len(s), **{c: float(s[c].mean()) for c in crit}, "scor_mediu": float(s.scor_accesibilitate.mean()),
               "MB_per_pagina_median": float(s.MB_per_pagina.median())}
tests = {}
for c in crit:
    a = A[A.grup == "național"][c]; b = A[A.grup == "internațional"][c]
    tests[c] = float(stats.fisher_exact([[a.sum(), len(a) - a.sum()], [b.sum(), len(b) - b.sum()]])[1])
mw = stats.mannwhitneyu(A[A.grup == "național"].scor_accesibilitate, A[A.grup == "internațional"].scor_accesibilitate)
R["A1"] = {"pe_grup": summ, "fisher_p_pe_criteriu": tests, "mann_whitney_scor_p": float(mw.pvalue),
           "IGI_buletine_etichetate": f"{int(A[A.fisier.str.contains('Buletin')].etichetat.sum())}/{int(A.fisier.str.contains('Buletin').sum())}"}
fig, ax = plt.subplots(figsize=(9, 3.6))
x = np.arange(len(crit)); w = .38
for i, (g, col) in enumerate((("național", "#eb6834"), ("internațional", "#2a78d6"))):
    s = A[A.grup == g]
    v = [s[c].mean() * 100 for c in crit]
    ci = [proportion_confint(int(s[c].sum()), len(s), method="wilson") for c in crit]
    ax.bar(x + (i - .5) * w, v, w, color=col, label=f"{ {'național': 'national', 'internațional': 'international'}[g] } (n={len(s)})",
           yerr=[[max(0, vv - lo * 100) for vv, (lo, hi) in zip(v, ci)], [max(0, hi * 100 - vv) for vv, (lo, hi) in zip(v, ci)]], capsize=3)
ax.set_xticks(x); ax.set_xticklabels(["tagged structure\n(screen readers)", "declared language", "title in metadata", "text layer"])
ax.set_ylabel("% of PDFs (95% CI)"); ax.set_ylim(0, 105); ax.legend(frameon=False)
ax.set_title("A1. Technical accessibility of PDFs: national vs international producers")
fig.savefig(f"{OUT}/A1_accesibilitate_pdf.png"); plt.close(fig)

# ------------------------------------------------------------------ A2 găsibilitate pe data.gov.ro
queries = ["azil", "cereri de azil", "solicitanti azil", "protectie temporara", "refugiati", "refugiati ucraina", "ucraineni",
           "imigrari", "straini", "protectie internationala", "apatrizi", "statistici azil"]
TARGET = re.compile(r"protec[țţ]ie temporar|solicit[ăa]ri azil|cereri de azil", re.I)
fr = []
for q in queries:
    u = "https://data.gov.ro/api/3/action/package_search?" + urllib.parse.urlencode({"q": q, "rows": 50})
    try:
        res = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60))["result"]
    except Exception as e:
        fr.append({"cautare": q, "rezultate": None, "pozitia_primului_set_IGI": None, "eroare": str(e)[:60]}); continue
    pos = next((i + 1 for i, p in enumerate(res["results"]) if "imigr" in ((p.get("organization") or {}).get("title", "")).lower() and TARGET.search(p["title"])), None)
    top10_igi = sum("imigr" in ((p.get("organization") or {}).get("title", "")).lower() for p in res["results"][:10])
    fr.append({"cautare": q, "rezultate": res["count"], "pozitia_primului_set_IGI": pos, "seturi_IGI_in_top10": top10_igi})
F = pd.DataFrame(fr)
F["reciprocal_rank"] = F.pozitia_primului_set_IGI.apply(lambda p: 1 / p if p and p == p else 0)
F.to_csv(f"{OUT}/A2_gasibilitate_data_gov_ro.csv", index=False)
R["A2"] = {"cautari": len(F), "MRR": float(F.reciprocal_rank.mean()), "gasit_in_top10": int((F.pozitia_primului_set_IGI <= 10).sum()),
           "negasit_in_top50": int(F.pozitia_primului_set_IGI.isna().sum()), "detalii": F.to_dict("records")}
fig, ax = plt.subplots(figsize=(9, 3.8))
F2 = F.sort_values("reciprocal_rank")
Q_EN = {"azil": "asylum", "cereri de azil": "asylum applications", "solicitanti azil": "asylum seekers", "protectie temporara": "temporary protection",
        "refugiati": "refugees", "refugiati ucraina": "refugees Ukraine", "ucraineni": "Ukrainians", "imigrari": "immigration", "straini": "foreigners",
        "protectie internationala": "international protection", "apatrizi": "stateless persons", "statistici azil": "asylum statistics"}  # chart labels only
ax.barh([f"\"{q}\" ({Q_EN.get(q, q)})" for q in F2.cautare], F2.reciprocal_rank, color=["#2a78d6" if v >= .5 else "#eda100" if v > 0 else "#e34948" for v in F2.reciprocal_rank], height=.6)
for i, (p, n) in enumerate(zip(F2.pozitia_primului_set_IGI, F2.rezultate)):
    ax.text(0.01 if not p or p != p else F2.reciprocal_rank.iloc[i] + .01, i, f"rank {int(p)} of {n}" if p and p == p else f"not found in top 50 ({n} result{'' if n == 1 else 's'})", va="center", fontsize=8)
ax.set_xlim(0, 1.25); ax.set_xlabel("1 / rank of the first relevant IGI dataset (reciprocal rank)")
ax.set_title(f"A2. Findability on data.gov.ro – MRR = {R['A2']['MRR']:.2f}")
fig.savefig(f"{OUT}/A2_gasibilitate.png"); plt.close(fig)
json.dump(R, open(f"{OUT}/accesibilitate_rezultate.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
print(json.dumps(R, ensure_ascii=False, default=str)[:2500])
