#!/usr/bin/env bash
# Starts the IncNav Human Validation Lab locally: http://localhost:8770/validare/
# Annotations are saved automatically in validare/adnotari/ (and in the browser, as a backup).
cd "$(dirname "$0")"
PY="$(command -v python3 || command -v python || true)"
[ -n "$PY" ] || { echo "Nu găsesc Python. Instalează Python 3 sau deschide validare/index.html direct (salvarea se face atunci doar în browser + export)."; exit 1; }
URL="http://localhost:${PORT:-8770}/validare/"
( sleep 1; (command -v start >/dev/null && start "$URL") || (command -v xdg-open >/dev/null && xdg-open "$URL") || (command -v open >/dev/null && open "$URL") || true ) >/dev/null 2>&1 &
exec "$PY" validare/server.py
