# International pilot: Bulgaria and Poland

**Status: preliminary.** The Bulgaria and Poland codings were made **with AI assistance** (Claude), from official files downloaded and read on 28.11.2026. They are **not human codings**. A person must check them (Human Validation Lab, task P, or the cell table in `pilot.html`) before they are reported as results. Romania's v1 coding is human; its v2.2 per-statistic codes were extracted with AI assistance from those files and are also awaiting a two-person check (task V).

**Methodology v2.2 (primary from 1 Dec 2026):** Bulgaria **43.0**, Poland **68.3**, Romania **35.5** (§3b; `METHODOLOGY_AUDIT_V2.md` §4). The §3 table was computed with v1 (Bulgaria 53.4, Poland 76.5, Romania 49.8) and is kept as the baseline.

**Goal:** test the scoring sheet's question 3.2, “can the approach reasonably be applied in other countries?”, by applying the unchanged codebook to two more countries.

## 1. Why these two countries

- **Poland** is the second-largest host of people under temporary protection in the EU, after Germany (Eurostat `migr_asytpsm`, October 2026: 848,285; Germany 1,307,560).
- **Bulgaria** is a neighbour of Romania with a similar system size (82,765 under temporary protection; 3,895 asylum applications in 2025).

Both are EU members, so Eurostat gives a common reference for D6.

## 2. What was done

1. Mapped the national channels using the Romania pattern: statistics office (census), asylum authority website, national open-data portal.
2. Downloaded each file that holds one of the 6 core statistics. There are 57 files in total, listed with SHA-256 hashes in `analysis/pilot/manifest_dovezi.csv`.
3. Coded every statistic × channel cell (0–3) and every D4, D5 and D7 element with the codebook rules (`CODEBOOK.md` §2). Each code has a written reason.
4. Built coherence checks (D6) only between national figures and Eurostat or UNHCR figures with the same concept. The rules follow Romania: concept conflicts score 0, and an undocumented definition scores 0.25.
5. Computed the scores with the unchanged engine (`team4-engine.js`) in `pilot.html`.

No rule, threshold or weight was changed for the pilot.

## 3. Results, v1 baseline (engine output, 28.11.2026)

| | Romania (human coding) | Bulgaria (preliminary) | Poland (preliminary) |
|---|---|---|---|
| D1 Availability | 66.7 | 50 | 83.3 |
| D2 Open format | 25 | 33.3 | 75 |
| D3 Timeliness (capped at D1) | 66.7 (raw 100) | 50 (raw 95.8) | 83.3 (raw 85.4) |
| D4 Disaggregation | 30 | 60 | 60 |
| D5 Metadata | 64.3 | 42.9 | 78.6 |
| D6 Coherence | 46.2 (13 checks) | 87.5 (8 checks) | 80.6 (9 checks) |
| D7 Findability | 50 | 50 | 75 |
| **I1 / I2 / I3** | 58.4 / 45.2 / 48.4 | 50 / 54.6 / 55 | 79.2 / 78.1 / 71.7 |
| **Score v1** | **49.8** | **53.4** | **76.5** |

Bulgaria sensitivity (v1): if the monthly temporary-protection registrations PDF (a flow) were accepted as S5, Bulgaria's v1 score would be 58.2. The stock is not published, so the main coding is 0.

## 3b. Results under methodology v2.2 (primary)

Source: `analysis/v2/rezultate_v2.json`, written by `analysis/v2/metodologie_v2.py` from the codes in `analysis/v2/coduri_v2.json`. All three countries' per-statistic codes are AI-assisted; Bulgaria and Poland are preliminary. **None has been checked by two people yet.**

| | Romania | Bulgaria (preliminary) | Poland (preliminary) |
|---|---|---|---|
| D1 Availability | 66.7 | 50.0 | 83.3 |
| D2 Format and licence | 18.9 | 16.7 | 62.5 |
| D3 Timeliness (thresholds by periodicity) | 12.5 | 32.6 | 46.5 |
| D4 Disaggregation | 10.3 | 20.0 | 41.7 |
| D5 Metadata (present and correct) | 58.3 | 50.0 | 83.3 |
| D6 Coherence (6 fixed slots) | 33.3 | 91.7 | 91.7 |
| D7 Findability (institution-neutral) | 50.0 | 50.0 | 80.0 |
| **I1 Availability and findability** | 58.4 | 50.0 | 81.7 |
| **I2 Open, documented format** | 36.8 | 52.8 | 79.2 |
| **I3 Timeliness and detail** | 11.4 | 26.3 | 44.1 |
| **Score v2.2 (mean of 3 indicators)** | **35.5** | **43.0** | **68.3** |
| 90% interval · P(≥ 50) | 19.2–51.4 · 0.07 | 31.9–51.3 · 0.11 | 52.0–80.5 · 0.97 |
| bounds for unknown values | 35.1–36.0 | 42.1–44.0 | 64.2–72.5 |
| unknown elements | S6 licence | none | S4 and S5 timeliness, S6 licence |
| v1 baseline | 49.8 | 53.4 | 76.5 |

- **Why Romania is lower than in v1:** its structured asylum file covers 38.5% of applicants, its temporary-protection file counts permits and not the stock, and decisions appear once in 8 quarters. v2.2 credits each release by the share of the population it covers. Bulgaria's and Poland's structured releases cover their full populations.
- **Paired differences** (20,000 common methodological scenarios): Poland − Romania 32.8 (90% interval 25.9 to 39.7), Poland − Bulgaria 25.3 (19.3 to 30.2), Romania − Bulgaria −7.5 (−14.8 to 3.0, positive in 13% of scenarios). Poland is above both other countries; Romania and Bulgaria are not ranked. These differences do not include coding uncertainty.
- **S7 (IDPs)** does not apply to any of the three countries, so N = 6 for all.

## 4. What the pilot shows

1. **The method transfers without changes.** The same 6 statistics, the same three kinds of national channel and the same rules applied in both countries. Only the institutions differ:
   - Bulgaria: ДАБ (State Agency for Refugees), NSI, data.egov.bg;
   - Poland: UdSC (Office for Foreigners), the Ministry of Digital Affairs, GUS, dane.gov.pl.
2. **The differences are in dissemination, not production.** All three countries report applications, decisions, pending cases and temporary protection to Eurostat. What differs is what they release themselves. None of the three publishes the stock of pending cases nationally.
3. **Coherence is high where national structured data exist:**
   - Bulgaria, 2025 applications: identical (3,895 vs 3,895);
   - Poland, temporary-protection stock on 01.01.2026: differs by 2 persons (969,248 vs 969,250);
   - Romania's lower D6 comes from undocumented scope and concepts (the IGI monthly sheet), not from missing data.
4. **The method finds problems that would otherwise go unnoticed:**
   - Poland's interactive map gives 12,345 applications for 2025, while the same office's annual table gives 13,232 persons. The map does not say it counts applications, not persons.
   - Bulgaria's temporary-protection figure is a cumulative count of registrations (236,654), much larger than the stock (82,765).
5. **Small-cell protection differs.** Poland's temporary-protection file masks values below 2 (2,039 cells), but the asylum tables in all three countries publish cells of 1–4 people. The do-no-harm flag applies to all three.

## 5. Limitations (stated, not hidden)

- **AI-assisted coding, one pass:** no human check yet and no inter-coder reliability.
- **One extraction date** (28.11.2026). Bulgaria's portal returned HTTP 403 twice from our location and was coded “partial” (stable access), following the rule that a failed access is never coded 0 on its own.
- **Timeliness evidence is thinner than for Romania:**
  - Bulgaria overwrites its files, so only one release lag (12 days) could be measured;
  - Poland's lags come from HTTP Last-Modified headers, which can be later than the first publication.
- **Language:** sources were read in Bulgarian and Polish with AI assistance; a native speaker should check the labels.
- **Census figures:** Bulgaria's census stateless figure (539) appears only in a PDF. Poland's (66) is in a structured annex. Both differ from UNHCR's 2021 figures (1,120 and 1,387) because of the concept, as in Romania.
- **Scores are not a ranking.** Two countries are not a sample; the comparison only shows that the method runs and separates different practices.

## 6. Time spent

Roughly 2–3 hours for both countries (not timed precisely), including finding the sources, downloading, extraction and coding, with AI assistance. A human coder without AI should plan more, especially for an unfamiliar language.

## 7. Files

- `analysis/pilot/pilot_tari.json`: the coding, with the reason for each cell, the coherence checks and their sources.
- `analysis/pilot/input/`: Eurostat and UNHCR API responses (open licence).
- `analysis/pilot/descarca_eurostat.py`: downloads the Eurostat references again.
- `analysis/pilot/manifest_dovezi.csv`: SHA-256 and source URL of every downloaded file. The files themselves are in the private release asset `statonauts_pilot_BG_PL_dovezi_2026-11-28.zip` (release `date-2026-11-24`), not in the repository.
- `pilot.html`: scores recomputed in the browser, with the full coding table.
- `ONBOARDING_NEW_COUNTRY.md`: the step-by-step template used here.
