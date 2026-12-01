"""Exports the presentation (deck/ro and deck/en) to PDF: one slide per page, 16:9, plus a version with the speaker notes.
Needs the local server running (port 8770). Run: python scripts/deck_pdf.py [output_folder]"""
import os
import sys

import fitz
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "deck")
BASE = os.environ.get("APP_URL", "http://localhost:8770/")
os.makedirs(OUT, exist_ok=True)

with sync_playwright() as pw:
    br = pw.chromium.launch(channel="msedge", headless=True)
    for lang, titlu in (("ro", "Statonauts_pitch_RO"), ("en", "Statonauts_pitch_EN")):
        pg = br.new_page(viewport={"width": 2000, "height": 1200}, device_scale_factor=1)
        pg.goto(BASE + f"deck/{lang}/index.html", wait_until="networkidle")
        pg.add_style_tag(content=".rise{opacity:1!important;transform:none!important;animation:none!important;transition:none!important}.bar{display:none!important}")
        pg.evaluate("fit()")
        pg.wait_for_timeout(1500)
        frames = pg.query_selector_all(".frame")
        imgs, notes = [], []
        for f in frames:
            f.scroll_into_view_if_needed()
            pg.wait_for_timeout(150)
            imgs.append(f.screenshot(type="png"))
            a = f.query_selector("aside")
            notes.append(a.inner_text().strip() if a else "")
        pg.close()
        for cu_note in (False, True):
            doc = fitz.open()
            for im, nt in zip(imgs, notes):
                if not cu_note:
                    p = doc.new_page(width=960, height=540)
                    p.insert_image(fitz.Rect(0, 0, 960, 540), stream=im)
                else:
                    p = doc.new_page(width=595, height=842)  # A4: slide sus, notele dedesubt
                    p.insert_image(fitz.Rect(36, 36, 559, 330), stream=im)
                    # Windows Arial, so that the Romanian diacritics (ă, â, î, ș, ț) are shown
                    p.insert_textbox(fitz.Rect(36, 350, 559, 806), nt, fontsize=11, fontname="arialro",
                                     fontfile=os.environ.get("NOTE_FONT", r"C:\Windows\Fonts\arial.ttf"))
            name = titlu + ("_cu_note" if cu_note else "") + ".pdf"
            doc.save(os.path.join(OUT, name), deflate=True)
            print(name, len(imgs), "slide-uri")
    br.close()
