"""Figure H1 for the "trust" slide: IGI monthly asylum applications against Eurostat (total and Ukrainians).

Reads data/team4/analysis/statistica/H1_serie_lunara.csv (the same 22 months tested in H1)
and puts an inline SVG between the <!--H1FIG--> ... <!--/H1FIG--> markers in deck/ro and deck/en.
Run: python scripts/build_fig_h1.py   then   bash scripts/build_deck.sh"""
import csv
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
rows = list(csv.DictReader(open(os.path.join(ROOT, "data/team4/analysis/statistica/H1_serie_lunara.csv"), encoding="utf-8")))
n = len(rows)
W, H, L, R, T, B = 820, 420, 70, 24, 20, 70
ymax = 600
x = lambda i: L + i * (W - L - R) / (n - 1)
y = lambda v: T + (H - T - B) * (1 - v / ymax)

TXT = {
    "ro": {"tot": "Eurostat: toate cererile", "ua": "Eurostat: doar ucraineni", "igi": "Fișierul IGI", "band": "iul.–aug. 2026", "luni": ["ian.", "apr.", "iul.", "oct."],
           "title": "Cereri de azil pe lună, ian. 2025 – oct. 2026", "src": "Sursă: IGI, data.gov.ro (foaia CA); Eurostat migr_asyappctzm (rotunjit la 5). În 20 din 22 de luni, IGI = ucrainenii (±2)."},
    "en": {"tot": "Eurostat: all applications", "ua": "Eurostat: Ukrainians only", "igi": "IGI file", "band": "Jul–Aug 2026", "luni": ["Jan", "Apr", "Jul", "Oct"],
           "title": "Asylum applications per month, Jan 2025 – Oct 2026", "src": "Source: IGI, data.gov.ro (CA sheet); Eurostat migr_asyappctzm (rounded to 5). In 20 of 22 months, IGI = Ukrainians (±2)."},
}


def svg(lang):
    t = TXT[lang]
    p = [f'<svg viewBox="0 0 {W} {H}" width="100%" height="380" role="img" aria-label="{t["title"]}" style="font-family:\'Public Sans\',Arial,sans-serif;font-size:25px">']
    # the July–August 2026 band (the months in which IGI follows the total)
    i7 = next(i for i, r in enumerate(rows) if r["luna"] == "2026-07")
    p.append(f'<rect x="{x(i7) - 14:.1f}" y="{T}" width="{x(i7 + 1) - x(i7) + 28:.1f}" height="{H - T - B}" fill="var(--redsoft)"/>')
    p.append(f'<text x="{x(i7) - 20:.1f}" y="{T + 22}" text-anchor="end" fill="var(--red)" font-weight="700">{t["band"]}</text>')
    for v in (0, 200, 400, 600):
        p.append(f'<line x1="{L}" x2="{W - R}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="var(--line)" stroke-width="1"/>')
        p.append(f'<text x="{L - 10}" y="{y(v) + 7:.1f}" text-anchor="end" fill="var(--soft)">{v}</text>')
    for i, r in enumerate(rows):
        yy, mm = r["luna"].split("-")
        if mm in ("01", "04", "07", "10"):
            lab = t["luni"][("01", "04", "07", "10").index(mm)]
            p.append(f'<text x="{x(i):.1f}" y="{H - B + 28}" text-anchor="middle" fill="var(--soft)">{lab}</text>')
            if mm == "01":
                p.append(f'<text x="{x(i):.1f}" y="{H - B + 54}" text-anchor="middle" fill="var(--ink)" font-weight="700">{yy}</text>')
    line = lambda col: " ".join(f"{x(i):.1f},{y(float(r[col])):.1f}" for i, r in enumerate(rows))
    p.append(f'<polyline points="{line("eurostat_total")}" fill="none" stroke="var(--soft)" stroke-width="3" stroke-dasharray="8 6"/>')
    p.append(f'<polyline points="{line("eurostat_UA")}" fill="none" stroke="var(--accent)" stroke-width="4"/>')
    for i, r in enumerate(rows):
        p.append(f'<circle cx="{x(i):.1f}" cy="{y(float(r["igi_CA"])):.1f}" r="7" fill="var(--red)" stroke="var(--card)" stroke-width="2"/>')
    # legend
    lx, ly = L + 16, T + 34
    p.append(f'<line x1="{lx}" x2="{lx + 34}" y1="{ly}" y2="{ly}" stroke="var(--soft)" stroke-width="3" stroke-dasharray="8 6"/><text x="{lx + 44}" y="{ly + 7}" fill="var(--ink)">{t["tot"]}</text>')
    p.append(f'<line x1="{lx}" x2="{lx + 34}" y1="{ly + 36}" y2="{ly + 36}" stroke="var(--accent)" stroke-width="4"/><text x="{lx + 44}" y="{ly + 45}" fill="var(--ink)">{t["ua"]}</text>')
    p.append(f'<circle cx="{lx + 17}" cy="{ly + 72}" r="7" fill="var(--red)"/><text x="{lx + 44}" y="{ly + 81}" fill="var(--ink)">{t["igi"]}</text>')
    p.append("</svg>")
    return f'<!--H1FIG-->\n<h3>{t["title"]}</h3>\n' + "\n".join(p) + f'\n<p class="src" style="position:static;width:auto;margin:0;font-size:20px">{t["src"]}</p>\n<!--/H1FIG-->'


for lang in ("ro", "en"):
    f = os.path.join(ROOT, f"deck/{lang}/project/slides/trust.html")
    s = open(f, encoding="utf-8").read()
    if "<!--H1FIG-->" in s:
        s = re.sub(r"<!--H1FIG-->.*?<!--/H1FIG-->", lambda m: svg(lang), s, flags=re.S)
    else:  # first run: replace the title and the table with the 3 months
        s = re.sub(r"<h3>[^<]*</h3>\s*<table.*?</table>", lambda m: svg(lang), s, count=1, flags=re.S)
    open(f, "w", encoding="utf-8", newline="\n").write(s)
    print("actualizat", os.path.relpath(f, ROOT))
