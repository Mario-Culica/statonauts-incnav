# Romania two years earlier (back-test)

Romania scored for 24 Nov 2024 (window Nov 2022 – Oct 2024) with the unchanged codebook v2.2 and scorer, and compared with
the adjudicated score of 24 Nov 2026. Analysis and interpretation: `deliverables/3_FULL_ANALYSIS_EN.md` §9.6.

Run from `data/team4/analysis/v2`:

    python trecut/build_past_sheet.py          # past coding sheets (3 variants) + comparatie_2024_2026.json
    python trecut/incertitudine_schimbare.py   # 20,000 paired scenarios -> incertitudine_schimbare.json

| File | What it is |
|---|---|
| `weekly_calendar.py` | release calendar of IGI's PT/CA files rebuilt from the data.gov.ro catalogue; a month counts when complete |
| `build_past_sheet.py` | every changed code, with its evidence; variants `main`, `like_for_like`, `s5_2022_checked` |
| `coding_sheet_v2_RO_2024-11_*.csv` | the past coding sheets, same columns as the adjudicated sheet |
| `comparatie_2024_2026.json` | scores, components, bounds and changes |
| `incertitudine_schimbare.*` | paired Monte Carlo of the change |
| `ckan_igi_2026-12-09.json`, `wp_*.json`, `eurostat_*.json` | raw API answers (portal catalogue, IGI website posts and media, Eurostat) |
| `SURSE_trecut.csv` | the IGI analyses and press releases used, with URL, posting date and SHA-256; the files themselves are in the private snapshot |

The past codes are AI-assisted and have not yet been checked by a person. Items with no dated evidence keep today's code.
