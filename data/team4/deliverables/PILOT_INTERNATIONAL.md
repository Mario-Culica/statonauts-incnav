# International pilot: Bulgaria and Poland

**Status: checked by two people and adjudicated.** The Bulgaria and Poland codings were first made **with AI assistance** (Claude), from official files downloaded and read on 28.11.2026. Two team members then coded the 50 pilot items blind (Human Validation Lab, task P: 56.0% agreement, κ 0.49), and every disagreement was adjudicated at the source on 8 December 2026. Romania's per-statistic codes went through the same check (task V). The scores below use the adjudicated codes.

**Result:** Bulgaria **55.0**, Poland **74.1**, Romania **47.2** (§3).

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
5. Computed the scores with the unchanged engine (`assets/js/team4-engine.js`) in `pages/pilot.html`.

No rule, threshold or weight was changed for the pilot.

## 3. Results

Source: `analysis/v2/rezultate_v2.json`, written by `analysis/v2/metodologie_v2.py` from the codes in `analysis/v2/coduri_v2.json`. All three countries' per-statistic codes are AI-assisted; **All were then coded blind by two team members and adjudicated at the source on 8 December 2026.**

| | Romania | Bulgaria | Poland |
|---|---|---|---|
| D1 Availability | 75.0 | 75.0 | 100.0 |
| D2 Format and licence | 18.8 | 20.8 | 79.2 |
| D3 Timeliness (thresholds by periodicity) | 33.7 | 45.1 | 53.5 |
| D4 Disaggregation | 15.0 | 36.3 | 41.7 |
| D5 Metadata (present and correct) | 66.7 | 58.3 | 83.3 |
| D6 Coherence (6 fixed slots) | 33.3 | 91.7 | 91.7 |
| D7 Findability (institution-neutral) | 80.0 | 60.0 | 80.0 |
| **I1 Availability and findability** | 77.5 | 67.5 | 90.0 |
| **I2 Open, documented format** | 39.6 | 56.9 | 84.7 |
| **I3 Timeliness and detail** | 24.4 | 40.7 | 47.6 |
| **Score (mean of 3 indicators)** | **47.2** | **55.0** | **74.1** |
| 90% interval · P(≥ 50) | 31.3–67.6 · 0.38 | 44.0–65.2 · 0.78 | 56.6–87.6 · 0.99 |
| bounds for unknown values | 42.1–55.4 | 39.2–72.4 | 65.1–83.1 |
| unknown elements | 6: licence of S1 and S6, lag of S2 and S6, coverage of S1 and S2 | 21 (lags, licences and breakdowns of S3 and S5, the S5 2024 coherence check, two findability items) | 17 (lags of S3–S5, breakdowns of S3 and S4, the S5 2024 coherence check) |

- **Why Romania is lowest:** its structured asylum file covers 38.5% of applicants, its temporary-protection file counts permits and not the stock, and decisions appear once in 8 quarters. The score credits each release by the share of the population it covers. Bulgaria's and Poland's structured releases cover their full populations.
- **Paired differences** (20,000 common methodological scenarios): Poland − Romania 26.5 (90% interval 15.2 to 39.3), Poland − Bulgaria 19.1 (8.8 to 27.6), Romania − Bulgaria −7.5 (−17.6 to 5.4, positive in 16% of scenarios). Poland is above both other countries; Bulgaria is ahead of Romania, but not firmly. These differences do not include coding uncertainty.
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

- **AI-assisted coding:** two team members then coded the 50 pilot items blind (task P): 56.0% agreement, κ 0.49 (Bulgaria 77.8%, Poland 53.8%); the 22 disagreements were adjudicated at the source on 8 December 2026, and the pilot scores use the adjudicated codes.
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
- `pages/pilot.html`: scores recomputed in the browser, with the full coding table.
- `ONBOARDING_NEW_COUNTRY.md`: the step-by-step template used here.
