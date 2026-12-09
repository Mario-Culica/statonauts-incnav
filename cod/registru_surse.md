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
| 25.467 + 12 județe | ucraineni înregistrați la ANOFM 24.02.2022–31.10.2026 | raport ANOFM 2.11.2026 (PDF) | hartă, coș |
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

## Adăugate pe 26.11.2026 (sfatul profesoarei: surse noi)

| Cifră | Ce este | Sursa exactă | Unde e folosită |
|---|---|---|---|
| 21.358 / 19.256 | elevi cetățeni ucraineni înmatriculați / din care cu frecvență, 2024–2025, pe niveluri | MEC, Raport privind starea învățământului preuniversitar 2024–2025, p. 99, https://www.edu.ro/sites/default/files/_fi%C8%99iere/Minister/2025/div/Rapoarte_sistem/RAport_Stare_invatamant_preuniversitar_2024-2025.pdf | coș (educație = 1), C1–C4 |
| 7.247 / 6.897 | elevi ucraineni audienți / din care cu frecvență, 2024–2025 | același raport, p. 99 | coș (educație), asistent |
| 17.620 / 8.607 | elevi ucraineni audienți / înscriși, sfârșitul anului școlar 2022–2023 | MEC, Planul strategic instituțional 2024, https://www.edu.ro/sites/default/files/_fi%C8%99iere/Minister/2024/div/PSI_ME.pdf | context (serie anuală) |
| 11 | cetățeni ucraineni încadrați în muncă prin AJOFM Cluj, 2025 | AJOFM Cluj, Raport de activitate anual 2025, https://www.anofm.ro/cluj/wp-content/uploads/sites/15/2026/03/AJOFMCJ_Raport_activitate_anual_2025.pdf | exemplu de cifră județeană ocazională |
| — | CNAS: nicio statistică publicată despre asigurații cu protecție temporară (verificat 26.11.2026) | comunicatele și rapoartele CNAS | limite |
| 49 / 66 / 18 | indice de canal național / internațional / decalaj, după adăugarea educației (15–41 la sensibilitate) | Explorator, funcția analyse(); codare_echipa_RO_2026.csv | rezultat |

## Adăugate pe 26.11.2026 (a doua tranșă: lecții din webinarii, verificate la sursă)

| Cifră sau fapt | Ce este | Sursa exactă | Unde e folosită |
|---|---|---|---|
| obiectiv „transmiterea la EUROSTAT”; beneficiar extern EUROSTAT; difuzare națională „comunicat de presă” | fișa IGI „Statistici privind migrația și protecția internațională”, Reg. (CE) 862/2007, termene L+60 / T+60 / A+90 / A+180 | HG privind aprobarea Programului statistic național anual 2025, Monitorul Oficial nr. 982 bis/24.10.2025, p. 281, https://insse.ro/cms/files/legislatie/programe%20si%20strategii/2025/psna2025.pdf | metodologie #de-ce-decalaj, pitch (hook, recs), asistent |
| 0 lucrări despre azil sau protecție | calendarul comunicatelor de presă INS 2026 (singura temă apropiată: populația rezidentă și migrația internațională, ianuarie și august) și calendarul publicațiilor 2026 | http://insse.ro/cms/files/catalog/calendar-comunicate-presa-2026.pdf ; https://insse.ro/cms/files/catalog/Calendar-publicatii2026.pdf | metodologie, D7 (confirmă codarea existentă) |
| incluși, dar nenumărați | INS include beneficiarii ucraineni de protecție temporară în populația rezidentă (ghidul Eurostat, date IGI); numărul nu e publicat | INS, Precizări metodologice, populația rezidentă la 1.01.2025, https://insse.ro/cms/files/statistici/comunicate/com_anuale/populatie/Precizari_metodologice_poprezidenta_1ian2025.pdf ; comunicatul INS nr. 215/29.08.2025; INS_TEMPO/lista_completa_tabele_TEMPO.json | metodologie, pagina principală, asistent, recomandări |
| 0 din 8 (C5a), 0 din 8 (C5b) | statistici naționale publicate disponibile și în engleză sau ucraineană / în ucraineană | verificare pe 26.11.2026: data.gov.ro (seturile IGI, titluri și foi doar în română), igi.mai.gov.ro/statistici și /en (fără statistici în engleză), igi.mai.gov.ro/ucraina (informare RO/EN/UK, fără statistici), Tabel-1.18.xls recensământ (etichete în română), rapoartele ANOFM și MEC (în română) | metodologie #limba, pitch (lang), asistent |
| interfață EN și API | INS Tempo răspunde în engleză la `tempo-ins/context/?lang=en` | http://statistici.insse.ro:8077/tempo-ins/context/?lang=en | metodologie #limba |

Cifrele despre beneficiarii PT incluși în populația rezidentă, spuse la webinarul INS, **nu sunt folosite**: nu le-am găsit într-o publicare oficială.

## Adăugate pe 27.11.2026 (servicii sociale, raportul Guvernului; nu schimbă scorul)

| Cifră sau fapt | Ce este | Sursa exactă | Unde e folosită |
|---|---|---|---|
| 7 (+9) | copii ucraineni neînsoțiți pentru care DGASPC Sector 1 a fost numit reprezentant legal în procedura de protecție temporară, 2025 (pentru alți 9: demersuri fără permis de ședere eliberat) | DGASPC Sector 1, Raport de activitate 2025, p. 32, https://www.dgaspc-sectorul1.ro/wp-content/uploads/2026/04/Raport-Activitate-DGASPC-Sector-1-2025.pdf | metodologie #de-ce-decalaj, coș (minori, notă), asistent |
| 7 | minori ucraineni cărora le-a oferit servicii MPRRN Alexandra (DGASPC Sector 1), 2025 | același raport, p. 51 | context |
| raportări lunare, nepublicate | DGASPC Sector 1 raportează lunar copiii refugiați din Ucraina în protecție specială (către ministerul muncii) și ucrainenii cu certificat de handicap (către ANPDPD); asigură secretariatul grupului operativ pentru minorii neînsoțiți din Ucraina | același raport, p. 32–33 | metodologie (colectat, nepublicat), D4 dizabilitate (confirmă „nepublicat”) |
| fără cifre | DGASPC Satu Mare monitorizează familiile ucrainene cu copii (Negrești-Oaș, Certeze; platforma Primero) | DGASPC Satu Mare, Raport de activitate 2025, p. 28, https://www.dgaspcsm.ro/storage/rapoarte-de-activitate/raport-de-activitate-2025.pdf | context |
| — | AJPIS și ANPIS: nicio defalcare publicată pe cetățenie sau statut de protecție (rapoartele lunare ANPIS sunt pe județe, pentru toată populația) | verificare 27.11.2026 | limite |
| 42 de rapoarte, ultimul aprilie 2025 | seria guvernamentală de rapoarte despre refugiații ucraineni (2022–2025, RO și EN); după raportul pentru aprilie 2025, publicat în iunie 2025, nu mai apare niciunul | https://protectieucraina.gov.ro/1/analize-si-statistici/ | metodologie, D3 (regularitate), asistent |
| 252.407 | persoane care „au beneficiat de protecție temporară”, cumulat 24.02.2022–30.04.2025 (încă o definiție de tip cumulat) | Guvernul României, Raport privind integrarea refugiaților ucraineni în România, 24.02.2022–30.04.2025, p. 1, https://protectieucraina.gov.ro/1/wp-content/uploads/2025/06/SITUATIA-INTEGRARII-REFUGIATILOR-UCRAINENI-IN-ROMANIA_APRILIE-2025.pdf | metodologie, D6 (context) |
| 8,4 / 12,3 / 75,6 / 3,6% | structura pe vârste a beneficiarilor PT: 0–6, 7–18, 19–64, 65+ ani | același raport, p. 1 | context |
| 2.523 / 310 / 305 / 302 / 300 / 267 / 260 / 189 / 183 / 182 / 180 / 179 / 155 / 104 | contracte de muncă active ale cetățenilor ucraineni, cumulat 24.02.2022–30.04.2025: București, Constanța, Maramureș, Cluj, Timiș, Ilfov, Brașov, Suceava, Bihor, Galați, Iași, Arad, Sibiu, Bistrița-Năsăud | același raport, p. 2 | asistent (pe județe) |
| — | lăcașurile de cult: nicio statistică oficială; nu se folosesc ca sursă de date (religia e categorie sensibilă, principiul „do no harm”) | Secretariatul de Stat pentru Culte, verificare 27.11.2026 | limite |

## Adăugate pe 27.11.2026 (linkurile primite de la mentoră; canal internațional, nu schimbă scorul)

| Cifră sau fapt | Ce este | Sursa exactă | Unde e folosită |
|---|---|---|---|
| 41 de județe și București (București 52.468 … Mehedinți 37; Giurgiu 2.204, Bacău 658, Neamț 640) | permise de protecție temporară emise pe județe, din date IGI; ultima actualizare iunie 2024; arată unde s-au emis permisele, nu unde locuiesc oamenii; lista e virtualizată în tablou și trebuie derulată rând cu rând (corectat pe 27.11.2026: inițial am ratat Giurgiu, Bacău și Neamț) | UNHCR, tabloul Power BI „Overview of Temporary Protection Directive”, legat din https://data.unhcr.org/en/situations/ukraine/location/10782 (sursa declarată: IGI) | harta (stratul „Permise PT (UNHCR)”), panoul pe județ, asistent |
| 1.745 | permise de protecție temporară emise pentru copii neînsoțiți și separați, cumulat până la 8.11.2026 | același tablou UNHCR (date IGI) | metodologie, propuneri („Copiii în statistici”), coș (minori, notă), asistent, documente |
| 226.710 (223.744 + 2.966) | persoane cu protecție temporară la 30.09.2026: ucraineni și resortisanți ai altor țări | același tablou UNHCR; UNHCR Romania Weekly Update #223, 23.11.2026 | context (confirmă cifra folosită) |
| 248.817 | permise PT emise cumulat (inclusiv reemiteri și reînnoiri), până la 8.11.2026 | același tablou UNHCR | context (încă o cifră de tip cumulat, D6) |
| 10 organizații, 9 județe | organizații conduse de refugiați sau comunitare partenere UNHCR în 2026 (ACUM, Arabic Cultural Centre, Centrul de Vis, Dar Lulu, EDNAE, Help Ukraine, Phoneo, Roma Education Fund, Solidaritatea ROUA etc.) | UNHCR Romania, „Partnerships with refugee-led and community-based organizations”, noiembrie 2026, https://data.unhcr.org/en/documents/details/124993 | metodologie (participare), documente, PDF mentoră |
| — | tabloul SEIS 2025 (ancheta UNHCR, sept.–oct. 2025): fără date pe județele României (filtrul e pe regiunea de origine din Ucraina); tabloul spune că metodologia nu e inclusă | UNHCR, Power BI „Socio-Economic Insights Survey – Romania 2025” | sursă suplimentară (deja folosită ca SEIS 2025), exemplu de date fără metadate (D5) |

## Adăugate pe 27.11.2026 (ANOFM actualizat; contractele de muncă pe toate județele)

| Cifră sau fapt | Ce este | Sursa exactă | Unde e folosită |
|---|---|---|---|
| 25.467; Constanța 6.273, București 5.603, Ilfov 2.051, Brașov 1.730, Maramureș 1.663, Galați 1.111, Suceava 971, Iași 809, Cluj 763, Timiș 644, Sibiu 617, Vâlcea 601 | ucraineni înregistrați la ANOFM 24.02.2022–31.10.2026; 3.481 încadrați; raportul numește doar primele 12 județe (celelalte 30 sunt „nepublicat”, nu 0) | ANOFM, raport publicat 2.11.2026, https://www.anofm.ro/wp-content/uploads/2026/11/Situatia-incadrarii-cetatenilor-ucraineni_31-octombrie-2026.pdf (înlocuiește raportul din 1.09.2026) | hartă (strat ANOFM), panouri, asistent, deck |
| 6.112 pe 42 de unități (București 2.523 … Mehedinți 2) | contracte de muncă active ale cetățenilor ucraineni, cumulat 24.02.2022–30.04.2025; textul aceluiași raport dă 6.104 și alte valori pentru Maramureș (305 față de 306), Iași (180/181), Sibiu (155/159): inconsecvență internă de tip D6; folosim tabelul | Guvernul României, „Situația integrării refugiaților ucraineni în România”, aprilie 2025, Tabel 2, p. 2–3 (protectieucraina.gov.ro) | hartă (stratul „Contracte de muncă (Guvern)”), panouri, asistent |
| — | tabloul „2026 Romania RRP Inter Agency Results” (legat de UNHCR): persoane atinse de programe, pe județe; nu e statistică de populație și poate număra aceeași persoană de mai multe ori, deci nu l-am pus pe hartă | UNHCR, Power BI, din https://data.unhcr.org/en/situations/ukraine/location/10782 | doar context |

## Adăugate pe 28.11.2026 (a doua inspecție a linkurilor de la mentoră; canal internațional, nu schimbă scorul)

| Cifră sau fapt | Ce este | Sursa exactă | Unde e folosită |
|---|---|---|---|
| 226.855 (30.09.2026) și seria lunară iun. 2022–sep. 2026, 38 de luni (14 lipsă) | „Refugees from Ukraine recorded in Romania”, sursa declarată: Guvern, UNHCR | widgetul JSON de pe https://data.unhcr.org/en/situations/ukraine/location/10782 (API: data.unhcr.org/population/get/timeseries?widget_id=693494&geo_id=716&sv_id=54&population_group=5478); copie: `data/team4/analysis/audit/input/unhcr_portal_recorded_RO_accesat_2026-11-28.json` | audit A11, constatare de coerență |
| ruptură iulie 2024: 80.654 → 162.180 (+101%) | până în iunie 2024 seria diferă de stocul PT Eurostat cu până la −50% (mediana −28%) și scade în 11 luni; după iulie 2024 urmează stocul Eurostat (≤ 2,5%; din 2025 ≤ 0,8%). Pe pagina României nu apare o notă; nota explicativă generală e din iunie 2023 | calcul: `analysis/audit_v2.py` A11 → `audit/A11_portal_UNHCR_vs_Eurostat.csv` | metodologie, documente, prezentare (exemplu de schimbare de definiție nesemnalată pe canalul internațional) |
| 60,8% în forța de muncă; 84,2% ocupați dintre cei din forța de muncă | refugiați din Ucraina în România, vârstă activă (15–63 F, 15–65 B), anchetă pe gospodării, sept.–oct. 2025, ponderat | UNHCR, tabloul Power BI „SEIS 2025” (România), pagina Socio-Economic inclusion; tabloul spune că metodologia și limitele nu sunt incluse | context ocupare; exemplu D5 pe canalul internațional |
| 17% din gospodării cu cel puțin un membru cu dizabilitate de nivel 3; 8% din persoane | setul scurt Washington Group, aceeași anchetă | SEIS 2025, pagina Disability | propunerea 8 (dizabilitatea se măsoară deja într-o anchetă internațională); componenta D4 |
| 48% dintre copii (3–24 ani) frecventau educația în România în 2024–2025; 52% înscriși în 2025–2026; motivul principal al neînscrierii: școală ucraineană la distanță (64%), apoi limba (10%) | aceeași anchetă | SEIS 2025, pagina Education (filtrul de vârstă implicit 3–24; vârsta școlară în România 4–18) | „Copiii în statistici” (context, nu statistică oficială) |
| canalele preferate de informare: Telegram 67%, WhatsApp 31%, telefon 31%, Facebook 20%, site-uri oficiale 12% | aceeași anchetă, pagina AAP | SEIS 2025, pagina AAP/PSEA | propunerea de diseminare: rezumatele statistice să ajungă și pe canalele pe care refugiații le folosesc |
| 28K persoane atinse, țintă 144K, 43 de parteneri (RRP 2026, până în octombrie) | rezultate inter-agenții, pot conține dublă numărare (metoda: maximul pe sector în fiecare județ, apoi suma) | Power BI „2026 Romania RRP Inter Agency Results” | doar context, nu statistică de populație |
| 5 din 6 țări cu salturi > 20% într-o lună în aceeași serie „recorded” (PL −38% și CZ −34% în iun. 2023; HU +49% în apr. 2023; BG mai multe; RO +101% în iul. 2024; SK niciunul); din 2025, RO e cea mai apropiată de stocul PT Eurostat (≤ 0,8%), HU diferă cu până la 66% | seria UNHCR „Refugees from Ukraine recorded in <țară>” (grupa 5478) pentru BG, CZ, HU, PL, RO, SK; Moldova nu are serie | API data.unhcr.org/population/get/timeseries (widget-urile de pe paginile de țară); copie: `audit/input/unhcr_portal_recorded_6tari_accesat_2026-11-28.json`; calcul: `audit_v2.py` A12 → `audit/A12_portal_UNHCR_6_tari.csv` | metodologie, documente, audit (AUD-34): problema nu e doar românească |
| 183.516 la începutul simulării; 80.504 (44%) ar rămâne în scenariul „pace fragilă cu concesii” | proiecție UNHCR (model bazat pe agenți), nu predicție; presupune încheierea protecției temporare în UE în martie 2027 | UNHCR, „Transitioning from temporary protection” (1.05.2026), p. 4, https://data.unhcr.org/en/documents/details/122291 (SHA-256 în `audit/input/unhcr_rapoarte_regionale_extrase_2026-11-28.json`) | propuneri (planificarea tranziției), documente |
| România: 46% s-ar întoarce probabil dacă se termină războiul; încă 29% doar dacă se încheie și ocupația; 9% nehotărâți; 17% nu s-ar întoarce în niciun scenariu | ancheta regională de intenții, țări cu peste 100 de chestionare; ponderare după seria UNHCR „recorded” la sfârșitul lui 2025 | UNHCR, „Lives on hold #7” (13.07.2026), p. 21 (grafic) și p. 28 (ponderare), https://data.unhcr.org/en/documents/details/123284 | propuneri, documente, asistent |

## Added on 01.12.2026 (third check of the UNHCR pages and the IGI press releases; does not change the score)

Checked on 1 December 2026 in a browser; values read from the pages and dashboards as shown, nothing estimated. The UNHCR items are the international channel and are not scored.

| Figure or fact | What it is | Exact source | Where it is used |
|---|---|---|---|
| 1,369 (Jan–Sep 2026; 922 in the same period of 2025); 46.2% lodged with IGI, 52.7% with the Border Police, 1.1% elsewhere | asylum applications, all citizenships, cumulative from the start of the year | IGI press release, 28.10.2026, https://igi.mai.gov.ro/1-369-de-cereri-de-azil-depuse-in-primele-9-luni-ale-acestui-an/ | coding sheet, RO S1 full release (source text); not counted as monthly periods, so the score does not change |
| 935 (Jan–Aug 2026), of which 466 Ukrainian citizens; 223,808 temporary-protection beneficiaries “registered since the outbreak of the conflict” to 31.08.2026, of which 220,881 Ukrainian citizens (98.7%) | the same press release gives S1 year-to-date and a TP figure worded as cumulative but within 0.4% of the Eurostat stock (222,825, Aug 2026) | IGI press release, 14.09.2026, https://igi.mai.gov.ro/peste-220-000-de-cetateni-ucraineni-beneficiaza-de-protectie-temporara-in-romania/ | coding sheet, RO S1 full release (source text); TP figure kept as a coherence check only (concept not documented) |
| reuse “under the open government licence” | the INS website states that its content may be reused under the open government licence; the census website, which hosts table 1.18, states no licence | https://insse.ro/cms/ro/content/copyrightro-0 ; https://www.recensamantromania.ro/ | coding sheet, RO S6 licence: stays unknown (one of six unknown Romanian codes; bounds 42.1–55.4) |
| 50% women / 50% men; children 13% (male) and 12% (female), adults 35% and 32%, older persons 3% and 6% | age and sex breakdown of temporary-protection holders (read from the chart) | UNHCR Power BI “Overview of Temporary Protection Directive”, https://data.unhcr.org/en/dataviz/397 (data source: IGI) | D4 narrative: produced from IGI data, not published nationally |
| Russian Federation 486 women / 258 men; Türkiye 28 / 615; Republic of Moldova 194 / 212; Azerbaijan 66 / 116; Iraq 18 / 162 | top 5 non-Ukrainian nationalities among temporary-protection holders (read from the chart) | same dashboard | D4 narrative; citizenship ≠ status example |
| 13,694,925 crossings from Ukraine and Moldova (12,213,067 Ukrainians, 1,481,858 third-country nationals); 8,979,734 crossings to Ukraine; 24.02.2022–31.10.2026 | border movements, not persons present | UNHCR Power BI “Population Movement Trends”, https://data.unhcr.org/en/dataviz/399 (data source: General Inspectorate for Border Police; Department for Emergency Situations) | context only |
| since Schengen accession for air and sea travel, “the number of refugees present in the country can no longer be calculated” | the published reason for the July 2024 break in the “recorded” series; no date, not linked to the series | same dashboard | AUD-34 corrected (AUDIT_REPORT.md), methodology page |
| Romania 226,860 (30.09.2026), Bulgaria 86,970 (30.09.2026), Poland 982,820 (12.05.2026) | “Refugees from Ukraine recorded in countries featured in the RRP”, rounded to tens; Poland's date is older | UNHCR regional Power BI on https://data.unhcr.org/en/situations/ukraine | context (international channel); D6 keeps Eurostat as reference |
| not yet read (PDF, would need a download): UNHCR Romania updates of 30.11, 02.11 and 26.10.2026; Inter-Agency Romania Update, August 2026; 2025 SEIS regional report (9 countries); Regional RRP 2022–2026 paper | documents published on the Romania and Ukraine pages | https://data.unhcr.org/en/documents/details/125063 , /124724 , /124645 , /124660 , /124646 , /124663 | to check |

## Added on 08.12.2026 (UNHCR Microdata Library, link shared by the organisers; international channel, does not change the score)

| Figure or fact | What it is | Exact source | Where it is used |
|---|---|---|---|
| 16 datasets for Romania: 5 Romania only, 11 multi-country; survey years 2022–2024; all 16 marked “Licensed data files” | anonymised survey microdata on refugees from Ukraine in Romania, produced by UNHCR and partners; none is produced by a Romanian public body; the newest survey year is 2024 (SEIS 2025 is a dashboard and report, not yet microdata) | UNHCR Microdata Library, Europe collection, country filter Romania, read 08.12.2026: https://microdata.unhcr.org/index.php/catalog/EURO/?page=1&country%5B%5D=179&ps=15&repo=EURO | channel diagnostic (international door), context |
| Romania only: UNHCR_ROU_2022_05_09_protmon_v2.1 (Protection Profiling and Monitoring, May–Dec 2022); UNHCR_ROU_2022_MSNA_v2.1 (MSNA 2022, REACH and UNHCR); UNHCR_ROU_2023_MSNA (MSNA 2023); UNHCR_ROU_2024_SEIS (SEIS 2024: UNHCR, IOM, CSCM, CNRR); UNHCR_ROU_2024_LIS_v2.1 (Livelihoods Programme Monitoring Beneficiary Survey 2024) | the Romania-only studies, by catalogue ID | same catalogue | context |
| Multi-country, including Romania: UNHCR_EU_2024_MixedMovements_SEE; UNHCR_EU_2024_07_prot_monitoring; UNHCR_EU_2023_10_prot_monitoring; UNHCR_EU_2023_06_protmon_v2.1; UNHCR_EU_2022_ukr_intentions_round2_v2.1, round3_v2.1, round4_v2.1; UNHCR_EU_2024_SEIS; UNHCR_EUR_2022_BorderMonitoring_v2.1; UNHCR_EU_2022_PROT_MONITORING; UNHCR_EU_2023_MSNA | regional studies that include a Romania sample | same catalogue | context |
