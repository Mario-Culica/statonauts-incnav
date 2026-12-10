"""IncNav – Data Dissemination: Romania pilot (UNHCR Datathon 2026, Team 4).

Run (from the project folder):  python3 analysis/pipeline.py
Dependencies: Python ≥3.9, numpy, PyMuPDF (fitz). The rest is the standard library.
Inputs: the files downloaded into the project folder + analysis/input/coding_sheet_core_statistics.csv
Outputs:  analysis/out/*.csv and analysis/out/results.json

Each indicator has: a definition, a numerator/denominator, the scoring rule and the evidence sources.
Common 0–100 scale; IncNav categories: Very high ≥75, High 50–74.9, Low 25–49.9, Very low <25.
"""
import csv, datetime as dt, glob, html, json, os, re, statistics, zipfile
from collections import Counter, defaultdict

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
OUT = "analysis/out"
os.makedirs(OUT, exist_ok=True)
ACCESS_DATE = dt.date(2026, 11, 24)
R = {}  # results for the report

CORE = {
    "S1": "Cereri de azil (flux)",
    "S2": "Decizii în primă instanță",
    "S3": "Cereri în curs (stoc)",
    "S4": "Beneficiari protecție internațională (stoc)",
    "S5": "Beneficiari protecție temporară (stoc)",
    "S6": "Persoane apatride (stoc)",
}


def category(score):
    if score is None:
        return "n/a"
    return "Very high" if score >= 75 else "High" if score >= 50 else "Low" if score >= 25 else "Very low"


def write_csv(name, rows, fields=None):
    if not rows:
        return
    fields = fields or list(rows[0].keys())
    with open(f"{OUT}/{name}", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


# ---------------------------------------------------------------- XLSX utilities (without openpyxl)
def xlsx_cells(path, sheet_idx):
    z = zipfile.ZipFile(path)
    ss = []
    if "xl/sharedStrings.xml" in z.namelist():
        ss = [html.unescape(re.sub("<[^>]+>", "", x)) for x in
              re.findall(r"<si>(.*?)</si>", z.read("xl/sharedStrings.xml").decode("utf-8"), re.S)]
    try:
        x = z.read(f"xl/worksheets/sheet{sheet_idx}.xml").decode("utf-8")
    except KeyError:
        return {}
    cells = {}
    for ref, attrs, v in re.findall(r'<c r="([A-Z]+\d+)"([^>]*)>(?:<f>.*?</f>)?<v>([^<]*)</v>', x):
        cells[ref] = ss[int(v)] if 't="s"' in attrs else v
    return cells


def xlsx_table(path, sheet_idx):
    """Returns {'sex': {...}, 'age': {...}, 'total': n} for the IGI sheets (fixed layout: A/B sex, C/D age)."""
    c = xlsx_cells(path, sheet_idx)
    if not c:
        return None
    sex, age, total = {}, {}, None
    for ref, v in c.items():
        col, row = re.match(r"([A-Z]+)(\d+)", ref).groups()
        if col == "A" and v in ("F", "M"):
            sex[v] = int(float(c.get("B" + row, 0) or 0))
        if col == "A" and v == "Grand Total":
            total = int(float(c.get("B" + row, 0) or 0))
        if col == "C" and v not in ("Interval varsta", "Varsta", "Grand Total", "") and ("C" + row) == ref:
            if ("D" + row) in c:
                try:
                    age[v] = int(float(c["D" + row]))
                except ValueError:
                    pass
    return {"sex": sex, "age": age, "total": total}


# ---------------------------------------------------------------- 1. Eurostat
def eurostat(code, **flt):
    out = {}
    with open(f"eurostat_RO/{code}_RO_linear.csv") as fh:
        for x in csv.DictReader(fh):
            if all(x.get(k) == v for k, v in flt.items()) and x["OBS_VALUE"] != "":
                out[x["TIME_PERIOD"]] = int(float(x["OBS_VALUE"]))
    return out


es_app = eurostat("migr_asyappctzm", citizen="TOTAL", sex="T", age="TOTAL", applicant="TOTAL")
es_app_ua = eurostat("migr_asyappctzm", citizen="UA", sex="T", age="TOTAL", applicant="TOTAL")
es_tp = eurostat("migr_asytpsm", citizen="TOTAL", sex="T", age="TOTAL")
es_pend = eurostat("migr_asypenctzm", citizen="TOTAL", sex="T", age="TOTAL")
es_app_year = Counter()
for p, v in es_app.items():
    es_app_year[p[:4]] += v

# ---------------------------------------------------------------- 2. IGI open data (data.gov.ro)
cat = json.load(open("IGI/5_data_gov_ro_XLSX/IGI_data_gov_ro_catalog_complet.json"))
log = {r["url"]: r for r in csv.DictReader(open("IGI/5_data_gov_ro_XLSX/_jurnal_descarcare.csv"))}
LUNI = {"IANUARIE": 1, "FEBRUARIE": 2, "MARTIE": 3, "APRILIE": 4, "MAI": 5, "IUNIE": 6, "IULIE": 7,
        "AUGUST": 8, "SEPTEMBRIE": 9, "OCTOMBRIE": 10, "NOIEMBRIE": 11, "DECEMBRIE": 12}
releases = []
for p in cat:
    created = dt.date.fromisoformat(p["metadata_created"][:10])
    if created.year < 2022:
        continue
    t = " ".join(p["title"].upper().split())
    kind, start, end = None, None, None
    m = re.search(r"LUNA (\w+) (20\d\d)", t)
    if m and m[1] in LUNI:
        y, mo = int(m[2]), LUNI[m[1]]
        start = dt.date(y, mo, 1)
        end = dt.date(y + (mo == 12), mo % 12 + 1, 1) - dt.timedelta(1)
        kind = "lunar"
    else:
        ds = re.findall(r"(\d{1,2})\s*\.\s*(\d{1,2})\s*\.\s*(20\d\d)", t)
        if ds:
            d, mo, y = map(int, ds[-1])
            end = dt.date(y, mo, d)
            start = end - dt.timedelta(6)
            kind = "săptămânal"
    files = [log.get(r["url"], {}).get("fisier_local", "") for r in p.get("resources", [])]
    files = [f for f in files if f]
    rec = {"dataset": p["name"], "title": p["title"].strip(), "kind": kind or "ad-hoc",
           "period_start": start.isoformat() if start else "", "period_end": end.isoformat() if end else "",
           "published": created.isoformat(), "lag_days": (created - end).days if end else "",
           "license": p.get("license_id"), "notes": (p.get("notes") or "").strip(),
           "n_files": len(files), "file": files[0] if files else ""}
    if files and kind == "lunar":
        f = "IGI/5_data_gov_ro_XLSX/" + files[0]
        pt, ca = xlsx_table(f, 1), xlsx_table(f, 2)
        rec["PT_total"] = pt["total"] if pt else ""
        rec["CA_total"] = ca["total"] if ca else ""
        rec["_pt"], rec["_ca"] = pt, ca
    releases.append(rec)
releases.sort(key=lambda r: (r["period_end"] or r["published"]))
write_csv("igi_opendata_releases.csv", [{k: v for k, v in r.items() if not k.startswith("_")} for r in releases],
          ["dataset", "title", "kind", "period_start", "period_end", "published", "lag_days", "license", "notes",
           "n_files", "file", "PT_total", "CA_total"])

monthly = [r for r in releases if r["kind"] == "lunar"]
weekly = [r for r in releases if r["kind"] == "săptămânal"]
lag_m = [r["lag_days"] for r in monthly]
lag_w = [r["lag_days"] for r in weekly]

# regularity: the last 24 complete months before the access date, excluding the current month
exp_months = []
y, m = 2024, 11
while (y, m) <= (2026, 10):
    exp_months.append((y, m))
    y, m = (y + 1, 1) if m == 12 else (y, m + 1)
have = {(dt.date.fromisoformat(r["period_end"]).year, dt.date.fromisoformat(r["period_end"]).month): r for r in monthly}
month_status = []
for ym in exp_months:
    r = have.get(ym)
    status = "lipsă" if r is None else ("fără fișier" if not r["n_files"] else "publicat")
    month_status.append({"month": f"{ym[0]}-{ym[1]:02d}", "status": status,
                         "lag_days": r["lag_days"] if r else ""})
write_csv("igi_regularity_24m.csv", month_status)
regularity = sum(s["status"] == "publicat" for s in month_status) / len(month_status)

# ---------------------------------------------------------------- 3. Coherence across sources
def ym_sum(series, year):
    return sum(v for p, v in series.items() if p.startswith(year))


igi_ca = {dt.date.fromisoformat(r["period_end"]).strftime("%Y-%m"): r.get("CA_total") for r in monthly if r.get("CA_total") != ""}
igi_pt = {dt.date.fromisoformat(r["period_end"]).strftime("%Y-%m"): r.get("PT_total") for r in monthly if r.get("PT_total") != ""}
igi_ca_2025 = sum(v for k, v in igi_ca.items() if k.startswith("2025") and isinstance(v, int))

checks = [
    # id, what is compared, national value, national source, Eurostat value, which Eurostat, concept OK?, note
    ("C01", "Cereri de azil 2022", 12369, "IGI – Analiza 2023 (grafic multianual)", es_app_year["2022"], "Σ lunar migr_asyappctzm", True, ""),
    ("C02", "Cereri de azil 2023", 10157, "IGI – Analiza 2023", es_app_year["2023"], "Σ lunar migr_asyappctzm", True, ""),
    ("C03", "Cereri de azil 2024", 2467, "IGI – Evaluare 2024", es_app_year["2024"], "Σ lunar migr_asyappctzm", True,
     "Eurostat RO exclude persoanele în procedură Dublin (metadate ESMS) – explicație parțială"),
    ("C04", "Cereri de azil 2025", 1200, "IGI – comunicat 20.01.2026", es_app_year["2025"], "Σ lunar migr_asyappctzm", True, ""),
    ("C05", "Cereri de azil ian–aug 2026", 935, "IGI – comunicat 14.09.2026",
     sum(v for p, v in es_app.items() if "2026-01" <= p <= "2026-08"), "Σ lunar migr_asyappctzm", True, ""),
    ("C06", "Cereri de azil 2025 – fișierele open data (foaia CA)", igi_ca_2025, "IGI – data.gov.ro, Σ 12 fișiere lunare",
     es_app_year["2025"], "Σ lunar migr_asyappctzm – TOTAL", False,
     f"Foaia CA = doar cetățeni ucraineni (confirmat de Analiza IGI 2025: 37 cereri UA); vs Eurostat UA = {ym_sum(es_app_ua, '2025')}. Definiția lipsește din fișier"),
    ("C07", "Cereri de azil oct 2026 – fișierul open data (foaia CA)", igi_ca.get("2026-10"), "IGI – data.gov.ro",
     es_app.get("2026-10"), "migr_asyappctzm – TOTAL", False,
     f"vs Eurostat UA = {es_app_ua.get('2026-10')}; aceeași problemă de definiție"),
    ("C08", "Beneficiari PT – sfârșit 2023", 146020, "IGI – Analiza 2023", es_tp.get("2023-12"), "migr_asytpsm stoc dec 2023", True, ""),
    ("C09", "Beneficiari PT – 2024", 162147, "IGI – Evaluare 2024", es_tp.get("2024-12"), "migr_asytpsm stoc dec 2024", True,
     "Diferență neexplicată în metadatele publicate"),
    ("C10", "Beneficiari PT – 2025", 201890, "IGI – Analiza 2025 („permise emise/re-emise de la începutul conflictului”)",
     es_tp.get("2025-12"), "migr_asytpsm stoc la sfârșitul lui dec 2025", False,
     "Valori identice, dar IGI descrie cifra drept cumulat de la 2022, Eurostat drept stoc la final de lună – conflict de concept"),
    ("C12", "Apatrizi – 2021", 61, "INS – Recensământul 2021, tabel 1.18 (cetățenie autodeclarată)", 316, "UNHCR RDF – stateless, sfârșit 2021", False,
     "Concepte diferite: autodeclarare la recensământ vs evidență administrativă; diferență de 5,2× nedocumentată în metadatele recensământului"),
    ("C13", "Apatrizi – INS recensământ (1.12.2021) vs INS→Eurostat (1.1.2022)", 61, "INS – Recensământul 2021, tabel 1.18",
     297, "Eurostat migr_pop1ctz (STLS), date transmise de INS", False,
     "Același producător (INS), două cifre de ~4,9× diferență la o lună distanță; concepte nedocumentate în ambele publicații"),
    ("C11", "Beneficiari PT – sept 2026", 223808, "IGI – comunicat 14.09.2026 („înregistrați de la izbucnirea conflictului”)",
     es_tp.get("2026-08"), "migr_asytpsm stoc aug 2026", False, "Cumulat vs stoc – concepte diferite, titlul comunicatului sugerează stoc"),
]
coh_rows = []
for cid, what, nat, nsrc, es, essrc, concept_ok, note in checks:
    diff = (nat - es) / es * 100 if (es and nat is not None) else None
    if concept_ok and diff is not None and abs(diff) <= 2:
        verdict, pts = "coerent", 1.0
    elif concept_ok and diff is not None and abs(diff) <= 5:
        verdict, pts = "diferență minoră (2–5%)", 0.5
    elif not concept_ok and "doar cetățeni" in note + (note or ""):
        verdict, pts = "coerent doar cu o definiție nepublicată", 0.25
    elif not concept_ok and "identice" in note:
        verdict, pts = "conflict de concept", 0.0
    elif not concept_ok:
        verdict, pts = "concepte diferite", 0.0
    else:
        verdict, pts = "diferență neexplicată (>5%)", 0.0
    if "UA" in (note or "") and not concept_ok:
        verdict, pts = "coerent doar cu o definiție nepublicată", 0.25
    coh_rows.append({"id": cid, "comparatie": what, "valoare_nationala": nat, "sursa_nationala": nsrc,
                     "valoare_eurostat": es, "sursa_eurostat": essrc,
                     "diferenta_pct": round(diff, 1) if diff is not None else "", "verdict": verdict,
                     "puncte": pts, "nota": note})
write_csv("coherence_checks.csv", coh_rows)

# Test: does the Eurostat TP stock for RO ever fall from one month to the next? (a real stock falls when people leave)
tp_periods = sorted(es_tp)
decreases = [(a, b) for a, b in zip(tp_periods, tp_periods[1:]) if es_tp[b] < es_tp[a]]
R["tp_stock_monotonic"] = {"months": len(tp_periods), "decreases": len(decreases),
                           "first": tp_periods[0], "last": tp_periods[-1]}

# ---------------------------------------------------------------- 4. Disaggregation and small cells
age_bands_igi = ["0-14", "15-17", "18-35", "36-55", ">=56"]
age_bands_es = ["<14", "14-17", "18-34", "35-64", "≥65"]
small = Counter()
for r in monthly:
    for key in ("_pt", "_ca"):
        t = r.get(key)
        if not t:
            continue
        for v in list(t["sex"].values()) + list(t["age"].values()):
            small["total"] += 1
            if v == 0:
                small["zero"] += 1
            elif v < 5:
                small["1-4"] += 1
            elif v < 10:
                small["5-9"] += 1
            else:
                small["10+"] += 1
R["small_cells"] = dict(small)

# ---------------------------------------------------------------- 5. IGI bulletins – edition year vs upload
import fitz  # noqa: E402

bulletins = []
for row in csv.DictReader(open("_evidenta/inventar_dovezi.csv", encoding="utf-8-sig")):
    if row["source_org"] == "IGI" and row["product_title"].startswith("Buletinul"):
        bulletins.append({"issue": int(row["issue_number"]), "issue_year": row["issue_year"],
                          "upload": row["upload_date"], "file_created": row["file_creation_date"]})
bulletins.sort(key=lambda b: b["issue"])
for b in bulletins:
    fc = dt.date.fromisoformat(b["file_created"])
    up = dt.date.fromisoformat(b["upload"] + "-15")
    b["upload_delay_months"] = round((up - fc).days / 30.4, 1)
write_csv("igi_bulletins_timeline.csv", bulletins)

# ---------------------------------------------------------------- 6. INS TEMPO – search across all tables
tempo = json.load(open("INS_TEMPO/lista_completa_tabele_TEMPO.json"))
kw = re.compile(r"\bazil|\brefugi|protec\w* (interna|tempor)|apatrid|strămut|stramut", re.I)
tempo_hits = [t for t in tempo if kw.search(t["name"])]
R["tempo"] = {"tables_total": len(tempo), "hits": [{"code": t["code"], "name": t["name"]} for t in tempo_hits]}

# ---------------------------------------------------------------- 7. Core statistics × channel matrix
coding = list(csv.DictReader(open("analysis/input/coding_sheet_core_statistics.csv", encoding="utf-8")))
matrix = defaultdict(dict)
for c in coding:
    matrix[c["stat_id"]][c["channel"]] = None if c["level"] == "NA" else int(c["level"])
national_channels = ["INS_TEMPO", "INS_census", "IGI_web", "IGI_opendata"]
best_nat = {s: max(matrix[s][ch] for ch in national_channels) for s in CORE}

# ---------------------------------------------------------------- 8. Indicatori
IND = []

# D1 – National public availability
d1_num = sum(best_nat[s] >= 1 for s in CORE)
IND.append(dict(code="D1", name="Disponibilitate publică",
                question="Ce proporție din statisticile de bază (EGRISS) este publicată online de instituțiile naționale?",
                numerator=f"{d1_num} statistici cu cel puțin o publicare națională (orice format)",
                denominator=f"{len(CORE)} statistici de bază", score=100 * d1_num / len(CORE)))

# D2 – Format deschis (machine-readable)
w = {0: 0, 1: 0, 2: 0.5, 3: 1}
d2 = sum(w[best_nat[s]] for s in CORE)
IND.append(dict(code="D2", name="Format deschis, prelucrabil automat",
                question="Ce proporție e disponibilă în format structurat (CSV/XLSX/API), cu acoperire completă?",
                numerator=f"Σ ponderi = {d2:g} (complet=1, parțial/subpopulație=0,5)",
                denominator=f"{len(CORE)} statistici de bază", score=100 * d2 / len(CORE)))

# D3 – Timeliness and regularity (for the structured national series)
med_lag = statistics.median(lag_m[-12:])
lag_score = 1 if med_lag <= 30 else 2 / 3 if med_lag <= 60 else 1 / 3 if med_lag <= 90 else 0
d3_raw = 100 * (0.5 * lag_score + 0.5 * regularity)
# ODIN cap (SDG 17.18.1 metadata sheet): timeliness cannot exceed availability, so D3 ≤ D1.
d3 = min(d3_raw, IND[0]["score"])
IND.append(dict(code="D3", name="Actualitate și regularitate",
                question="Cât de repede și cât de regulat sunt publicate seriile naționale structurate?",
                numerator=f"întârziere mediană {med_lag:g} zile (ultimele 12 luni) → {lag_score:.2f}; regularitate {regularity:.2f}; calculat {d3_raw:.1f}, plafonat la D1 = {IND[0]['score']:.1f} (regula ODIN)",
                denominator="50% întârziere + 50% regularitate, ultimele 24 de luni; D3 ≤ D1", score=d3))

# D4 – Disaggregation (IRRS dimensions) in the best structured national source
dims = {"sex": 1, "vârstă (clase standard)": 0.5, "cetățenie / țară de origine": 0, "geografie subnațională": 0, "dizabilitate": 0}
d4 = sum(dims.values()) / len(dims)
IND.append(dict(code="D4", name="Dezagregare",
                question="Pe câte dintre dimensiunile recomandate de IRRS sunt dezagregate datele naționale structurate?",
                numerator="sex=1; vârstă=0,5 (clase nestandard); cetățenie=0; geografie=0; dizabilitate=0",
                denominator="5 dimensiuni (IRRS + Task Outline: dizabilitate)", score=100 * d4))

# D5 – Metadata (checklist on the IGI open datasets 2022–2026)
lic = sum(r["license"] not in (None, "", "notspecified") for r in releases) / len(releases)
meta = {"definiția populației acoperite": 0, "concept statistic (flux/stoc) și unitate": 0.5,
        "perioada de referință": 1, "producător": 1, "data publicării": 1,
        "licență deschisă": round(lic, 2), "metodologie / contact / notă explicativă": 0}
d5 = sum(meta.values()) / len(meta)
IND.append(dict(code="D5", name="Metadate și claritate",
                question="Pot utilizatorii înțelege corect ce măsoară statisticile publicate?",
                numerator="; ".join(f"{k}={v:g}" for k, v in meta.items()),
                denominator="7 elemente obligatorii", score=100 * d5))

# D6 – Coherence with the reference sources
d6 = sum(r["puncte"] for r in coh_rows) / len(coh_rows)
IND.append(dict(code="D6", name="Coerență între surse",
                question="Se pot reconcilia cifrele naționale publicate cu Eurostat pe baza metadatelor publicate?",
                numerator=f"Σ puncte = {sum(r['puncte'] for r in coh_rows):g}",
                denominator=f"{len(coh_rows)} comparații", score=100 * d6))

# D7 – Findability and technical accessibility
find = {"pagina instituției trimite la datele structurate": 0, "datele apar pe portalul național de date deschise": 1,
        "institutul național de statistică publică statistici FDP": 0.5, "calendar de publicare anunțat": 0,
        # institution site: 502 at 22:20–22:35Z, 200 on retry at 01:22Z → intermittent (0.5)
        "acces stabil la verificări repetate (site instituție)": 0.5, "acces stabil (portal date deschise)": 1}
d7 = sum(find.values()) / len(find)
IND.append(dict(code="D7", name="Găsibilitate și acces",
                question="Pot utilizatorii găsi și accesa statisticile pe căile oficiale?",
                numerator="; ".join(f"{k}={v}" for k, v in find.items()),
                denominator="6 verificări", score=100 * d7))

for i in IND:
    i["score"] = round(i["score"], 1)
    i["category"] = category(i["score"])
write_csv("indicator_scores.csv", IND)

# ---------------------------------------------------------------- 9. Sensibilitate (Monte Carlo)
rng = np.random.default_rng(2026)
N = 20000
base = np.array([i["score"] for i in IND])
partial_mask = {"D2": 2, "D4": 1, "D5": 1, "D6": 6}  # number of elements coded “partial”
dim_scores, cats = [], Counter()
ind_draws = np.zeros((N, len(IND)))
for k in range(N):
    s = base.copy()
    # coding uncertainty: each partial code (0.5/0.25) varies uniformly ±0.25
    s[0] = base[0]
    s[1] = 100 * (sum(rng.uniform(0.25, 0.75) for _ in range(3))) / 6
    s[3] = 100 * (1 + rng.uniform(0.25, 0.75)) / 5
    s[6] = 100 * (2 + rng.uniform(0.25, 0.75) + rng.uniform(0.25, 0.75)) / 6
    s[4] = 100 * (rng.uniform(0.25, 0.75) + 3 + lic) / 7
    pts = [r["puncte"] for r in coh_rows]
    pts = [p if p in (0, 1) else rng.uniform(max(0, p - 0.25), min(1, p + 0.25)) for p in pts]
    s[5] = 100 * sum(pts) / len(pts)
    # D3: lag threshold ±15 days
    shift = rng.uniform(-15, 15)
    ls = 1 if med_lag <= 30 + shift else 2 / 3 if med_lag <= 60 + shift else 1 / 3
    s[2] = min(100 * (0.5 * ls + 0.5 * regularity), s[0])  # plafonul ODIN: D3 ≤ D1
    wts = rng.dirichlet(np.ones(len(IND)))
    d = float(np.dot(wts, s))
    thr = rng.uniform(-5, 5)
    cat_ = "Very high" if d >= 75 + thr else "High" if d >= 50 + thr else "Low" if d >= 25 + thr else "Very low"
    cats[cat_] += 1
    dim_scores.append(d)
    ind_draws[k] = s
dim_scores = np.array(dim_scores)
R["sensitivity"] = {
    "dimension_mean_equal_weights": round(float(base.mean()), 1),
    "d3_cap_odin": {"d3_raw": round(d3_raw, 1), "d3_capped": round(d3, 1),
                    "dimension_without_cap": round(float((base.sum() - base[2] + d3_raw) / len(base)), 1)},
    "p05": round(float(np.percentile(dim_scores, 5)), 1), "p50": round(float(np.percentile(dim_scores, 50)), 1),
    "p95": round(float(np.percentile(dim_scores, 95)), 1),
    "category_share": {c: round(cats[c] / N, 3) for c in ["Very low", "Low", "High", "Very high"]},
    "indicator_p05": [round(float(x), 1) for x in np.percentile(ind_draws, 5, axis=0)],
    "indicator_p95": [round(float(x), 1) for x in np.percentile(ind_draws, 95, axis=0)],
    "histogram": np.histogram(dim_scores, bins=40, range=(0, 100))[0].tolist(),
}

# ---------------------------------------------------------------- 10. Bonus Data Use – national strategies
_SAVED_DATA_USE = None


def doc_stats(path, key=None):
    # Without the institutions' PDFs (only the open-data package unzipped), reuse the counts saved in
    # analysis/out/results.json by the last full run, and mark them; nothing else in the pipeline reads PDFs.
    global _SAVED_DATA_USE
    if not os.path.exists(path):
        if _SAVED_DATA_USE is None:
            with open("analysis/out/results.json", encoding="utf-8") as fh:
                _SAVED_DATA_USE = json.load(fh).get("data_use", {})
        if key in _SAVED_DATA_USE:
            print(f"  [no PDF] {path}: counts reused from analysis/out/results.json")
            return dict(_SAVED_DATA_USE[key], reused_from_saved_results=True)
        raise FileNotFoundError(f"{path} is missing and has no saved counts; run descarca_surse.sh first")
    t = " ".join(" ".join(p.get_text() for p in fitz.open(path)).split())
    from data_use_rules import FDP as fdp, split_sentences, is_stat, is_attributed  # v2 rules, validated by second coding
    sents = split_sentences(t)
    stat_sents = [s for s in sents if is_stat(s)]
    attributed = [s for s in stat_sents if is_attributed(s)]
    return {"sentences": len(sents), "fdp_mentions": len(re.findall(fdp, t)), "stat_sentences": len(stat_sents),
            "attributed": len(attributed), "eurostat": len(re.findall(r"\bEurostat\b", t, re.I)), "ins": len(re.findall(r"Institutul Na[țţ]ional de Statistic", t)),
            # citations inside statistical statements (U3); the two counts above are mentions anywhere, e.g. in lists of institutions
            "eurostat_in_statements": sum(bool(re.search(r"\bEurostat\b", s, re.I)) for s in stat_sents),
            "ins_in_statements": sum(bool(re.search(r"\bINS\b|Institutul Na[țţ]ional de Statistic", s)) for s in stat_sents),
            "examples": [s[:220] for s in stat_sents[:3]]}


R["data_use"] = {
    "SNI 2026–2030": doc_stats("DATA_USE/Strategii_nationale/SNI_2026-2030_Anexa_1.pdf", "SNI 2026–2030"),
    "SNI 2021–2024": doc_stats("DATA_USE/Strategii_nationale/SNI_2021-2024_Anexa1_Strategia_accesat_2026-11-24.pdf", "SNI 2021–2024"),
    "PN AMIF 2021–2027 (v2.0)": doc_stats("DATA_USE/Programul_National_AMIF/sfc2021-PRG-2021RO65AMPR001-2.0-aprobatCM.pdf", "PN AMIF 2021–2027 (v2.0)"),
    "AMIF – raport performanță 2024": doc_stats("DATA_USE/Programul_National_AMIF/FAMI2024-rap.-anual-performanta.pdf", "AMIF – raport performanță 2024"),
}

# ---------------------------------------------------------------- 11. Export for the report
R["access_date"] = ACCESS_DATE.isoformat()
R["core"] = CORE
R["matrix"] = {s: matrix[s] for s in CORE}
R["indicators"] = IND
R["coherence"] = coh_rows
R["timeliness"] = {"monthly_median_lag_last12": med_lag, "monthly_median_lag_all": statistics.median(lag_m),
                   "weekly_median_lag": statistics.median(lag_w), "weekly_max_lag": max(lag_w),
                   "monthly_max_lag": max(lag_m), "regularity_24m": round(regularity, 3),
                   "weekly": [{"end": r["period_end"], "lag": r["lag_days"], "pub": r["published"]} for r in weekly],
                   "monthly": [{"end": r["period_end"], "lag": r["lag_days"], "pub": r["published"], "files": r["n_files"]} for r in monthly],
                   "month_status": month_status}
months = sorted(set(list(igi_ca) + [p for p in es_app if p >= "2025-01"]))
months = [m for m in months if "2025-01" <= m <= "2026-10"]
R["series_asylum"] = [{"month": m, "igi_ca": igi_ca.get(m), "es_total": es_app.get(m), "es_ua": es_app_ua.get(m)} for m in months]
R["series_tp"] = [{"month": m, "es_stock": es_tp.get(m), "igi_pt_permits": igi_pt.get(m)} for m in sorted(es_tp)]
R["bulletins"] = bulletins
R["age_bands"] = {"igi": age_bands_igi, "eurostat": age_bands_es}
R["inventory"] = Counter(r["evidence_status"] for r in csv.DictReader(open("_evidenta/inventar_dovezi.csv", encoding="utf-8-sig")))
R["igi_opendata"] = {"datasets_2022_plus": len(releases), "monthly": len(monthly), "weekly": len(weekly),
                     "license_open_share": round(lic, 3)}
# Not computed here: the sensitivity of the ODIN cap comes from scripts/sensibilitate_plafon_odin.js, so it is carried
# over from the previous results.json; without this, every run would drop it.
if os.path.exists(f"{OUT}/results.json"):
    with open(f"{OUT}/results.json", encoding="utf-8") as fh:
        _prev = json.load(fh)
    if "sensitivity_capped_odin" in _prev:
        R["sensitivity_capped_odin"] = _prev["sensitivity_capped_odin"]
R["data_use_note"] = ("Data Use counts (U+, U2, U3) come from analysis/data_use_rules.py and the counting in pipeline.py. On 3 Dec 2026 they were first "
                      "corrected by hand (the AMIF Programme statement \"Conform EUROSTAT, ...\" now counts as attributed); since 10 Dec 2026 pipeline.py reproduces the same counts from the PDFs (checked: identical).")
with open(f"{OUT}/results.json", "w", encoding="utf-8") as fh:
    json.dump(R, fh, ensure_ascii=False, indent=1, default=str)

print("Indicatori:")
for i in IND:
    print(f"  {i['code']} {i['name']:<38} {i['score']:>5.1f}  {i['category']}")
print("Dimensiune (medie, ponderi egale):", R["sensitivity"]["dimension_mean_equal_weights"],
      "| 90% interval:", R["sensitivity"]["p05"], "–", R["sensitivity"]["p95"], "|", R["sensitivity"]["category_share"])
print("Stoc PT Eurostat RO: scăderi lunare =", R["tp_stock_monotonic"])
print("Celule mici IGI:", R["small_cells"])
print("TEMPO:", R["tempo"]["tables_total"], "tabele, potriviri:", [h["code"] for h in R["tempo"]["hits"]])
print("Data use:", {k: {kk: vv for kk, vv in v.items() if kk != "examples"} for k, v in R["data_use"].items()})
