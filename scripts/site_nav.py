"""The site's main menu, in one place: Home · Results · Tools · Evidence · Method · For refugees (UA).
Groups are <details> menus, so they work without JavaScript; palette.js closes them on an outside click or Escape.
Run from the repository root to rewrite the menu of every page in pages/:  python scripts/site_nav.py
scripts/build_analysis.py imports nav_html() for analiza.html."""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GROUPS = [
    ("Results", [("cifre.html", "Key figures"), ("laborator.html", "Statonauts Lab"), ("politici.html", "Proposals")]),
    ("Tools", [("harta3d.html", "Romania in 3D"), ("scenarii.html", "Scenario studio"), ("compara.html", "Compare"), ("raport.html", "Report builder"), ("evaluare.html", "Score a country"), ("explorator.html", "Explorer"), ("observator.html", "Daily observatory"), ("incnavx.html", "IncNav-X")]),
    ("Evidence", [("analiza.html", "Analysis"), ("surse.html", "Sources"), ("reproducere.html", "Reproduction"), ("downloads.html", "Open data downloads")]),
    ("Method", [("metodologie.html", "Methodology"), ("informatie.html", "Information loss and privacy"), ("pilot.html", "International pilot"), ("juriu.html", "For the jury")]),
]


def nav_html(current, prefix=""):
    cur = ' aria-current="page"'
    out = ['<nav class="main-nav" aria-label="Main navigation">',
           '<a href="' + prefix + 'index.html"' + (cur if current == "index.html" else "") + '>Home</a>']
    for name, links in GROUPS:
        here = any(h == current for h, _ in links)
        sattr = ' class="is-current"' if here else ""
        out.append(f'<details class="nav-group"><summary{sattr}>{name}</summary><div class="nav-menu">'
                   + "".join('<a href="' + prefix + h + '"' + (cur if h == current else "") + '>' + t + '</a>' for h, t in links) + "</div></details>")
    out.append('<a href="' + prefix + 'ua.html"' + (cur if current == "ua.html" else "") + '>For refugees · UA</a>')
    out.append("</nav>")
    return "".join(out)


NAV_RE = re.compile(r'<nav(?: class="main-nav")? aria-label="Main navigation"(?: lang="en")?>.*?</nav>', re.S)


def main():
    changed = []
    for p in sorted(glob.glob(os.path.join(ROOT, "pages", "*.html"))):
        name = os.path.basename(p)
        s = open(p, encoding="utf-8").read()
        if not NAV_RE.search(s):
            continue
        new = NAV_RE.sub(lambda m: nav_html(name), s, count=1)
        if new != s:
            open(p, "w", encoding="utf-8", newline="").write(new)
            changed.append(name)
    print("menu rewritten in", len(changed), "pages:", " ".join(changed))


if __name__ == "__main__":
    sys.exit(main())
