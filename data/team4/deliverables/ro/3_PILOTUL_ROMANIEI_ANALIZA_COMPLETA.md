# Pilotul României: testarea indicatorilor Data Dissemination pe dovezi publice
**UNHCR Datathon 2026 · Statonauts (Echipa 4) · IncNav – Data Dissemination**

**Rezumat.** Am aplicat indicatorii noștri de Data Dissemination României, folosind doar dovezi la care are acces orice persoană. Întrebarea a fost simplă: poate cineva din România să afle, din surse oficiale naționale, câți refugiați, solicitanți de azil și apatrizi trăiesc în țară și ce se știe despre ei? România obține **47,2 din 100**, în categoria „scăzut” (interval 90% 31,3–67,6). Cele mai multe statistici de bază există, iar cinci din șase sunt publicate național într-o formă sau alta, dar ajung la utilizatori târziu, în formate greu de refolosit, cu puține dezagregări și cu descrieri uneori greșite. Fișierul deschis despre azil, de exemplu, numără doar solicitanții ucraineni și nu spune asta. Metoda a putut fi aplicată doar cu dovezi publice, în câteva ore pe țară, iar aceeași fișă de codare a separat Polonia (74,1) de România și Bulgaria (55,0). E un test exploratoriu al metodei, nu o evaluare IncNav oficială a României.

## 1. Introducere

IncNav întreabă cât de bine includ sistemele statistice naționale persoanele strămutate forțat și apatrizii. Echipa noastră a lucrat pe una dintre dimensiunile sale, **Data Dissemination**: dacă statisticile care există despre aceste persoane sunt publicate astfel încât alții să le poată găsi, înțelege și folosi. Task Outline pune trei întrebări pentru această dimensiune: pot utilizatorii găsi statisticile într-un format accesibil și deschis, cât de des sunt actualizate și în ce măsură pot fi dezagregate.

Am construit șapte componente măsurabile care răspund acestor întrebări, le-am grupat în trei indicatori și le-am combinat într-un singur scor. O construcție e utilă doar dacă funcționează pe o țară reală, așa că am testat-o pe România. Pilotul a avut trei scopuri:

- să vedem dacă fiecare componentă poate fi codată din dovezi publice și cât durează;
- să vedem dacă rezultatul spune ceva adevărat și util despre România;
- să găsim punctele slabe ale metodei și să le corectăm înainte ca alții să o folosească.

Raportul descrie cum s-a făcut pilotul, ce a găsit și ce nu a putut stabili. Toate valorile vin din `analysis/v2/rezultate_v2.json` și `analysis/v2/coduri_v2.json`. Dovezile au fost strânse între 24 și 30 noiembrie 2026, iar sursele au fost verificate din nou pe 3 decembrie 2026.

## 2. Cum se citește raportul

Metoda are trei niveluri. La bază sunt **6 statistici de bază** pe care o țară ar trebui să le publice despre persoanele strămutate forțat și apatrizi, notate S1–S6: S1 cererile de azil, S2 deciziile de azil în primă instanță, S3 cererile de azil în curs, S4 persoanele cu protecție internațională, S5 persoanele cu protecție temporară și S6 apatrizii. Fiecare statistică e verificată pe **7 componente**, D1–D7: e disponibilă (D1), într-un format deschis și cu licență deschisă (D2), publicată la timp (D3), dezagregată pe sex, vârstă și alte caracteristici (D4), descrisă corect (metadate, D5), coerentă cu Eurostat (D6) și ușor de găsit (D7). Componentele sunt grupate în **3 indicatori**: I1 disponibilitate și găsire, I2 format deschis și documentat și I3 actualitate și detaliu. **Scorul** final e media celor trei indicatori, de la 0 (nu se publică nimic utilizabil) la 100 (totul e publicat bine).

Principalele surse românești sunt **IGI**, Inspectoratul General pentru Imigrări, care se ocupă de azil și publică majoritatea cifrelor, și **INS**, Institutul Național de Statistică, a cărui bază de date online se numește **TEMPO**. **data.gov.ro** e portalul național de date deschise. **Eurostat**, oficiul de statistică al UE, și **UNHCR**, Agenția ONU pentru Refugiați, publică aceleași cifre la nivel internațional; le folosim ca referințe, nu ca surse naționale. Celelalte abrevieri și termenii statistici sunt explicați în glosarul de la final (§14).

## 3. Metoda

### 3.1 Ce se evaluează

Unitatea de evaluare e sistemul statistic național al unei țări la o dată de extragere. Pentru România, canalele naționale sunt baza de date și rezultatele recensământului INS, site-ul IGI și portalul național de date deschise. Eurostat și UNHCR sunt canale de referință: servesc la verificarea cifrelor naționale (D6) și la compararea a ceea ce poate afla un utilizator la nivel național și internațional (diagnosticul), dar nu aduc niciodată puncte țării.

Cele șase statistici de bază sunt o selecție operațională sprijinită pe recomandările internaționale privind statisticile despre refugiați (IRRS) și despre apatridie (IROSS), elaborate de grupul de experți ONU EGRISS. EGRISS nu publică o listă oficială de statistici „de bază” pentru diseminare, deci selecția e a noastră; tabelul arată grupul de populație acoperit de fiecare statistică.

| ID | Statistica | Populația (EGRISS) | Categoria românească | Periodicitatea cerută |
|---|---|---|---|---|
| S1 | Cereri de azil (flux) | Solicitanți de azil (IRRS) | cereri depuse la IGI | lunară |
| S2 | Decizii în primă instanță | Solicitanți de azil / refugiați (IRRS) | decizii IGI: statut de refugiat, protecție subsidiară, respingere | trimestrială |
| S3 | Cereri în curs (stoc) | Solicitanți de azil (IRRS) | dosare în curs la sfârșitul lunii | lunară |
| S4 | Protecție internațională (stoc) | Refugiați și persoane cu protecție complementară (IRRS) | permise de ședere valabile din motive de protecție | anuală |
| S5 | Protecție temporară (stoc) | Alte persoane care au nevoie de protecție internațională (IRRS) | permise de ședere pentru protecție temporară | lunară |
| S6 | Apatrizi (stoc) | Apatrizi (IROSS) | „Apatrid” în statisticile de populație INS și la Recensământul 2021 | anuală |

O a șaptea statistică, persoanele strămutate intern (S7, din recomandările IRIS), se adaugă doar pentru țările care le au; nu se aplică României. Periodicitățile urmează regulamentul UE privind statisticile despre migrație și protecție internațională (Reg. 862/2007, modificat prin 2020/851). Cetățenia nu e folosită niciodată în locul statutului de protecție: cetățenii ucraineni fără protecție temporară nu sunt numărați la S5.

### 3.2 Cum au fost strânse dovezile

Fiecare fișier și pagină web care conține una dintre cele șase statistici a fost descărcat, arhivat și marcat cu o amprentă SHA-256, ca oricine să poată verifica că nu s-a schimbat. Rezultatul e un registru public de dovezi cu 333 de înregistrări, iar fiecare cifră din raport poate fi urmărită până la una dintre ele. Instantaneele mai vechi nu sunt suprascrise niciodată. Când un site nu a răspuns, eșecul a fost notat cu ora exactă și cererea a fost repetată mai târziu.

Pentru fiecare statistică am căutat unde ar căuta un utilizator: paginile „statistici” și „rapoarte” ale IGI, seturile de date IGI de pe data.gov.ro (găsite prin interfața de căutare a portalului), baza de date INS TEMPO și tabelele anexă ale recensământului. Am descărcat și seriile corespunzătoare de la Eurostat și UNHCR, pentru comparație.

### 3.3 Cum au fost codate dovezile

Codarea e înregistrată într-un singur tabel, fișa de codare. Fiecare statistică are un rând cu statutul ei (publicată, produsă dar nepublicată, neprodusă), ponderea populației acoperite de publicare, formatul și licența, întârzierea și regularitatea, și dezagregările. Încă șase rânduri înregistrează elementele de metadate, cinci elementele de găsire și șase verificările de coerență cu Eurostat. Fiecare cod are alături fișierul din care provine și o justificare de un rând.

Codurile pe statistici pentru România au fost extrase din fișierele arhivate cu asistență AI. Au fost apoi codate orb de doi membri ai echipei în laboratorul de validare umană (sarcina V), iar dezacordurile au fost adjudecate la sursă pe 8 decembrie 2026. Când un cod nu a putut fi stabilit din dovezi, e înregistrat ca **necunoscut** și numărat 0,5, la jumătatea drumului între absent și prezent, iar noi raportăm cât s-ar mișca scorul dacă ar fi 0 sau 1. Pentru România șase coduri sunt necunoscute după adjudecarea umană: licența la S1 și S6, întârzierea la S2 și S6 și acoperirea la S1 și S2.

**Verificare umană (6 decembrie 2026).** Un membru al echipei a recodat orb cele 42 de coduri D1–D7 pentru România (sarcina E), fără să vadă codurile asistate de AI până la blocarea răspunsurilor: acord 71%, κ Cohen 0,63 (IÎ 95% 0,46–0,79). Cele 12 diferențe au fost verificate la sursă: codul asistat de AI era corect de 9 ori, omul o dată (pagina IGI chiar trimite la datele deschise, „Date deschise”, ceea ce a ridicat România de la 42,5 la 45,8), niciunul o dată, iar un caz e la limită. Față de codurile adjudecate, codarea asistată de AI a fost corectă la 39 din 42 (93%, IÎ 95% 81–97%), omul singur la 31 din 42 (74%). O verificare automată a legăturilor (`validare/verificare_automata_D7.py`) acoperă acum singura eroare cu efect. Codurile pe statistică (sarcina V) și cele pentru Bulgaria și Polonia (sarcina P) nu au fost încă verificate de un om. Apoi un al doilea membru al echipei a codat orb aceleași sarcini. Între cei doi oameni: acord 71,4% la cele 42 de coduri D1–D7 (κ 0,65, IÎ 95% 0,49–0,80, substanțial), 55,6% la verificările pe statistică (sarcina V, 108 itemi, κ 0,50) și 56,0% la codurile Bulgariei și Poloniei (sarcina P, 50 de itemi, κ 0,49), ambele moderate. Cele 82 de dezacorduri merg la adjudecare (`validare/rezultate/RAPORT_VALIDARE.md`).

### 3.4 Cum se calculează scorul

Patru reguli dau forma scorului.

- **Un defect contează într-o singură componentă.** Formatul și licența se judecă în D2, întârzierea în D3, dezagregările lipsă în D4, o descriere greșită în D5, o cifră diferită în D6 și găsirea în D7. Astfel aceeași problemă nu e penalizată de două ori.
- **Numitorul e mereu 6 statistici.** O statistică nepublicată primește 0 pe fiecare element, ca în ODIN, Open Data Inventory. Dacă s-ar număra doar statisticile publicate, încă o publicare slabă ar putea scădea scorul; cu numitor fix, a publica mai mult nu poate strica niciodată.
- **O publicare primește credit pentru ponderea populației pe care o acoperă.** Un fișier care acoperă 40% dintre solicitanți contează ca 40% dintr-o publicare. Dacă o publicare separată acoperă pe toată lumea, de exemplu un raport PDF sau un comunicat de presă, statistica primește valoarea mai bună dintre cele două.
- **Actualitatea depinde de cât de des ar trebui să apară o statistică.** Întârzierea e comparată cu o bază de 30 de zile pentru statisticile lunare, 45 pentru cele trimestriale și 90 pentru cele anuale. O publicare în limita unei baze primește 1, în limita a două ⅔, a trei ⅓, iar mai târziu 0. Actualitatea e jumătate acest scor de întârziere și jumătate regularitatea, adică ponderea publicărilor așteptate care au apărut efectiv în ultimele 24 de luni.

Fiecare componentă primește un scor de la 0 la 100, rotunjit la o zecimală. Indicatorii sunt mediile componentelor lor (I1 din D1 și D7; I2 din D2, D5 și D6; I3 din D3 și D4), iar scorul e media celor trei indicatori, deci fiecare indicator are aceeași greutate indiferent câte componente are. Scorul se citește în cele patru categorii IncNav, care sunt convenții, nu praguri calibrate: foarte ridicat de la 75, ridicat de la 50, scăzut de la 25 și foarte scăzut sub 25.

Protecția e tratată separat. Dacă tabelele publicate conțin celule de 1–4 persoane nerotunjite și nesuprimate, se ridică un **semnal „do no harm”** lângă D4. Semnalul nu intră niciodată în scor, pentru că mai multe date nu pot compensa riscul de a identifica oameni, iar suprimarea sau rotunjirea justificată nu e penalizată niciodată.

### 3.5 Cum se măsoară incertitudinea

Mai multe alegeri din metodă sunt ale noastre: ponderile egale ale indicatorilor, pragurile de întârziere, toleranțele de 2% și 5% din D6, valoarea codurilor parțiale și selecția statisticilor. Ca să vedem cât depinde scorul de ele, l-am recalculat de 20.000 de ori, variind de fiecare dată aceste alegeri la întâmplare, în limite rezonabile (o simulare Monte Carlo). **Intervalul de 90%** e domeniul în care a căzut scorul în 90% dintre rulări, iar **P(scor ≥ 50)** e ponderea rulărilor în care a atins categoria „ridicat”. O **analiză Sobol** împarte apoi variația scorului între sursele ei, ca să putem spune ce alegere contează cel mai mult. În final, am calculat scorul și cu două medii mai puțin îngăduitoare, media geometrică și indicele Mazziotta–Pareto, care penalizează profilurile inegale.

## 4. Ce publică România

Înainte de scor, merită văzut ce găsește efectiv un utilizator pentru fiecare statistică.

**S1 Cereri de azil.** IGI publică lunar un fișier Excel pe data.gov.ro (foaia „CA”) cu licență deschisă (CC BY 4.0), la circa 14 zile după sfârșitul lunii și fără goluri în ultimele 24 de luni. La prima vedere e o publicare excelentă. Problema e ce numără: foaia conține doar cererile cetățenilor ucraineni, 1.122 din 2.915 cereri, adică 38,5%, iar titlul nu spune asta (§8, constatarea 1). Totalul apare separat, într-un comunicat de presă IGI din 20.01.2026, la circa 20 de zile după sfârșitul anului, ca text și sub „Copyright”. Fișierul dă sexul și vârsta în clase nestandard, dar nu și cetățenia, localizarea sau dizabilitatea.

**S2 Decizii în primă instanță.** Deciziile apar doar în Evaluarea IGI 2024, un PDF creat pe 15.04.2025, la circa 105 zile după anul de referință. E o singură publicare din cele 8 trimestre pe care un utilizator ar trebui să le aștepte, fără licență deschisă și fără altă dezagregare decât rezultatul deciziei.

**S3 Cereri în curs.** IGI produce această statistică și o trimite la Eurostat (`migr_asypenctzm`), dar ea nu e publicată național. Un utilizator din România o poate afla doar de la Eurostat.

**S4 Stocul de protecție internațională.** Stocul apare o singură dată, ca cifră într-un comunicat de presă IGI din 17.07.2026: 4.634 de beneficiari de protecție internațională cu drept de ședere valabil la 7 iulie 2026. A fost publicat la 10 zile după data de referință, dar doar ca text, fără tabel, dezagregări sau licență deschisă.

**S5 Protecție temporară.** Fișierul Excel lunar (foaia „PT”) e deschis și publicat la timp, dar numără permisele emise, un flux, nu numărul persoanelor protejate în prezent. Stocul, 162.147, apare doar în Evaluarea IGI 2024, la circa 105 zile după an, adică o publicare din cele 24 de luni pe care un utilizator ar trebui să le aștepte.

**S6 Apatrizi.** INS publică o serie anuală în TEMPO (matricea POP105B, categoria „Apatrid”, 2014–2025, actualizată pe 19.10.2026), pe sexe și vârste; Recensământul 2021 adaugă dezagregarea pe județe (tabelul 1.18). Nu am putut confirma data publicării și licența seriei TEMPO, așa că ambele sunt codate ca necunoscute.

Tabelul rezumă aceste coduri.

| Statistica | Publicarea națională folosită | Structurat · licență deschisă | Populația acoperită | Întârziere · regularitate | Dezagregări publicate |
|---|---|---|---|---|---|
| S1 Cereri de azil | XLSX lunar IGI pe data.gov.ro (foaia CA); totalul anual într-un comunicat IGI | CC BY 4.0 în catalog, neconfirmat pe pagina fișierului: codat necunoscut (comunicatul: nu, „Copyright”) | măsurat 38,5% (doar cetățeni ucraineni, nespecificat): codat necunoscut | 14 zile · 24 din 24 de luni | sex da; vârstă în clase nestandard; cetățenie, localizare, dizabilitate nu |
| S2 Decizii în primă instanță | Evaluarea IGI 2024 (PDF) | nu · nu | nespecificată: codat necunoscut | PDF creat la circa 105 zile după an; data publicării și regularitatea neconfirmate: codate necunoscute | niciuna (doar rezultatul) |
| S3 Cereri în curs | niciuna (produsă: IGI o trimite la Eurostat, `migr_asypenctzm`) | – | – | – | – |
| S4 Stocul de protecție internațională | comunicatul IGI din 17.07.2026: 4.634 de beneficiari cu drept de ședere valabil la 7 iulie 2026, ca text | nu · nu | completă | 10 zile · 0,5 | niciuna |
| S5 Protecție temporară | XLSX lunar IGI (foaia PT) numără permisele emise, nu stocul; stocul apare doar în Evaluarea IGI 2024 (PDF, 162.147) | fișierul da · CC BY 4.0 | 0% din stoc în fișier | fișierul 14 zile; stocul circa 105 zile · 1 din 24 de luni | sex da; vârstă nestandard (fișierul) |
| S6 Apatrizi | INS TEMPO, matricea POP105B, categoria „Apatrid” (serie anuală 2014–2025, actualizată 19.10.2026); județul din Recensământul 2021, tabelul 1.18 | da · neverificată (necunoscută) | completă | întârziere necunoscută · regularitate 0,5 | sex, vârstă, județ |

Trei componente se codează o singură dată pentru toată țara, nu pe statistici.

La **metadate (D5)**, un element contează doar dacă e prezent și corect. Populația acoperită e codată „parțial” după adjudecarea umană, pentru că testele au arătat că fișierul de azil descrie o altă populație (H1). Conceptul e parțial, pentru că o numărătoare cumulativă e prezentată ca număr de beneficiari (H2). Perioada de referință, producătorul și data publicării sunt prezente și corecte, iar metoda nu e descrisă.

La **coerență (D6)** se fac șase comparații fixe cu Eurostat: cererile de azil, deciziile și protecția temporară, fiecare pentru 2024 și 2025. Cererile diferă cu +2,8% în 2024 și cu +1,3% în 2025. Deciziile diferă cu −2,8% în 2024 și nu au fost publicate pentru 2025. Protecția temporară diferă cu −9,8% în 2024, iar în 2025 ar trebui comparată o numărătoare cumulativă cu un stoc, ceea ce nu se poate.

La **găsire (D7)**, pagina de statistici a IGI trimite la seturile sale de pe portalul național (primul link, „Date deschise”), iar seturile sunt listate acolo. Legătura a fost codată inițial ca lipsă; verificarea umană din 6 decembrie 2026 a corectat-o. Nu există un calendar de publicare. Site-ul IGI a dat erori 502 intermitente, dar a răspuns la reîncercare, așa că e codat stabil, ca și portalul.

## 5. Rezultatele

### 5.1 Scorul

Tabelul arată componentele, indicatorii și scorul României. Ca să vedem dacă metoda poate deosebi țările, am codat Bulgaria și Polonia la fel, cu aceeași fișă de codare.

| | România | Bulgaria* | Polonia* |
|---|---|---|---|
| D1 Disponibilitate | 75,0 | 75,0 | 100,0 |
| D2 Format și licență, ponderate cu acoperirea | 18,8 | 20,8 | 79,2 |
| D3 Actualitate, pe statistică, praguri după periodicitate | 33,7 | 45,1 | 53,5 |
| D4 Dezagregare, ponderată cu acoperirea | 15,0 | 36,3 | 41,7 |
| D5 Metadate, prezente și corecte | 66,7 | 58,3 | 83,3 |
| D6 Coerență, 6 comparații fixe | 33,3 | 91,7 | 91,7 |
| D7 Găsire | 80,0 | 60,0 | 80,0 |
| I1 · I2 · I3 | 77,5 · 39,6 · 24,4 | 67,5 · 56,9 · 40,7 | 90,0 · 84,7 · 47,6 |
| **Scorul (media celor 3 indicatori)** | **47,2, scăzut** | **55,0, scăzut** | **74,1, ridicat** |
| Interval 90% · P(scor ≥ 50) | 31,3–67,6 · 0,38 | 44,0–65,2 · 0,78 | 56,6–87,6 · 0,99 |
| Limitele pentru valorile necunoscute | 42,1–55,4 | 39,2–72,4 | 65,1–83,1 |

\* Coduri asistate de AI, codate apoi orb de doi oameni (sarcinile de laborator P și V) și adjudecate la sursă pe 8 decembrie 2026.

### 5.2 Cum s-a calculat scorul României

Fiecare valoare din tabel poate fi recalculată de mână din codurile din §4. Creditul unei statistici pe o proprietate e valoarea mai bună dintre publicarea principală ponderată cu acoperirea și o publicare completă separată.

| Componenta | Calculul | Valoarea |
|---|---|---|
| D1 | S1: comunicatul acoperă pe toată lumea, deci 1 · S2 0,5 (acoperire necunoscută) · S3 0 · S4 1 · S5 1 (stocul din PDF) · S6 1 → 4,5 / 6 | 75,0 |
| D2 | (format + licență) / 2: S1 0,5 (acoperire necunoscută) × (1 + 0,5 licență necunoscută) / 2 = 0,375 · S2 0 · S3 0 · S4 0 · S5 0 × 1 = 0 · S6 (1 + 0,5 necunoscut) / 2 = 0,75 → 1,125 / 6 | 18,8 |
| D3 | 0,5 × scorul de întârziere + 0,5 × regularitatea: S1 0,5 (comunicatul, iar fișierul la acoperirea 0,5) · S2 0,25 (acoperire, întârziere și regularitate necunoscute) · S3 0 · S4 0,75 (10 zile, anual → 1; regularitate 0,5) · S5 0,021 (stocul din PDF: 105 zile, lunar → 0; 1 din 24 de luni) · S6 0,5 (necunoscut) → 2,021 / 6 | 33,7 |
| D4 | ponderea dezagregărilor aplicabile: S1 0,3 × 0,5 (acoperire necunoscută) = 0,15 · S2 0 · S3 0 · S4 0 · S5 0 (fișierul acoperă 0% din stoc) · S6 0,75 (sex, vârstă, județ; fără dizabilitate) → 0,9 / 6 | 15,0 |
| D5 | populația 0,5 · conceptul 0,5 · perioada 1 · producătorul 1 · data 1 · metoda 0 → 4 / 6 | 66,7 |
| D6 | S1 2024 +2,8% → 0,5 · S1 2025 +1,3% → 1 · S2 2024 −2,8% → 0,5 · S2 2025 nepublicat → 0 · S5 2024 −9,8% → 0 · S5 2025 necomparabil → 0 → 2 / 6 | 33,3 |
| D7 | linkuri 1 · portal 1 · calendar 0 · site stabil 1 · portal stabil 1 → 4 / 5 | 80,0 |

Urmează indicatorii: I1 = (75,0 + 80,0) / 2 = 77,5, I2 = (18,8 + 66,7 + 33,3) / 3 = 39,6 și I3 = (33,7 + 15,0) / 2 = 24,4, deci scorul e (77,5 + 39,6 + 24,4) / 3 = 47,2. Din componentele nerotunjite, I3 ar fi 24,3, iar scorul 47,1.

### 5.3 De ce România are un scor scăzut

Profilul spune povestea mai bine decât scorul. Disponibilitatea e bună: cinci din șase statistici au o publicare națională, iar acoperirea uneia (deciziile) a rămas necunoscută, deci D1 e 75,0. Aproape tot ce urmează e slab. Deciziile apar doar într-un PDF anual, fără dată de publicare sau regularitate confirmate. Apatrizii apar o dată pe an în INS TEMPO (POP105B), fără o dată de publicare confirmată. Puține statistici au dezagregări. Fișierul structurat de azil conține doar ucraineni (38,5% dintre solicitanți) fără să spună asta, deci acoperirea lui e codată necunoscută, iar fișierul de protecție temporară numără permisele emise, nu numărul persoanelor protejate acum. Pentru că metoda creditează o publicare doar cu ponderea populației pe care o acoperă efectiv, aceste două fișiere deschise, care arată bine pe hârtie, contează puțin. Actualitatea și detaliul (I3, 24,4) e indicatorul cel mai slab.

### 5.4 Cât de sigur e rezultatul

Circa 80% din varianța scorului României vine din felul în care sunt ponderați cei trei indicatori (indicele Sobol total 0,81). Cele șase coduri necunoscute explică 12%, alegerea statisticilor încă 6%, iar pragurile de întârziere nu explică nimic. Cu alte cuvinte, incertitudinea vine mai ales dintr-o alegere normativă, ponderile, și puțin din dovezi. Categoria e destul de stabilă: România rămâne sub 50 în circa trei rulări din cinci (62%; P(scor ≥ 50) = 0,38), iar cele două medii mai puțin îngăduitoare o țin și ele la „scăzut”, cu 42,1 pentru media geometrică și 36,6 pentru indicele Mazziotta–Pareto. Cele șase coduri necunoscute mută scorul între 42,1 și 55,4. Categoria e deci probabilă, dar nu sigură.

### 5.5 Comparația cu Bulgaria și Polonia

Comparația folosește aceleași 20.000 de scenarii simulate pentru toate trei țările. Polonia e peste România cu 26,5 puncte (interval 90% de la 15,2 la 39,3), iar România e sub Bulgaria cu 7,5 (de la −17,6 la 5,4). Polonia e deci clar peste ambele, iar Bulgaria e înaintea României, dar nu sigur. Ordinea Polonia, Bulgaria, România rămâne aceeași la toate felurile de medie încercate. E un test al capacității metodei de a deosebi țările, nu un clasament.

### 5.6 Lângă scor: diagnosticul și protecția

Diagnosticul explică unde sunt golurile. Când aceleași 13 statistici sunt judecate prin canalul național (site-urile și fișierele instituțiilor românești), obțin 49; prin canalul internațional (Eurostat, UNHCR) obțin 66. Diferența e de 17 puncte, și între 15 și 41 în rulările de sensibilitate (`analysis/v2/diagnostic_channel_RO.json`). Un utilizator află deci mai multe despre România de la Eurostat și UNHCR decât din surse românești. La fel și cu microdatele de anchetă: UNHCR Microdata Library listează 16 seturi despre refugiații din România (2022–2024, toate cu acces licențiat), și niciunul nu vine de la o instituție publică română (`cod/registru_surse.md`, citit pe 8 decembrie 2026). Niciuna dintre cele 8 statistici publicate național nu e disponibilă în ucraineană sau engleză (diagnosticul C5).

Semnalul „do no harm” e ridicat: 34 dintre cele 42 de celule nenule din foaia de azil IGI conțin 1–4 persoane (81%, IÎ 95% 67–90%), fără rotunjire sau suprimare.

## 6. Disponibilitatea datelor

Tabelul de mai jos rezumă ce publică canalele naționale ale României, iar paragraful de după el explică ce înseamnă asta pentru un utilizator.

| Ce | Constatarea | Sursa |
|---|---|---|
| Statistici de bază publicate național | 5 din 6 (S1, S2, S4, S5, S6); S4 doar ca o cifră într-un comunicat IGI (17.07.2026) | `analysis/v2/coduri_v2.json` |
| Produse, dar nepublicate | 1 (S3, cererile în curs), transmisă la Eurostat | Eurostat `migr_asypenctzm` |
| Publicate ca date structurate | 3 din 6 | fișa de codare |
| Publicări structurate care acoperă întreaga populație | 33,3%: foaia de azil acoperă doar ucrainenii, iar foaia de protecție temporară numără permise, nu stocul | `rezultate_v2.json → diagnostice_v2` |
| Licență deschisă declarată | 2 din 3 verificate (data.gov.ro CC-BY-4.0); licența INS TEMPO (S6) nu e verificată; site-ul IGI spune doar „Copyright” | catalogul CKAN, paginile arhivate |
| Refolosibile fără muncă manuală | 0 din 3 fișiere structurate. Seria IGI e împărțită în 156 de fișiere, fiecare foaie are două tabele alăturate, iar tabelul recensământului (S6 pe județe) are un titlu și rânduri goale deasupra antetului. | test de citire cu `pandas` |
| Disponibile în ucraineană sau engleză | 0 din 8 statistici publicate național | diagnosticul C5 |

În România, disponibilitatea e mai mult o problemă de formă decât de existență. Cinci din șase statistici sunt publicate într-o formă sau alta, iar a șasea e produsă și trimisă la Eurostat. Dar doar trei pot fi citite de calculator, niciunul dintre fișierele structurate nu poate fi citit de un program fără curățare manuală, iar doar o treime dintre publicările structurate acoperă populația pe care par să o descrie. Un cercetător care ar vrea seria lunară a cererilor de azil ar trebui să descarce 156 de fișiere și să separe cele două tabele din fiecare foaie, iar apoi ar afla că fișierele numără o singură cetățenie.

## 7. Fezabilitatea

Pilotul arată că metoda poate fi aplicată doar cu dovezi publice. Fiecare componentă are o parte pe care o poate face un script și o parte care cere o persoană, cum arată tabelul.

| Componenta | Se poate automatiza | Cere o persoană | Pilotul României |
|---|---|---|---|
| D1 Disponibilitate | inventarele portalurilor (API CKAN); dovada producției prin Eurostat | PDF-urile și site-urile naționale | codată pentru toate cele 6 statistici |
| D2 Format și licență | formatele fișierelor din catalogul portalului | declarațiile de licență de pe site-urile producătorilor | 1 necunoscut (licența S6, INS TEMPO) |
| D3 Actualitate | datele de publicare ale seriilor de pe portal (CKAN `metadata_created`) | datele rapoartelor PDF | măsurată pentru toate statisticile publicate, cu excepția S6 (data publicării necunoscută) |
| D4 Dezagregare | antetele fișierelor structurate | dezagregările din PDF-uri | codată pe statistică × dezagregare |
| D5 Metadate | prezența câmpurilor | dacă sunt *corecte* (cere o referință) | 2 erori găsite prin teste (H1, H2) |
| D6 Coerență | comparația cu Eurostat (SDMX) | ce cifră națională corespunde cărui concept | 6 din 6 comparații codate |
| D7 Găsire | stabilitatea (verificări HTTP repetate) | linkurile și calendarele de pe paginile producătorilor | codată |

Toate dovezile sunt publice și nu cer autentificare. În piloturile pentru Bulgaria și Polonia, un codor a avut nevoie de circa 2,5–4 ore pe țară, mai mult pentru o limbă pe care nu o citește. Părțile automatizabile din D1, D2, D3 și D5 au rulat și pe 31 de țări, prin portalul european de date, fără costuri (§8, constatarea 12), ceea ce face posibilă o primă triere pentru toată Europa.

Două condiții limitează fezabilitatea. Prima: codurile cele mai informative, de exemplu dacă metadatele sunt *corecte*, cer o referință și judecata unei persoane; aici e nevoie de doi codori și de o măsură a acordului dintre ei. A doua: în afara UE nu există Eurostat, deci D6 are nevoie de o altă referință externă, de exemplu UNHCR; testul nostru arată că verificările interne singure dau alarme false la fiecare control negativ.

## 8. Ce au găsit testele

Codarea a fost însoțită de teste statistice, pentru că mai multe coduri depind de afirmații care trebuie demonstrate, nu presupuse. Au rezultat douăsprezece constatări, fiecare susținută de un test sau de o numărătoare pe care o poate reproduce oricine.

**1. O subpopulație nedocumentată.** Foaia lunară de date deschise a IGI despre cererile de azil se potrivește cu cifra Eurostat pentru *cetățenii ucraineni* în 20 din 22 de luni, și cu totalul doar în 2 (McNemar exact, unilateral p = 6,1·10⁻⁵, bilateral 1,2·10⁻⁴, p_Holm = 3,0·10⁻⁴). Concordanța e 0,99 cu ucrainenii și 0,79 cu totalul (CCC). Am ales direcția testului după ce am văzut datele, deci testul e post-hoc. Raportul IGI pe 2025 confirmă constatarea: menționează „37 de cereri ale cetățenilor ucraineni”, exact suma celor douăsprezece fișiere. Citit ca total, fișierul subestimează anul 2025 cu 97% și luna octombrie 2026 cu 44%. Pe scurt, un fișier care pare să dea numărul total de cereri de azil numără de fapt doar solicitanții ucraineni, iar nimic din el nu spune asta.

**2. Acoperirea se schimbă pentru o vreme, fără anunț.** În iulie–august 2026 aceeași foaie urmează totalul, apoi revine la ucraineni în septembrie și octombrie. PELT, un algoritm care găsește punctele în care o serie se schimbă, detectează singur schimbarea din iulie, iar rezultatul e stabil pentru penalizări de la 0,5× la 2×. Un singur punct de schimbare face însă episodul să pară permanent; un model cu o fereastră temporară îl descrie exact (auditul din 28.11.2026, A1).

**3. O cifră, două definiții.** IGI descrie valoarea protecției temporare din decembrie 2025 (201.890) ca permise emise din 2022, adică o numărătoare cumulativă. Eurostat o publică drept stoc la sfârșit de lună. În 2024 cele două surse diferă cu 9,8% (162.147 față de 179.735). Diferența contează: un stoc numără persoanele protejate la o dată, iar o numărătoare cumulativă adună toate permisele emise vreodată, inclusiv pentru persoane care au plecat între timp.

Am testat dacă seria e într-adevăr cumulativă și am **respins** ipoteza. Dacă ar fi un total cumulat al permiselor, creșterea fiecărei luni ar fi egală cu permisele acordate în acea lună. Regresia OLS ΔStoc = a + b·Acordări dă a = −419 (IÎ 95% de la −569 la −269) și b = 1,02, iar testul comun pentru a = 0 și b = 1 dă F(2, 52) = 25,8, p = 1,7·10⁻⁸, robust la erori HAC. Din identitatea stoc–flux, datele agregate identifică doar G − ΔS ≈ 419 − 0,02·G pe lună: ieșiri nete după revizuiri și ajustări, nu plecări propriu-zise. Raportul dintre stoc și acordările cumulate (0,93) e peste cel al 87% dintre țări; nu îl numim retenție, pentru că nu sunt urmărite persoane. Stocul nu a scăzut în 54 de luni. Sub un model binomial comun pare rar (p = 0,001), dar nu și sub un model beta-binomial care permite țărilor să difere (P = 0,13), deci îl tratăm ca exploratoriu. Într-o grupare a 31 de țări (KMeans k = 3, silhouette 0,48), România stă alături de Ungaria și Grecia. Concluzia noastră: e un conflict de definiții, nu o eroare în date.

**4. Apatridia: trei cifre oficiale.** Recensământul 2021 publică 61 de apatrizi, autodeclarați, cu celulele mici suprimate. Statisticile de populație pe care INS le trimite la Eurostat arată 297 la 1 ianuarie 2022 (între 268 și 319 pe an din 2015), iar aceeași serie e publicată în TEMPO (matricea POP105B), pe care am ratat-o până la verificarea surselor din 3 decembrie 2026. UNHCR raportează 316 pentru 2021. Nicio metadată nu explică diferențele, iar IROSS avertizează că recensămintele bazate pe autodeclarare subestimează apatridia.

**5. Totalurile anuale diferă mai mult decât permite rotunjirea.** Totalurile anuale de azil ale IGI și Eurostat diferă cu +57 (2023) și +67 (2024). Ambele diferențe sunt mai mari decât poate produce rotunjirea. Cu valori întregi rotunjite la cel mai apropiat multiplu de 5, fiecare lună e deplasată cu cel mult 2, deci un an cu cel mult ±24 (±30 în aproximarea continuă). E o limită aritmetică, nu o probabilitate; testul z inițial (z = 11–13) e păstrat ca analiză istorică. Metadatele Eurostat explică direcția diferenței, pentru că sunt excluse cazurile Dublin, dar nu și mărimea ei. UNHCR diferă din nou, cu până la −7,4%.

**6. Tabelele publicate nu se adună.** Fiecare valoare Eurostat e rotunjită la 5. De aceea părțile pe cetățenii diferă de total în 95% dintre luni (cu până la 35 de persoane), grupele de vârstă în 40% dintre celule și categoriile de sex în 22%. Metadatele seturilor de date Eurostat (ESMS) spun că „Data are rounded to the nearest 5”. În metadatele pe care le-am verificat (paginile ESMS ale seturilor de date de azil folosite aici) nu e menționată consecința, anume că părțile pot să nu se adune la totaluri.

**7. Celule mici publicate fără protecție.** În foaia lunară de azil a IGI, 81% dintre celulele nenule conțin 1–4 persoane (IÎ Wilson 95% 67–90%). Recensământul, în schimb, suprimă 387 de celule mici cu „*”.

**8. Mai regulat, dar nu mai rapid.** Fișierele lunare nu sunt publicate semnificativ mai repede decât fișierele săptămânale de dinainte (Mann–Whitney p = 0,27, Cliff's δ = 0,08). Regularitatea pare mai bună (27/27 de luni față de 83/97 de săptămâni, Fisher p = 0,026), dar nu și după corecția Holm, care ajustează valorile p pentru că am rulat 8 teste împreună (p_Holm = 0,077). Un rezultat nesemnificativ nu dovedește că cele două sunt egale: diferența de întârziere e de 7 zile, cu un IÎ 95% prin bootstrap pe loturi de la −8 la +18.

**9. Greu de găsit.** În 12 căutări realiste pe data.gov.ro, rangul reciproc mediu (MRR) e 0,38. MRR face media lui 1 împărțit la poziția primului rezultat util, deci 1 ar însemna că statisticile IGI apar mereu primele, iar 0,5 că apar pe locul doi. O căutare după „refugiați” întoarce 482 de rezultate, dar nicio statistică IGI în primele 50, „solicitanți azil” nu întoarce niciuna, iar „apatrizi” nu găsește nimic. În 116 documente (3.654 de pagini), **data.gov.ro e citat de 0 ori**.

**10. Totalurile principale se potrivesc, dar cifrele sunt împrăștiate.** Auditul nostru NLP, o extragere automată a cifrelor din textul rapoartelor, a extras 103 cifre. Toate cele 10 care pot fi comparate cu Eurostat sunt la cel mult 5% de el. Dintre celelalte, 49 descriu un subgrup sau altă țară, iar 28 o perioadă parțială sau niciun an, de obicei fără un total alături. O verificare manuală a 40 de cazuri a dat o precizie a valorii de 85% (IÎ 71–93%) și un acord de 97,5% asupra deciziei de audit. Se aplică două rezerve: eșantionul a fost codat cu un set preliminar de reguli, iar al doilea codor a fost asistat de AI. Clasele sunt și foarte dezechilibrate (28 din 40 „necomparabil”), așa că raportăm și acuratețea echilibrată (0,99) și PABAK (0,75 pentru corectitudinea valorii, κ = 0,25). O nouă verificare umană pe regulile curente e încă de făcut.

**11. Documentele de politici rareori spun de unde vin cifrele lor.** Patru documente naționale de politici conțin 24 de afirmații statistice despre persoanele strămutate și apatrizi. Doar 4 numesc o sursă (IGI 3, Eurostat 1), iar niciuna nu citează INS. Am **retras** o constatare anterioară, potrivit căreia atribuirea surselor ar fi scăzut de la 56% la 8% între cele două strategii: o a doua codare a arătat că regula numărase „Responsabil: MAI prin IGI” drept sursă (κ = 0).

**12. Partea de triere se extinde fără costuri.** Am rulat părțile automatizabile din D1, D2, D3 și D5 pe 31 de țări, prin data.europa.eu. România e a 2-a la volum (424 de seturi de date) și a 6-a la acoperire, dar a 4-a de la coadă din 21 la calitatea metadatelor: 12% dintre seturile ei sunt evaluate „good” de MQA, evaluarea calității metadatelor făcută de portal, față de o mediană de 92%. În plus, 38% dintre seturile sale sunt evidențe operaționale, de exemplu centre de tranzit și plăți, iar institutul de statistică nu publică niciunul dintre ele. În 10 dintre cele 31 de țări, institutul de statistică o face.

Testele formează o familie de opt, ajustate împreună cu corecția Holm. O valoare p e probabilitatea de a vedea un tipar cel puțin la fel de puternic dacă ar fi doar întâmplare; valorile sub 0,05 sunt citite, prin convenție, ca dovadă, iar corecția Holm face fiecare test mai strict, pentru că au fost rulate mai multe. Am formulat H1 după ce am văzut datele, deci e un test post-hoc: valoarea lui p descrie cât de puternic e tiparul, nu o confirmare înregistrată dinainte. Celelalte teste verifică afirmații făcute înainte de testare. H1–H6 testează fapte despre datele publicate și nu depind de metoda de scor.

| | Ipoteza | Testul | Efectul | p (Holm) | Verdictul |
|---|---|---|---|---|---|
| H1 | Foaia de azil = doar ucraineni | McNemar exact (unilateral); Wilcoxon | 20/22 de luni se potrivesc cu ucrainenii; MAE 6,2 față de 81,8; excepție temporară iul.–aug. 2026 | 3,0·10⁻⁴; 1,6·10⁻⁴ | Susținută (post-hoc) |
| H2 | Stocul PT nu scade niciodată, spre deosebire de alte țări | binomial exact față de rata comună; beta-binomial | 0/54 scăderi față de 12% în altă parte | 4,0·10⁻³ (beta-binomial P = 0,13) | Exploratorie; nu e pur cumulativ (testul comun p = 1,7·10⁻⁸) |
| H3a | Fișierele lunare sunt mai rapide | Mann–Whitney, Hodges–Lehmann; bootstrap pe loturi | mediana 17 față de 24 de zile; δ = 0,08 | 0,53 | Neconcludentă |
| H3b | Fișierele lunare sunt mai regulate | Fisher exact | 27/27 față de 83/97 | 0,077 | Nesemnificativă după Holm |
| H4 | IGI ≠ Eurostat peste rotunjire (2024) | limita deterministă de rotunjire (testul z, istoric) | +67 > limita ±24 | – (aritmetic) | Susținută |
| H5 | Celule mici neprotejate | Wilson; Fisher CA față de PT | 81% dintre celulele de azil nenule | binomialul față de 0 nu are sens | Susținută descriptiv (semnal de triere) |
| H6 | Atribuirea surselor a scăzut (Data Use) | Fisher; IÎ Newcombe | regula inițială invalidă (κ = 0); regula corectată: 0/1 → 3/15 | 1,0 | **Retrasă** |
| H7 | Ce determină scorul | Monte Carlo (20.000 de extrageri); indici Sobol | efectul total al ponderilor 0,81, codurile necunoscute 0,12, alegerea statisticilor 0,06, pragurile de întârziere 0,00; P(scor ≥ 50) = 0,38 | – | Descriptivă |

## 9. Analize de sprijin

### 9.1 Cine se află în spatele statisticilor

Analiza exploratorie nu intră în scor. Ea descrie populația din spatele statisticilor, ceea ce ajută la citirea indicatorilor: o dezagregare contează mai mult când populația se schimbă repede. Termenii statistici sunt explicați în glosar (§14).

| | Tema | Rezultatul |
|---|---|---|
| E1 | Volumul | 27.775 de cereri din ianuarie 2022 până în octombrie 2026. Pe ani: 12.360, 10.100, 2.400, 1.185 și 1.730 (2026, zece luni). Vârful a fost în martie 2022 (4.315). |
| E2 | Compoziția | S-a schimbat puternic în timp (χ² = 12.054, df = 40, Cramér's V = 0,33). Concentrarea (HHI) a urcat de la 0,15 la 0,40 în 2026, iar numărul cetățeniilor a scăzut de la 43 la 22. |
| E3 | Sex și vârstă | Ponderile femeilor (11–32%) și ale minorilor (9–30%) variază odată cu amestecul de cetățenii (Cochran–Armitage p < 10⁻⁵). Fără dezagregarea pe cetățenie, schimbările ponderilor pe sex și vârstă sunt deci greu de interpretat. |
| E5 | Recunoașterea | Rata brută a crescut de la circa 20% la circa 50%, dar în interiorul cetățeniilor **nu există tendință**: un GLM cvasi-binomial pe toate cele 19 cetățenii cu ≥100 de decizii dă OR = 1,00 pe an (IÎ 95% 0,97–1,04, p = 0,89). Creșterea vine **în principal** din compoziție: o descompunere Kitagawa 2022→2025 atribuie compoziției 0,23 din creșterea de 0,29 puncte (78%) și ratelor mai mari în interiorul cetățeniilor 0,07 (IÎ 95% 0,04–0,09), deci un coeficient al anului nesemnificativ în GLM nu înseamnă că toată schimbarea vine din compoziție. Cetățenia contează cel mai mult (V = 0,72): 0% pentru Bangladesh și Nepal, 90% pentru Palestina. |
| E6 | Cererile în curs | Restanța raportată la intrări a crescut de la 0,8 la 2,6 luni (Kendall τ = 0,66, p = 7·10⁻¹²). |
| E8 | Sezonalitatea | Nu s-a detectat un tipar sezonier clar al cererilor (forța sezonieră STL 0,14; Kruskal–Wallis p = 0,73), cu puțini ani și putere limitată. E vorba de numărul cererilor; întârzierile de publicare nu au fost modelate în funcție de volumul de muncă. |

Rezultatul despre recunoaștere (E5) arată bine de ce dezagregările își au locul în metodă. Fără dezagregarea pe cetățenie, un cititor ar trage concluzia că recunoașterea a crescut; cu ea, se vede că schimbarea vine în principal din cine a cerut azil.

### 9.2 Machine learning

Am folosit machine learning acolo unde poate face o treabă pe care un om ar face-o prost la scară mare: urmărirea seriilor publicate pentru schimbări tăcute.

| | Metoda | Rezultatul | Folosul pentru IncNav |
|---|---|---|---|
| M1 | PELT pe log-distanța față de două referințe | O singură ruptură, iulie 2026 | **Monitorizarea automată** a seriilor publicate pentru schimbări de acoperire nedocumentate (D5, D6) |
| M2 | Isolation Forest + scor z robust | 8 luni semnalate de ambele (κ = 0,69) | O listă de luni care ar trebui să aibă o notă explicativă |
| M3 | KMeans, Ward, PCA, stabilitate bootstrap pe 31 de țări | România e neobișnuită, dar nu unică | Compararea comportamentului de raportare între țări |
| M4 | PELT pe cereri | 4 regimuri: ≈910, 201, 85 și 440 pe lună | Context; fiecare ruptură merită o notă de publicare |

### 9.3 Text mining

Corpusul are 116 documente, 3.654 de pagini și 1,3 milioane de cuvinte (83 de documente în engleză, 33 în română). Pentru auditul afirmațiilor am folosit extragere pe bază de reguli, un clasificator de domeniu, atribuirea anului și filtrarea notelor de subsol. Prima rulare, fără filtre, a semnalat zeci de false „incoerențe”. Când le-am verificat de mână, s-au dovedit subgrupuri, alte țări sau numere din note de subsol, iar clasificatorul construit ca răspuns face acum parte din metodă.

Amprenta citărilor e mică. data.gov.ro e citat de 0 ori. Eurostat apare în 11 din cele 116 documente și niciodată în cele ale IGI, iar INS apare în 8, mai ales rapoarte despre educație și muncă. Am rulat și modelarea de teme NMF pe TF-IDF, cu 8 teme pe limbă; o temă în română e reținută pentru că e formată din nume de persoane, deci raportăm 7 (stabilitatea între semințe aleatoare 0,91–0,97, exploratoriu). Documentele de politici se concentrează pe finanțare și planuri de acțiune, nu pe indicatori statistici.

### 9.4 Măsoară indicatorii ce pretind?

Am făcut o verificare exploratorie a validității convergente și discriminante pe 30 de țări (`analysis/validitate.py`). Am corelat scorul nostru automat pe țări, media componentelor D1, D2, D3 și D5 calculate din portaluri, cu indicatorii de performanță statistică ai Băncii Mondiale (SPI) pentru 2024.

| Pilonul SPI | ρ Spearman cu scorul IncNav | IÎ bootstrap 95% |
|---|---|---|
| Pilonul 2, servicii de date (convergent, așteptat) | −0,07 | de la −0,42 la 0,32 |
| SPI general | 0,31 | de la −0,07 la 0,63 |
| Pilonul 3, produse de date | 0,23 | de la −0,14 la 0,57 |
| Pilonul 4, surse de date (discriminant, așteptat) | 0,15 | de la −0,22 la 0,46 |

Rezultatul e neconcludent și îl raportăm ca atare. Scorurile SPI variază puțin între aceste 30 de țări europene (SPI general, abaterea standard 3,1), în timp ce scorul nostru merge de la 0 la 82 (abaterea standard 27,7). Nu am găsit o asociere clară între capacitatea statistică generală și scorul nostru; cu un domeniu atât de restrâns și n = 30, testul nu poate spune dacă această capacitate prezice cum sunt diseminate statisticile despre persoanele strămutate și apatrizi.

Niciun tip de validitate nu e demonstrat. Pilonul despre care ne așteptam să nu aibă legătură (sursele de date, ρ = 0,15) nu e clar mai slab decât cel despre care ne așteptam să aibă (ρ = −0,07); toate intervalele includ zero și se suprapun. O parte din motiv e domeniul restrâns. O altă parte e că scorul între țări doar triază portalurile: Finlanda, Portugalia, Slovenia și Norvegia iau scoruri mici pentru că nimic nu e colectat în data.europa.eu, deși pot publica pe propriile site-uri. De aceea folosim scorul automat între țări doar pentru **triere** și păstrăm codarea manuală, ca în pilotul României, pentru evaluarea propriu-zisă.

## 10. Ce ar putea face România

Un scor e util doar dacă indică acțiuni concrete. Am aplicat fiecare propunere pe codurile reale ale României și am recalculat rezultatul cu același motor. Tabelul dă valoarea Shapley exactă a fiecărei propuneri (`analysis/incnav_x/results/twin.json`), adică aportul ei mediu peste toate ordinile în care ar putea fi adoptate propunerile. Valorile se adună la 52,8 = 100 − 47,2. Sunt simulări pe modelul de codare, nu efecte cauzale. Luate în ordinea de pe pagina de politici, scorul urcă de la 47,2 la 84,6 după primele 12 propuneri, la 92,9 după 14 și la 100 după 18.

| # | Cine | Propunerea | Tipul | Shapley (puncte) |
|---|---|---|---|---|
| 1 | IGI | Stocul de protecție temporară ca date deschise, etichetat drept stoc | publicare | +10,08 |
| 2 | IGI | Cererile de azil în curs | publicare | +8,80 |
| 3 | IGI | Decizii în primă instanță trimestriale, structurate, pe cetățenii | publicare | +7,81 |
| 4 | IGI | Cererile de azil pentru toate cetățeniile, cu vârsta | publicare | +4,00 |
| 5 | IGI | Calendar de publicare | publicare | +3,33 |
| 6 | IGI | Toate tabelele pe sexe și clase standard de vârstă | publicare | +2,71 |
| 7 | IGI | Dezagregarea pe dizabilitate (Washington Group) | **colectare nouă** | +2,64 |
| 8 | IGI | Stocul beneficiarilor de protecție internațională | publicare | +2,54 |
| 9 | IGI | Dezagregarea pe județe | tabulare nouă | +1,94 |
| 10 | IGI | Populația și definițiile declarate corect în fiecare fișier | publicare | +1,85 |
| 11 | IGI | Note metodologice | publicare | +1,85 |
| 12 | INS | Apatrizi: licență deschisă și o publicare anuală la zi | publicare | +1,84 |
| 13 | IGI | Decizii reconciliate cu Eurostat | publicare | +1,39 |
| 14 | IGI | Cererile în curs și stocurile pe cetățenii | tabulare nouă | +1,11 |
| 15 | IGI | Cereri reconciliate cu Eurostat | publicare | +0,92 |
| 16 | IGI | Linkuri directe de pe pagina de statistici spre fișiere | deja existent | 0 |
| 17 | IGI | Pagini de statistici stabile | deja existent | 0 |
| 18 | INS | Apatrizi pe vârste | deja existent | 0 |
| ! | IGI | Protecția celulelor mici (rotunjire la 5, suprimare secundară) | publicare | 0 (elimină semnalul) |
| – | IGI, INS | Rezumate și metadate în ucraineană și engleză | publicare | 0 (diagnosticul C5) |

Majoritatea propunerilor nu au nevoie de date noi. Una singură cere o colectare nouă, dezagregarea pe dizabilitate. Două sunt tabulări noi ale unor date pe care instituțiile le au deja, iar trei există deja (0 puncte). Toate celelalte publică, documentează sau leagă date care există deja, iar majoritatea acestor date ajung deja la Eurostat. Dezagregările pe județ, dizabilitate, sex și vârstă cresc riscul de dezvăluire modelat, așa că protecția celulelor mici ar trebui să vină prima.

## 11. Ce a schimbat pilotul în metodă

Pilotul nu a fost doar un test: mai multe lucruri găsite în România au schimbat metoda însăși. Tabelul arată fiecare dovadă și schimbarea la care a dus.

| Dovada din pilot | Cum răspunde metoda |
|---|---|
| Un fișier structurat acoperă tăcut o subpopulație (H1, M1) | D5 notează populația și conceptul ca *corecte*, nu doar prezente; fiecare publicare e creditată cu ponderea populației acoperite (aici fișierul nu o spune, deci acoperirea e codată necunoscută; `CODEBOOK.md` §0) |
| Aceeași cifră are două definiții (H2, E10) | Conceptul în D5 = parțial; comparația D6 primește 0 ca „necomparabil”, nu ca eroare |
| Celule mici publicate neprotejat (H5) | Semnalul „do no harm” lângă D4, în afara scorului; suprimarea justificată nu e penalizată niciodată |
| Dizabilitatea e numită în Task Outline | D4 are 5 dezagregări |
| INS publică apatrizii (TEMPO POP105B; Recensământul 2021 pe județe) | INS e numărat drept canal național pentru S6 |
| S3 ajunge la Eurostat, dar nu e publicată național | D1 o numără ca gol de diseminare; diagnosticul separă „produsă, dar nepublicată” |
| Statisticile anuale judecate după un prag lunar | Pragurile D3 după periodicitatea legală (30/45/90 de zile) |
| Site-ul IGI accesibil doar la reîncercare | În D7, site stabil = parțial, nu 0 |
| Nepotrivirea vocabularului de căutare (MRR 0,38) | Păstrată ca diagnostic, fără scor: rezultatele căutărilor nu sunt reproductibile |
| Cifre fragmentate în documente (NLP) | Auditul afirmațiilor rămâne diagnostic; D6 folosește 6 comparații fixe, ca să poată fi reprodus |
| Volum ≠ acoperire (31 de țări) | Acoperirea se numără pe statisticile de bază, niciodată pe numărul de seturi de date |
| Tabelele nu se adună (E9) | Raportat ca constatare; fără scor, pentru că rotunjirea e o măsură de protecție |

Unele dintre primele noastre afirmații nu au trecut testele, iar retragerea lor face parte din metodă. Am spus întâi că **seria de protecție temporară e cumulativă**; testul comun respinge o serie pur cumulativă (p = 1,7·10⁻⁸), iar datele arată ieșiri nete după revizuiri, nu plecări propriu-zise (H2). Am spus că **publicarea a devenit mai rapidă după 2024**; diferența nu e semnificativă (H3a). Am spus că **INS nu publică nimic** despre aceste populații, ceea ce era greșit: INS publică apatrizii, o dată pe an în TEMPO (POP105B) și la Recensământul 2021. Ne așteptam ca **PDF-urile naționale să fie mai puțin accesibile**, dar sunt la fel de bune sau mai bune la etichetare și limbă (Mann–Whitney p = 0,98).

Am afirmat și că **recunoașterea a crescut în interiorul cetățeniilor**. A fost un artefact al păstrării doar primelor 10 cetățenii și al unui model binomial supradispersat; cu toate cele 19 cetățenii și un model cvasi-binomial nu există tendință în interiorul cetățeniilor (OR 1,00, p = 0,89). În fine, am afirmat că **atribuirea surselor a scăzut între cele două strategii naționale**, de la 56% la 8%. Regula numărase „Responsabil: MAI prin IGI” drept sursă, cum a arătat a doua codare (κ = 0), așa că afirmația a fost retrasă (H6).

## 12. Limite și lucrări rămase

**Codarea.** Codurile pe statistici au fost extrase cu asistență AI, apoi codate orb de doi membri ai echipei (sarcina de laborator V, κ 0,50) și adjudecate la sursă pe 8 decembrie 2026. Acordul dintre cei doi oameni e doar moderat, deci valoarea exactă a scorului trebuie citită cu prudență, chiar dacă categoria e robustă. Unele coduri cer judecată: codurile parțiale sunt variate în Monte Carlo între 0,25 și 0,75, iar o a doua codare a eșantionului NLP, asistată de AI și nu făcută de o a doua persoană, dă Cohen's κ = 1,0 pentru an, 0,66 pentru decizia de audit și 0,25 pentru „valoare corectă”, un criteriu pe care cei doi codori l-au citit diferit. La H6, a doua codare a invalidat regula de atribuire (constatarea 11). Verificarea pe care o recomandăm rămâne un codor uman care lucrează pe eșantioane noi.

**Alegerile normative.** Pragurile de întârziere sunt convenții stabilite din periodicitățile legale. Ponderile indicatorilor sunt o alegere normativă și determină cea mai mare parte a incertitudinii (efectul total Sobol 0,75–0,81 pentru România și Polonia; pentru Bulgaria domină codurile necunoscute, 0,74). Selecția celor 6 statistici e tot a noastră și aduce circa 6% din incertitudine pentru România, după ponderi și codurile necunoscute; ar trebui revizuită de un statistician EGRISS sau UNHCR.

**Accesul la surse.** La prima descărcare a surselor (23–24 noiembrie 2026), site-ul IGI a răspuns HTTP 502 circa 15 minute (fișierele au fost luate la reîncercare și arhivate), iar adresa oficială INS TEMPO nu a răspuns: baza a mers doar pe portul 8077, iar valorile au fost citite manual; de aici cele două coduri S6 necunoscute. Opt surse de context au refuzat accesul automat; niciuna nu intră în scor. Un acces eșuat nu e codat niciodată 0.

**Reproductibil, dar restrictiv.** Regulile sunt deterministe, dovezile arhivate cu SHA-256 și sămânța fixată, deci aceeași foaie de codare dă mereu același scor. Prețul e că fiecare cod e pus manual, pe un instantaneu. Extinderea la multe țări sau actualizări dese ar cere extragere automată (scraping sau un model AI), iar asta face codurile probabiliste: fiecare ar avea o rată de eroare, de măsurat față de codarea umană și de raportat cu scorul. Ideal, adnotarea ar fi făcută sau verificată de specialiști UNHCR sau EGRISS.

**Datele.** Eșantioanele sunt mici: 22 de luni pentru H1, 27 de fișiere lunare și 4 ani pentru H4, de aceea am folosit teste exacte și neparametrice. Valorile Eurostat sunt rotunjite și pot fi revizuite după data accesării, deci rezultatele sunt valabile la data extragerii. Măsurile între țări depind de ce colectează fiecare țară în data.europa.eu, iar 8 țări nu au acolo niciun set de date potrivit. Recensământul măsoară apatridia prin autodeclarare, ceea ce diferă de conceptul IROSS.

**Întrebări pentru instituții.** Unele constatări au nevoie de un răspuns pe care îl pot da doar producătorii. IGI ar putea explica de ce foaia deschisă de azil acoperă doar cetățenii ucraineni și de ce iulie–august 2026 urmează totalul, dacă valoarea „cumulativă” (201.890) e gândită ca stoc și diferența din 2024 față de Eurostat. INS ar putea confirma data publicării și licența de reutilizare ale matricei TEMPO POP105B, ceea ce ar elimina două dintre cele șase coduri necunoscute.

**Transparența.** Extragerea NLP nu folosește modele lingvistice mari: regulile ei sunt publice și rulează offline. Separat, codurile pe statistici și a doua codare au fost asistate de AI, și spunem asta oriunde sunt folosite. Cetățenia ucraineană nu e folosită niciodată ca substitut al statutului de protecție.

## 13. Reproducerea analizei

Datele brute nu sunt în git; `data/team4/DATE_BRUTE.md` explică unde sunt și cum se obțin. Sămânța aleatoare e fixată la 2026, iar două rulări complete consecutive dau valori identice.

| Ce | Comanda (din rădăcina depozitului) | Rezultatul așteptat |
|---|---|---|
| Scorurile | `cd data/team4 && python analysis/v2/metodologie_v2.py` | România 47,2, Bulgaria 55,0, Polonia 74,1 în `analysis/v2/rezultate_v2.json` |
| Teste, EDA, ML, NLP, 31 de țări, validitate, accesibilitate | `bash data/team4/run_all.sh` | rezultatele în `data/team4/analysis/*/` |
| Aplicația | `python -m http.server 8765 --bind 127.0.0.1`, apoi deschideți http://127.0.0.1:8765/ | pagina Analiză (`pages/analiza.html`) arată analiza cu toate graficele |

Am testat cu Python 3.12.10 pe Windows 11; e nevoie de Python ≥ 3.9, iar pachetele sunt fixate în `data/team4/analysis/requirements.txt`. Fișierele cu grafice din `analysis/*/` au etichete în română, iar versiunea în engleză a raportului e `3_FULL_ANALYSIS_EN.md`. Ghidul complet pas cu pas, inclusiv aplicarea metodei pe altă țară, e documentația de replicare (`4_GHID_REPLICARE.md`).

| Partea | Scriptul | Rezultatele |
|---|---|---|
| Scoruri, diagnostice, Monte Carlo, Sobol | `analysis/v2/metodologie_v2.py` | `analysis/v2/` |
| Testele ipotezelor H1–H7 | `analysis/statistica.py` | `analysis/statistica/` |
| Analiza exploratorie E1–E10 | `analysis/eda.py` | `analysis/eda/` |
| Machine learning M1–M4 | `analysis/ml.py` | `analysis/ml/` |
| Text mining N1–N6 | `analysis/nlp.py` | `analysis/nlp/` |
| Testul de scalabilitate pe 31 de țări | `analysis/comparatie_tari.py` | `analysis/tari/` |
| Verificarea validității față de SPI | `analysis/validitate.py` | `analysis/validitate/` |
| Accesibilitatea PDF-urilor și găsirea pe portal | `analysis/accesibilitate.py` | `analysis/accesibilitate/` |
| Simularea propunerilor (Shapley) | `analysis/incnav_x/integrate.py` | `analysis/incnav_x/results/twin.json` |

## 14. Glosar

**Codurile folosite în raport**

| Codul | Înțelesul |
|---|---|
| S1–S6 (S7) | Statisticile de bază: S1 cererile de azil, S2 deciziile în primă instanță, S3 cererile de azil în curs, S4 stocul de protecție internațională, S5 protecția temporară, S6 apatrizii; S7 persoanele strămutate intern, doar unde o țară le are |
| D1–D7 | Componentele: D1 disponibilitate, D2 format și licență, D3 actualitate, D4 dezagregare, D5 metadate, D6 coerență, D7 găsire |
| I1–I3 | Indicatorii: I1 disponibilitate și găsire (D1, D7), I2 format deschis și documentat (D2, D5, D6), I3 actualitate și detaliu (D3, D4) |
| C1–C5 | Diagnosticul din afara scorului: C1–C4 compară canalul național cu cel internațional, C5 limbile |
| H1–H7 | Ipotezele testate (§8) |
| E1–E8, M1–M4, N1–N6 | Analizele exploratorii, de machine learning și de text mining |
| Sarcinile de laborator P, V, E | Verificări de făcut de două persoane în laboratorul nostru de validare umană: P codurile Bulgariei și Poloniei, V codurile României, E codarea D1–D7 |

**Instituții, surse și standarde**

| Termenul | Înțelesul |
|---|---|
| IGI | Inspectoratul General pentru Imigrări, autoritatea română pentru imigrație și azil |
| INS, TEMPO, POP105B | Institutul Național de Statistică; TEMPO e baza lui de date online; POP105B e unul dintre tabelele ei (populația după cetățenie) |
| data.gov.ro, CKAN | Portalul național de date deschise; CKAN e programul pe care rulează |
| Eurostat, UNHCR | Oficiul de statistică al Uniunii Europene; Agenția ONU pentru Refugiați |
| EGRISS | Grupul de experți pentru statistici despre refugiați, persoane strămutate intern și apatrizi, care a scris recomandările internaționale IRRS (refugiați), IROSS (apatrizi) și IRIS (persoane strămutate intern) |
| ODIN | Open Data Inventory, o evaluare a cât de deschise sunt statisticile naționale |
| SPI | Indicatorii de performanță statistică ai Băncii Mondiale |
| Reg. 862/2007 | Regulamentul UE privind statisticile despre migrație și protecție internațională, care stabilește cât de des trebuie produse cifrele |
| Protecție temporară | Statutul UE acordat persoanelor care fug de războiul din Ucraina |
| Stoc, flux, cumulativ | Un stoc numără persoanele la o dată; un flux numără evenimentele dintr-o perioadă (de exemplu cererile); o numărătoare cumulativă adună toate evenimentele de la o dată de început |
| Semnalul „do no harm” | Un avertisment, în afara scorului, că tabelele publicate au celule de 1–4 persoane care ar putea fi identificate |
| SDMX, MQA, SHA-256 | Un format standard de schimb al statisticilor; evaluarea calității metadatelor de pe data.europa.eu; o amprentă digitală care arată că un fișier nu s-a schimbat |

**Termeni statistici**

| Termenul | Înțelesul |
|---|---|
| Simulare Monte Carlo | Repetarea unui calcul de multe ori, cu intrări variate la întâmplare, ca să vedem cât se mișcă rezultatul |
| Interval de 90% | Domeniul în care cade rezultatul în 90% dintre rulările simulate |
| Indice Sobol | Ponderea din variația scorului care vine dintr-o sursă, de exemplu ponderile; 0,81 înseamnă 81% |
| Valoare Shapley | Câștigul mediu adus de o propunere peste toate ordinile în care ar putea fi adoptate propunerile |
| Valoare p, corecția Holm, post-hoc | Probabilitatea unui rezultat cel puțin la fel de puternic din întâmplare; o ajustare care face fiecare test mai strict când se rulează mai multe; o ipoteză formulată după ce au fost văzute datele |
| IÎ (interval de încredere) | Domeniul valorilor compatibile cu datele, aici la 95% |
| McNemar, Wilcoxon, Mann–Whitney, Fisher, Kruskal–Wallis, Cochran–Armitage | Teste standard care compară grupuri pereche sau independente fără a presupune o distribuție normală |
| CCC, MAE | Coeficientul de concordanță al lui Lin, acordul dintre două serii (1 = identice); eroarea absolută medie, distanța medie dintre ele |
| Cohen's κ, PABAK, acuratețe echilibrată | Măsuri ale acordului dintre doi codori peste întâmplare (1 = perfect, 0 = întâmplare), cu corecții pentru clase dezechilibrate |
| OLS, HAC | Regresia prin metoda celor mai mici pătrate; erori standard care rămân valide când erorile lunare sunt corelate |
| Binomial, beta-binomial | Modele pentru numărarea evenimentelor; beta-binomialul permite țărilor să difere |
| Cliff's δ, Hodges–Lehmann | Mărimea unei diferențe dintre două grupuri; o estimare a diferenței tipice |
| χ², Cramér's V, HHI | Un test de asociere; tăria ei de la 0 la 1; un indice de concentrare de la 0 (împrăștiat) la 1 (un singur grup) |
| GLM, OR, descompunerea Kitagawa | Un model de regresie pentru rate; raportul șanselor (1,00 = nicio schimbare); o metodă care împarte o schimbare în efectul compoziției și efectul ratelor |
| Kendall τ, STL | O măsură a tendinței; o metodă care separă tiparul sezonier al unei serii |
| PELT, Isolation Forest, KMeans, Ward, PCA, silhouette | Algoritmi care găsesc puncte de schimbare, luni neobișnuite și grupuri de țări asemănătoare; silhouette arată cât de bine sunt separate grupurile |
| MRR | Rangul reciproc mediu: media lui 1 împărțit la poziția primului rezultat util al căutării |
| NLP, TF-IDF, NMF | Prelucrarea automată a textului; un mod de a pondera cuvintele; o metodă care găsește teme în documente |
