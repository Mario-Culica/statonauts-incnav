# Outstanding validation and remaining human work

These tasks cannot be completed by software. None of them has been simulated or filled with AI output presented as human work.

## 1. Independent human annotation

| Task | What exists | What is missing | Where |
|---|---|---|---|
| Recoding of the D1–D7 codes for Romania (lab task E, 42 items) | **done 6 Dec 2026 by one team member, blind**: 71% agreement with the AI-assisted codes, κ 0.63; 12 disagreements adjudicated at source; one error corrected (IGI link, 42.5 → 45.8); AI-assisted codes right on 39 of 42 after adjudication | a second team member coded the same 42 items blind on 8 Dec 2026: 71.4% agreement between the two people, κ 0.65; the 12 human–human disagreements were adjudicated at the source on 8 Dec 2026 | `validare/adnotari/A.json`, `validare/adnotari/adjudecare_E.json`, `validare/rezultate/E_A_vs_model.json` |
| Per-statistic checks (task V, 108 items) and Bulgaria–Poland pilot codes (task P, 50 items) | **coded blind by two team members**: V 55.6%, κ 0.50; P 56.0%, κ 0.49 | adjudication of 48 (V) and 22 (P) disagreements, then rescoring from adjudicated codes | `validare/adnotari/A.json`, `validare/adnotari/B.json`, `validare/rezultate/RAPORT_VALIDARE.md` |
| Poland D7 link code | the automatic link check (6 Dec 2026) finds no direct link from the UdSC “Statystyki migracyjne” page to files or to dane.gov.pl, only sub-menus (Raporty okresowe → Raporty miesięczne → year); the sheet says yes | a person decides whether a link three clicks deep counts | `validare/rezultate/D7_link_autocheck.json` |
| Recoding of the national channel (24 cells: 6 core statistics × 4 channels) | blank sheet, instructions, kappa script, browser form; an AI-assisted source audit (not blind, 3 Dec 2026) | a second human coder, blind to the team’s coding (planned) | `recodare/`, `pages/recodare.html`, `recodare/audit_AI_Codex_2026-12-03/` |
| NLP claim extraction and audit decision (current rules) | 40-case sample coded on an earlier rule version by one analyst and an AI-assisted second pass | a fresh stratified sample on the **current** rules, coded by two humans | protocol below |
| Data Use corrected rule (statistical claims, source attribution) | **fresh sample coded blind by a professor (lab task A, annotator C, 7 Dec 2026)**: 66 sentences from 8 document groups; precision 2 of 2, recall 2 of 18 (11%); English 0 of 10, Romanian 2 of 8 (answers corrected by the professor on 9 Dec 2026) | a second coder on task A, for agreement; widening the rule (survey percentages, English); the attribution step (task U) | `validare/adnotari/C.json`, `validare/rezultate/A_profesor_vs_regula.json` |

**Recall (added 29.11.2026):** the fresh NLP sample (lab task A) starts from extracted sentences, so it measures mainly precision. Lab task R samples 30 whole pages independently of the extractor (three vocabulary strata, inclusion probabilities stored per page). Coders list every statistical claim on the page. `calculeaza_validare.py` then reports recall on the extractor's two target quantities (asylum applications, temporary-protection beneficiaries), weighted and unweighted, plus coder agreement on the number of claims per page. Not run yet.

### Protocol for a fresh NLP annotation (prepared, not run)

1. **Sample.** Rerun `analysis/nlp.py`; draw 60 claims from `nlp/N2_N3_afirmatii_extrase_si_verificate.csv`, stratified by verdict (all 10 comparable claims, 25 “not comparable”, 25 at random), seed 20261128.
2. **Unit and criteria** (each 0/1, plus a note):
   - *metric correct*: the sentence reports asylum applications or temporary-protection beneficiaries as coded;
   - *value correct*: the extracted number is exactly the number in the sentence (thousand separators resolved), regardless of whether it is the right statistic;
   - *year correct*: the reference year of the number, not the year of the document;
   - *scope*: national total / subpopulation (citizenship, procedure, centre) / other country / unclear, decided from the text only, never from the size of the number;
   - *audit decision correct*: given the scope, the verdict (comparable / not comparable; within 2%, 2–5%, > 5%) is the one a careful analyst would give.
3. **Coders.** Two people who did not write the rules, working independently with the source PDF page open.
4. **Report.** Per-criterion agreement, Cohen’s κ with bootstrap CI, PABAK, prevalence index; per-class precision, recall and F1 for the verdict; confusion matrix; error taxonomy (OCR/number format, wrong year, scope mistaken, table vs text).
5. **Do not** use AI-assisted labels as a substitute for either coder.

## 2. Institutional clarification

- **IGI:** why the open-data asylum sheet covers Ukrainian citizens only, and why July–August 2026 follow the total; whether “cumulative” (201,890) is meant as a stock; the 2024 gap with Eurostat (162,147 vs 179,735).
- **INS:** the release date and the reuse licence of TEMPO matrix POP105B (stateless persons, 293 on 1.1.2025, the same series sent to Eurostat), and how it relates to the census (61).
- **IGI / data.gov.ro:** the original release dates of the monthly files (CKAN `metadata_created` is used as a proxy for publication).
- **Government:** whether the monthly integration report (stopped after April 2025) will resume; why its text and Table 2 differ (6,104 vs 6,112 contracts).

## 3. Documents or data not available offline

- Worldwide World Bank SPI series, to compare the variability of the same SPI variable inside and outside Europe (validity, AUD-30).
- The original IncNav Task Outline and Background paper are organiser materials and are not redistributed; the mapping in AUDIT_REPORT.md §5 cites them.

## 4. Additional country assessments

The 31-country analysis is an automated **portal screening**, not a full national assessment. A full manual assessment with the same coding sheet is needed for at least two countries with contrasting portal coverage (for example one country with no harvested datasets, such as Finland, and one with many, such as Greece). Not done; no replication by independent evaluators is claimed.

## 5. External expert validation

- Review of the 6-statistic selection and the applicability decisions by an EGRISS or UNHCR statistician.
- Review of the small-cell threshold (5) and the protection recommendations by a disclosure-control specialist.
- Review of the 3-indicator grouping (I1–I3) against the IncNav framework by the organisers.

## 6. Not tested

- macOS execution of the full `run_all.sh` (run on Windows locally; on Linux, every push to GitHub runs the checks with Python 3.9 and 3.12).
