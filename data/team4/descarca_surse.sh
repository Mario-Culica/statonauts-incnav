#!/usr/bin/env bash
# Downloads the public documents in DATE_BRUTE_manifest.csv (group 3: institutions' PDF and HTML files)
# and checks each file's SHA-256 against the manifest.
# Rulare, din data/team4/:  bash descarca_surse.sh
# Existing files are not overwritten. The result is written to descarcare_raport.csv.
set -uo pipefail
cd "$(dirname "$0")"
command -v curl >/dev/null || { echo "Lipsește curl."; exit 1; }
if command -v sha256sum >/dev/null; then SHA="sha256sum"; else SHA="shasum -a 256"; fi
echo "path,status,detail" > descarcare_raport.csv
# columns: path,bytes,sha256,in_repo,evidence_id,public_url,note (quoted CSV)
tail -n +2 DATE_BRUTE_manifest.csv | while IFS= read -r line; do
  path=$(printf '%s' "$line" | awk -F'","' '{gsub(/^"/,"",$1); print $1}')
  sha=$(printf '%s' "$line" | awk -F'","' '{print $3}')
  inrepo=$(printf '%s' "$line" | awk -F'","' '{print $4}')
  url=$(printf '%s' "$line" | awk -F'","' '{gsub(/"$/,"",$6); print $6}')
  note=$(printf '%s' "$line" | awk -F'","' '{gsub(/"$/,"",$7); print $7}')
  case "$path" in *.pdf|*.html|*.htm|*.docx) ;; *) continue ;; esac
  [ "$inrepo" = "no" ] || continue
  if [ -z "$url" ] && [ -n "$note" ]; then
    case "$note" in *"not a source"*) st=nu_e_sursa ;; *) st=fara_url ;; esac
    echo "\"$path\",$st,\"$note\"" >> descarcare_raport.csv; continue
  fi
  if [ -z "$url" ]; then echo "\"$path\",fara_url," >> descarcare_raport.csv; continue; fi
  if [ -e "$path" ]; then echo "\"$path\",exista," >> descarcare_raport.csv; continue; fi
  mkdir -p "$(dirname "$path")"
  if curl -fsSL --max-time 120 -A "statonauts-replication/1.0" -o "$path" "$url"; then
    got=$($SHA "$path" | cut -d' ' -f1)
    if [ "$got" = "$sha" ]; then echo "\"$path\",identic," >> descarcare_raport.csv
    else echo "\"$path\",diferit,pagina s-a schimbat de la 24.11.2026" >> descarcare_raport.csv; fi
  else
    rm -f "$path"; echo "\"$path\",esuat,$url" >> descarcare_raport.csv
  fi
done
echo "Gata. Vezi descarcare_raport.csv:"
cut -d, -f2 descarcare_raport.csv | tail -n +2 | sort | uniq -c
