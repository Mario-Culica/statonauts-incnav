# Analiza statistică: diseminarea statisticilor despre persoanele strămutate în România

> **Structura indicatorilor.** Scorul vine din 3 indicatori: I1 Disponibilitate și găsire (D1, D7), I2 Format deschis și documentat (D2, D5, D6), I3 Actualitate și detaliu (D3, D4). Testele de mai jos lucrează pe cele 7 componente D1–D7.

Date accesate pe 24.11.2026. Codul este în `analysis/statistica.py`, iar rezultatele complete (CSV, PNG, JSON) în `analysis/statistica/`.
Pentru reproducere:
```bash
analysis/.venv/bin/python analysis/statistica.py
```
Rulează în mediul virtual al proiectului, cu numpy 2.0, scipy 1.13, statsmodels 0.14 și PyMuPDF. Seed fix: 2026.

**Pragul de semnificație** este α = 0,05, cu corecție Holm pentru cele 8 teste confirmatorii. Pe lângă valoarea p, pentru fiecare ipoteză raportăm **mărimea efectului** și un **interval de încredere**.

---

## Rezumat

| | Ipoteza | Test principal | Rezultat | Concluzie |
|---|---|---|---|---|
| H1 | Fișierul open data IGI (foaia CA) acoperă doar cetățenii ucraineni, fără să o spună | McNemar exact; Wilcoxon semnat | p_Holm = 2,4·10⁻⁴; 20 din 22 de luni se potrivesc cu UA | **Confirmată** |
| H2 | Seria Eurostat a României pentru protecția temporară e un cumul, nu un stoc | binomial pe scăderi; OLS Δstoc ~ acordări; comparație cu 30 de țări | Interceptul OLS e semnificativ negativ (~420 ieșiri/lună) | **Respinsă în forma tare**; uzura e neobișnuit de mică |
| H3a | Publicarea lunară e mai rapidă decât cea săptămânală | Mann–Whitney | p = 0,27; δ Cliff = 0,08 | **Nesusținută** |
| H3b | Publicarea lunară e mai regulată | Fisher exact | p = 0,026; p_Holm = 0,051 | **Indicativă**, la limită |
| H4 | Totalurile anuale IGI diferă de Eurostat peste eroarea de rotunjire | test z pe modelul de rotunjire | 2023 și 2024 depășesc chiar limita maximă posibilă (±30) | **Confirmată** pentru 2023–2024 |
| H5 | Fișierele IGI publică celule mici (1–4 persoane) neprotejate | binomial; Wilson; Fisher | 81% dintre celulele nenule din foaia CA | **Confirmată** |
| H6 | (Data Use) Atribuirea surselor a scăzut de la SNI 2021–2024 la SNI 2026–2030 | Fisher exact; IC Newcombe | regula v1 invalidată la dubla codare (κ = 0); regula v2: 0/1 → 3/15 | **Retrasă**ă |
| H7 | Ce indicator determină categoria dimensiunii | Monte Carlo Dirichlet; ρ Spearman | D3 (ρ = +0,72) și D2 (ρ = −0,47) | Rezultatul e sensibil la D3 |

---

## H1. Subpopulația nedocumentată din fișierul open data IGI

**Întrebarea:** ce măsoară foaia „CA” (cereri de azil) din fișierele lunare IGI de pe data.gov.ro?
- **H0:** foaia se potrivește la fel de bine cu totalul Eurostat și cu subtotalul pentru cetățenii ucraineni.
- **H1:** foaia se potrivește sistematic mai bine cu subtotalul pentru ucraineni.

**Date:** 22 de luni (ian. 2025 – oct. 2026), comparate cu Eurostat `migr_asyappctzm` (citizen = TOTAL și UA).

**Metodă:**
- Eurostat rotunjește valorile la multipli de 5, deci valoarea reală se află în [v − 2,5; v + 2,5]. O lună „se potrivește” cu o sursă dacă |IGI − Eurostat| ≤ 2,5.
- **McNemar exact** pe perechile discordante: lunile care se potrivesc doar cu UA, față de cele care se potrivesc doar cu totalul.
- **Wilcoxon semnat** pe |IGI − total| față de |IGI − UA|.
- **Acord:** coeficientul de concordanță Lin (CCC), cu IC bootstrap (10.000 de eșantioane), și analiza **Bland–Altman**.

**Rezultate:**
- **Potriviri:** cu UA 20 din 22 de luni, cu totalul 2 din 22. McNemar exact: b = 20, c = 2, p = 6,1·10⁻⁵ (p_Holm = 2,4·10⁻⁴).
- **Wilcoxon:** W = 239, p = 2,6·10⁻⁵.
- **Eroarea absolută medie:** 6,2 cereri față de UA, 81,8 cereri față de total.
- **Bland–Altman:**
  - față de total: bias −81,5, cu limite de acord [−165; +2];
  - față de UA: bias +5,1, unde bias-ul vine din cele două luni anomale.
- **Cele două excepții sunt iulie și august 2026.** În aceste luni foaia urmează totalul (31 față de 30; 527 față de 525), apoi revine la UA (septembrie: 303 față de 305 UA, cu 435 în total).
- **Confirmare independentă:** Analiza IGI 2025 raportează „37 cereri de azil ale cetățenilor ucraineni” în 2025, exact suma celor 12 fișiere.

**Interpretare:**
- Ipoteza nulă se respinge: foaia CA e **subpopulația ucraineană**, iar asta nu e menționat nici în fișier, nici în titlul setului, nici în descrierea de pe portal.
- În plus, **acoperirea se schimbă** în iulie–august 2026 fără nicio notă.
- Un utilizator care folosește fișierul drept total ar subestima cererile de azil din 2025 cu **96,9%**.

![H1](../analysis/statistica/H1_subpopulatie.png)

---

## H2. Stocul de protecție temporară: stoc real sau cumul?

**Întrebarea:** Eurostat definește seria `migr_asytpsm` drept stoc la sfârșitul lunii. Pentru România, valoarea din decembrie 2025 (201.890) coincide cu cifra pe care IGI o descrie drept permise „emise/re-emise de la începutul conflictului”. E seria, de fapt, un cumul?
- **H0:** seria României se comportă ca stocurile celorlalte țări.
- **H1:** seria nu scade niciodată și crește exact cu acordările, adică e un cumul.

**Date:**
- `migr_asytpsm` (stoc) și `migr_asytpfm` (acordări lunare) pentru 31 de țări, martie 2022 – septembrie 2026;
- 54 de tranziții lunare pentru România.

**Metodă:**
1. **H2a.** Am calculat proporția lunilor în care stocul scade, pentru fiecare țară. Apoi am testat cu un **test binomial** probabilitatea ca România să aibă 0 scăderi din 54, dacă ar avea aceeași rată de scădere ca celelalte țări.
2. **H2b.** Am calculat raportul *stoc final ÷ Σ acordări*, adică ce proporție din cei care au primit protecție temporară mai figurează în stoc.
3. **H2c.** Am estimat o regresie OLS ΔStoc_t = a + b · Acordări_t. Un cumul pur ar avea a = 0 și b = 1. Interceptul a estimează ieșirile lunare din stoc.

**Rezultate:**
- **H2a:**
  - România: 0 scăderi din 54.
  - Rata de scădere a celorlalte țări: 12,0% (pooled), cu mediana pe țări 7,3%.
  - P(0 scăderi | H0) = 0,001 (pooled) sau 0,017 (mediana); p_Holm = 0,003.
  - **Însă** Grecia și Ungaria au și ele 0 scăderi.
- **H2b:**
  - România: 0,93.
  - Celelalte țări: mediana 0,74, cu IQR [0,49; 0,89].
  - România se află la **percentila 87**, deci nu e un caz extrem: Spania 0,97, Grecia 0,996.
- **H2c:**
  - b = 1,02, cu IC 95% [0,99; 1,05], și R² = 0,99.
  - Interceptul a = −419, cu IC 95% [−569; −269], deci **semnificativ diferit de 0**.

**Interpretare:**
- Seria **nu e un cumul pur**. Interceptul negativ arată aproximativ 420 de ieșiri pe lună, iar seria nu scade doar pentru că acordările lunare le depășesc mereu pe acestea.
- Ipoteza „cumul” se respinge, iar ipoteza nulă de comportament ca un stoc **nu** se poate respinge pentru rata de reținere.
- Ce rămâne valabil:
  1. **Uzura** e mică: 93% dintre beneficiari rămân în stoc, peste 87% dintre țări.
  2. Cele două cifre oficiale **se contrazic ca formulare**. IGI numește 201.890 un cumul, Eurostat îl publică drept stoc. Iar în 2024 IGI raportează 162.147, față de 179.735 la Eurostat, o diferență de −9,8% (vezi H4).
- Corecție față de concluzia noastră anterioară: problema e de **metadate și coerență**, adică ce înseamnă fiecare cifră. Nu putem afirma că seria e greșit calculată.

![H2](../analysis/statistica/H2_stoc_cumul.png)

---

## H3. Actualitatea și regularitatea publicării pe data.gov.ro

**Întrebarea:** a îmbunătățit trecerea de la fișiere săptămânale (2022–2024) la fișiere lunare (2024–2026) viteza și regularitatea publicării?

**Date:** 83 de fișiere săptămânale și 27 lunare. Întârzierea e numărul de zile dintre sfârșitul perioadei și data creării setului pe portal (metadate CKAN).

**Rezultate:**
- **Viteza (H3a):**
  - Mediana întârzierii: 24 de zile la fișierele săptămânale, 17 la cele lunare.
  - Mann–Whitney unilateral: U = 1211, **p = 0,27**.
  - Estimatorul Hodges–Lehmann al diferenței: 3 zile, cu IC bootstrap [−5; +12]. δ Cliff = 0,08, un efect neglijabil.
  - Proporția publicată în ≤30 de zile: 58% săptămânal, față de 70% lunar. Fisher p = 0,18.
  - Seria lunară nu are trend: Kendall τ = −0,18, p = 0,20; panta Theil–Sen −0,65 zile/lună, cu IC [−2,3; +0,3].
- **Regularitatea (H3b):**
  - Seria săptămânală acoperă 83 din 97 de săptămâni (85,6%, IC [77%; 91%]).
  - Seria lunară acoperă 27 din 27 de luni.
  - Fisher p = 0,026; după corecția Holm, p = 0,051.
- **Încărcări în loturi:** în regimul săptămânal s-au urcat în medie 3,8 seturi la aceeași dată, adică 83 de seturi în doar 22 de date distincte.

**Interpretare:**
- **Nu avem dovezi că publicarea a devenit mai rapidă.** Afirmația „mai rapid după 2024” trebuie scoasă.
- Regularitatea s-a îmbunătățit, dar dovada e la limita semnificației.
- Pentru indicatorul D3, scorul de 100 se sprijină pe o singură serie de 27 de luni. E, deci, cea mai fragilă componentă a scorului (vezi H7).

![H3](../analysis/statistica/H3_actualitate.png)

---

## H4. Coerența totalurilor anuale: IGI, Eurostat și UNHCR

**Întrebarea:** diferă cifrele anuale publicate de IGI de cele Eurostat mai mult decât poate explica rotunjirea?

**Model:**
- Totalul anual Eurostat e suma a 12 valori lunare rotunjite la multipli de 5. Eroarea fiecărei luni e uniformă pe (−2,5; 2,5).
- Rezultă o abatere standard de σ = √(12 · 25/12) = 5 cereri și o **limită maximă absolută de ±30**.
- Testul: z = (IGI − Eurostat)/σ.

| An | IGI | Eurostat | UNHCR | IGI − Eurostat | z | Peste limita de ±30? | IGI vs UNHCR |
|---|---|---|---|---|---|---|---|
| 2022 | 12.369 | 12.360 | 12.524 | +9 | 1,8 | nu | −1,2% |
| 2023 | 10.157 | 10.100 | 10.312 | +57 | 11,4 | **da** | −1,5% |
| 2024 | 2.467 | 2.400 | 2.664 | +67 | 13,4 | **da** | −7,4% |
| 2025 | 1.199 | 1.185 | 1.167 | +14 | 2,8 | nu | +2,7% |

Pentru protecția temporară:

| Moment | IGI | Eurostat | Diferență |
|---|---|---|---|
| Decembrie 2023 | 146.020 | 145.850 | +0,1% |
| 2024 | 162.147 | 179.735 | **−9,8%** |
| Decembrie 2025 | 201.890 | 201.890 | 0 |

**Interpretare:**
- **Cererile de azil:** în 2023 și 2024, diferențele depășesc chiar limita maximă posibilă a rotunjirii, deci nu sunt artefacte de rotunjire (p_Holm < 10⁻³⁹ pentru 2024).
  - Metadatele Eurostat spun că România nu include persoanele aflate în procedura Dublin. Asta explică semnul pozitiv al diferenței (IGI > Eurostat), dar mărimea nu poate fi verificată din ce s-a publicat.
  - **Trei surse oficiale dau trei cifre diferite** pentru același indicator. Diferența IGI–UNHCR ajunge la −7,4% în 2024.
- **Protecția temporară:** diferența din 2024 (−17.588 de persoane) e neexplicată de metadatele publicate.

![H4](../analysis/statistica/H4_coerenta.png)

---

## H5. Celule mici publicate fără protecție (do no harm)

**Date:** toate cele 27 de fișiere lunare IGI, foile PT și CA, cu tabelele pe sex și pe grupe de vârstă: 108 celule.

**Rezultate:**

| Foaia | Celule nenule | Celule cu 1–4 persoane | Pondere | IC 95% (Wilson) |
|---|---|---|---|---|
| CA (azil) | 42 | 34 | **81,0%** | [66,7%; 90,0%] |
| PT (protecție temporară) | 54 | 0 | 0% | [0%; 6,6%] |
| Total | 96 | 34 | 35,4% | [26,6%; 45,4%] |

- Diferența dintre foi e semnificativă: Fisher p = 1,1·10⁻¹⁸.
- Prin comparație, Eurostat rotunjește toate valorile la 5, deci nu publică celule de 1–4 persoane.

**Interpretare:** în foaia de azil, patru din cinci valori nenule descriu grupuri de 1–4 persoane, pe sex și vârstă, într-o singură lună. Riscul de identificare e real, mai ales la grupele de minori. Indicatorul D4 trebuie însoțit de un semnal (flag) de protecție a datelor.

![H5](../analysis/statistica/H5_celule_mici.png)

---

## H6. Extensia Data Use: atribuirea surselor în strategiile naționale

**Date:**
- SNI 2021–2024 (Anexa 1 la HG 884/2021);
- SNI 2026–2030 (Anexa 1, MAI).

**Metodă:**
- Am selectat automat propozițiile care conțin o cifră și un termen despre azil, refugiați, protecție, apatridie sau ucraineni. Am exclus trimiterile la acte normative.
- Am clasificat fiecare propoziție după prezența unei atribuiri de sursă (sursa, conform datelor, Eurostat, INS, UNHCR, IGI).
- **Teste:** Fisher exact; IC Newcombe pentru diferența de proporții.

**Rezultate:**

| Document | Propoziții cu sursă / total | Proporție | IC 95% |
|---|---|---|---|
| SNI 2021–2024 | 27 / 48 | 56,3% | [42,3%; 69,3%] |
| SNI 2026–2030 | 7 / 90 | 7,8% | [3,8%; 15,2%] |

- Diferența e de **48,5 puncte procentuale**, cu IC [32,7; 62,1].
- OR = 15,2, Fisher p = 7,8·10⁻¹⁰.
- Niciuna dintre strategii nu citează Eurostat.

**Interpretare și limite:**
- **Rezultatul de mai sus a fost RETRAS după dubla codare.** Am codat manual cele 50 de propoziții din eșantion:
  - toate cele 14 propoziții marcate automat ca „atribuite” erau câmpuri de plan de acțiune, *„Responsabil: MAI prin IGI”*, nu citări de sursă (kappa = 0);
  - doar 4 din 50 erau afirmații statistice.
- Cu regula corectată (`../analysis/data_use_rules.py`):
  - SNI 2021–2024 are 1 afirmație statistică, fără sursă;
  - SNI 2026–2030 are 15, dintre care 3 cu sursă;
  - PN AMIF are 8, fără sursă.
- Comparația dintre strategii nu se poate face. Concluzia rămasă e că documentele de politici folosesc puține cifre despre aceste populații și rar spun de unde provin.
- Regula v2 a fost ajustată pe același eșantion, deci e nevoie de un eșantion nou, codat uman.

![H6](../analysis/statistica/H6_data_use.png)

---

## H7. Sensibilitatea scorului dimensiunii

**Metodă:** am generat 20.000 de seturi de ponderi Dirichlet(1,…,1) și am calculat corelația Spearman dintre ponderea fiecărui indicator și scorul dimensiunii.

**Rezultate:**
- P(scor ≥ 50, adică „high”) = 0,70. Cifrele sunt actualizate după includerea recensământului, a dizabilității, a verificării C13 și a accesului intermitent.
- Indicatorul care împinge scorul **în sus** este D3 (ρ = +0,72).
- Indicatorii care îl trag **în jos** sunt D2 (ρ = −0,47), D4 (−0,37) și D7 (−0,19).

**Interpretare:**
- Categoria finală depinde aproape în întregime de cât cântărește D3, iar D3 este exact indicatorul cu dovezile cele mai slabe (H3).
- Raportăm deci **profilul** celor 7 indicatori, nu o singură categorie. România e mai probabil „high” (70%), dar cu o încredere moderată în clasificare.

![H7](../analysis/statistica/H7_sensibilitate.png)

---

## Ce schimbă analiza în propunerea noastră

1. **D5 (metadate) și D6 (coerență)** au cele mai solide dovezi statistice (H1, H4). Merită puse în centrul prezentării.
2. Constatarea despre protecția temporară se **reformulează**. Nu mai spunem „stocul e un cumul”, ci: definițiile publicate se contrazic, iar o diferență de 9,8% în 2024 rămâne neexplicată.
3. **D3** trebuie prezentat cu prudență: îmbunătățirea vitezei nu e semnificativă, iar cea a regularității e la limită.
4. Pe lângă D4 se adaugă un **semnal (flag) de protecție a datelor**, susținut de H5.
5. **Data Use** rămâne extensie (bonus), cu validare prin dublă codare.

## Limite generale

- Eșantioanele sunt mici: 22 de luni pentru H1, 27 de fișiere lunare pentru H3, 4 ani pentru H4. Testele exacte și neparametrice au fost alese tocmai din acest motiv.
- Valorile Eurostat sunt rotunjite și pot fi revizuite. Am folosit versiunea publicată la data accesării.
- H2 compară țări cu practici de raportare diferite. Comparația e descriptivă, nu cauzală.
- H6 a fost retrasă după dubla codare; regula corectată trebuie validată pe un eșantion nou.
- Corecția Holm s-a aplicat testelor confirmatorii. Celelalte analize (CCC, Bland–Altman, trend, H7) sunt descriptive.
