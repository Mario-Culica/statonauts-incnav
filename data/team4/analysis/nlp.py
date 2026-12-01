"""NLP pe corpusul de documente (PDF/HTML) colectat pentru România.

Rulare: analysis/.venv/bin/python analysis/nlp.py
Ieșiri: analysis/nlp/*.png, *.csv, nlp_rezultate.json

N1  Construirea corpusului (pagini, cuvinte, limbă – detecție pe cuvinte de legătură)
N2  Extragerea automată a afirmațiilor numerice (cereri de azil, beneficiari PT) cu an și context
N3  Audit automat de coerență: fiecare cifră extrasă comparată cu Eurostat (D6 scalat la ~150 de documente)
N4  Amprenta citărilor: cine citează Eurostat, INS, IGI, UNHCR, IOM, EUAA, data.gov.ro
N5  Topic modeling (TF-IDF + NMF) pe pagini, separat RO / EN
N6  Validare: eșantion de afirmații extrase pentru verificare manuală (precizia extracției)
"""
import csv, json, os, re
from collections import Counter, defaultdict

import warnings
warnings.filterwarnings("ignore")
import fitz
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.decomposition import NMF
from sklearn.feature_extraction.text import TfidfVectorizer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
OUT = "analysis/nlp"
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titleweight": "bold", "axes.titlesize": 11, "figure.dpi": 150, "savefig.bbox": "tight"})
SEED = 2026
R = {}

# ------------------------------------------------------------------ N1 corpus
GROUPS = [
    ("IGI · buletine", "IGI/1_Buletin_Migratia_si_Azilul/*.pdf"),
    ("IGI · analize anuale", "IGI/2_Analize_anuale/*.pdf"),
    ("IGI · comunicate", "IGI/3_Comunicate/*.pdf"),
    ("Strategii naționale", "DATA_USE/Strategii_nationale/*.pdf"),
    ("ANOFM / Educație", "DATA_USE/Integrare_ANOFM_Educatie/*.pdf"),
    ("AIDA (ECRE)", "DATA_USE/AIDA/*.pdf"),
    ("UNHCR · rapoarte", "UNHCR/rapoarte/*.pdf"),
    ("UNHCR · RRP/SEIS", "DATA_USE/UNHCR/*.pdf"),
    ("UNHCR · grupuri de lucru", "Surse_complementare/UNHCR_working_groups/*/*.pdf"),
    ("UNHCR · primite echipă", "UNHCR/rapoarte_primite_de_la_echipa/*.pdf"),
    ("Evaluări & sondaje", "Surse_complementare/Lot3_evaluari_si_sondaje/*.pdf"),
    ("UE (EUAA, CE)", "Surse_complementare/*.pdf"),
]
# chart labels only (group names stay Romanian in the CSV/JSON outputs)
GRP_EN = {"IGI · buletine": "IGI · bulletins", "IGI · analize anuale": "IGI · annual analyses", "IGI · comunicate": "IGI · press releases",
          "Strategii naționale": "National strategies", "ANOFM / Educație": "ANOFM / Education", "AIDA (ECRE)": "AIDA (ECRE)",
          "UNHCR · rapoarte": "UNHCR · reports", "UNHCR · RRP/SEIS": "UNHCR · RRP/SEIS", "UNHCR · grupuri de lucru": "UNHCR · working groups",
          "UNHCR · primite echipă": "UNHCR · received by the team", "Evaluări & sondaje": "Assessments & surveys", "UE (EUAA, CE)": "EU (EUAA, EC)"}
RO_SW = {"și", "în", "de", "la", "cu", "pentru", "care", "din", "sunt", "fost", "privind", "acest", "această", "au", "nu", "pe", "prin"}
EN_SW = {"the", "and", "of", "to", "in", "for", "with", "is", "are", "was", "were", "by", "on", "this", "that", "from"}
docs, pages = [], []
for grp, pat in GROUPS:
    for f in sorted(__import__("glob").glob(pat)):
        if "pagina_" in f or "catalog_pagina" in f:
            continue
        try:
            d = fitz.open(f)
        except Exception:
            continue
        txts = [" ".join(p.get_text().split()) for p in d]
        words = " ".join(txts).lower().split()
        ro = sum(w in RO_SW for w in words); en = sum(w in EN_SW for w in words)
        lang = "ro" if ro > en else "en"
        yr = re.findall(r"20(?:1\d|2[0-6])", os.path.basename(f)) or re.findall(r"20(?:1\d|2[0-6])", " ".join(txts[:2])[:3000])
        doc = {"doc_id": len(docs), "grup": grp, "fisier": f, "pagini": len(d), "cuvinte": len(words), "limba": lang,
               "an_doc": int(yr[0]) if yr else None}
        docs.append(doc)
        for i, t in enumerate(txts):
            if len(t) > 200:
                pages.append({"doc_id": doc["doc_id"], "grup": grp, "pagina": i + 1, "limba": lang, "text": t})
D = pd.DataFrame(docs)
P = pd.DataFrame(pages)
D.to_csv(f"{OUT}/N1_corpus_documente.csv", index=False)
R["N1"] = {"documente": len(D), "pagini": int(D.pagini.sum()), "cuvinte": int(D.cuvinte.sum()),
           "pe_limba": D.limba.value_counts().to_dict(), "pe_grup": D.groupby("grup").agg(n=("doc_id", "count"), pagini=("pagini", "sum")).to_dict("index")}

# ------------------------------------------------------------------ N2 extragerea afirmațiilor numerice
NUM = r"(\d{1,3}(?:[.,\s]\d{3})+|\d+)"
PATTERNS = [
    ("cereri_azil", "ro", re.compile(NUM + r"\s+(?:de\s+)?(?:noi\s+)?cereri\s+(?:de\s+azil|de\s+protec[țţ]ie\s+interna[țţ]ional[ăa])", re.I)),
    ("cereri_azil", "ro", re.compile(r"cereri(?:lor)?\s+de\s+azil[^.;:]{0,40}?(?:înregistrate|depuse)[^.;:]{0,25}?\s" + NUM + r"(?!\s*%)", re.I)),
    ("cereri_azil", "en", re.compile(NUM + r"\s+(?:new\s+|first[- ]time\s+)?(?:asylum\s+applications|applications\s+for\s+international\s+protection|asylum\s+claims)", re.I)),
    ("beneficiari_PT", "ro", re.compile(NUM + r"\s+(?:de\s+)?(?:beneficiari|persoane|cetățeni\s+ucraineni)[^.;:]{0,30}?protec[țţ]i\w*\s+temporar", re.I)),
    ("beneficiari_PT", "en", re.compile(NUM + r"\s+(?:beneficiaries\s+of\s+temporary\s+protection|temporary\s+protection\s+(?:holders|beneficiaries)|persons?\s+(?:with|granted)\s+temporary\s+protection)", re.I)),
]
PARTIAL = re.compile(r"primele\s+\d+\s+luni|cele\s+\d+\s+luni|\b\d+\s+luni|1\s+ianuarie\s*[-–]|semestr|trimestr|first\s+(?:half|quarter|\d+\s+months)|ianuarie\s*[-–]|january\s*[-–]|since|de\s+la\s+(?:începutul|izbucnirea|declanșarea)|cumulat|total\s+de\s+la|luna|month|week|săptămân", re.I)


SCOPE = re.compile(r"accelerat|ucrainen|ukrainian|cet[ăa][țţ]eni(?:lor)?\s+(?:ucr|sir|afg)|centr\w*\s+regional|regional\s+centre|r[ăa]d[ăa]u[țţ]i|gala[țţ]i|timi[șş]oara|bucure[șş]ti|giurgiu|maramure|poli[țţ]i(?:a|ei)\s+de\s+frontier|border\s+police|first[- ]time|ulterioar|subsequent|dublin|minori|minors|unaccompanied|neînso[țţ]i|slovak|poland|polonia|bulgari|hungar|ungaria|moldov|germany|germania|eu\+|eu-27|eu27|europe|statelor\s+membre|member\s+states", re.I)


def year_for(s, pos):
    """Anul cel mai apropiat care PRECEDE numărul în aceeași propoziție; altfel cel mai apropiat după."""
    ys = [(m.start(), int(m.group(1))) for m in re.finditer(r"\b(20(?:1\d|2[0-6]))\b", s)]
    if not ys:
        return None
    before = [y for p, y in ys if p < pos]
    return before[-1] if before else min(ys, key=lambda t: abs(t[0] - pos))[1]


def to_int(s):
    s2 = re.sub(r"[.,\s]", "", s)
    return int(s2) if s2.isdigit() else None


claims = []
for pg in pages:
    sents = re.split(r"(?<=[.;!?])\s+(?=[A-ZĂÂÎȘȚ])", pg["text"])
    for s in sents:
        for metric, lang, rx in PATTERNS:
            for m in rx.finditer(s):
                v = to_int(m.group(1))
                if v is None or v < 10 or 1900 <= v <= 2030:
                    continue
                pre = s[max(0, m.start(1) - 1):m.start(1)]
                if pre and not pre.isspace() and pre not in "(„\"":
                    continue  # număr lipit de cuvântul anterior = notă de subsol (ex. „units.43”)
                start = m.start()
                yr = year_for(s, start)
                window = s[max(0, start - 140):m.end() + 60]
                claims.append({"doc_id": pg["doc_id"], "grup": pg["grup"], "pagina": pg["pagina"], "metric": metric, "valoare": v,
                               "an": yr, "partial_sau_cumul": bool(PARTIAL.search(window)), "scope_specific": bool(SCOPE.search(window)), "propozitie": s[:350]})
C = pd.DataFrame(claims).drop_duplicates(subset=["doc_id", "metric", "valoare", "an"])
R["N2"] = {"afirmatii_extrase": int(len(C)), "pe_metric": C.metric.value_counts().to_dict(),
           "cu_an_identificat": int(C.an.notna().sum()), "marcate_partial_sau_cumul": int(C.partial_sau_cumul.sum())}

# ------------------------------------------------------------------ N3 audit de coerență vs Eurostat
es = defaultdict(float)
for r in csv.DictReader(open("eurostat_RO/migr_asyappctzm_RO_linear.csv")):
    if r["citizen"] == "TOTAL" and r["sex"] == "T" and r["age"] == "TOTAL" and r["applicant"] == "TOTAL":
        es[int(r["TIME_PERIOD"][:4])] += float(r["OBS_VALUE"])
tp = {}
for r in csv.DictReader(open("eurostat_RO/migr_asytpsm_RO_linear.csv")):
    if r["citizen"] == "TOTAL" and r["sex"] == "T" and r["age"] == "TOTAL":
        tp[r["TIME_PERIOD"]] = float(r["OBS_VALUE"])
tp_year_end = {y: tp.get(f"{y}-12", tp[max(tp)]) for y in range(2022, 2027)}
tp_range = {y: (min(v for k, v in tp.items() if k.startswith(str(y))), max(v for k, v in tp.items() if k.startswith(str(y)))) for y in range(2022, 2027)}


def verdict(row):
    if row.scope_specific:
        return "necomparabil (sub-populație / altă arie)", None
    if row.an is None or pd.isna(row.an) or row.partial_sau_cumul:
        return "necomparabil (an lipsă sau perioadă parțială/cumul)", None
    y = int(row.an)
    if row.metric == "cereri_azil":
        ref = es.get(y)
        if not ref or y == 2026:
            return "necomparabil (fără total anual de referință)", None
        d = (row.valoare - ref) / ref * 100
    else:
        lo, hi = tp_range.get(y, (None, None))
        if lo is None:
            return "necomparabil", None
        if lo * .98 <= row.valoare <= hi * 1.02:
            return "coerent (în intervalul stocului din an)", 0.0
        ref = tp_year_end[y]
        d = (row.valoare - ref) / ref * 100
    if abs(d) <= 2:
        return "coerent (≤2%)", d
    if abs(d) <= 5:
        return "diferență minoră (2–5%)", d
    return "diferență >5%", d


vv = C.apply(verdict, axis=1, result_type="expand")
C["verdict"], C["dif_pct"] = vv[0], vv[1]
# nivel de încredere în cifra extrasă: probabil sub-total (ex. o cetățenie, o structură) dacă e < 20% din referință
C["posibil_subtotal"] = C.apply(lambda r: pd.notna(r.an) and ((r.metric == "cereri_azil" and int(r.an) in es and r.valoare < 0.2 * es[int(r.an)])
                                                             or (r.metric == "beneficiari_PT" and int(r.an) in tp_range and r.valoare < 0.2 * tp_range[int(r.an)][0])), axis=1)
C.to_csv(f"{OUT}/N2_N3_afirmatii_extrase_si_verificate.csv", index=False)
C.loc[C.apply(lambda r: pd.notna(r.an) and r.metric == "cereri_azil" and int(r.an) in es and r.valoare > 5 * es[int(r.an)], axis=1), "verdict"] = "necomparabil (valoare implauzibilă – probabil notă de subsol lipită)"
C.to_csv(f"{OUT}/N2_N3_afirmatii_extrase_si_verificate.csv", index=False)
comp = C[~C.verdict.str.startswith("necomparabil") & ~C.posibil_subtotal]
R["N3"] = {"comparabile": int(len(comp)), "verdicte": comp.verdict.value_counts().to_dict(),
           "pe_grup": comp.groupby("grup").verdict.apply(lambda s: s.str.startswith("coerent").mean()).round(2).to_dict(),
           "exemple_diferente_mari": comp[comp.verdict == "diferență >5%"].sort_values("dif_pct")[["grup", "metric", "an", "valoare", "dif_pct", "propozitie"]].head(8).to_dict("records")}
fig, ax = plt.subplots(1, 2, figsize=(12, 4.4))
for metric, col, a in (("cereri_azil", "#2a78d6", ax[0]), ("beneficiari_PT", "#eb6834", ax[1])):
    sub = C[(C.metric == metric) & C.an.notna() & ~C.partial_sau_cumul & ~C.posibil_subtotal]
    a.scatter(sub.an + np.random.default_rng(SEED).uniform(-.18, .18, len(sub)), sub.valoare, s=26, color=col, alpha=.75, label="figure extracted from documents")
    if metric == "cereri_azil":
        a.plot(sorted(es), [es[y] for y in sorted(es)], "k_", ms=26, mew=2.5, label="Eurostat (annual total)")
    else:
        for y, (lo, hi) in tp_range.items():
            a.vlines(y, lo, hi, color="k", lw=4, alpha=.5)
        a.plot([], [], color="k", lw=4, alpha=.5, label="Eurostat: stock range within the year")
    a.set_yscale("log"); a.set_xticks(range(2016, 2027, 2) if metric == "cereri_azil" else range(2022, 2027)); a.legend(frameon=False, fontsize=8)
ax[0].set_title("N3. Asylum applications: figures in documents vs Eurostat"); ax[1].set_title("TP beneficiaries: figures in documents vs Eurostat")
fig.savefig(f"{OUT}/N3_audit_coerenta.png"); plt.close(fig)

# ------------------------------------------------------------------ N4 amprenta citărilor
SRC = {"Eurostat": r"\bEurostat\b", "INS (stat. națională)": r"Institutul\s+Na[țţ]ional\s+de\s+Statistic|National\s+Institute\s+of\s+Statistics|\bINS\b(?!\w)",
       "IGI": r"\bIGI\b|Inspectoratul\s+General\s+pentru\s+Imigr|General\s+Inspectorate\s+for\s+Immigration|Romanian\s+Immigration",
       "UNHCR": r"\bUNHCR\b|\bICNUR\b|Înaltul\s+Comisariat", "IOM / OIM": r"\bIOM\b|\bOIM\b|International\s+Organization\s+for\s+Migration",
       "EUAA / EASO": r"\bEUAA\b|\bEASO\b", "data.gov.ro": r"data\.gov\.ro"}
cit = defaultdict(dict)
for g, sub in P.groupby("grup"):
    txt = " ".join(sub.text)
    nw = max(1, len(txt.split()))
    for k, rx in SRC.items():
        cit[g][k] = len(re.findall(rx, txt)) / nw * 10000
CT = pd.DataFrame(cit).T[list(SRC)]
CT.round(2).to_csv(f"{OUT}/N4_citari_per_10k_cuvinte.csv")
R["N4"] = {"mentiuni_per_10k_cuvinte": CT.round(2).to_dict("index"),
           "documente_care_mentioneaza_INS": int(sum(bool(re.search(SRC["INS (stat. națională)"], " ".join(P[P.doc_id == i].text))) for i in D.doc_id)),
           "documente_care_mentioneaza_Eurostat": int(sum(bool(re.search(SRC["Eurostat"], " ".join(P[P.doc_id == i].text))) for i in D.doc_id)),
           "documente_total": len(D)}
fig, ax = plt.subplots(figsize=(9, 5))
im = ax.imshow(np.log1p(CT.values), cmap="Blues", aspect="auto")
ax.set_xticks(range(CT.shape[1])); ax.set_xticklabels([{"INS (stat. națională)": "INS (national statistics)"}.get(c, c) for c in CT.columns], rotation=30, ha="right")
ax.set_yticks(range(CT.shape[0])); ax.set_yticklabels([GRP_EN.get(g, g) for g in CT.index])
for i in range(CT.shape[0]):
    for j in range(CT.shape[1]):
        v = CT.values[i, j]
        ax.text(j, i, f"{v:.1f}" if v else "0", ha="center", va="center", fontsize=8, color="white" if np.log1p(v) > np.log1p(CT.values).max() * .6 else "#132029")
ax.set_title("N4. Who is cited: mentions per 10,000 words, by document type")
fig.savefig(f"{OUT}/N4_amprenta_citari.png"); plt.close(fig)

# ------------------------------------------------------------------ N5 topic modeling
RO_STOP = list(RO_SW | {"a", "al", "ale", "ai", "se", "o", "un", "unei", "unui", "mai", "fi", "fie", "fiind", "ca", "că", "sau", "iar", "după", "până", "între", "acestea", "acestor", "acesta", "lor", "sa", "său", "sale", "precum", "astfel", "fost", "este", "sunt", "vor", "va", "poate", "pot", "foarte", "prin", "nr", "art", "alin", "anul", "an", "anului", "conform", "cadrul", "nivelul", "romania", "românia", "româniei", "igi", "migrația", "azilul", "pagina"})
topics_out = {}
for lang, stop in (("ro", RO_STOP), ("en", "english")):
    sub = P[P.limba == lang]
    vec = TfidfVectorizer(max_df=.6, min_df=4, stop_words=stop, token_pattern=r"(?u)\b[^\W\d_]{4,}\b", max_features=6000)
    X = vec.fit_transform(sub.text)
    k = 8
    nmf = NMF(k, random_state=SEED, init="nndsvda", max_iter=600).fit(X)
    W = nmf.transform(X)
    terms = np.array(vec.get_feature_names_out())
    tops = {f"T{i + 1}": terms[np.argsort(c)[::-1][:9]].tolist() for i, c in enumerate(nmf.components_)}
    # do no harm (audit 28.11.2026): un topic format din nume de persoane (lista de autori a unui document) se redactează
    # automat, înainte de salvare și de grafic. Lista conține doar amprente SHA-256, nu numele în clar.
    _hp = "analysis/input/redactare_termeni_sha256.txt"
    if os.path.exists(_hp):
        import hashlib
        _H = set(open(_hp, encoding="utf-8").read().split())
        for _t, _w in tops.items():
            if sum(hashlib.sha256(x.lower().encode()).hexdigest() in _H for x in _w) >= 3:
                tops[_t] = ["[redactat: nume de persoane din lista de autori a unui document]"]
    mix = pd.DataFrame(W, columns=list(tops)).assign(grup=sub.grup.values).groupby("grup").mean()
    mix = mix.div(mix.sum(axis=1), axis=0)
    topics_out[lang] = {"pagini": int(X.shape[0]), "vocabular": int(X.shape[1]), "topicuri": tops, "reconstructie_err": float(nmf.reconstruction_err_),
                        "mix_pe_grup": mix.round(3).to_dict("index")}
    fig, ax = plt.subplots(figsize=(11, .45 * len(mix) + 2.2))
    im = ax.imshow(mix.values, cmap="Oranges", aspect="auto", vmin=0)
    ax.set_yticks(range(len(mix))); ax.set_yticklabels([GRP_EN.get(g, g) for g in mix.index])
    ax.set_xticks(range(k)); ax.set_xticklabels([f"{t}\n" + ("[redacted:\npersonal\nnames]" if w[0].startswith("[redactat") else "\n".join(w[:3])) for t, w in tops.items()], fontsize=7.5)
    ax.set_title(f"N5. NMF topics ({'Romanian-language documents' if lang == 'ro' else 'English-language documents'}) – mean share by document type")
    plt.colorbar(im, ax=ax, fraction=.02)
    fig.savefig(f"{OUT}/N5_topicuri_{lang}.png"); plt.close(fig)
R["N5"] = topics_out

# ------------------------------------------------------------------ N6 eșantion de validare
rng = np.random.default_rng(SEED)
samp = C.iloc[rng.choice(len(C), size=min(40, len(C)), replace=False)][["doc_id", "grup", "pagina", "metric", "valoare", "an", "partial_sau_cumul", "scope_specific", "verdict", "propozitie"]]
samp["corect_metric(0/1)"] = ""; samp["corect_valoare(0/1)"] = ""; samp["corect_an(0/1)"] = ""
samp.to_csv(f"{OUT}/N6_esantion_validare_extractie_nou.csv", index=False)  # eșantionul etichetat manual: N6_validare_manuala_etichetata.csv

json.dump(R, open(f"{OUT}/nlp_rezultate.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
for k, v in R.items():
    print(k, json.dumps(v, ensure_ascii=False, default=str)[:1200])
