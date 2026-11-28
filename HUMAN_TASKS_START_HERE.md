# Sarcinile umane: începe de aici

Acest fișier e pentru tine și pentru un coleg care va adnota. Nu trebuie să știi programare. Tot ce se poate automatiza e deja pregătit: eșantioanele, pasajele, paginile, linkurile, ordinea, salvarea și calculul rezultatelor. Tu iei doar decizia.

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
3. Alege volumul: **recomandat** pentru concurs, **minim** dacă ai puțin timp.
4. Începe cu sarcina **E · Codarea D1–D7**. E cea mai importantă.

Răspunsurile se salvează după fiecare item în `validare/adnotari/A.json` (sau `B.json`), cu copii în `validare/adnotari/istoric/`. Poți închide oricând și reveni: aplicația continuă de unde ai rămas.

## Câte itemi și cât durează

| Volum | Ce conține | Timp estimat pe adnotator |
|---|---|---|
| **minim** | E: 24 de celule (6 statistici × 4 canale naționale) · A: 20 de pasaje | 35–45 min |
| **recomandat** | E: toți 42 de itemi (celule + elementele D4, D5, D7) · A: 30 · B: 15 · C: 8 · D: 10 · G: 6 | 80–95 min |
| **extins** | toți itemii, inclusiv setul de provocare și F (6 căutări de utilizator) | ≈ 3 ore |

Timpii sunt **estimări** (20 de secunde pe un pasaj A, 75 pe o celulă E). După primele 5 itemi, aplicația măsoară timpul tău real; îl vezi în raport.

## Ce înseamnă fiecare întrebare

- **E · Codarea D1–D7:** deschizi canalul (buton „deschide canalul” sau fișierul de dovadă arhivat) și decizi ce găsești acolo, nu ce crezi că ar trebui să fie. 0 = nepublicat; 1 = doar PDF sau text; 2 = tabel structurat, dar parțial; 3 = structurat și complet. La elemente: da / parțial / nu. Alege „necunoscut” dacă nu poți verifica și „temporar inaccesibil” dacă pagina nu se deschide acum. **Motivul e obligatoriu.** Nu vezi codarea echipei până nu termini.
- **A · Afirmații statistice:** e o cifră observată despre oameni (azil, refugiați, protecție temporară, apatrizi, migranți)? O lege, o sumă de bani, o țintă, o dată sau un număr de pagină nu sunt afirmații statistice. Dacă da, clic pe număr îl pune în câmpul „valoare”.
- **B · Atribuirea sursei:** propoziția spune de unde vine cifra? „Responsabil: IGI” e un rol, nu o sursă.
- **C · Extragerea valorilor:** scrii tu valoarea, anul, populația și conceptul; nu vezi ce a extras programul.
- **D · Comparabilitate:** întâi verifici dacă cele două cifre măsoară același lucru (populație, perioadă, stoc sau flux…), abia apoi verdictul.
- **G · Confidențialitate:** tabelele sunt **sintetice**. Bifezi celule mici, suprimate, rotunjite. Nimeni nu identifică persoane.
- **F · Găsibilitate:** cronometrezi cât îți ia să găsești o cifră oficială. E un pilot mic: nu reprezintă toți utilizatorii.

Taste: `1`–`7` alegi răspunsul · `Enter` trimiți · `S` sari · `U` nesigur · `Alt` + săgeți navighezi.
**Un răspuns trimis se blochează.** Dacă ai greșit, scrie în note; adjudecarea rezolvă la final. Primii itemi marcați „EXERCIȚIU” nu se numără.

## Cum adnotează colegul independent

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

## Panoul sarcinilor umane

| Sarcină | Cine | Prioritate | Efort | Stare |
|---|---|---|---|---|
| Codarea D1–D7 (E), adnotatorul A | tu | **P0** | 30–55 min | de făcut |
| Codarea D1–D7 (E), adnotatorul B | un coleg | **P0** | 30–55 min | de făcut |
| Sarcinile A, B, C, D, G (volum recomandat) | tu și colegul | P1 | 40 min fiecare | de făcut |
| Adjudecarea dezacordurilor | amândoi, împreună | P1 | 15–30 min | după adnotare |
| Pilotul de găsibilitate (F) | oricine din echipă | P2 | 20–25 min | opțional |
| Verificarea codării Bulgariei și Poloniei (`pilot.html`, tabelul „statistici × canale”: deschizi sursa din motiv și confirmi sau corectezi codul) | tu sau colegul | P1 | 40–60 min | de făcut |
| Repetiția pitch-ului (49,8 → 88,8 → 97,1 → 100) | toată echipa | P1 | 1 oră | de făcut |
| Clarificări instituționale (IGI: scopul foii CA, „cumulat” vs stoc; INS: apatrizii trimiși la Eurostat) | echipa, prin e-mail | P2 | 30 min de scris | de trimis (nu se așteaptă răspuns înainte de predare) |
| Recenzie de expert (EGRISS/UNHCR, confidențialitate) | mentora sau un expert | P2 | — | de cerut |
| Totul în afară de acestea (eșantionare, extragere, calcule, rapoarte) | — | — | 0 min | **automat, gata** |

Materialele pregătite, în caz că vrei să le vezi: `validare/date/cadru_esantionare.json` conține sămânța, cadrul de eșantionare, straturile, probabilitățile de includere și împărțirea pe documente, pentru seturile de antrenament, ghid, calibrare, evaluare finală blocată și provocare.
