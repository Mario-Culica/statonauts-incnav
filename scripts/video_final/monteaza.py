"""Montajul videoclipului de final pentru pagina Propuneri.
Intrare: sursa.mp4 (Pexels), muzica.py (compoziție originală). Ieșire: statonauts_final.mp4 + poster.jpg."""
import os
import subprocess
import sys

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
D = os.path.dirname(os.path.abspath(__file__))
FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H = 1280, 714
SPEED = 0.85                      # încetinire ușoară
SRC_DUR = 20.27
MAIN = SRC_DUR / SPEED            # ~23,8 s de zbor
HOLD = 6.5                        # cadrul cu cortul, oprit
CARD = 6.5                        # cadrul final
XF = 1.2                          # trecerea spre cadrul final
TOTAL = MAIN + HOLD + CARD - XF
FONT_HAND = r"C:\Windows\Fonts\Inkfree.ttf"
FONT_SERIF_I = r"C:\Windows\Fonts\georgiai.ttf"
FONT_SANS = r"C:\Windows\Fonts\segoeui.ttf"

# 1) motto-ul scris pe cort, sub „33” (coordonate din cadrul final, scalate la 1280 × 714)
k = W / 832
txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
f = ImageFont.truetype(FONT_HAND, 33)
lines = ["Data matters", "when we", "stand", "together."]
wmax = max(ImageDraw.Draw(Image.new("RGBA", (1, 1))).textlength(ln, font=f) for ln in lines)
lay = Image.new("RGBA", (int(wmax) + 24, 4 * 42 + 24), (0, 0, 0, 0))
d = ImageDraw.Draw(lay)
y = 6
for ln in lines:
    d.text((8, y), ln, font=f, fill=(8, 8, 10, 245), stroke_width=1, stroke_fill=(8, 8, 10, 245))
    y += 42
lay = lay.rotate(-6, resample=Image.BICUBIC, expand=True).filter(ImageFilter.GaussianBlur(0.5))
X0 = min(int(668 * k), W - lay.width - 14)   # sub „33”, fără să iasă din cadru
txt.alpha_composite(lay, (X0, int(322 * k)))
print("motto la x =", X0, "lățime", lay.width)
txt.save(os.path.join(D, "motto_cort.png"))

# 2) cadrul final
card = Image.new("RGB", (W, H), (12, 24, 28))
d = ImageDraw.Draw(card)
def center(text, font, y, fill):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)
center("Data matters", ImageFont.truetype(FONT_SERIF_I, 76), 200, (255, 255, 255))
center("when we stand together.", ImageFont.truetype(FONT_SERIF_I, 76), 292, (255, 255, 255))
d.line([(W / 2 - 60, 420), (W / 2 + 60, 420)], fill=(79, 194, 184), width=3)
center("Every person counted. Every number seen.", ImageFont.truetype(FONT_SANS, 30), 448, (191, 216, 213))
center("Statonauts  ·  UNHCR Datathon 2026  ·  Counted In", ImageFont.truetype(FONT_SANS, 24), 600, (150, 170, 175))
center("Video: Pexels  ·  Music: original composition", ImageFont.truetype(FONT_SANS, 18), 650, (110, 130, 135))
card.save(os.path.join(D, "cadru_final.png"))

# 3) muzica
subprocess.run([sys.executable, os.path.join(D, "muzica2.py"), f"{TOTAL:.2f}", f"{MAIN:.2f}", f"{MAIN + 0.9:.2f}", os.path.join(D, "muzica.wav")], check=True)

# 4) montajul
t_txt = MAIN + 0.9
fc = (
    f"[0:v]setpts=PTS/{SPEED},fps=30,scale={W}:{H}:flags=lanczos,"
    f"eq=saturation=0.82:contrast=1.06:gamma=0.97,colorbalance=rs=0.04:gs=0.01:bs=-0.04:rm=0.03:bm=-0.03,"
    f"vignette=angle=PI/5,tpad=stop_mode=clone:stop_duration={HOLD},format=yuva420p[base];"
    f"[1:v]format=rgba,fade=in:st={t_txt}:d=1.8:alpha=1[txt];"
    f"[base][txt]overlay=0:0:format=auto,format=yuv420p,trim=duration={MAIN + HOLD},setpts=PTS-STARTPTS[main];"
    f"[2:v]format=yuv420p,fps=30,trim=duration={CARD},setpts=PTS-STARTPTS[card];"
    f"[main][card]xfade=transition=fade:duration={XF}:offset={MAIN + HOLD - XF}[v]"
)
out = os.path.join(D, "statonauts_final.mp4")
cmd = [FF, "-y", "-i", os.path.join(D, "sursa.mp4"),
       "-loop", "1", "-t", f"{MAIN + HOLD:.2f}", "-i", os.path.join(D, "motto_cort.png"),
       "-loop", "1", "-t", f"{CARD:.2f}", "-i", os.path.join(D, "cadru_final.png"),
       "-i", os.path.join(D, "muzica.wav"),
       "-filter_complex", fc, "-map", "[v]", "-map", "3:a",
       "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
       "-c:a", "aac", "-b:a", "192k", "-shortest", out]
r = subprocess.run(cmd, capture_output=True, text=True)
print("ffmpeg:", "OK" if r.returncode == 0 else r.stderr[-1500:])
# 5) poster: cadrul cu motto-ul (afișat înainte de pornire și după final)
subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{MAIN + HOLD - 1.6:.2f}", "-i", out, "-frames:v", "1", "-q:v", "3", os.path.join(D, "poster.jpg")])
print("durata:", round(TOTAL, 1), "s ·", round(os.path.getsize(out) / 1e6, 1), "MB")
