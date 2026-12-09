# Findability test

Can a person find the 2025 asylum figures, starting from the national asylum authority's website? Results and discussion: `data/team4/deliverables/3_FULL_ANALYSIS_EN.md` §9.7. Protocol for the part with people: `PROTOCOL_FINDABILITY_TEST_EN.md`.

    python validare/gasire/crawl_gasire.py        # crawl RO, BG, PL (about 1 hour, mostly Poland)
    python validare/gasire/analiza_gasire.py      # read the files, combine with people and D7 -> rezultate/gasire.json

| File | What it is |
|---|---|
| `crawl_gasire.py` | breadth-first crawl from each home page: every page within 2 clicks, every 2025-26 file they link to |
| `analiza_gasire.py` | reads the files, flags candidate hits, scores people's answers, D7 sensitivity, verified summary |
| `rezultate/crawl_<country>.json` | every page visited, with depth and status; candidate files with their click path |
| `rezultate/figura_<country>.json` | every file read, with candidate hits and their context |
| `rezultate/verificari_manuale.json` | the verdict on every candidate hit after reading it in context (true, false, computed) |
| `rezultate/gasire.json` | everything combined; `verified_summary` is the result |
| `../utilizatori.html?set=tari`, `../date/sarcini_gasire_tari.json` | the same tasks for people (no participants yet) |

Automatic hits include false ones: residence permits, visas, a chart axis. Only `verified_summary` and `verificari_manuale.json` should be quoted. The crawl was run on 9 December 2026.
