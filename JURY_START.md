# For the jury: start here

Statonauts (Team 4) · UNHCR Datathon 2026 “Counted in” · IncNav dimension: **Data Dissemination** · pilot: Romania.

**Result:** Romania **47.2 / 100, “low”** (90% interval 31.3–67.6; with the three questions weighted about equally, 40.6–54.7). Same method: Bulgaria 55.0, Poland 74.1. Every figure comes from [`rezultate_v2.json`](data/team4/analysis/v2/rezultate_v2.json).

## The five deliverables

| # | Deliverable | Read | Source |
|---|---|---|---|
| 1 | Dimension card (1 page) | [PDF](data/team4/deliverables/1_DIMENSION_CARD.pdf) | [Markdown](data/team4/deliverables/1_DIMENSION_CARD.md) |
| 2 | Methodological rationale (1 page) | [PDF](data/team4/deliverables/2_METHODOLOGICAL_RATIONALE.pdf) | [Markdown](data/team4/deliverables/2_METHODOLOGICAL_RATIONALE.md) |
| 3 | Results from the Romania pilot (3 pages) | [PDF](data/team4/deliverables/3_PILOT_RESULTS.pdf) | [Markdown](data/team4/deliverables/3_PILOT_RESULTS.md) |
| 4 | Replication documentation | [PDF](data/team4/deliverables/4_REPLICATION.pdf) | [Markdown](data/team4/deliverables/4_REPLICATION.md) |
| 5 | Pitch | [one file, opens with a double-click](submission/Statonauts_Pitch_interactive.html) (download it, then open it in a browser; animations and video included) · [`deck/pitch-10min/`](deck/pitch-10min/index.html) through the local server below | [script](deck/pitch-10min/SPEECH_EN.md) |

Bonus (other dimensions): [`5_BONUS_EXTENSION.md`](data/team4/deliverables/5_BONUS_EXTENSION.md).

Bibliography (every source cited in the documents): [PDF](data/team4/deliverables/6_BIBLIOGRAPHY.pdf) · [Markdown](data/team4/deliverables/6_BIBLIOGRAPHY.md) · [Romanian](data/team4/deliverables/ro/6_BIBLIOGRAFIE.md).

The full pilot analysis (24 pages) is a supporting document: [PDF](data/team4/deliverables/3_FULL_ANALYSIS_EN.pdf) · [Markdown](data/team4/deliverables/3_FULL_ANALYSIS_EN.md). The same files, named Statonauts_DeliverableName as the organisers asked, are in [`submission/`](submission/README.md).

## Check it in two minutes

- **Reproduce the score:** `cd data/team4 && python analysis/v2/metodologie_v2.py` (needs numpy) rewrites `rezultate_v2.json` identically. The coding sheet alone gives the same score: `python data/team4/analysis/v2/score_coding_sheet_v2.py data/team4/analysis/v2/coding_sheet_v2_RO_BG_PL_human_adjudicated.csv`.
- **Get the raw data (63.7 MB, 207 open-data files):** from `data/team4/`, run `curl -LO https://github.com/razvanalecse/statonauts-incnav/releases/download/date-brute-2026-11-24/statonauts_date_brute_2026-11-24.zip` and then `unzip -o statonauts_date_brute_2026-11-24.zip -x DATE_BRUTE_manifest.csv`; `bash descarca_surse.sh` then downloads the institutions' PDFs and pages from the URLs in the manifest. See [`DATE_BRUTE.md`](data/team4/DATE_BRUTE.md).
- **Open the app:** `python -m http.server 8765 --bind 127.0.0.1` at the repository root, then http://127.0.0.1:8765/.
- **Automated checks at every push:** [`.github/workflows/checks.yml`](.github/workflows/checks.yml) (scores reproduced, adjudication reproduced from the decisions file, no superseded figure presented as current, pitch data generated from the results, every app page loads without errors).

## Where the hard questions are answered

| Question | Where |
|---|---|
| How each official sub-criterion is met, and what is still open | [`FINAL_SCORING_MATRIX.md`](data/team4/deliverables/FINAL_SCORING_MATRIX.md) |
| Prepared answers to 57 jury questions | [`JURY_DEFENCE.md`](data/team4/deliverables/JURY_DEFENCE.md) |
| Coding rules, scales and the worked Romania example | [`CODEBOOK.md`](data/team4/deliverables/CODEBOOK.md) |
| Uncertainty: weights, unknown codes, the coder, the bands 25/50/75 | [`METHODOLOGY_AUDIT_V2.md`](data/team4/deliverables/METHODOLOGY_AUDIT_V2.md) §5, §9.1, §9.2 |
| Who checked the coding by hand, and what is still open | [`OUTSTANDING_VALIDATION.md`](data/team4/deliverables/OUTSTANDING_VALIDATION.md) (two blind coders; the 82 disagreements adjudicated by two professors from the University of Bucharest, Marian Necula and Viorel Mihăilă) |
| Outside the EU | [`4_REPLICATION.md`](data/team4/deliverables/4_REPLICATION.md), “Outside the EU” |

**Not in the score, labelled as such:** the channel diagnostic (49 national vs 66 international), the IncNav-X prototype, the exploratory analyses (EDA, clustering, NLP) and the 3D map. They support the findings; the score does not depend on them. Earlier versions are kept under `_legacy/` for the record only.
