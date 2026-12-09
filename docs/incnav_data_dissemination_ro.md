# Statonauts – IncNav Data Dissemination

> **Document istoric (documentul complet anterior, scris pentru metodologia v1, 24–28 nov. 2026).** Cifrele lui (49,8 și componentele) sunt baza v1. Rezultatul curent e metodologia v2.2: România 47,2 (interval 90% 31,3–67,6), Bulgaria 55,0, Polonia 74,1; vezi `METHODOLOGY_AUDIT_V2.md`. Documentele curente sunt în `data/team4/deliverables/`.

Nov 24, 2026 · Echipa Statonauts

## 1. Fișa dimensiunii

România obține **49,8/100 (scăzut, la limita cu „ridicat”)** la dimensiunea Data Dissemination, pentru anul de referință 2026. Intervalul de sensibilitate 90% este 39,7–58,8. Acesta este singurul scor al dimensiunii și vine din **3 indicatori**: I1 Disponibilitate și găsire (58,4), I2 Format deschis și documentat (45,2), I3 Actualitate și detaliu (48,4), cu 7 componente D1–D7. **De ce nu e mai mare (diagnosticul):** pe aceleași 13 statistici, partea de canal (C1–C4) dă 49 pentru canalul național și 66 pentru cel internațional (Eurostat, UNHCR), un decalaj de 17 puncte. Datele există, dar ajung public mai ales prin canale internaționale. Instrumentul interactiv este site-ul din acest repository (`index.html`).

| Câmp | Conținut |
| --- | --- |
| Indicatori | **I1 Disponibilitate și găsire** (componente: D1 Disponibilitate publică; D7 Găsibilitate și acces) · **I2 Format deschis și documentat** (D2 Format deschis, prelucrabil automat; D5 Metadate și claritate; D6 Coerență între surse) · **I3 Actualitate și detaliu** (D3 Actualitate și regularitate; D4 Dezagregare); plus un semnal separat de protecție (do no harm). Diagnostic, în afara scorului: canal (C1–C4) și limbă (C5). |
| Întrebările la care răspund | Pot utilizatorii găsi statisticile oficiale despre persoanele strămutate și apatride (D1, D7), le pot deschide într-un format deschis (D2), le primesc la timp (D3), la nivelul de detaliu cerut (D4) și le pot citi corect (D5, D6)? Sunt publicate fără risc de identificare (semnalul de protecție)? |
| Ce măsoară | Diseminarea de către sistemul statistic național a 6 statistici de bază (selecție operațională Statonauts, pe baza statisticilor de stoc și flux recomandate în IRRS și IROSS; EGRISS nu publică o listă oficială): S1 cereri de azil, S2 decizii în primă instanță, S3 cereri în curs, S4 beneficiari de protecție internațională, S5 protecție temporară, S6 apatrizi. Canalele naționale sunt INS (TEMPO și recensământul), IGI (site și data.gov.ro). Eurostat și UNHCR sunt surse de referință pentru verificări. Nu măsoară dacă datele sunt colectate (Data Production) sau folosite (Data Use). |
| Ancoră și plus | I1 și I2 corespund celor doi indicatori ilustrativi din Background paper-ul IncNav (statistici disponibile public; formate accesibile, cu metadate); I3 răspunde la întrebările „cât de des” și „cât de detaliat” din Task Outline. Ancore: ODIN (elementele de deschidere, scara 0–100, regula majorității), World Bank SPI pilonul 2, GSBPM faza 7, EGRISS IRRS/IROSS, data.europa.eu MQA. Plusul: acoperirea măsurată pe populațiile EGRISS, verificarea că definiția publicată se potrivește cu cifra publicată (D5, D6), semnalul de protecție și comparația canalelor, care arată unde se pierde informația. |
| Surse | data.gov.ro (CKAN, 144 de seturi IGI), site-ul IGI (PDF, comunicate), INS TEMPO (1.939 de tabele) și Recensământul 2021, Eurostat (API), UNHCR Refugee Data Finder, data.europa.eu (31 de țări), un corpus de 116 documente. Inventarul are 333 de dovezi, fiecare cu URL, dată de acces și stare HTTP. Presa nu contează ca sursă oficială. |
| Scorare | Fiecare componentă 0–100. Foarte scăzut sub 25, scăzut 25–49,9, ridicat 50–74,9, foarte ridicat de la 75. Fiecare indicator e media componentelor lui. Scorul dimensiunii este media cu ponderi egale a celor 7 componente (regula fixată înainte de grupare; media celor 3 indicatori ar fi 50,7), cu D3 plafonat la D1 (regula ODIN: un element de calitate nu poate depăși acoperirea), testată prin 20.000 de simulări Monte Carlo (ponderi Dirichlet, praguri ±5, praguri de întârziere ±15 zile, coduri parțiale ±0,25). |
| Calcul | D1 = statistici cu cel puțin o publicare națională / statistici aplicabile. D2 = Σ ponderi de format (complet 1, parțial 0,5) / statistici aplicabile. D3 = ½ scor de întârziere + ½ perioade publicate / perioade așteptate (ultimele 12/24 luni); în scor, D3 ≤ D1. D4 = sex, vârstă pe clase standard, cetățenie, localizare, dizabilitate (da 1, parțial 0,5) / 5. D5 = populație, concept, perioadă, producător, dată, licență, metodă / 7. D6 = puncte de coerență / 13 verificări. D7 = link de la producător, listare pe portal, acoperire INS, calendar de publicare, stabilitate (×2) / 6. |
| Limitări | Codarea nivelurilor parțiale implică judecată (variată în Monte Carlo). Eurostat revizuiește cifrele lunare. Semnalul de protecție vede doar tabelele publicate, nu combinarea lor. A doua codare a fost asistată de AI; e nevoie de un codor uman pe un eșantion nou. |
| Rezultat România | **49,8 (scăzut, la limită)**, interval 90% 39,7–58,8, P(ridicat sau peste) ≈ 0,50; fără plafonul ODIN pe D3 ar fi 54,6. Încredere medie: D1, D3, D5 și D6 se sprijină pe dovezi ferme; D2 și D4 implică judecată de codare. Fără plafon, D3 ar conduce rezultatul, deși îmbunătățirea actualității după 2024 nu este semnificativă statistic (p = 0,27). |

| Indicator · componentă | Scor | Categorie |
| --- | --- | --- |
| **I1 Disponibilitate și găsire** | **66,7** | **ridicat** |
| D1 Disponibilitate publică | 67 | ridicat |
| D7 Găsibilitate și acces | 50 | ridicat |
| **I2 Format deschis și documentat** | **45,2** | **scăzut** |
| D2 Format deschis | 25 | scăzut |
| D5 Metadate și claritate | 64 | ridicat |
| D6 Coerență între surse | 46 | scăzut |
| **I3 Actualitate și detaliu** | **48,4** | **scăzut** |
| D3 Actualitate și regularitate | 66,7 (calculat 100, plafonat la D1) | ridicat |
| D4 Dezagregare | 30 | scăzut (+ semnal de protecție) |
| **Dimensiunea** | **49,8** | **scăzut, la limită** |

### Diagnosticul, partea de canal (C1–C4): de unde vin lacunele

Aceleași 13 statistici sunt notate o dată pe canalul național și o dată pe cel internațional. Diagnosticul nu e un al doilea scor al dimensiunii și nu se combină numeric cu el. Arată de ce componentele D1, D2 și D4 sunt scăzute. Legătura: C1 alimentează D1 (I1), C2 alimentează D2 și D5 (I2), C3 alimentează D3, C4 alimentează D4 (I3). A doua parte a diagnosticului, limba (C5), e descrisă mai jos.

| Indice de canal | Pragul pentru foarte ridicat | România, național | România, internațional |
| --- | --- | --- | --- |
| C1 Disponibilitate | cel puțin 10 din 13 statistici | 54 (7 din 13) | 69 (9 din 13) |
| C2 Format și metadate | aproape toate prelucrabile, cu metadate complete | 52 (3 din 7 prelucrabile); în indice 52 | 100; în indice 69 |
| C3 Actualitate | lunar sau trimestrial, publicat în cel mult o lună | 54; în indice 54 | 69 |
| C4 Dezagregare | cel puțin 15 din 19 celule | 32 (6 din 19) | 58 (11 din 19) |
| Poarta de protecție | fără celule sub 5 persoane neprotejate | nu trece (5 celule din 38 în fișierele IGI) | trece (rotunjire la 5) |
| **Indicele de canal** | media celor patru, C2 și C3 plafonate la C1; plafon 74 dacă poarta nu trece | **49** (25–52 la sensibilitate) | **66** (65–67) |

Decalajul de canal este de 17 puncte și rămâne între 15 și 41 în toate scenariile de sensibilitate.

## 2. Raționament metodologic

Porniți de la indicatorii propuși de UNHCR și îi facem măsurabili, comparați între țări și ani, adăugând trei elemente pe care cadrele existente nu le au pentru aceste populații.

**De ce acești indicatori.** Propunem 3 indicatori, fiecare legat de un text al organizatorilor. **I1 Disponibilitate și găsire** (D1, D7) corespunde primului indicator ilustrativ din Background paper (statisticile oficiale sunt disponibile public) și întrebării „pot utilizatorii găsi statisticile” din Task Outline. **I2 Format deschis și documentat** (D2, D5, D6) corespunde celui de-al doilea indicator ilustrativ (formate accesibile, citibile automat, cu metadate). **I3 Actualitate și detaliu** (D3, D4) răspunde la celelalte două întrebări din Task Outline: cât de des se actualizează statisticile și cât de detaliat pot fi dezagregate. Componentele D5, D6 și D7 verifică dacă un utilizator găsește statisticile și le citește corect: definiția publicată, coerența cu alte surse oficiale, găsibilitatea. Fiecare componentă are numărător și numitor explicite. Am construit întâi 7 măsuri separate; le-am grupat în 3 indicatori, ca rezultatul să fie mai ușor de citit, fără să schimbăm vreo valoare. Diagnosticul de canal C1–C4 aplică primele patru întrebări pe ambele canale.

**Numitorul comun.** Scorul (cei 3 indicatori) folosește statisticile de bază aplicabile țării (șase pentru România), alese din statisticile de stoc și flux recomandate în IRRS și IROSS. Comparația canalelor folosește un coș fix de 13 statistici de bază, construit pe IRRS și IROSS, evită ca o țară să fie evaluată doar pe ce a ales să publice. Același coș se aplică oricărei țări.

**Ce adăugăm față de cadrele existente.**

| Cadru | Ce preluăm | Ce adăugăm pentru populațiile strămutate |
| --- | --- | --- |
| ODIN (fișa ODD 17.18.1) | acoperire plus deschidere; un an contează doar cu majoritatea lunilor (7 din 12) sau trimestrelor (3 din 4); geografia la primul nivel administrativ; un element nu poate avea scor mai mare decât acoperirea | ODIN nu are o categorie pentru refugiați, azil sau apatrizi și evaluează doar site-ul institutului de statistică |
| SPI, pilonul 2 (servicii de date) | accesibilitate, actualitate, metadate | separarea canalului național de cel european |
| GSBPM, faza 7 (Disseminate) | publicare, metadate | poarta de protecție pentru celule mici |
| EGRISS (IRRS, IROSS) | populațiile și definițiile lor | statisticile de bază devin numitorul D1; coșul de 13 statistici devine numitorul C1–C4 |
| Ținta ODD 17.18 | dezagregare după statut migratoriu, vârstă, sex, dizabilitate, localizare geografică | D4 pe cinci dimensiuni; matricea C4 cu 19 celule |

**Legătura cu EGRISS.** Fiecare statistică din coș corespunde unei statistici de stoc sau flux din cadrul statistic EGRISS. Recomandările despre diseminare sunt cele din care derivă indicatorii: IROSS §338 cere publicarea online, cu metadate detaliate, la intervale regulate (D1–D3, D5). §339 cere ca datele să fie trimise la UNHCR și la actorii internaționali când nu există o platformă națională, deci canalul internațional e soluția de rezervă, nu cea principală. Rezumatul IRRS (2024, p. 3) cere dezagregare pe sex și vârstă (D4), iar la p. 6 o diseminare „transparentă și responsabilă, la timp și accesibilă”, cu protecția confidențialității (poarta).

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

1. Decalajul de canal, ca diagnostic al scorului. Pentru aceste populații, o mare parte din date ajunge public doar prin Eurostat. Măsurăm separat ce vede un utilizator local pe portalurile naționale și ce vede un analist la Eurostat. Diferența explică de ce scorul național nu e mai mare și e direct acționabilă: instituțiile au deja datele, dar nu le publică acasă.
2. Protecția ca poartă, nu ca punctaj. Mai multe date nu compensează un risc de identificare. De aceea celulele mici sunt raportate ca semnal separat de scor, iar în indicele de canal o țară cu celule mici neprotejate nu poate primi „foarte ridicat”.
3. Codare asistată de un agent AI, verificată manual. Agentul caută și propune nota cu link, iar omul decide. Asta face practică o recodare anuală în multe țări.

**Alternative cântărite și respinse.**

- Numărarea tabelelor publicate: e simplă, dar răsplătește cantitatea, nu acoperirea statisticilor de bază.
- Scorul ODIN aplicat direct: e comparabil, dar nu are definiții EGRISS și nici verificarea celulelor mici.
- Un sondaj printre utilizatori: e foarte valid, dar nu se poate reproduce și nu se poate face în timpul datathonului.
- Două scoruri ale dimensiunii (național și internațional): am respins varianta, pentru că IncNav evaluează sistemul național. Păstrăm un singur scor, din 3 indicatori, iar canalul internațional rămâne termen de comparație.
- Pentru indicele de canal, media simplă fără plafon: am respins-o, pentru că o țară care publică puține statistici, dar bine, ar urca. Cu plafonul ODIN, canalul național al României are 49; după adăugarea datelor Ministerului Educației și a comunicatului IGI pentru S4, plafonul nu mai schimbă acest indice. Aceeași regulă se aplică scorului dimensiunii: D3 nu poate depăși D1, deci România are 49,8 în loc de 54,6.
- Media celor 3 indicatori în locul mediei celor 7 componente: dă 50,7 („ridicat”). Am păstrat regula inițială, fixată înainte de grupare, ca să nu schimbăm metoda după ce am văzut rezultatul.
- Media geometrică în locul celei aritmetice pentru cele 7 componente: dă 46,9 (scăzut) și o raportăm la sensibilitate; cu D3 plafonat, opt din cele 13 variante de agregare dau „scăzut” și cinci „ridicat”.
- Ponderi diferite între indicatori: le-am testat în analiza de sensibilitate: scorul iese „ridicat” în aproximativ jumătate din simulări, deci e la limită, iar decalajul de canal rămâne între 15 și 41 de puncte în toate scenariile, așa că am păstrat ponderile egale.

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
| Ocupare | 1 | raport lunar [ANOFM](https://www.anofm.ro/wp-content/uploads/2026/11/Situatia-incadrarii-cetatenilor-ucraineni_31-octombrie-2026.pdf), PDF | nepublicat în Eurostat; sursă suplimentară, nenotată ([UNHCR SEIS 2025](https://data.unhcr.org/en/documents/details/124673), PDF) |
| Educație | 1 | [Raportul MEC privind starea învățământului preuniversitar 2024–2025](https://www.edu.ro/sites/default/files/_fi%C8%99iere/Minister/2025/div/Rapoarte_sistem/RAport_Stare_invatamant_preuniversitar_2024-2025.pdf) (PDF, p. 99): 21.358 de elevi cetățeni ucraineni înmatriculați și 7.247 audienți, pe niveluri; populația e definită prin cetățenie, fără județe | nepublicat |
| Protecție socială și sănătate | nepublicat | doar în presă | nepublicat |

**Constatări.**

- Scorul dimensiunii este 49,8 (scăzut, la limită): publicarea IGI e rapidă și regulată odată găsită (D3 calculat = 100, plafonat la D1 = 66,7, pentru că doar 4 din 6 statistici sunt publicate), dar slabă la format deschis (D2 = 25), dezagregare (D4 = 30), coerență (D6 = 46) și găsibilitate (D7 = 50).
- Decalajul de canal explică o parte din acest profil: 17 puncte (49 național, 66 internațional), între 15 și 41 în toate scenariile de sensibilitate.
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
- Pe canalul internațional, indicii celor 31 de țări variază foarte puțin (61–69, șase valori distincte), așa că nu le comparăm cu World Bank SPI ca validare: corelația (ρ = 0,45; 0,39 fără Islanda) nu spune mare lucru. Diferențele reale sunt pe canalul național.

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

**Surse.** [Eurostat, azil și protecție temporară](https://ec.europa.eu/eurostat/web/migration-asylum/asylum/database), [UNHCR Population API](https://api.unhcr.org/population/v1/population/?coa=ROM&yearFrom=2018&yearTo=2025) (codul UNHCR al României e ROM), [IGI pe data.gov.ro](https://data.gov.ro/organization/inspectoratul-general-pentru-imigrari), [INS Tempo Online](http://statistici.insse.ro:8077/tempo-online/), [ANOFM](https://www.anofm.ro/wp-content/uploads/2026/11/Situatia-incadrarii-cetatenilor-ucraineni_31-octombrie-2026.pdf), [AIDA România 2025](https://asylumineurope.org/wp-content/uploads/2026/06/AIDA-RO_2025-Update.pdf), [EUAA DIP](https://dip.euaa.europa.eu/developments/romania/romania-registers-1200-applications-asylum-2025-51-decline-compared-2024), [UNHCR SEIS 2025](https://data.unhcr.org/en/documents/details/124673), fișele de metadate ODD 17.18.1, 17.18.2, 17.18.3 și 8.8.2 primite de la organizatori.

**Reguli de numărare (scrise explicit).**

- **R1 · Calificare.** O statistică intră la numărător dacă e publicată de o instituție publică națională (presa nu contează), are o perioadă de referință, acoperă România la nivel național și e accesibilă public, fără cerere de informații. Formatul și metadatele se notează separat, în D2 și D5.
- **R2 · Fără dubluri.** Fiecare statistică de bază se numără o singură dată, cu cel mai bun nivel găsit pe oricare canal național. Aceeași cifră publicată de mai multe instituții nu crește disponibilitatea; cifrele diferite pentru același lucru intră la D6 (coerență).
- **R3 · Baza de identificare.** Pentru fiecare tabel notăm cum e recunoscută populația: direct (statut legal), condiționat (întrebare-filtru, autodeclarare), indirect (cetățenie, țara nașterii), lipsă documente sau necunoscut. Cetățenia nu e tratată niciodată drept statut.

| Statistică | Sursa națională | Identificare |
| --- | --- | --- |
| Cereri de azil | IGI, XLSX lunar (foaia CA) | direct, pe o subpopulație nedeclarată (doar ucraineni) |
| Decizii de azil | IGI, Evaluarea pentru 2024 | direct |
| Protecție temporară | IGI, XLSX lunar (foaia PT); Analiza 2025 | direct, „stoc” sau „cumulat” nedefinit |
| Apatrizi | INS, Recensământul 2021, tab. 1.18 | condiționat (cetățenie autodeclarată) |
| Ocupare | ANOFM, raport lunar | indirect (cetățenie) |
| Educație | MEC, Raportul 2024–2025, p. 99 | indirect (cetățenie) |
| Cereri în curs, stoc de refugiați | nepublicat | — |

### De ce există decalajul de canal (dovezi oficiale, verificate pe 26.11.2026)

- **Programul statistic național anual 2025** (HG, Monitorul Oficial nr. 982 bis/24.10.2025, p. 281) are o fișă IGI, „Statistici privind migrația și protecția internațională”:
  - obiectivul ei e „obținerea și transmiterea la EUROSTAT” a datelor (Regulamentul CE 862/2007);
  - beneficiarul extern e Eurostat, cu termene L+60, T+60, A+90 și A+180;
  - pentru difuzarea națională, fișa prevede doar un „comunicat de presă”, fără tabel, calendar sau format deschis.

  Decalajul de 17 puncte nu arată, deci, o lipsă de date. Arată un sistem construit să raporteze în afară.
- **Calendarul INS 2026** (al comunicatelor de presă și al publicațiilor) nu are nicio lucrare despre azil sau protecție. Asta confirmă nota D7 existentă: fișierele IGI nu au calendar de publicare.
- **Constatare nouă.**
  - INS include beneficiarii ucraineni de protecție temporară în populația rezidentă, după ghidul Eurostat, cu date de la IGI.
  - Numărul lor nu apare însă nici în nota metodologică, nici în comunicatul nr. 215 din 29.08.2025, nici în Tempo. Statistica e calculată, dar nu e diseminată.
  - Nu schimbă scorul, pentru că populația rezidentă nu e o statistică de bază EGRISS. Intră la recomandări.
  - Cifrele spuse la webinarul INS nu le folosim, pentru că nu le-am găsit publicate.

- **Serviciile sociale colectează, dar nu publică (verificat pe 27.11.2026).**
  - DGASPC Sector 1 a fost reprezentant legal pentru 7 copii ucraineni neînsoțiți în procedura de protecție temporară, iar pentru alți 9 a făcut demersuri (Raport de activitate 2025, p. 32).
  - Același DGASPC raportează lunar copiii refugiați din Ucraina în protecție specială și ucrainenii cu certificat de handicap (p. 32–33).
  - Nicio instituție română nu publică minorii neînsoțiți sau dizabilitatea. Un singur sector nu acoperă țara (regula R1), deci scorul nu se schimbă.
  - UNHCR publică, din date IGI, 1.745 de permise de protecție temporară emise pentru copii neînsoțiți și separați (cumulat până la 8.11.2026). Cifra ajunge la public prin canalul internațional, nu prin IGI.
  - AJPIS și ANPIS nu publică defalcări pe cetățenie sau statut.
- **O serie guvernamentală oprită.**
  - Platforma `protectieucraina.gov.ro` a publicat 42 de rapoarte despre refugiații ucraineni (2022–2025), cu contractele de muncă pe fiecare județ.
  - Ultimul acoperă perioada până la 30.04.2025 și a apărut în iunie 2025; de atunci nu a mai apărut niciunul.
  - Raportul dă 252.407 persoane care „au beneficiat de protecție temporară”, cumulat, adică încă o definiție de tip cumulat (D6).
  - Tabelul 2 al ultimului raport dă contractele de muncă active pe toate cele 42 de unități (total 6.112, București 2.523 … Mehedinți 2); le-am pus pe hartă, în stratul „Contracte de muncă (Guvern)”. Textul aceluiași raport dă 6.104 și alte valori pentru Maramureș (305 față de 306), Iași (180 față de 181) și Sibiu (155 față de 159): o inconsecvență internă de tip D6. Folosim tabelul.
- **Datele pe județe există, dar le publică UNHCR, nu IGI (verificat pe 27.11.2026).**
  - Tabloul UNHCR „Overview of Temporary Protection Directive” arată, din date IGI, permisele de protecție temporară emise în toate cele 41 de județe și București. Ultima actualizare e din iunie 2024 (București 52.468, Constanța 20.107, Maramureș 17.541).
  - Harta arată unde s-au emis permisele, nu unde locuiesc oamenii acum.
  - Același tablou dă 1.745 de permise pentru copii neînsoțiți și separați.
  - E cel mai clar exemplu al decalajului de canal: datele administrative pe județe ajung la public prin UNHCR, în timp ce IGI publică doar totalul național.
  - Nu schimbă scorul, care măsoară canalele naționale.

- **Lăcașurile de cult nu sunt o sursă de date.** Nu există statistici oficiale, iar religia e o categorie sensibilă, deci principiul „do no harm” exclude folosirea lor pentru a identifica persoane.

### Diagnosticul, partea de limbă (C5)

IncNav cere „formate accesibile (de exemplu limba...)”. Limba e a doua parte a diagnosticului și nu intră în scor: o raportăm separat, ca să nu schimbăm metoda după calcul și pentru că limba relevantă diferă de la o țară la alta.

- **C5a** = statistici publicate național disponibile și în engleză sau ucraineană, împărțite la statisticile publicate național: **0 din 8**.
- **C5b** = aceleași statistici, disponibile în ucraineană: **0 din 8**.
- **Ce am verificat:**
  - seturile IGI de pe data.gov.ro au titlurile și foile doar în română;
  - site-ul IGI are o versiune în engleză, dar fără statistici;
  - tabelul 1.18 din recensământ și rapoartele ANOFM și MEC sunt în română.
- **În ucraineană** există doar pagina de informare IGI despre protecția temporară, fără cifre.
- **Canal internațional:** toate cele 9 statistici disponibile sunt în engleză (Eurostat, UNHCR), dar niciuna nu e în ucraineană.

### Legătura cu participarea (EGRISS)

Meaningful Participation e o dimensiune IncNav separată, așa că nu o notăm. EGRISS întreabă însă și dacă rezultatele sunt „împărtășite înapoi” cu populația, iar asta ține de diseminare. Facem trei lucruri:

1. măsurăm C5;
2. publicăm concluziile într-o pagină în ucraineană și engleză (`pages/ua.html`);
3. propunem validarea interpretării cu o organizație condusă de refugiați și cu una care lucrează cu ei (de exemplu CNRR), pornind de la o întrebare: „Ce statistică v-ar ajuta și nu o găsiți?”. Parteneri posibili: cele 10 organizații conduse de refugiați sau comunitare cu care lucrează UNHCR în 2026, în 9 județe (de exemplu EDNAE în Suceava, Help Ukraine în Galați, Phoneo în Cluj și Sibiu, Solidaritatea ROUA în Tulcea; UNHCR, factsheet noiembrie 2026).

Pasul 3 nu e făcut încă, iar rezultatele lui nu sunt raportate.

### Recodarea umană

Formularul `pages/recodare.html` permite celui de-al doilea codor uman să noteze cele 24 de perechi. Codarea echipei se încarcă doar la calcul, iar aplicația dă acordul exact, kappa Cohen și kappa ponderat. Al doilea codor din validarea extracției NLP (N6) a fost asistat de AI, nu un om, și declarăm asta.

### Surse alternative, evaluate critic

| Sursa | Ce oferă | Decizia | De ce |
|---|---|---|---|
| MEC, Raport privind starea învățământului 2024–2025 | elevi cetățeni ucraineni, pe niveluri | folosită în coș (nota 1) | oficială, națională, publică; populația e definită prin cetățenie (R3, indirect) |
| ANOFM, raport lunar | ucraineni înregistrați, pe județe | folosită în coș (nota 1) | oficială, națională; PDF, populație definită prin cetățenie |
| Programul statistic național 2025, calendarele INS 2026 | cum e planificată difuzarea | dovadă pentru decalaj și D7 | document oficial; e planul, nu statistica |
| INS, nota privind populația rezidentă | beneficiarii PT sunt incluși, fără număr | constatare (D5, recomandări) | statistica există, dar nu e publicată |
| Raportul Guvernului (protectieucraina.gov.ro) | contracte de muncă pe județe, PT cumulat, 2022–aprilie 2025 | hartă (strat), panoul pe județ, asistent | oficial, dar seria s-a oprit după aprilie 2025, iar cifrele sunt cumulate |
| DGASPC Sector 1 | 7 copii ucraineni neînsoțiți (2025) | dovadă „colectat, nepublicat” | local, nu acoperă țara (R1), deci nu schimbă scorul |
| AJOFM (de exemplu Cluj) | cifre județene ocazionale | context | nu acoperă țara și nu e o serie |
| CNAS, AJPIS, ANPIS | nimic pe cetățenie sau statut | notate „nepublicat” | am căutat și nu există publicări |
| UNHCR SEIS 2025 (anchetă, 599 de respondenți) | ocupare și condiții de viață | sursă suplimentară, nenotată | celelalte 30 de țări nu au o anchetă codată manual în indice, deci comparația ar fi inegală |
| UNHCR, tabloul Power BI „SEIS 2025” (România) | 60,8% dintre refugiații de vârstă activă în forța de muncă, 84,2% dintre ei ocupați; 17% din gospodării cu un membru cu dizabilitate de nivel 3 (Washington Group); 48% dintre copii la școală în România (2024–2025); canale de informare preferate: Telegram 67%, site-uri oficiale 12% | context pentru ocupare, dizabilitate, copii și propunerea de diseminare | anchetă ponderată; tabloul spune singur că metodologia și limitele nu sunt incluse |
| UNHCR Microdata Library (colecția Europa, România; citit pe 08.12.2026) | 16 seturi anonimizate de anchetă despre refugiații din România, 2022–2024 (5 doar pentru România: monitorizarea protecției 2022, MSNA 2022 și 2023, SEIS 2024, mijloace de trai 2024) | diagnosticul pe canale, context | doar acces licențiat; produse de UNHCR și parteneri, niciunul de o instituție publică română |
| Portalul UNHCR: „Refugees from Ukraine recorded in Romania” (JSON) | 226.855 la 30.09.2026; serie lunară din iunie 2022, cu 14 luni lipsă | verificare de coerență (audit A11) | ruptură nesemnalată în iulie 2024 (80.654 → 162.180): înainte, seria diferă de stocul PT Eurostat cu până la −50%; după, îl urmează sub 2,5%. Aceeași problemă ca la IGI, pe canalul internațional |
| Portalul UNHCR: aceeași serie „recorded” pentru 6 țări (BG, CZ, HU, PL, RO, SK) | salturi de peste 20% într-o singură lună în 5 din 6 țări (Polonia −38% și Cehia −34% în iunie 2023, Ungaria +49% în aprilie 2023, România +101% în iulie 2024) | verificare de coerență (audit A12) | problema nu e doar românească; din 2025 România e cea mai apropiată de stocul Eurostat (sub 1%), Ungaria diferă cu până la 66%; seria nu se poate compara în timp sau între țări fără note de ruptură |
| UNHCR, „Transitioning from temporary protection” (mai 2026) și „Lives on hold #7” (iulie 2026) | România: 44% ar rămâne într-un scenariu de pace fragilă (80.504 din 183.516); 46% s-ar întoarce probabil dacă se termină războiul, 17% în niciun scenariu | context pentru propuneri (planificarea tranziției) | proiecție de model și anchetă, nu statistici oficiale; ancheta e ponderată după aceeași serie „recorded” |
| data.europa.eu (MQA) | calitatea metadatelor, automat, 31 de țări | folosită pentru scalare (D5) | scor oficial, gratuit, comparabil între țări |
| World Bank SPI | capacitate statistică generală | test de validitate | ρ = −0,07 (IC −0,42 la 0,32, n = 30): nicio asociere clară; testul e prea slab ca să spună dacă capacitatea generală prezice diseminarea |
| Presa (de exemplu Edupedu) | clasamentul județelor după elevi ucraineni (2023) | doar context, marcat „presă” | nu e instituție oficială (R1) |
| Lăcașurile de cult | — | exclusă | nu există statistici oficiale; religia e o categorie sensibilă, iar principiul „do no harm” exclude identificarea persoanelor astfel |
| Agentul AI | propune note, cu link | doar instrument de lucru | fiecare notă e verificată de un om; nu e o sursă de date |

### De la date la decizii: opt propuneri pentru statul român

Scorurile sunt calculate cu motorul aplicației, pornind de la 49,8. Calea are trei faze:
- **faza 1, doar publicare:** 88,8, fără nicio colectare nouă (inclusiv deciziile în primă instanță ca date deschise și reconcilierea totalurilor anuale de azil cu Eurostat);
- **faza 2, agregare din registre:** 97,1;
- **faza 3, dizabilitatea ca variabilă nouă:** 100 (scenariu sub regulile actuale de scor, nu o predicție).

| Propunerea | Cine și cum | Ce decizie devine posibilă | Cine câștigă | Scor |
|---|---|---|---|---|
| 1. O linie în PSNA: tabel lunar pe data.gov.ro, cu dată în calendar, legat de pe site-ul IGI | IGI și INS, la următoarea hotărâre privind PSNA | oricine știe când și unde apare cifra | primării, ONG-uri, jurnaliști | +6,0 |
| 2. Publicarea stocurilor (refugiați și protecție internațională, cereri în curs) | IGI; cifrele sunt deja transmise la Eurostat | dimensionarea integrării și a soluționării cererilor | persoanele cu protecție, solicitanții | +14,3 |
| 3. Definiții în fiecare fișier, stoc sau cumulat, rotunjire la 5 | IGI; aliniere cu Eurostat pentru stocul PT | fișierul nu mai e citit greșit; grupurile mici nu sunt expuse | utilizatorii; copiii și grupurile mici | +11,2 |
| 4. INS publică apatrizii și beneficiarii PT incluși în populația rezidentă | INS, o matrice în Tempo și o notă la comunicat | indicatori corecți „la 1.000 de locuitori” | apatrizii; planificatorii de servicii | +4,6 |
| 5. Reluarea raportului lunar al Guvernului, oprit după aprilie 2025 | protectieucraina.gov.ro, același format | urmărirea integrării pe piața muncii, pe județe | prefecturi, AJOFM | context |
| 6. Protecția temporară pe județe; cererile de azil pe toate cetățeniile | IGI, agregare din registrele teritoriale | locuri la școală, medici de familie, servicii sociale acolo unde trăiesc oamenii | familiile cu copii; autoritățile locale | +8,3 |
| 7. O statistică națională anuală a minorilor neînsoțiți | ministerul muncii, din raportările lunare ale DGASPC | tutori și locuri de plasament | copiii neînsoțiți | coș |
| 8. Rezumat anual în ucraineană și engleză; dizabilitatea ca variabilă | IGI și INS; setul scurt Washington Group | drepturi cerute pe baza datelor; servicii pentru persoanele cu dizabilități | refugiații; persoanele cu dizabilități | +2,9 |

**Copiii în statistici:**
- 8,4% dintre beneficiarii PT au 0–6 ani și 12,3% au 7–18 ani (Guvernul, 30.04.2025);
- 21.358 de elevi ucraineni sunt înmatriculați și 7.247 sunt audienți (MEC, 2024–2025), fără județe;
- copiii neînsoțiți și separați: UNHCR publică, din date IGI, 1.745 de permise PT; nicio instituție română nu publică cifra; local, un singur DGASPC raportează 7;
- într-o lună, fișierul IGI arată un singur solicitant de 15–17 ani, nerotunjit.

Propunerile 3, 6 și 7 îi privesc direct pe copii.

## 5. Bonus: extindere spre alte dimensiuni

Același coș de 13 statistici și aceeași separare pe canale se pot refolosi pentru celelalte dimensiuni IncNav, cu sursele indicate de organizatori.

| Dimensiune | Sursă de pornire | Cum se adaptează metoda | Limite |
| --- | --- | --- | --- |
| Governance and Standards | ODD 17.18.2: legea statisticii respectă cele 10 Principii Fundamentale. Pentru UE, respectarea Codului de practici al statisticilor europene echivalează cu conformitatea. | România trece la 17.18.2. Pasul IncNav: verificăm dacă legea și strategia statistică numesc explicit populațiile strămutate și apatrizii și câte din cele 13 statistici au un responsabil desemnat. | Conformitatea generală nu spune nimic despre includerea acestor populații. |
| Data Financing | ODD 17.18.3 (PARIS21): plan statistic național finanțat integral și în implementare. | Coșul devine o listă de verificare: câte statistici au buget în planul statistic sau în programele finanțate. | Bugetele sunt rar publicate la nivel de statistică. |
| Data Use | strategiile naționale, Raportul Național Voluntar ODD, rapoartele GCR | Agentul AI caută în documente citarea celor 13 statistici și a sursei lor, notat 0–3 ca la C1. Primul rezultat: în patru documente de politici, doar 4 din 24 de afirmații statistice își numesc sursa (pagina Analiza completă, secțiunea Bonus). | Citarea nu înseamnă folosire în decizie. |
| Data Production | indicatorii ODD care cer dezagregare după statut migratoriu, de exemplu 8.8.2 (drepturile de muncă), plus recensământul și anchetele în gospodării | Matricea C4 (și D4) se aplică surselor, nu publicațiilor: în ce surse se poate identifica statutul de protecție. Crawlerul Tempo arată deja că nicio matrice INS nu îl identifică. | Microdatele nu sunt publice, deci se lucrează pe chestionare și metadate. |

**Data Production, propunere concretă.** Întrebarea devine: pot instrumentele statistice să identifice populația vizată, inclusiv după schimbarea reședinței sau a statutului? Doi indicatori: **P1 · rata de identificabilitate** = surse relevante cu identificare directă sau condiționată / surse relevante; **P2 · rata de identificare directă** = surse care identifică prin statutul legal / surse relevante. Pilot ilustrativ pe cinci surse: registrele IGI (direct, urmăresc schimbările de statut), Recensământul 2021 (condiționat, o singură observație), ANOFM și MEC (indirect, prin cetățenie), INS Tempo (niciuna). Rezultă P1 = 2 din 5 (40%) și P2 = 1 din 5 (20%). Lista trebuie completată cu anchetele INS după verificarea chestionarelor.


## 6. Registrul surselor

Fiecare cifră folosită în instrument, document și prezentare vine dintr-o sursă publică deschisă și verificată pe 24 noiembrie 2026. Nicio valoare nu e simulată sau estimată. Unde o sursă nu publică nimic, scriem „nepublicat”, niciodată 0. Zero apare doar când sursa a publicat chiar zero.

**Cifre folosite.**

| Cifră | Ce este | Sursă exactă | Unde e folosită |
| --- | --- | --- | --- |
| 226.710 | beneficiari de protecție temporară în România, 30.09.2026 | Eurostat migr\_asytpsm, geo=RO, citizen=TOTAL, sex=T, age=TOTAL, 2026-09 | C1–C4 internațional, hartă, prezentare |
| 112.395 femei; 55.435 minori | aceeași populație, pe sex și vârstă | Eurostat migr\_asytpsm, 2026-09 | C4, D4 |
| 527, 303, 201 | cereri de azil IGI, aug–oct 2026 | fișierele lunare IGI pe data.gov.ro, foaia CA | coerență (C2, D6), poartă |
| 525, 435, 360 | cereri de azil Eurostat, aug–oct 2026 | Eurostat migr\_asyappctzm, applicant=TOTAL | coerență (C2, D6) |
| 4.460; 5.720 | protecție temporară acordată, sep 2026: permise IGI; decizii Eurostat | IGI, foaia PT; Eurostat migr\_asytpfm | coerență (C2, D6) |
| 1.200; 2.465 | cereri de azil 2025 și 2024, după IGI | [comunicat IGI](https://igi.mai.gov.ro/1-200-de-cereri-de-azil-depuse-in-anul-2025/), preluat și de [EUAA DIP](https://dip.euaa.europa.eu/developments/romania/romania-registers-1200-applications-asylum-2025-51-decline-compared-2024) | coerență (C2, D6) |
| 1.190; 2.400 | cereri de azil 2025 și 2024, după Eurostat | Eurostat migr\_asyappctza, applicant=TOTAL | coerență (C2, D6) |
| 8.630 | permise de protecție temporară emise sau reemise, T1 2026 | [comunicat IGI, 16.04.2026](https://igi.mai.gov.ro/in-primul-trimestru-al-acestui-an-politistii-de-imigrari-au-inregistrat-peste-200-de-cereri-de-azil-si-au-emis-reemis-peste-8600-de-permise-de-sedere-pentru-beneficiarii-de-protectie-temporara/) | dovada că stocul național nu e publicat |
| 257; 293 | apatrizi 2025: UNHCR; Eurostat | UNHCR Population API (coa=ROM); Eurostat migr\_pop1ctz, citizen=STLS | coerență (C2, D6) |
| 199.538 | persoane cu protecție temporară la final de decembrie 2025, după UNHCR | [UNHCR SEIS 2025](https://data.unhcr.org/en/documents/details/124673) | coerență (C2, D6) |
| 201.890 | beneficiari de protecție temporară, 31.12.2025 | Eurostat migr\_asytpsm, 2025-12 | coerență (C2, D6) |
| 2.248 + 2.346 | permise valabile pentru statut de refugiat și protecție subsidiară, 2025 | Eurostat migr\_resvalid, reason=RFG și SPROT | coșul EGRISS, internațional |
| 5 din 38 | celule nenule sub 5 persoane | fișierele IGI aug, sep, oct 2026, foile PT și CA | poarta de protecție, semnalul D4 |
| 144 | seturi de date IGI pe data.gov.ro | API CKAN data.gov.ro, organizația IGI | C3, D3 |
| 92, 30, 9, 15 zile | întârzierea mediană a publicării IGI (2014–2021, 2023, 2025, 2026) | metadata\_created CKAN față de sfârșitul perioadei din titlu | C3, D3, grafic |
| 1.939 | matrice în INS Tempo, niciuna despre refugiați, azil sau apatrizi | Tempo /tempo-ins/matrix/matrices, căutare după cuvinte-cheie | coșul național |
| 6 centre, 1.100 locuri | centrele IGI și capacitatea lor (2024) | INS Tempo TCF0311; localitățile din [AIDA 2025](https://asylumineurope.org/wp-content/uploads/2026/06/AIDA-RO_2025-Update.pdf) | hartă |
| 25.467 și cele 12 județe | ucraineni înregistrați la ANOFM, 24.02.2022–31.10.2026 | [raportul ANOFM din 2.11.2026](https://www.anofm.ro/wp-content/uploads/2026/11/Situatia-incadrarii-cetatenilor-ucraineni_31-octombrie-2026.pdf) | hartă, coșul național |
| clasamentul a 5 județe | elevi ucraineni (București, Constanța, Timiș, Sibiu, Brașov) | [Edupedu, 26.11.2023](https://www.edupedu.ro/35-000-de-prescolari-si-elevi-ucraineni-invata-in-gradinitele-si-scolile-din-romania-peste-10-000-sunt-inscrisi-si-au-statut-de-elev-de-12-ori-mai-multi-decat-la-inceputul-anului-scolar-trecut/), citând ministerul (presă, nu publicație oficială) | hartă, marcat ca presă |
| 31 de țări, 2022–2026 | stratul internațional | 10 tabele Eurostat și UNHCR API, script cod/colecteaza\_ue.ps1 | replicare |
| granite și coordonate | județele și reședințele | Eurostat GISCO NUTS 3 (2021); Wikidata P625 | hartă |

**Ce am luat din documentele primite de la organizatori.**

| Document | Ce am preluat | Pentru ce |
| --- | --- | --- |
| Task Outline | cele trei întrebări ale dimensiunii; livrabilele; criteriile de evaluare | structura celor 3 indicatori (componentele D1–D7), a diagnosticului (C1–C4, C5) și a documentului |
| Background paper IncNav | cei doi indicatori ilustrativi pentru Data Dissemination | D1 și D2 (și C1, C2) |
| Scoring sheet | ponderile criteriilor (25, 35, 20, 20) și bonusul | prioritățile metodei și secțiunea 5 |
| Fișa ODD 17.18.1 (ODIN) | regula majorității (7 din 12 luni, 3 din 4 trimestre); primul nivel administrativ; un element nu poate depăși acoperirea | plafonul D3 ≤ D1 din scorul dimensiunii, C3, C4, plafonul din indicele de canal |
| Fișa ODD 17.18.2 | conformitatea legii statisticii cu cele 10 Principii; echivalența cu Codul de practici european | bonus Governance |
| Fișa ODD 17.18.3 | planul statistic național finanțat și în implementare (PARIS21) | bonus Financing |
| Fișa ODD 8.8.2 | dezagregarea cerută după sex și statut de migrant | bonus Data Use și Production |

**Corecturi făcute la audit.** (1) Stocul de protecție internațională: tabelul migr\_resvas conținea toate permisele, l-am înlocuit cu migr\_resvalid pe motive de protecție. (2) Deciziile de azil și stocul de protecție temporară la nivel național au devenit „nepublicat”, pentru că sursele IGI găsite nu le conțin. (3) Educația a devenit „nepublicat oficial”, pentru că cifra apare doar în presă. (4) Coordonatele orașelor sunt acum din Wikidata; pentru centrul din Maramureș sursa nu dă localitatea, deci nu o afișăm. (5) Indicele de canal folosește plafonul ODIN: C2 și C3 nu pot depăși C1.

**Corecturi după a doua verificare (arhiva proiectului paralel, verificată la sursă).** (6) Stocul de protecție temporară la nivel național e publicat în Analiza IGI 2025 și în comunicatul din 14.09.2026, deci nota e 1, nu „nepublicat”. (7) Fișierul IGI cu cererile de azil primește nota 2, pentru că acoperă doar ucrainenii; diferențele față de Eurostat sunt astfel explicate, dar nedocumentate. (8) Apatrizii au o statistică națională: Recensământul 2021 (nota 2, pe sexe și județe). (9) Centrul IGI din Maramureș e la Șomcuta Mare, conform Analizei IGI 2025. Indicele canalului național devine 37 (scăzut), iar decalajul de canal 32 de puncte.

**Corecturi după a patra verificare (sfatul profesoarei).** (14) Educația nu mai e „nepublicat”: Raportul MEC privind starea învățământului preuniversitar 2024–2025 (p. 99) publică elevii cetățeni ucraineni, 21.358 înmatriculați și 7.247 audienți. Nota e 1 (PDF anual, fără județe, populație definită prin cetățenie). Indicele de canal național urcă de la 43 la 48; decalajul scade de la 24 la 18 puncte (17–41 la sensibilitate). Scorul D1–D7 nu se schimbă, pentru că educația nu e o statistică de bază EGRISS. (15) Am verificat și CNAS (nicio statistică publicată despre asigurații cu protecție temporară) și rapoartele anuale AJOFM (cifre ocazionale pe județe, de exemplu AJOFM Cluj: 11 cetățeni ucraineni încadrați în muncă în 2025).

**Corecturi după a treia verificare.** (10) Deciziile de azil primesc nota 1 la nivel național, din Evaluarea IGI pentru 2024. (11) Ancheta UNHCR SEIS nu mai intră în indicele internațional al României, pentru că celelalte 30 de țări nu au o sursă codată manual în acel indice; rămâne sursă suplimentară. Rezultat pentru comparația canalelor: național 43 (scăzut), internațional 66 (ridicat), decalaj 18 puncte, între 17 și 41 în toate scenariile. (12) Comparația canalelor a fost redenumită C1–C4 și folosită ca diagnostic; scorul dimensiunii este D1–D7 = 54,6. (13) D3 e plafonat la D1, după regula ODIN folosită și în indicele de canal: actualitatea măsurată doar pe seriile care există nu poate depăși disponibilitatea. Scorul dimensiunii devine 49,8 (scăzut, la limită), cu intervalul 39,7–58,8.

**Scannerul (verificările FAIR).** Scriptul `cod/scanner.ps1` a parcurs pe 24.11.2026 catalogul INS Tempo (1.939 de matrice, 37 de potriviri, 2 despre populațiile EGRISS, ambele despre centre de cazare), cele 144 de seturi IGI de pe data.gov.ro și 10 tabele Eurostat pentru 31 de țări. Licențele sunt verificate pe paginile oficiale: Eurostat CC BY 4.0 ([nota de copyright](https://ec.europa.eu/eurostat/help/copyright-notice)), UNHCR CC BY 4.0 ([metodologie](https://www.unhcr.org/refugee-statistics/methodology/)), seturile IGI CC BY 4.0 (132) sau OGL-ROU-1.0 (12), în câmpul de licență CKAN. Metadatele INS Tempo nu indică nicio licență. Prima rulare a dat un fals pozitiv („azil” în „străzilor”), corectat prin potrivirea doar la început de cuvânt.
