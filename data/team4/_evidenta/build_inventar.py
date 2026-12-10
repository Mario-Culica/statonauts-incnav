"""Builds the evidence inventory (inventar_dovezi.csv) from the saved files.

Rules: the edition year is taken only from the document text; the publication date stays
UNKNOWN unless it is shown explicitly; the upload month in the wp-content path is
marked as such and is not used as the edition year.
Run: python3 _evidenta/build_inventar.py (from the project folder).
"""
import csv, glob, json, os, re

import fitz  # PyMuPDF

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
ACCESS = "2026-11-24"  # local date (EET); timestamps are in UTC
U = "UNKNOWN"
IGI_502_TS = "2026-11-23T22:20Z (print automat); 2026-11-23T22:31:49Z (HEAD pe toate PDF-urile IGI)"

FIELDS = [
    "id", "dimension", "source_org", "product_title", "product_type", "url", "local_file",
    "issue_number", "issue_year", "issue_year_source",
    "publication_date", "publication_date_source",
    "upload_date", "upload_date_source",
    "file_creation_date", "access_date",
    "original_format", "original_html_saved", "converted_pdf", "conversion_method",
    "http_status", "access_error_timestamp",
    "machine_readable_data", "statistical_content_relevant", "evidence_status", "notes",
]
rows = []


def add(**kw):
    r = {k: "" for k in FIELDS}
    r.update(access_date=ACCESS, original_html_saved="NO", converted_pdf="NO",
             conversion_method="N/A", issue_number="N/A", issue_year=U,
             issue_year_source="N/A", publication_date=U, publication_date_source="N/A",
             upload_date=U, upload_date_source="N/A", file_creation_date=U,
             access_error_timestamp="")
    r.update(kw)
    r["id"] = f"S{len(rows) + 1:04d}"
    rows.append(r)


def pdf_created(path):
    try:
        m = re.match(r"D:(\d{4})(\d{2})(\d{2})", fitz.open(path).metadata.get("creationDate") or "")
        return f"{m[1]}-{m[2]}-{m[3]}" if m else U
    except Exception:
        return U


# ---------- Eurostat ----------
for code, title in [
    ("migr_asyappctzm", "Asylum applicants by citizenship, age and sex – monthly"),
    ("migr_asytpsm", "Beneficiaries of temporary protection – monthly stock"),
    ("migr_asypenctzm", "Persons subject of asylum procedure (pending) – monthly"),
    ("migr_asydcfstq", "First instance decisions on asylum applications – quarterly"),
]:
    f = f"eurostat_RO/{code}_RO_linear.csv"
    with open(f) as fh:
        rd = csv.DictReader(fh)
        tp = [x["TIME_PERIOD"] for x in rd]
    upd = open(f).readline() and next(csv.DictReader(open(f)))["LAST UPDATE"]
    add(dimension="DISSEMINATION", source_org="Eurostat", product_title=f"{code}: {title} (RO)",
        product_type="dataset", url=f"https://ec.europa.eu/eurostat/databrowser/view/{code}/default/table",
        local_file=f, publication_date=upd, publication_date_source="SDMX-CSV câmpul LAST UPDATE",
        original_format="SDMX-CSV (API SDMX 2.1)", http_status="200",
        machine_readable_data="YES", statistical_content_relevant="YES", evidence_status="VERIFIED_FILE",
        notes=f"Perioade {min(tp)}–{max(tp)}; {len(tp)} observații; filtru geo=RO, start 2022.")
for f, t in [
    ("eurostat_RO/metadata/migr_asyapp_sims_ro.htm", "Metadate naționale România – azil (SIMS)"),
    ("eurostat_RO/metadata/migr_asyapp_esms.htm", "ESMS – Asylum applications"),
    ("eurostat_RO/metadata/migr_asytp_esms.htm", "ESMS – Temporary protection"),
]:
    add(dimension="DISSEMINATION", source_org="Eurostat", product_title=t, product_type="metadata",
        url="https://ec.europa.eu/eurostat/cache/metadata/" + ("EN/" if "sims" in f else "en/") + os.path.basename(f),
        local_file=f, original_format="HTML", original_html_saved="YES", converted_pdf="YES",
        conversion_method="Chrome headless print-to-pdf (secțiunile pliabile pot lipsi din PDF)",
        http_status="200", machine_readable_data="PARTIAL (SDMX metadata zip disponibil)",
        statistical_content_relevant="YES (metadate)", evidence_status="VERIFIED_FILE")
for f in ["eurostat_RO/metadata/migr_asyapp_esms_an_Footnotes_on_asylum_statistics.xlsx",
          "eurostat_RO/metadata/migr_asyapp_sims_ro_an_Quality_report_tables_Asylum.xlsx"]:
    add(dimension="DISSEMINATION", source_org="Eurostat", product_title=os.path.basename(f),
        product_type="metadata annex", url="https://ec.europa.eu/eurostat/cache/metadata/Annexes/" + os.path.basename(f),
        local_file=f, original_format="XLSX", http_status="200", machine_readable_data="YES",
        statistical_content_relevant="YES (metadate)", evidence_status="VERIFIED_FILE")

# ---------- IGI buletine ----------
for f in sorted(glob.glob("IGI/1_Buletin_Migratia_si_Azilul/*.pdf")):
    if "pagina_" in f:
        continue
    d = fitz.open(f)
    txt = " ".join(" ".join(d[i].get_text() for i in range(min(2, len(d)))).split())
    m = re.search(r"Edi[țţt]ia nr\.\s*(\d+)\s*/\s*(20\d\d)", txt)
    num, yr = (m[1], m[2]) if m else (U, U)
    up = {"MA64.pdf": "2021/11", "MA65.pdf": "2022/02", "MA-66nou.pdf": "2022/08",
          "MA67MODIFICATA-nou-6.pdf": "2023/04", "MA68_opt-1.pdf": "2023/06", "MA-69-pdf.pdf": "2023/09",
          "MA-70.pdf": "2025/04", "MA-71.pdf": "2025/04", "MA-72.pdf": "2025/04", "MA73-1.pdf": "2025/05",
          "MA74final.pdf": "2025/08", "MA75-1.pdf": "2025/12", "MA-76.pdf": "2026/01",
          "REVISTA77.pdf": "2026/05", "REVISTA78Copy.pdf": "2026/10"}[os.path.basename(f)]
    t = " ".join(p.get_text() for p in d).lower()
    add(dimension="DISSEMINATION", source_org="IGI", product_title=f"Buletinul „Migrația și Azilul” nr. {num}/{yr}",
        product_type="bulletin (publicație)", url=f"https://igi.mai.gov.ro/wp-content/uploads/{up}/{os.path.basename(f)}",
        local_file=f, issue_number=num, issue_year=yr, issue_year_source="text copertă PDF („Ediția nr. X/AAAA”)",
        publication_date=U, publication_date_source="nicio dată de publicare afișată pe pagina arhivei",
        upload_date=up.replace("/", "-"), upload_date_source="calea URL wp-content/uploads (doar an-lună)",
        file_creation_date=pdf_created(f), original_format="PDF", http_status="200 la descărcare; 502 la re-verificare (22:31Z); 200 la reîncercare (01:22Z)",
        access_error_timestamp="2026-11-23T22:31:49Z", machine_readable_data="NO",
        statistical_content_relevant="TO_VERIFY",
        evidence_status="VERIFIED_FILE",
        notes=f"{len(d)} pag.; mențiuni 'azil': {t.count('azil')}; nu s-au detectat automat tabele statistice."
              + (" Ediție 2024 încărcată abia în 2025-04." if yr == "2024" else "")
              + (" Ediție 2021 (nu 2022)." if num == "65" else ""))
# pagina arhivei
add(dimension="DISSEMINATION", source_org="IGI", product_title="Pagina arhivei buletinului „Migrația și Azilul”",
    product_type="archive page", url="https://igi.mai.gov.ro/buletin-informativ-migratia-si-azilul/",
    local_file="IGI/1_Buletin_Migratia_si_Azilul/pagina_arhiva_buletine.html", original_format="HTML",
    original_html_saved="YES", converted_pdf="YES",
    conversion_method="Chrome headless din HTML descărcat cu curl (scripturi eliminate; fără CSS)",
    http_status="200 (curl); 502 (browser automat)", access_error_timestamp=IGI_502_TS,
    machine_readable_data="NO", statistical_content_relevant="NO (listă de linkuri)", evidence_status="VERIFIED_FILE",
    notes="Pagina nu afișează data publicării edițiilor.")

# ---------- IGI analize anuale ----------
for f, title, yr, up, upsrc in [
    ("Evaluare.pdf", "Analiza/Evaluarea activității IGI în anul 2024", "2024", "2025-04-15", "WordPress media API (date)"),
    ("Analiza_IGI_2022-PP.pdf", "Analiza activității IGI 2022", "2022", "2023-06-13", "WordPress media API (date)"),
    ("Analiza_IGI_2023.pdf", "Analiza activității IGI 2023", "2023", "2024-06-21", "WordPress media API (date)"),
    ("ANALIZA-IGI-PENTRU-ANUL-2025-SITE.pdf", "Analiza IGI pentru anul 2025", "2025", "2026-05-21",
     "WordPress media API (date); o versiune anterioară cu același nume încărcată 2026-03-24"),
]:
    p = "IGI/2_Analize_anuale/" + f
    add(dimension="DISSEMINATION", source_org="IGI", product_title=title, product_type="annual report",
        url="https://igi.mai.gov.ro/wp-content/uploads/" + up[:7].replace("-", "/") + "/" + f, local_file=p,
        issue_year=yr, issue_year_source="titlul documentului", upload_date=up, upload_date_source=upsrc,
        file_creation_date=pdf_created(p), original_format="PDF", http_status="200 la descărcare; 502 la re-verificare (22:31Z); 200 la reîncercare (01:22Z)",
        access_error_timestamp="2026-11-23T22:31:49Z", machine_readable_data="NO",
        statistical_content_relevant="PARTIAL (cifre agregate în text/grafice)", evidence_status="VERIFIED_FILE",
        notes=f"{len(fitz.open(p))} pag.")
add(dimension="DISSEMINATION", source_org="IGI", product_title="Arhiva evaluărilor IGI 2010–2025",
    product_type="archive page", url="https://igi.mai.gov.ro/evaluari/",
    local_file="IGI/2_Analize_anuale/arhiva_evaluari/pagina_evaluari_EROARE_502.html", original_format="HTML",
    http_status="502", access_error_timestamp="2026-11-23T22:35:03Z", machine_readable_data=U,
    statistical_content_relevant=U, evidence_status="NOT_OBTAINED",
    notes="Serverul a răspuns 502; de reîncercat manual. Evaluările 2011–2021 sunt identificabile în media API IGI.")

# ---------- IGI comunicate ----------
for slug, title, pub in [
    ("1-200-de-cereri-de-azil-depuse-in-anul-2025", "1.200 de cereri de azil depuse în anul 2025", "2026-01-20"),
    ("peste-220-000-de-cetateni-ucraineni-beneficiaza-de-protectie-temporara-in-romania",
     "Peste 220.000 de cetățeni ucraineni beneficiază de protecție temporară în România", "2026-09-14"),
    ("evaluarea-activitatii-inspectoratului-general-pentru-imigrari-in-anul-2024",
     "Evaluarea activității IGI în anul 2024", "2025-04-10"),
    ("930-de-cereri-de-azil-depuse-in-cele-9-luni-ale-acestui-an", "930 de cereri de azil depuse în cele 9 luni (2025)", "2025-10-16"),
    ("peste-600-de-cereri-de-azil-depuse-in-primul-semestru-al-acestui-an", "Peste 600 de cereri de azil în semestrul I (2025)", "2025-08-08"),
]:
    pdf = glob.glob(f"IGI/3_Comunicate/{pub}_*.pdf")[0]
    add(dimension="DISSEMINATION", source_org="IGI", product_title=title, product_type="press release",
        url=f"https://igi.mai.gov.ro/{slug}/", local_file=f"IGI/3_Comunicate/html_original/{slug}.html",
        issue_year=pub[:4], issue_year_source="data postării afișată pe pagină",
        publication_date=pub, publication_date_source="„Postat în data de” pe pagina articolului",
        original_format="HTML", original_html_saved="YES", converted_pdf="YES",
        conversion_method="Text articol extras din HTML (curl) → Chrome headless; imagini omise; antet cu sursa și data accesării",
        http_status="200 (curl); 502 (browser automat)", access_error_timestamp=IGI_502_TS,
        machine_readable_data="NO", statistical_content_relevant="YES (cifre agregate în text)",
        evidence_status="VERIFIED_FILE", notes="PDF de analiză: " + pdf + ". HTML-ul original este dovada principală.")

# ---------- IGI pagina Statistici ----------
add(dimension="DISSEMINATION", source_org="IGI", product_title="Pagina „Statistici” IGI", product_type="archive page",
    url="https://igi.mai.gov.ro/statistici/", local_file="IGI/4_Statistici_arhiva/pagina_Statistici.html",
    original_format="HTML", original_html_saved="YES", converted_pdf="YES",
    conversion_method="Chrome headless din HTML descărcat cu curl (scripturi eliminate; fără CSS)",
    http_status="200 (curl); 502 (browser automat)", access_error_timestamp=IGI_502_TS,
    machine_readable_data="NO", statistical_content_relevant="NO (doar 3 documente 2010–2011)",
    evidence_status="VERIFIED_FILE", notes="Pagina IGI trimite la aceste seturi (link „Date deschise”); corectat la verificarea umană din 06.12.2026.")
for f in sorted(glob.glob("IGI/4_Statistici_arhiva/*.pdf")):
    if "pagina_" in f:
        continue
    add(dimension="DISSEMINATION", source_org="IGI", product_title=os.path.basename(f)[:-4], product_type="statistical note",
        url="https://igi.mai.gov.ro/wp-content/uploads/2021/07/" + os.path.basename(f), local_file=f,
        upload_date="2021-07", upload_date_source="calea URL wp-content/uploads (re-încărcare la migrarea site-ului)",
        file_creation_date=pdf_created(f), original_format="PDF", http_status="200", machine_readable_data="NO",
        statistical_content_relevant="NO (în afara perioadei 2022–2026)", evidence_status="VERIFIED_FILE")

# ---------- IGI on data.gov.ro ----------
pk = json.load(open("IGI/5_data_gov_ro_XLSX/IGI_data_gov_ro_catalog_complet.json"))
log = {r["url"]: r for r in csv.DictReader(open("IGI/5_data_gov_ro_XLSX/_jurnal_descarcare.csv"))}
for p in pk:
    res = p.get("resources", [])
    sts = sorted({log.get(r["url"], {}).get("http_status", U) for r in res})
    files = [log.get(r["url"], {}).get("fisier_local", "") for r in res]
    fmts = sorted({(r.get("format") or "").upper().strip(".") for r in res})
    m = re.search(r"(20\d\d)", p["title"])
    rel = "YES" if re.search(r"azil|protec|ucrain|refug", p["title"], re.I) else "TO_VERIFY"
    add(dimension="DISSEMINATION", source_org="IGI (prin data.gov.ro)", product_title=p["title"].strip(),
        product_type="open dataset", url="https://data.gov.ro/dataset/" + p["name"],
        local_file=" | ".join("IGI/5_data_gov_ro_XLSX/" + x for x in files if x),
        issue_year=m[1] if m else U, issue_year_source="titlul setului de date" if m else "N/A",
        publication_date=p["metadata_created"][:10], publication_date_source="CKAN metadata_created",
        upload_date=p["metadata_modified"][:10], upload_date_source="CKAN metadata_modified",
        original_format="/".join(fmts), http_status="/".join(sts),
        machine_readable_data="YES (XLSX)", statistical_content_relevant=rel,
        evidence_status="VERIFIED_FILE" if files else "NOT_OBTAINED",
        notes="Nu este legat de pe igi.mai.gov.ro/statistici.")

# ---------- INS TEMPO ----------
for f in sorted(glob.glob("INS_TEMPO/metadate_tabele/*.json")):
    m = json.load(open(f))
    code = os.path.basename(f).split("_")[0]
    add(dimension="DISSEMINATION", source_org="INS", product_title=f"TEMPO {code}: {m['matrixName'].strip()}",
        product_type="statistical table (metadata only)", url="http://statistici.insse.ro:8077/tempo-online/",
        local_file=f, upload_date=m.get("ultimaActualizare") or U, upload_date_source="TEMPO câmpul ultimaActualizare",
        original_format="TEMPO (export CSV/XLS din interfață)", http_status="200 (API metadate); export date gol",
        machine_readable_data="YES (la sursă)", statistical_content_relevant="PARTIAL (migranți, nu refugiați)",
        evidence_status="METADATA_ONLY",
        notes="Valorile nu au fost obținute automat; https://statistici.insse.ro/tempo-online/ nu răspunde, interfața merge pe portul 8077.")

# ---------- UNHCR ----------
for f in sorted(glob.glob("UNHCR/rapoarte/*.pdf")):
    b = os.path.basename(f)
    dt = re.match(r"(\d{4}-\d{2}-\d{2})", b)
    add(dimension="DISSEMINATION", source_org="UNHCR", product_title=b[:-4].replace("_", " "), product_type="report",
        url="https://data.unhcr.org/en/situations/ukraine/location/10782", local_file=f,
        issue_year=dt[1][:4] if dt else "2025–2026", issue_year_source="titlul documentului",
        publication_date=dt[1] if dt else U, publication_date_source="titlul documentului" if dt else "N/A",
        file_creation_date=pdf_created(f), original_format="PDF", http_status="200", machine_readable_data="NO",
        statistical_content_relevant="YES", evidence_status="VERIFIED_FILE",
        notes="Sursă complementară, nu face parte din sistemul statistic național.")
for f in sorted(glob.glob("UNHCR/rapoarte_primite_de_la_echipa/*.pdf")):
    add(dimension="DISSEMINATION", source_org="UNHCR / inter-agency", product_title=os.path.basename(f)[:-4],
        product_type="report", url=U, local_file=f, file_creation_date=pdf_created(f), original_format="PDF",
        http_status="N/A (primit de la echipă)", machine_readable_data="NO", statistical_content_relevant="TO_VERIFY",
        evidence_status="RECEIVED_FROM_TEAM")
_P = "https://api.unhcr.org/population/v1/"
RDF_URL = {  # the exact API queries behind each file (each one returns the same number of rows as the file)
    "cereri_azil_ROU_pe_origine_accesat_2026-11-24.csv": _P + "asylum-applications/?coa=ROM&coo_all=true&yearFrom=2016&yearTo=2026&limit=1000",
    "decizii_azil_ROU_pe_origine_accesat_2026-11-24.csv": _P + "asylum-decisions/?coa=ROM&coo_all=true&yearFrom=2016&yearTo=2026&limit=1000",
    "populatie_tara_azil_ROU_pe_origine_accesat_2026-11-24.csv": _P + "population/?coa=ROM&coo_all=true&yearFrom=2016&yearTo=2026&limit=1000",
    "populatie_tara_azil_ROU_total_accesat_2026-11-24.csv": _P + "population/?coa=ROM&yearFrom=2016&yearTo=2026",
}
for f in sorted(glob.glob("UNHCR/Refugee_Data_Finder/*.csv")):
    add(dimension="DISSEMINATION", source_org="UNHCR", product_title="Refugee Data Finder – " + os.path.basename(f)[:-4],
        product_type="dataset", url=RDF_URL[os.path.basename(f)], local_file=f,
        original_format="JSON API → CSV", http_status="200", machine_readable_data="YES",
        statistical_content_relevant="YES", evidence_status="VERIFIED_FILE",
        notes="Anii 2016–2026; valorile pentru 2026 sunt probabil intermediare (mid-year).")
add(dimension="DISSEMINATION", source_org="UNHCR", product_title="Ukraine situation – populație pe țări (widget)",
    product_type="dataset", url="https://data.unhcr.org/en/situations/ukraine/location/10782",
    local_file="UNHCR/date/unhcr_ukraine_situation_population_by_country_accesat_2026-11-24.csv",
    original_format="JSON", http_status="200", machine_readable_data="YES",
    statistical_content_relevant="PARTIAL", evidence_status="VERIFIED_FILE",
    notes="Pentru România valoarea este trecerea cumulată a frontierei, NU numărul de refugiați.")
add(dimension="DISSEMINATION", source_org="UNHCR", product_title="Arhiva rapoartelor săptămânale România 2025–2026",
    product_type="report series", url="https://data.unhcr.org/en/search", local_file="",
    original_format="PDF", http_status="503 („Search is temporarily unavailable to automated clients”)",
    machine_readable_data="NO", statistical_content_relevant="YES", evidence_status="NOT_OBTAINED",
    notes="De descărcat manual.")

# ---------- DATA_USE ----------
for f, org, title, yr in [
    ("DATA_USE/Strategii_nationale/SNI_2026-2030_Anexa_1.pdf", "MAI", "Strategia națională privind imigrația 2026–2030 (Anexa 1)", "2026"),
    ("DATA_USE/Strategii_nationale/SNI_2021-2024_HG_884-2021_hotarare_accesat_2026-11-24.pdf", "Guvernul României", "HG 884/2021 – aprobarea SNI 2021–2024", "2021"),
    ("DATA_USE/Strategii_nationale/SNI_2021-2024_Anexa1_Strategia_accesat_2026-11-24.pdf", "Guvernul României", "SNI 2021–2024 – Strategia", "2021"),
    ("DATA_USE/Strategii_nationale/SNI_2021-2024_Anexa2_Plan_de_actiune_accesat_2026-11-24.pdf", "Guvernul României", "SNI 2021–2024 – Plan de acțiune", "2021"),
    ("DATA_USE/UNHCR/RRP_2025-2026_Romania.pdf", "UNHCR", "Romania Refugee Response Plan 2025–2026", "2025"),
    ("DATA_USE/UNHCR/SEIS_Romania_2025_raport_final.pdf", "UNHCR", "SEIS România 2025 – raport final", "2025"),
    ("DATA_USE/UNHCR/SEIS_Romania_2024_raport_final.pdf", "UNHCR", "SEIS România 2024 – raport final", "2024"),
    ("DATA_USE/Integrare_ANOFM_Educatie/ANOFM_Situatia_incadrarii_cetatenilor_ucraineni_31-octombrie-2026.pdf", "ANOFM", "Situația încadrării cetățenilor ucraineni – 31.10.2026", "2026"),
    ("DATA_USE/Integrare_ANOFM_Educatie/ME_Raport_Starea_invatamantului_preuniversitar_2024-2025.pdf", "Ministerul Educației", "Starea învățământului preuniversitar 2024–2025", "2025"),
] + [(f, "ECRE/AIDA", "AIDA Romania – " + os.path.basename(f)[:-4], re.search(r"20\d\d", os.path.basename(f))[0])
     for f in sorted(glob.glob("DATA_USE/AIDA/*.pdf"))]:
    note = ""
    if org in ("ANOFM", "Ministerul Educației"):
        note = "Atenție: cetățenie ucraineană ≠ statut de refugiat/protecție temporară (definiții EGRISS)."
    url = {
        "SNI_2026": "https://webapp.mai.gov.ro/frontend/documente_transparenta/793_1773733302_Anexa%20nr.%201-%20SNI%202026-2030.pdf",
        "HG_884": "https://legislatie.just.ro/Public/DetaliiDocumentAfis/245959",
        "Anexa1_Strategia": "https://legislatie.just.ro/Public/DetaliiDocumentAfis/245996",
        "Anexa2_Plan": "https://legislatie.just.ro/Public/DetaliiDocumentAfis/245997",
        "RRP_2025": "https://data.unhcr.org/en/documents/details/121189",
        "SEIS_Romania_2025": "https://data.unhcr.org/en/documents/details/124673",
        "SEIS_Romania_2024": "https://data.unhcr.org/en/documents/details/116837",
        "ANOFM": "https://www.anofm.ro/wp-content/uploads/2026/11/Situatia-incadrarii-cetatenilor-ucraineni_31-octombrie-2026.pdf",
        "ME_Raport": "https://www.edu.ro/sites/default/files/_fi%C8%99iere/Minister/2025/div/Rapoarte_sistem/RAport_Stare_invatamant_preuniversitar_2024-2025.pdf",
        "AIDA": "https://asylumineurope.org/reports/country/romania/",
    }
    url = next((v for k, v in url.items() if k in f), U)
    if os.path.basename(os.path.dirname(f)) == "AIDA":  # direct link to the PDF, from the country page saved on 24.11.2026
        _up = {"2022": "2023/05", "2023": "2024/07", "2024": "2025/08", "2025": "2026/06"}[yr]
        url = f"https://asylumineurope.org/wp-content/uploads/{_up}/{os.path.basename(f)}"
    add(dimension="DATA_USE", source_org=org, product_title=title, product_type="policy / report", url=url,
        local_file=f, issue_year=yr, issue_year_source="titlul documentului", file_creation_date=pdf_created(f),
        original_format="PDF" if "accesat" not in f else "HTML (legislatie.just.ro)",
        original_html_saved="NO", converted_pdf="YES" if "accesat" in f else "NO",
        conversion_method="Chrome headless print-to-pdf" if "accesat" in f else "N/A",
        http_status="200", machine_readable_data="NO", statistical_content_relevant="TO_VERIFY (citări de date)",
        evidence_status="VERIFIED_FILE", notes=note)
for f, title, ts in [
    ("DATA_USE/Programul_National_AMIF/PN_AMIF_2021-2027_pagina_EROARE_502.html", "Programul Național AMIF 2021–2027 – pagina", "2026-11-23T22:32:16Z"),
    ("DATA_USE/Programul_National_AMIF/PN_AMIF_v6_pagina_EROARE_502.html", "Programul Național AMIF v6.0 – anunț revizuire", "2026-11-23T22:35:02Z"),
]:
    add(dimension="DATA_USE", source_org="MAI (fed.mai.gov.ro)", product_title=title, product_type="policy",
        url="https://fed.mai.gov.ro/", local_file=f, original_format="HTML", http_status="502",
        access_error_timestamp=ts, machine_readable_data=U, statistical_content_relevant=U,
        evidence_status="NOT_OBTAINED", notes="Server 502 la două încercări; de reîncercat manual.")

# ---------- Cadre metodologice ----------
for f, org, t in [
    ("EGRISS/International-Recommendations-on-Refugee-Statistics.pdf", "EGRISS", "IRRS – text complet"),
    ("EGRISS/2024-EGRISS_IRRS_FINAL_WEB.pdf", "EGRISS", "IRRS – rezumat oficial"),
    ("EGRISS/The-International-Recommendations-on-IDP-Statistics.pdf", "EGRISS", "IRIS"),
    ("EGRISS/International_Recommendations_on_Statelessness_Statistics_Jan_2023_final.pdf", "EGRISS", "IROSS"),
    ("Cadre_metodologice/ODIN/ODIN_2024-25_Methodology_Guide.pdf", "Open Data Watch", "ODIN 2024/25 Methodology Guide"),
    ("Cadre_metodologice/ODIN/ODIN_2020-21_Methodology_Guide.pdf", "Open Data Watch", "ODIN 2020/21 Methodology Guide"),
    ("Cadre_metodologice/WorldBank_SPI/SPI_methodology_Dang_et_al_2023_Scientific_Data.pdf", "World Bank", "SPI – metodologie (Dang et al. 2023)"),
    ("Cadre_metodologice/WorldBank_SPI/SPI_Romania_WorldBank_API_accesat_2026-11-24.csv", "World Bank", "SPI – scoruri România 2016–2024"),
    ("Cadre_metodologice/Statelessness_Index_RO/ENS_Statelessness_Index_Survey-Romania-2024.pdf", "European Network on Statelessness", "Statelessness Index – Romania survey 2024"),
    ("Cadre_metodologice/Statelessness_Index_RO/Statelessness_Index_Romania_pagina_accesat_2026-11-24.pdf", "European Network on Statelessness", "Statelessness Index – pagina România"),
    ("eurostat_RO/API_doc/Eurostat_API_getting_started_accesat_2026-11-24.pdf", "Eurostat", "API – Getting started"),
]:
    add(dimension="METHOD", source_org=org, product_title=t, product_type="methodology", local_file=f,
        original_format=f.rsplit(".", 1)[1].upper(), http_status="200",
        machine_readable_data="YES" if f.endswith(".csv") else "NO", statistical_content_relevant="N/A",
        evidence_status="VERIFIED_FILE")
add(dimension="METHOD", source_org="UNECE", product_title="GSBPM v5.1 (faza 7 – Disseminate)", product_type="methodology",
    url="https://unece.org/statistics/documents/2019/01/standards/gsbpm-v51", local_file="", original_format="PDF",
    http_status="403 (Cloudflare bot check)", machine_readable_data="N/A", statistical_content_relevant="N/A",
    evidence_status="NOT_OBTAINED", notes="De descărcat manual. „5.2” nu e diseminarea: în GSBPM 5.1 diseminarea este faza 7.")

# ---------- Surse complementare ----------
SC = "Surse_complementare/"
for f, org, t, url in [
    (SC + "EUAA_2026_Asylum_Report_EN.pdf", "EUAA", "Asylum Report 2026", "https://www.euaa.europa.eu/publications/asylum-report-2026"),
    (SC + "EUAA_2026_Asylum_Report_Executive_Summary_EN.pdf", "EUAA", "Asylum Report 2026 – Executive Summary", "https://euaa.europa.eu/publications/asylum-report-2026-executive-summary"),
    (SC + "EC_Romania_Toolkit_identify_address_statelessness.pdf", "Comisia Europeană", "Romania: Toolkit to identify and address statelessness",
     "https://home-affairs.ec.europa.eu/whats-new/publications/romania-toolkit-identify-and-address-statelessness_en"),
    (SC + "AIDA_Romania_Statistics_pagina_accesat_2026-11-24.pdf", "ECRE/AIDA", "AIDA Romania – Statistics (pagină)",
     "https://asylumineurope.org/reports/country/romania/statistics/"),
]:
    add(dimension="DATA_USE", source_org=org, product_title=t, product_type="report", url=url, local_file=f,
        file_creation_date=pdf_created(f), original_format="HTML" if "pagina" in f else "PDF",
        original_html_saved="YES" if "pagina" in f else "NO", converted_pdf="YES" if "pagina" in f else "NO",
        conversion_method="Chrome headless print-to-pdf" if "pagina" in f else "N/A", http_status="200",
        machine_readable_data="NO", statistical_content_relevant="TO_VERIFY", evidence_status="VERIFIED_FILE")
for r in csv.DictReader(open(SC + "UNHCR_working_groups_documente_listate_accesat_2026-11-24.csv")):
    fs = glob.glob(SC + "UNHCR_working_groups/*/" + r["doc_id"] + "_*")
    add(dimension="DATA_USE", source_org="UNHCR – " + r["working_group"].replace("UNHCR_", ""), product_title=r["titlu"],
        product_type="working group document", url=r["url_detalii"], local_file=fs[0] if fs else "",
        file_creation_date=pdf_created(fs[0]) if fs and fs[0].endswith(".pdf") else U,
        original_format=os.path.splitext(fs[0])[1].upper().strip(".") if fs else U, http_status="200",
        machine_readable_data="YES" if fs and fs[0].lower().endswith((".xlsx", ".csv")) else "NO",
        statistical_content_relevant="TO_VERIFY", evidence_status="VERIFIED_FILE" if fs else "NOT_OBTAINED")
for t, url, st, note in [
    ("UNHCR Romania Education Dashboard", "https://data.unhcr.org/en/dataviz/412?geo=0&sv=0", "200", "Dashboard interactiv (JavaScript); fără export descărcat."),
    ("UNHCR Romania Protection Dashboard", "https://data.unhcr.org/en/dataviz/418?geo=0&sv=0", "200", "Dashboard interactiv (JavaScript); fără export descărcat."),
    ("IOM DTM România", "https://dtm.iom.int/romania", "403", "Acces automat refuzat; de descărcat manual."),
    ("OECD – Romania 2025, labour migration", "https://www.oecd.org/en/publications/oecd-reviews-of-labour-market-and-social-policies-romania-2025_f0532908-en/full-report/increasing-return-and-improving-management-of-labour-migration_3d6201e2.html",
     "403 (Cloudflare)", "De descărcat manual."),
    ("UNESCO – Education responses, Romania", "https://www.unesco.org/en/ukraine-war/education/romania-support", "fără răspuns (timeout)", "De descărcat manual."),
]:
    add(dimension="DATA_USE", source_org=t.split(" ")[0], product_title=t, product_type="dashboard" if "Dashboard" in t else "report",
        url=url, local_file="", original_format="HTML", http_status=st, access_error_timestamp="" if st == "200" else "2026-11-23T22:5xZ",
        machine_readable_data=U, statistical_content_relevant="TO_VERIFY",
        evidence_status="PAGE_ONLY" if st == "200" else "NOT_OBTAINED", notes=note)

# ---------- Batch 3: evaluations and surveys ----------
L3 = SC + "Lot3_evaluari_si_sondaje/"
for f, org, t, url, ptype in [
    ("UNHCR_Participatory_Assessment_Romania_2025.pdf", "UNHCR", "Participatory Assessment Romania 2025", "https://data.unhcr.org/en/documents/details/123902", "assessment"),
    ("UNHCR_REACH_MSNA_Romania_2022.pdf", "UNHCR & REACH", "Multi-Sector Needs Assessment Romania 2022", "https://data.unhcr.org/en/documents/details/98371", "survey report"),
    ("UNICEF_Shock-responsive_social_protection_Romania.pdf", "UNICEF", "Shock-responsive Social Protection in Romania", "https://www.unicef.org/romania/reports/shock-responsive-social-protection-romania", "report"),
    ("UNICEF_Social_cohesion_Ukrainian_crisis_Study_Report_2023.pdf", "UNICEF", "Social Cohesion Survey Romania 2023", "https://www.unicef.org/romania/reports/survey-regarding-social-cohesion-context-ukrainian-crisis-study-report-2023", "survey report"),
    ("UNICEF_ECA_Inclusion_learning_and_resilience.pdf", "UNICEF ECA", "Inclusion, Learning and Resilience", "https://www.unicef.org/eca/reports/inclusion-learning-and-resilience", "report"),
    ("FRA_2023_Fleeing_Ukraine_survey_en.pdf", "FRA", "Fleeing Ukraine: displaced people's experiences in the EU (EN)", "https://fra.europa.eu/en/publication/2023/ukraine-survey", "survey report"),
    ("FRA_2023_Fleeing_Ukraine_survey_ro.pdf", "FRA", "Fleeing Ukraine (versiunea RO)", "https://fra.europa.eu/en/publication/2023/ukraine-survey", "survey report"),
    ("FRA_2023_Ukraine_survey_adult_questionnaire_en.pdf", "FRA", "Fleeing Ukraine – chestionar adulți", "https://fra.europa.eu/en/publication/2023/ukraine-survey", "questionnaire"),
    ("WB_SEIS_Romania_2024_catalog_pagina_accesat_2026-11-24.pdf", "World Bank Microdata (UNHCR, IOM, CSCM, CNRR)", "SEIS Romania 2024 – fișa din catalog", "https://microdata.worldbank.org/catalog/6617", "microdata catalog"),
    ("WB_SEIS_Romania_2024_metadate_DDI.xml", "World Bank Microdata (UNHCR, IOM, CSCM, CNRR)", "SEIS Romania 2024 – metadate DDI", "https://microdata.worldbank.org/metadata/export/6617/ddi", "metadata"),
    ("WB_SEIS_Romania_2024_metadate.json", "World Bank Microdata (UNHCR, IOM, CSCM, CNRR)", "SEIS Romania 2024 – metadate JSON", "https://microdata.worldbank.org/metadata/export/6617/json", "metadata"),
]:
    p = L3 + f
    is_pdf = f.endswith(".pdf")
    add(dimension="DATA_USE", source_org=org, product_title=t, product_type=ptype, url=url, local_file=p,
        file_creation_date=pdf_created(p) if is_pdf else U,
        upload_date="2025-03-31" if "WB_SEIS" in f else U, upload_date_source="catalog: Created on / Last modified" if "WB_SEIS" in f else "N/A",
        original_format=f.rsplit(".", 1)[1].upper() if "pagina" not in f else "HTML",
        converted_pdf="YES" if "pagina" in f else "NO", conversion_method="Chrome headless print-to-pdf" if "pagina" in f else "N/A",
        http_status="200", machine_readable_data="YES (metadate)" if not is_pdf else "NO",
        statistical_content_relevant="TO_VERIFY", evidence_status="VERIFIED_FILE",
        notes="Microdatele SEIS nu au fost descărcate (necesită acceptarea termenilor pe portal)." if "WB_SEIS" in f else
              ("Atenție: populația țintă = persoane strămutate din Ucraina, nu neapărat definiții EGRISS." if org in ("FRA", "UNICEF", "UNICEF ECA") else ""))
for t, url, st, ts in [
    ("UNHCR Romania Prioritization Survey 2024 / Participatory Assessment results", "https://help.unhcr.org/romania/wp-content/uploads/sites/93/2025/01/moderated_UNHCR-Participatory-Assessment-results-report-_landscape-1.pdf", "403", "2026-11-23T23:0xZ"),
    ("UNHCR Romania Annual Overview 2024", "https://www.unhcr.org/sites/default/files/2025-01/UNHCR%20Romania%20Annual%20Overview%202024.pdf", "403", "2026-11-23T23:0xZ"),
    ("MAI – Comitetul de Monitorizare FAMI 2021–2027", "https://fed.mai.gov.ro/fed-2021-2027/comitet-de-monitorizare/", "502", "2026-11-23T23:0xZ"),
]:
    add(dimension="DATA_USE", source_org=t.split(" ")[0], product_title=t, product_type="report" if "MAI" not in t else "policy / governance",
        url=url, local_file=(L3 + "_html/MAI_FAMI_Comitet_Monitorizare_EROARE_502.html") if "MAI" in t else "",
        original_format="PDF" if "MAI" not in t else "HTML", http_status=st, access_error_timestamp=ts,
        machine_readable_data=U, statistical_content_relevant="TO_VERIFY", evidence_status="NOT_OBTAINED",
        notes="De descărcat manual din browser.")

# ---------- Sources added / recovered on retry (24.11.2026, ~01:22 UTC) ----------
RETRY_TS = "2026-11-24T01:22Z"
for r in rows:
    if r["product_title"].startswith("Arhiva evaluărilor IGI") or r["product_title"].startswith("Programul Național AMIF"):
        r["evidence_status"] = "VERIFIED_FILE (la reîncercare)"
        r["http_status"] = "502 la prima încercare; 200 la reîncercare " + RETRY_TS
        r["notes"] = "Indisponibilitate intermitentă (~15 min). Fișierele recuperate sunt salvate alături."
for f, org, t, url, ptype, note in [
    ("eurostat_RO/migr_resvalid_RO_toate.csv", "Eurostat", "migr_resvalid: permise valabile (refugiat, protecție subsidiară) – stoc anual RO", "https://ec.europa.eu/eurostat/databrowser/view/migr_resvalid/default/table", "dataset", "Completează S4 (stoc beneficiari protecție internațională)"),
    ("eurostat_RO/migr_pop1ctz_RO_apatrizi.csv", "Eurostat (date transmise de INS)", "migr_pop1ctz: populație după cetățenie, inclusiv apatrizi (STLS), RO", "https://ec.europa.eu/eurostat/databrowser/view/migr_pop1ctz/default/table", "dataset", "INS produce anual cifra apatrizilor (268–319) și o publică în TEMPO (POP105B), fără dată de publicare"),
    ("eurostat_RO/migr_asyunaa_RO.csv", "Eurostat", "migr_asyunaa: minori neînsoțiți solicitanți de azil, RO", "https://ec.europa.eu/eurostat/databrowser/view/migr_asyunaa/default/table", "dataset", "Dezagregare UAM absentă din fișierele naționale"),
    ("INS_TEMPO/recensamant_2021/Tabel-1.18_populatie_dupa_cetatenie.xls", "INS – Recensământ 2021", "Tabel 1.18: Populația rezidentă după cetățenie (inclusiv Apatrid)", "https://www.recensamantromania.ro/wp-content/uploads/2023/05/Tabel-1.18.xls", "census table", "61 apatrizi; 387 celule suprimate (*)"),
    ("UNHCR/Refugee_Data_Finder/demografie_ROU_accesat_2026-11-24.json", "UNHCR", "Refugee Data Finder – demografie (sex × vârstă) RO", "https://api.unhcr.org/population/v1/demographics/?coa=ROM", "dataset", "Clase de vârstă 0–4/5–11/12–17/18–59/60+"),
    ("comparatie_tari/data_europa_eu_rezultate_brute_accesat_2026-11-24.json", "data.europa.eu", "Recoltare portal european – 4.166 înregistrări, 31 de țări", "https://data.europa.eu/api/hub/search/search", "catalogue harvest", "Include scorul MQA pe set"),
    ("comparatie_tari/worldbank_SPI_31_tari_accesat_2026-11-24.csv", "World Bank", "SPI 2019–2024 pentru 31 de țări (test de validitate)", "https://api.worldbank.org/v2/country/AUT;BEL;BGR;CHE;CYP;CZE;DEU;DNK;ESP;EST;FIN;FRA;GRC;HRV;HUN;IRL;ISL;ITA;LIE;LTU;LUX;LVA;MLT;NLD;NOR;POL;PRT;ROU;SVK;SVN;SWE/indicator/IQ.SPI.OVRL;IQ.SPI.PIL1;IQ.SPI.PIL2;IQ.SPI.PIL3;IQ.SPI.PIL4;IQ.SPI.PIL5?source=2&format=json&date=2019:2025&per_page=2000", "dataset", ""),
] + [(f, "MAI – Fonduri externe (AMIF)", os.path.basename(f)[:-4], "https://fed.mai.gov.ro/fed-2021-2027/comitet-de-monitorizare/", "policy / report",
      "Recuperat la reîncercare; folosit în extensia Data Use / Participation") for f in sorted(glob.glob("DATA_USE/Programul_National_AMIF/*.pdf"))]:
    add(dimension="DISSEMINATION" if "eurostat" in f or "INS_" in f or "UNHCR" in f else ("METHOD" if "comparatie" in f else "DATA_USE"),
        source_org=org, product_title=t, product_type=ptype, url=url, local_file=f,
        original_format=f.rsplit(".", 1)[1].upper(), http_status="200", access_error_timestamp="",
        machine_readable_data="YES" if f.endswith((".csv", ".json", ".xls")) else "NO",
        statistical_content_relevant="YES" if ptype in ("dataset", "census table") else "TO_VERIFY", evidence_status="VERIFIED_FILE", notes=note)

with open("_evidenta/inventar_dovezi.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=FIELDS)
    w.writeheader()
    w.writerows(rows)
print(len(rows), "rânduri")
