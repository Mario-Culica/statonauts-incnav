"""Varianta „puternică”: construcție cinematografică, compusă algoritmic (fără material al altora).
Tobe grave ca niște pași → motiv de corzi care se întețește → lovitură la cortul 33 →
cor, alămuri și corzi în re major pe motto → acordul se stinge pe cadrul final.
Rulare: python muzica3.py <durata> <secunda_cortului> <secunda_motto> <iesire.wav>"""
import sys
import wave

import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100
DUR, T_TENT, T_TEXT = (float(x) for x in sys.argv[1:4]) if len(sys.argv) > 3 else (35.6, 23.85, 24.75)
OUT = sys.argv[4] if len(sys.argv) > 4 else "muzica3.wav"
N = int(DUR * SR)
t = np.arange(N) / SR
rng = np.random.default_rng(1951)  # anul Convenției privind statutul refugiaților
L = np.zeros(N)
R = np.zeros(N)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def lp(x, fc, o=2):
    return sosfilt(butter(o, fc, "low", fs=SR, output="sos"), x)


def bp(x, lo, hi, o=2):
    return sosfilt(butter(o, [lo, hi], "band", fs=SR, output="sos"), x)


def put(sig, pan=0.0, at=0):
    i = int(at * SR)
    if i >= N:
        return
    sig = sig[: N - i]
    L[i:i + len(sig)] += sig * np.sqrt(0.5 * (1 - pan))
    R[i:i + len(sig)] += sig * np.sqrt(0.5 * (1 + pan))


def env(t0, t1, a, r):
    return np.clip((t - t0) / a, 0, 1) * np.clip((t1 - t) / r, 0, 1) * (t >= t0) * (t <= t1)


def saw(m, vib=5.0, depth=0.004):
    f = hz(m) * (1 + depth * np.sin(2 * np.pi * vib * t + rng.uniform(0, 6)))
    return 2 * ((np.cumsum(f) / SR) % 1) - 1


def strings_sus(m, t0, t1, amp, bright, pan=0.0):
    put(amp * lp(saw(m), bright) * env(t0, t1, 1.2, 2.5), pan)


def choir(m, t0, t1, amp, pan=0.0):
    out = np.zeros(N)
    for det in (-0.1, 0.0, 0.09):
        src = saw(m + det, 5.6, 0.006) + 0.15 * rng.standard_normal(N)
        for fc, g in [(700, 1.0), (1220, 0.5), (2600, 0.22)]:
            out += g * bp(src, fc * 0.85, fc * 1.15)
    put(amp * out / 3 * env(t0, t1, 1.0, 3.0), pan)


def brass(m, t0, t1, amp, pan=0.0):
    """alămuri: dinte de fierăstrău cu filtru care se deschide (sunet care „crește”)"""
    x = saw(m, 4.5, 0.002) + 0.5 * saw(m + 12, 4.5, 0.002)
    e = env(t0, t1, 1.6, 3.0)
    # filtrul se deschide treptat: amestec între variante închise și deschise
    x = lp(x, 700) * (1 - e) + lp(x, 2600) * e
    put(amp * x * e, pan)


def drum(at, amp, f0=60, decay=6.0, noise=0.25):
    n = int(1.4 * SR)
    tt = np.arange(n) / SR
    f = f0 * (1 + 1.6 * np.exp(-tt * 18))
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * decay)
    hit = lp(rng.standard_normal(n), 2500) * np.exp(-tt * 30) * noise
    put(amp * (body + hit), rng.uniform(-0.15, 0.15), at)


# vânt și dronă gravă
put(0.06 * bp(rng.standard_normal(N), 200, 1500) * env(0, T_TENT, 3, 1.5), -0.3)
strings_sus(26, 0.0, T_TENT + 0.2, 0.16, 300)
strings_sus(38, 1.0, T_TENT + 0.2, 0.10, 500, 0.1)

# motivul de corzi (optimi), care se întețește: re minor → si bemol → fa → do
PROG = [[50, 53, 57, 62], [50, 53, 58, 62], [48, 53, 57, 60], [48, 52, 55, 60]]
BPM = 96
eighth = 60 / BPM / 2
tb, k = 5.5, 0
while tb < T_TENT - 0.2:
    chord = PROG[int((tb - 5.5) / (eighth * 16)) % 4]
    m = chord[k % 4] + (12 if tb > 14 else 0) * (k % 8 >= 4)
    grow = min(1.0, 0.25 + (tb - 5.5) / 14)
    n = int(eighth * 0.9 * SR)
    tt = np.arange(n) / SR
    f = hz(m)
    note = (2 * ((f * tt) % 1) - 1) * np.exp(-tt * 9) * np.clip(tt / 0.01, 0, 1)
    put(0.09 * grow * lp(note, 1200 + 2200 * grow), (-0.4 if k % 2 else 0.4), tb)
    tb += eighth
    k += 1

# tobele: întâi rare (pași), apoi pe fiecare timp, apoi un vârtej înainte de cort
beat = 60 / BPM
tb = 2.0
while tb < T_TENT - 0.1:
    if tb < 10:
        if int(round((tb - 2.0) / beat)) % 4 == 0:
            drum(tb, 0.55, 55)
    elif tb < T_TENT - 3.2:
        drum(tb, 0.45 + 0.25 * (tb - 10) / 10, 58)
        if int(round(tb / beat)) % 2:
            drum(tb + beat / 2, 0.25, 90, 9, 0.4)
    tb += beat
roll = T_TENT - 3.0
for i in range(26):  # vârtej care accelerează
    at = roll + 3.0 * (1 - (1 - i / 26) ** 1.6)
    drum(at, 0.18 + 0.4 * i / 26, 80, 10, 0.5)

# „riser”: zgomot care urcă spre lovitură
rs = env(T_TENT - 4.0, T_TENT + 0.05, 4.0, 0.05)
put(0.10 * bp(rng.standard_normal(N), 800, 6000) * rs ** 2)

# lovitura de la cortul 33
drum(T_TENT, 1.2, 40, 2.2, 0.8)
put(0.25 * lp(rng.standard_normal(int(2.5 * SR)), 4000) * np.exp(-np.arange(int(2.5 * SR)) / SR * 2.0), 0.0, T_TENT)

# speranța: re major, tot ansamblul
H = T_TEXT - 0.3
for j, m in enumerate([26, 38, 50, 54, 57, 62, 66]):
    strings_sus(m, H, DUR, 0.11 if m > 45 else 0.17, 2600, -0.6 + 0.2 * j)
for m, p in [(50, -0.3), (54, 0.3), (57, 0.0)]:
    brass(m, H + 0.4, DUR, 0.12, p)
for m, p, d in [(62, -0.3, 0.0), (66, 0.3, 0.4), (69, 0.0, 0.9), (74, 0.15, 2.2)]:
    choir(m, T_TEXT + d, DUR, 0.16, p)
# tobe rare, solemne, sub motto
for i in range(4):
    drum(T_TEXT + 1.0 + i * 2 * beat * 2, 0.5 - 0.08 * i, 50, 4)
# clopote la apariția motto-ului
def bell(at, amp, m=86):
    n = int(5 * SR)
    tt = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * hz(m) * r * tt) * np.exp(-tt * dk) for r, a, dk in [(1, 1, 0.9), (2.76, 0.5, 1.6), (5.4, 0.25, 2.6)])
    put(amp * s, 0.2, at)
bell(T_TEXT + 0.05, 0.08)
bell(T_TEXT + 0.6, 0.05, 81)

# reverberație de sală mare
ir_len = int(3.6 * SR)
ir = lp(rng.standard_normal(ir_len) * np.exp(-np.arange(ir_len) / SR * 1.7), 7000)
ir[0] = 0
ir /= np.sqrt((ir ** 2).sum())


def reverb(x):
    nfft = 1 << (len(x) + ir_len - 1).bit_length()
    y = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)[: len(x)]
    return 0.75 * x + 0.45 * y


L, R = reverb(L), reverb(R)
# compresie blândă, ca să sune plin
def soft(x):
    return np.tanh(1.6 * x) / np.tanh(1.6)
peak = max(np.abs(L).max(), np.abs(R).max())
L, R = soft(L / peak), soft(R / peak)
fade = np.clip(t / 1.0, 0, 1) * np.clip((DUR - t) / 3.5, 0, 1)
st = np.stack([L * fade, R * fade], 1)
st = st / np.abs(st).max() * 0.92
with wave.open(OUT, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print("scris", OUT, round(DUR, 1), "s")
