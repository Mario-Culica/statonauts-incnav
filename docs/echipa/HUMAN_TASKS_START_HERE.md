# Sarcinile umane: începe de aici

Acest fișier e pentru tine și pentru un coleg care va adnota. Nu trebuie să știi programare. Tot ce se poate automatiza e deja pregătit: eșantioanele, pasajele, paginile, linkurile, ordinea, salvarea și calculul rezultatelor. Tu iei doar decizia.

## Ordinea după impact (actualizată pentru metodologia v2.2, 01.12.2026)

Fă-le în ordinea asta. Primele două au cel mai mare efect asupra punctajului (criteriul „robustețe metodologică”, 35%), pentru că acum fiabilitatea codării nu e stabilită.

| # | Ce | Cine | Timp | Cum, exact |
|---|---|---|---|---|
| 1 | **V · codurile v2.2 ale României** (36 de itemi, inclusiv cei 6 noi de acoperire a populației) | tu (A) și un coleg (B), separat | ≈ 35 min fiecare | `bash run_annotation.sh` → alegi A sau B → volum „esențial” → sarcina V. Pentru fiecare item deschizi fișierul arhivat sau linkul, citești pasajul indicat și alegi varianta; „necunoscut” dacă nu poți decide. Tasta N te duce la următorul item necompletat. La final: „Blochează sarcina”. |
| 2 | **E · codarea D1–D7** (42) | A și B, separat | ≈ 55 min fiecare | aceeași aplicație, sarcina E; motivul e obligatoriu |
| 3 | **P · pilotul Bulgaria și Polonia** (50) | A și B | ≈ 65 min fiecare | sarcina P; folosește traducerea automată a browserului |
| 4 | **Adjudecarea** | A și B, împreună | 15–30 min | `validare/adjudecare.html`, apoi `python data/team4/analysis/validare/calculeaza_validare.py A B`. Scorul v2.2 se recalculează automat pe codurile fiecăruia, cu același motor ca scorul publicat. |
| 5 | **A · afirmații statistice** (60) și **R · recall** (30 de pagini) | A și B | ≈ 25 + 60 min fiecare | sarcinile A și R |
| 6 | **Relevanța rezultatelor căutării pe portaluri** (D7, diagnostic) | oricine | 15 min | deschide `data/team4/analysis/v2/cautare_portaluri.json`; pentru fiecare statistică, uită-te la primele 3 titluri și notează în note dacă regula automată de relevanță a judecat corect. |
| 7 | **Licența INS TEMPO (POP105B) și a tabelelor de recensământ GUS** | oricine | 10 min | caută pe paginile INS TEMPO o licență și pe paginile GUS „licencja” sau „termeni de utilizare”; trimite-mi linkul și textul. |
| 8 | **Actualitatea S4 și S5 pentru Polonia** | oricine | 15 min | pe gov.pl/udsc și dane.gov.pl notează data ultimei publicări a stocului de documente valabile și a protecției temporare. |
| 9 | **Lista de microdate UNHCR pentru România** (verificare, în afara scorului) | oricine | 10 min | deschide https://microdata.unhcr.org/index.php/catalog/EURO/?page=1&country%5B%5D=179&ps=15&repo=EURO (2 pagini). Verifică: sunt 16 seturi, toate marcate „Licensed data files”, niciunul produs de o instituție publică română. Notează orice set nou sau diferit și trimite-mi lista. Nu trebuie să ceri microdatele. |
| 10 | **Repetiția pitch-ului** cu cifrele v2.2 (47,2 → 84,6 → 92,9 → 100) și o frază despre corecția acoperirii | toată echipa | 1 oră | `deck/pitch-10min/CUM_SA_VORBESTI.md`; cronometrează: timpul planificat nu lasă rezervă. |
| 11 | Repository-ul public, apoi linkul în README | tu | 5 min | la final |
| 12 | Traducerea finală în engleză a tuturor livrabilelor | eu, când îmi spui | — | la final |

Nimic din acestea nu poate fi făcut de AI în locul vostru: o codare făcută de AI nu e o validare umană și nu o prezentăm niciodată așa.

## De ce contează (pe scurt)

Grila juriului întreabă dacă metoda e robustă și dacă două persoane ar obține aceleași rezultate. Acum avem o singură codare umană, iar a doua trecere a fost asistată de AI. **Două codări umane independente sunt cea mai mare îmbunătățire care a rămas la criteriul „robustețe metodologică” (35 de puncte).** Fără ele, raportăm deschis că fiabilitatea nu e stabilită.

## Cum pornești (2 minute)

1. Deschide un terminal în dosarul repository-ului și rulează:
   ```bash
   bash run_annotation.sh
   ```
   Se deschide singur `http://localhost:8770/validare/`. Dacă nu se deschide, intră tu la adresa asta.
   *Fără terminal:* deschide `validare/index.html` din browser. Atunci salvarea se face doar în browser, deci exportă din când în când (butonul „Exportă adnotările”).
2. Alege **Adnotatorul A** (tu) sau **Adnotatorul B** (colegul). Fiecare lucrează pe calculatorul lui sau pe profilul lui.
3. Alege volumul: **esențial** (selectat implicit). Conține cele trei validări critice.
4. Ordinea: **E · Codarea D1–D7**, apoi **P · Verificarea pilotului Bulgaria–Polonia**, apoi **A · Afirmații statistice**.

Răspunsurile se salvează după fiecare item în `validare/adnotari/A.json` (sau `B.json`), cu copii în `validare/adnotari/istoric/`. Poți închide oricând și reveni: aplicația continuă de unde ai rămas.

## Câte itemi și cât durează

| Volum | Ce conține | Timp estimat pe adnotator |
|---|---|---|
| minim | E: toți cei 42 de itemi D1–D7 · A: 30 de pasaje | 60–70 min |
| **esențial** | E: 42 · **V: 36** (codurile v2.2 ale României) · **P: 50** (Bulgaria 25, Polonia 25) · A: 60 de pasaje | ≈ 2 h 50 |
| recomandat | esențial + **V: toți cei 108** (și Bulgaria, Polonia) · **R: 30 de pagini întregi** · B: 30 · D: 20 · C: 8 · G: 6 · F: 6 | ≈ 4 h 20, în mai multe sesiuni |
| extins | toți itemii, inclusiv setul de provocare | ≈ 4 ore |

**Eșantioanele sunt noi și blocate** (sămânța 20261128 pentru A–G, 20261129 pentru P). Nu conțin cele 40 de cifre NLP validate anterior și nici cele 50 de propoziții folosite la corectarea regulii Data Use. Sarcina E nu e un eșantion: cuprinde toate cele 42 de coduri din care se calculează D1, D2, D4, D5 și D7.

Timpii sunt **estimări** (20 de secunde pe un pasaj A, 75 pe o celulă E). După primele 5 itemi, aplicația măsoară timpul tău real; îl vezi în raport.

## Ce înseamnă fiecare întrebare

- **V · Codurile v2 pe statistică:** scorul principal (metodologia v2.2) se calculează din ele. Pentru fiecare statistică publicată verifici cinci lucruri, doar din ce găsești la sursă:
  - **acoperirea:** fișierul de date cuprinde toată populația statisticii, doar o parte (de ex. doar ucrainenii) sau alt concept (de ex. permise emise în loc de stoc)?
  - **licența:** „Copyright” înseamnă nu;
  - **cele 5 defalcări:** în orice format;
  - **întârzierea:** a ultimei publicări (pragul depinde de periodicitate: 30, 45 sau 90 de zile);
  - **regularitatea:** câte perioade cerute din nov. 2024–oct. 2026 au o publicare.

  Codul pus cu AI apare doar după ce blochezi sarcina.
- **P · Verificarea pilotului:** aceleași reguli ca la E, pentru Bulgaria și Polonia. Deschizi fișierul oficial arhivat (sau canalul) și decizi codul. Sursele sunt în bulgară și poloneză: folosește traducerea automată a browserului. Codul pus cu AI apare doar după ce blochezi sarcina.
- **E · Codarea D1–D7:** deschizi canalul (buton „deschide canalul” sau fișierul de dovadă arhivat) și decizi ce găsești acolo, nu ce crezi că ar trebui să fie. 0 = nepublicat; 1 = doar PDF sau text; 2 = tabel structurat, dar parțial; 3 = structurat și complet. La elemente: da / parțial / nu. Alege „necunoscut” dacă nu poți verifica și „temporar inaccesibil” dacă pagina nu se deschide acum. **Motivul e obligatoriu.** Nu vezi codarea echipei până nu termini.
- **A · Afirmații statistice:** e o cifră observată despre oameni (azil, refugiați, protecție temporară, apatrizi, migranți)? O lege, o sumă de bani, o țintă, o dată sau un număr de pagină nu sunt afirmații statistice. Dacă da, clic pe număr îl pune în câmpul „valoare”.
- **B · Atribuirea sursei:** propoziția spune de unde vine cifra? „Responsabil: IGI” e un rol, nu o sursă.
- **R · Recall pe pagini întregi:** citești toată pagina și adaugi câte un rând pentru fiecare afirmație statistică (aceleași reguli ca la A). Dacă nu e niciuna, bifezi „niciuna”. Paginile au fost alese fără să ne uităm la ce a extras programul; așa aflăm ce îi scapă.
- **C · Extragerea valorilor:** scrii tu valoarea, anul, populația și conceptul; nu vezi ce a extras programul.
- **D · Comparabilitate:** întâi verifici dacă cele două cifre măsoară același lucru (populație, perioadă, stoc sau flux…), abia apoi verdictul.
- **G · Confidențialitate:** tabelele sunt **sintetice**. Bifezi celule mici, suprimate, rotunjite. Nimeni nu identifică persoane.
- **F · Găsibilitate:** cronometrezi cât îți ia să găsești o cifră oficială. E un pilot mic: nu reprezintă toți utilizatorii.

Taste: `1`–`7` alegi răspunsul · `Enter` trimiți · `S` sari · `U` nesigur · `Alt` + săgeți navighezi.
**Un răspuns trimis se blochează.** Dacă ai greșit, scrie în note; adjudecarea rezolvă la final. Primii itemi marcați „EXERCIȚIU” nu se numără.

## Cum adnotează colegul independent

**Ce îi trebuie colegului:** repository-ul (`git pull`), arhiva cu datele brute din Release (pentru sarcina E) și arhiva cu dovezile pilotului `statonauts_pilot_BG_PL_dovezi_2026-11-28.zip` (pentru sarcina P), dezarhivate într-un dosar. Pornește serverul cu `INCNAV_RAW=<dosarul acela> python validare/server.py`. Dacă nu are arhivele, linkurile „deschide canalul” merg oricum, spre site-urile oficiale.

- Colegul alege **Adnotatorul B** și face același volum. Nu vă uitați unul la răspunsurile celuilalt și nu vă consultați până nu terminați amândoi.
- Dacă lucrați pe calculatoare diferite, fiecare exportă fișierul (`Exportă adnotările`) și îl pune în `validare/adnotari/` (sau îl urcă în repository).

## După ce terminați amândoi

1. **Adjudecarea:** `http://localhost:8770/validare/adjudecare.html`. Vedeți doar dezacordurile, alegeți decizia și scrieți motivul. Răspunsurile originale A și B rămân neschimbate.
2. **Rezultatele**, generate automat:
   ```bash
   python data/team4/analysis/validare/calculeaza_validare.py A B
   ```
   Se scriu `validare/rezultate/RAPORT_VALIDARE.md` și `raport_validare.json`: acord brut, kappa Cohen (ponderat la codurile ordinale), alpha Krippendorff, AC1 Gwet, intervale de încredere bootstrap pe documente, scorul D1–D7 recalculat din codurile fiecăruia și comparația cu modelul (doar după blocare).
3. Spune-mi că ați terminat: integrez rezultatele în rapoarte, în fișă și în prezentare. Dacă acordul e mic, nu îl ascundem. Analizăm de ce (ghid ambiguu, categorii neclare), iar orice regulă revizuită o testăm pe un eșantion nou.

## Cele patru tipuri de lucru rămas

| Tip | Ce intră | Cine |
|---|---|---|
| **Automat** | variantele de robustețe (D3 pe statistică, D2 împărțit, D6 cu acoperire și reper comun, D7 neutru instituțional, reguli de agregare, matricea D4), corectarea neconcordanțelor, formulele pentru bonus, matricea de conformitate, auditul, PDF-ul | eu, fără să aștept nimic |
| **Adnotarea ta** | E, P, A (volumul esențial), apoi B, C, D, G, F | tu, adnotatorul A |
| **Al doilea om** | aceleași sarcini, orb, apoi adjudecarea împreună | un coleg, adnotatorul B |
| **Dovezi externe** | confirmarea IGI și INS, recenzia de expert, accesul juriului la repository (îl faci public tu la final) | echipa, mentora |

Rezultatele validării nu se scriu în niciun raport până nu există ambele fișiere `A.json` și `B.json`. Până atunci, fiabilitatea rămâne raportată ca „nestabilită”.

## Panoul sarcinilor umane

| Sarcină | Cine | Prioritate | Efort | Stare |
|---|---|---|---|---|
| Codarea D1–D7 (E), adnotatorul A | tu | **P0** | ≈ 55 min | de făcut |
| Codurile v2.2 (V), adnotatorul A | tu | **P0** | ≈ 35 min (România), ≈ 90 min (toate) | de făcut |
| Codurile v2.2 (V), adnotatorul B | un coleg | **P0** | la fel | de făcut |
| Licența INS TEMPO (POP105B) și a tabelelor de recensământ GUS | oricine | P1 | 10 min | de făcut |
| Verificarea pilotului (P), adnotatorul A | tu | **P0** | ≈ 65 min | de făcut |
| Validarea NLP (A, 60 de pasaje), adnotatorul A | tu | **P0** | ≈ 25 min | de făcut |
| Codarea D1–D7 (E), adnotatorul B | un coleg | **P0** | ≈ 55 min | de făcut |
| Verificarea pilotului (P), adnotatorul B | un coleg | P0 | ≈ 65 min | de făcut |
| Validarea NLP (A, 60 de pasaje), adnotatorul B | un coleg | P0 | ≈ 25 min | de făcut |
| Recall NLP (R, 30 de pagini) | tu și colegul | P1 | ≈ 60 min fiecare | de făcut |
| Sarcinile B, C, D, G, F (volum recomandat) | tu și colegul | P1 | ≈ 65 min fiecare | de făcut |
| Adjudecarea dezacordurilor | amândoi, împreună | P1 | 15–30 min | după adnotare |
| Repetiția pitch-ului (v2.2: 47,2 → 84,6 → 92,9 → 100) | toată echipa | P1 | 1 oră | de făcut |
| Clarificări instituționale (IGI: scopul foii CA, „cumulat” vs stoc; INS: apatrizii trimiși la Eurostat) | echipa, prin e-mail | P2 | 30 min de scris | de trimis (nu se așteaptă răspuns înainte de predare) |
| Recenzie de expert (EGRISS/UNHCR, confidențialitate) | mentora sau un expert | P2 | — | de cerut |
| Totul în afară de acestea (eșantionare, extragere, calcule, rapoarte) | — | — | 0 min | **automat, gata** |

Materialele pregătite, în caz că vrei să le vezi: `validare/date/cadru_esantionare.json` conține sămânța, cadrul de eșantionare, straturile, probabilitățile de includere și împărțirea pe documente, pentru seturile de antrenament, ghid, calibrare, evaluare finală blocată și provocare.
