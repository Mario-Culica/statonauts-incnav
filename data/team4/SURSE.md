# UNHCR Datathon 2026 — echipa 4: inventarul surselor

Data accesării este **24.11.2026** (ora României). Momentele erorilor sunt notate în UTC.

**Inventarul complet de dovezi, cu câte un rând pe produs, se află în [`_evidenta/inventar_dovezi.csv`](_evidenta/inventar_dovezi.csv) (320 rânduri).** Îl poți regenera cu `python3 _evidenta/build_inventar.py`.

Câmpuri: issue_number, issue_year, issue_year_source, publication_date, publication_date_source, upload_date, upload_date_source, file_creation_date, access_date, original_format, original_html_saved, converted_pdf, conversion_method, http_status, access_error_timestamp, machine_readable_data, statistical_content_relevant, evidence_status.

Reguli de completare:
- Anul ediției se ia **numai din textul documentului**, niciodată din calea URL.
- Dacă o dată nu poate fi verificată, câmpul primește `UNKNOWN`.
- Pentru comunicate, **HTML-ul original este dovada principală**. PDF-ul generat e doar o copie de lucru.

---

## DISSEMINATION

### Eurostat — `eurostat_RO/`

| Fișier | Set de date | Perioadă (RO) |
|---|---|---|
| `migr_asyappctzm_RO_linear.csv` | Solicitanți de azil, lunar | 2022-01 → 2026-10 |
| `migr_asytpsm_RO_linear.csv` | Beneficiari ai protecției temporare, lunar | 2022-03 → 2026-09 |
| `migr_asypenctzm_RO_linear.csv` | Cereri în curs de soluționare, lunar | 2022-01 → 2026-09 |
| `migr_asydcfstq_RO_linear.csv` | Decizii în primă instanță, trimestrial | 2022-T1 → 2026-T3 |

Toate sunt în format SDMX-CSV, obținut prin API-ul SDMX 2.1, cu toate dimensiunile și cu coloanele `OBS_FLAG`/`CONF_STATUS`.

Metadatele sunt în `metadata/`:
- SIMS România (azil) și tabelele de calitate pentru RO;
- ESMS pentru azil și pentru protecția temporară, cu anexe;
- note de subsol.

În `API_doc/` este documentația API.

### IGI — `IGI/`

**`1_Buletin_Migratia_si_Azilul/` (edițiile 64–78)**

Anul ediției este cel scris pe copertă:

| Nr. | Anul ediției | Încărcat (calea URL) | Creat (metadate PDF) |
|---|---|---|---|
| 64 | 2021 | 2021-11 | 2021-11-08 |
| 65 | **2021** | 2022-02 | 2021-12-22 |
| 66 | 2022 | 2022-08 | 2022-08-31 |
| 67, 68, 69 | 2023 | 2023-04, 2023-06, 2023-09 | 2023-03-07, 2023-06-12, 2023-09-18 |
| 70, 71, 72 | **2024** | **2025-04** (toate) | 2024-07-03, 2024-11-25, 2024-12-23 |
| 73, 74, 75, 76 | 2025 | 2025-05, 2025-08, 2025-12, 2026-01 | 2025-05-19, 2025-08-19, 2025-12-08, 2026-01-14 |
| 77, 78 | 2026 | 2026-05, 2026-10 | 2026-05-22, 2026-09-24 |

- Edițiile din 2024 **au fost realizate**, dar au fost încărcate pe site abia în aprilie 2025. Pentru anul 2022 există o singură ediție (nr. 66).
- Pe pagina arhivei nu apare data publicării, deci `publication_date = UNKNOWN`.
- Buletinele conțin articole despre azil. Analiza automată nu a găsit tabele statistice, așa că relevanța statistică este marcată `TO_VERIFY`. Nu am verificat frecvența oficială declarată a buletinului.

**`2_Analize_anuale/`**
- Analizele activității pentru 2022, 2023, **2024** (`Evaluare.pdf`) și 2025. Datele de încărcare provin din API-ul media al site-ului IGI.
- Arhiva evaluărilor (`/evaluari/`) a returnat **502**: `pagina_evaluari_EROARE_502.html`, la 2026-11-23T22:35:03Z.

**`3_Comunicate/`**: 5 comunicate. Data publicării e cea afișată pe pagină, iar HTML-ul original e în `html_original/`.

**`4_Statistici_arhiva/`**: pagina „Statistici” conține doar 3 PDF-uri din 2010–2011.

**`5_data_gov_ro_XLSX/` — corecție importantă: IGI publică date structurate, dar pe data.gov.ro, nu pe site-ul propriu**
- Sunt 144 de seturi de date, toate XLSX. Printre ele există o serie lunară, „LUNA … – PROTECȚIE TEMPORARĂ ȘI SOLICITĂRI AZIL”, care ajunge până în octombrie 2026.
- Pagina IGI „Statistici” nu trimite către aceste seturi.
- Setul pentru decembrie 2025 are o resursă goală, fără URL, pe lângă fișierul valid. E un defect minor de catalog: datele există.
- Jurnalul descărcărilor, cu status HTTP și timestamp, este `_jurnal_descarcare.csv`.

**Erori 502 pe IGI**

| Moment (UTC) | Ce s-a întâmplat |
|---|---|
| 2026-11-23T22:18–22:20 | Descărcările prin curl au reușit (200). |
| ~22:20 | Browserul automat a primit 502. |
| 22:31:49 | Toate PDF-urile IGI au răspuns 502 la re-verificare. |

Concluzia corectă este o problemă de acces tehnic **observată**, nu o indisponibilitate permanentă.

### INS TEMPO — `INS_TEMPO/`

- Am salvat metadatele pentru 11 tabele relevante.
- **Valorile nu au fost obținute automat.** Adresa `https://statistici.insse.ro/tempo-online/` nu funcționează, dar **interfața merge la `http://statistici.insse.ro:8077/tempo-online/`**. Pașii de export sunt în `tabele_relevante_migratie.md`.

### UNHCR — `UNHCR/`

- **`rapoarte/`**: Situation Updates din 9, 16 și 23 noiembrie 2026, Funding Update din octombrie 2026 și RRP 2025–2026, capitolul România.
- **`rapoarte_primite_de_la_echipa/`**: GBV SWG Action Plan, Donor Meet-up din 28.11.2025 și RLO/CBO Factsheet din noiembrie 2026.
- **`Refugee_Data_Finder/`**: refugiați, solicitanți de azil și apatrizi, plus cereri și decizii, pentru 2016–2026 și pe țări de origine. Valorile pentru 2026 sunt probabil intermediare.
- **`date/`**: date din widgetul pentru situația Ucraina. Pentru România, valoarea înseamnă **treceri ale frontierei**, nu refugiați.
- **Nu am obținut** arhiva rapoartelor săptămânale 2025–2026: căutarea UNHCR blochează clienții automați.

### Alte fișiere primite de la echipă

`_fisiere_primite/2016-2024 data.zip` conține 2016, 2017, 2018, 2020, 2022 și 2024 în format .xlsx. Nu l-am dezarhivat și nici nu l-am analizat.

---

## DATA_USE — `DATA_USE/`

**`Strategii_nationale/`**
- SNI 2026–2030 (Anexa 1, PDF original);
- SNI 2021–2024: HG 884/2021, Strategia și Planul de acțiune, de pe legislatie.just.ro, convertite în PDF.

**`Programul_National_AMIF/`**: **nu am obținut documentele.** fed.mai.gov.ro a returnat 502 (la 22:32:16Z și 22:35:02Z), iar răspunsurile de eroare sunt salvate ca dovadă.

**`UNHCR/`**
- RRP 2025–2026 România;
- SEIS România 2024 și 2025, rapoarte finale.

**`AIDA/`**: rapoartele de țară și cele despre protecția temporară, pentru 2022, 2023, 2024 și 2025.

**`Integrare_ANOFM_Educatie/`**
- ANOFM: încadrarea în muncă a cetățenilor ucraineni la 31.10.2026;
- Ministerul Educației: Starea învățământului preuniversitar 2024–2025.

⚠️ În aceste două surse, cetățenia ucraineană nu înseamnă automat statut de refugiat sau protecție temporară după definițiile EGRISS.

**`../Surse_complementare/`**
- EUAA Asylum Report 2026, varianta completă și rezumatul;
- toolkit-ul CE pentru apatridie în România;
- pagina AIDA cu statistici;
- **58 de documente** din grupurile de lucru UNHCR România: Inter-Sector (370), IM (363) și Protection (358). Lista lor e în `UNHCR_working_groups_documente_listate_accesat_2026-11-24.csv`.
- **Nu am obținut:**
  - IOM DTM (403);
  - capitolul OECD (Cloudflare);
  - pagina UNESCO (fără răspuns);
  - dashboardurile UNHCR 412 și 418, care sunt interactive și nu au export descărcat.

**`../Surse_complementare/Lot3_evaluari_si_sondaje/`**
- UNHCR Participatory Assessment 2025;
- UNHCR & REACH MSNA 2022;
- UNICEF:
  - Shock-responsive Social Protection;
  - Social Cohesion 2023;
  - Inclusion, Learning and Resilience;
- FRA „Fleeing Ukraine”, în EN și RO, plus chestionarul pentru adulți;
- **World Bank SEIS 2024**: fișa din catalog și metadatele DDI/JSON. Microdatele propriu-zise cer acceptarea termenilor pe portal, deci trebuie descărcate manual.
- **Nu am obținut:**
  - UNHCR Prioritization Survey 2024 (403);
  - UNHCR Annual Overview 2024 (403);
  - Comitetul de Monitorizare FAMI (502).

---

## Cadre metodologice

| Folder | Conținut |
|---|---|
| `EGRISS/` | IRRS complet și rezumat, IRIS, IROSS |
| `Cadre_metodologice/ODIN/` | Ghidurile de metodologie 2024/25 și 2020/21. Profilul României nu a fost exportat, pentru că site-ul e o aplicație JavaScript; de luat din secțiunea „Data” a site-ului ODIN. |
| `Cadre_metodologice/WorldBank_SPI/` | Scorurile SPI ale României pentru 2016–2024 (API Banca Mondială) și articolul metodologic Dang et al. 2023 |
| `Cadre_metodologice/Statelessness_Index_RO/` | Chestionarul pentru România 2024 și pagina de țară |
| GSBPM | **Nu am obținut documentul:** UNECE are protecție anti-bot. Notă: în GSBPM v5.1 diseminarea este **faza 7**, nu 5.2. |

---

## De făcut manual

1. **TEMPO**: exportă tabelele de la `http://statistici.insse.ro:8077/tempo-online/`. Lista e în `INS_TEMPO/tabele_relevante_migratie.md`.
2. **UNHCR**: descarcă rapoartele săptămânale 2025–2026. Ajunge câte unul pe lună.
3. **IGI**: încearcă din nou https://igi.mai.gov.ro/evaluari/. Dacă tot dă eroare, notează ora.
4. **Programul Național AMIF**: încearcă din nou https://fed.mai.gov.ro/despre/pn-2021-2027/ și pagina v6.0.
5. **GSBPM v5.1, OECD, IOM DTM, UNESCO**: descarcă-le din browser.
6. **ODIN**: exportă profilul României (Data → Romania → XLSX).
7. **UNHCR**: deschide în browser cele două PDF-uri directe, Prioritization Survey 2024 și Annual Overview 2024. Linkurile sunt în inventar.
8. **World Bank SEIS 2024**: din „Get Microdata”, acceptă termenii și descarcă microdatele, dacă echipa le folosește.
9. **FAMI**: încearcă din nou pagina Comitetului de Monitorizare.
