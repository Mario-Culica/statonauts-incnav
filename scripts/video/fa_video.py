"""Turul video al aplicației Statonauts, cu narațiune în română (voce locală Windows) și subtitrare.

Pași: (1) narațiune cu tts.ps1, (2) înregistrare automată cu Playwright + Microsoft Edge, cu subtitrarea
desenată pe pagină, (3) montaj cu ffmpeg (din imageio-ffmpeg) → MP4 + fișier .srt.
Cerințe: serverul local pornit (bash run_annotation.sh sau python validare/server.py, port 8770),
pip install playwright imageio-ffmpeg. Rulare: python scripts/video/fa_video.py [dosar_lucru] [ieșire.mp4]"""
import json
import os
import re
import subprocess
import sys
import time
import wave

import numpy as np
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from scenariu import SCENE  # noqa: E402

BASE = os.environ.get("APP_URL", "http://localhost:8770/pages/")
WORK = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.expanduser("~"), "stw", "video")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "..", "media", "video", "Statonauts_tur_aplicatie.mp4")
W, H = 1280, 720
os.makedirs(WORK, exist_ok=True)


def pentru_voce(t):
    """Textul pentru voce: aceleași cuvinte ca subtitrarea, scrise cum se pronunță."""
    t = re.sub(r"(\d+),(\d+)", r"\1 virgulă \2", t)
    t = re.sub(r"(\d+(?: virgulă \d+)?) – (\d+(?: virgulă \d+)?)", r"\1 până la \2", t)
    for a, b in [("UNHCR", "U N H C R"), ("IncNav", "Inc Nav"), ("IGI", "I G I"), ("ODIN", "Odin"), ("EGRISS", "Egriss"),
                 ("D1 până la D7", "D unu până la D șapte"), ("D1", "D unu"), ("D3", "D trei"), ("AI", "A I"), ("17.18.1", "17 punct 18 punct 1")]:
        t = t.replace(a, b)
    return t


# ---------- 1. narațiunea ----------
pasi = []
for cap, pagina, lista in SCENE:
    for p in lista:
        pasi.append({"capitol": cap, "pagina": pagina, "text": p[0], "actiune": p[1]})
texte = [pentru_voce(p["text"]) for p in pasi if p["text"]]
jf = os.path.join(WORK, "texte.json")
json.dump(texte, open(jf, "w", encoding="utf-8"), ensure_ascii=False)
AUD = os.path.join(WORK, "audio")
print((subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", os.path.join(HERE, "tts.ps1"), "-Json", jf, "-Out", AUD, "-Rate", "1.0"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace").stdout or "").strip())
k = 0
for p in pasi:
    if p["text"]:
        f = os.path.join(AUD, f"v{k:03d}.wav")
        with wave.open(f) as w:
            p["wav"], p["dur"] = f, w.getnframes() / w.getframerate()
        k += 1
print("narațiune:", round(sum(p.get("dur", 0) for p in pasi)), "secunde")

# ---------- 2. înregistrarea ----------
INIT = r"""
(() => {
  const css = `#__cap{position:fixed;left:50%;bottom:28px;transform:translateX(-50%);max-width:1080px;width:max-content;
    background:rgba(12,24,28,.86);color:#fff;font:600 25px/1.38 'Public Sans',Arial,sans-serif;padding:12px 22px;border-radius:12px;
    z-index:2147483647;text-align:center;box-shadow:0 4px 18px rgba(0,0,0,.3);transition:opacity .25s;pointer-events:none}
    #__cap:empty{opacity:0;padding:0}
    #__chap{position:fixed;left:18px;top:72px;background:#0C6A66;color:#fff;font:700 16px 'Public Sans',Arial,sans-serif;
    padding:7px 14px;border-radius:999px;z-index:2147483647;pointer-events:none;letter-spacing:.02em}
    html{scroll-behavior:auto!important}`;
  function mk() {
    if (document.getElementById('__cap')) return;
    const st = document.createElement('style'); st.textContent = css; document.documentElement.appendChild(st);
    const c = document.createElement('div'); c.id = '__cap'; document.documentElement.appendChild(c);
    const h = document.createElement('div'); h.id = '__chap'; document.documentElement.appendChild(h);
  }
  window.__cap = (t, ch) => { mk(); document.getElementById('__cap').textContent = t || '';
    const h = document.getElementById('__chap'); h.textContent = ch || ''; h.style.display = ch ? 'block' : 'none'; };
  document.addEventListener('DOMContentLoaded', mk);
})();
"""


def scroll_la(page, js_el):
    page.evaluate("""(el) => { if (!el) return; const y = el.getBoundingClientRect().top + window.scrollY - 90;
        window.scrollTo({top: Math.max(0, y), behavior: 'smooth'}); }""", js_el)


def actiune(page, a):
    if not a:
        return
    tip = a[0]
    try:
        if tip == "scroll":
            page.evaluate("(d) => window.scrollBy({top: d, behavior: 'smooth'})", a[1])
        elif tip == "top":
            page.evaluate("window.scrollTo({top: 0, behavior: 'smooth'})")
        elif tip == "find":
            el = page.get_by_text(a[1].split("\n")[0], exact=False).first.element_handle(timeout=3000)
            scroll_la(page, el)
        elif tip == "find_id":
            scroll_la(page, page.query_selector("#" + a[1]))
        elif tip == "select_county":
            v = page.evaluate("(t) => { const o = [...document.querySelectorAll('#selJ option')].find(o => o.textContent.includes(t)); return o ? o.value : null; }", a[1])
            if v:
                page.select_option("#selJ", v)
        elif tip in ("click", "check"):
            el = page.query_selector(a[1])
            if el:
                scroll_la(page, el)
                time.sleep(0.6)
                page.evaluate("(e) => e.click()", el)
        elif tip == "type":
            scroll_la(page, page.query_selector(a[1]))
            time.sleep(0.6)
            page.click(a[1])
            page.keyboard.type(a[2], delay=130)
        elif tip == "assistant_open":
            page.evaluate("document.querySelector('.sta-launch').click()")
        elif tip == "assistant_ask":
            box = page.query_selector(".sta-panel input")
            if box:
                box.click()
                page.keyboard.type(a[1], delay=90)
                page.keyboard.press("Enter")
        elif tip == "js":
            page.evaluate(a[1])
        elif tip == "wait":
            pass
    except Exception as e:  # o acțiune ratată nu oprește filmarea; se vede în jurnal
        print("  acțiune ratată:", a, "→", str(e).splitlines()[0][:120])


jurnal = []
VID = os.path.join(WORK, "brut")
os.makedirs(VID, exist_ok=True)
for f in os.listdir(VID):
    os.remove(os.path.join(VID, f))
with sync_playwright() as pw:
    br = pw.chromium.launch(channel="msedge", headless=True)
    ctx = br.new_context(viewport={"width": W, "height": H}, record_video_dir=VID, record_video_size={"width": W, "height": H},
                         locale="ro-RO", color_scheme="light")
    ctx.add_init_script(INIT)
    page = ctx.new_page()
    t0 = time.monotonic()
    curenta = None
    for p in pasi:
        if p["pagina"] != curenta:
            page.evaluate("window.__cap && window.__cap('', '')") if curenta else None
            page.goto(BASE + p["pagina"], wait_until="networkidle")
            page.evaluate("try{localStorage.setItem('sta-lang','ro')}catch(e){}")
            time.sleep(1.2)
            curenta = p["pagina"]
        page.evaluate("([t, c]) => window.__cap(t, c)", [p["text"], p["capitol"]])
        start = time.monotonic() - t0
        actiune(page, p["actiune"])
        if p["text"]:
            jurnal.append({"start": start, "dur": p["dur"], "text": p["text"], "wav": p["wav"]})
            ramas = start + p["dur"] + 0.45 - (time.monotonic() - t0)
        else:
            ramas = (p["actiune"][1] if p["actiune"] and p["actiune"][0] == "wait" else 2.5) - (time.monotonic() - t0 - start)
        if ramas > 0:
            time.sleep(ramas)
    page.evaluate("window.__cap('', '')")
    time.sleep(1.5)
    total = time.monotonic() - t0
    vpath = page.video.path()
    ctx.close()
    br.close()
print("filmat:", round(total), "secunde")

# ---------- 3. montajul ----------
with wave.open(jurnal[0]["wav"]) as w:
    SR, CH, SW = w.getframerate(), w.getnchannels(), w.getsampwidth()
mix = np.zeros(int((total + 1) * SR) * CH, dtype=np.int32)
for j in jurnal:
    with wave.open(j["wav"]) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.int32)
    i = int(j["start"] * SR) * CH
    mix[i:i + len(a)] += a[: max(0, len(mix) - i)]
nar = os.path.join(WORK, "naratiune.wav")
with wave.open(nar, "wb") as w:
    w.setnchannels(CH); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(np.clip(mix, -32768, 32767).astype(np.int16).tobytes())

def ts(x):
    ms = int(round(x * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"

srt = os.path.splitext(OUT)[0] + ".srt"
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
with open(srt, "w", encoding="utf-8") as f:
    for n, j in enumerate(jurnal, 1):
        f.write(f"{n}\n{ts(j['start'])} --> {ts(j['start'] + j['dur'] + 0.3)}\n{j['text']}\n\n")
import imageio_ffmpeg  # noqa: E402
FF = imageio_ffmpeg.get_ffmpeg_exe()
r = subprocess.run([FF, "-y", "-i", vpath, "-i", nar, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "21",
                    "-pix_fmt", "yuv420p", "-r", "25", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", OUT],
                   capture_output=True, text=True)
print("ffmpeg:", "OK" if r.returncode == 0 else r.stderr[-800:])
json.dump(jurnal, open(os.path.join(WORK, "jurnal.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("gata:", os.path.abspath(OUT), round(os.path.getsize(OUT) / 1e6, 1), "MB ·", os.path.abspath(srt))
