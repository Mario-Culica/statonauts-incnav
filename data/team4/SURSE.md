# UNHCR Datathon 2026 — Team 4: the inventory of sources

The access date is **24.11.2026** (Romanian time). The times of errors are given in UTC.

**The full evidence inventory, with one row per product, is in [`_evidenta/inventar_dovezi.csv`](_evidenta/inventar_dovezi.csv) (333 rows).** You can rebuild it with `python3 _evidenta/build_inventar.py`.

Fields: issue_number, issue_year, issue_year_source, publication_date, publication_date_source, upload_date, upload_date_source, file_creation_date, access_date, original_format, original_html_saved, converted_pdf, conversion_method, http_status, access_error_timestamp, machine_readable_data, statistical_content_relevant, evidence_status.

Filling rules:
- The issue year is taken **only from the text of the document**, never from the URL path.
- If a date cannot be verified, the field gets `UNKNOWN`.
- For press releases, **the original HTML is the main evidence**. The generated PDF is only a working copy.

Folder and file names are in Romanian, as in the data package. They are kept unchanged because the scripts use them.

---

## DISSEMINATION

### Eurostat — `eurostat_RO/`

| File | Dataset | Period (RO) |
|---|---|---|
| `migr_asyappctzm_RO_linear.csv` | Asylum applicants, monthly | 2022-01 → 2026-10 |
| `migr_asytpsm_RO_linear.csv` | Beneficiaries of temporary protection, monthly | 2022-03 → 2026-09 |
| `migr_asypenctzm_RO_linear.csv` | Pending applications, monthly | 2022-01 → 2026-09 |
| `migr_asydcfstq_RO_linear.csv` | First-instance decisions, quarterly | 2022-T1 → 2026-T3 |

All are in SDMX-CSV format, obtained through the SDMX 2.1 API, with all dimensions and with the `OBS_FLAG`/`CONF_STATUS` columns.

The metadata are in `metadata/`:
- SIMS Romania (asylum) and the quality tables for RO;
- ESMS for asylum and for temporary protection, with annexes;
- footnotes.

The API documentation is in `API_doc/`.

### IGI — `IGI/`

**`1_Buletin_Migratia_si_Azilul/` (the Migration and Asylum Bulletin, issues 64–78)**

The issue year is the one printed on the cover:

| No. | Issue year | Uploaded (URL path) | Created (PDF metadata) |
|---|---|---|---|
| 64 | 2021 | 2021-11 | 2021-11-08 |
| 65 | **2021** | 2022-02 | 2021-12-22 |
| 66 | 2022 | 2022-08 | 2022-08-31 |
| 67, 68, 69 | 2023 | 2023-04, 2023-06, 2023-09 | 2023-03-07, 2023-06-12, 2023-09-18 |
| 70, 71, 72 | **2024** | **2025-04** (all) | 2024-07-03, 2024-11-25, 2024-12-23 |
| 73, 74, 75, 76 | 2025 | 2025-05, 2025-08, 2025-12, 2026-01 | 2025-05-19, 2025-08-19, 2025-12-08, 2026-01-14 |
| 77, 78 | 2026 | 2026-05, 2026-10 | 2026-05-22, 2026-09-24 |

- The 2024 issues **were produced**, but were uploaded to the site only in April 2025. For 2022 there is a single issue (no. 66).
- The archive page shows no publication date, so `publication_date = UNKNOWN`.
- The bulletins contain articles about asylum. The automated analysis found no statistical tables, so the statistical relevance is marked `TO_VERIFY`. We did not check the bulletin's officially declared frequency.

**`2_Analize_anuale/` (annual reviews)**
- The activity reviews for 2022, 2023, **2024** (`Evaluare.pdf`) and 2025. The upload dates come from the media API of the IGI site.
- The archive of reviews (`/evaluari/`) returned **502**: `pagina_evaluari_EROARE_502.html`, at 2026-11-23T22:35:03Z.

**`3_Comunicate/` (press releases)**: 5 press releases. The publication date is the one shown on the page. The original HTML is in `html_original/`.

**`4_Statistici_arhiva/` (statistics archive)**: the “Statistici” page contains only 3 PDFs from 2010–2011.

**`5_data_gov_ro_XLSX/` — important correction: IGI does publish structured data, but on data.gov.ro, not on its own site**
- There are 144 datasets, all XLSX. Among them is a monthly series, “LUNA … – PROTECȚIE TEMPORARĂ ȘI SOLICITĂRI AZIL” (month … – temporary protection and asylum applications), which runs to October 2026.
- The IGI “Statistici” page links to these datasets: its first content link, “Date deschise”, points to IGI on data.gov.ro (present in our archived copy of 24.11.2026). We first recorded it as missing; the human check of 6.12.2026 corrected this.
- The December 2025 dataset has an empty resource, with no URL, next to the valid file. This is a minor catalogue defect: the data exist.
- The download log, with HTTP status and timestamp, is `_jurnal_descarcare.csv`.

**502 errors on IGI**

| Time (UTC) | What happened |
|---|---|
| 2026-11-23T22:18–22:20 | Downloads with curl succeeded (200). |
| ~22:20 | The automated browser received 502. |
| 22:31:49 | All IGI PDFs returned 502 on the re-check. |

The correct conclusion is an **observed** technical access problem, not a permanent unavailability.

### INS TEMPO — `INS_TEMPO/`

- We saved the metadata for 11 relevant tables.
- **The values were not obtained automatically.** The address `https://statistici.insse.ro/tempo-online/` does not work, but **the interface works at `http://statistici.insse.ro:8077/tempo-online/`**. The export steps are in `tabele_relevante_migratie.md`.

### UNHCR — `UNHCR/`

- **`rapoarte/`** (reports): the Situation Updates of 9, 16 and 23 November 2026, the Funding Update of October 2026 and the RRP 2025–2026, Romania chapter.
- **`rapoarte_primite_de_la_echipa/`** (reports received from the team): the GBV SWG Action Plan, the Donor Meet-up of 28.11.2025 and the RLO/CBO Factsheet of November 2026.
- **`Refugee_Data_Finder/`**: refugees, asylum seekers and stateless persons, plus applications and decisions, for 2016–2026 and by country of origin. The 2026 values are probably provisional.
- **`date/`** (data): data from the widget for the Ukraine situation. For Romania, the value means **border crossings**, not refugees.
- **Not obtained:** the archive of weekly reports for 2025–2026. The UNHCR search blocks automated clients.

### Other files received from the team

`_fisiere_primite/2016-2024 data.zip` contains 2016, 2017, 2018, 2020, 2022 and 2024 in .xlsx format. We did not unzip or analyse it.

---

## DATA_USE — `DATA_USE/`

**`Strategii_nationale/` (national strategies)**
- SNI 2026–2030 (the national immigration strategy, Annex 1, original PDF);
- SNI 2021–2024: Government Decision (HG) 884/2021, the Strategy and the Action Plan, from legislatie.just.ro, converted to PDF.

**`Programul_National_AMIF/` (the AMIF national programme)**: **documents not obtained.** fed.mai.gov.ro returned 502 (at 22:32:16Z and 22:35:02Z). The error responses are saved as evidence.

**`UNHCR/`**
- RRP 2025–2026 Romania;
- SEIS Romania 2024 and 2025, final reports.
- Online only, not archived as files: the UNHCR Operational Data Portal page for Romania (https://data.unhcr.org/en/situations/ukraine/location/10782), the SEIS 2025 dashboard (Power BI) and the UNHCR Microdata Library list for Romania (https://microdata.unhcr.org/index.php/catalog/EURO/?page=1&country%5B%5D=179&ps=15&repo=EURO; 16 survey datasets, 2022–2024, all with licensed access, read on 8 December 2026). The microdata themselves were not requested.

**`AIDA/`**: the country reports and the reports on temporary protection, for 2022, 2023, 2024 and 2025.

**`Integrare_ANOFM_Educatie/` (integration: ANOFM and education)**
- ANOFM: employment of Ukrainian citizens at 31.10.2026;
- Ministry of Education: the state of pre-university education 2024–2025.

⚠️ In these two sources, Ukrainian citizenship does not automatically mean refugee status or temporary protection under the EGRISS definitions.

**`../Surse_complementare/` (complementary sources)**
- the EUAA Asylum Report 2026, full version and summary;
- the European Commission toolkit on statelessness in Romania;
- the AIDA statistics page;
- **58 documents** from the UNHCR Romania working groups: Inter-Sector (370), IM (363) and Protection (358). Their list is in `UNHCR_working_groups_documente_listate_accesat_2026-11-24.csv`.
- **Not obtained:**
  - IOM DTM (403);
  - the OECD chapter (Cloudflare);
  - the UNESCO page (no response);
  - the UNHCR dashboards 412 and 418, which are interactive and have no downloaded export.

**`../Surse_complementare/Lot3_evaluari_si_sondaje/` (batch 3: assessments and surveys)**
- UNHCR Participatory Assessment 2025;
- UNHCR & REACH MSNA 2022;
- UNICEF:
  - Shock-responsive Social Protection;
  - Social Cohesion 2023;
  - Inclusion, Learning and Resilience;
- FRA “Fleeing Ukraine”, in EN and RO, plus the adult questionnaire;
- **World Bank SEIS 2024**: the catalogue entry and the DDI/JSON metadata. The microdata themselves require accepting the terms on the portal, so they must be downloaded by hand.
- **Not obtained:**
  - UNHCR Prioritization Survey 2024 (403);
  - UNHCR Annual Overview 2024 (403);
  - the AMIF (FAMI) Monitoring Committee (502).

---

## Methodological frameworks

| Folder | Contents |
|---|---|
| `EGRISS/` | IRRS, full and summary; IRIS; IROSS |
| `Cadre_metodologice/ODIN/` | The methodology guides 2024/25 and 2020/21. The Romania profile was not exported, because the site is a JavaScript application; take it from the “Data” section of the ODIN site. |
| `Cadre_metodologice/WorldBank_SPI/` | Romania's SPI scores for 2016–2024 (World Bank API) and the methodology paper Dang et al. 2023 |
| `Cadre_metodologice/Statelessness_Index_RO/` | The Romania 2024 questionnaire and the country page |
| GSBPM | **Document not obtained:** UNECE has anti-bot protection. Note: in GSBPM v5.1, dissemination is **phase 7**, not 5.2. |

---

## To do by hand

1. **TEMPO**: export the tables from `http://statistici.insse.ro:8077/tempo-online/`. The list is in `INS_TEMPO/tabele_relevante_migratie.md`.
2. **UNHCR**: download the weekly reports for 2025–2026. One per month is enough.
3. **IGI**: try https://igi.mai.gov.ro/evaluari/ again. If it still fails, note the time.
4. **AMIF national programme**: try https://fed.mai.gov.ro/despre/pn-2021-2027/ and the v6.0 page again.
5. **GSBPM v5.1, OECD, IOM DTM, UNESCO**: download them from a browser.
6. **ODIN**: export the Romania profile (Data → Romania → XLSX).
7. **UNHCR**: open the two direct PDFs in a browser: the Prioritization Survey 2024 and the Annual Overview 2024. The links are in the inventory.
8. **World Bank SEIS 2024**: under “Get Microdata”, accept the terms and download the microdata, if the team uses them.
9. **AMIF (FAMI)**: try the Monitoring Committee page again.
