# Recodarea independentă (al doilea codor uman)

Scop: să arătăm că notele canalului național nu depind de o singură persoană. Durează 30–45 de minute.

**Stadiu:** recodarea umană e planificată. Auditul asistat de AI din `audit_AI_Codex_2026-12-03/` nu se deschide înainte de a termina.

**Cel mai simplu:** deschide aplicația și intră în `pages/recodare.html`. Completezi cele 24 de rânduri, apeși „Calculează acordul” abia la final și descarci fișa CSV. Trimite echipei CSV-ul și cele trei cifre: acordul exact, kappa Cohen și kappa ponderat. Pașii de mai jos sunt varianta fără aplicație.

**După recodare** (o face echipa): trece rezultatul în `data/team4/deliverables/1_DIMENSION_CARD.md` (rândul „Limitations”), în `data/team4/deliverables/ro/1_FISA_DIMENSIUNII.md`, în `data/team4/deliverables/OUTSTANDING_VALIDATION.md` și în slide-ul `robust` din pitch. Dezacordurile discutate se notează cu decizia luată.

## Pași

1. **Nu te uita** la codarea echipei (`data/team4/analysis/input/coding_sheet_core_statistics.csv`) înainte să termini.
2. Deschide `fisa_recodare_D1-D7.csv`. Are 24 de rânduri: 6 statistici de bază EGRISS × 4 canale naționale (INS Tempo, recensământ, site-ul IGI, data.gov.ro).
3. Pentru fiecare rând, caută statistica pe canalul respectiv și completează:
   - **level**, de la 0 la 3:
     - 0 = nu există;
     - 1 = doar PDF sau comunicat oficial;
     - 2 = tabel structurat, dar parțial (o subpopulație, o perioadă, alt concept);
     - 3 = tabel structurat și complet.
     Presa nu contează.
   - **identification**: direct / condiționat / indirect / lipsă documente / necunoscut (regula R3 din `pages/metodologie.html`);
   - **evidence_link**: linkul exact unde ai găsit (sau „negăsit”);
   - **note**: orice dubiu.
4. Rulează:
   ```
   node recodare/kappa_recodare.js recodare/fisa_recodare_D1-D7.csv
   ```
   Scriptul dă acordul exact, kappa Cohen, kappa ponderat și lista dezacordurilor.
5. Discutați fiecare dezacord, notați decizia și treceți rezultatul în documentație (secțiunea 4) și în pitch.

## Reguli

- Codezi doar canalele naționale. Eurostat și UNHCR sunt termen de comparație.
- O statistică se notează după cea mai bună publicare găsită pe acel canal (regula R2: fără dubluri).
- Dacă nu găsești nimic, scrie 0. „Nepublicat” nu e același lucru cu o cifră de 0.
