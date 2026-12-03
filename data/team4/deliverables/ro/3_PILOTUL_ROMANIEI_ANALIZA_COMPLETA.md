# Pilotul României: analiza completă
**UNHCR Datathon 2026 · Statonauts (Team 4) · IncNav – Data Dissemination**

> **Metodologia v2.2 e principală din 1 dec. 2026** (`METHODOLOGY_AUDIT_V2.md`): România **42,5** (interval 90%: 29,2–58,6). Versiunile anterioare sunt păstrate: v1 49,8, v2 45,7, v2.1 43,7. Secțiunile 1–9 au fost scrise cu v1 și sunt păstrate ca baseline; testele și constatările lor nu se schimbă. S-au schimbat doar formulele de scor.

## 0. Rezultatele în metodologia v2.2

| | România | Bulgaria* | Polonia* |
|---|---|---|---|
| D1 Disponibilitate | 83,3 | 50,0 | 83,3 |
| D2 Format și licență, ponderat cu acoperirea | 18,9 | 16,7 | 62,5 |
| D3 Actualitate, pe statistică, praguri pe periodicitate | 33,3 | 32,6 | 46,5 |
| D4 Dezagregare, matrice, ponderată cu acoperirea | 14,4 | 20,0 | 41,7 |
| D5 Metadate, prezente și corecte | 58,3 | 50,0 | 83,3 |
| D6 Coerență, 6 locuri fixe | 33,3 | 91,7 | 91,7 |
| D7 Găsibilitate, neutră instituțional | 50,0 | 50,0 | 80,0 |
| I1 · I2 · I3 | 66,7 · 36,8 · 23,9 | 50,0 · 52,8 · 26,3 | 81,7 · 79,2 · 44,1 |
| **Scorul v2.2 (media celor 3 indicatori)** | **42,5** | **43,0** | **68,3** |
| interval 90% · P(≥ 50) | 29,2–58,6 · 0,21 | 32,1–51,3 · 0,11 | 52,0–80,4 · 0,97 |
| limitele pentru valorile necunoscute | 40,6–44,3 | 42,1–44,0 | 64,2–72,5 |
| v2.1 (1 dec., înainte de ponderea cu acoperirea) | 43,7 | 43,0 | 68,3 |
| baseline v1 (media celor 7) | 49,8 | 53,4 | 76,5 |

\* coduri preliminare, asistate de AI; de verificat de doi oameni (sarcinile P și V din laborator).

România coboară de la „la limită” (v1) la „scăzut”. Motivele principale:
- deciziile apar o dată în 8 trimestre cerute (PDF, la circa 105 zile după an);
- apatrizii apar o dată pe an în INS TEMPO (POP105B), fără o dată de publicare confirmată;
- puține statistici au defalcări;
- fișierul structurat de azil acoperă doar 38,5% din solicitanți (ucrainenii), iar fișierul de protecție temporară numără permisele emise, nu stocul. v2.2 creditează o publicare doar pentru partea din populație pe care o acoperă, ceea ce scade D2–D4. Bulgaria și Polonia nu se schimbă, pentru că publicările lor structurate acoperă toată populația.

Pe 20.000 de scenarii comune, Polonia e peste celelalte două țări (P = 1,00). România − Bulgaria = −0,5 (interval 90%: −11,1 până la 11,0), deci cele două nu se ordonează.

În v2.2, propunerile duc România la 87,0 (primele 12), 93,4 (14) și 100 (18). Ultimele patru adaugă defalcări (sex și clase standard de vârstă, cetățenie pentru cererile în curs și stocurile de protecție, vârstă pentru apatrizi) și reconciliază deciziile în primă instanță cu Eurostat. Eurostat primește deja deciziile, cererile în curs și protecția temporară pe cetățenie, sex și vârstă (`migr_asydcfstq`, `migr_asypenctzm`, `migr_asytpsm`). Stocul de protecție (`migr_resvalid`) are cetățenia, dar nu sexul și vârsta, deci partea aceea ar fi o tabulare nouă. Vârsta apatrizilor nu e în extrasul nostru Eurostat.

## 0b. Disponibilitatea datelor, fezabilitatea și limitele (Task Outline, livrabilul 3)

E un test exploratoriu al indicatorilor și al metodei. Nu e o evaluare IncNav oficială sau o clasificare a României.

**Disponibilitatea datelor (România, canale naționale, 24–30 nov. 2026).**

| Ce | Constatare | Sursa |
|---|---|---|
| statistici de bază publicate național | 5 din 6 (S1, S2, S4, S5, S6) | `analysis/v2/coduri_v2.json` |
| produse, dar nepublicate | 1 (S3 cereri în curs), transmisă la Eurostat; S4 apare doar într-un comunicat IGI (17.07.2026) | Eurostat `migr_asypenctzm`, `migr_resvalid` |
| publicate ca date structurate | 3 din 6 | fișa de codare |
| publicări structurate care acoperă toată populația | 33,3%: foaia de azil acoperă doar ucrainenii, iar foaia de protecție temporară numără permise, nu stocul | `rezultate_v2.json → diagnostice_v2` |
| licență deschisă declarată | 2 din 3 verificate (data.gov.ro CC-BY-4.0); tabelul INS din recensământ nu e verificat; site-ul IGI declară doar „Copyright” | catalogul CKAN, paginile arhivate |
| reutilizabile fără muncă manuală | 0 din 3 fișiere structurate. Seria IGI e împărțită în 156 de fișiere, fiecare foaie are două tabele alăturate, iar tabelul recensământului are un titlu și rânduri goale deasupra antetului. | testul de parsare cu `pandas` |
| disponibile în ucraineană sau engleză | 0 din 7 statistici publicate național | diagnosticul C5 |

**Fezabilitatea.**
- **Accesul:** toate dovezile sunt publice și nu cer autentificare; fiecare cifră poate fi urmărită într-un registru de dovezi cu 333 de înregistrări și hash-uri SHA-256.
- **Ce se poate automatiza:**
  - referința internațională (Eurostat SDMX, API-ul UNHCR);
  - inventarele portalurilor (API-uri CKAN);
  - verificările de coerență și de actualitate;
  - scorarea.
- **Ce cere un om:**
  - PDF-urile și site-urile naționale;
  - declarațiile de licență;
  - dacă metadatele sunt *corecte*;
  - ce publicare acoperă ce populație.

  Un codor are nevoie de circa 2,5–4 ore pe țară (piloții pentru Bulgaria și Polonia).
- **În afara UE:** fără Eurostat, verificările de coerență au nevoie de altă referință externă. Benchmarkul arată că verificările interne singure dau alarme false pe fiecare control negativ. Screeningul non-UE din IncNav-X (Ucraina, Serbia, Moldova) folosește UNHCR ca referință.

**Limite.**
- Codurile v2 pe statistică au fost extrase cu asistență AI și nu au fost încă verificate de doi oameni independenți (sarcina V din laborator).
- Pragurile de actualitate sunt convenții.
- Ponderile indicatorilor sunt normative și conduc cea mai mare parte a incertitudinii metodologice (efectul total Sobol 0,66–0,87).
- Selecția celor 6 statistici ne aparține și e a doua sursă de incertitudine.
- Rezultatele sunt valabile la data extragerii; Eurostat își revizuiește cifrele lunare.

> **Structura baseline-ului v1.** Scorul venea din 3 indicatori: I1 Disponibilitate și găsire (D1, D7) 66,7 · I2 Format deschis și documentat (D2, D5, D6) 45,2 · I3 Actualitate și detaliu (D3, D4) 48,4. Analiza de mai jos lucrează pe cele 7 componente D1–D7; scorul de 49,8 e media lor. Diagnosticul (canalul C1–C4, limba C5) e în afara scorului.

Date accesate pe 24.11.2026. Fiecare cifră din acest raport e refăcută de o singură comandă:
```bash
bash run_all.sh
```
Folosește Python 3.12.10 (singura versiune testată) cu numpy, pandas, scipy, statsmodels, scikit-learn, ruptures și PyMuPDF, toate cu versiuni fixate, cu sămânța aleatoare 2026.

Versiunea interactivă este aplicația [IncNav Dissemination Lab](https://claude.ai/artifact/7GRWWUyLRga6uwRNKGe5ef). Figurile din `analysis/*/` au etichete în română; analiza EDA, statistică, ML și NLP completă în română e în `3_ANALIZA_COMPLETA_EDA_STATISTICA_ML_NLP.md` și `3b_ANALIZA_STATISTICA_RO.md`.

| Partea | Script | Rezultate |
|---|---|---|
| indicatorii D1–D7, verificările încrucișate, Monte Carlo | `analysis/pipeline.py` | `analysis/out/` |
| testele de ipoteză H1–H7 | `analysis/statistica.py` | `analysis/statistica/` |
| analiza exploratorie E1–E10 | `analysis/eda.py` | `analysis/eda/` |
| machine learning M1–M4 | `analysis/ml.py` | `analysis/ml/` |
| text mining N1–N6 | `analysis/nlp.py` | `analysis/nlp/` |
| testul de scalabilitate pe 31 de țări | `analysis/comparatie_tari.py` | `analysis/tari/` |
| verificarea validității față de SPI (Banca Mondială) | `analysis/validitate.py` | `analysis/validitate/` |
| accesibilitatea PDF-urilor și găsibilitatea pe portal | `analysis/accesibilitate.py` | `analysis/accesibilitate/` |

---

## 1. Rezultatele pe scurt (baseline v1)

*Cifra principală curentă e v2.2 (§0): România 42,5, „scăzut”. Acest tabel e baseline-ul v1.*

| | D1 Disponibilitate | D2 Format deschis | D3 Actualitate | D4 Dezagregare | D5 Metadate | D6 Coerență | D7 Găsibilitate | **Dimensiunea** |
|---|---|---|---|---|---|---|---|---|
| Scor | 67 | 25 | 67 (calculat 100, plafonat la D1) | 30 (+ semnal) | 64 | 46 | 50 | **49,8** |
| Categorie | Ridicat | Scăzut | Ridicat | Scăzut | Ridicat | Scăzut | Ridicat | **Scăzut, la limită (P(ridicat sau mai bine) = 0,50)** |

D3 e plafonat la D1, ca în ODIN: actualitatea nu poate depăși disponibilitatea. Monte Carlo (20.000 de extrageri care variază ponderile, pragurile și fiecare cod parțial) dă atunci un interval 90% de 39,7–58,8 (valoarea motorului aplicației, folosită peste tot; pipeline.py dă 58,9, cu alt generator aleator), iar niciun indicator nu domină: ponderea lui D2 mișcă cel mai mult scorul (Spearman ρ = −0,55), apoi D4 (ρ = −0,45). Fără plafon, scorul ar fi 54,6 (41,5–69,2), condus de D3 (ρ = 0,72). De aceea prezentăm **profilul**, nu doar categoria.

## 2. Douăsprezece constatări, fiecare susținută de un test sau de o numărătoare reproductibilă

1. **O subpopulație nedocumentată.** Foaia lunară de date deschise a IGI despre cererile de azil se potrivește cu cifra Eurostat pentru *cetățenii ucraineni* în 20 din 22 de luni, iar cu totalul doar în 2 (McNemar exact, unilateral p = 6,1·10⁻⁵, bilateral 1,2·10⁻⁴, p_Holm = 3,0·10⁻⁴; concordanța CCC 0,99 cu ucrainenii vs 0,79 cu totalul). Direcția a fost aleasă după ce ne-am uitat la date, deci testul e post-hoc. Raportul IGI pe 2025 o confirmă: „37 de cereri depuse de cetățeni ucraineni”, exact suma celor douăsprezece fișiere. Citit ca total, fișierul subestimează anul 2025 cu 97% și octombrie 2026 cu 44%.
2. **Acoperirea se schimbă temporar, fără anunț.** În iulie–august 2026, aceeași foaie urmărește totalul, apoi revine la ucraineni în septembrie și octombrie. PELT găsește schimbarea din iulie fără supervizare (stabil pentru penalizări de 0,5×–2×), dar un singur punct de ruptură descrie episodul ca permanent; un model cu fereastră temporară îl descrie exact (auditul din 28.11.2026, A1).
3. **O cifră, două definiții.** Valoarea protecției temporare din decembrie 2025 (201.890) e descrisă de IGI ca permise emise din 2022 (cumulat) și de Eurostat ca stoc la sfârșitul lunii. În 2024, cele două surse diferă cu 9,8% (162.147 vs 179.735).
   - Am testat dacă seria e de fapt cumulată și am **respins** ipoteza: regresia OLS ΔStoc = a + b·Acordări dă a = −419 (IC 95%: −569 până la −269) și b = 1,02; testul comun a = 0 și b = 1 dă F(2, 52) = 25,8, p = 1,7·10⁻⁸, robust la erori HAC. Din identitatea stoc–flux, datele agregate identifică doar G − ΔS ≈ 419 − 0,02·G pe lună: ieșiri nete după revizii și ajustări, nu ieșirile ca atare.
   - Raportul dintre stoc și acordările cumulate al României (0,93) e peste 87% dintre țări (nu îl numim retenție: nu sunt urmărite persoane).
   - Zero scăderi lunare în 54 de luni pare rar într-un binomial cumulat (p = 0,001), dar nu într-un beta-binomial care lasă țările să difere (P = 0,13); îl tratăm ca exploratoriu. Într-o grupare a 31 de țări (KMeans k = 3, silhouette 0,48), România stă cu Ungaria și Grecia.
   - Concluzie: un conflict de definiție, nu o eroare de date.
4. **Apatridia: trei cifre oficiale.** Recensământul 2021 publică 61 de apatrizi (autodeclarare, celule mici suprimate). Statisticile de populație transmise de INS la Eurostat arată 297 la 1 ianuarie 2022 (268–319 pe an din 2015), iar aceeași serie apare în TEMPO (matricea POP105B; am ratat-o până la verificarea surselor din 3 decembrie 2026). UNHCR raportează 316 pentru 2021. Nicio metadată nu explică diferențele; IROSS avertizează că recensămintele bazate pe autodeclarare subestimează apatridia.
5. **Totalurile anuale diferă peste rotunjire.** Totalurile anuale de azil ale IGI și Eurostat diferă cu +57 (2023) și +67 (2024). Ambele depășesc diferența maximă pe care o poate produce rotunjirea: cu valori întregi rotunjite la cel mai apropiat multiplu de 5, fiecare lună diferă cu cel mult 2, deci un an cu cel mult ±24 (±30 în aproximarea continuă). E o limită aritmetică, nu o probabilitate; testul z inițial (z = 11–13) e păstrat ca analiză istorică. Metadatele Eurostat explică direcția diferenței (cazurile Dublin sunt excluse), dar nu mărimea ei. UNHCR diferă din nou, cu până la −7,4%.
6. **Tabelele publicate nu se adună.** Fiecare valoare Eurostat e rotunjită la 5. De aceea, părțile pe cetățenii diferă de total în 95% din luni (cu până la 35 de persoane), grupele de vârstă în 40% din celule și categoriile de sex în 22%. Metadatele seturilor (ESMS) spun că „Data are rounded to the nearest 5”; în metadatele verificate (paginile ESMS ale seturilor de azil folosite aici) nu apare consecința: părțile pot să nu se adune la total.
7. **Celulele mici sunt publicate neprotejate.** În foaia lunară de azil a IGI, 81% din celulele nenule au 1–4 persoane (IC Wilson 95%: 67–90%). Recensământul, în schimb, suprimă 387 de celule mici cu „*”.
8. **Mai regulat, nu mai repede.** Fișierele lunare nu sunt publicate semnificativ mai repede decât fișierele săptămânale de dinainte (Mann–Whitney p = 0,27, δ Cliff = 0,08). Regularitatea pare mai bună (27/27 de luni vs 83/97 de săptămâni, Fisher p = 0,026), dar nu și după corecția Holm pe familia de 8 teste (p_Holm = 0,077). Raportul anterior spunea 0,051, dintr-o familie mai mică. Lipsa semnificației nu dovedește egalitatea: diferența de întârziere e de 7 zile, cu un IC 95% bootstrap pe loturi de −8 până la +18.
9. **Greu de găsit.** În 12 căutări realiste pe data.gov.ro, rangul reciproc mediu (MRR) e 0,38. „refugiați” întoarce 482 de rezultate și nicio statistică IGI în primele 50, „solicitanți azil” nu întoarce niciuna, iar „apatrizi” nu găsește nimic. În 116 documente (3.654 de pagini), **data.gov.ro e citat de 0 ori**.
10. **Totalurile principale sunt coerente, dar cifrele sunt fragmentate.** Auditul NLP a extras 103 cifre:
    - toate cele 10 care pot fi comparate cu Eurostat sunt în limita de 5%;
    - 49 descriu un subgrup sau altă țară, iar 28 o perioadă parțială sau fără an, de cele mai multe ori fără totalul alături;
    - validarea manuală pe 40 de cazuri: precizia valorii 85% (IC 71–93%), decizia de audit 97,5%. Eșantionul a fost codat pe o versiune anterioară a regulilor, iar al doilea codor a fost asistat de AI; dezechilibrul claselor e puternic (28 din 40 „necomparabil”), deci raportăm și acuratețea echilibrată (0,99) și PABAK (0,75 pentru corectitudinea valorii, κ = 0,25). Validarea umană nouă, pe regulile actuale, e în așteptare.
11. **Documentele de politici spun rar de unde le vin cifrele.** Patru documente naționale de politici conțin 24 de afirmații statistice despre persoanele strămutate și apatride. Doar 3 numesc o sursă, iar niciunul nu citează Eurostat. O constatare anterioară, că atribuirea a scăzut de la 56% la 8% între cele două strategii, a fost **retrasă**: a doua codare a arătat că regula număra „Responsabil: MAI prin IGI” drept sursă (κ = 0).
12. **Scalabil fără cost.** Părțile automatizabile din D1, D2, D3 și D5 au rulat pe 31 de țări prin data.europa.eu:
    - România e a 2-a după volum (424 de seturi) și a 6-a după acoperire, dar a 4-a cea mai slabă din 21 la calitatea metadatelor (12% din seturi la nivelul „bun” MQA, față de o mediană de 92%);
    - 38% din seturile ei sunt înregistrări operaționale (centre de tranzit, plăți);
    - institutul de statistică nu publică niciunul, în timp ce în 10 din 31 de țări institutul de statistică publică.

## 3. Teste statistice (o familie de 8, ajustată Holm)

H1 a fost formulată după ce ne-am uitat la date, deci e un test post-hoc. Valoarea p descrie cât de puternic e tiparul; nu e o confirmare preînregistrată. Celelalte teste verifică afirmații făcute înainte de testare.

| | Ipoteza | Testul | Efectul | p (Holm) | Verdict |
|---|---|---|---|---|---|
| H1 | foaia deschisă de azil = doar ucraineni | McNemar exact (unilateral); Wilcoxon | 20/22 de luni se potrivesc cu ucrainenii; MAE 6,2 vs 81,8; excepția temporară iul.–aug. 2026 | 3,0·10⁻⁴; 1,6·10⁻⁴ | susținută (post-hoc) |
| H2 | stocul PT nu scade niciodată, spre deosebire de alte țări | binomial exact față de rata cumulată; beta-binomial | 0/54 scăderi vs 12% în rest | 4,0·10⁻³ (beta-binomial P = 0,13) | exploratorie; nu e un cumul pur (test comun p = 1,7·10⁻⁸) |
| H3a | fișierele lunare sunt mai rapide | Mann–Whitney, Hodges–Lehmann; bootstrap pe loturi | mediana 17 vs 24 de zile; δ = 0,08 | 0,53 | neconcludentă |
| H3b | fișierele lunare sunt mai regulate | Fisher exact | 27/27 vs 83/97 | 0,077 | nesemnificativă după Holm |
| H4 | IGI ≠ Eurostat peste rotunjire (2024) | limita deterministă de rotunjire (testul z, istoric) | +67 > limita ±24 | – (aritmetic) | susținută |
| H5 | celulele mici sunt neprotejate | Wilson; Fisher CA vs PT | 81% din celulele nenule de azil | binomialul față de 0 nu are sens | susținută descriptiv (semnal de triere) |
| H6 | atribuirea sursei a scăzut (Data Use) | Fisher; IC Newcombe | regula v1 invalidă (κ = 0); regula corectată: 0/1 → 3/15 | 1,0 | **retrasă** |
| H7 | ce conduce categoria | MC Dirichlet; Spearman; momente analitice | cu D3 plafonat: D2 ρ = −0,55 (MC complet) / −0,59 (doar ponderi), P(ridicat) = 0,50 (fără plafon: D3 ρ = 0,72, P(ridicat) = 0,70) | – | descriptivă |

## 4. Analiza exploratorie (contextul indicatorilor)

| | Tema | Rezultat |
|---|---|---|
| E1 | Volumul | 27.775 de cereri din ianuarie 2022 până în octombrie 2026. Pe ani: 12.360, 10.100, 2.400, 1.185 și 1.730 (2026, zece luni). Vârful a fost în martie 2022 (4.315). |
| E2 | Compoziția | S-a schimbat puternic în timp (χ² = 12.054, df = 40, V Cramér = 0,33). Concentrarea (HHI) a crescut de la 0,15 la 0,40 în 2026, iar numărul de cetățenii a scăzut de la 43 la 22. |
| E3 | Sexul și vârsta | Ponderile femeilor (11–32%) și ale minorilor (9–30%) oscilează cu mixul de cetățenii (Cochran–Armitage p < 10⁻⁵). Fără defalcarea pe cetățenie, schimbările acestor ponderi sunt deci greu de interpretat. |
| E5 | Recunoașterea | Rata brută a crescut de la circa 20% la circa 50%, dar în interiorul cetățeniilor **nu există o tendință**: un GLM cvasi-binomial pe toate cele 19 cetățenii cu ≥ 100 de decizii dă OR = 1,00 pe an (IC 95%: 0,97–1,04, p = 0,89). Creșterea vine **mai ales** din compoziție: o descompunere Kitagawa 2022→2025 (auditul din 28.11.2026) atribuie compoziției 0,23 din creșterea de 0,29 puncte (78%), iar ratelor mai mari din interiorul cetățeniilor 0,07 (IC 95%: 0,04–0,09). Un coeficient anual nesemnificativ în GLM nu înseamnă deci că toată schimbarea e compoziție (*corectat: un model binomial anterior pe primele 10 cetățenii dădea 1,12, un artefact*). Cetățenia contează cel mai mult (V = 0,72): 0% pentru Bangladesh și Nepal, 90% pentru Palestina. |
| E6 | Cererile în curs | Stocul raportat la intrări a crescut de la 0,8 la 2,6 luni (τ Kendall = 0,66, p = 7·10⁻¹²). |
| E8 | Sezonalitatea | Niciun tipar sezonier clar în cereri (puterea sezonieră STL 0,14; Kruskal–Wallis p = 0,73), cu puțini ani și putere limitată. E vorba despre numărul cererilor; întârzierile de publicare nu au fost modelate față de volumul de lucru. |

## 5. Machine learning: ce adaugă

| | Metoda | Rezultat | Folosul pentru IncNav |
|---|---|---|---|
| M1 | PELT pe distanța logaritmică față de două referințe | o singură ruptură, iulie 2026 | **monitorizarea automată** a seriilor publicate pentru schimbări nedocumentate de acoperire (D5, D6) |
| M2 | Isolation Forest + scor z robust | 8 luni semnalate de ambele (κ = 0,69) | o listă de luni care ar trebui să aibă o notă explicativă |
| M3 | KMeans, Ward, PCA, stabilitate bootstrap pe 31 de țări | România e neobișnuită, dar nu unică | compararea comportamentului de raportare între țări |
| M4 | PELT pe cereri | 4 regimuri: ≈ 910, 201, 85 și 440 pe lună | context; fiecare ruptură merită o notă de publicare |

## 6. Text mining

- **Corpusul:** 116 documente, 3.654 de pagini, 1,3 milioane de cuvinte (83 în engleză, 33 în română).
- **Auditul afirmațiilor:** extragere pe reguli, un clasificator de domeniu, atribuirea anului și filtrarea notelor de subsol. Prima rulare nefiltrată a semnalat zeci de „incoerențe” false. Verificate manual, erau subgrupuri, alte țări sau numere de note. Clasificatorul construit în răspuns face parte din metodă.
- **Amprenta citărilor:** data.gov.ro e citat de 0 ori. Eurostat apare în 11 din 116 documente și niciodată în cele ale IGI. INS apare în 8, mai ales rapoarte de educație și muncă.
- **Teme:** modelare NMF pe TF-IDF, 8 teme calculate pe limbă (o temă românească e reținută pentru că e formată din nume de persoane, deci se raportează 7; stabilitatea între semințe 0,91–0,97, exploratoriu). Documentele de politici se concentrează pe finanțare și planuri de acțiune, nu pe indicatori statistici.

## 6b. Validitatea: măsoară indicatorii ce pretind?

Am rulat o verificare exploratorie a validității convergente și discriminante pe 30 de țări (`analysis/validitate.py`). Am corelat scorul nostru automat pe țară (media componentelor bazate pe portal D1, D2, D3 și D5) cu Statistical Performance Indicators ale Băncii Mondiale pentru 2024.

| Pilonul SPI | Spearman ρ cu scorul IncNav | IC 95% bootstrap |
|---|---|---|
| Pilonul 2, servicii de date (convergent așteptat) | −0,07 | −0,42 până la 0,32 |
| SPI total | 0,31 | −0,07 până la 0,63 |
| Pilonul 3, produse de date | 0,23 | −0,14 până la 0,57 |
| Pilonul 4, surse de date (discriminant așteptat) | 0,15 | −0,22 până la 0,46 |

**Interpretare.**
- Scorurile SPI variază puțin între aceste 30 de țări europene (abaterea standard a SPI total = 3,1), în timp ce scorul nostru merge de la 0 la 82 (abatere standard 27,7). Nu am găsit o asociere clară între capacitatea statistică generală și scorul nostru. Cu un interval restrâns și n = 30, testul nu poate spune dacă capacitatea prezice cum sunt diseminate statisticile despre persoanele strămutate și apatride.
- **Nici validitatea discriminantă nu e demonstrată.** Pilonul discriminant așteptat (surse de date, ρ = 0,15) nu e clar mai slab decât cel convergent așteptat (ρ = −0,07); toate intervalele includ zero și se suprapun.
- **Validitatea convergentă nu e demonstrată.** O parte din motiv e intervalul restrâns. O altă parte e că scorul între țări e o triere bazată pe portal: Finlanda, Portugalia, Slovenia și Norvegia iau scoruri mici pentru că nimic nu e colectat în data.europa.eu, deși pot publica pe propriile site-uri. Tratăm scorul automat între țări ca **triere** și păstrăm codarea manuală (ca în pilotul României) pentru evaluarea propriu-zisă.

## 6b-bis. Variantele de robustețe cerute la recenzie (29.11.2026, v1)

Script: `analysis/robustete/variante_recenzent.py`, tabelele complete în `analysis/robustete/VARIANTE_RECENZENT.md`. **Rezultatul principal de atunci nu se schimbă (49,8).** Variantele sunt verificări de sensibilitate. Bulgaria și Polonia au încă coduri preliminare, asistate de AI.

| Varianta | România | Bulgaria | Polonia | Citire |
|---|---|---|---|---|
| principal (media celor 7) | 49,8 | 53,4 | 76,5 | — |
| D3 pe statistică (D3*), actualitatea necunoscută = 0 / 0,5 / 1 | 45,1 / 47,5 / 49,8 | — | — | actualitatea a fost măsurată doar pentru S1 și S5; S2 și S6 există, dar nu au fost cronometrate. Plafonul min(D3, D1) = 66,7 e egal cu limita de sus a lui D3*, deci **rezultatul principal e capătul optimist**: presupune că cele două serii necronometrate sunt la fel de la zi ca cele lunare |
| D2 împărțit: citibil de mașină / complet | 50,0 / 0,0 | 33,3 / 33,3 | 83,3 / 66,7 | D2 = media lor; ca 8 componente: 46,7 · 50,9 · 76,3 |
| D2c licența deschisă a statisticilor structurate | 66,7–100 | 0 | 50 | România pe statistică: S1 și S5 CC-BY-4.0 pe data.gov.ro, S6 (tabelul INS din recensământ) neverificat. Bulgaria și Polonia: doar un cod de licență pe țară, preliminar. Licența se numără deja în D5 |
| D6 pe un reper comun (azil 2024, 2025, apatrizi recensământ vs UNHCR) | 50,0 → 50,4 | 66,7 → 50,4 | 66,7 → 74,6 | acoperire: RO 3 din 6 statistici verificate, BG și PL 4 din 6. Cu reperul comun, România și Bulgaria sunt la egalitate |
| D6 doar pe cele două verificări de azil | 75,0 → 54,0 | 100 → 55,2 | 100 → 79,3 | verificarea apatrizilor compară concepte diferite (autodeclarare la recensământ vs cifra UNHCR; codată „concepte diferite”, 0 puncte), deci înregistrează lipsa reconcilierii, nu o eroare aritmetică. Fără ea, ordinea nu se schimbă |
| D7 fără „publică institutul de statistică” | 50,0 → 49,8 | 50,0 → 53,4 | 80,0 → 77,3 | găsibilitate neutră instituțional |
| media celor 3 indicatori | 50,7 | 53,2 | 76,3 | ponderi efective în rezultatul principal: I1 2/7, I2 3/7, I3 2/7 (o alegere normativă) |
| media geometrică a celor 7 / a celor 3 | 46,9 / 50,4 | 51,3 / 53,2 | 76,1 / 76,2 | — |
| indicatorul cel mai slab | 45,2 | 50,0 | 71,6 | — |

Ordinea țărilor (Polonia > Bulgaria > România) e aceeași după fiecare regulă de agregare. Doar reperul D6 cu trei verificări aduce România și Bulgaria la egalitate, și o face prin verificarea apatrizilor, care nu e comparabilă conceptual. Pe cele două verificări de azil, ordinea nu se schimbă.

**D4 pe statistică × defalcare (România).** S1 și S5 (fișierele lunare IGI): sex da, vârstă parțial (clase nestandard), cetățenie, localizare și dizabilitate nu. S6 (tabelul 1.18 al recensământului): sex da, localizare da (județe), vârstă nu, cetățenia nu se aplică. S2–S4 nu sunt publicate ca date structurate (0). Matricea D4 = 18,3 pe toate cele 6 statistici, 36,7 pe cele 3 structurate; codul pe țară folosit în scor era 30. **Constatare:** tabelul recensământului dă apatrizii pe județe, în timp ce codul pe țară avea localizare = nu. Merge la verificarea umană (itemul E-D4-loc). Codul de bază rămâne neschimbat până atunci.

## 6c. Recomandările pentru România, în ordinea câștigului de scor (v1, istoric)

Fiecare corectură e aplicată datelor României și rescorată cu același motor (calculat live în aplicație). Câștigurile din tabel sunt cele din v1; calea v2.2 e în §0.

**În v2.2**, cele 18 propuneri dau 42,5 → 87,0 (primele 12) → 93,4 (14) → 100 (18) (`analysis/v2/rezultate_v2.json`). Cele mai mari valori Shapley exacte pe scorul v2.2 (`incnav_x/results/twin.json`, simulat pe codurile reale ale României, nu un efect cauzal): stocul de protecție temporară ca date deschise, declarat stoc (+10,19); stocul de protecție (+8,79); cererile în curs (+8,79); deciziile trimestriale structurate pe cetățenie (+5,94); cererile de azil pentru toate cetățeniile, cu vârstă (+4,16).

| # | Cine | Corectura | Câștig (v1) |
|---|---|---|---|
| 1 | IGI | publicarea stocului de refugiați și de beneficiari de protecție internațională ca date deschise | +7,1 |
| 2 | IGI | publicarea cererilor de azil în curs (stoc) ca date deschise lunare | +7,1 |
| 3 | IGI | publicarea cererilor de azil pentru toate cetățeniile ca date deschise, pe cetățenie, sex și clase standard de vârstă | +5,5 |
| 4 | IGI | o foaie de definiții în fiecare fișier lunar: cine e acoperit, flux sau stoc, rotunjire | +4,7 |
| 5 | INS | publicarea în TEMPO a numărului anual de apatrizi pe care îl trimite deja la Eurostat; explicarea diferenței față de recensământ (61 vs 297) | +4,6 |
| 6 | IGI + Eurostat | publicarea stocului de protecție temporară, declararea stoc vs cumulat, reconcilierea diferenței din 2024 | +4,5 |
| 7 | IGI | o defalcare pe județe sau regiuni | +2,9 |
| 8 | IGI + INS | colectarea și publicarea unei defalcări pe dizabilitate (Washington Group). **Colectare nouă de date.** | +2,9 |
| 9–10 | IGI | linkuri către seturi de pe pagina de statistici; un calendar de publicare | +2,4 fiecare |
| 11 | IGI | o notă de metodologie și contact la fiecare set | +2,0 |
| 12 | IGI / MAI | pagini de statistici accesibile constant (erori 502 intermitente) | +1,2 |
| ! | IGI | do no harm: rotunjirea sau suprimarea celulelor sub 5 înainte de a adăuga defalcări | elimină semnalul |

Toate cele 14 corecturi duceau România în v1 **de la 49,8 la 100** (primele 12 la 97,1; un contrafactual după regulile de atunci, nu o prognoză). Doar o corectură cere colectare nouă de date: defalcarea pe dizabilitate (#8). Celelalte 13 publică, documentează sau leagă date pe care instituțiile le au deja; cele mai multe ajung deja la Eurostat. Defalcarea pe județe (#7) ajunge deja la public prin tabloul de bord UNHCR.

## 7. Ce a schimbat analiza în propunerea noastră

| Dovada | Schimbarea în indicatori |
|---|---|
| acoperire nedocumentată, detectabilă automat (H1, M1) | D5 + un monitor de rupturi propus (realizat în IncNav-X, observatorul) |
| aceeași cifră, două definiții (H2, E10) | D6 înregistrează un conflict de definiție, nu o eroare |
| tabelele nu se adună (E9) | D5 primește elementul „notă despre rotunjire și neaditivitate” |
| celule mici (H5) | semnal de protecție lângă D4 |
| dizabilitatea, numită în Task Outline | D4 are acum 5 defalcări |
| recensământul publică apatrizii | recensământul INS adăugat ca canal național; D1 a crescut de la 50 la 67 |
| INS trimite numărul apatrizilor la Eurostat și îl publică în TEMPO (POP105B, găsit la verificarea surselor din 3 decembrie 2026) | o nouă verificare încrucișată, C13 (INS vs INS); Eurostat completează S4 (permise) și S6 |
| site-ul IGI revine la reîncercare | D7 acces stabil = 0,5 (intermitent), nu 0 |
| vocabularul de căutare nu se potrivește (MRR 0,38) | D7 primește un test automat de găsibilitate |
| cifre fragmentate (NLP) | D6 se scalează prin extragerea afirmațiilor |
| volum ≠ acoperire (31 de țări) | acoperirea se numără pe statisticile de bază EGRISS, niciodată pe numărul de seturi |

## 8. Afirmații retrase după testare

Aceste retrageri fac parte din metodă:
- **„Seria protecției temporare e cumulată.”** Respinsă: ieșirile sunt semnificative (H2).
- **„Publicarea a devenit mai rapidă după 2024.”** Nesemnificativ (H3a).
- **„INS nu publică nimic.”** Greșit: recensământul publică apatrizii.
- **„PDF-urile naționale sunt mai puțin accesibile.”** Greșit: sunt la fel de bune sau mai bune la etichetare și limbă (Mann–Whitney p = 0,98).
- **„Recunoașterea a crescut în interiorul cetățeniilor.”** Un artefact al tăierii la primele 10 și al unui model binomial supradispersat; cu toate cele 19 cetățenii și un model cvasi-binomial nu există o tendință în interiorul cetățeniilor (OR 1,00, p = 0,89).

## 9. Limite

- **Eșantioane mici:** 22 de luni pentru H1, 27 de fișiere lunare, 4 ani pentru H4. De aceea am folosit teste exacte și neparametrice.
- **Revizii:** valorile Eurostat sunt rotunjite și pot fi revizuite după data accesării.
- **Judecata de codare:** nivelurile 1–2 cer judecată, deci codurile parțiale variază în Monte Carlo. O a doua codare, asistată de AI (Claude, nu un al doilea om), dă κ Cohen = 1,0 pe an, 0,66 pe decizia de audit și 0,25 pe „valoare corectă”, un criteriu pe care cei doi codori l-au citit diferit. La H6, a doua codare a invalidat regula de atribuire (constatarea 11). Un codor uman, pe eșantioane noi, rămâne verificarea recomandată.
- **Acoperirea portalurilor:** măsurile între țări depind de ce colectează fiecare țară în data.europa.eu, iar 8 țări nu au acolo niciun set potrivit.
- **Conceptul recensământului:** recensământul măsoară apatridia prin autodeclarare, ceea ce diferă de conceptul IROSS.
- **Fără modele lingvistice mari în extragerea NLP:** regulile de extragere sunt publice și se pot reproduce offline. Separat, codurile v2 pe statistică și a doua codare au fost asistate de AI, ceea ce e declarat peste tot.
- **Fără aproximări ale statutului:** cetățenia ucraineană nu e folosită niciodată ca aproximare a statutului de protecție.
