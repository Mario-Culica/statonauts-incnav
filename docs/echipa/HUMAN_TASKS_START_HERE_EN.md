# Human tasks: start here

*English translation of `docs/echipa/HUMAN_TASKS_START_HERE.md`. The annotation app's labels are in Romanian; the Romanian label is given in brackets where you need to click it.*

This file is for you and for a colleague who will annotate. You do not need to know programming. Everything that can be automated is already prepared: the samples, passages, pages, links, order, saving and computing the results. You only make the decision.

## Order by impact (updated for methodology v2.2, 01.12.2026)

Do them in this order. The first two have the largest effect on the score (the “methodological robustness” criterion, 35%), because coding reliability is not yet established.

| # | What | Who | Time | How, exactly |
|---|---|---|---|---|
| 1 | **V · Romania's v2.2 codes** (36 items, including the 6 new population-coverage items) | you (A) and a colleague (B), separately | ≈ 35 min each | `bash run_annotation.sh` → choose A or B → “essential” workload → task V. For each item, open the archived file or the link, read the passage indicated and choose the option; choose “unknown” if you cannot decide. Key N takes you to the next unanswered item. At the end: lock the task. |
| 2 | **E · D1–D7 coding** (42) | A and B, separately | ≈ 55 min each | same app, task E; the reason is mandatory |
| 3 | **P · Bulgaria and Poland pilot** (50) | A and B | ≈ 65 min each | task P; use the browser's automatic translation |
| 4 | **Adjudication** | A and B, together | 15–30 min | `validare/adjudecare.html`, then `python data/team4/analysis/validare/calculeaza_validare.py A B`. The v2.2 score is recomputed automatically on each coder's codes, with the same engine as the published score. |
| 5 | **A · statistical claims** (60) and **R · recall** (30 pages) | A and B | ≈ 25 + 60 min each | tasks A and R |
| 6 | **Relevance of portal search results** (D7, diagnostic) | anyone | 15 min | open `data/team4/analysis/v2/cautare_portaluri.json`; for each statistic, look at the top 3 titles and note whether the automatic relevance rule judged them correctly. |
| 7 | **Licence of INS TEMPO (POP105B) and the GUS census tables** | anyone | 10 min | search the INS TEMPO pages and the GUS pages for a licence or “licencja” / “terms of use”; send me the link and the text. |
| 8 | **Timeliness of S4 and S5 for Poland** | anyone | 15 min | on gov.pl/udsc and dane.gov.pl, note the date of the latest release of the stock of valid documents and of temporary protection. |
| 9 | **UNHCR microdata list for Romania** (check, outside the score) | anyone | 10 min | open https://microdata.unhcr.org/index.php/catalog/EURO/?page=1&country%5B%5D=179&ps=15&repo=EURO (2 pages). Check that there are 16 datasets, all marked “Licensed data files”, none produced by a Romanian public body. Note any new or different dataset and send me the list. You do not need to request the microdata. |
| 10 | **Pitch rehearsal** with the v2.2 figures (47.2 → 84.6 → 92.9 → 100) and one sentence on the coverage correction | the whole team | 1 hour | `deck/pitch-10min/CUM_SA_VORBESTI.md`; time it: the planned timing leaves no slack. |
| 11 | Make the repository public, then put the link in the README | you | 5 min | at the end |
| 12 | Final English translation of all deliverables | me, when you tell me | — | at the end |

None of this can be done by AI for you: AI coding is not human validation, and we never present it as such.

## Why it matters (in short)

The jury grid asks whether the method is robust and whether two people would get the same results. We now have a single human coding, and the second pass was AI-assisted. **Two independent human codings are the largest improvement left on the “methodological robustness” criterion (35 points).** Without them, we report openly that reliability is not established.

## How to start (2 minutes)

1. Open a terminal in the repository folder and run:
   ```bash
   bash run_annotation.sh
   ```
   `http://localhost:8770/validare/` opens on its own. If it does not, go to that address yourself.
   *Without a terminal:* open `validare/index.html` in the browser. Saving then happens only in the browser, so export from time to time (the “Export the annotations (JSON)” button).
2. Choose **Annotator A** (you) or **Annotator B** (the colleague). Each works on their own computer or browser profile.
3. Choose the workload: **essential** (selected by default). It contains the three critical validations.
4. Order: **E · D1–D7 coding**, then **P · Bulgaria–Poland pilot check**, then **A · Statistical claims**.

Answers are saved after each item in `validare/adnotari/A.json` (or `B.json`), with copies in `validare/adnotari/istoric/`. You can close at any time and come back: the app continues where you stopped.

## How many items and how long

| Workload | What it contains | Estimated time per annotator |
|---|---|---|
| minimum | E: all 42 D1–D7 items · A: 30 passages | 60–70 min |
| **essential** | E: 42 · **V: 36** (Romania's v2.2 codes) · **P: 50** (Bulgaria 25, Poland 25) · A: 60 passages | ≈ 2 h 50 |
| recommended | essential + **V: all 108** (also Bulgaria and Poland) · **R: 30 whole pages** · B: 30 · D: 20 · C: 8 · G: 6 · F: 6 | ≈ 4 h 20, over several sessions |
| extended | all items, including the challenge set | ≈ 4 hours |

**The samples are new and locked** (seed 20261128 for A–G, 20261129 for P). They do not contain the 40 NLP figures validated earlier, nor the 50 sentences used to correct the Data Use rule. Task E is not a sample: it covers all 42 codes from which D1, D2, D4, D5 and D7 are computed.

The times are **estimates** (20 seconds per A passage, 75 per E cell). After the first 5 items, the app measures your real time; you see it in the report.

## What each question means

- **V · per-statistic v2 codes:** the headline score (methodology v2.2) is computed from them. For each published statistic you check five things, only from what you find at the source:
  - **coverage:** does the data file cover the whole population of the statistic, only part of it (for example only Ukrainians) or another concept (for example permits issued instead of a stock)?
  - **licence:** “Copyright” means no;
  - **the 5 breakdowns:** in any format;
  - **lag:** of the latest release (the threshold depends on periodicity: 30, 45 or 90 days);
  - **regularity:** how many required periods in Nov 2024–Oct 2026 have a release.

  The AI-assigned code appears only after you lock the task.
- **P · pilot check:** the same rules as E, for Bulgaria and Poland. Open the archived official file (or the channel) and decide the code. The sources are in Bulgarian and Polish: use the browser's automatic translation. The AI-assigned code appears only after you lock the task.
- **E · D1–D7 coding:** open the channel (the “open channel” button or the archived evidence file) and decide what you find there, not what you think should be there. 0 = not published; 1 = PDF or text only; 2 = structured table, but partial; 3 = structured and complete. For elements: yes / partial / no. Choose “unknown” if you cannot check and “temporarily inaccessible” if the page does not open now. **The reason is mandatory.** You do not see the team's coding until you finish.
- **A · statistical claims:** is it an observed figure about people (asylum, refugees, temporary protection, stateless persons, migrants)? A law, a sum of money, a target, a date or a page number are not statistical claims. If it is one, clicking the number puts it in the “value” field.
- **B · source attribution:** does the sentence say where the figure comes from? “Responsabil: IGI” is a role, not a source.
- **R · recall on whole pages:** read the whole page and add one row for each statistical claim (the same rules as A). If there is none, tick “none”. The pages were chosen without looking at what the program extracted; this is how we learn what it misses.
- **C · value extraction:** you write the value, year, population and concept yourself; you do not see what the program extracted.
- **D · comparability:** first check whether the two figures measure the same thing (population, period, stock or flow, and so on), and only then give the verdict.
- **G · confidentiality:** the tables are **synthetic**. Tick small, suppressed or rounded cells. Nobody identifies people.
- **F · findability:** time how long it takes you to find an official figure. It is a small pilot: it does not represent all users.

Keys: `1`–`7` choose the answer · `Enter` submit · `S` skip · `U` unsure · `Alt` + arrows navigate.
**A submitted answer is locked.** If you made a mistake, write it in the notes; adjudication resolves it at the end. The first items marked “PRACTICE” do not count.

## How the colleague annotates independently

**What the colleague needs:** the repository (`git pull`), the raw-data archive from the Release (for task E) and the pilot evidence archive `statonauts_pilot_BG_PL_dovezi_2026-11-28.zip` (for task P), unzipped into one folder. Start the server with `INCNAV_RAW=<that folder> python validare/server.py`. Without the archives, the “open channel” links still work and go to the official websites.

- The colleague chooses **Annotator B** and does the same workload. Do not look at each other's answers or consult each other until you have both finished.
- If you work on different computers, each of you exports the file (“Export annotations”) and puts it in `validare/adnotari/` (or uploads it to the repository).

## After you have both finished

1. **Adjudication:** `http://localhost:8770/validare/adjudecare.html`. You see only the disagreements. Choose the decision and write the reason. The original A and B answers stay unchanged.
2. **Results**, generated automatically:
   ```bash
   python data/team4/analysis/validare/calculeaza_validare.py A B
   ```
   This writes `validare/rezultate/RAPORT_VALIDARE.md` and `raport_validare.json`: raw agreement, Cohen's kappa (weighted for ordinal codes), Krippendorff's alpha, Gwet's AC1, bootstrap confidence intervals by document, the D1–D7 score recomputed from each coder's codes, and the comparison with the model (only after locking).
3. Tell me you have finished: I will integrate the results into the reports, the card and the deck. If agreement is low, we do not hide it. We analyse why (ambiguous guide, unclear categories), and we test any revised rule on a new sample.

## The four kinds of remaining work

| Kind | What it includes | Who |
|---|---|---|
| **Automatic** | the robustness variants (per-statistic D3, D2 split, D6 with coverage and a common benchmark, institution-neutral D7, aggregation rules, the D4 matrix), fixing inconsistencies, the bonus formulas, the compliance matrix, the audit, the PDF | me, without waiting for anything |
| **Your annotation** | E, P, A (essential workload), then B, C, D, G, F | you, annotator A |
| **The second person** | the same tasks, blind, then adjudication together | a colleague, annotator B |
| **External evidence** | confirmation from IGI and INS, expert review, jury access to the repository (you make it public at the end) | the team, the mentor |

No validation result is written into any report until both `A.json` and `B.json` exist. Until then, reliability stays reported as “not established”.

## Human-task board

| Task | Who | Priority | Effort | Status |
|---|---|---|---|---|
| D1–D7 coding (E), annotator A | you | **P0** | ≈ 55 min | to do |
| v2.2 codes (V), annotator A | you | **P0** | ≈ 35 min (Romania), ≈ 90 min (all) | to do |
| v2.2 codes (V), annotator B | a colleague | **P0** | the same | to do |
| Licence of the INS and GUS census tables | anyone | P1 | 10 min | to do |
| Pilot check (P), annotator A | you | **P0** | ≈ 65 min | to do |
| NLP validation (A, 60 passages), annotator A | you | **P0** | ≈ 25 min | to do |
| D1–D7 coding (E), annotator B | a colleague | **P0** | ≈ 55 min | to do |
| Pilot check (P), annotator B | a colleague | P0 | ≈ 65 min | to do |
| NLP validation (A, 60 passages), annotator B | a colleague | P0 | ≈ 25 min | to do |
| NLP recall (R, 30 pages) | you and the colleague | P1 | ≈ 60 min each | to do |
| Tasks B, C, D, G, F (recommended workload) | you and the colleague | P1 | ≈ 65 min each | to do |
| Adjudication of disagreements | both, together | P1 | 15–30 min | after annotation |
| Pitch rehearsal (v2.2: 47.2 → 84.6 → 92.9 → 100) | the whole team | P1 | 1 hour | to do |
| Institutional clarifications (IGI: scope of the CA sheet, “cumulative” vs stock; INS: stateless persons sent to Eurostat) | the team, by e-mail | P2 | 30 min to write | to send (no reply expected before submission) |
| Expert review (EGRISS/UNHCR, confidentiality) | the mentor or an expert | P2 | — | to request |
| Everything else (sampling, extraction, computations, reports) | — | — | 0 min | **automatic, done** |

Prepared materials, if you want to see them: `validare/date/cadru_esantionare.json` contains the seed, the sampling frame, the strata, the inclusion probabilities and the split by document, for the training, guide, calibration, locked final-evaluation and challenge sets.
