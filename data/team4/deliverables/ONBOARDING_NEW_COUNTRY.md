# Onboarding a new country (template)

This is the procedure used for the Bulgaria and Poland pilots (`PILOT_INTERNATIONAL.md`), on methodology v2.2. The full rules are in `4_REPLICATION.md` part B. You fill **one file**: a copy of `analysis/v2/coding_sheet_v2_blank.csv` (instructions in `analysis/v2/coding_sheet_v2_instructions.txt`; filled example: `coding_sheet_v2_RO_BG_PL_ai_assisted.csv`).

## Step 1 · Map the national channels (30–45 min)

| Slot | Romania | Bulgaria | Poland |
|---|---|---|---|
| a · statistics office | INS (TEMPO, census) | NSI (census) | GUS (census) |
| b · asylum / migration authority | IGI website | ДАБ website | UdSC on gov.pl and migracje.gov.pl |
| c · open-data portal | data.gov.ro | data.egov.bg | dane.gov.pl |

Where to look:
- the authority's “statistics”, “current information” or “reports” page;
- the portal's API, searching for the authority as publisher (`/institutions` or `organization`);
- the census annex tables, for stateless persons.

## Step 2 · Download and hash (20 min)

- Save every file that holds one of S1–S6, together with its HTTP headers (`curl -D`).
- Record the SHA-256 of each file in `manifest_dovezi.csv`.
- Never overwrite an older snapshot.

## Step 3 · Statistic rows: availability, coverage, format, licence (30–60 min)

For each of S1–S6 (S7 only where the country has IDPs), fill `status`, `published`, `coverage_share`, `structured` and `open_licence`, and put the file and a one-line reason in `evidence`. If a separate release covers the full population (a PDF report, a press release), add a `full_release` row. A statistic sent to Eurostat but not released nationally is `produced_not_published`, `published` = 0.

## Step 4 · Timeliness and regularity (15 min)

- `lag_days`: days from the end of the reference period to the latest release. Use the portal's metadata dates, the site's “first published” date, or HTTP Last-Modified, and say which one you used.
- `regularity_share`: periods with a national release ÷ periods required in the last 24 months (monthly S1, S3, S5; quarterly S2; annual S4, S6, S7).

## Step 5 · Breakdowns, metadata, findability (20 min)

- The five breakdowns on each statistic row: yes, partial, no, n/a or protected.
- Six `metadata` rows (present **and correct**) and five `findability` rows: yes, partial or no, with a note.
- Raise the do-no-harm flag in the notes if non-zero cells of 1–4 persons are published unprotected.

## Step 6 · Coherence slots (30 min)

- Six `d6_slot` rows: S1, S2, S5 × the last two complete years.
- Pull the references with `analysis/pilot/descarca_eurostat.py <ISO2>`, plus the UNHCR API for stateless persons.
- Align concepts first. For example, Eurostat first-instance decisions exclude discontinued procedures, and Eurostat counts persons, not applications.
- Status `checked` (with both totals), `not_published`, `not_comparable` or `not_checked`.

## Step 7 · Score and check (10 min)

```bash
python analysis/v2/score_coding_sheet_v2.py <your_sheet>.csv
```

- The script prints D1–D7, I1–I3, the score, the category and the bounds for unknown values.
- A second person codes the same cells blind (Human Validation Lab, task E) before the result is reported; report Cohen's κ.
- To show the country in `pilot.html`, add its block to `analysis/pilot/pilot_tari.json` and to the page's list.

**Total:** about 2.5–4 hours per country for one coder. Add more time for a language you do not read.
