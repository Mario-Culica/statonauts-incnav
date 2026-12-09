# IncNav-X: de la statistici publicate la incluziune statistică efectivă

**Prototip de cercetare · Statonauts (Team 4) · 1 decembrie 2026, versiunea a doua · extensie metodologică a dimensiunii Data Dissemination**

**Ce rămâne neschimbat:**
- Scorul principal al dimensiunii rămâne cel publicat: **România 47,2**, Bulgaria 55,0, Polonia 74,1.
- IncNav-X nu îl înlocuiește. Adaugă ce un scor static nu poate vedea.

> **Actualizare, 9 decembrie 2026 (coduri adjudecate de oameni).** IncNav-X a fost rulat din nou pe codurile adjudecate de doi membri ai echipei (8–9 dec. 2026). Valorile curente (`analysis/incnav_x/results/summary.json`): accesul modelat U — România 6,4, Bulgaria 11,2, Polonia 30,9; SII — România 62,4% (limite 62,4–79,2), Bulgaria 54,0% (54,0–89,0), Polonia 47,5% (47,5–81,2); pentru toate trei țările, blocajul dominant din lanțul de acces e acum actualitatea (T); decalajul de incluziune al României e 77,0 puncte. Geamănul digital, buget mediu: planul optim după acces e [1, 2, 4, 5, 7, 10, 13, 19] (S 81,3, U 68,8); buget redus [1, 4, 5, 13] (U 38,0); intervențiile cu cea mai mare valoare Shapley pentru U sunt 1, 5, 4, 13 și 7. Benchmark-urile și verificarea retrospectivă a observatorului nu au fost rulate din nou (au nevoie de instantaneul brut și de scikit-learn), iar cifrele detaliate de mai jos din acest document vin din rularea prototipului din 1 decembrie 2026: citește-le ca ilustrare a metodei, iar valorile de mai sus ca valori curente.

**Unde găsești totul:**
- Codul: `data/team4/analysis/incnav_x/`, documentat în `API.md`, cu dependențele în `requirements.txt`.
- Rezultatele: `results/`.
- Aplicația: `pages/incnavx.html`, cu 13 secțiuni.
- Demonstrația offline: `pages/incnavx_offline.html`.
- Testele: `tests/test_incnavx.py` (35 din 35 trec), plus testul end-to-end pe o copie curată (`results/e2e.json`).
- Reproducerea completă: `python data/team4/analysis/incnav_x/integrate.py`. Cu `--colectare`, interoghează și sursele live.

**Etichetele de statut:**

| Etichetă | Ce înseamnă |
|---|---|
| empiric | din dovezi arhivate |
| asistat de AI | coduri sau etichete pe care oamenii nu le-au verificat |
| simulat | scenarii calculate pe codurile reale |
| ipotetic | costuri, durate, risc |
| sintetic | țări și cazuri de test |
| în așteptarea validării | validare umană sau experimente cu utilizatori care nu s-au făcut încă |

**Niciun rezultat nu e încă validat de doi oameni.**

## 1. Teoria incluziunii statistice efective

**Teza:** a publica statistici nu înseamnă, automat, a include statistic o populație. O populație poate fi în bazele administrative și poate fi transmisă la Eurostat, dar să rămână invizibilă pentru cine caută cifrele acasă.

**Traseul:** Producție → Publicare (A) → Acoperire (Cov) → Găsire (F) → Acces (Acc) → Reutilizare (R) → Actualitate (T) → Interpretare corectă (C) → Incluziune efectivă.

**Delimitarea:**
- Producția ține de Data Production și e raportată separat.
- Utilizarea în politici ține de Data Use.
- Participarea ține de Meaningful Participation.

**Spațiul sarcinilor statistice** (`core.py`). O sarcină combină patru elemente:
- **statistica:** populația și conceptul;
- **nevoia:** totalul la zi, seria în timp (perioada), sexul, vârsta, cetățenia, județul (geografia) sau dizabilitatea;
- **profilul de utilizator,** cu patru caracteristici:
  - limba;
  - nivelul de competențe tehnice (scăzut, mediu, ridicat);
  - nevoia de reutilizare automată;
  - nevoile de accesibilitate;
- **cerința de confidențialitate,** pentru defalcările sensibile (cetățenie, vârstă, județ, dizabilitate) de pe statisticile lunare.

Profilurile sunt opt: cercetător, student, decident public, jurnalist, ONG local, utilizator fără competențe tehnice, persoană strămutată care nu vorbește limba, utilizator cu nevoi de accesibilitate. Ele descriu cerințe, nu populații reale.

**Modelul probabilistic condițional.** Fiecare etapă are o valoare v ∈ [0, 1] calculată din coduri (1 da, 0,5 parțial sau necunoscut, 0 nu), ponderată cu acoperirea, ca în scor.

> P(A ∩ Cov ∩ F ∩ Acc ∩ R ∩ T ∩ C) = P(A) · P(Cov | A) · P(F | A, Cov) · … · P(C | A, …, T)

- Probabilitățile condiționate se calculează empiric pe spațiul sarcinilor, ca rapoarte între sumele produselor cumulate. Nu presupunem independența etapelor.
- **Rezultatul pentru România:**
  - P_cond: A 0,66 · Cov 0,72 · F 0,50 · Acc 0,84 · R 0,84 · **T 0,16** · C 0,25;
  - blocajul dominant e actualitatea.
- **Ce NU sunt aceste valori:** probabilități calibrate pe oameni. Codurile D1–D7 nu sunt probabilități. Calibrarea vine din User Testing Lab (§5).

**Reprezentarea multistare.** Același model, citit ca lanț Markov absorbant: starea k trece în k+1 cu P_cond(k); altfel sarcina e absorbită în starea „blocat la k”. Pentru România, sarcinile se blochează astfel:

| Unde se blochează sarcina | Proporție |
|---|---|
| la publicare | 34,0% |
| la găsire | 24,4% |
| la acoperire | 18,2% |
| la actualitate | 14,1% |
| la acces | 3,9% |
| la reutilizare | 3,2% |
| la interpretare | 2,1% |
| **ajung la incluziune efectivă** | **0,7%** |

Proporțiile însumează 1 (verificat automat). În medie, o sarcină parcurge 1,78 etape.

**Legăturile formale dintre module și indicatori** (`core.MODULE_MAP`):

| Modul | Etapele pe care le măsoară | Componentele D1–D7 legate |
|---|---|---|
| Observatory | A, T | D1, D3, D7 |
| Knowledge Graph | Cov, C | D5, D6 |
| Invisibility | toate | D1–D5, D7 |
| User Retrieval | F, Acc, C | D7; calibrează U |
| Adversarial | — (testează unde S și U diverg) | toate |
| Digital Twin | toate | toate |

## 2. Arhitectura și contractele dintre module

| Modul | Fișiere | Primește | Produce |
|---|---|---|---|
| nucleu | `core.py` | `coduri_v2.json`, `metodologie_v2.py` | scorul S (motorul canonic, încărcat prin `ast`, nu copiat); U; etichetele; `MODULE_MAP`; `RAW` = instantaneul datelor brute (`INCNAV_RAW`) |
| VI Observatory | `observatory.py`, `observatory_ext.py`, `observatory_config.json` | API-urile CKAN, Eurostat, SDMX și UNHCR; site-ul IGI; PDF; XLSX; INS; linkurile de dovadă | registrul `observatory_registry.jsonl`, jurnalul `observatory_log.jsonl`, instantaneele `snapshots/`, alertele |
| I Knowledge Graph | `knowledge_graph.py` | coerența, seriile, NLP, UNHCR din registru, cererile în curs (Eurostat) | `kg.json`, `kg.jsonld`, `kg_shapes.ttl` |
| II Invisibility | `invisibility.py` | codurile, alertele KG, diagnosticele scorului, datele Eurostat arhivate | `invisibility.json` |
| IV Retrieval | `retrieval.py`, `validare/utilizatori.html` | căutările arhivate, răspunsurile participanților | `retrieval.json`, sarcinile pentru participanți |
| III Adversarial | `adversarial.py`, `benchmarks.py` | S, U, baseline-urile, serii Eurostat reale | `adversarial.json`, `benchmarks.json` |
| V Digital Twin | `digital_twin.py`, `twin_ext.py` | S, U, intervențiile, sistemul din KG | `twin.json`, `twin_ext.json`, tabelele pentru RO, BG, PL |
| internațional | `international.py` | UNHCR; portalurile non-UE | `international.json` |
| sensibilitate | `sensitivity.py` | KG, observatorul, U | `sensitivity.json` |
| validare | `validation_items.py`, `validation_items_ext.py` | toate | itemii K, I, O, Q, X, Z, M |
| integrare | `integrate.py` | toate | `summary.json`, ablațiile, jurnalul |

**Ciclul complet:** Observe → Understand → Measure → Validate → Optimize → Monitor.
- **Observatory → KG:** cifrele UNHCR intră în graf direct din registrul observatorului.
- **KG → Twin:** graful sistemului (instituții, baze de date, portaluri, fluxuri) e construit din publicatorii și producătorii din graf și din canalele codate.
- **Twin → Monitor:** `verify_plan()` compară instantaneele de dinainte și de după și spune ce intervenții se văd efectiv în date. A fost testată doar pe o demonstrație sintetică, pentru că nu există încă un „după” real.

## 3. I · Statistical Knowledge Graph

**Graful G = (V, E, W):**
- **V:** 295 de afirmații reale, 12 concepte (SKOS), instituții și dovezi.
- **E:** 1.965 de relații tipizate:

| Relația | Câte | Relația | Câte |
|---|---|---|---|
| hasDefinition | 295 | derivedFrom | 115 |
| hasPopulation | 295 | subsetOf | 23 |
| hasReferencePeriod | 295 | contradicts | 16 |
| hasEvidence | 295 | revisedBy | 9 |
| publishedBy | 295 | comparableWith | 8 |
| producedBy | 192 | incompatibleWith | 7 |
| hasConfidentialityRule | 115 | duplicates | 2 |
| | | equivalentTo | 2 |
| | | aggregatesTo | 1 |

- **W:** încrederea regulii, 1 pentru relațiile declarate și 0,5–0,9 pentru inferențe. Nu e o probabilitate calibrată.

**Fiecare afirmație** are câmpurile: valoare, unitate, populație, statut juridic, cetățenie, sex, vârstă, dizabilitate, geografie, perioadă, **dată de publicare**, concept, tip (stoc, flux, cumulat), eticheta declarată, **metodologie**, producător, publicator, sursă, **versiune**, rotunjire, regulă de confidențialitate, interval de incertitudine, proveniență, încrederea extragerii, localizare și statut.

**Standarde:**
- JSON-LD cu PROV-O, SKOS, DCAT și măsura SDMX;
- forme SHACL, verificate în Python;
- RDF Data Cube (W3C 2014, construit pe modelul SDMX), ca referință pentru extinderea la cuburi.

Nu am introdus un triple store: la 295 de afirmații ar fi infrastructură inutilă.

**Regulile de inferență:**

| Regula | Ce detectează |
|---|---|
| R1 | comparabilitatea |
| R2 | subpopulația nedeclarată |
| R3 | schimbarea de definiție |
| R4 | confuzia stoc, flux, cumulat |
| R5 | dublurile |
| R6 | agregarea (Σ lunar = anual) |
| R7 | neconcordanța temporală: anul de referință e după anul documentului |
| R8, R9 | rotunjirea Eurostat, tratată ca interval de incertitudine |
| R10 | revizii posibile sau conflicte între documente pentru același an |
| R11 | echivalența |

Lipsa unei relații nu înseamnă falsitate.

**Rezultate pentru România:**
- **Foaia CA:** e etichetată „solicitări de azil”, dar corespunde ucrainenilor. În iulie–august 2026 corespunde totalului, iar din septembrie revine la ucraineni (R2, R3).
- **Protecția temporară:** aceeași cifră e „cumulat” la IGI și „stoc” la Eurostat (R4, R5).
- **Apatrizii:** 61 la recensământ, 297 trimiși de INS la Eurostat și 316 la UNHCR. Sunt concepte diferite.
- **Cererile în curs:** UNHCR și Eurostat diferă cu −34% până la +18%, în funcție de an. IGI nu publică această cifră.
- **Afirmațiile NLP:** 9 revizii posibile, 7 conflicte între documente și o neconcordanță temporală. Toate trebuie verificate de un om, pentru că o revizie nu se poate deosebi automat de un subtotal.

**Validare:**

| Componenta | Rezultat | Observație |
|---|---|---|
| extragerea afirmațiilor (N6) | precizia valorii 0,85 (IC 0,71–0,93), a anului 0,93 | recall-ul se măsoară în sarcina R |
| clasificarea conceptelor | 8 din 8 | trivial: conceptele au fost atribuite la construcție, deci testul arată doar consecvența |
| stabilirea comparabilității | 13 din 13 | |
| detectarea neconcordanțelor | KG: F1 0,98, alarme false 0,09; comparare numerică: F1 0,94, 0,18 | tipul problemei: 24 din 24 la KG, 1 din 24 la compararea numerică |

- Pe Bulgaria și Polonia, KG dă 0 alarme false din 10 perechi.
- **Limita:** e setul de dezvoltare. Testul independent e §6 (benchmarkul cu trei seturi) și validarea umană (sarcina K).

## 4. II · Statistical Invisibility Index

**Tensorul:** V[s, n, u, k], adică statistica × nevoia (inclusiv perioada, ca serie în timp, și geografia) × profilul × tipul de invizibilitate.

**Cele 10 tipuri:** 1 producție (separat) · 2 publicare · 3 acoperire · 4 semantică · 5 descoperire · 6 accesibilitate · 7 temporală · 8 granularitate · 9 reutilizare · 10 interpretare.

**Măștile:**
- aplicabilitatea;
- confidențialitatea: codul „protected” iese din granularitate;
- dovezile insuficiente, tratate prin limite.

**SII** = ponderea nevoilor de informație complet blocate (cel puțin un tip de diseminare are vizibilitatea 0).

| Țara | SII | Limite | Tipul dominant | Sarcini blocate, pe populații |
|---|---|---|---|---|
| România | 62,4% | 62,4–79,2 | granularitate | vezi `invisibility.json` → `harta_pe_populatii` |
| Bulgaria | 54,0% | 54,0–89,0 | granularitate | |
| Polonia | 47,5% | 47,5–81,2 | temporală | |

Valori din 9 decembrie 2026, pe codurile adjudecate de oameni.

**Harta pe populații** (populație × tip) e în aplicație și în `invisibility.json`.

**Persoane neacoperite** (doar unde există un numitor valid):
- **Cererile de azil:** 1.793 din 2.915 (61,5%) nu sunt în fișierul structurat.
- **Protecția temporară:** stocul (226.710) lipsește complet din datele deschise.
- **Apatrizii:** doar limite [0, 236].

**Statistical Inclusion Gap (România):** nominal 66,7 → acoperire ajustată 66,7 → acces până la reutilizare 16,8 → interpretare corectă 0,7 (model).

**Valoare adăugată, sensibilitate, stabilitate:**
- **Corelații:** Spearman S–SII = −0,76 și **indice fără acoperire–SII = −0,80**.
- **Discriminare:** în 35% din perechile cu |ΔS| ≤ 1, SII diferă cu cel puțin 10 puncte.
- **Valoarea unui cod „parțial”** (0,25 / 0,5 / 0,75) nu schimbă SII. Demonstrație: SII depinde doar de zerouri.
- **Fără câte un profil,** SII rămâne între 75,0 și 80,9. Fără câte o statistică, între 74,7 și 86,7.

**Agregate alternative** (date Eurostat reale, 2025; măsurăm utilitatea păstrată, nu riscul, pentru că Eurostat rotunjește deja):

| Varianta | Celule sub 10 | Totalul atribuit unei cetățenii |
|---|---|---|
| lunar × cetățenie (ca acum) | 62% | 100% |
| trimestrial × cetățenie | 48% | 100% |
| anual × cetățenie | 35% | 100% |
| lunar, primele 10 cetățenii + „altele” | 47% | 86% |

## 5. IV · User-Centric Statistical Retrieval

**Benchmarkul de sarcini:** 14 sarcini cu cheia scrisă din dovezi, inclusiv răspunsul „nu e disponibil”. Cheia se verifică în sarcina Q.

**Evaluarea automată a căutării** (arhivată):

| Portal | MRR | nDCG@10 | succes@10 |
|---|---|---|---|
| România (data.gov.ro) | 0,50 | 0,83 | 0,50 |
| Polonia (dane.gov.pl) | 0,08 | 0,16 | 0,33 |
| Bulgaria | API 403, nemăsurat | | |

**User Testing Lab** (`validare/utilizatori.html`):
- consimțământ, cod aleator, fără nume, e-mail sau IP;
- ordinea sarcinilor e aleatoare pentru fiecare participant, iar timpul maxim e de 10 minute;
- se înregistrează răspunsul, sursa, clicurile, pașii, dificultățile, încrederea și abandonul, plus dacă participantul a descărcat date, a refăcut un total sau a cerut ajutor.

**Metrici calculate automat:**
- succesul, răspunsul corect, erorile de interpretare și abandonul;
- timpul până la găsire (Kaplan–Meier, abandonul = cenzurat) și **timpul până la interpretarea corectă**;
- clicurile, cu **distribuțiile** (min, Q1, mediana, Q3, max);
- **succesul descărcării** și **al reproducerii**;
- eroarea semantică de interpretare (U05, U06, U11);
- **efectul de învățare** (prima și a doua jumătate a sarcinilor);
- barierele de accesibilitate.

**Rezultatele empirice sunt indisponibile: încă niciun participant.**

## 6. III · Adversarial Dissemination Audit

**Definițiile:** S = scorul, U = accesul modelat, T = atacul. Manipulare înseamnă ΔS > 1 cu ΔU ≤ 0. U e un model, nu o măsurare independentă.

**Atacurile și controalele:**
- 15 atacuri și 6 controale negative (inclusiv N6, schimbarea metodologică explicată);
- rulate pe două stări: starea reală și o stare intermediară.

**Rezultate:**
- **Scorul nu e manipulabil de niciun atac din listă.** Baseline-urile și indicele fără acoperire cad la 11 combinații atac × indicator.
- **Căutarea de contraexemple:** S poate crește cu 5,6 fără ca U să crească. E prețul agregării compensatorii.
- **Vulnerabilități documentate:**
  - **A08 (parsabilitatea):** de aici a apărut intervenția P26, fișiere citibile automat;
  - **A12:** o schimbare temporară de definiție, pe care scorul static nu o vede;
  - **A15:** publicarea excesivă, care crește scorul și riscul.

**Benchmarkul cu trei seturi** (`benchmarks.py`). Defectele sunt injectate în serii Eurostat reale; seriile „naționale” sunt sintetice.

| Set | Precizie | Recall (IC 95%) | F1 | Alarme false | Ratări | Localizarea schimbării temporare |
|---|---|---|---|---|---|---|
| dezvoltare (România) | 1,00 | 0,74 | 0,85 | 0 | 0,26 | exactă, 60 din 60 |
| validare (Bulgaria) | 1,00 | 0,95 | 0,98 | 0 | 0,05 | exactă |
| test (Polonia) | 1,00 | 0,88 | 0,94 | 0 | 0,12 | exactă |
| compararea numerică (pe test) | 0,72 | 0,63 | 0,67 | 0,25 | 0,37 | — |

- **Fără referință externă,** detectorii sunt inutilizabili (alarme false 1,0).
- **Pe tipuri de defect:**
  - subpopulația nedeclarată și schimbarea temporară sunt prinse în 100% din cazuri pe toate seturile;
  - erorile numerice doar în 53% pe Polonia, pentru că o eroare care traversează doi ani calendaristici se împarte între ei;
  - pe România, cazul „cumulat ca stoc” nu se poate testa, pentru că fluxul e aproximat din stoc.
- **Abatere de procedură, declarată:**
  - prima rulare a afișat și rezultatele de validare și de test;
  - după aceea am corectat ordinea regulilor, tratarea schimbărilor documentate și construcția cazului „cumulat”;
  - prima rulare e păstrată (`benchmarks_rularea1_inainte_de_corecturi.json`);
  - seturile de validare și test nu mai sunt deci strict „nevăzute”.

**Demonstrații analitice pentru U și SII** (pentru S, vezi `METHODOLOGY_AUDIT_V2.md` §3.1):

| | Enunțul | Demonstrația sau contraexemplul |
|---|---|---|
| U1 | U ∈ [0, 100] | Fiecare etapă v_k ∈ [0, 1], deci produsul e în [0, 1], iar media pe sarcini e tot în [0, 1]. |
| U2 | Monotonie: o îmbunătățire a unui cod nu scade U | v_k e nedescrescătoare în fiecare cod (maxim de produse nenegative, medii cu ponderi pozitive). Produsul unor factori nenegativi nedescrescători e nedescrescător, iar media la fel. Căutarea de contraexemple (300 de stări) nu a găsit niciunul. |
| U3 | Necompensare | Dacă o etapă e 0 pentru o sarcină, produsul e 0, indiferent de celelalte. Contraexemplul pentru S: fără nicio găsibilitate, S > 80, iar U = 0 (test). |
| SII1 | SII ∈ [0, 100], nedescrescător la degradări | E o medie de indicatori 0/1. Un cod care urcă de la 0 nu poate crea un 0 nou. |
| SII2 | SII e invariant la valoarea unui „parțial” ∈ (0, 1) | SII depinde doar de evenimentele v = 0. Verificat numeric. |
| U4 | Stabilitate la schimbări irelevante | Producătorul și numărul de fișiere nu intră în U. Verificat. |

**Raportul pe indicatori D1–D7** e în `adversarial.json → pe_indicator`.

## 7. V · Statistical Dissemination Digital Twin (prototip: simulator de scenarii)

**Sistemul modelat** (din KG și din coduri):
- instituții: IGI, INS;
- baza administrativă IGI;
- portaluri și site-uri: data.gov.ro, igi.mai.gov.ro, INS;
- publicatori internaționali: Eurostat, UNHCR;
- fluxurile pe statistici;
- utilizatorii.

**Blocajele României:**
- S3 ajunge la Eurostat, dar nu la public; S4 ajunge la public doar ca o cifră într-un comunicat;
- S1 e publicat structurat doar pentru 38% din populație;
- S5 e publicat structurat pentru 0% din populație.

**Intervențiile:**
- cele 18 existente;
- P19 (traducere) și P20 (protecția celulelor mici);
- P21–P26: API, căutare îmbunătățită, PDF-uri accesibile, agregate alternative, automatizarea fluxului, fișiere citibile automat.

Fiecare are tipul (diseminare, tabulare nouă, colectare nouă), instituția, un cost și o durată ipotetice.

**Calcul exact pentru 18 + 2 pârghii:** 2^18 planuri (1.048.576 cu P19 și P20), Shapley exact (eficiența e verificată), interacțiuni Banzhaf, dependențe, frontiera Pareto (16 planuri) și optim exact cu buget.

**Calcul aproximativ pentru 26 de pârghii:**
- Shapley prin eșantionarea permutărilor (Castro, Gómez și Tejada 2009), cu eroare standard;
- optim prin căutare locală (greedy + adaugă, scoate, schimbă);
- **verificarea aproximării:** pe problema cu 20 de pârghii, căutarea locală găsește exact optimul enumerării (diferență 0).

**Rezultate:**
- **P1, definițiile corecte:** φ_U 27,1 față de φ_S 2,8. Scorul o subevaluează de circa 10 ori. Apare în 100% din planurile optime la 400 de extrageri de costuri.
- **P26, fișierele citibile automat:** φ_U 3,5 (± 0,2).
- **Sinergii:** P1+P10 7,0. **Dependență:** P17 cere P10.

**Optim la bugetul mediu (8 unități ipotetice):**

| Planul optim | S | U | Risc |
|---|---|---|---|
| după scor | 79,4 | 13,9 | 45,5 |
| după acces | 77,8 | **52,6** | 18,2 |

- **Costul de oportunitate:** planul optim după scor pierde 38,7 puncte de acces.
- **Distribuții** (valoarea „parțial” între 0,35 și 0,65): U al planului optim după acces are P5–P95 între 50,8 și 54,3. Al planului optim după scor, între 9,8 și 18,4. Planul optim după acces e mai bun în 100% din extrageri.
- **Constrângeri:**
  - capacitatea limitată (IGI ≤ 4 intervenții) sau timpul (≤ 12 luni de lucru pe instituție) coboară U optim la 27,9;
  - planul optim devine atunci P1, P3, P5, P7, P10, P17.
- **Șocuri și scenarii:**
  - portal căzut, întârzieri, schimbare de definiție, confidențialitate mai strictă: planul optim după acces rămâne mai bun la fiecare;
  - creștere bruscă a cererilor (+30 de zile întârziere, ipotetic): U 51,3;
  - o statistică nouă devine obligatorie: S 71,4, U 44,9.
- **Interfața:**
  - alegerea țării (RO, BG, PL; pentru BG și PL intervențiile sunt aplicate mecanic);
  - bugetul și prioritățile;
  - frontiera Pareto;
  - compararea scenariilor A și B;
  - blocajele și dependențele;
  - exportul planului.

**Ce nu face:** nu are dinamică calibrată, nu folosește costuri reale și nu arată efecte cauzale.

## 8. VI · Continuous Statistical Observatory

**Conectori:**
- CKAN (IGI, 144 de seturi);
- Eurostat (JSON-stat);
- **SDMX 2.1** (structura fluxului);
- UNHCR;
- **site-ul IGI;**
- **PDF-ul Evaluării 2024** (cerere HEAD);
- **ultimul XLSX IGI** (foi, antete, amprenta structurii);
- **tabelul recensământului INS;**
- **verificarea linkurilor de dovadă.**

**Funcționare:**
- Cererile se fac prin curl, cu reîncercări cu backoff și o pauză între ele. Autentificarea nu e ocolită.
- **Execuție incrementală:** frecvența fiecărei surse e în `observatory_config.json`, iar sursele verificate recent sunt sărite (`--force` le verifică oricum).
- **Jurnal de rulare și tratarea erorilor:** în `observatory_log.jsonl`.
- **Ultima rulare:** 10 surse, toate HTTP 200, fără erori, toate linkurile funcționale.

**Registrul temporal** păstrează pentru fiecare observație: URL, timestamp, HTTP, hash, octeți, schema (perioade, licențe, seturi, foi și antete) și diferențele față de observația anterioară. Diferențele urmărite sunt: conținut, status, licențe, seturi noi sau dispărute, perioade noi, structura fișierului, Last-Modified, dimensiune, link nefuncțional.

**Verificările Eurostat:** perioade lipsă (niciuna; ultima e 2026-10) și valori modificate între observații (revizii).

**Reproducerea la o dată istorică:**
- instantaneele codurilor și ale rezultatelor sunt salvate cu hash;
- `evaluate_at(data)` reface scorurile din instantaneul cel mai recent dinaintea acelei date și verifică hash-urile (intacte);
- observațiile registrului disponibile la acea dată sunt numărate.

**Evaluarea retrospectivă walk-forward** a schimbării foii CA, fără scurgere de informație din viitor:

| Detector | Detectat | Întârziere | Alarme false |
|---|---|---|---|
| apartenența (R3) | da | 0 | 0 |
| Isolation Forest (metoda existentă din ml.py) | da | 0 | 0 |
| z robust | nu | — | 0 |
| CUSUM | nu | — | 1 |
| EWMA | nu | — | 1 |
| BOCPD (Adams și MacKay 2007) | nu | — | 0 |

- **Sensibilitate:** regula de apartenență detectează schimbarea fără alarme false în toate cele 9 combinații de fereastră (4, 6, 8 luni) și prag (5, 10, 20).
- **Concluzie:** păstrăm regula de apartenență și Isolation Forest. EWMA și BOCPD nu aduc niciun câștig pe aceste date.

**Alertele** au toate câmpurile cerute și stări (new, under review, confirmed, legitimate revision, false positive, resolved, insufficient evidence). Se verifică în sarcina O.

**Monitorizarea nu e activă permanent:** scripturile există, iar programarea e descrisă în `observatory.json`.

## 9. Integrare, ablații, comparații

12 probleme reale ale României; detecția e verificată automat din rezultatele fiecărui modul.

| | Probleme detectate |
|---|---|
| scorul singur | 7 din 12 |
| sistemul integrat | **12 din 12** |

**Câștigul peste scor, pe modul:** KG +2, Invisibility +2, Digital Twin +2, Observatory +1, Adversarial +1, User Retrieval +0 (lipsesc încă participanții).

**Ablația „elimină câte unul”:** se pierde P11 fără Adversarial și P8 fără Digital Twin.

**Comparații:** indicele fără acoperire, baseline-urile de disponibilitate, format, volum, actualitate și metadate, compararea numerică și căutarea după cuvinte-cheie.

## 10. Validarea pe niveluri

| Nivel | Starea |
|---|---|
| conceptuală | traseul, taxonomia, delimitarea; de recenzat de un expert |
| matematică | demonstrații pentru S (auditul metodologic §3.1) și pentru U și SII (§6) |
| software | 35 de teste IncNav-X; 17 teste de proprietăți; 13 verificări de reproducere; testul end-to-end pe o copie curată; Python = JS în simulator |
| semantică | SHACL; KG pe țări noi: 0 alarme false |
| statistică | benchmarkul cu trei seturi; walk-forward fără scurgere; sensibilitate (§13) |
| experimentală | User Testing Lab gata; **fără participanți** |
| umană | sarcinile E, V, P, A, R, Q, K, I, O, X, Z, M: **neîncepute** |
| internațională | BG, PL; 31 de țări UE (screening existent); **non-UE: Ucraina, Serbia, Moldova** (§11) |
| instituțională | întrebările către IGI și INS (`OUTSTANDING_VALIDATION.md`) |
| longitudinală | registrul are 14 observații; nu e încă o serie |

## 11. Validarea internațională

Patru niveluri, separate:
1. **Screening automat:** 31 de țări UE/SEE (existent), plus 3 țări non-UE.
2. **Audit național complet:** România; Bulgaria și Polonia (adjudecat).
3. **Validare umană:** neîncepută.
4. **Validare externă:** neîncepută.

**Screeningul non-UE** (referința UNHCR și protocolul de căutare în limba națională, cu răspunsurile brute arhivate):

| Țara | Referința UNHCR, 2025 | S7 (IDP) se aplică | Rezultatul căutării |
|---|---|---|---|
| Ucraina (data.gov.ua, CKAN, căutare în ucraineană) | 3.712.000 IDP | da | succes@10 0,50; statistica IDP găsită pe primul loc |
| Serbia (data.gov.rs, uDATA, căutare în sârbă) | 209.453 IDP, 40.863 refugiați | da | nicio statistică găsită |
| Moldova (data.gov.md) | 149.324 refugiați | nu | API-ul nu răspunde cu JSON; nemăsurat |

- La Ucraina, rezultatul „apatrizi” e un fals pozitiv al regulii de relevanță: o listă de organizații.
- **Adaptabilitate:** alte limbi și alfabete, fără Eurostat (referința e UNHCR), alte formate (CKAN, uDATA), periodicitate anuală implicită, IDP cu numitor 7 și scorul pe nucleul de 6.
- O căutare fără rezultat înseamnă „negăsit de protocol”, nu „nu există”.

## 12. Human Validation Lab

**Sarcinile:**
- existente: E, V, P, A, R, B, C, D, G, F;
- **noi:**
  - K (38 de itemi, cu tabelul sau pagina și linkul pentru fiecare cifră);
  - I (32);
  - O (4);
  - Q (15);
  - X (21, audit adversarial);
  - Z (18, Data Production);
  - M (6, Meaningful Participation).

**Ce are fiecare item:** întrebarea, criteriul, contextul, sursa, variantele cu explicații, „dovezi insuficiente” și motivul obligatoriu.

**Exercițiile de calibrare** sunt separate de eșantionul final; pentru K, I, O și Q am adăugat câte unul sau două.

**Analiza** calculează: acordul brut, κ Cohen, κ ponderat, α Krippendorff, Gwet AC1 și **AC2** (pătratic, pentru codurile ordinale), intervale bootstrap și acordul om–sistem.

Pașii exacți sunt în `docs/echipa/START_HERE_HUMAN_VALIDATION.md`.

## 13. Analize de sensibilitate (modulele noi)

- **Pragurile KG** (1,5/3, 2/5, 3/7 %): 31 de alerte în toate variantele, F1 0,98. Stabil.
- **Observatorul:** 9 combinații de parametri, detecție în toate, 0 alarme false.
- **U față de valoarea „parțial”** (0,35 / 0,5 / 0,65): RO 0,45–0,95, BG 3,5–7,3, PL 15,4–21,8. Ordinea țărilor rămâne aceeași.
- **SII:** §4. **Simulatorul:** §7. **Scorul:** Monte Carlo și Sobol (auditul metodologic).

## 14. Faze, livrabile, criterii de acceptare

| Faza | Livrabile | Criteriul de acceptare | Starea |
|---|---|---|---|
| 1 audit și arhitectură | `core.py`, contractele | un singur motor de scor, egal cu scorul publicat | îndeplinit (test) |
| 2 KG și observator | `knowledge_graph.py`, `observatory*.py` | formă SHACL validă; detecție walk-forward fără scurgere | îndeplinit |
| 3 invizibilitate și căutare | `invisibility.py`, `retrieval.py`, pagina de test | SII cu limite; protocolul arhivat | îndeplinit; datele cu utilizatori lipsesc |
| 4 adversarial și benchmark | `adversarial.py`, `benchmarks.py` | trei seturi separate; controalele negative fără alarme | îndeplinit, cu abaterea declarată |
| 5 twin | `digital_twin.py`, `twin_ext.py` | Shapley eficient; aproximarea verificată pe cazul exact | îndeplinit |
| 6 integrare | `integrate.py` | ablațiile automate | îndeplinit |
| 7 validare | itemii K, I, O, Q, X, Z, M; AC2 | itemi cu exerciții separate; analiză testată | pregătit; coduri umane: 0 |
| 8 aplicație, documente, prezentare | `pages/incnavx.html` (13 secțiuni), demonstrația offline, pagina `pages/incnavx.html` | fără erori JS; fără rețea pentru varianta offline | îndeplinit |
| 9 audit final | §15–16 | fiecare subcriteriu are un motiv, o dovadă și un remediu | îndeplinit |

## 15. Alinierea la grila UNHCR, pe subcriterii

| Subcriteriul oficial | Contribuția IncNav-X | Riscul | Cum e tratat |
|---|---|---|---|
| 1a · indicatorii măsoară incluziunea | traseul complet; acoperirea; invizibilitatea pe populații | „model, nu măsurare” | etichetat; User Testing Lab |
| 1b · distincți de celelalte dimensiuni | producția separată (Z); participarea (M) doar pregătită; Data Use nemăsurat aici | suprapunerea cu Data Production | tipul 1 e în afara SII; sarcina Z e separată |
| 2a · reguli explicite | formule, demonstrații, contracte, API | complexitatea | ciclul de 6 pași; un singur motor |
| 2b · abordări inovatoare evaluate critic | KG, benchmarkul cu trei seturi, Shapley, walk-forward | „autoconstruit” | țări noi; abatere declarată; limite |
| 2c · reguli de clasificare justificate | praguri cu sensibilitate | arbitrar | §13 |
| 2d · standarde EGRISS și altele | IRRS, IROSS, IRIS (S7); PROV-O, SKOS, DCAT, SDMX, SHACL; ESS SDC | — | — |
| 2e · lipsuri și incertitudine | limite, distribuții, stările alertelor | validarea umană lipsește | lista sarcinilor umane |
| 2f · confidențialitate | riscul în simulator; P20, P24; agregate alternative | utilitatea necuantificată la IGI | Eurostat ca aproximare, declarat |
| 2g · fără afirmații peste dovezi | etichete; „prototip”; abateri declarate | — | — |
| 3a · dovezi | registrul temporal, hash-uri, instantanee | — | — |
| 3b · alte țări | BG, PL, 3 țări non-UE | intervențiile aplicate mecanic | declarat |
| 3c · reproductibil | `integrate.py`, testul end-to-end, dependențele fixate, offline | doar Windows testat | căi lungi tratate; curl |
| 4a · clar în timpul disponibil | pitch-ul rămâne pe scor; IncNav-X e în anexă | supraîncărcare | pagina `pages/incnavx.html`, la întrebarea juriului |
| 4b · narațiune și vizualizări | cazul României în 6 pași; modul de prezentare | — | — |
| Bonus | extensie metodologică; Z și M pregătite | suprapuneri | delimitare explicită |

## 16. Registrul limitărilor

1. U e un model necalibrat; Shapley-ul lui P1 depinde de structura lui.
2. Costurile, duratele, capacitățile și riscul sunt ipotetice.
3. Etichetele KG și lista problemelor sunt asistate de AI. Concepte: 8 din 8, dar trivial.
4. Nu există validare umană și nici participanți.
5. Abaterea de procedură din benchmark (§6).
6. Pe Polonia, erorile numerice sunt prinse doar în 53% din cazuri. Pe România, cazul „cumulat ca stoc” nu se poate testa.
7. Intervențiile sunt aplicate mecanic pentru Bulgaria și Polonia.
8. Screeningul non-UE nu e un audit național. Relevanța e judecată după cuvinte-cheie.
9. Observatorul nu rulează periodic, iar bucla după intervenție e demonstrată doar sintetic.
10. Nu am făcut o căutare sistematică a literaturii.
11. Am testat doar pe Windows.

## 17. Evaluatori simulați: critici și răspunsuri

| Evaluator | Critica | Rezolvat acum | Rămâne |
|---|---|---|---|
| statistician matematician | „U nu e o probabilitate” | numit model; demonstrații U1–U4 | calibrarea |
| expert UNHCR | „apatrizii, cererile în curs” | concepte separate; alerte cu alternative | confirmarea UNHCR |
| expert EGRISS | „IDP” | S7; Ucraina și Serbia testate | un pilot national cu IDP |
| statistician oficial | „rotunjirea” | interval; controale negative fără alarme | — |
| expert în knowledge graphs | „nu e RDF” | JSON-LD, SHACL, Data Cube ca referință | SPARQL, la scară |
| cercetător ML | „testul nu e independent” | trei seturi; abaterea declarată | un set nou, nevăzut |
| specialist IR | „relevanța” | relevanță graduală; JSON brut arhivat | judecata umană |
| expert în optimizare | „costurile” | intervale, robustețe; aproximarea verificată | costuri reale |
| specialist în protecția datelor | „riscul” | P20, P24, agregate alternative | regula IGI |
| evaluator de reproductibilitate | „rulează în altă parte?” | testul end-to-end; `requirements.txt`; `INCNAV_RAW` | Linux |
| decident public | „ce fac luni?” | planul după acces, cu capacitate limitată: P1, P3, P5, P7, P10, P17 | costurile reale |
| utilizator fără competențe tehnice | „nu înțeleg” | modul de prezentare în 6 pași | testul cu utilizatori |
