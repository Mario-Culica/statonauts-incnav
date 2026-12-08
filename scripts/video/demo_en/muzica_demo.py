"""Quiet background music for the demo video, composed algorithmically (numpy only, no third-party material).
Soft pad chords (C - G - Am - F) with a slow, gentle arpeggio; fades in and out. Usage: python3 muzica_demo.py <seconds> <out.wav>"""
import sys
import wave

import numpy as np

SR = 44100
DUR = float(sys.argv[1]); OUT = sys.argv[2]
N = int(DUR * SR); t = np.arange(N) / SR
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(7)


def hz(m): return 440.0 * 2 ** ((m - 69) / 12)


def put(sig, at, pan):
    i = int(at * SR); j = min(N, i + len(sig))
    if i >= N: return
    s = sig[: j - i]
    L[i:j] += s * np.sqrt(0.5 * (1 - pan)); R[i:j] += s * np.sqrt(0.5 * (1 + pan))


def pad(m, at, dur, amp, pan):
    n = int(dur * SR); tt = np.arange(n) / SR
    e = np.clip(tt / 1.8, 0, 1) * np.clip((dur - tt) / 2.2, 0, 1)
    f = hz(m) * (1 + 0.0025 * np.sin(2 * np.pi * 0.25 * tt + rng.uniform(0, 6)))
    ph = 2 * np.pi * np.cumsum(f) / SR
    sig = np.sin(ph) + 0.30 * np.sin(2 * ph + 0.3) + 0.12 * np.sin(3 * ph + 0.7) + 0.05 * np.sin(4 * ph)
    put(amp * e * sig, at, pan)


def pluck(m, at, amp, pan):
    dur = 2.4; n = int(dur * SR); tt = np.arange(n) / SR
    e = np.minimum(tt / 0.006, 1) * np.exp(-tt * 2.6)
    ph = 2 * np.pi * hz(m) * tt
    sig = np.sin(ph) + 0.25 * np.sin(2 * ph) * np.exp(-tt * 4) + 0.08 * np.sin(3 * ph) * np.exp(-tt * 7)
    put(amp * e * sig, at, pan)


BAR = 3.0  # 80 bpm, 4/4
CHORDS = [[48, 55, 64, 67], [43, 55, 62, 71], [45, 52, 60, 69], [41, 53, 60, 69]]  # C, G/B-ish, Am, F
ARP = [[72, 76, 79, 76], [71, 74, 79, 74], [69, 72, 76, 72], [69, 72, 77, 72]]
bar = 0; at = 0.0
while at < DUR - 1.0:
    k = bar % 4
    for j, m in enumerate(CHORDS[k]):
        pad(m, at, BAR + 1.8, 0.050 if j else 0.065, -0.5 + j / 3)
    if bar >= 2:  # arpeggio joins after the opening
        for b, m in enumerate(ARP[k]):
            pluck(m, at + b * 0.75 + 0.375 * (bar % 2), 0.030, 0.35 if b % 2 else -0.35)
    bar += 1; at += BAR

mix = np.stack([L, R], 1)
fade = np.minimum(np.minimum(t / 2.5, 1), np.clip((DUR - t) / 3.5, 0, 1))[:, None]
mix *= fade
# simple room: two quiet delayed copies
for d, g in ((0.11, 0.22), (0.23, 0.12)):
    k = int(d * SR); mix[k:] += g * mix[:-k][:, ::-1]
mix = mix / np.max(np.abs(mix)) * 10 ** (-32 / 20)  # peak -32 dBFS: barely audible background
with wave.open(OUT, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
print("music", OUT, DUR, "s")
