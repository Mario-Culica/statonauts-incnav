# Building the complete project book

`build_book.py` builds `Statonauts_IncNav_Data_Dissemination_complete_project_EN.pdf`, the single PDF with the whole project, from the current repository.

## Run it

```bash
pip install pymupdf playwright pillow
python -m playwright install chromium
python scripts/book/build_book.py
```

It takes about 5–10 minutes. It starts `validare/server.py` on port 8770 if it is not already running, renders every document through `data/team4/deliverables/print.html` and assembles the book. The book holds the finished documents only: the pitch, the changelog and the team's working guides are left out (the pitch is exported slide by slide only if a part lists `PITCH`). The result goes to `build/book/` and is copied to `data/team4/deliverables/`.

Faster runs:

- `--skip-pitch` reuses the pitch exported last time (`build/book/Statonauts_pitch_EN.pdf`);
- `--only-assemble` reuses the rendered documents and the pitch, and only rebuilds the cover, the dividers, the contents and the book.

## Edit it

- **Text:** edit the Markdown documents (for example `data/team4/deliverables/3_FULL_ANALYSIS_EN.md`) and run the script again.
- **Which documents, in which order, with which titles:** the `PARTS` list at the top of `build_book.py`. An entry is a Markdown path, a PDF path in the repository, `CHARTS` (the H1–H7 charts from `data/team4/analysis/statistica/`) or `PITCH`.
- **Cover figures:** read from `data/team4/analysis/v2/rezultate_v2.json`; they follow the results automatically.
- **Print style:** `data/team4/deliverables/print.html`.
- The dimension card and the methodological rationale are kept to one page: the script lowers the font size step by step (9 pt down to 7.3 pt) until each fits.

Check after a build: the script prints the page count and whether the contents page matches the PDF bookmarks.
