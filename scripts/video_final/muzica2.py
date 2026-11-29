"""Muzică originală, compusă algoritmic pentru videoclipul Statonauts (fără material al altora).
Idee: în zbor, vânt + corzi grave în re minor + un puls ca o bătaie de inimă (oamenii numărați unul câte unul).
La cortul 33 pulsul se oprește; după o clipă de liniște intră un cor fără cuvinte și corzile urcă în re major (speranță),
cu un clopoțel când apare motto-ul. Cadrul final ține acordul major și se stinge.
Rulare: python muzica2.py <durata> <secunda_cortului> <secunda_motto> <iesire.wav>"""
import sys
import wave

import numpy as np
from scipy.signal import butter, lfilter, sosfilt

SR = 44100
DUR, T_TENT, T_TEXT = (float(x) for x in sys.argv[1:4]) if len(sys.argv) > 3 else (35.6, 23.85, 24.75)
OUT = sys.argv[4] if len(sys.argv) > 4 else "muzica2.wav"
N = int(DUR * SR)
t = np.arange(N) / SR
rng = np.random.default_rng(33)
L = np.zeros(N)
R = np.zeros(N)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def env(t0, t1, a=1.5, r=2.0):
    """anvelopă: urcă în a secunde de la t0, coboară în r secunde spre t1"""
    e = np.clip((t - t0) / a, 0, 1) * np.clip((t1 - t) / r, 0, 1)
    return e * (t >= t0) * (t <= t1)


def put(sig, pan=0.0):
    global L, R
    L += sig * np.sqrt(0.5 * (1 - pan))
    R += sig * np.sqrt(0.5 * (1 + pan))


def lowpass(x, fc, order=2):
    return sosfilt(butter(order, fc, "low", fs=SR, output="sos"), x)


def bandpass(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], "band", fs=SR, output="sos"), x)


def string(m, t0, t1, amp, bright=1800, vib=5.2, pan=0.0):
    """coardă arcuită: dinte de fierăstrău cu vibrato lent, filtrată (seamănă cu un violoncel sau o violă)"""
    f = hz(m) * (1 + 0.004 * np.sin(2 * np.pi * vib * t + rng.uniform(0, 6)) * np.clip((t - t0) / 1.5, 0, 1))
    ph = np.cumsum(f) / SR
    x = 2 * (ph % 1) - 1
    x = lowpass(x, bright)
    put(amp * x * env(t0, t1, 1.8, 2.5), pan)


def choir(m, t0, t1, amp, vowel="a", pan=0.0):
    """cor fără cuvinte: formanți vocalei peste o sursă bogată, cu vibrato de voce"""
    F = {"a": [(700, 1.0), (1220, 0.5), (2600, 0.25)], "o": [(500, 1.0), (900, 0.45), (2400, 0.15)]}[vowel]
    out = np.zeros(N)
    for det in (-0.08, 0.0, 0.07):  # trei voci ușor dezacordate
        f = hz(m + det) * (1 + 0.006 * np.sin(2 * np.pi * 5.6 * t + rng.uniform(0, 6)))
        ph = np.cumsum(f) / SR
        src = 2 * (ph % 1) - 1 + 0.2 * rng.standard_normal(N)
        for fc, g in F:
            out += g * bandpass(src, fc * 0.85, fc * 1.15)
    put(amp * out / 3 * env(t0, t1, 2.2, 3.0), pan)


# 1) vântul peste tabără (zgomot filtrat, care respiră lent)
wind = bandpass(rng.standard_normal(N), 180, 1400) * (0.55 + 0.45 * np.sin(2 * np.pi * 0.11 * t))
put(0.09 * wind * env(0, T_TENT + 1.5, 3.0, 2.5), -0.3)
put(0.055 * bandpass(rng.standard_normal(N), 300, 2500) * env(0, T_TENT + 1.0, 4.0, 2.0), 0.3)

# 2) corzile grave în re minor, în timpul zborului: Dm – Bb – F – C
PROG = [(38, [50, 53, 57]), (34, [50, 53, 58]), (41, [48, 53, 57]), (36, [48, 52, 55])]
seg = (T_TENT - 1.0) / 4
for i, (bass, notes) in enumerate(PROG):
    a, b = 1.0 + i * seg, 1.0 + (i + 1) * seg + 1.8
    string(bass, a, b, 0.13, 900, pan=-0.1)
    string(bass + 12, a, b, 0.06, 1100, pan=0.2)
    for j, m in enumerate(notes):
        string(m, a + 0.3 * j, b, 0.04 + 0.008 * i, 1500 + 150 * i, pan=-0.5 + 0.5 * j)

# 3) pulsul: bătaie dublă de inimă, ~62 pe minut, care se oprește la cort
def thump(t0, amp):
    n = int(0.35 * SR)
    tt = np.arange(n) / SR
    f = 62 * np.exp(-tt * 7) + 42
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 13) * amp
    i = int(t0 * SR)
    if i + n < N:
        L[i:i + n] += s * 0.7
        R[i:i + n] += s * 0.7
beat = 60 / 62
k = 0
tb = 4.0
while tb < T_TENT - 0.4:
    a = 0.45 * min(1, (tb - 4.0) / 6 + 0.35) * (1 - 0.5 * max(0, (tb - (T_TENT - 5)) / 5))
    thump(tb, a)
    thump(tb + 0.24, a * 0.6)
    tb += beat

# 4) speranța: după liniște, cor + corzi în re major, pe motto
H0 = T_TENT + 0.6
DMAJ = [38, 50, 54, 57, 62]
for j, m in enumerate(DMAJ):
    string(m, H0 + 0.25 * j, DUR, 0.12 if m > 45 else 0.24, 2400, pan=-0.6 + 0.3 * j)
choir(62, T_TEXT - 0.4, DUR, 0.17, "a", -0.25)   # re
choir(66, T_TEXT + 0.6, DUR, 0.14, "a", 0.25)     # fa diez: terța majoră
choir(69, T_TEXT + 1.8, DUR, 0.12, "o", 0.0)      # la
# o melodie de voce, foarte rară, care coboară și se liniștește
for st, m, d in [(T_TEXT + 3.2, 74, 2.4), (T_TEXT + 5.4, 73, 2.0), (T_TEXT + 7.4, 69, 3.2)]:
    if st < DUR - 1:
        choir(m, st, min(DUR, st + d + 1.5), 0.10, "o", 0.1)

# 5) clopoțelul la apariția motto-ului (parțiale inarmonice, ca un clopot mic)
def bell(t0, amp):
    n = int(5 * SR)
    tt = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * hz(86) * r * tt) * np.exp(-tt * dk) for r, a, dk in [(1, 1, 0.9), (2.76, 0.5, 1.6), (5.4, 0.25, 2.6), (8.93, 0.12, 4)])
    i = int(t0 * SR)
    seg_ = s[: max(0, N - i)] * amp
    L[i:i + len(seg_)] += seg_ * 0.6
    R[i:i + len(seg_)] += seg_ * 0.8
bell(T_TEXT + 0.1, 0.07)
bell(T_TEXT + 0.85, 0.03)

# reverberație lungă (spațiu mare, deschis)
ir_len = int(4.2 * SR)
ir = rng.standard_normal(ir_len) * np.exp(-np.arange(ir_len) / SR * 1.5)
ir = lowpass(ir, 6000)
ir[0] = 0
ir /= np.sqrt((ir ** 2).sum())


def reverb(x):
    nfft = 1 << (len(x) + ir_len - 1).bit_length()
    y = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)[: len(x)]
    return 0.65 * x + 0.55 * y


L, R = reverb(L), reverb(R)
fade = np.clip(t / 1.5, 0, 1) * np.clip((DUR - t) / 3.5, 0, 1)
L *= fade
R *= fade
peak = max(np.abs(L).max(), np.abs(R).max())
st = np.stack([L, R], 1) / peak * 0.9
with wave.open(OUT, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print("scris", OUT, round(DUR, 1), "s")
