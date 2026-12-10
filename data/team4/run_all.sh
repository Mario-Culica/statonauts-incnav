#!/usr/bin/env bash
# Rebuilds every number, table, figure and the app from the files in this folder.
# Usage:  bash run_all.sh            (from the project folder that contains the raw data folders
#                                     eurostat_RO/, IGI/, INS_TEMPO/, UNHCR/, DATA_USE/, data_gov_ro/, comparatie_tari/ …)
# Audit 28.11.2026: works on Linux/macOS (.venv/bin) and Windows Git Bash (.venv/Scripts); forces UTF-8
# (on Windows, Python otherwise writes cp1252 and the scripts fail on Romanian diacritics); runs nbconvert
# through `python -m` (some Windows policies block the jupyter-*.exe launchers); adds the audit steps.
# Tested on Windows 11 with Python 3.12.10 and analysis/requirements.txt (exact versions in
# analysis/requirements-lock-py312-windows.txt), and on Linux with Python 3.12 (10.12.2026). Python 3.13+ is refused (no wheels for the pins).
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8 MPLBACKEND=Agg
VENV="${VENV:-analysis/.venv}"
if [ ! -d "$VENV" ]; then
  PYBOOT="${PYBOOT:-$(command -v python3 || command -v python)}"
  # The pinned packages (e.g. scipy 1.13.1) have no ready-made builds for Python 3.13+; stop early with a clear message.
  if ! "$PYBOOT" -c 'import sys; sys.exit(0 if (3, 9) <= sys.version_info[:2] <= (3, 12) else 1)'; then
    echo "run_all.sh needs Python 3.9–3.12 for analysis/requirements.txt; found $("$PYBOOT" --version 2>&1)." >&2
    echo "Point it to an older Python, e.g.:  PYBOOT=python3.12 bash run_all.sh" >&2
    exit 1
  fi
  "$PYBOOT" -m venv "$VENV"
  if [ -x "$VENV/bin/python" ]; then VP="$VENV/bin/python"; else VP="$VENV/Scripts/python.exe"; fi
  "$VP" -m pip install -q -r analysis/requirements.txt
fi
if [ -x "$VENV/bin/python" ]; then PY="$VENV/bin/python"; else PY="$VENV/Scripts/python.exe"; fi
"$PY" -m ipykernel install --user --name incnav-venv --display-name "IncNav venv" >/dev/null 2>&1 || true
# Data-only mode: if the institutions' PDFs (group 3 in DATE_BRUTE.md, fetched by descarca_surse.sh) are missing,
# the three steps that read only those PDFs are skipped and their saved outputs in the repository are kept;
# pipeline.py and statistica.py reuse the saved counts for the four Data Use PDFs. Every score is still recomputed.
MISSING_PDFS=$("$PY" - <<'PY'
import csv, os
rows = csv.DictReader(open("DATE_BRUTE_manifest.csv", encoding="utf-8"))
print(sum(1 for r in rows if r["in_repo"] == "no" and r["path"].endswith(".pdf") and r["public_url"] and not os.path.exists(r["path"])))
PY
)
if [ "$MISSING_PDFS" -gt 0 ]; then
  DATA_ONLY=1
  echo "Data-only mode: $MISSING_PDFS institution PDFs are missing (run 'bash descarca_surse.sh' to get them)."
  echo "Skipped, saved outputs kept: _evidenta/build_inventar.py, analysis/nlp.py, analysis/accesibilitate.py."
else
  DATA_ONLY=0
fi
skip_if_data_only() { if [ "$DATA_ONLY" = 1 ]; then echo "  skipped (data-only mode): $1"; else $PY "$1"; fi; }
skip_if_data_only _evidenta/build_inventar.py   # 1. evidence inventory (one row per source)
$PY analysis/pipeline.py             # 2. indicators D1–D7, coherence checks, Monte Carlo (D3 capped at D1, ODIN)
$PY analysis/statistica.py           # 3. hypothesis tests H1–H7, figures
$PY analysis/eda.py                  # 3b. exploratory analysis E1–E10 + tests
$PY analysis/ml.py                   # 3c. change points, anomalies, country clustering
skip_if_data_only analysis/nlp.py    # 3d. corpus NLP: claim extraction, coherence audit, citations, topics (names redacted automatically)
$PY analysis/comparatie_tari.py      # 3e. scalability test: 31 countries (data.europa.eu + Eurostat)
skip_if_data_only analysis/accesibilitate.py # 3f. PDF accessibility audit + portal findability test (queries data.gov.ro live: a refresh, not the snapshot)
$PY analysis/validitate.py           # 3g. validity check vs World Bank SPI (31 countries)
$PY analysis/validare_kappa.py       # 3h. inter-coder agreement (Cohen kappa) for the NLP and Data Use samples
$PY analysis/audit_v2.py             # 3i. audit 28.11.2026: corrected/extended analyses A1–A10 → analysis/audit/audit_v2_rezultate.json
$PY analysis/build_app.py            # 4. interactive app (analysis/app/index.html)
$PY analysis/build_notebook.py       # 5. main analysis notebook (executed)
$PY -m nbconvert --to html notebooks/IncNav_Dissemination_Romania.ipynb --output IncNav_Dissemination_Romania.html >/dev/null 2>&1
echo "Done. Results: analysis/out/, analysis/statistica/, analysis/eda/, analysis/ml/, analysis/nlp/, analysis/tari/, analysis/accesibilitate/, analysis/validitate/, analysis/audit/, analysis/app/index.html, notebooks/"
echo "Website pages: python ../../scripts/build_analysis.py (from the repository root) regenerates analiza.html; bash ../../scripts/run_audit.sh runs the browser audit (needs the local server)."
