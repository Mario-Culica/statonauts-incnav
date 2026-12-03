# Audit asistat de AI al foii de codare (3 decembrie 2026)

**Ce este:** o verificare a celor 24 de rânduri din `../fisa_recodare_D1-D7.csv` (6 statistici de bază × 4 canale naționale), făcută de un asistent AI (Codex), care a citit sursele oficiale și a consultat codarea echipei.

Nu e oarbă; recodarea umană e planificată.

## Fișiere

| Fișier | Conținut |
|---|---|
| `fisa_audit_AI_initiala.csv` | prima trecere a asistentului AI |
| `fisa_audit_AI_revizuita.csv` | a doua trecere, după ce asistentul a citit sursele mai larg; pe aceasta se calculează acordul de mai jos |
| `raport_audit_AI.txt` | raportul asistentului AI (ce a verificat, cum) |
| `dovada_TEMPO_POP105B.json` | răspunsul API-ului INS TEMPO pentru matricea POP105B, categoria „Apatrid”, descărcat de noi la verificare |

Fișierele descărcate de asistent (PDF-uri, XLS-uri, circa 65 MB) rămân local și nu sunt în repo.

## Acord cu codarea echipei

24 de rânduri, acord exact 75% (18 din 24), kappa Cohen 0,543.

## Cele 6 dezacorduri, verificate de noi pe sursa oficială

| Rând | Echipa | AI | Decizia | Motiv |
|---|---|---|---|---|
| S6 · INS TEMPO | 0 | 3 | **acceptat** (structurat; licența și întârzierea rămân necunoscute) | matricea POP105B are categoria „Apatrid”, serie anuală 2014–2025 (293 în 2025), actualizată pe 19.10.2026; căutarea noastră pe numele tabelelor o ratase |
| S4 · site IGI | 0 | 1 | **acceptat** | comunicatul IGI din 17.07.2026: 4.634 de beneficiari de protecție internațională cu drept de ședere la 7 iulie 2026 |
| S4 · data.gov.ro | 0 | 2 | respins | setul IGI despre programul de integrare e din 2016, în afara ferestrei, și nu dă stocul |
| S3 · recensământ | 0 | 2 | respins | tabelul 4.4 dă motivul ultimei mutări, nu statutul legal; e un proxy, iar regula de scop exclude proxy-urile |
| S4 · recensământ | 0 | 2 | respins | același tabel 4.4, același motiv |
| S6 · recensământ | 2 | 3 | fără efect | S6 e deja publicat structurat (TEMPO), deci scorul nu se schimbă |

Cele două corecturi sunt aplicate în `data/team4/analysis/v2/coding_sheet_v2_RO_BG_PL_ai_assisted.csv` și duc România de la 35,5 la 42,5 (vezi `data/team4/deliverables/CHANGELOG.md`, intrarea din 3 decembrie 2026).

---

**English summary.** An AI assistant (Codex) checked the 24 rows of the national-channel sheet against official sources after seeing the team's coding. Not blind; human recoding planned. Agreement with the team: 75% (18/24), Cohen's kappa 0.543. Of the 6 disagreements, we checked each on the official source: 2 accepted (S6 in INS TEMPO matrix POP105B; S4 in an IGI press release of 17.07.2026), 3 rejected as out of window or proxies, 1 without effect. The two corrections raise Romania from 35.5 to 42.5.
