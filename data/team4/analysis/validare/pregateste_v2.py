"""Task V of the Human Validation Lab: checking the v2 per-statistic codes (methodology v2.2, 01.12.2026).
For each nationally published statistic, in Romania, Bulgaria and Poland:
  the population coverage of the structured release (v2.2), the licence (D2), the 5 breakdowns (D4), the lag of the latest release
  (thresholds by periodicity: monthly 30, quarterly 45, annual 90 days) and the regularity in the window Nov 2024–Oct 2026 (D3).
All items, not a sample: v2 is computed from them. The AI code is in referinta_V.json and appears only after locking.
Order: Romania first (the "essential" workload takes only Romania), then Bulgaria and Poland.
Run: python pregateste_v2.py <coduri_v2.json> <pilot_tari.json> <output_folder>"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
C = json.load(open(sys.argv[1], encoding="utf-8"))
P = {t["cod"]: t for t in json.load(open(sys.argv[2], encoding="utf-8"))["tari"]}
OUT = sys.argv[3]
STAT = {"S1": "S1 Cereri de azil (flux)", "S2": "S2 Decizii în primă instanță", "S3": "S3 Cereri în curs (stoc)",
        "S4": "S4 Beneficiari de protecție internațională (stoc)", "S5": "S5 Protecție temporară", "S6": "S6 Apatrizi (stoc)"}
DIM = {"sex": "Sex", "age": "Vârstă pe clase standard (Eurostat)", "cit": "Cetățenie / țară de origine", "loc": "Localizare subnațională", "dis": "Dizabilitate"}
TARA = {"RO": "România", "BG": "Bulgaria", "PL": "Polonia"}
URL_RO = {"S1": "https://data.gov.ro/dataset/luna-octombrie-2026-protectie-temporara-si-solicitari-azil", "S2": "https://igi.mai.gov.ro/wp-content/uploads/2025/04/Evaluare.pdf",
          "S5": "https://data.gov.ro/dataset/luna-octombrie-2026-protectie-temporara-si-solicitari-azil", "S6": "https://www.recensamantromania.ro/wp-content/uploads/2023/05/Tabel-1.18.xls"}  # din registrul de dovezi (S0026, S0324, catalogul CKAN)
LOCAL_RO = {"S1": "data/team4/IGI/5_data_gov_ro_XLSX/2026-11-13_luna-septembrie-2026-protectie-temporara-si-solicitari-azil__luna_septembrie-2026.xlsx",
            "S2": "data/team4/IGI/2_Analize_anuale/Evaluare.pdf", "S5": "data/team4/IGI/5_data_gov_ro_XLSX/2026-11-13_luna-septembrie-2026-protectie-temporara-si-solicitari-azil__luna_septembrie-2026.xlsx",
            "S6": "data/team4/INS_TEMPO/recensamant_2021/Tabel-1.18_populatie_dupa_cetatenie.xls"}
PER = {"lunar": 24, "trimestrial": 8, "anual": 2}
# where the evidence is (the page, sheet, row), so the annotator does not have to search the document
PASAJ_RO = {"S1": "Fișierul XLSX lunar (sept. 2026), foaia „CA”: coloanele Sex și Interval varsta; nu există coloană de cetățenie sau de județ. Licența apare pe pagina setului de pe data.gov.ro.",
            "S2": "Evaluarea IGI 2024, pagina 9: „1.932 cereri soluționate · 724 soluționate pozitiv · 242 statut de refugiat · 482 protecție subsidiară”. Pe site, subsolul spune „Copyright © DGCTI”.",
            "S5": "Fișierul XLSX lunar (sept. 2026), foaia „PT”: coloanele Sex și Interval varsta.",
            "S6": "Tabelul 1.18 al recensământului: coloana „Apatrid”, pe trei blocuri (total, masculin, feminin) și pe rânduri: macroregiuni, regiuni, județe. Nu are vârstă."}
PAG_RO = {"S2": 9}
# warm-up exercises: Eurostat datasets (not scored), with the answer shown right after submission
EXERCITII = [
    ("V-EX-lic", "Licența de reutilizare a setului Eurostat migr_asyappctzm", "da, licență deschisă declarată", "Eurostat publică datele sub licența CC BY 4.0 (politica de reutilizare Eurostat), deci „da”."),
    ("V-EX-cit", "Defalcarea „Cetățenie / țară de origine” în migr_asyappctzm", "da (1)", "Setul are dimensiunea citizen (țara de cetățenie), deci „da”."),
    ("V-EX-age", "Defalcarea „Vârstă pe clase standard (Eurostat)” în migr_asyappctzm", "da (1)", "Clasele <14, 14–17, 18–34, 35–64, 65+ sunt chiar clasele standard, deci „da”."),
    ("V-EX-loc", "Defalcarea „Localizare subnațională” în migr_asyappctzm", "nu (0)", "Setul e la nivel de țară, fără regiuni sau județe, deci „nu”.")]
OPT_LIC = ["da, licență deschisă declarată", "nu, nicio licență deschisă", "necunoscut", "temporar inaccesibil"]
OPT_D4 = ["da (1)", "parțial (0,5)", "nu (0)", "nu se aplică", "necunoscut"]
PRAG = {"lunar": 30, "trimestrial": 45, "anual": 90}  # as in metodologie_v2.py


def opt_lag(D):
    return [f"≤ {D} de zile", f"{D + 1}–{2 * D} de zile", f"{2 * D + 1}–{3 * D} de zile", f"peste {3 * D} de zile", "nicio publicare în fereastră", "necunoscut"]


OPT_COV = ["toată populația statisticii", "o parte din populație (de ex. doar o cetățenie)", "alt concept (de ex. flux în loc de stoc)", "necunoscut"]
OPT_REG = ["toate perioadele", "cel puțin trei sferturi", "între un sfert și trei sferturi", "sub un sfert", "niciuna", "necunoscut"]
TRI = {"yes": "da (1)", "partial": "parțial (0,5)", "no": "nu (0)", "n/a": "nu se aplică"}


def lag_b(x, D=30):
    o = opt_lag(D)
    return o[4] if x is None else o[0] if x <= D else o[1] if x <= 2 * D else o[2] if x <= 3 * D else o[3]


def cov_b(c):
    v = c.get("cov", 1)
    return OPT_COV[0] if v >= 1 else OPT_COV[2] if v == 0 else OPT_COV[1]


def reg_b(x):
    return "toate perioadele" if x >= 1 else "cel puțin trei sferturi" if x >= .75 else "între un sfert și trei sferturi" if x >= .25 else "sub un sfert" if x > 0 else "niciuna"


items, ref = [], {}
for c in ("RO", "BG", "PL"):
    st = C["tari"][c]["statistici"]
    for s in ("S1", "S2", "S3", "S4", "S5", "S6"):
        x = st[s]
        if not x.get("p"):
            continue
        k = int(s[1]) - 1
        if c == "RO":
            url, loc = URL_RO[s], LOCAL_RO[s]
        else:
            levels = [P[c]["core"][s][q] for q in "abc"]
            ch = max(range(3), key=lambda i: levels[i])
            url, loc = P[c]["canale_url"][ch], None
        base = {"sarcina": "V", "set": "final", "tara": TARA[c], "cod_tara": c, "statistica": STAT[s], "url_canal": url}
        if loc:
            base["fisier_local"] = loc
        if c == "RO" and s in PASAJ_RO:
            base["pasaj"] = PASAJ_RO[s]
            if s in PAG_RO:
                base["pagina"] = PAG_RO[s]
        per = C["periodicitate_legala"][s]

        def add(suffix, element, opts, cod_ai):
            iid = f"V-{c}-{s}-{suffix}"
            items.append({**base, "id": iid, "element": element, "optiuni": opts})
            ref[iid] = {"cod_ai": cod_ai, "nota_ai": x.get("sursa", "")}
        add("cov", "Ce parte din populația statisticii acoperă publicarea structurată (fișierul de date)?", OPT_COV, cov_b(x))
        add("lic", "Licența de reutilizare a publicării structurate (sau a celei principale)", OPT_LIC,
            {1: OPT_LIC[0], 0: OPT_LIC[1], None: "necunoscut"}[x.get("lic")])
        for d, name in DIM.items():
            add(d, f"Defalcarea „{name}” publicată pentru această statistică (orice format)", OPT_D4, TRI[x["d4"][d]])
        add("lag", f"Întârzierea ultimei publicări față de sfârșitul perioadei de referință (periodicitate cerută: {per}, prag {PRAG[per]} de zile)", opt_lag(PRAG[per]),
            "necunoscut" if "lag" not in x else lag_b(x["lag"], PRAG[per]))
        add("reg", f"Câte din cele {PER[per]} perioade ({per}) din nov. 2024–oct. 2026 au o publicare națională", OPT_REG,
            "necunoscut" if "reg" not in x else reg_b(x["reg"]))
for iid, el, ans, expl in EXERCITII:
    opts = OPT_LIC if iid.endswith("lic") else OPT_D4
    items.insert(0, {"id": iid, "sarcina": "V", "set": "antrenament", "tara": "Eurostat (exercițiu)", "cod_tara": "EX", "statistica": "S1 Cereri de azil (flux), setul migr_asyappctzm",
                     "url_canal": "https://ec.europa.eu/eurostat/databrowser/view/migr_asyappctzm/default/table", "element": el, "optiuni": opts,
                     "raspuns_exercitiu": ans, "explicatie_exercitiu": expl})
os.makedirs(OUT, exist_ok=True)
json.dump(items, open(os.path.join(OUT, "itemi_V.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
json.dump(ref, open(os.path.join(OUT, "referinta_V.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print(len(items), "itemi V:", {c: sum(1 for i in items if i["cod_tara"] == c) for c in ("RO", "BG", "PL")})
