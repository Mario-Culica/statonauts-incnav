#!/usr/bin/env bash
# Rulează auditul din audit.html într-un browser fără interfață și salvează rezultatele.
# Cerințe: serverul local pornit pe portul 8769 (de exemplu `python -m http.server 8769` sau configurația din .claude/launch.json)
# și Microsoft Edge sau Chrome. Nu are nevoie de Python sau Node.
set -euo pipefail
cd "$(dirname "$0")/.."
PORT="${PORT:-8769}"
BROWSER="${BROWSER:-}"
if [ -z "$BROWSER" ]; then
  for b in "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" "/c/Program Files/Microsoft/Edge/Application/msedge.exe" "$(command -v chromium || true)" "$(command -v google-chrome || true)"; do
    if [ -n "$b" ] && [ -x "$b" ]; then BROWSER="$b"; break; fi
  done
fi
[ -n "$BROWSER" ] || { echo "Nu găsesc Edge sau Chrome"; exit 1; }
OUT=data/team4/analysis/audit
PROFILE="$(mktemp -d)"
"$BROWSER" --headless=new --disable-gpu --virtual-time-budget=60000 --user-data-dir="$PROFILE" --dump-dom "http://localhost:$PORT/audit.html" > "$OUT/audit_dom.html" 2>/dev/null
perl -0ne 'if(/<pre id="json">(.*?)<\/pre>/s){$j=$1;$j=~s/&quot;/"/g;$j=~s/&lt;/</g;$j=~s/&gt;/>/g;$j=~s/&#39;/\x27/g;$j=~s/&amp;/&/g;print $j}' "$OUT/audit_dom.html" > "$OUT/audit_results.json"
rm -f "$OUT/audit_dom.html"
grep -A2 '"teste"' "$OUT/audit_results.json" | tr -d ' \n'; echo
[ -s "$OUT/audit_results.json" ] && echo "scris: $OUT/audit_results.json ($(wc -c < "$OUT/audit_results.json") octeți)"
