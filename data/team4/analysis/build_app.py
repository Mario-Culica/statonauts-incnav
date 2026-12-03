"""Builds the app (analysis/app/index.html) from analysis/out/results.json.

Run: python3 analysis/build_app.py   (after analysis/pipeline.py)
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
R = json.load(open("analysis/out/results.json", encoding="utf-8"))

# Evidence notes from the coding sheet, in English for the jury (same information as in the CSV).
NOTES = {
    "S1": {"INS_census": "Census 2021 has no protection-status variable.", "INS_TEMPO": "No TEMPO table on asylum (search of all table names).",
           "IGI_web": "Press release 20.01.2026: 1,200 applications in 2025; Analiza 2025: 1,199.",
           "IGI_opendata": "Monthly XLSX, sheet CA: Ukrainian citizens only, not stated in the file.",
           "Eurostat": "SDMX-CSV monthly, by citizenship × sex × age, with Romania SIMS metadata.",
           "UNHCR_RDF": "Annual, via API."},
    "S2": {"INS_census": "Census 2021 has no protection-status variable.", "INS_TEMPO": "No TEMPO table.", "IGI_web": "Evaluare 2024: 1,932 decided, 242 refugee status, 482 subsidiary protection (PDF).",
           "IGI_opendata": "Not published.", "Eurostat": "SDMX-CSV quarterly.", "UNHCR_RDF": "Annual, via API."},
    "S3": {"INS_census": "Census 2021 has no protection-status variable.", "INS_TEMPO": "No TEMPO table.", "IGI_web": "Analiza 2025 mentions pending cases without a number.",
           "IGI_opendata": "Not published.", "Eurostat": "SDMX-CSV monthly.", "UNHCR_RDF": "Asylum-seeker stock, annual."},
    "S4": {"INS_census": "Census 2021 has no protection-status variable.", "INS_TEMPO": "No TEMPO table.", "IGI_web": "Only participants in integration programmes (1,019), not the stock.",
           "IGI_opendata": "Not published.", "Eurostat": "migr_resvalid: valid permits for refugee and subsidiary protection status at 31 December (4,594 in 2025), by citizenship.", "UNHCR_RDF": "Refugee stock, annual (includes TP)."},
    "S5": {"INS_census": "Census 2021 has no protection-status variable.", "INS_TEMPO": "No TEMPO table.", "IGI_web": "Press release 14.09.2026: 223,808 registered since 2022 (cumulative).",
           "IGI_opendata": "Monthly XLSX, sheet PT: permits issued (a flow), not a stock; concept not stated.",
           "Eurostat": "SDMX-CSV monthly, end-of-month stock.", "UNHCR_RDF": "Included in the refugee total, not separate."},
    "S6": {"INS_census": "Census 2021, table 1.18 (XLS): 61 stateless persons by sex and county, small cells suppressed (*). Self-declared, decennial.",
           "INS_TEMPO": "Matrix POP105B: resident population by citizenship, category “Apatrid”, annual 2014–2025 (293 in 2025); found at the source check of 03.12.2026.", "IGI_web": "No figure in 2022–2025 reports or press releases.",
           "IGI_opendata": "Not published.", "Eurostat": "migr_pop1ctz: stateless population on 1 January (293 in 2025), transmitted by INS; the same series is in TEMPO POP105B.", "UNHCR_RDF": "Stateless stock, annual."},
}
R["coding"] = NOTES
I = {i["code"]: i for i in R["indicators"]}
T = R["timeliness"]
coh = R["coherence"]
R["ind_en"] = {
    "D1": "4 of 6 statistics have a national release: asylum applications, decisions, temporary protection (IGI) and stateless persons (2021 Census).",
    "D2": "Three partial structured series count 0.5 each: asylum (Ukrainians only), TP (permits issued), stateless (census, self-declared) → 1.5 of 6.",
    "D3": f"Median delay {T['monthly_median_lag_last12']:g} days over the last 12 monthly files; {round(T['regularity_24m']*24)} of 24 months published.",
    "D4": "Sex = 1; age = 0.5 (classes differ from Eurostat); citizenship = 0; location = 0; disability = 0.",
    "D5": "Period, producer, date and CC-BY licence present; population covered and method absent; concept partial.",
    "D6": f"{len(coh)} checks: {sum(1 for c in coh if c['puncte']==1)} coherent, {sum(1 for c in coh if c['puncte']==0.5)} minor gap, {sum(1 for c in coh if c['puncte']==0.25)} undocumented definition, {sum(1 for c in coh if c['puncte']==0)} conflict or unexplained.",
    "D7": "Listed on data.gov.ro and stable there; no link from IGI's statistics page; INS publishes the stateless count in the census and, once a year, in TEMPO POP105B (0.5); no release calendar; IGI site intermittently unavailable (502 for ~15 minutes, then 200) (0.5). Portal search MRR = 0.38.",
}
import csv as _csv
R["stats"] = json.load(open("analysis/statistica/rezultate.json", encoding="utf-8"))
R["h2_countries"] = [{k: r[k] for k in ("tara", "pondere_scaderi", "raport_stoc_cumul", "scaderi", "tranzitii")}
                     for r in _csv.DictReader(open("analysis/statistica/H2_tari_stoc_vs_cumul.csv", encoding="utf-8"))]
# ---- results of the extended analyses (EDA, ML, NLP, countries, accessibility) ----
R["eda"] = json.load(open("analysis/eda/eda_rezultate.json", encoding="utf-8"))
R["ml"] = json.load(open("analysis/ml/ml_rezultate.json", encoding="utf-8"))
R["nlp"] = json.load(open("analysis/nlp/nlp_rezultate.json", encoding="utf-8"))
R["nlp"]["validare"] = json.load(open("analysis/nlp/N6_metrici_validare.json", encoding="utf-8"))
R["nlp"]["N5"].pop("ro", None)  # Romanian topics include an author list (personal names); not needed by the app
R["nlp"]["kappa"] = json.load(open("analysis/statistica/kappa_validare.json", encoding="utf-8"))
R["tari"] = json.load(open("analysis/tari/tari_rezultate.json", encoding="utf-8"))
R["acc"] = json.load(open("analysis/accesibilitate/accesibilitate_rezultate.json", encoding="utf-8"))
R["tari_profil"] = [r for r in _csv.DictReader(open("analysis/tari/T2_profil_tari_portal.csv", encoding="utf-8"))]
_pub = {}
for r in _csv.DictReader(open("analysis/tari/T1_seturi_FDP_data_europa_eu.csv", encoding="utf-8")):
    _pub.setdefault(r["tara"], {}).setdefault(r["tip_editor"], 0)
    _pub[r["tara"]][r["tip_editor"]] += 1
R["tari_editori"] = _pub
R["tari_eurostat"] = [r for r in _csv.DictReader(open("analysis/tari/T3_eurostat_actualitate_tari.csv", encoding="utf-8"))]
R["clustere"] = [{k: r[k] for k in ("tara", "cluster", "PC1", "PC2", "pondere_scaderi", "rata_iesire_lunara", "corelatie_dS_acordari")}
                 for r in _csv.DictReader(open("analysis/ml/M3_tari_caracteristici_clustere.csv", encoding="utf-8"))]
_tot = {}
for r in _csv.DictReader(open("eurostat_RO/migr_asyappctzm_RO_linear.csv", encoding="utf-8")):
    if r["citizen"] == "TOTAL" and r["sex"] == "T" and r["age"] == "TOTAL" and r["applicant"] == "TOTAL":
        _tot[r["TIME_PERIOD"]] = int(float(r["OBS_VALUE"]))
R["serie_cereri"] = [{"month": k, "v": _tot[k]} for k in sorted(_tot)]
_dec = {}
for r in _csv.DictReader(open("eurostat_RO/migr_asydcfstq_RO_linear.csv", encoding="utf-8")):
    if r["citizen"] == "TOTAL" and r["sex"] == "T" and r["age"] == "TOTAL" and r["decision"] in ("TOTAL", "POS"):
        _dec.setdefault(r["TIME_PERIOD"], {})[r["decision"]] = int(float(r["OBS_VALUE"]))
R["serie_decizii"] = [{"q": k, **v} for k, v in sorted(_dec.items())]
R["citari"] = [r for r in _csv.DictReader(open("analysis/nlp/N4_citari_per_10k_cuvinte.csv", encoding="utf-8"))]
_cl = [r for r in _csv.DictReader(open("analysis/nlp/N2_N3_afirmatii_extrase_si_verificate.csv", encoding="utf-8"))]
R["nlp_funnel"] = {"extrase": len(_cl),
                   "subpopulatie": sum(r["verdict"].startswith("necomparabil (sub") for r in _cl),
                   "partial_sau_fara_an": sum(r["verdict"].startswith("necomparabil (an") or r["verdict"].startswith("necomparabil (fără") or r["verdict"].startswith("necomparabil (valoare") for r in _cl),
                   "subtotal_numeric": sum((not r["verdict"].startswith("necomparabil")) and r["posibil_subtotal"] == "True" for r in _cl)}
R["nlp_funnel"]["comparabile"] = R["nlp"]["N3"]["comparabile"]
R["stats"]["H2_tari"] = R.get("h2_countries", [])
R["validitate"] = json.load(open("analysis/validitate/validitate_rezultate.json", encoding="utf-8"))
R["validitate_tari"] = [{k: r[k] for k in ("tara", "compozit", "IQ.SPI.OVRL", "IQ.SPI.PIL2", "NSO_publica")}
                        for r in _csv.DictReader(open("analysis/validitate/V1_tari_incnav_vs_SPI.csv", encoding="utf-8"))]
# ---- methodology v2.2 (primary) headline, read from analysis/v2/rezultate_v2.json ----
# The rest of the app runs the v1 engine; its scores are shown as the "v1 baseline".
_v2 = json.load(open("analysis/v2/rezultate_v2.json", encoding="utf-8"))
R["v22"] = {"countries": {c: {"score": t["scor"], "indicators": t["indicatori"], "mc90": t["monte_carlo_90"],
                              "p_above_50": t["P_peste_50"], "baseline_v1": t["baseline_v1"]}
                          for c, t in _v2["tari"].items()}}
# evidence explorer: separate file (served next to the page, loaded with fetch)
_ev = []
for r in _csv.DictReader(open("_evidenta/inventar_dovezi.csv", encoding="utf-8-sig")):
    _ev.append({k: r.get(k, "") for k in ("id", "dimension", "source_org", "product_title", "product_type", "url", "original_format",
                                          "http_status", "evidence_status", "issue_year", "publication_date", "machine_readable_data",
                                          "statistical_content_relevant", "notes", "local_file")})
json.dump(_ev, open("analysis/app/evidence.json", "w", encoding="utf-8"), ensure_ascii=False)
tpl = open("analysis/app/template.html", encoding="utf-8").read()
out = tpl.replace("/*__DATA__*/null", json.dumps(R, ensure_ascii=False))
open("analysis/app/index.html", "w", encoding="utf-8").write(out)
print("analysis/app/index.html", len(out) // 1024, "KB")
