"""Build the complete project book (English, one PDF) from the current repository.

Usage (from the repository root):
    python scripts/book/build_book.py                # render every document, export the pitch, assemble the book
    python scripts/book/build_book.py --skip-pitch   # reuse build/book/pitch.pdf
    python scripts/book/build_book.py --only-assemble  # reuse the rendered documents and the pitch

Needs: pip install pymupdf playwright pillow, then python -m playwright install chromium.
The documents are rendered through data/team4/deliverables/print.html, served by validare/server.py
on http://localhost:8770 (started here if it is not already running).

Output: build/book/Statonauts_IncNav_Data_Dissemination_complete_project_EN.pdf, copied to
data/team4/deliverables/. The book holds the finished documents only: the pitch, the changelog and the team's
working guides are not part of it. Add ("Pitch slides", "PITCH") to a part to export the pitch into the book again.
To edit the book, edit the Markdown documents (or the PARTS list below) and run the script again.
The cover figures are read from data/team4/analysis/v2/rezultate_v2.json, so they follow the results.
"""
import argparse
import datetime
import glob
import io
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.request

import fitz
from PIL import Image
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PORT = 8770
BASE = f"http://localhost:{PORT}/"
OUT_NAME = "Statonauts_IncNav_Data_Dissemination_complete_project_EN.pdf"


def P(*parts):
    """Absolute path under the repository; long-path safe on Windows."""
    p = os.path.normpath(os.path.join(ROOT, *parts))
    return "\\\\?\\" + p if os.name == "nt" and not p.startswith("\\\\?\\") else p


BUILD = P("build", "book")
DOCS = os.path.join(BUILD, "docs")
D = "data/team4/deliverables/"
# (part number, part title, part description, [(entry title, source)])
# source: a Markdown path (rendered with print.html), "CHARTS", "PITCH", or a PDF path in the repository
PARTS = [
    ("1", "Dimension card", "The one-page summary required by the Task Outline, then the extended version.",
     [("Dimension card (one page)", D + "1_DIMENSION_CARD.md"),
      ("Dimension card, extended", D + "1b_DIMENSION_CARD_EXTENDED.md")]),
    ("2", "Methodological rationale", "Why these indicators fit the dimension, which standards they build on, which alternatives were rejected.",
     [("Methodological rationale (one page)", D + "2_METHODOLOGICAL_RATIONALE.md"),
      ("Methodological rationale, extended", D + "2b_METHODOLOGICAL_RATIONALE_EXTENDED.md"),
      ("Final methodological audit and methodology v2.2", D + "METHODOLOGY_AUDIT_V2.md")]),
    ("3", "Romania pilot", "Results, data availability, feasibility and limitations, with the full statistical annex.",
     [("Romania pilot: full analysis", D + "3_FULL_ANALYSIS_EN.md"),
      ("Statistical annex: charts H1–H7", "CHARTS"),
      ("Statistical annex: detailed statistical analysis", D + "3b_STATISTICAL_ANALYSIS_EN.md"),
      ("Statistical annex: internal audit report", D + "AUDIT_REPORT.md"),
      ("Statistical annex: test execution report", D + "TEST_EXECUTION_REPORT.md"),
      ("Statistical annex: robustness variants (review of 29 Nov)", "data/team4/analysis/robustete/ROBUSTNESS_VARIANTS_EN.md")]),
    ("4", "Replication documentation", "Everything another analyst needs to reproduce the indicator.",
     [("Replication guide", D + "4_REPLICATION.md"),
      ("Codebook", D + "CODEBOOK.md"),
      ("Indicator metadata sheets", D + "INDICATOR_METADATA.md"),
      ("Reproducibility report", D + "REPRODUCIBILITY_REPORT.md")]),
    ("5", "The application", "Every page and feature of the web application, with a screenshot and what it does.",
     [("The application: a guided tour", D + "APP_GUIDE_EN.md")]),
    ("6", "Bonus: other IncNav dimensions", "Data Use (piloted), Meaningful Participation, Data Production, Governance, Financing.",
     [("Bonus extension", D + "5_BONUS_EXTENSION.md"),
      ("Data Use card", D + "DATA_USE_CARD.pdf")]),
    ("7", "Applying the method in other countries", "Bulgaria and Poland with the unchanged codebook (AI-assisted coding, checked blind by two people and adjudicated) and the onboarding template.",
     [("International pilot: Bulgaria and Poland", D + "PILOT_INTERNATIONAL.md"),
      ("Onboarding a new country", D + "ONBOARDING_NEW_COUNTRY.md")]),
    ("8", "IncNav-X: research extension", "From published statistics to effective statistical inclusion: knowledge graph, invisibility index, adversarial audit, user-centric retrieval, digital twin, continuous observatory.",
     [("IncNav-X: documentation", D + "INCNAVX_EN.md"),
      ("IncNav-X: literature, originality, hypotheses", D + "INCNAVX_RESEARCH_EN.md")]),
    ("9", "Review and open work", "Where each question of the Task Outline is answered, the answers to hard questions, the validation still to do, and the bibliography.",
     [("Guide for the jury: where each criterion is answered", D + "JURY_GUIDE_SCORING_MAP.md"),
      ("Scoring compliance matrix", D + "FINAL_SCORING_MATRIX.md"),
      ("Jury defence", D + "JURY_DEFENCE.md"),
      ("Outstanding validation", D + "OUTSTANDING_VALIDATION.md"),
      ("Bibliography", D + "6_BIBLIOGRAPHY.md")]),
]
ONE_PAGE = {"1_DIMENSION_CARD.md", "2_METHODOLOGICAL_RATIONALE.md"}
CHART_LIST = [("H1_subpopulatie.png", "H1 · The IGI open-data asylum sheet follows Ukrainian applications, not the total"),
              ("H2_stoc_cumul.png", "H2 · Temporary protection: stock or cumulative count"),
              ("H3_actualitate.png", "H3 · Timeliness and regularity of releases on data.gov.ro"),
              ("H4_limita_determinista.png", "H4 · Annual differences against the deterministic rounding bound (±24)"),
              ("H5_celule_mici.png", "H5 · Small cells published without protection"),
              ("H6_data_use.png", "H6 · Source attribution in national strategies (v1 result withdrawn)"),
              ("H7_sensibilitate.png", "H7 · What moves the dimension score (Spearman ρ, Monte Carlo, methodology v1)")]
GREY = (0.45, 0.52, 0.54)


def ensure_server():
    try:
        urllib.request.urlopen(BASE, timeout=3)
        return None
    except Exception:
        pass
    proc = subprocess.Popen([sys.executable, os.path.join(ROOT, "validare", "server.py")], cwd=ROOT,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        time.sleep(0.5)
        try:
            urllib.request.urlopen(BASE, timeout=3)
            return proc
        except Exception:
            continue
    proc.kill()
    sys.exit(f"validare/server.py did not answer on {BASE}")


def launch(p):
    for ch in (None, "chrome", "msedge"):  # downloaded Chromium, else an installed Chrome or Edge
        try:
            return p.chromium.launch(headless=True, channel=ch) if ch else p.chromium.launch(headless=True)
        except Exception:
            continue
    raise SystemExit("no Chromium, Chrome or Edge found for Playwright")


def render_docs(p, sources):
    """Render each Markdown source to build/book/docs/<name>.pdf through print.html."""
    tmp = P("_print_tmp")
    os.makedirs(tmp, exist_ok=True)
    os.makedirs(DOCS, exist_ok=True)
    html = open(P(D, "print.html"), encoding="utf-8").read()
    open(os.path.join(tmp, "print.html"), "w", encoding="utf-8").write(html)
    try:
        for src in sources:
            shutil.copyfile(P(src), os.path.join(tmp, os.path.basename(src)))
        if os.path.isdir(P(D, "app_guide")):  # screenshots used by APP_GUIDE_EN.md
            shutil.copytree(P(D, "app_guide"), os.path.join(tmp, "app_guide"), dirs_exist_ok=True)
        b = launch(p)
        pg = b.new_page()
        for src in sources:
            n = os.path.basename(src)
            out = os.path.join(DOCS, n.replace(".md", ".pdf"))
            for fs in ([9.0, 8.6, 8.2, 7.9, 7.6, 7.3] if n in ONE_PAGE else [None]):
                pg.goto(f"{BASE}_print_tmp/print.html?doc={n}", timeout=120000)
                pg.wait_for_selector("body[data-ready='1']", timeout=60000)
                if fs:
                    pg.add_style_tag(content=f"@page{{margin:9mm 11mm}} body{{font-size:{fs}pt;line-height:1.3;max-width:190mm}} "
                                             f"table{{font-size:{fs - 0.6}pt}} h1{{font-size:12.5pt}} h2{{font-size:10pt;margin:5pt 0 2pt}}")
                pg.wait_for_timeout(700)
                pg.pdf(path=out, prefer_css_page_size=True, print_background=True)
                k = fitz.open(out).page_count
                if not fs or k == 1:
                    break
            print(f"  {n}: {k} pages")
        b.close()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def export_pitch(p):
    """Every slide of deck/pitch-10min, in its final state (reduced motion), as one PDF page."""
    out = os.path.join(BUILD, "Statonauts_pitch_EN.pdf")
    b = launch(p)
    ctx = b.new_context(viewport={"width": 1600, "height": 900}, device_scale_factor=1.25, reduced_motion="reduce")
    pg = ctx.new_page()
    pg.goto(BASE + "deck/pitch-10min/index.html", wait_until="networkidle", timeout=120000)
    pg.wait_for_function("window.Reveal && Reveal.isReady()", timeout=60000)
    pg.add_style_tag(content=".reveal .controls,.reveal .progress{display:none!important}")
    doc = fitz.open()
    n = pg.evaluate("Reveal.getTotalSlides()")
    for i in range(n):
        pg.evaluate(f"(() => {{ const ix = Reveal.getIndices(Reveal.getSlides()[{i}]); Reveal.slide(ix.h, ix.v); }})()")
        pg.wait_for_timeout(2500)
        while pg.evaluate("Reveal.availableFragments().next"):
            pg.evaluate("Reveal.nextFragment()")
            pg.wait_for_timeout(3500)
        im = Image.open(io.BytesIO(pg.screenshot())).convert("RGB")
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=86, optimize=True)
        page = doc.new_page(width=1600, height=900)
        page.insert_image(page.rect, stream=buf.getvalue())
    b.close()
    doc.set_metadata({"title": "Statonauts · pitch (English)", "author": "Statonauts (Team 4)",
                      "subject": "UNHCR Datathon 2026 · IncNav Data Dissemination"})
    doc.save(out, garbage=3, deflate=True)
    print(f"  pitch: {n} slides")
    return out


def html_pdf(p, body, name):
    css = """<meta charset="utf-8"><style>@page{size:A4;margin:0}body{margin:0;font-family:'Segoe UI',Arial,Helvetica,sans-serif;color:#10242A}
.pg{width:210mm;height:296mm;box-sizing:border-box;position:relative;overflow:hidden}</style>"""
    b = launch(p)
    pg = b.new_page()
    pg.set_content(css + body)
    out = os.path.join(BUILD, name + ".pdf")
    pg.pdf(path=out, format="A4", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
    b.close()
    return out


def f1(x):
    return f"{x:.1f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-pitch", action="store_true")
    ap.add_argument("--only-assemble", action="store_true")
    a = ap.parse_args()
    os.makedirs(BUILD, exist_ok=True)
    md = [src for _, _, _, items in PARTS for _, src in items if src.endswith(".md")]
    server = ensure_server()
    try:
        with sync_playwright() as p:
            if not a.only_assemble:
                print("rendering documents")
                render_docs(p, md)
            pitch = os.path.join(BUILD, "Statonauts_pitch_EN.pdf")
            wants_pitch = any(src == "PITCH" for _, _, _, items in PARTS for _, src in items)
            if wants_pitch and (not (a.skip_pitch or a.only_assemble) or not os.path.exists(pitch)):
                print("exporting the pitch")
                pitch = export_pitch(p)

            r = json.load(open(P("data", "team4", "analysis", "v2", "rezultate_v2.json"), encoding="utf-8"))["tari"]["RO"]
            I = r["indicatori"]
            today = datetime.date.today().strftime("%-d %B %Y") if os.name != "nt" else datetime.date.today().strftime("%#d %B %Y")
            cover = html_pdf(p, f"""<div class="pg" style="background:#0C181C;color:#fff;padding:34mm 24mm">
<div style="font:700 13pt sans-serif;letter-spacing:.18em;color:#4FC2B8">UNHCR DATATHON 2026 · COUNTED IN</div>
<h1 style="font:800 40pt/1.08 sans-serif;margin:14mm 0 6mm">IncNav<br>Data Dissemination</h1>
<div style="font:400 17pt/1.4 sans-serif;color:#BFD8D5;max-width:150mm">Are official statistics on forcibly displaced and stateless persons released in a way people can find, open, read and trust? A Romania pilot, with Bulgaria and Poland.</div>
<div style="margin-top:26mm;display:flex;gap:8mm;white-space:nowrap">
<div><div style="font:800 46pt sans-serif;color:#4FC2B8">{f1(r['scor'])}</div><div style="color:#BFD8D5">Romania · out of 100<br>90% interval {f1(r['monte_carlo_90'][0])}–{f1(r['monte_carlo_90'][1])}</div></div>
<div style="border-left:2px solid #2B444B;padding-left:10mm;font-size:12.5pt;line-height:1.75;color:#DDE8E7">I1 Availability and findability · {f1(I['I1'])}<br>I2 Open, documented format · {f1(I['I2'])}<br>I3 Timeliness and detail · {f1(I['I3'])}</div></div>
<div style="position:absolute;left:24mm;bottom:52mm;font:italic 400 22pt Georgia,serif;color:#fff">Data matters when we stand together.</div>
<div style="position:absolute;left:24mm;bottom:24mm;font-size:12pt;color:#9DB3B6">Statonauts (Team 4) · complete project · {today}<br>Independent exploratory assessment, not an official UNHCR or national evaluation.</div>
</div>""", "cover")

            docs = []
            for num, _, _, items in PARTS:
                for title, src in items:
                    if src == "CHARTS":
                        d = fitz.open()
                        for i in range(0, len(CHART_LIST), 2):
                            pg = d.new_page(width=595, height=842)
                            if i == 0:
                                pg.insert_text((50, 60), "Statistical annex · charts", fontname="hebo", fontsize=16, color=(0.05, 0.42, 0.4))
                            y = 85
                            for fn, cap in CHART_LIST[i:i + 2]:
                                data = open(P("data", "team4", "analysis", "statistica", fn), "rb").read()
                                pix = fitz.Pixmap(data)
                                h = min(495 * pix.height / pix.width, 330)
                                pg.insert_image(fitz.Rect(50, y, 545, y + h), stream=data, keep_proportion=True)
                                pg.insert_textbox(fitz.Rect(50, y + h + 6, 545, y + h + 40), cap, fontname="helv", fontsize=9.5, color=(0.31, 0.4, 0.42))
                                y += h + 60
                        docs.append((num, title, d))
                    elif src == "PITCH":
                        docs.append((num, title, fitz.open(pitch)))
                    elif src.endswith(".md"):
                        docs.append((num, title, fitz.open(os.path.join(DOCS, os.path.basename(src).replace(".md", ".pdf")))))
                    else:
                        docs.append((num, title, fitz.open(P(src))))

            dividers = {num: fitz.open(html_pdf(p, f"""<div class="pg" style="background:#F2F7F6;padding:0 24mm;display:flex;flex-direction:column;justify-content:center">
<div style="font:800 96pt sans-serif;color:#0C6A66;line-height:1">{num}</div>
<div style="font:800 30pt/1.15 sans-serif;margin:6mm 0 5mm">{title}</div>
<div style="font:400 14pt/1.5 sans-serif;color:#4F656C;max-width:150mm">{desc}</div></div>""", f"divider_{num}")) for num, title, desc, _ in PARTS}

            page, rows = 3, []
            for num, title, _, _ in PARTS:
                rows.append((f"{num}. {title}", page, True))
                page += 1
                for n2, it, d in [x for x in docs if x[0] == num]:
                    rows.append((it, page, False))
                    page += d.page_count
            trs = "".join(f"<tr style='{'font-weight:700;' if top else ''}'><td style='padding:{'4px 0 0' if top else '0 0 0 8mm'};"
                          f"{'color:#0C6A66;font-size:12pt' if top else 'font-size:10pt'}'>{t}</td><td style='text-align:right;padding-top:{'5px' if top else '0'}'>{pp}</td></tr>"
                          for t, pp, top in rows)
            toc = fitz.open(html_pdf(p, f"""<div class="pg" style="padding:13mm 24mm 18mm">
<div style="font:800 26pt sans-serif;margin-bottom:4mm">Contents</div>
<table style="width:100%;border-collapse:collapse">{trs}</table>
<div style="margin-top:4mm;font-size:9pt;color:#4F656C;line-height:1.5">The interactive application (explorer, map, simulator, in-browser reproduction, automated checks, IncNav-X) runs from the code repository; Part 5 shows every page, and Part 4 how to run it. All sources are public; every figure traces to the evidence register and its SHA-256 fingerprints.</div>
</div>""", "contents"))
            if toc.page_count != 1:
                print("warning: the contents page runs to", toc.page_count, "pages")
    finally:
        if server:
            server.kill()

    out = fitz.open()
    out.insert_pdf(fitz.open(cover))
    out.insert_pdf(toc)
    bm = [[1, "Cover", 1], [1, "Contents", 2]]
    for num, title, _, _ in PARTS:
        bm.append([1, f"{num}. {title}", out.page_count + 1])
        out.insert_pdf(dividers[num])
        for n2, it, d in [x for x in docs if x[0] == num]:
            bm.append([2, it, out.page_count + 1])
            out.insert_pdf(d)
    out.set_toc(bm)
    out.set_metadata({"title": "Statonauts · IncNav Data Dissemination · complete project", "author": "Statonauts (Team 4)",
                      "subject": "UNHCR Datathon 2026 · Counted In · Romania pilot", "creator": "Statonauts"})
    for i, pg in enumerate(out):
        if i == 0:
            continue
        rr = pg.rect
        pg.insert_text((rr.width - 60, rr.height - 12), f"{i + 1} / {out.page_count}", fontname="helv", fontsize=8, color=GREY)
        pg.insert_text((36, rr.height - 12), "Statonauts · IncNav Data Dissemination", fontname="helv", fontsize=8, color=GREY)
    dst = os.path.join(BUILD, OUT_NAME)
    out.save(dst, garbage=3, deflate=True)
    shutil.copyfile(dst, P(D, OUT_NAME))
    chk = {t: pp for _, t, pp in bm}
    bad = [(t, pp, chk.get(t)) for t, pp, top in rows if chk.get(t) != pp]
    print(f"written {OUT_NAME}: {out.page_count} pages, {round(os.path.getsize(dst) / 1e6, 1)} MB; "
          f"contents = bookmarks: {'yes' if not bad else bad}; copied to {D}")


if __name__ == "__main__":
    main()
