# Registrul surselor – Statonauts, IncNav Data Dissemination

Verificat pe 24 noiembrie 2026. Nicio valoare nu e simulată sau estimată.
Regulă: „nepublicat” = sursa nu publică nimic; 0 = sursa a publicat zero.

## Cifre

| Cifră | Ce este | Sursa exactă | Unde e folosită |
|---|---|---|---|
| 226.710 | beneficiari de protecție temporară în RO, 30.09.2026 | Eurostat `migr_asytpsm` geo=RO citizen=TOTAL sex=T age=TOTAL time=2026-09 | D1–D4 internațional, hartă, deck |
| 112.395 / 55.435 | femei / minori, aceeași populație | Eurostat `migr_asytpsm` 2026-09 | D4 |
| 527 / 303 / 201 | cereri de azil IGI aug/sep/oct 2026 | data.gov.ro, seturile IGI „LUNA … 2026”, foaia CA | coerență, poartă |
| 525 / 435 / 360 | cereri de azil Eurostat aug/sep/oct 2026 | Eurostat `migr_asyappctzm` applicant=TOTAL | coerență |
| 4.460 / 5.720 | protecție temporară acordată sep 2026: permise IGI / decizii Eurostat | IGI foaia PT / Eurostat `migr_asytpfm` | coerență |
| 1.200 / 2.465 | cereri de azil 2025 / 2024 (IGI) | https://igi.mai.gov.ro/1-200-de-cereri-de-azil-depuse-in-anul-2025/ (preluat de EUAA DIP) | coerență |
| 1.190 / 2.400 | cereri de azil 2025 / 2024 (Eurostat) | Eurostat `migr_asyappctza` applicant=TOTAL | coerență |
| 8.630 | permise PT emise/reemise, T1 2026 | comunicat IGI 16.04.2026 (link în document) | dovadă că stocul național nu e publicat |
| 257 / 293 | apatrizi 2025: UNHCR / Eurostat | UNHCR Population API coa=ROM / Eurostat `migr_pop1ctz` citizen=STLS | coerență |
| 199.538 | persoane cu PT, final dec 2025 (UNHCR) | https://data.unhcr.org/en/documents/details/124673 | coerență |
| 201.890 | beneficiari PT 31.12.2025 | Eurostat `migr_asytpsm` 2025-12 | coerență |
| 2.248 + 2.346 | permise valabile statut refugiat + protecție subsidiară, 2025 | Eurostat `migr_resvalid` reason=RFG, SPROT, duration=TOTAL | coș, internațional |
| 5 din 38 | celule nenule sub 5 persoane | seturile IGI aug–oct 2026, foile PT și CA | poartă |
| 144 | seturi IGI pe data.gov.ro | API CKAN `package_search?fq=organization:inspectoratul-general-pentru-imigrari` | D3 |
| 92 / 30 / 9 / 15 zile | întârziere mediană IGI 2014–2021 / 2023 / 2025 / 2026 | `metadata_created` vs. sfârșitul perioadei din titlu (`igi_publicari_datagov.csv`) | D3 |
| 1.939 | matrice INS Tempo, niciuna despre refugiați/azil/apatrizi | `/tempo-ins/matrix/matrices?lang=ro` | coș național |
| 6 centre, 1.100 locuri | centre IGI și capacitate 2024 | INS Tempo TCF0311 (pivot); localități din AIDA RO 2025 | hartă |
| 25.347 + 12 județe | ucraineni înregistrați la ANOFM 24.02.2022–31.08.2026 | raport ANOFM 1.09.2026 (PDF) | hartă, coș |
| top 5 județe elevi | București, Constanța, Timiș, Sibiu, Brașov | Edupedu 26.11.2023, citând ministerul (presă) | hartă, marcat ca presă |
| 31 de țări | strat internațional 2022–2026 | 10 tabele Eurostat + UNHCR API, `colecteaza_ue.ps1` | replicare |
| granițe, coordonate | județe, reședințe | Eurostat GISCO NUTS3 2021; Wikidata P625 | hartă |
| 201.890 | protecție temporară la 31.12.2025, descrisă de IGI drept permise „emise/reemise de la începutul conflictului” | Analiza IGI pentru anul 2025, https://igi.mai.gov.ro/wp-content/uploads/2026/05/ANALIZA-IGI-PENTRU-ANUL-2025-SITE.pdf | coș (stoc PT, nota 1), coerență |
| 223.808 | beneficiari PT „înregistrați de la izbucnirea conflictului”, până la 31.08.2026 | comunicat IGI, https://igi.mai.gov.ro/peste-220-000-de-cetateni-ucraineni-beneficiaza-de-protectie-temporara-in-romania/ | coerență (față de Eurostat aug 2026: 222.825) |
| 1–6 / lună | foaia CA IGI, ian. 2025–iun. 2026 (doar ucraineni) | seturile IGI lunare pe data.gov.ro; comparat cu Eurostat `migr_asyappctzm` citizen=UA (0–5) și TOTAL (50–150) | coș (cereri, nota 2), coerență |
| 305 / 200 | cereri de azil ale ucrainenilor, sep / oct 2026 | Eurostat `migr_asyappctzm` citizen=UA | coerență |
| 61, pe județe | apatrizi autodeclarați, 1.12.2021; „*” = confidențial | INS, Recensământul 2021, tabelul 1.18, https://www.recensamantromania.ro/wp-content/uploads/2023/05/Tabel-1.18.xls | coș (apatrizi, nota 2), hartă |
| 297 / 316 | apatrizi: Eurostat 1.1.2022 (date INS) / UNHCR 2021 | Eurostat `migr_pop1ctz` citizen=STLS; UNHCR Population API | coerență |
| 29,3 / 13,0 / 12,7 / 8,2% | cereri de permis PT pe structura IGI (București, Constanța, Suceava, Maramureș), cumulat 2022–2025 | Analiza IGI 2025 | hartă |
| Șomcuta Mare | localitatea centrului regional din Maramureș | Analiza IGI 2025, secțiunea III.2.2; coordonate Wikidata Q275895 | hartă |
| 1.932 / 724 (242 + 482) | cereri de azil soluționate în 2024 / decizii pozitive (statut de refugiat + protecție subsidiară) | Evaluarea IGI pentru 2024, https://igi.mai.gov.ro/wp-content/uploads/2025/04/Evaluare.pdf | coș (decizii = 1), coerență |
| 745 | decizii pozitive de primă instanță, 2024 | Eurostat `migr_asydcfsta` decision=TOTAL_POS, geo=RO, time=2024 | coerență (față de IGI: 724) |
| 162.147 / 179.735 | beneficiari PT 2024: IGI / Eurostat (diferență 9,8%) | Evaluarea IGI pentru 2024 (link mai sus); Eurostat `migr_asytpsm` 2024-12 | coerență (definiția IGI se schimbă între rapoarte) |
| 482 / 0 din primele 50 | rezultate data.gov.ro pentru „refugiați” / seturi IGI printre ele | API CKAN `package_search?q=refugiați&rows=50`, 24.11.2026 | găsibilitate (FAIR F) |
| 1 (fără legătură) | rezultate data.gov.ro pentru „apatrizi” | API CKAN `package_search?q=apatrizi`, 24.11.2026 | găsibilitate |
| ρ = 0,45 (0,39 fără Islanda) | corelație Spearman scor internațional vs. pilonul 2 SPI, 31 de țări; scorurile variază doar 61–69, deci testul nu e informativ | World Bank Statistical Performance Indicators; `strat_international.csv` | limitări |
| SEIS | sondajul UNHCR SEIS pentru RO: păstrat ca dovadă suplimentară, exclus din scor ca să fie toate țările punctate la fel | UNHCR | metodă |

## Documentele organizatorilor

| Document | Ce am preluat | Pentru ce |
|---|---|---|
| Task Outline | cele 3 întrebări ale dimensiunii, livrabile, criterii | structura D1–D4 |
| Background paper | cei 2 indicatori ilustrativi Data Dissemination | D1, D2 |
| Scoring sheet | ponderi 25/35/20/20, bonus +5 | priorități, bonus |
| Fișa ODD 17.18.1 (ODIN) | regula majorității (7/12 luni, 3/4 trimestre); primul nivel administrativ; un element nu poate depăși acoperirea | D3, D4, plafonul din scor |
| Fișa ODD 17.18.2 | lege conformă cu cele 10 Principii; echivalență cu Codul de practici european | bonus Governance |
| Fișa ODD 17.18.3 | plan statistic finanțat și în implementare (PARIS21) | bonus Financing |
| Fișa ODD 8.8.2 | dezagregare după sex și statut de migrant | bonus Data Use / Production |
