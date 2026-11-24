# Statonauts – IncNav Data Dissemination

Nov 24, 2026 · Echipa Statonauts

## 1. Fișa dimensiunii

România obține 43/100 pe canalul național (scăzut) și 66/100 pe canalul internațional (ridicat), deci un decalaj de canal de 24 de puncte, pentru anul de referință 2026. Instrumentul interactiv: [Poate cineva să afle?](https://claude.ai/artifact/4n4a6T5oXF1A7tmbN3R58z).

| Câmp | Conținut |
| --- | --- |
| Indicatori | D1 Disponibilitate publică; D2 Format prelucrabil și metadate; D3 Actualitate și frecvență; D4 Dezagregare; plus o poartă de protecție (do no harm) |
| Întrebările la care răspund | Pot utilizatorii găsi statisticile într-un format accesibil și deschis (D1, D2)? Cât de des sunt actualizate (D3)? Cât de detaliat pot fi dezagregate (D4)? Sunt publicate fără risc de identificare (poarta)? |
| Ce măsoară | Diseminarea publică a 13 statistici de bază despre beneficiarii de protecție internațională, solicitanții de azil, beneficiarii de protecție temporară, apatrizi și integrarea lor. Separat pentru canalul național (instituțiile țării) și cel internațional (Eurostat, UNHCR). Nu măsoară dacă datele sunt colectate (Data Production) sau folosite (Data Use). |
| Ancoră și plus | D1 și D2 sunt cei doi indicatori ilustrativi din Background paper-ul IncNav. Coșul acoperă populațiile din recomandările EGRISS (IRRS, IROSS). Din ODIN (fișa ODD 17.18.1) preluăm regula majorității pentru seriile lunare, geografia la primul nivel administrativ și regula că un element nu poate depăși acoperirea. Plusul: decalajul de canal, poarta de protecție și coșul specific acestor populații. |
| Surse | Eurostat API (10 tabele), UNHCR Population API, data.gov.ro (CKAN), INS Tempo, comunicatele IGI, ANOFM. Presa nu contează ca sursă oficială. Registrul complet e în secțiunea 6. |
| Scorare | Fiecare indicator 0–100. Foarte scăzut sub 25, scăzut 25–49, ridicat 50–74, foarte ridicat de la 75. Scorul total e media celor patru, cu D2 și D3 plafonate la D1. Dacă poarta nu trece, scorul e plafonat la 74. |
| Calcul | D1 = statistici publicate oficial / 13. D2 = media pe statisticile disponibile a (½ prelucrabil + ½ metadate/4). D3 = media a (frecvență × acoperire + întârziere)/6. D4 = celule publicate / 19 (4 populații × 5 dimensiuni, fără cetățenie la apatrizi). |
| Limitări | Codarea națională depinde de codor. Eurostat revizuiește cifrele lunare. Canalul internațional nu acoperă integrarea. Poarta vede doar tabelele publicate, nu combinarea lor. |
| Rezultat România | Național 43 (scăzut), internațional 66 (ridicat), anul 2026. Încredere medie: fiecare notă are sursă verificată, dar codarea nu e încă recodată independent. La sensibilitate: național 25–44, internațional 65–67, decalaj 23–41 de puncte. |

| Indicator | Pragul pentru foarte ridicat | România, național | România, internațional |
| --- | --- | --- | --- |
| D1 Disponibilitate | cel puțin 10 din 13 statistici | 46 (6 din 13) | 69 (9 din 13) |
| D2 Format și metadate | aproape toate prelucrabile, cu metadate complete | 54 (3 din 6 prelucrabile); în scor 46 | 100; în scor 69 |
| D3 Actualitate | lunar sau trimestrial, publicat în cel mult o lună | 58; în scor 46 | 69 |
| D4 Dezagregare | cel puțin 15 din 19 celule | 32 (6 din 19) | 58 (11 din 19) |
| Poarta de protecție | fără celule sub 5 persoane neprotejate | nu trece (5 celule din 38 în fișierele IGI) | trece (rotunjire la 5) |

## 2. Raționament metodologic

Porniți de la indicatorii propuși de UNHCR și îi facem măsurabili, comparați între țări și ani, adăugând trei elemente pe care cadrele existente nu le au pentru aceste populații.

**De ce acești indicatori.** D1 și D2 sunt formulați în Background paper ca indicatori ilustrativi pentru Data Dissemination. D3 și D4 răspund la celelalte două întrebări ale dimensiunii din Task Outline: cât de des se actualizează statisticile și cât de detaliat pot fi dezagregate. Fiecare are numărător și numitor explicite.

**Numitorul comun.** Un coș fix de 13 statistici de bază, construit pe IRRS și IROSS, evită ca o țară să fie evaluată doar pe ce a ales să publice. Același coș se aplică oricărei țări.

**Ce adăugăm față de cadrele existente.**

| Cadru | Ce preluăm | Ce adăugăm pentru populațiile strămutate |
| --- | --- | --- |
| ODIN (fișa ODD 17.18.1) | acoperire plus deschidere; un an contează doar cu majoritatea lunilor (7 din 12) sau trimestrelor (3 din 4); geografia la primul nivel administrativ; un element nu poate avea scor mai mare decât acoperirea | ODIN nu are o categorie pentru refugiați, azil sau apatrizi și evaluează doar site-ul institutului de statistică |
| SPI, pilonul 2 (servicii de date) | accesibilitate, actualitate, metadate | separarea canalului național de cel european |
| GSBPM, faza 7 (Disseminate) | publicare, metadate | poarta de protecție pentru celule mici |
| EGRISS (IRRS, IROSS) | populațiile și definițiile lor | coșul de 13 statistici devine numitorul D1–D4 |
| Ținta ODD 17.18 | dezagregare după statut migratoriu, vârstă, sex, dizabilitate, localizare geografică | matricea D4 cu 19 celule |

**Legătura cu EGRISS.** Fiecare statistică din coș corespunde unei statistici de stoc sau flux din cadrul statistic EGRISS. Recomandările despre diseminare sunt cele din care derivă indicatorii: IROSS §338 cere publicarea online, cu metadate detaliate, la intervale regulate (D1–D3). §339 cere ca datele să fie trimise la UNHCR și la actorii internaționali când nu există o platformă națională, deci canalul internațional e soluția de rezervă, nu cea principală. Rezumatul IRRS (2024, p. 3) cere dezagregare pe sex și vârstă (D4), iar la p. 6 o diseminare „transparentă și responsabilă, la timp și accesibilă”, cu protecția confidențialității (poarta).

| Statistică din coș | Referință EGRISS |
| --- | --- |
| Stocul de persoane cu protecție | IRRS: persoane cu statut de protecție determinat (refugiați, protecție complementară sau subsidiară), stoc |
| Decizii de azil | IRRS: intrarea în statutul de protecție determinat, flux |
| Dobândirea cetățeniei | IRRS: refugiați naturalizați (persoane cu fond de refugiat), flux; IROSS §119.vi |
| Cereri de azil noi | IRRS: solicitanți de azil, flux |
| Cereri în așteptare | IRRS: solicitanți de azil, stoc |
| Minori neînsoțiți | IRRS: solicitanți de azil dezagregați pe vârstă |
| Stoc de protecție temporară | IRRS: persoane admise pentru protecție temporară, stoc |
| Protecție temporară acordată | IRRS: persoane admise pentru protecție temporară, flux |
| Stocul de apatrizi | IROSS §115: stocul de apatrizi, pe sex și vârstă |
| Apatrizi solicitanți de azil | IROSS §115, nota 71: statutul de strămutare ca variabilă de dezagregare |
| Ocupare, educație, protecție socială | IRRS p. 3: nevoi de bază, condiții de viață și integrare; IROSS, secțiunea C |

**Ce nu intră în coș.** Persoanele strămutate intern (recomandările IRIS) nu se aplică României: UNHCR raportează 0 IDP pentru România în fiecare an din 2018 până în 2025. Persoanele întoarse după ce au cerut protecție în străinătate, copiii născuți din părinți refugiați și membrii de familie reîntregiți fac parte din cadrul IRRS, dar nu au statistici publicate nici la Eurostat. Rămân pentru o versiune ulterioară.

**Trei inovații de metodă.**

1. Decalajul de canal. Pentru aceste populații, o mare parte din date ajunge public doar prin Eurostat. Măsurăm separat ce vede un utilizator local pe portalurile naționale și ce vede un analist la Eurostat. Diferența e constatarea principală și e direct acționabilă: instituțiile au deja datele, dar nu le publică acasă.
2. Protecția ca poartă, nu ca punctaj. Mai multe date nu compensează un risc de identificare. De aceea o țară cu celule mici neprotejate nu poate primi „foarte ridicat”.
3. Codare asistată de un agent AI, verificată manual. Agentul caută și propune nota cu link, iar omul decide. Asta face practică o recodare anuală în multe țări.

**Alternative cântărite și respinse.**

- Numărarea tabelelor publicate: e simplă, dar răsplătește cantitatea, nu acoperirea statisticilor de bază.
- Scorul ODIN aplicat direct: e comparabil, dar nu are definiții EGRISS și nici verificarea celulelor mici.
- Un sondaj printre utilizatori: e foarte valid, dar nu se poate reproduce și nu se poate face în timpul datathonului.
- Media simplă a celor patru indicatori, fără plafon: am respins-o, pentru că o țară care publică puține statistici, dar bine, ar urca. Cu plafonul ODIN, România are 43 în loc de 47.
- Ponderi diferite între indicatori: le-am testat în analiza de sensibilitate. Decalajul de canal rămâne între 23 și 41 de puncte în toate scenariile, așa că am păstrat ponderile egale.

## 3. Pilotul România

Indicatorul e fezabil cu date publice: toate cele 13 statistici au putut fi codate pentru România, iar canalul internațional se calculează automat. Rezultatul arată că România trimite datele la Eurostat, dar le publică fragmentat acasă.

**Ce publică România, pe statistici** (notă 0–3, extragere din 24 noiembrie 2026):

| Statistică | Național | Dovadă națională | Internațional |
| --- | --- | --- | --- |
| Stocul de persoane cu protecție | nepublicat | [AIDA 2025](https://asylumineurope.org/wp-content/uploads/2026/06/AIDA-RO_2025-Update.pdf): statisticile detaliate nu apar în rapoartele IGI | 2 (migr\_resvalid: permise valabile, nu persoane) |
| Decizii de azil | 1 | nici comunicatul anual, nici [Analiza IGI 2025](https://igi.mai.gov.ro/wp-content/uploads/2026/05/ANALIZA-IGI-PENTRU-ANUL-2025-SITE.pdf) nu le dau, dar Evaluarea IGI pentru 2024 (PDF) are 724 de decizii pozitive (242 refugiat, 482 subsidiară) | 3 (migr\_asydcfstq) |
| Dobândirea cetățeniei | nepublicat | ANC are doar seturi 2010–2015 | 2 (migr\_acq, după cetățenie) |
| Cereri de azil noi | 2 | XLSX lunar IGI pe [data.gov.ro](https://data.gov.ro/organization/inspectoratul-general-pentru-imigrari), dar în cele mai multe luni doar cetățenii ucraineni, fără să scrie; totalul anual doar în comunicate | 3 (migr\_asyappctzm) |
| Cereri în așteptare | nepublicat | negăsit | 3 (migr\_asypenctzm) |
| Minori neînsoțiți | nepublicat | negăsit | 3 (migr\_asyunaa) |
| Stoc de protecție temporară | 1 | [Analiza IGI 2025](https://igi.mai.gov.ro/wp-content/uploads/2026/05/ANALIZA-IGI-PENTRU-ANUL-2025-SITE.pdf) (PDF): 201.890, descris drept cumulat; [comunicat 14.09.2026](https://igi.mai.gov.ro/peste-220-000-de-cetateni-ucraineni-beneficiaza-de-protectie-temporara-in-romania/): 223.808 | 3 (migr\_asytpsm) |
| Protecție temporară acordată | 3 | XLSX lunar IGI (foaia PT) | 3 (migr\_asytpfm) |
| Stocul de apatrizi | 2 | [INS, Recensământul 2021, tabelul 1.18](https://www.recensamantromania.ro/wp-content/uploads/2023/05/Tabel-1.18.xls): 61 autodeclarați, pe sexe și județe | 3 (migr\_pop1ctz) |
| Apatrizi solicitanți de azil | nepublicat | fișierele IGI nu au cetățenia | 3 (migr\_asyappctzm) |
| Ocupare | 1 | raport lunar [ANOFM](https://www.anofm.ro/wp-content/uploads/2026/09/Situatia-incadrarii-cetatenilor-ucraineni_31-august-2026.pdf), PDF | nepublicat în Eurostat; sursă suplimentară, nenotată ([UNHCR SEIS 2025](https://data.unhcr.org/en/documents/details/124673), PDF) |
| Educație | nepublicat | ultima cifră (26.11.2023) doar în presă, citând ministerul | nepublicat |
| Protecție socială și sănătate | nepublicat | doar în presă | nepublicat |

**Constatări.**

- Decalajul de canal este de 24 de puncte (43 național, 66 internațional) și rămâne între 23 și 41 de puncte în toate scenariile de sensibilitate.
- Fișierul lunar IGI cu „cererile de azil” numără, în cele mai multe luni, doar cetățenii ucraineni, iar fișierul nu spune asta. În ianuarie 2025–iunie 2026 are 1–6 cereri pe lună, cât raportează Eurostat pentru ucraineni (0–5), în timp ce totalul Eurostat e de 50–150. În septembrie și octombrie 2026 are 303 și 201, față de 305 și 200 cereri ucrainene la Eurostat. Citit ca total, subestimează cererile cu peste 90%.
- Aceeași cifră de protecție temporară are două definiții. Analiza IGI 2025 descrie 201.890 drept permise emise sau reemise de la începutul conflictului (cumulat), iar Eurostat publică exact 201.890 ca stoc la 31.12.2025.
- Apatrizii au trei cifre oficiale fără nicio notă care să le lege: 61 autodeclarați la recensământul din 2021, 297 în datele trimise de INS la Eurostat pentru 1.1.2022 și 316 la UNHCR pentru 2021. Recensământul e singura statistică națională pe județe din coș.
- Actualitatea s-a îmbunătățit. IGI a trecut de la seturi semestriale (2014–2021, întârziere mediană 92 de zile) la săptămânale (2022–2024) și apoi lunare (din august 2024). În 2026, 8 din 10 seturi au apărut în cel mult 31 de zile, cu o întârziere mediană de 15 zile.
- Poarta de protecție nu trece. Fișierele IGI din august–octombrie 2026 au 5 celule nenule sub 5 persoane din 38, de exemplu un singur solicitant de azil de 15–17 ani în septembrie. Eurostat rotunjește la multiplu de 5. INS ascunde unele celule de la recensământ („\*”), dar publică valori de 3 și 4.
- Grupele de vârstă IGI (0–14, 15–17, 18–35, 36–55, 56+) nu se potrivesc cu cele Eurostat (sub 14, 14–17, 18–34, 35–64, 65+), iar fișierul IGI pentru septembrie 2025 are în antet „Luna august 2025”.

**Alte verificări ale arhivei, confirmate.**

- Deciziile de azil sunt publicate național doar în unii ani. Evaluarea IGI pentru 2024 dă 724 de decizii pozitive (Eurostat: 745) și 933 pentru 2023 (Eurostat: 965), dar Analiza pentru 2025 nu le mai are.
- Definiția protecției temporare s-a schimbat între rapoarte. Pentru 2024, IGI raportează 162.147 de beneficiari, cu 9,8% sub stocul Eurostat (179.735); pentru 2025, cifra IGI e identică cu cea Eurostat. Niciun raport nu definește cifra.
- Pe data.gov.ro, căutarea „refugiați” dă 482 de rezultate, dar niciun set IGI în primele 50. „Apatrizi” dă un singur rezultat, fără legătură cu ei. Doar termenii tehnici („azil”, „protecție temporară”) duc la IGI.
- Pe canalul internațional, scorurile celor 31 de țări variază foarte puțin (61–69, șase valori distincte), așa că nu le comparăm cu World Bank SPI ca validare: corelația (ρ = 0,45; 0,39 fără Islanda) nu spune mare lucru. Diferențele reale sunt pe canalul național.

**Replicare pe 31 de țări.** Canalul internațional a rulat automat pentru toate țările UE și SEE pe anii 2022–2026. Aproape toate țările arată la fel pe acest canal, pentru că Eurostat armonizează datele. Diferențele reale apar doar pe canalul național, care trebuie codat o dată pe an.

**Fezabilitate și limite.** Codarea națională se face o dată pe an, cu agentul AI pentru prima trecere și verificare manuală pentru fiecare notă. Cifrele lunare Eurostat se pot revizui, deci rezultatul e valabil la data extragerii. Notele naționale trebuie recodate independent de un al doilea membru al echipei înainte de prezentare.

## 4. Documentație de replicare

Un alt analist poate reface tot rezultatul din API-uri publice, cu scripturile și regulile de mai jos, pentru orice țară și orice an.

**Pași.**

1. Rulezi `cod/colecteaza_ue.ps1`. Scriptul descarcă cele 10 tabele Eurostat și datele UNHCR pentru 31 de țări și anii 2022–2026 și scrie `strat_international.csv`.
2. Pentru canalul național, cauți fiecare din cele 13 statistici pe portalurile oficiale ale țării. Agentul AI din `cod/agent_prompt.md` poate face prima trecere.
3. Codezi fiecare statistică după regulile din tabelul de mai jos și salvezi linkul și data accesării.
4. Un al doilea codor recodează independent cel puțin 5 statistici. Raportezi acordul (kappa Cohen).
5. Verifici tabelele naționale pentru celule nenule sub 5 persoane (poarta).
6. Introduci codarea în instrument, la secțiunea „Codează canalul național”, și copiezi CSV-ul rezultat.

**Reguli de codare.**

| Element | Valori | Regulă |
| --- | --- | --- |
| Notă | 0–3 | 0 negăsit; 1 doar PDF sau comunicat oficial; 2 tabel oficial cu alt concept sau fără detaliu; 3 tabel prelucrabil cu detaliul cerut. Presa nu contează. |
| Prelucrabil | da / nu | CSV, XLSX, JSON sau API. PDF și HTML nu contează. |
| Metadate | 0–4 | câte una pentru definiția populației, perioada de referință, data publicării, licență sau sursă |
| Frecvență | 0–3 | lunar sau mai des 3; trimestrial 2; anual sau semestrial 1; ocazional 0 |
| Întârziere | 0–3 | de la sfârșitul perioadei până la publicare: până la 31 de zile 3; până la 92 de zile 2; până la un an 1; peste un an 0 |
| Acoperire în an | 0–1 | ca în ODIN: 1 dacă există date pentru majoritatea lunilor sau trimestrelor, altfel proporția acoperită |
| Dimensiuni | vârstă, sex, cetățenie, județ, dizabilitate | se bifează doar dacă sunt publicate pentru acea statistică |

**Fișiere din folderul `cod/`.**

| Fișier | Conținut |
| --- | --- |
| `eurostat.ps1` | funcția care transformă orice tabel Eurostat în rânduri |
| `colecteaza_ue.ps1` | colectorul pentru canalul internațional, 31 de țări |
| `strat_international.csv` | snapshot-ul din 24 noiembrie 2026 |
| `igi_publicari_datagov.csv` | cele 144 de seturi IGI, cu data publicării și întârzierea |
| `ue_coerenta_interna_2026-06.csv` | verificarea subtotalurilor pe sex și vârstă |
| `agent_prompt.md` | protocolul agentului AI |

**Recodarea independentă.** Un al doilea membru al echipei completează `cod/fisa_recodare.csv` fără să vadă codarea echipei din `cod/codare_echipa_RO_2026.csv`. Apoi `cod/kappa.ps1` calculează acordul exact, kappa Cohen și kappa ponderat pătratic și listează dezacordurile. Scriptul a fost testat: acord total dă 1,00, iar un singur dezacord din 13 dă 0,76 (ponderat 0,97). Rezultatul recodării nu e încă disponibil și trebuie raportat înainte de prezentare.

**Surse.** [Eurostat, azil și protecție temporară](https://ec.europa.eu/eurostat/web/migration-asylum/asylum/database), [UNHCR Population API](https://api.unhcr.org/population/v1/population/?coa=ROM&yearFrom=2018&yearTo=2025) (codul UNHCR al României e ROM), [IGI pe data.gov.ro](https://data.gov.ro/organization/inspectoratul-general-pentru-imigrari), [INS Tempo Online](http://statistici.insse.ro:8077/tempo-online/), [ANOFM](https://www.anofm.ro/wp-content/uploads/2026/09/Situatia-incadrarii-cetatenilor-ucraineni_31-august-2026.pdf), [AIDA România 2025](https://asylumineurope.org/wp-content/uploads/2026/06/AIDA-RO_2025-Update.pdf), [EUAA DIP](https://dip.euaa.europa.eu/developments/romania/romania-registers-1200-applications-asylum-2025-51-decline-compared-2024), [UNHCR SEIS 2025](https://data.unhcr.org/en/documents/details/124673), fișele de metadate ODD 17.18.1, 17.18.2, 17.18.3 și 8.8.2 primite de la organizatori.

## 5. Bonus: extindere spre alte dimensiuni

Același coș de 13 statistici și aceeași separare pe canale se pot refolosi pentru celelalte dimensiuni IncNav, cu sursele indicate de organizatori.

| Dimensiune | Sursă de pornire | Cum se adaptează metoda | Limite |
| --- | --- | --- | --- |
| Governance and Standards | ODD 17.18.2: legea statisticii respectă cele 10 Principii Fundamentale. Pentru UE, respectarea Codului de practici al statisticilor europene echivalează cu conformitatea. | România trece la 17.18.2. Pasul IncNav: verificăm dacă legea și strategia statistică numesc explicit populațiile strămutate și apatrizii și câte din cele 13 statistici au un responsabil desemnat. | Conformitatea generală nu spune nimic despre includerea acestor populații. |
| Data Financing | ODD 17.18.3 (PARIS21): plan statistic național finanțat integral și în implementare. | Coșul devine o listă de verificare: câte statistici au buget în planul statistic sau în programele finanțate. | Bugetele sunt rar publicate la nivel de statistică. |
| Data Use | strategiile naționale, Raportul Național Voluntar ODD, rapoartele GCR | Agentul AI caută în documente citarea celor 13 statistici și a sursei lor, notat 0–3 ca la D1. | Citarea nu înseamnă folosire în decizie. |
| Data Production | indicatorii ODD care cer dezagregare după statut migratoriu, de exemplu 8.8.2 (drepturile de muncă), plus recensământul și anchetele în gospodării | Matricea D4 se aplică surselor, nu publicațiilor: în ce surse se poate identifica statutul de protecție. Crawlerul Tempo arată deja că nicio matrice INS nu îl identifică. | Microdatele nu sunt publice, deci se lucrează pe chestionare și metadate. |

## 6. Registrul surselor

Fiecare cifră folosită în instrument, document și prezentare vine dintr-o sursă publică deschisă și verificată pe 24 noiembrie 2026. Nicio valoare nu e simulată sau estimată. Unde o sursă nu publică nimic, scriem „nepublicat”, niciodată 0. Zero apare doar când sursa a publicat chiar zero.

**Cifre folosite.**

| Cifră | Ce este | Sursă exactă | Unde e folosită |
| --- | --- | --- | --- |
| 226.710 | beneficiari de protecție temporară în România, 30.09.2026 | Eurostat migr\_asytpsm, geo=RO, citizen=TOTAL, sex=T, age=TOTAL, 2026-09 | D1–D4 internațional, hartă, prezentare |
| 112.395 femei; 55.435 minori | aceeași populație, pe sex și vârstă | Eurostat migr\_asytpsm, 2026-09 | D4 |
| 527, 303, 201 | cereri de azil IGI, aug–oct 2026 | fișierele lunare IGI pe data.gov.ro, foaia CA | coerență D2, poartă |
| 525, 435, 360 | cereri de azil Eurostat, aug–oct 2026 | Eurostat migr\_asyappctzm, applicant=TOTAL | coerență D2 |
| 4.460; 5.720 | protecție temporară acordată, sep 2026: permise IGI; decizii Eurostat | IGI, foaia PT; Eurostat migr\_asytpfm | coerență D2 |
| 1.200; 2.465 | cereri de azil 2025 și 2024, după IGI | [comunicat IGI](https://igi.mai.gov.ro/1-200-de-cereri-de-azil-depuse-in-anul-2025/), preluat și de [EUAA DIP](https://dip.euaa.europa.eu/developments/romania/romania-registers-1200-applications-asylum-2025-51-decline-compared-2024) | coerență D2 |
| 1.190; 2.400 | cereri de azil 2025 și 2024, după Eurostat | Eurostat migr\_asyappctza, applicant=TOTAL | coerență D2 |
| 8.630 | permise de protecție temporară emise sau reemise, T1 2026 | [comunicat IGI, 16.04.2026](https://igi.mai.gov.ro/in-primul-trimestru-al-acestui-an-politistii-de-imigrari-au-inregistrat-peste-200-de-cereri-de-azil-si-au-emis-reemis-peste-8600-de-permise-de-sedere-pentru-beneficiarii-de-protectie-temporara/) | dovada că stocul național nu e publicat |
| 257; 293 | apatrizi 2025: UNHCR; Eurostat | UNHCR Population API (coa=ROM); Eurostat migr\_pop1ctz, citizen=STLS | coerență D2 |
| 199.538 | persoane cu protecție temporară la final de decembrie 2025, după UNHCR | [UNHCR SEIS 2025](https://data.unhcr.org/en/documents/details/124673) | coerență D2 |
| 201.890 | beneficiari de protecție temporară, 31.12.2025 | Eurostat migr\_asytpsm, 2025-12 | coerență D2 |
| 2.248 + 2.346 | permise valabile pentru statut de refugiat și protecție subsidiară, 2025 | Eurostat migr\_resvalid, reason=RFG și SPROT | coșul EGRISS, internațional |
| 5 din 38 | celule nenule sub 5 persoane | fișierele IGI aug, sep, oct 2026, foile PT și CA | poarta de protecție |
| 144 | seturi de date IGI pe data.gov.ro | API CKAN data.gov.ro, organizația IGI | D3 |
| 92, 30, 9, 15 zile | întârzierea mediană a publicării IGI (2014–2021, 2023, 2025, 2026) | metadata\_created CKAN față de sfârșitul perioadei din titlu | D3, grafic |
| 1.939 | matrice în INS Tempo, niciuna despre refugiați, azil sau apatrizi | Tempo /tempo-ins/matrix/matrices, căutare după cuvinte-cheie | coșul național |
| 6 centre, 1.100 locuri | centrele IGI și capacitatea lor (2024) | INS Tempo TCF0311; localitățile din [AIDA 2025](https://asylumineurope.org/wp-content/uploads/2026/06/AIDA-RO_2025-Update.pdf) | hartă |
| 25.347 și cele 12 județe | ucraineni înregistrați la ANOFM, 24.02.2022–31.08.2026 | [raportul ANOFM din 1.09.2026](https://www.anofm.ro/wp-content/uploads/2026/09/Situatia-incadrarii-cetatenilor-ucraineni_31-august-2026.pdf) | hartă, coșul național |
| clasamentul a 5 județe | elevi ucraineni (București, Constanța, Timiș, Sibiu, Brașov) | [Edupedu, 26.11.2023](https://www.edupedu.ro/35-000-de-prescolari-si-elevi-ucraineni-invata-in-gradinitele-si-scolile-din-romania-peste-10-000-sunt-inscrisi-si-au-statut-de-elev-de-12-ori-mai-multi-decat-la-inceputul-anului-scolar-trecut/), citând ministerul (presă, nu publicație oficială) | hartă, marcat ca presă |
| 31 de țări, 2022–2026 | stratul internațional | 10 tabele Eurostat și UNHCR API, script cod/colecteaza\_ue.ps1 | replicare |
| granite și coordonate | județele și reședințele | Eurostat GISCO NUTS 3 (2021); Wikidata P625 | hartă |

**Ce am luat din documentele primite de la organizatori.**

| Document | Ce am preluat | Pentru ce |
| --- | --- | --- |
| Task Outline | cele trei întrebări ale dimensiunii; livrabilele; criteriile de evaluare | structura D1–D4 și a documentului |
| Background paper IncNav | cei doi indicatori ilustrativi pentru Data Dissemination | D1 și D2 |
| Scoring sheet | ponderile criteriilor (25, 35, 20, 20) și bonusul | prioritățile metodei și secțiunea 5 |
| Fișa ODD 17.18.1 (ODIN) | regula majorității (7 din 12 luni, 3 din 4 trimestre); primul nivel administrativ; un element nu poate depăși acoperirea | D3, D4, plafonul din scor |
| Fișa ODD 17.18.2 | conformitatea legii statisticii cu cele 10 Principii; echivalența cu Codul de practici european | bonus Governance |
| Fișa ODD 17.18.3 | planul statistic național finanțat și în implementare (PARIS21) | bonus Financing |
| Fișa ODD 8.8.2 | dezagregarea cerută după sex și statut de migrant | bonus Data Use și Production |

**Corecturi făcute la audit.** (1) Stocul de protecție internațională: tabelul migr\_resvas conținea toate permisele, l-am înlocuit cu migr\_resvalid pe motive de protecție. (2) Deciziile de azil și stocul de protecție temporară la nivel național au devenit „nepublicat”, pentru că sursele IGI găsite nu le conțin. (3) Educația a devenit „nepublicat oficial”, pentru că cifra apare doar în presă. (4) Coordonatele orașelor sunt acum din Wikidata; pentru centrul din Maramureș sursa nu dă localitatea, deci nu o afișăm. (5) Scorul folosește plafonul ODIN, așa că România are 23, nu 43, pe canalul național.

**Corecturi după a doua verificare (arhiva proiectului paralel, verificată la sursă).** (6) Stocul de protecție temporară la nivel național e publicat în Analiza IGI 2025 și în comunicatul din 14.09.2026, deci nota e 1, nu „nepublicat”. (7) Fișierul IGI cu cererile de azil primește nota 2, pentru că acoperă doar ucrainenii; diferențele față de Eurostat sunt astfel explicate, dar nedocumentate. (8) Apatrizii au o statistică națională: Recensământul 2021 (nota 2, pe sexe și județe). (9) Centrul IGI din Maramureș e la Șomcuta Mare, conform Analizei IGI 2025. Scorul național devine 37 (scăzut), iar decalajul de canal 32 de puncte.

**Corecturi după a treia verificare.** (10) Deciziile de azil primesc nota 1 la nivel național, din Evaluarea IGI pentru 2024. (11) Ancheta UNHCR SEIS nu mai intră în scorul internațional al României, pentru că celelalte 30 de țări nu au o sursă codată manual în acel scor; rămâne sursă suplimentară. Rezultat: național 43 (scăzut), internațional 66 (ridicat), decalaj 24 de puncte, între 23 și 41 în toate scenariile.

**Scannerul (verificările FAIR).** Scriptul `cod/scanner.ps1` a parcurs pe 24.11.2026 catalogul INS Tempo (1.939 de matrice, 37 de potriviri, 2 despre populațiile EGRISS, ambele despre centre de cazare), cele 144 de seturi IGI de pe data.gov.ro și 10 tabele Eurostat pentru 31 de țări. Licențele sunt verificate pe paginile oficiale: Eurostat CC BY 4.0 ([nota de copyright](https://ec.europa.eu/eurostat/help/copyright-notice)), UNHCR CC BY 4.0 ([metodologie](https://www.unhcr.org/refugee-statistics/methodology/)), seturile IGI CC BY 4.0 (132) sau OGL-ROU-1.0 (12), în câmpul de licență CKAN. Metadatele INS Tempo nu indică nicio licență. Prima rulare a dat un fals pozitiv („azil” în „străzilor”), corectat prin potrivirea doar la început de cuvânt.
