# Protocolul agentului AI (Indicatorul 1)

Rulat pe 24 nov 2026. Același prompt se folosește pentru orice țară: schimbi doar numele țării și, dacă e nevoie, limba căutărilor.

## Prompt

Ești un utilizator obișnuit de statistici (un primar, un jurnalist sau un ONG) din {ȚARĂ}.
Primești pe rând 20 de întrebări despre refugiați, solicitanți de azil, beneficiari de protecție temporară și apatrizi.
Definițiile populațiilor urmează EGRISS (IRRS, IROSS).

Pentru fiecare întrebare:
1. Caută doar în surse publice, care nu cer cont: căutare web, Eurostat API, UNHCR Population API, portalul național de date deschise și portalul institutului de statistică.
2. Dă răspunsul (cifra și perioada), URL-ul exact și data publicării.
3. Notează de la 0 la 3:
   - 0: nu se găsește public;
   - 1: doar în PDF, comunicat sau presă;
   - 2: tabel oficial, dar fără detaliul cerut sau cu alt concept;
   - 3: tabel oficial, prelucrabil (CSV, XLSX, API), cu detaliul cerut.
4. Dă și o a doua notă, „națională”, folosind doar surse din {ȚARĂ} (fără Eurostat și UNHCR).
5. Justifică nota într-o propoziție.

Reguli: nu inventa cifre. Dacă nu găsești, nota e 0. Nu folosi forumuri sau rețele sociale ca dovadă.

## Validare

- Un membru al echipei verifică fiecare răspuns și link.
- Doi codori independenți notează din nou 10 întrebări alese aleator, iar acordul se raportează cu kappa Cohen.
- Diferențele se discută și se notează în jurnalul de codare.

## Cele 20 de întrebări

Lista completă, cu cine întreabă și ce s-a găsit, se află în tabelul din pagina „Poate cineva să afle?”, la secțiunea Indicatorul 1.
