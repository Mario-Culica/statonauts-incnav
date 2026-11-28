# Onboarding a new country (template)

This is the procedure used for the Bulgaria and Poland pilots (`PILOT_INTERNATIONAL.md`). Copy the Bulgaria or Poland block in `analysis/pilot/pilot_tari.json` and fill it in step by step.

## Step 1 · Map the national channels (30–45 min)

Fill three channel slots, `ch`, in this order:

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

## Step 3 · Code S1–S6 × 3 channels (30–60 min)

| Code | Meaning |
|---|---|
| 0 | not published in the reference window |
| 1 | PDF or web text only |
| 2 | structured but partial: a subpopulation, a single census, or a top list only |
| 3 | structured and complete |

Write the reason for every cell. If a stock is not published but a flow is, code the stock 0 and report the flow as a sensitivity variant.

## Step 4 · Timeliness and regularity (15 min)

- `lag`: median days from the end of the reference month to publication. Use the portal's metadata dates, the site's “first published” date, or HTTP Last-Modified, and say which one you used.
- `exp` / `pub`: periods expected and periods found in the last 24 months.

## Step 5 · D4, D5, D7 elements (20 min)

- Code each element yes, partial or no, and add a note.
- Set the do-no-harm flag if non-zero cells under 5 are published unprotected.

## Step 6 · Coherence checks (30 min)

- Pull the references with `analysis/pilot/descarca_eurostat.py <ISO2>`, plus the UNHCR API for stateless persons.
- Align concepts first. For example, Eurostat first-instance decisions exclude discontinued procedures, and Eurostat counts persons, not applications.
- Type each check “aligned” (scored by % difference), “undocumented” (0.25) or “different” (0).

## Step 7 · Score and check (10 min)

- Open `pilot.html`. The new country appears once its block is in `pilot_tari.json` (add it to the page's list).
- A second person codes the same cells blind (Human Validation Lab, task E) before the result is reported.

**Total:** about 2.5–4 hours per country for one coder. Add more time for a language you do not read.
