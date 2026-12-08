# IncNav-X · materialele de prezentare

**Ideea centrală:** *publicat nu înseamnă inclus* (Published statistics do not necessarily imply effective statistical inclusion).

**Pitch-ul principal** rămâne cel de 15 minute (deck-ul RO/EN, 17 slide-uri, scorul v2.2 de 45,8). IncNav-X apare doar în slide-ul de anexă 18 și aici. Detaliile matematice sunt în `data/team4/deliverables/INCNAVX.md`.

## 1. Versiunea scurtă (3 minute, la cerere)

| Timp | Ce spui | Ce arăți |
|---|---|---|
| 0:00–0:30 | „Scorul ne spune dacă cifrele există. Am vrut să vedem dacă oamenii le pot și folosi.” | slide-ul 18 |
| 0:30–1:00 | „Observatorul a văzut în iulie 2026, în luna publicării, că foaia «solicitări de azil» nu mai numără ucrainenii, ci pe toți. În septembrie a revenit. Nicio notă în fișier.” | `pages/incnavx.html#jury`, pasul 2 |
| 1:00–1:30 | „Graful explică: eticheta spune «toate cetățeniile», dar cifra e a ucrainenilor. Tipul problemei e identificat corect în 24 din 24 de cazuri; o comparație numerică simplă, în 1 din 24.” | pasul 3 |
| 1:30–2:00 | „Rezultatul: 61,5% din cererile de azil și tot stocul de protecție temporară lipsesc din datele deschise.” | pasul 4 |
| 2:00–2:30 | „Un indice fără acoperire ar fi dat +10 puncte unui fișier perfect pentru 2% din oameni. v2.2 dă +0,2.” | pasul 5 |
| 2:30–3:00 | „La același buget, planul ales după acces deblochează de 3,8 ori mai mult decât planul ales după scor. Prima pârghie: definițiile corecte. Costurile sunt ipotetice, iar accesul e un model, nu un test cu oameni.” | pasul 6 |

## 2. Demonstrația live

1. Pornești serverul cu `python validare/server.py` și deschizi `http://localhost:8770/pages/incnavx.html`.
2. **Tablou de bord:** cele trei țări, scorul v2.2 față de SII.
3. **Knowledge Graph:** alegi `CA-2026-08` și arăți vecinii și relațiile.
4. **Simulator:** apeși „Găsește planul optim”, apoi schimbi prioritatea pe scor și compari scenariile A și B.
5. **Observator:** tabelul walk-forward.

## 3. Demonstrația offline de rezervă

Deschizi `pages/incnavx_offline.html` cu dublu-clic. Merge fără server și fără internet (testat cu rețeaua blocată). Toate secțiunile funcționează, inclusiv optimizarea din simulator.

## 4. Întrebări dificile și răspunsuri bazate pe dovezi

| Întrebarea | Răspunsul | Dovada |
|---|---|---|
| „U e inventat?” | E un model din aceleași coduri, conjunctiv (o etapă la zero blochează sarcina). L-am numit model peste tot; testul cu utilizatori îl va calibra. | `INCNAVX.md` §1, §6 (U1–U4) |
| „De unde costurile?” | Sunt ipotetice, cu intervale. Concluzia rezistă la 400 de extrageri de costuri și la valoarea „parțial” între 0,35 și 0,65 (100% din extrageri). | `twin.json`, `twin_ext.json` |
| „Benchmarkul e autoconstruit.” | Da: seriile de referință sunt reale, cele naționale sunt sintetice. Avem trei seturi (RO, BG, PL), iar abaterea de procedură e declarată. | `benchmarks.json` |
| „Merge în afara UE?” | Screening: Ucraina, cu 3,7 milioane de IDP, are statistica găsită pe portal; Serbia nu are rezultate; Moldova nu e măsurabilă. E un screening, nu un audit. | `international.json` |
| „De ce nu schimbați scorul principal?” | IncNav-X e o extensie. Scorul v2.2 rămâne comparabil și reproductibil. | `METHODOLOGY_AUDIT_V2.md` |
| „Cine a validat?” | Încă nimeni. Laboratorul are 12 sarcini pregătite, iar niciun rezultat nu e prezentat ca validat. | `docs/echipa/START_HERE_HUMAN_VALIDATION.md` |

## 5. Versiunea academică extinsă

Structura articolului e în `data/team4/deliverables/INCNAVX_RESEARCH.md` §3. Conținutul tehnic complet e în `INCNAVX.md`. Secțiunile marcate „[DE COMPLETAT]” așteaptă validarea umană și testele cu utilizatori.
