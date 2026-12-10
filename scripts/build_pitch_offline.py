"""Build a single-file, offline copy of the 10-minute pitch.

    python scripts/build_pitch_offline.py

Writes submission/Statonauts_Pitch_interactive.html: one HTML file with every script, stylesheet,
image and the demo video inside it, so it opens with a double-click (file://) on any laptop, with the
animations, and can be sent as an attachment. No local server is needed.

What still needs the internet: the two web fonts (Archivo, Public Sans; without them the browser uses
its own sans-serif) and the "live app" windows (key D), which open the published site on GitHub Pages.
"""
import base64
import mimetypes
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DECK = os.path.join(ROOT, "deck", "pitch-10min")
OUT = os.path.join(ROOT, "submission", "Statonauts_Pitch_interactive.html")
SITE = "https://razvanalecse.github.io/statonauts-incnav/"


def path(rel):
    return os.path.normpath(os.path.join(DECK, rel.split("?")[0]))


def text(rel):
    with open(path(rel), encoding="utf-8") as fh:
        return fh.read()


def data_uri(rel):
    p = path(rel)
    mime = mimetypes.guess_type(p)[0] or "application/octet-stream"
    if p.endswith(".svg"):
        mime = "image/svg+xml"
    with open(p, "rb") as fh:
        return f"data:{mime};base64,{base64.b64encode(fh.read()).decode('ascii')}"


def safe_script(js):
    # an inline script must not contain a closing script tag
    return js.replace("</script", "<\\/script")


html = text("index.html")

# images and video (first, so that text inside the inlined scripts is left alone)
html = re.sub(r'(<(?:img|video|source)\b[^>]*?\bsrc=")([^"]+)(")',
              lambda m: m.group(0) if m.group(2).startswith(("http", "data:")) else m.group(1) + data_uri(m.group(2)) + m.group(3), html)

# stylesheets
html = re.sub(r'<link rel="stylesheet" href="([^"]+)"\s*/?>',
              lambda m: m.group(0) if m.group(1).startswith("http") else f"<style>\n{text(m.group(1))}\n</style>", html)

# three.js as a data: module, so the import map works from file://
three = data_uri("../../vendor/three-0.160.0.module.js").replace("application/javascript", "text/javascript")
three = three.replace("data:text/plain", "data:text/javascript")
html = re.sub(r'<script type="importmap">.*?</script>',
              '<script type="importmap">{"imports":{"three":"' + three + '"}}</script>', html, flags=re.S)

# module script (field.js) inline: inline modules run from file://, external ones do not
html = re.sub(r'<script type="module" src="([^"]+)"></script>',
              lambda m: f'<script type="module">\n{safe_script(text(m.group(1)))}\n</script>', html)

# classic scripts inline
html = re.sub(r'<script src="([^"]+)"></script>',
              lambda m: m.group(0) if m.group(1).startswith("http") else f"<script>\n{safe_script(text(m.group(1)))}\n</script>", html)

# the live-app windows open the published site
html = html.replace("'../../pages/", f"'{SITE}pages/").replace("url.replace('../../', '')", f"url.replace('{SITE}', '')")

body = re.sub(r"<script\b.*?</script>", "", html, flags=re.S)
left = [r for r in re.findall(r'(?:src|href)="([^"]+)"', body) if not r.startswith(("http", "data:", "#", "mailto:"))]
assert not left, f"still relative: {left}"

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(html)
print(f"written {os.path.relpath(OUT, ROOT)}: {os.path.getsize(OUT) / 1e6:.1f} MB")
