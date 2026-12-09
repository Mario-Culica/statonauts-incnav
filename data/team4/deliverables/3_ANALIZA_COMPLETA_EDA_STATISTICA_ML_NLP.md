# Analiza completă: EDA, statistică, machine learning și NLP
**UNHCR Datathon 2026 · Statonauts (echipa 4) · IncNav – Data Dissemination · România**

> **Structura indicatorilor.** Scorul vine din 3 indicatori: I1 Disponibilitate și găsire (D1, D7) 77,5 · I2 Format deschis și documentat (D2, D5, D6) 39,6 · I3 Actualitate și detaliu (D3, D4) 24,4. Scorul de 47,2 e media celor trei indicatori. Analiza de mai jos lucrează pe cele 7 componente D1–D7. Diagnosticul (canal C1–C4, limbă C5) nu intră în scor.

Date accesate pe 24.11.2026. Totul se reconstruiește cu o singură comandă:
```bash
bash run_all.sh
```
Mediul de lucru: Python 3.12.10 (singura versiune testată) cu numpy, pandas, scipy, statsmodels, scikit-learn, ruptures și PyMuPDF, toate cu versiuni fixate. Seed-ul aleator este 2026.

| Parte | Script | Ieșiri |
|---|---|---|
| A. EDA și teste | `analysis/eda.py` | `analysis/eda/` |
| B. Teste de ipoteze pentru indicatori | `analysis/statistica.py` | `analysis/statistica/` |
| C. Machine learning | `analysis/ml.py` | `analysis/ml/` |
| D. NLP pe corpus | `analysis/nlp.py` | `analysis/nlp/` |

---

## Pe scurt: 10 constatări susținute de date

1. **Cererile de azil au scăzut cu 90%**, de la 12.360 (2022) la 1.185 (2025). Algoritmul PELT identifică trei regimuri: ~910/lună până în ian. 2024, ~200/lună în 2024, ~85/lună din dec. 2024. Din aug. 2026 urmează un al patrulea regim, ~440/lună, cu un vârf de cereri ale ucrainenilor.
2. **Compoziția s-a schimbat radical** (χ² = 12.054, df = 40, V Cramér = 0,33). Bangladesh, Nepal și India dominau în 2023. În 2026, cererile ucrainenilor au dus concentrarea (HHI) de la 0,15 la 0,40.
3. **Rata de recunoaștere brută s-a dublat** (de la ~20% la ~50%), dar **în interiorul cetățeniilor nu există trend**: GLM quasi-binomial pe toate cele 19 cetățenii cu ≥100 de decizii dă OR = 1,00 pe an (IC 0,97–1,04, p = 0,89). Creșterea vine **în principal** din compoziție: descompunerea Kitagawa 2022→2025 (audit 28.11.2026) atribuie 0,23 din cele 0,29 puncte (78%) schimbării de compoziție și 0,07 (IC 95% 0,04–0,09) creșterii ratelor în interiorul cetățeniilor. Un coeficient anual nesemnificativ în GLM nu înseamnă că toată schimbarea e compoziție. *Corecție: varianta inițială (top-10, binomial simplu, OR = 1,12) era un artefact, pentru că Sudan și Sri Lanka au același volum (330), dar rate de 67% și 0%.*
4. **Cererile în curs cresc relativ la flux.** Stocul de cereri în curs reprezenta 0,8 luni de cereri noi în 2022 și 2,6 luni în 2026 (Kendall τ = 0,66, p = 7·10⁻¹²).
5. **Tabelele publicate nu se adună.** Toate valorile Eurostat sunt multipli de 5. Suma pe cetățenii diferă de total în 95% dintre luni, cu până la 35 de persoane. Pe sex diferă în 22% dintre celule, pe vârstă în 40%. Utilizatorul nu primește nicio notă despre asta.
6. **Fișierul open data al IGI măsoară subpopulația ucraineană, fără să spună** (McNemar exact, unilateral p = 6·10⁻⁵, bilateral 1,2·10⁻⁴). Excepția e **temporară**: în iulie și august 2026 foaia urmează totalul, apoi revine la ucraineni în septembrie și octombrie. Detectorul PELT găsește ruptura din iulie 2026 (stabil pentru penalizări de 0,5–2×), dar cu o singură ruptură descrie episodul ca permanent; un model cu fereastră temporară îl descrie exact (audit 28.11.2026, `audit_v2_rezultate.json` A1).
7. **Protecția temporară: aceeași cifră, două definiții.** IGI numește 201.890 un cumul, Eurostat publică aceeași cifră ca stoc. La 14.09.2026, IGI raportează 220.881 de ucraineni înregistrați cumulat, iar stocul Eurostat de la sfârșitul lui septembrie e 223.745. Clusterizarea pe 31 de țări arată că România nu e un caz izolat: e grupată cu Grecia și Ungaria.
8. **Celule mici neprotejate.** În foaia de azil a IGI, 81% dintre celulele nenule au 1–4 persoane (IC [67%, 90%]).
9. **Nimeni nu citează datele deschise.** În 116 documente (3.654 de pagini, 1,3 milioane de cuvinte), data.gov.ro apare de 0 ori. INS apare în 8 documente, Eurostat în 11. Documentele IGI nu citează Eurostat deloc. Corecție: INS publică totuși apatrizii în recensământul din 2021 (61 de persoane, față de 316 la UNHCR; vezi secțiunea E-R).
10. **Totalurile naționale principale sunt coerente între documente.** Auditul NLP găsește că toate cele 10 cifre comparabile se încadrează în ±5% față de Eurostat. Validarea (85% la extragere, 97,5% la decizie) a fost făcută pe un eșantion codat cu o versiune anterioară a regulilor și de un al doilea codor asistat de AI; pentru regulile actuale, validarea umană e în așteptare. Problema e alta: **49 din 103 cifre extrase se referă la sub-populații sau altă țară** (procedură accelerată, un singur centru, doar ucrainenii), fără un total de referință alături.

---

## A. Analiza exploratorie (EDA) și testele statistice

### E1. Evoluția și compoziția cererilor
- **Total 2022 – oct. 2026:** 27.775 de cereri.
- **Pe ani:** 12.360 (2022), 10.100 (2023), 2.400 (2024), 1.185 (2025), 1.730 (2026, zece luni).
- **Vârful lunar:** martie 2022, cu 4.315 cereri, la izbucnirea războiului.
- **Primele cetățenii:** Ucraina 5.510, Siria 4.495, Bangladesh 4.335, Pakistan 2.140, India 1.900.

![E1](../analysis/eda/E1_cereri_cetatenii.png)

### E2. S-a schimbat compoziția pe cetățenii? (χ², V Cramér, reziduuri)
- **H0:** distribuția pe cetățenii e aceeași în fiecare an.
- **Rezultat:** χ² = 12.054, df = 40, p < 10⁻³⁰⁰, V = 0,33, un efect moderat spre puternic.
- **Ce arată reziduurile standardizate:**
  - 2023 e dominat de Bangladesh, Nepal și Pakistan;
  - 2024 de Siria și Irak;
  - 2026 de Ucraina.
- **Diversitate:** numărul de cetățenii cu cel puțin o cerere scade de la 43 (2022) la 22 (2026).

![E2](../analysis/eda/E2_compozitie_chi2.png)

### E3. Structura demografică (trend Cochran–Armitage)

| | 2022 | 2023 | 2024 | 2025 | 2026 | Trend |
|---|---|---|---|---|---|---|
| Femei | 28% | 11% | 20% | 32% | 15% | z = −12,5, p = 10⁻³⁵ |
| Minori | 21% | 9% | 21% | 30% | 12% | z = −4,7, p = 2·10⁻⁶ |

Structura variază puternic odată cu compoziția pe cetățenii, deci nu e un trend demografic propriu-zis. De aceea, dezagregarea pe sex și vârstă **trebuie publicată împreună cu cea pe cetățenie**.

![E3](../analysis/eda/E3_demografie.png)

### E4. Cereri ulterioare (subsequent)
Doar 680 din 27.745 (2,5%) sunt cereri ulterioare. Fișierele naționale IGI nu fac această distincție deloc.

### E5. Decizii și rata de recunoaștere (GLM binomial)
- **Rata globală pentru 2022–2026:** 25,5%.
- **Pe trimestre:** de la ~20% (2022–2023) la ~50% (2025–2026).
- **Testul de compoziție:** un GLM binomial cu efect de cetățenie (top 10) și an.
  - Efectul cetățeniei: LR = 5.972, df = 9, p ≈ 0.
  - Efectul anului, controlând pentru cetățenie (quasi-binomial, toate cele 19 cetățenii cu ≥100 de decizii): **OR = 1,00 pe an**, IC [0,97; 1,04], p = 0,89. Nu există trend în interiorul cetățeniilor, deci creșterea brută e un efect de compoziție. *Varianta inițială, cu top-10 și binomial simplu (OR = 1,12), era instabilă: locul 10 e la egalitate între Sudan (67%) și Sri Lanka (0%), iar datele au supradispersie.*
- **Diferențele dintre cetățenii** (χ², V = 0,72):
  - 0% pentru Bangladesh (n = 3.120), Nepal și Sri Lanka;
  - 0,4% India, 3,6% Pakistan;
  - 63% Siria, 69% Ucraina, 79% Somalia, 90% Palestina.
- **Tipul protecției diferă și el:** Sudanul primește aproape doar protecție subsidiară (95%), Somalia mai ales statut de refugiat (86%).

![E5](../analysis/eda/E5_decizii_recunoastere.png)

### E6. Cereri în curs (backlog)
- Stocul de cereri în curs a scăzut de la 1.280 (ian. 2022) la 355 (sept. 2026).
- Raportat la fluxul lunar mediu, însă, a crescut de la 0,84 la 2,61 luni (Kendall τ = 0,66, p = 7·10⁻¹²; panta Theil–Sen +0,04 luni/lună).
- Interpretare: cererile se soluționează mai lent față de ritmul în care intră.

![E6](../analysis/eda/E6_backlog.png)

### E7. Protecția temporară: structura beneficiarilor
- 98,7% sunt cetățeni ucraineni.
- Ponderea femeilor a scăzut de la 63% (martie 2022) la 50% (sept. 2026).
- Ponderea minorilor a scăzut de la 35% la 24%.

![E7](../analysis/eda/E7_PT_structura.png)

### E8. Sezonalitate (STL, Kruskal–Wallis)
- Forța trendului e 0,71, forța sezonalității doar 0,14.
- Kruskal–Wallis pe luni calendaristice: H = 7,9, p = 0,73.
- **Nu detectăm o sezonalitate clară** (seria e scurtă, deci testul are putere mică). Variația pare să vină din șocuri (2022, 2026), nu din ciclul anual. Testul privește numărul de cereri; întârzierile de publicare nu au fost modelate față de volumul de muncă, deci rezultatul nu le explică și nu le justifică.

![E8](../analysis/eda/E8_STL.png)

### E9. Calitatea datelor diseminate: rotunjire și aditivitate
- **Rotunjire:** 100% dintre valori sunt multipli de 5, ceea ce protejează confidențialitatea.
- **Celule zero:** 98,7%. Tabelul complet e foarte rar.
- **Aditivitate:** părțile nu se adună la total:
  - pe sex, în 22% dintre celulele nenule (abatere maximă 5);
  - pe grupe de vârstă, în 40% (maximă 10);
  - pe cetățenii, în **95% dintre luni** (maximă 35).
- Pentru utilizator asta înseamnă că o sumă făcută de el nu va da totalul publicat. Metadatele Eurostat (ESMS) spun că „Data are rounded to the nearest 5”, dar nu spun consecința: părțile pot să nu dea totalul. Propunem ca D5 să includă elementul „notă despre neaditivitate”.

![E9](../analysis/eda/E9_aditivitate.png)

### E10. Stocul de protecție temporară vs cumulul IGI

| Moment | Cifra IGI | Ce spune IGI | Eurostat |
|---|---|---|---|
| Dec. 2025 | 201.890 | „emise/re-emise de la începutul conflictului” | stoc dec. 2025: 201.890 |
| 14.09.2026 | 223.808 (UA: 220.881) | „înregistrați de la izbucnirea conflictului” | stoc aug.: 222.825 (UA 219.900); sept.: 226.710 (UA 223.745) |

Nu putem decide din datele publicate dacă seria Eurostat e un stoc real sau un cumul. Problema e de **metadate**: aceeași cifră e prezentată cu două definiții.

---

## B. Teste de ipoteze pentru indicatori (rezumat)

Detaliile sunt în `deliverables/3b_ANALIZA_STATISTICA_RO.md`. Corecția Holm s-a aplicat pe 8 teste.

| | Ipoteza | Rezultat |
|---|---|---|
| H1 | Fișierul IGI conține doar ucraineni | ✅ 20/22 luni; McNemar p_Holm = 3·10⁻⁴; excepție temporară iul.–aug. 2026; CCC cu UA 0,99 față de 0,79 cu totalul |
| H2 | Stocul PT e un cumul | ❌ în forma tare: test comun a = 0, b = 1 respins (p = 1,7·10⁻⁸, robust HAC); diferența netă ≈ 419/lună nu e „ieșiri”; raport stoc/cumul acordări la percentila 87 |
| H3a | Publicarea lunară e mai rapidă | ~ neconcludent: p = 0,27 (0,13 pe loturi), IC [−8; +18] zile |
| H3b | Publicarea lunară e mai regulată | ~ p = 0,026, Holm 0,077: nesemnificativ |
| H4 | IGI ≠ Eurostat peste rotunjire (2023–2024) | ✅ +57 și +67, peste limita deterministă de ±24 (argument aritmetic) |
| H5 | Celule mici neprotejate | ✅ descriptiv: 81% în foaia CA (semnal de triere) |
| H6 | Atribuirea surselor a scăzut în SNI | ❌ **Retrasă**: regula număra „Responsabil: MAI prin IGI” ca sursă (κ = 0); cu regula corectată, 4 din 24 de afirmații statistice indică sursa |
| H7 | Sensibilitatea scorului | cu plafonul ODIN: D2 (ρ ≈ −0,55…−0,59) și D4 trag scorul în jos; P(≥ 50) ≈ 0,50 (fără plafon, D3 domina: ρ = +0,72) |

---

## C. Machine learning

### M1. Detectarea automată a schimbării de acoperire (change-point, PELT)
- **Semnal:** distanța logaritmică dintre fișierul IGI și Eurostat-UA, respectiv Eurostat-total, pe 22 de luni.
- **Metodă:** PELT cu cost L2, normalizare robustă (MAD) și penalizare BIC (2·ln n·d).
- **Rezultat:** o singură ruptură, în **iulie 2026**.
  - Ianuarie 2025 – iunie 2026: fișierul ≈ ucraineni (distanța log față de UA: 0,17; față de total: −3,06).
  - Iulie – octombrie 2026: fișierul ≈ total.
  - Ruptura e stabilă la penalizări de 0,5×, 1× și 2×; dispare la 4×.
- **Valoare pentru IncNav:** algoritmul poate **monitoriza automat** seriile publicate și semnala schimbări de acoperire nedocumentate. Pentru D5 și D6, el transformă o verificare manuală într-o alertă automată.

![M1](../analysis/ml/M1_changepoint_acoperire.png)

### M2. Detectarea anomaliilor (Isolation Forest + z robust)
- **Date:** 1.102 celule cetățenie × lună (19 cetățenii cu ≥100 de cereri).
- **Metodă:** Isolation Forest (500 de arbori, contaminare 1%), combinat cu un scor z robust (mediană mobilă și MAD).
- **Acordul dintre metode:** κ Cohen = 0,69.
- **Rezultat:** 8 alerte confirmate de ambele metode:
  - UA: februarie–martie 2022, august–septembrie 2026;
  - India: iulie–august 2022;
  - Pakistan: mai și septembrie 2023.
- **Valoare:** fiecare alertă marchează o lună care ar trebui să aibă o notă explicativă în metadate. Lista completă e în `M2_alerte_anomalii.csv`.

![M2](../analysis/ml/M2_anomalii.png)

### M3. Clusterizarea a 31 de țări după dinamica stocului de protecție temporară
- **Caracteristici** (2023–2026): ponderea lunilor cu scădere, volatilitatea, creșterea, scăderea maximă (drawdown), rata de ieșire și corelația dintre Δstoc și acordări.
- **Metodă:** standardizare, KMeans cu k ales prin silhouette (k = 3, s = 0,48), Ward pentru confirmare, PCA (87% din varianță în 2 componente) și bootstrap pentru stabilitate.
- **Rezultat:** România e în clusterul majoritar (20 de țări), dar la marginea lui. Are:
  - 0 scăderi și drawdown 0;
  - creștere de +106%, față de o mediană de +50%;
  - corelația Δstoc–acordări de 0,96, față de o mediană de 0,40.
- **Țările cu care România iese cel mai des în același cluster:** Ungaria (67% din eșantioanele bootstrap), Islanda, Grecia, Norvegia.
- **Concluzie:** profilul României e neobișnuit, dar nu unic. Confirmă reformularea H2: avem o problemă de definiție publicată, nu o anomalie dovedită în date.

![M3](../analysis/ml/M3_clustere_tari.png)

### M4. Regimuri în cererile de azil (PELT pe log)

| Perioadă | Medie lunară |
|---|---|
| ian. 2022 – ian. 2024 | 910 |
| feb. 2024 – nov. 2024 | 201 |
| dec. 2024 – iul. 2026 | 85 |
| aug. 2026 – oct. 2026 | 440 |

Fiecare ruptură corespunde unui eveniment care ar trebui documentat în comunicarea statistică.

![M4](../analysis/ml/M4_regimuri_cereri.png)

---

## D. NLP pe corpusul de documente

### N1. Corpusul
- **116 documente, 3.654 de pagini, 1,3 milioane de cuvinte:** 83 în engleză, 33 în română.
- **Provenință:**
  - IGI: buletine, analize, comunicate;
  - strategii naționale, ANOFM, Ministerul Educației;
  - AIDA;
  - UNHCR: rapoarte și 56 de documente ale grupurilor de lucru;
  - EUAA, CE, FRA, UNICEF.

### N2–N3. Audit automat de coerență (extragere de afirmații numerice)
- **Metodă:**
  - Extragere pe bază de reguli, în română și engleză, a cifrelor despre cereri de azil și beneficiari de protecție temporară.
  - Atribuirea anului: cel mai apropiat an care precede cifra.
  - Detectarea perioadelor parțiale sau cumulate.
  - **Clasificator de acoperire:** sub-populații, centre, proceduri, alte țări.
  - Excluderea notelor de subsol lipite de numere.
- **Rezultat:**
  - 103 afirmații extrase;
  - 49 sunt despre sub-populații sau altă arie;
  - 28 sunt incomparabile (perioadă parțială, cumul, an lipsă);
  - 16 sunt, numeric, sub-totaluri (sub 20% din totalul anului);
  - **10 sunt comparabile cu Eurostat, și toate se încadrează în ±5%**: 8 coerente, 2 cu diferențe minore (2467 vs 2400 în 2024).
- **Validare manuală** (40 de afirmații, eșantion aleator):

| Măsură | Rezultat | IC 95% |
|---|---|---|
| Precizia valorii | 85% | [71%; 93%] |
| Precizia anului | 93% | [79%; 98%] |
| Corectitudinea deciziei de audit | 97,5% | [87%; 99,6%] |
| Recall pe totalurile naționale din eșantion | 4/6 | – |

  Un al doilea codor (trecere asistată de AI, Claude, nu un om) dă kappa Cohen = 1,0 pe an, 0,66 pe decizia de audit și 0,25 pe „valoare corectă”, criteriu pe care cei doi codori l-au citit diferit (`../analysis/statistica/kappa_validare.json`).
- **Interpretare:**
  - Cifrele principale sunt coerente.
  - Spațiul informațional e însă **fragmentat**: aproape jumătate dintre cifrele publicate sunt sub-totaluri fără total de referință.
  - Auditul automat scalează D6 de la 13 verificări manuale la peste 100 de afirmații, pentru orice țară care are documente în PDF.

![N3](../analysis/nlp/N3_audit_coerenta.png)

### N4. Amprenta citărilor
Am numărat mențiunile la 10.000 de cuvinte, pe tip de document:
- **data.gov.ro: 0 mențiuni în tot corpusul.** Datele deschise publicate de IGI nu sunt citate nicăieri, nici chiar de IGI.
- **Eurostat:** 0 mențiuni în documentele IGI și în strategiile naționale; apare în 11 din 116 documente.
- **INS:** apare în 8 documente, aproape doar în cele de educație și ocupare. Ilustrează lipsa institutului național de statistică din acest domeniu.

Pentru D7, asta e o dovadă directă: datele structurate există, dar nu sunt legate de niciun produs care le folosește.

![N4](../analysis/nlp/N4_amprenta_citari.png)

### N5. Topic modeling (TF-IDF + NMF, 8 topicuri calculate pe limbă; în română, unul e retras pentru că e format din nume de persoane, deci 7 raportate)
- **Documentele în engleză:**
  - procedura de azil și instanțele;
  - servicii pentru refugiați;
  - sondaje pe gospodării;
  - detenție și primire;
  - educație;
  - frontieră;
  - protecție temporară și integrare;
  - politica UE.
- **Documentele în română:**
  - activitatea IGI;
  - educație (indicatori);
  - finanțare și plan de acțiune;
  - ședere și muncă;
  - azil și centre;
  - sondaje;
  - educație (sistem).
- **Utilitate:** arată că documentele de politici (strategii) acoperă finanțare și acțiuni, nu indicatori statistici. Asta susține extensia Data Use (H6).

*Figura topicurilor pe corpusul românesc (N5 RO) nu e publicată: una dintre teme e formată din nume de persoane dintr-o listă de autori (vezi `DATE_BRUTE.md`).*

![N5 EN](../analysis/nlp/N5_topicuri_en.png)

---

---

## E. Extinderi după recitirea temei

### E-T. Test de scalabilitate pe 31 de țări (`analysis/comparatie_tari.py`)
- **Întrebarea din grila de jurizare:** „Can the approach reasonably be applied in other countries?”
- **Ce am făcut:** am rulat aceleași componente automate pe toate țările UE și AELS, folosind:
  - **data.europa.eu**, catalogul european care preia portalurile naționale: 4.166 de înregistrări, din care 1.278 de seturi relevante după filtrul pe titlu;
  - **Eurostat**, pentru actualitate și completitudine.
- **Reguli identice cu pilotul:**
  - editorii sunt clasificați după tip (institut de statistică, autoritate de migrație, situații de urgență, altele);
  - seturile operaționale (centre, plăți, locații) sunt excluse de la acoperire;
  - pentru D5 se folosește **scorul oficial MQA**, cu pragul „good” la 221.

| | România | Mediana țărilor cu date |
|---|---|---|
| Seturi | 424 (locul 2) | 7 |
| Acoperire statistici de bază | 0,4 (locul 6) | 0,2 |
| Format deschis | 100% | 80% |
| % metadate MQA ≥ good | **12%** (al 4-lea cel mai slab din 21) | 92% |
| Zile de la ultima actualizare | 10 | 78 |
| Seturi operaționale, nu statistice | 38% | 0% |
| Publică institutul de statistică? | nu | da în 10 din 31 de țări |

- **8 țări nu au niciun set relevant pe portalul european:** CZ, EE, FI, HU, MT, PT, IS, NO.
- **Volumul și acoperirea sunt corelate** (Spearman ρ = 0,83), dar volumul ascunde problemele României: date operaționale și metadate slabe.
- **Actualitatea pe Eurostat:** România publică cu o întârziere de 1 lună la cereri și 2 luni la stocul PT, ca majoritatea țărilor.
- **Concluzie:** componentele D1, D2, D3 și D5 se pot calcula **automat pentru orice țară europeană, la cost zero**. Iar verdictul automat pentru România (metadate slabe, institut de statistică absent) confirmă independent constatările manuale.

![T1](../analysis/tari/T1_portaluri_nationale.png)
![T3](../analysis/tari/T3_eurostat_actualitate.png)

### E-R. Recensământul 2021: INS publică totuși apatrizii (corecție)
- **Sursa:** tabelul 1.18 (XLS), „Populația rezidentă după cetățenie”, are o coloană **„Apatrid”**.
- **Ce conține:** **61 de persoane** (30 bărbați, 31 femei), pe macroregiuni și județe. **387 de celule** sunt ascunse cu „*” pentru confidențialitate, exact practica care lipsește din fișierele IGI.
- **Corecție:** apatrizii nu mai sunt notați ca nepublicați de INS: S6 intră în D1 și D2. Seria anuală completă e în INS TEMPO, matricea POP105B (vezi mai jos).
- **Coerență (C12):** recensământul dă 61, UNHCR dă 316 pentru 2021, adică **de 5,2 ori mai mulți**. Conceptele diferă: recensământul folosește cetățenia autodeclarată, UNHCR evidența administrativă. IROSS documentează că recensămintele subestimează apatridia. Diferența nu e explicată în metadatele niciunei surse.

### E-D. Dizabilitatea (cerută explicit în Task Outline)
- Am adăugat-o ca a cincea dimensiune la D4.
- Nicio sursă națională despre persoanele strămutate nu oferă dezagregare pe dizabilitate, deci dizabilitatea nu aduce puncte în D4.
- Pentru replicare propunem setul scurt **Washington Group** drept standard.

### E-A. Accesibilitatea tehnică a PDF-urilor (`analysis/accesibilitate.py`)
Am auditat 22 de PDF-uri naționale și 31 internaționale, pe patru criterii.

| Criteriu | Național | Internațional | Fisher p |
|---|---|---|---|
| Structură etichetată (pentru cititoare de ecran) | 95% | 77% | 0,12 |
| Limbă declarată | 100% | 77% | 0,03 |
| Titlu în metadate | **18%** | 45% | 0,08 |
| Strat de text | 95% | 100% | 0,42 |

- **Concluzie:** PDF-urile naționale **nu** sunt mai puțin accesibile; scorul global nu diferă (Mann–Whitney p = 0,98). Presupunerea noastră inițială era greșită.
- Punctul slab e titlul din metadate, care afectează căutarea. PDF-urile naționale sunt și de ~9 ori mai mari pe pagină (0,38 față de 0,04 MB/pagină).

![A1](../analysis/accesibilitate/A1_accesibilitate_pdf.png)

### E-F. Testul de găsibilitate pe data.gov.ro
Am rulat 12 căutări pe care le-ar face un utilizator și am notat poziția primului set IGI cu statistici.
- **MRR = 0,38**: 7 căutări găsesc un set IGI în primele 10 rezultate, iar 5 nu găsesc niciunul în primele 50.
- „azil” și „cereri de azil” dau un set IGI pe locul 1.
- „**refugiați**” dă 482 de rezultate, dar niciun set IGI în primele 50, pentru că domină centrele de tranzit IGSU.
- „solicitanți azil” dă 0 rezultate, iar „protecție internațională” și „apatrizi” nu găsesc nimic.
- **Concluzie:** vocabularul utilizatorului nu se potrivește cu titlurile seturilor. E o componentă automată și replicabilă pentru D7.

![A2](../analysis/accesibilitate/A2_gasibilitate.png)

### E-S. Raportarea ODD
- Indicatorul ODD 10.7.4 (refugiați pe țara de origine) apare pentru România în baza globală ONU: 26 de ani de date, cu sursa „UNHCR based on national data”.
- Nu apare în niciun tabel TEMPO, inclusiv în tabelele „Țintă” pentru dezvoltare durabilă.
- Diseminarea prin ODD trece deci prin canalul internațional, nu prin cel național.

### Scorurile actualizate

| D1 | D2 | D3 | D4 | D5 | D6 | D7 | Dimensiune |
|---|---|---|---|---|---|---|---|
| 83,3 | 18,8 | 33,3 | 15,0 | 58,3 | 33,3 | 50,0 | **47,2** |

- Indicatori: I1 77,5 · I2 39,6 · I3 24,4; scorul e media celor trei (`analysis/v2/rezultate_v2.json`).
- Analiza de sensibilitate Sobol: interval 90% 31,3–67,6, P(scor ≥ 50) = 0,38; codurile necunoscute mută scorul doar între 42,1 și 55,4. Intervalul e de incertitudine metodologică, nu un interval de încredere statistic.
- **Date noi (a doua recoltare):**
  - Eurostat **migr_pop1ctz** arată că INS transmite anual numărul de apatrizi (268–319; 297 la 1.1.2022), și îl publică în TEMPO (matricea POP105B, găsită la verificarea surselor din 3 decembrie 2026). Avem deci trei cifre oficiale (61 / 297 / 316) și o nouă verificare, C13 (INS vs INS).
  - **migr_resvalid** completează S4: 4.594 de permise valabile pentru refugiați și protecție subsidiară la finalul lui 2025.
  - **migr_asyunaa** adaugă minorii neînsoțiți.
  - **Demografia UNHCR** adaugă sexul și vârsta (grupe nestandard).
- **La reîncercare** (01:22 UTC), site-urile IGI și fed.mai.gov.ro au răspuns cu 200. Erorile 502 au fost intermitente, deci D7 primește 0,5 la acces stabil. Au fost recuperate arhiva evaluărilor și documentele AMIF.
- **Documentele AMIF:** cu regula corectată, Programul Național AMIF 2021–2027 are 8 afirmații statistice, dintre care 1 cu sursă (Eurostat); raportul de performanță 2024 nu are niciuna (`5_EXTENSIE_BONUS.md`). Cifra anterioară (46 de afirmații, 3 cu sursă) nu se poate reproduce cu regula actuală și a fost înlocuită.
- **Comitetul de Monitorizare AMIF:** UNHCR e membru, dar nicio organizație a refugiaților nu e.
- Ponderile celor trei indicatori explică aproximativ 80% din varianța scorului (Sobol); alegerea statisticilor, aproximativ 6%.

## Ce schimbă analiza în propunerea IncNav

| Constatare | Efect asupra indicatorilor |
|---|---|
| Tabelele nu se adună (E9) | D5 primește elementul „notă despre rotunjire și neaditivitate” |
| Acoperire nedocumentată detectabilă automat (M1, H1) | Metodă propusă: **monitorizare cu change-point** a seriilor publicate, ca alertă pentru D5 și D6 |
| Anomalii fără notă (M2) | Indicator de suport: proporția lunilor-anomalie care au notă explicativă |
| Fragmentarea cifrelor (N3: 49 din 103 sunt despre sub-populații) | D6 extins: proporția afirmațiilor publicate care își declară universul |
| data.gov.ro citat de 0 ori (N4) | D7: „datele deschise sunt legate din produsele producătorului” → dovadă cuantificată |
| Celule mici (H5) | Semnal (flag) do-no-harm lângă D4 |
| Profilul PT neobișnuit, dar nu unic (M3) | D6 raportează un conflict de definiții, nu o eroare |
| Nicio sezonalitate clară detectată (E8, putere mică) | D3: nicio schimbare; întârzierile nu au fost modelate față de volumul de muncă |

## Limite

- Eșantioanele sunt mici (22 de luni, 27 de fișiere). De aceea am folosit teste exacte și neparametrice.
- Datele Eurostat sunt rotunjite și se pot revizui.
- Clusterizarea compară practici naționale diferite. Rezultatul e descriptiv, nu cauzal.
- Extracția NLP se bazează pe reguli, cu precizia validată pe 40 de cazuri de un singur analist. Recall-ul pe totaluri e 4 din 6.
- Topic modeling e exploratoriu: topicurile sunt interpretate de analist.
- Nu am folosit modele lingvistice mari (LLM): nu sunt reproductibile offline și nu se potrivesc regulilor de reproductibilitate ale concursului. Regulile de extragere sunt publice și auditabile.
