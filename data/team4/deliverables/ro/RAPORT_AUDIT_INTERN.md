# Raportul de audit intern · IncNav Data Dissemination · Statonauts (Team 4)

> **Rezultat istoric (metodologia v1, 49,8).** Acest audit (27–28 nov. 2026) a verificat versiunea de atunci a proiectului. Corecturile lui sunt incluse în toate versiunile ulterioare. Metodologia curentă e v2.2, cu România la 45,8 (după verificarea surselor din 3 decembrie și verificarea umană din 6 decembrie 2026) (`AUDIT_METODOLOGIC_V2.md`).

**Data auditului:** 27–28 noiembrie 2026.

**Domeniul:** versiunea de lucru a proiectului:
- scorul 49,8, cu plafonul ODIN pe D3;
- cele 7 componente D1–D7, grupate în 3 indicatori I1–I3;
- diagnosticul de canal și de limbă C1–C5.

**Datele:** instantaneul original accesat pe 24.11.2026 (neschimbat).

**Execuția:**
- Python 3.12.10 pe Windows 11, toate cele 13 scripturi din `run_all.sh`;
- auditul în browser, `audit.html` (JavaScript, același motor ca aplicația).

**Pe scurt.**
- Am reprodus tot proiectul din datele brute și am verificat fiecare cifră importantă. Cele mai multe cifre se reproduc exact.
- Am găsit și corectat 33 de probleme:
  - valori p învechite (0,051 în loc de 0,077);
  - o limită de rotunjire greșită (±30 în loc de ±24);
  - interpretări prea tari (H2 „419 ieșiri pe lună”, H2a, schimbarea „permanentă” din H1, „toată creșterea ratei de recunoaștere e compoziție”);
  - afirmații greșite despre surse („nicio avertizare în metadate”, „lista oficială EGRISS”, corespondența unu la unu cu GSBPM);
  - un risc de confidențialitate la re-rulare (nume de persoane în tema NMF).
- Scorul rămâne **49,8**, iar clasificarea („scăzut, la limită”) e robustă la toate variantele corectate ale lui D3.

---

## 1. Cum a fost făcut auditul

1. **Reproducerea completă.** Toate scripturile de analiză au fost rulate din nou pe instantaneul arhivat, iar fiecare valoare numerică din JSON-urile regenerate a fost comparată cu rezultatele arhivate (`analysis/audit/compara_reproducere.py` → `analysis/audit/reproducere_comparatie.json`).
2. **Recalcularea independentă în browser.** `audit.html` + `analysis/audit/audit.js` recalculează H1, H2, H4, H5, momentele Dirichlet, variantele D3, valorile Shapley exacte și frontiera Pareto din fișierele publicate și rulează 15 teste de proprietăți (`analysis/audit/audit_results.json`, produs de `scripts/run_audit.sh`).
3. **Analize corectate și extinse în Python.** `analysis/audit_v2.py` (A1–A10) adaugă analizele pe care scripturile originale nu le aveau, fără să le modifice (`analysis/audit/audit_v2_rezultate.json`).
4. **Verificarea surselor.** `analysis/audit/verifica_surse.py` a căutat în PDF-urile arhivate IRRS, IROSS și în metadatele Eurostat pasajele din spatele afirmațiilor metodologice (`analysis/audit/verificare_surse.json`).
5. **Păstrarea.** Înainte de orice regenerare, toate rezultatele, caietele, inventarul de dovezi și livrabilele au fost copiate în `data/team4/_legacy/2026-11-27_inainte_de_audit/`.

## 2. Harta dependențelor

```
Instantaneul brut (24.11.2026; SHA-256 în DATE_BRUTE_manifest.csv)
  eurostat_RO/ · IGI/ · INS_TEMPO/ · UNHCR/ · data_gov_ro/ · DATA_USE/ · comparatie_tari/ · Surse_complementare/ · EGRISS/
      │
      ├─ _evidenta/build_inventar.py ──────────────► _evidenta/inventar_dovezi.csv (333 de dovezi)
      ├─ analysis/input/coding_sheet_core_statistics.csv (codare manuală, dovadă pe fiecare celulă)
      │
      ├─ analysis/pipeline.py ─────────────────────► analysis/out/results.json  (D1–D7, coerența C01–C13, Monte Carlo, serii)
      │      └─ citit de: team4-engine.js (scorul din aplicație, I1–I3, 14 intervenții) · statistica.py · build_app.py · build_notebook.py
      ├─ analysis/statistica.py ───────────────────► statistica/rezultate.json, teste_primare_holm.csv (H1–H7, familia Holm de 8)
      ├─ analysis/eda.py · ml.py · nlp.py ─────────► eda/, ml/, nlp/ (E1–E10, M1–M4, N1–N6)
      ├─ analysis/comparatie_tari.py · validitate.py · accesibilitate.py · validare_kappa.py ─► tari/, validitate/, accesibilitate/, kappa
      ├─ analysis/audit_v2.py (nou) ───────────────► audit/audit_v2_rezultate.json (A1–A10)
      │
      ├─ analysis/build_app.py ────────────────────► analysis/app/index.html (aplicația Team 4 primită)
      ├─ analysis/build_notebook.py + nbconvert ───► notebooks/IncNav_Dissemination_Romania.{ipynb,html}
      └─ scripts/build_analysis.py ────────────────► analiza.html (site-ul, „Analiza completă”)

Site (static): index · explorator (explorer.js, indicele de canal C1–C4, harta) · laborator (laborator.js + team4-engine.js)
  · metodologie · politici · juriu · reproducere (re-rularea JS a motorului) · audit.html (audit.js) · assistant.js
Deck: deck/{ro,en}/project/slides/*.html → scripts/build_deck.sh → deck/{ro,en}/index.html
Livrabile: data/team4/deliverables/*.md (+ PDF-uri generate din print.html)
```

**Există două implementări ale scorului** (Python `pipeline.py` și JavaScript `team4-engine.js`). A10 și testul din browser confirmă că dau componente identice (D1 66,7, D2 25, D3 66,7, D4 30, D5 64,3, D6 46,2, D7 50) și același scor (49,843). Indicele de canal C1–C4 e o a treia implementare, separată (`explorer.js`), folosită doar ca diagnostic.

## 3. Problemele găsite

**Gravitate:**
- **critic:** un rezultat principal era greșit sau învechit;
- **ridicat:** o statistică sau o interpretare raportată era greșită;
- **mediu:** o afirmație era mai puternică decât dovezile sau reproducerea eșua;
- **scăzut:** etichetare sau consecvență.

**Stare:**
- **rezolvat:** corectat și verificat pe rezultatele regenerate;
- **documentat:** diferența e legitimă și acum e explicată;
- **în așteptare:** cere muncă umană sau resurse indisponibile.

| ID | Grav. | Fișiere | Afirmația sau implementarea inițială | Problema și dovada | Corectura | Impact | Stare |
|---|---|---|---|---|---|---|---|
| AUD-01 | critic | `analysis/out/results.json` (`sensitivity`), `statistica/rezultate.json` (H7), 3b, 3, 3_EN, analiza.html | blocul Monte Carlo și H7 rulate fără plafonul ODIN: 54,6, [41,5; 69,2], P(ridicat) 0,68; H7 P = 0,6985, „D3 domină (ρ = 0,715)” | rezultatele arhivate erau dinaintea plafonului ODIN din `pipeline.py`; plafonul fusese adăugat doar ca bloc manual. Rezultatele regenerate diferă în 37 + 12 valori (`reproducere_comparatie.json`). | pipeline.py și statistica.py rulate din nou: 49,8, [39,7; 58,9], P(ridicat) 0,501; H7 P = 0,506, [40,0; 58,7], D2 cel mai influent (ρ = −0,585), D3 ρ = 0,382. Blocul vechi păstrat ca `sensitivity_capped_odin`, cu notă. Textele corectate. | clasificarea neschimbată („scăzut, la limită”); constatarea „D3 domină” e retrasă pentru scorul plafonat | rezolvat |
| AUD-02 | ridicat | 3b, 3, 3_EN, `analysis/app/template.html` | H3b p_Holm = 0,051 („la limită”) | `statistica/teste_primare_holm.csv` dă 0,0771 (Fisher 0,0257 × 3 în familia Holm de 8 teste). 0,051 venea dintr-o familie mai veche, mai mică. | corectat la 0,077, „nesemnificativ după Holm” | H3b retrogradată | rezolvat |
| AUD-03 | ridicat | 3b, 3, 3_EN, aplicația | H1 McNemar p_Holm = 2,4·10⁻⁴ (și Wilcoxon 1,3·10⁻⁴); p = 6,1·10⁻⁵ neetichetat | CSV-ul dă 3,03·10⁻⁴ și 1,57·10⁻⁴. p exact = 6,06·10⁻⁵ e **unilateral** (254/2²²); bilateral = 1,21·10⁻⁴. Direcția a fost aleasă după inspectarea datelor. | valori corectate; unilateral/bilateral declarat; H1–H6 etichetate post-hoc. Bootstrap pe blocuri (blocuri de 3 și 6) pentru dependența temporală: ponderea lunilor compatibile cu ucrainenii 0,91, IC 95% [0,73; 1,00]. | concluzia rămâne, formulare mai slabă | rezolvat |
| AUD-04 | ridicat | 3, 3_EN, 3b | „acoperirea se schimbă în iulie 2026”; PELT găsește „schimbarea” | tabelul lună cu lună (`audit_results.json`, H1): iulie și august 2026 se potrivesc cu totalul; **septembrie și octombrie 2026 se potrivesc din nou cu ucrainenii**. O singură ruptură PELT descrie un episod temporar ca permanent. | A1: modele fără schimbare / permanentă / fereastră temporară / două rupturi (BIC), indicator binar „mai aproape de total” (doar iul.–aug. = 1), grilă penalizare PELT × segment minim. Textele spun „temporar”. | H1 reformulată: ucraineni 20/22 de luni, excepție temporară iul.–aug. 2026 | rezolvat |
| AUD-05 | ridicat | 3b, 3, 3_EN, 2b, 4_REPLICATION, aplicația, caietul | H4: eroarea maximă de rotunjire ±30 pe an; testul z p = 6·10⁻⁴¹ | cu valori reale întregi rotunjite la cel mai apropiat multiplu de 5, fiecare lună diferă cu cel mult 2, deci un an cu cel mult **±24**; ±30 e aproximarea continuă. În modelul de rotunjire, |diferența| > 24 are probabilitatea exact 0, deci valorile p normale de 10⁻³⁰–10⁻⁴¹ nu au sens. | argumentul determinist înlocuiește testul z (păstrat ca istoric). 2023 (+57) și 2024 (+67) depășesc 24; 2022 (+9) și 2025 (+14) nu. Textele din caiet și aplicație schimbate. | concluzia neschimbată, acum sigură, nu probabilistă | rezolvat |
| AUD-06 | ridicat | 3b, 3_EN, caietul | H2: „interceptul arată circa 420 de ieșiri pe lună”; „retenție 93%” | identitatea stoc–flux S_t = S_{t−1} + G_t − E_t + A_t: agregatele identifică doar G_t − ΔS_t = E_t − A_t ≈ 419 − 0,02·G_t. Nu se rulase un test comun pentru a = 0, b = 1. „Retenția” presupune urmărirea persoanelor. | F comun (2, 52) = 25,8, p = 1,7·10⁻⁸; HAC Newey–West (decalaje 1, 3, 6) p < 10⁻¹²; DW 1,85, Ljung–Box p = 0,97, Breusch–Pagan p = 0,69; robust la eliminarea primelor 3 luni și a punctelor influente; sup-F (Chow) 9,2 < 11,7. Redenumit „raportul stoc / acordări cumulate”. | „nu e un cumul pur” confirmat; „ieșirile” retrase | rezolvat |
| AUD-07 | ridicat | 3b, 3_EN, caietul | H2a: zero scăderi în 54 de luni, binomial p = 0,001 | binomialul cumulat presupune că toate țările au aceeași probabilitate de scădere; ponderile pe țări sunt supradispersate. Beta-binomial: P = 0,25 (metoda momentelor, JS) și 0,13 (ML, Python). | H2a reclasificată ca exploratorie | constatare slăbită | rezolvat |
| AUD-08 | mediu | 3b, 3_EN | H3a: Mann–Whitney pe 83 de fișiere săptămânale vs 27 lunare | cele 83 de fișiere săptămânale au fost încărcate în 22 de date: testele pe fișier sunt pseudoreplicate | A3: Mann–Whitney pe loturi p = 0,13; bootstrap pe loturi al diferenței medianelor 7 zile, IC 95% [−8; +18]. Lipsa semnificației nu mai e citită ca egalitate. | „neconcludent” | rezolvat |
| AUD-09 | mediu | statistica.py (H5), 3_EN, 3b | H5 binomial exact față de p₀ = 0, p = 1·10⁻¹¹⁰, în familia Holm | o ipoteză nulă de exact 0 e respinsă de orice celulă mică; testul nu poartă informație. CA și PT diferă enorm și ca mărime a populației, deci testul Fisher (p = 1,1·10⁻¹⁸) nu arată politici de protecție diferite. Holm pe cele 6 teste fără H4-z și H5 dă aceleași p ajustate pentru celelalte. | H5 raportată descriptiv (81% din celulele nenule CA; IC Wilson 67–90%); A4 adaugă un experiment **sintetic** confidențialitate–utilitate. Testul inițial păstrat, etichetat. | H5 e acum un semnal de triere | rezolvat |
| AUD-10 | mediu | 3_EN, 3 | „nicio avertizare nu apare în metadate” despre rotunjire | fișierele ESMS Eurostat pentru migr_asyapp și migr_asytp spun „Data are rounded to the nearest 5” (p. 1; `verificare_surse.json`). Nu spun că părțile pot să nu se adune. | afirmația corectată: rotunjirea e documentată la nivel de set, neaditivitatea nu | critică D5 mai slabă față de Eurostat | rezolvat |
| AUD-11 | mediu | 1, 1b, 2b, documentele RO/EN, juriu, metodologie, slide-ul de metodă | „cele 6 statistici de bază EGRISS” | IRRS prezintă „an extensive list of stock and flow statistics … that countries are encouraged to produce”; „core” în IRRS se referă la teme de anchetă și indicatori de integrare. În sursele arhivate nu există o listă oficială exhaustivă de bază pentru diseminare. | reformulat ca „o selecție operațională făcută de Statonauts, inspirată de IRRS și IROSS” | afirmația de validitate de conținut a devenit exactă | rezolvat |
| AUD-12 | mediu | 2b | „un indicator pe fiecare subproces GSBPM 7” | 7 componente nu se pot pune în corespondență unu la unu cu 5 subprocese (7.1–7.5) | rescris ca un cadru conceptual cu o corespondență parțială | — | rezolvat |
| AUD-13 | mediu | 3, 3_EN, fișierele N6 | NLP: „precizie validată manual: 85% extragere, 97,5% decizie” | verdictele eșantionului de validare (8 „diferență > 5%”) nu se potrivesc cu regulile actuale (0 din 10 cifre comparabile peste 5%), deci a fost codat pe o versiune anterioară a regulilor; al doilea codor e asistat de AI; 28 din 40 de cazuri sunt dintr-o singură clasă; κ = 0,25 la 87,5% acord e paradoxul prevalenței (PABAK 0,75) | textele declară aceste limite; se raportează acuratețea echilibrată și PABAK. O adnotare umană nouă e pregătită ca sarcină în așteptare (OUTSTANDING_VALIDATION.md). | validarea NLP retrogradată la „în așteptarea unei validări independente” | în așteptare |
| AUD-14 | mediu | nlp.py, nlp_rezultate.json | tema T7 (RO) redactată manual | re-rularea nlp.py regenerează T7 cu **nume de persoane** dintr-o listă de autori | redactare automată în nlp.py, cu hash-uri SHA-256 ale cuvintelor (`analysis/input/redactare_termeni_sha256.txt`; niciun nume în clar). Rezultatele regenerate scanate: niciun nume. `N5_topicuri_ro.png` rămâne reținut. | do no harm garantat la re-rulare | rezolvat |
| AUD-15 | mediu | nlp.py, liniile 170–172 | valorile sub 20% din totalul anual semnalate ca „posibil subtotal” | circular pentru H1: o subnumărare reală ar fi clasificată ca subpopulație doar după mărime | interpretarea corectată (semnalul e de triere; domeniul se decide din textul propoziției, coloana `scope_specific`). Codul neschimbat, ca rezultatele să rămână comparabile. | — | documentat |
| AUD-16 | scăzut | 3, 3_EN, analiza | 27.775 vs 27.745 de cereri de azil | nu e o eroare: 27.775 = TOTAL Eurostat; 27.745 = FRST (27.065) + SSEQ (680); fiecare celulă e rotunjită la 5 independent (`audit_results.json`, cereri_totaluri) | ambele păstrate, cu definiția | — | documentat |
| AUD-17 | scăzut | nlp.py vs rapoartele | 8 teme NMF vs 7 raportate | 8 calculate; o temă românească reținută (nume). Stabilitatea între semințe (inițializare aleatoare) 0,91–0,97; coerența UMass raportată (A9) | etichetat | — | documentat |
| AUD-18 | scăzut | 3 | „11 verificări manuale de coerență” | lista actuală are 13 (C01–C13) | corectat | — | rezolvat |
| AUD-19 | scăzut | documentele, deck-ul, registrul vs 3b | celule mici „5 din 38” vs „34 din 96” | universuri diferite: 5/38 = celulele nenule sub 5 din cele mai recente fișiere IGI (aug.–oct. 2026), folosite de poarta de protecție din explorator; 34/96 = H5 pe toate cele 54 + 54 de celule ale foilor CA și PT | explicat aici și în registru | — | documentat |
| AUD-20 | scăzut | textele Data Use | „3 din 24 de afirmații au o sursă” vs H6 „3/15 și 0/1” | 24 = patru documente (SNI 2026, SNI 2021, PN AMIF, raportul AMIF: 15 + 1 + 8 + 0); H6 compară doar cele două strategii (16). O comparație statistică a strategiilor cu n = 1 nu are sens (H6 retrasă). | explicat | — | documentat |
| AUD-21 | mediu | run_all.sh, scripturile | run_all.sh eșuează pe Windows | (a) consola cp1252: UnicodeEncodeError la diacritice; (b) `open()` fără encoding; (c) venv folosește `Scripts/`, nu `bin/`; (d) `jupyter-nbconvert.exe` blocat de o politică Application Control; (e) lipsea kernelul `incnav-venv`; (f) MAX_PATH (260) pentru dosarele adânci | run_all.sh setează PYTHONUTF8, detectează bin/Scripts, înregistrează kernelul, cheamă `python -m nbconvert`, rulează audit_v2. (f) documentat: rularea dintr-o cale scurtă. | reproductibil pe Windows | rezolvat |
| AUD-22 | scăzut | requirements.txt | Python 3.9 presupus | testat doar pe 3.12.10. openpyxl nu era necesar (pipeline citește singur XLSX; xlrd pentru .xls). | adăugat `requirements-lock-py312-windows.txt`. 3.9 marcat netestat. | — | rezolvat / în așteptare (3.9) |
| AUD-23 | scăzut | documentele vs results.json | intervalul 39,7–58,8 | pipeline-ul Python dă 58,9, verificarea JS 58,8 (generatoare aleatoare diferite, aceeași procedură) | valoarea publicată păstrată la 58,8 (cea verificată de reproducere.html); valoarea Python declarată în rapoartele de analiză | — | documentat |
| AUD-24 | mediu | pipeline.py, team4-engine.js | D3 = 100 înainte de plafon | D3 e calculat pe singura serie lunară structurată (întârziere mediană 14 zile, 24/24 de luni). Variante (`audit_results.json`, D3): pe publicare 97,2; pe cele 6 serii aplicabile, cu lipsa = 0: 50 (scor 47,5); condiționat de seriile produse: 100 (54,6 fără plafon). | regula de scorare neschimbată (decizie fixată înainte de audit); toate variantele corectate păstrează România „scăzut” | clasificare robustă | documentat |
| AUD-25 | scăzut | laborator.html | „efectele combinate nu se adună simplu” | Shapley exact pe 4.096 de submulțimi (12 intervenții): câștigurile individuale 47,17 vs combinat 47,23. După adăugarea intervențiilor 13–14 (28.11.2026, 16.384 de submulțimi): individual 50,93 vs combinat 50,16, pentru că definițiile (0) și reconcilierea (13) se suprapun pe D6 (interacțiune −0,83) | text corectat; tabelul Shapley pe audit.html | — | rezolvat |
| AUD-26 | ridicat | 3, 3_EN | E5: „creșterea ratei brute de recunoaștere e un efect de compoziție” | un coeficient anual nesemnificativ în GLM nu arată că toată schimbarea e compoziție. Kitagawa 2022→2025: +0,29 = 0,23 compoziție (78%) + 0,07 în interiorul cetățeniilor (IC 95%: 0,04–0,09) | textele spun „mai ales compoziție”, cu descompunerea | constatare rafinată | rezolvat |
| AUD-27 | scăzut | eda.py, caietul | stocul de cereri în „luni de intrări” | nu e un timp de așteptare observat; legea lui Little cere staționaritate (CV-ul intrărilor lunare 0,94 pe 24 de luni) | numit „stoc în curs / intrări lunare medii”; ipoteza declarată (A7) | — | documentat |
| AUD-28 | scăzut | ml.py | M2 contaminare 0,01; M3 k = 3 grupe | contaminarea 0,005–0,05 dă 5–10 alerte (Jaccard 0,63–1,0 față de 0,01); M3 ARI bootstrap mediana 0,87 (90%: 0,38–1,0), ARI la eliminarea câte unei țări ≥ 0,76; variabile puternic corelate (volatilitate–cădere 0,94) | A8 adăugat; grupele etichetate descriptive | exploratoriu | documentat |
| AUD-29 | scăzut | audit_v2 A9 | stabilitatea NMF | prima verificare folosea o inițializare deterministă (stabilitate trivial 1,0) | re-rulat cu inițializare aleatoare: 0,91–0,97 | — | rezolvat |
| AUD-30 | mediu | validitate.py | validitatea SPI față de variabilitatea mondială | seria SPI mondială nu e în instantaneu, deci aceeași variabilă SPI nu se poate compara offline între Europa și lume | nefăcut; listat ca în așteptare | validitatea convergentă rămâne nedemonstrată | în așteptare |
| AUD-31 | scăzut | team4-engine.js vs pipeline.py | două implementări ale scorului | identice (A10 și testul din browser) | test adăugat | — | rezolvat |
| AUD-32 | scăzut | analiza.html, analysis/app, caietul | paginile generate puteau avea editări manuale | regenerate din scripturi și comparate: diferă doar valorile corectate și zgomotul de virgulă mobilă (≤ 1e-13) | paginile regenerate instalate | — | rezolvat |
| AUD-33 | scăzut | team4-engine.js | D6 și verificările duplicate | D6 e invariant la ordinea verificărilor, dar nu la duplicate (test de proprietăți) | regula documentată: deduplicarea listei de coerență înainte de scor (rezolvat ulterior în v2.1: locuri fixe, duplicatele se numără o dată) | — | documentat |
| AUD-34 | mediu (constatare nouă) | canalul internațional; `audit_v2.py` A11 | — | seria de pe portalul UNHCR „Refugees from Ukraine recorded in Romania” (Guvern, UNHCR; JSON pe pagina României) se dublează în iulie 2024 (80.654 → 162.180). Înainte diferă de stocul PT Eurostat cu până la −50% (mediana −28%) și scade în 11 luni; după, urmează Eurostat sub 2,5% (sub 0,8% din 2025). Nicio notă de ruptură pe pagina României; nota explicativă a portalului e din iunie 2023. Lipsesc 14 luni. Aceeași serie pentru BG, CZ, HU, PL și SK (A12) are salturi lunare de peste 20% în 5 din 6 țări (PL −38% și CZ −34% în iunie 2023, HU +49% în aprilie 2023, BG de mai multe ori; SK niciunul); din 2025, România e cea mai apropiată de Eurostat (≤ 0,8%), iar Ungaria diferă cu până la 66%. Raportul UNHCR „Lives on hold #7” își ponderează ancheta pe această serie (p. 28). | documentat ca o constatare de coerență pe canalul internațional; adăugat în metodologie, documente și registrul surselor. Nu intră în scor (scorul măsoară canalele naționale). | întărește argumentul D5/D6: schimbările nedocumentate de definiție apar pe ambele canale | documentat |

## 4. Înainte și după

| Rezultat | Înainte | După | Motiv | Interpretare |
|---|---|---|---|---|
| Scor | 49,8 | **49,8** | — | neschimbat |
| Indicatori | I1 58,4, I2 45,2, I3 48,4 | aceiași | — | neschimbat |
| Monte Carlo (pipeline) | 54,6, [41,5; 69,2], P(ridicat) 0,68 în `results.json` | 49,8, [39,7; 58,9], P(ridicat) 0,50 | AUD-01 | fișierul se potrivește acum cu scorul publicat |
| H7 | P 0,6985, D3 ρ 0,715 | P 0,506, D2 ρ −0,585, D3 ρ 0,382 | AUD-01 | D3 nu mai domină |
| H1 | „doar ucraineni”, schimbare din iulie 2026, p_Holm 2,4·10⁻⁴ | ucraineni 20/22, excepție temporară iul.–aug. 2026, p_Holm 3,0·10⁻⁴ (unilateral) | AUD-03/04 | se menține, formulată exact |
| H2 | „~420 de ieșiri pe lună”, binomial p 0,001 | diferența netă 419 − 0,02G; test comun p 1,7·10⁻⁸; beta-binomial P 0,13 | AUD-06/07 | „nu e un cumul pur” se menține; „nu scade niciodată” e exploratoriu |
| H3a / H3b | p 0,27 / p_Holm 0,051 la limită | neconcludent / p_Holm 0,077 nesemnificativ | AUD-02/08 | mai slab |
| H4 | z 11–13, limita ±30 | limita ±24, deterministă | AUD-05 | mai puternic și corect |
| H5 | binomial p 10⁻¹¹⁰ | descriptiv 81%; experiment sintetic confidențialitate–utilitate | AUD-09 | semnal de triere |
| E5 | „efect de compoziție” | 78% compoziție, 22% în interiorul cetățeniilor | AUD-26 | rafinat |
| validarea NLP | 85% / 97,5% | aceleași cifre, acum cu limite; în așteptarea unei validări noi | AUD-13 | în așteptare |

## 5. Corespondența cu cadrele (cerința oficială vs decizia proiectului)

| Sursa (arhivată) | Cerința | Cum o implementează IncNav | Tip |
|---|---|---|---|
| IncNav Task Outline | trei întrebări: găsire în format deschis; cât de des se actualizează; cât de dezagregat | I1 (găsire), I2 (format deschis), I3 (cât de des, cât de detaliat) | direct |
| IncNav Background paper | indicatori ilustrativi: (1) statistici oficiale disponibile public; (2) formate accesibile, citibile de mașină, cu metadate | I1 ⊃ D1; I2 ⊃ D2, D5 | direct |
| IRRS (2018) și rezumatul IRRS 2024 | statisticile de stoc și flux pe care țările sunt încurajate să le producă; dezagregare pe sex și vârstă | cele 6 statistici de bază (selecție operațională); defalcările D4 | adaptat |
| IROSS (2023) §338–339 | publicarea online a statisticilor despre apatridie, cu metadate detaliate, la intervale regulate; altfel, partajarea cu UNHCR | canalul național vs internațional (C1–C4); D5, D7 | adaptat |
| ODIN (metadatele ODD 17.18.1) | elementele de deschidere; 0–100; elementele de calitate nu peste acoperire | D2, D7; plafonul D3 ≤ D1 | adaptat |
| SPI al Băncii Mondiale, pilonul 2 | serviciile de date | verificarea validității (validitate.py) | context |
| GSBPM v5.1, faza 7 | diseminarea (7.1–7.5) | doar cadru conceptual | adaptat |
| Eurostat ESMS (migr_asyapp, migr_asytp) | „Data are rounded to the nearest 5” | limita H4; elementul de rotunjire din D5 | direct |
| practica SDC | protecția celulelor mici | semnalul de protecție; pragul 5 e o regulă de triere aleasă de echipă | original |
| setul scurt Washington Group | întrebările despre dizabilitate | elementul de dizabilitate din D4; intervenția 11 | adaptat |

## 6. Fișierele adăugate de audit

`audit.html` · `scripts/run_audit.sh` · `data/team4/analysis/audit/{audit.js, audit_results.json, audit_v2_rezultate.json, reproducere_comparatie.json, verificare_surse.json, compara_reproducere.py, verifica_surse.py, input/* cu SHA256SUMS.txt}` · `data/team4/analysis/audit_v2.py` · `data/team4/analysis/input/redactare_termeni_sha256.txt` · `data/team4/analysis/requirements-lock-py312-windows.txt` · `data/team4/_legacy/2026-11-27_inainte_de_audit/` · `data/team4/deliverables/{AUDIT_REPORT, CHANGELOG, FINAL_REVIEW, TEST_EXECUTION_REPORT, OUTSTANDING_VALIDATION, AUDIT_TASKS}.md`.
