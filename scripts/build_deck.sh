#!/usr/bin/env bash
# Generează deck/ro/index.html și deck/en/index.html din slide-urile din deck/*/project.
set -e
cd "$(dirname "$0")/.."
for L in ro en; do D=deck/$L; P=$D/project
T=$(grep -o '"title":"[^"]*"' $P/deck.json | cut -d'"' -f4)
ORDER=$(grep -o '"order":\[[^]]*\]' $P/deck.json | sed 's/"order":\[//; s/\]//; s/"//g; s/,/ /g')
F=$(grep -o '"href":"[^"]*"' $P/deck.json | head -1 | cut -d'"' -f4)
{ printf '<!doctype html>\n<html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n<title>%s</title>\n<link rel="stylesheet" href="%s">\n<style>\n' "$L" "$T" "$F"
cat $P/deck.css
cat <<'CSS'
html,body{margin:0;background:#1b2b30}
.stage{display:flex;flex-direction:column;align-items:center;gap:24px;padding:24px 0}
.frame{width:min(96vw,1920px);aspect-ratio:16/9;position:relative;overflow:hidden;box-shadow:0 2px 12px rgba(0,0,0,.35)}
.frame>section{position:absolute;top:0;left:0;width:1920px;height:1080px;transform-origin:0 0}
.frame aside{display:none}
body.notes .frame aside{display:block;position:absolute;left:0;right:0;bottom:0;background:#fff;color:#10242A;font-size:22px;padding:12px 24px;border-top:3px solid #0C6A66}
.bar{position:sticky;top:0;z-index:5;width:100%;background:#10242A;color:#F2F5F6;font:14px 'Public Sans',Arial,sans-serif;padding:8px 16px;box-sizing:border-box;display:flex;justify-content:space-between}
.bar button{font:inherit;background:#0C6A66;color:#fff;border:0;padding:4px 10px;border-radius:4px;cursor:pointer}
</style></head><body>
CSS
printf '<div class="bar"><span>%s</span><button onclick="document.body.classList.toggle(%s)">Note vorbitor / Speaker notes</button></div>\n<div class="stage">\n' "$T" "'notes'"
for s in $ORDER; do echo '<div class="frame">'; cat $P/slides/$s.html; echo '</div>'; done
cat <<'JS'
</div>
<script>
function fit(){document.querySelectorAll('.frame').forEach(f=>{const sec=f.querySelector(':scope>section');if(sec)sec.style.transform='scale('+(f.clientWidth/1920)+')';});}
addEventListener('resize',fit);addEventListener('load',fit);fit();
</script>
</body></html>
JS
} > $D/index.html; echo "$D/index.html: $(echo $ORDER | wc -w) slide-uri"; done
