# Adăugarea unei țări noi (șablon)

Aceasta e procedura folosită pentru piloții Bulgaria și Polonia (`PILOT_INTERNATIONAL.md`). Se copiază blocul Bulgariei sau al Poloniei din `analysis/pilot/pilot_tari.json` și se completează pas cu pas.

## Pasul 1 · Harta canalelor naționale (30–45 min)

Se completează trei locuri de canal, `ch`, în această ordine:

| Loc | România | Bulgaria | Polonia |
|---|---|---|---|
| a · institutul de statistică | INS (TEMPO, recensământ) | NSI (recensământ) | GUS (recensământ) |
| b · autoritatea pentru azil / migrație | site-ul IGI | site-ul ДАБ | UdSC pe gov.pl și migracje.gov.pl |
| c · portalul de date deschise | data.gov.ro | data.egov.bg | dane.gov.pl |

Unde se caută:
- pagina „statistici”, „informații curente” sau „rapoarte” a autorității;
- API-ul portalului, căutând autoritatea ca editor (`/institutions` sau `organization`);
- tabelele anexă ale recensământului, pentru apatrizi.

## Pasul 2 · Descărcare și amprentare (20 min)

- Se salvează fiecare fișier care conține una dintre S1–S6, împreună cu antetele HTTP (`curl -D`).
- Se înregistrează SHA-256 al fiecărui fișier în `manifest_dovezi.csv`.
- Un instantaneu mai vechi nu se suprascrie niciodată.

## Pasul 3 · Codarea S1–S6 × 3 canale (30–60 min)

| Cod | Semnificație |
|---|---|
| 0 | nepublicat în fereastra de referință |
| 1 | doar PDF sau text web |
| 2 | structurat, dar parțial: o subpopulație, un singur recensământ sau doar un top |
| 3 | structurat și complet |

Se scrie motivul pentru fiecare celulă. Dacă un stoc nu e publicat, dar un flux este, stocul se codează 0, iar fluxul se raportează ca variantă de sensibilitate.

## Pasul 4 · Actualitate și regularitate (15 min)

- `lag`: zilele mediane de la sfârșitul lunii de referință până la publicare. Se folosesc datele din metadatele portalului, data „publicat prima dată” a site-ului sau antetul HTTP Last-Modified, și se spune care.
- `exp` / `pub`: perioadele așteptate și perioadele găsite în ultimele 24 de luni.

## Pasul 5 · Elementele D4, D5, D7 (20 min)

- Fiecare element se codează da, parțial sau nu, cu o notă.
- Se setează semnalul de protecție dacă celule nenule sub 5 sunt publicate neprotejate.

## Pasul 6 · Verificările de coerență (30 min)

- Referințele se descarcă cu `analysis/pilot/descarca_eurostat.py <ISO2>`, plus API-ul UNHCR pentru apatrizi.
- Întâi se aliniază conceptele. De exemplu, deciziile Eurostat în primă instanță exclud procedurile întrerupte, iar Eurostat numără persoane, nu cereri.
- Fiecare verificare se tipizează „aliniată” (notată după diferența procentuală), „nedocumentată” (0,25) sau „diferită” (0).

## Pasul 7 · Scorare și verificare (10 min)

- Se deschide `pages/pilot.html`. Țara nouă apare după ce blocul ei e în `pilot_tari.json` (se adaugă în lista paginii).
- O a doua persoană codează orb aceleași celule (Human Validation Lab, sarcina E) înainte ca rezultatul să fie raportat.
- Pentru metodologia v2.2 se completează și `analysis/v2/coding_sheet_v2_blank.csv` (acoperirea `cov`, publicarea completă `full`, periodicitatea); scorul îl calculează `metodologie_v2.py`, iar IncNav-X îl preia automat.

**Total:** circa 2,5–4 ore pe țară pentru un codor. Mai mult pentru o limbă pe care codorul nu o citește.
