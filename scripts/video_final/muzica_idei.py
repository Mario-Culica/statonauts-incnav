"""Cinci variante de muzică originală (compuse algoritmic, fără material al altora) pentru videoclipul Statonauts.
Toate urmează aceeași poveste: zbor (0–23,9 s) → cortul 33 → motto (24,8 s) → cadru final (29,2–35,6 s).
Rulare: python muzica_idei.py <varianta 1–5> <iesire.wav>"""
import sys
import wave

import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100
DUR, T_TENT, T_TEXT, T_CARD = 35.63, 23.85, 24.75, 29.15
N = int(DUR * SR)
t = np.arange(N) / SR
VAR = int(sys.argv[1])
OUT = sys.argv[2]
rng = np.random.default_rng(100 + VAR)
L = np.zeros(N)
R = np.zeros(N)


# ---------------------------------------------------------------- instrumente
def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def lp(x, fc, o=2):
    return sosfilt(butter(o, fc, "low", fs=SR, output="sos"), x)


def hp(x, fc, o=2):
    return sosfilt(butter(o, fc, "high", fs=SR, output="sos"), x)


def bp(x, lo, hi, o=2):
    return sosfilt(butter(o, [lo, hi], "band", fs=SR, output="sos"), x)


def put(sig, pan=0.0, at=0.0):
    i = int(at * SR)
    if i >= N or i < 0:
        return
    sig = sig[: N - i]
    L[i:i + len(sig)] += sig * np.sqrt(0.5 * (1 - pan))
    R[i:i + len(sig)] += sig * np.sqrt(0.5 * (1 + pan))


def env(t0, t1, a, r):
    return np.clip((t - t0) / a, 0, 1) * np.clip((t1 - t) / r, 0, 1) * (t >= t0) * (t <= t1)


def saw_full(m, vib=5.0, depth=0.004):
    f = hz(m) * (1 + depth * np.sin(2 * np.pi * vib * t + rng.uniform(0, 6)))
    return 2 * ((np.cumsum(f) / SR) % 1) - 1


def bowed(m, t0, t1, amp, bright=1800, a=1.2, r=2.5, pan=0.0, vib=5.2, depth=0.004):
    put(amp * lp(saw_full(m, vib, depth), bright) * env(t0, t1, a, r), pan)


def choir(m, t0, t1, amp, vowel="a", pan=0.0, a=1.2):
    F = {"a": [(700, 1.0), (1220, 0.5), (2600, 0.22)], "o": [(500, 1.0), (900, 0.45), (2400, 0.15)],
         "u": [(320, 1.0), (800, 0.3), (2300, 0.1)]}[vowel]
    out = np.zeros(N)
    for det in (-0.1, 0.0, 0.09):
        src = saw_full(m + det, 5.6, 0.006) + 0.15 * rng.standard_normal(N)
        for fc, g in F:
            out += g * bp(src, fc * 0.85, fc * 1.15)
    put(amp * out / 3 * env(t0, t1, a, 3.0), pan)


def note_env(dur, a=0.005, d=4.0):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    return tt, np.clip(tt / a, 0, 1) * np.exp(-tt * d)


def pluck(m, at, amp, dur=2.5, pan=0.0, bright=0.5):
    """chitară: Karplus–Strong"""
    f = hz(m)
    p = int(SR / f)
    n = int(dur * SR)
    buf = rng.uniform(-1, 1, p)
    out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * (0.994 + 0.004 * bright)
    put(amp * out, pan, at)


def kick(at, amp, f0=55, decay=7.0, click=0.2):
    tt, e = note_env(1.2, 0.001, decay)
    f = f0 * (1 + 1.8 * np.exp(-tt * 22))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * e + click * lp(rng.standard_normal(len(tt)), 3000) * np.exp(-tt * 40)
    put(amp * s, rng.uniform(-0.1, 0.1), at)


def clap(at, amp, pan=0.0):
    tt, _ = note_env(0.5)
    s = np.zeros(len(tt))
    for k, dly in enumerate((0.0, 0.009, 0.018, 0.028)):  # mai multe palme, ușor decalate
        i = int(dly * SR)
        nn = len(tt) - i
        s[i:] += bp(rng.standard_normal(nn), 900, 3500) * np.exp(-np.arange(nn) / SR * (60 if k < 3 else 14))
    put(amp * s, pan, at)


def stomp(at, amp):
    tt, e = note_env(0.6, 0.001, 9)
    s = np.sin(2 * np.pi * np.cumsum(70 * (1 + 0.6 * np.exp(-tt * 25))) / SR) * e
    s += 0.5 * lp(rng.standard_normal(len(tt)), 700) * np.exp(-tt * 25)
    put(amp * s, rng.uniform(-0.3, 0.3), at)


def bell(at, amp, m=86, pan=0.2):
    tt, _ = note_env(5)
    s = sum(a * np.sin(2 * np.pi * hz(m) * r * tt) * np.exp(-tt * dk) for r, a, dk in [(1, 1, 0.9), (2.76, 0.5, 1.6), (5.4, 0.25, 2.6)])
    put(amp * s, pan, at)


def synth(m, at, dur, amp, cutoff=1800, pan=0.0, shape="saw"):
    tt, e = note_env(dur, 0.004, 3.5)
    f = hz(m)
    x = 2 * ((f * tt) % 1) - 1 if shape == "saw" else np.sign(np.sin(2 * np.pi * f * tt))
    x = x + 0.5 * (2 * ((f * 1.005 * tt) % 1) - 1)
    put(amp * lp(x, cutoff) * e, pan, at)


def whistle(m, at, dur, amp, pan=0.15):
    tt, _ = note_env(dur)
    e = np.clip(tt / 0.08, 0, 1) * np.clip((dur - tt) / 0.25, 0, 1)
    f = hz(m) * (1 + 0.012 * np.sin(2 * np.pi * 5.5 * tt) * np.clip(tt / 0.4, 0, 1))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.08 * bp(rng.standard_normal(len(tt)), hz(m) * 0.9, hz(m) * 1.1)
    put(amp * s * e, pan, at)


def riser(t0, t1, amp):
    e = env(t0, t1, t1 - t0, 0.03) ** 2
    put(amp * bp(rng.standard_normal(N), 900, 7000) * e)


def impact(at, amp):
    kick(at, amp, 38, 2.0, 0.6)
    n = int(2.5 * SR)
    put(0.25 * amp * lp(rng.standard_normal(n), 5000) * np.exp(-np.arange(n) / SR * 2), 0, at)


# ---------------------------------------------------------------- variantele
D_MIN = [(38, [50, 53, 57]), (34, [50, 53, 58]), (41, [48, 53, 57]), (36, [48, 52, 55])]   # Dm Bb F C
D_MAJ = (38, [50, 54, 57, 62])


def flight_chords(amp, bright, start=1.0, end=T_TENT + 0.3, a=1.5):
    seg = (end - start) / 4
    for i, (b, ns) in enumerate(D_MIN):
        t0, t1 = start + i * seg, start + (i + 1) * seg + 1.5
        bowed(b, t0, t1, amp * 1.4, bright * 0.5, a)
        for j, m in enumerate(ns):
            bowed(m, t0 + 0.2 * j, t1, amp, bright, a, pan=-0.5 + 0.5 * j)


def hope_chord(t0, amp, bright=2600):
    b, ns = D_MAJ
    bowed(b - 12, t0, DUR, amp * 1.3, 500, 1.5)
    bowed(b, t0, DUR, amp * 1.2, 900, 1.5)
    for j, m in enumerate(ns):
        bowed(m, t0 + 0.2 * j, DUR, amp, bright, 1.5, pan=-0.6 + 0.4 * j)


if VAR == 1:  # „Together”: imn de echipă, pași și palme ca o mulțime, cor la unison
    bpm = 84
    b = 60 / bpm
    flight_chords(0.035, 1300, 2.0)
    tb = 3.0
    k = 0
    while tb < T_TENT - 0.3:
        crowd = min(1.0, 0.2 + (tb - 3) / 16)
        stomp(tb, 0.5 * crowd)          # pas
        stomp(tb + b, 0.5 * crowd)      # pas
        if tb > 7:
            for c in range(1 + int(4 * crowd)):  # tot mai multe palme: oameni care se alătură
                clap(tb + 2 * b + rng.uniform(-0.012, 0.012), 0.16 * crowd, rng.uniform(-0.7, 0.7))
        tb += 3 * b
        k += 1
    riser(T_TENT - 3, T_TENT, 0.05)
    impact(T_TENT, 0.8)
    hope_chord(T_TEXT - 0.5, 0.06)
    for m, d, p in [(62, 0.0, -0.3), (66, 0.0, 0.3), (69, 0.0, 0.0), (74, 0.5, 0.0)]:
        choir(m, T_TEXT + d, DUR, 0.15, "o", p, a=0.6)
    for i in range(3):  # trei bătăi mari, împreună
        tb = T_TEXT + 1.2 + i * 2 * b * 3
        stomp(tb, 0.7); stomp(tb + b, 0.7); clap(tb + 2 * b, 0.35)
    bell(T_TEXT + 0.05, 0.06)

elif VAR == 2:  # „Cello”: violoncel solo, apoi corzile, fără tobe
    bowed(26, 0.5, T_TENT + 1.0, 0.08, 400, 3.0)
    MEL = [(2.0, 57, 2.4), (4.6, 55, 1.2), (5.9, 53, 1.2), (7.2, 52, 2.6), (10.2, 50, 1.4), (11.7, 53, 1.4),
           (13.2, 57, 1.4), (14.7, 62, 3.2), (18.3, 60, 1.2), (19.6, 58, 1.2), (20.9, 57, 2.8)]
    for st, m, d in MEL:
        bowed(m - 12, st, st + d + 0.6, 0.2, 1500, 0.35, 0.8, -0.1, 5.0, 0.007)
    flight_chords(0.03, 1200, 9.0)   # corzile se alătură la jumătatea zborului
    hope_chord(T_TENT + 0.4, 0.075, 2400)
    for st, m, d in [(T_TEXT + 0.6, 62, 2.6), (T_TEXT + 3.4, 66, 1.6), (T_TEXT + 5.1, 69, 4.0)]:
        bowed(m, st, min(DUR, st + d + 1.0), 0.17, 2600, 0.5, 1.2, 0.1, 5.4, 0.007)
    bell(T_TEXT + 0.05, 0.04)

elif VAR == 3:  # „Data pulse”: arpegiu electronic ca un flux de date
    bpm = 112
    s16 = 60 / bpm / 4
    put(0.09 * np.sin(2 * np.pi * hz(26) * t) * env(0, T_TENT + 0.2, 3, 0.4))
    tb, k = 1.0, 0
    while tb < T_TENT - 0.1:
        ch = D_MIN[int((tb - 1.0) / (s16 * 32)) % 4]
        notes = [ch[1][0], ch[1][1], ch[1][2], ch[1][1] + 12]
        grow = min(1.0, 0.25 + (tb - 1) / 16)
        synth(notes[k % 4] + (12 if k % 16 >= 8 and tb > 10 else 0), tb, s16 * 0.95, 0.07 * grow, 700 + 3300 * grow, (-0.5 if k % 2 else 0.5))
        if k % 8 == 0:
            synth(ch[0], tb, s16 * 7, 0.12 * grow, 380, 0.0)
        if tb > 9 and k % 4 == 0:
            kick(tb, 0.35 * grow, 50, 9, 0.1)
        tb += s16
        k += 1
    riser(T_TENT - 4, T_TENT, 0.06)
    impact(T_TENT, 0.7)
    hope_chord(T_TEXT - 0.4, 0.05, 3200)
    for st, m, d in [(T_TEXT + 0.3, 74, 1.4), (T_TEXT + 1.8, 78, 1.4), (T_TEXT + 3.3, 81, 2.2), (T_TEXT + 5.8, 78, 1.4), (T_TEXT + 7.3, 74, 3.2)]:
        synth(m, st, d + 0.8, 0.11, 2600, 0.15)
    tb = T_TEXT
    while tb < DUR - 3:
        synth(D_MAJ[1][len(str(round(tb * 10))) % 4] + 12, tb, s16 * 0.9, 0.035, 2400, rng.uniform(-0.6, 0.6))
        tb += s16 * 2
    bell(T_TEXT + 0.05, 0.05)

elif VAR == 4:  # „Hope”: chitară ciupită, palme, fluierat
    bpm = 92
    e8 = 60 / bpm / 2
    pattern = [0, 2, 1, 2, 3, 2, 1, 2]
    tb, k = 1.5, 0
    while tb < T_TENT - 0.2:
        b, ns = D_MIN[int((tb - 1.5) / (e8 * 16)) % 4]
        chord = [b + 12] + ns
        pluck(chord[pattern[k % 8]], tb, 0.22, 2.0, rng.uniform(-0.3, 0.3))
        if tb > 8 and k % 8 in (2, 6):
            clap(tb, 0.12 + 0.1 * min(1, (tb - 8) / 10), rng.uniform(-0.5, 0.5))
        tb += e8
        k += 1
    for st, m, d in [(9.0, 69, 0.9), (10.0, 67, 0.4), (10.5, 65, 0.9), (11.5, 64, 1.6), (14.2, 65, 0.9),
                     (15.2, 67, 0.9), (16.2, 69, 1.8), (19.0, 72, 0.9), (20.0, 70, 0.4), (20.5, 69, 2.2)]:
        whistle(m, st, d, 0.08)
    pluck(38, T_TENT, 0.4, 3.0)
    hope_chord(T_TEXT - 0.4, 0.045, 2200)
    tb, k = T_TEXT + 0.2, 0
    while tb < DUR - 2.5:
        chord = [50, 54, 57, 62]
        pluck(chord[pattern[k % 8]] + 12, tb, 0.18, 2.0, rng.uniform(-0.3, 0.3))
        if k % 8 in (2, 6):
            clap(tb, 0.16, rng.uniform(-0.5, 0.5))
        tb += e8
        k += 1
    for st, m, d in [(T_TEXT + 0.8, 74, 1.6), (T_TEXT + 2.6, 73, 0.9), (T_TEXT + 3.6, 71, 0.9), (T_TEXT + 4.6, 69, 2.6)]:
        whistle(m, st, d, 0.09)
    bell(T_TEXT + 0.05, 0.05)

elif VAR == 5:  # „Epic”: alămuri grave, tobe mari, cor ritmic, final grandios
    bpm = 100
    b = 60 / bpm
    tb, k = 1.0, 0
    while tb < T_TENT - 0.2:
        ch = D_MIN[int((tb - 1.0) / (b * 8)) % 4]
        grow = min(1.0, 0.3 + (tb - 1) / 15)
        for m in (ch[0], ch[0] + 12):  # ostinato de alămuri
            x = lp(saw_full(m, 4, 0.002), 500 + 1400 * grow)[int(tb * SR):int((tb + b * 0.45) * SR)]
            put(0.12 * grow * x * np.clip(np.arange(len(x)) / (0.02 * SR), 0, 1), 0.0, tb)
        if k % 2 == 0:
            kick(tb, 0.55 * grow, 48, 4.5, 0.3)
        if tb > 12 and k % 2 == 1:
            kick(tb, 0.3 * grow, 75, 8, 0.4)
        tb += b / 2 if tb > 16 else b
        k += 1
    for i, st in enumerate(np.arange(12.0, T_TENT - 0.5, 2 * b)):  # cor ritmic, scurt
        choir(D_MIN[i % 4][1][0] + 12, st, st + b * 1.2, 0.07, "a", 0.0, a=0.05)
    riser(T_TENT - 4, T_TENT, 0.08)
    impact(T_TENT, 1.2)
    hope_chord(T_TEXT - 0.5, 0.08, 3000)
    for m, p in [(50, -0.3), (54, 0.3), (57, 0.0), (62, 0.1)]:
        bowed(m, T_TEXT, DUR, 0.06, 2600, 1.6, 3, p)  # alămuri deschise
    for m, d in [(62, 0.0), (66, 0.3), (69, 0.6), (74, 1.2), (78, 2.4)]:
        choir(m, T_TEXT + d, DUR, 0.15, "a", rng.uniform(-0.3, 0.3), a=0.8)
    for i in range(5):
        kick(T_TEXT + 1.0 + i * 2 * b, 0.7 - 0.1 * i, 42, 3.5, 0.3)
    bell(T_TEXT + 0.05, 0.08)
    bell(T_TEXT + 0.6, 0.05, 81)

elif VAR == 6:  # „Data pulse” cu final care evoluează: pulsul trece în major, progresie D–A–Bm–G, melodie, rezolvare
    bpm = 112
    s16 = 60 / bpm / 4
    bar = s16 * 16
    put(0.09 * np.sin(2 * np.pi * hz(26) * t) * env(0, T_TENT + 0.2, 3, 0.4))
    tb, k = 1.0, 0
    while tb < T_TENT - 0.1:  # zborul: identic cu varianta 3
        ch = D_MIN[int((tb - 1.0) / (s16 * 32)) % 4]
        notes = [ch[1][0], ch[1][1], ch[1][2], ch[1][1] + 12]
        grow = min(1.0, 0.25 + (tb - 1) / 16)
        synth(notes[k % 4] + (12 if k % 16 >= 8 and tb > 10 else 0), tb, s16 * 0.95, 0.07 * grow, 700 + 3300 * grow, (-0.5 if k % 2 else 0.5))
        if k % 8 == 0:
            synth(ch[0], tb, s16 * 7, 0.12 * grow, 380, 0.0)
        if tb > 9 and k % 4 == 0:
            kick(tb, 0.35 * grow, 50, 9, 0.1)
        tb += s16
        k += 1
    riser(T_TENT - 4, T_TENT, 0.06)
    impact(T_TENT, 0.7)
    # finalul: progresie majoră care merge înainte (D – A – Bm – G), apoi rezolvare pe D
    PROG = [(38, [50, 54, 57]), (45, [49, 52, 57]), (43, [50, 55, 59]), (47, [50, 54, 59])]  # D – A – G (– Bm)
    T0 = T_TEXT - 0.35
    n_bars = int((DUR - 3.2 - T0) / bar)      # barele care încap până la acordul final
    tb, k = T0, 0
    end_prog = T0 + n_bars * bar
    while tb < end_prog - 1e-6:
        bi = int((tb - T0 + 1e-9) / bar)
        b, ns = PROG[bi % 4]
        arp = [ns[0], ns[1], ns[2], ns[1] + 12]
        lift = min(1.0, 0.6 + (tb - T0) / 8)
        synth(arp[k % 4] + 12 * (k % 16 >= 8), tb, s16 * 0.95, 0.06 * lift, 2600 + 1400 * lift, (-0.5 if k % 2 else 0.5))
        if k % 8 == 0:
            synth(b, tb, s16 * 7.5, 0.14, 420, 0.0)
            synth(b - 12, tb, s16 * 7.5, 0.10, 220, 0.0)
        if k % 16 == 0:
            for j, m in enumerate(ns):  # acordul, cald, pe toată bara
                bowed(m, tb, tb + bar + 0.6, 0.045, 2400, 0.25, 0.6, -0.5 + 0.5 * j)
        if k % 4 == 0:
            kick(tb, 0.38, 50, 9, 0.12)
        if k % 8 == 4:
            clap(tb, 0.10, rng.uniform(-0.3, 0.3))
        tb += s16
        k += 1
    # melodia: același motiv ca arpegiul din zbor, acum în major, urcă și se întoarce acasă
    MEL = [(0, 0, 74, 3), (0, 4, 76, 2), (0, 6, 78, 2), (0, 8, 81, 6),  # pe D
           (1, 0, 81, 3), (1, 4, 78, 2), (1, 6, 76, 2), (1, 8, 73, 6),
           (2, 0, 74, 3), (2, 4, 79, 2), (2, 6, 81, 2), (2, 8, 83, 6),  # pe G: urcă spre si
           (3, 0, 81, 3), (3, 4, 79, 2), (3, 6, 78, 2), (3, 8, 76, 6)]
    for bi, st16, m, d16 in MEL:
        if bi < n_bars:
            synth(m, T0 + bi * bar + st16 * s16 + 0.5 * s16, d16 * s16 + 0.35, 0.12, 3000, 0.15)
    # rezolvarea: ritmul se rărește, acord de re major ținut, clopoțel
    TR = end_prog
    for j, m in enumerate([26, 38, 50, 54, 57, 62, 66]):
        bowed(m, TR, DUR, 0.06 if m > 45 else 0.1, 2600, 0.4, 3.0, -0.6 + 0.2 * j)
    synth(74, TR + 0.05, 3.0, 0.12, 3000, 0.15)
    for i, dt in enumerate([0.0, 0.55, 1.25]):  # trei note care încetinesc, ca un ultim pas
        synth([62, 66, 69][i] + 12, TR + dt, 1.6, 0.06, 2600, (-0.4, 0.4, 0.0)[i])
    kick(TR, 0.5, 45, 4, 0.2)
    bell(TR + 0.05, 0.07)
    bell(T_TEXT + 0.05, 0.05)

elif VAR in (7, 8, 9, 10, 11):  # „Data pulse”: același zbor, cinci finaluri diferite
    bpm = 112
    s16 = 60 / bpm / 4
    put(0.09 * np.sin(2 * np.pi * hz(26) * t) * env(0, T_TENT + 0.2, 3, 0.4))
    tb, k = 1.0, 0
    while tb < T_TENT - 0.1:
        ch = D_MIN[int((tb - 1.0) / (s16 * 32)) % 4]
        notes = [ch[1][0], ch[1][1], ch[1][2], ch[1][1] + 12]
        grow = min(1.0, 0.25 + (tb - 1) / 16)
        synth(notes[k % 4] + (12 if k % 16 >= 8 and tb > 10 else 0), tb, s16 * 0.95, 0.07 * grow, 700 + 3300 * grow, (-0.5 if k % 2 else 0.5))
        if k % 8 == 0:
            synth(ch[0], tb, s16 * 7, 0.12 * grow, 380, 0.0)
        if tb > 9 and k % 4 == 0:
            kick(tb, 0.35 * grow, 50, 9, 0.1)
        tb += s16
        k += 1
    riser(T_TENT - 4, T_TENT, 0.06)
    DM = [50, 54, 57, 62]

    if VAR == 7:  # A · Heartbeat: pulsul încetinește până devine bătaie de inimă
        impact(T_TENT, 0.45)
        tb, step, k = T_TENT, s16, 0
        while tb < DUR - 3.5:
            synth(DM[k % 4] + 12, tb, min(step * 0.95, 0.6), 0.05 * max(0.25, 1 - (tb - T_TENT) / 9), 2200, (-0.4 if k % 2 else 0.4))
            step *= 1.16  # fiecare notă vine mai târziu: pulsul se liniștește
            tb += step
            k += 1
        hb = T_TEXT + 0.5
        while hb < DUR - 2.0:  # bătaia de inimă: dublă, rară
            kick(hb, 0.45, 48, 10, 0.05); kick(hb + 0.26, 0.28, 48, 11, 0.04)
            hb += 1.05
        for j, m in enumerate([38, 50, 54, 57]):
            bowed(m, T_TEXT - 0.2, DUR, 0.05 if m > 45 else 0.09, 1400, 2.5, 3.0, -0.4 + 0.3 * j)
        bell(T_TEXT + 0.05, 0.04)

    elif VAR == 8:  # B · Choir: corul urcă, arpegiul revine ca un ecou la sfârșit
        impact(T_TENT, 0.6)
        for j, m in enumerate([26, 38, 50, 54, 57]):
            bowed(m, T_TENT + 0.4, DUR, 0.06 if m > 45 else 0.1, 2000, 2.0, 3.0, -0.5 + 0.25 * j)
        for m, d, p in [(62, 0.0, -0.3), (66, 0.7, 0.3), (69, 1.6, 0.0), (74, 3.0, 0.1)]:
            choir(m, T_TEXT + d, DUR, 0.13, "a" if m < 70 else "o", p, a=1.8)
        tb, k = T_CARD + 0.4, 0
        while tb < DUR - 2.0:  # ecoul pulsului de date, filtrat, în major
            synth(DM[k % 4] + 24, tb, s16 * 0.9, 0.03, 1400, (-0.6 if k % 2 else 0.6))
            tb += s16 * 2
            k += 1
        bell(T_TEXT + 0.05, 0.06)

    elif VAR == 9:  # C · Drop: energie maximă, tobă pe fiecare timp, acorduri ample, melodie
        impact(T_TENT, 0.9)
        PROG = [(38, [50, 54, 57]), (47, [50, 54, 59]), (43, [50, 55, 59]), (45, [49, 52, 57])]  # D Bm G A
        bar = s16 * 16
        tb, k = T_TEXT - 0.35, 0
        T_END = DUR - 2.6
        while tb < T_END:
            b, ns = PROG[int((tb - (T_TEXT - 0.35)) / bar) % 4]
            if k % 4 == 0:
                kick(tb, 0.6, 50, 7, 0.25)
            if k % 8 == 4:
                clap(tb, 0.18, 0.0)
            if k % 2 == 1:  # „pompare”: acordurile pe contratimp
                for j, m in enumerate(ns + [ns[0] + 12]):
                    synth(m, tb, s16 * 1.6, 0.035, 3800, -0.6 + 0.4 * j)
            if k % 8 == 0:
                synth(b, tb, s16 * 7, 0.16, 500); synth(b - 12, tb, s16 * 7, 0.1, 250)
            synth(ns[k % 3] + 24, tb, s16 * 0.8, 0.025, 4000, (-0.5 if k % 2 else 0.5))
            tb += s16
            k += 1
        for st, m, d in [(0, 74, 2), (2, 76, 2), (4, 78, 4), (8, 81, 6), (16, 79, 2), (18, 78, 2), (20, 76, 4), (24, 74, 6),
                         (32, 74, 2), (34, 76, 2), (36, 78, 4), (40, 83, 8)]:
            at = T_TEXT - 0.35 + st * s16
            if at < T_END:
                synth(m, at, d * s16 + 0.2, 0.11, 3400, 0.1, "sq")
        kick(T_END, 0.7, 42, 3, 0.4)
        for j, m in enumerate([26, 38, 50, 54, 57, 62]):
            bowed(m, T_END, DUR, 0.05 if m > 45 else 0.09, 2800, 0.1, 2.4, -0.5 + 0.2 * j)
        bell(T_END + 0.05, 0.07)

    elif VAR == 10:  # D · Music box: clopoței, lent, în major
        impact(T_TENT, 0.4)
        def tine(m, at, amp, pan):
            tt, e = note_env(2.8, 0.002, 2.2)
            s_ = (np.sin(2 * np.pi * hz(m) * tt) + 0.35 * np.sin(2 * np.pi * hz(m) * 4.0 * tt) * np.exp(-tt * 6)) * e
            put(amp * s_, pan, at)
        box = [74, 78, 81, 78, 86, 81, 78, 74, 76, 79, 83, 79, 81, 78, 74, 69, 74, 78, 81, 86]
        tb, k = T_TEXT - 0.2, 0
        while tb < DUR - 3.0 and k < len(box):
            tine(box[k], tb, 0.13, rng.uniform(-0.4, 0.4))
            tb += 60 / 76 / 2  # mai rar decât pulsul: cutia muzicală
            k += 1
        for j, m in enumerate([38, 50, 54, 57]):
            bowed(m, T_TEXT, DUR, 0.04 if m > 45 else 0.07, 1300, 2.5, 3.0, -0.4 + 0.3 * j)
        tine(74, DUR - 3.0, 0.14, 0.0); tine(62, DUR - 3.0, 0.1, 0.0)

    elif VAR == 11:  # E · Counting: tăcere, apoi note rare care cad una câte una și se strâng într-un acord
        impact(T_TENT, 0.75)
        T0 = T_TENT + 1.6   # o secundă și jumătate de liniște
        seq = [62, 66, 69, 74, 69, 66, 62, 57, 62, 66, 69, 74, 78]
        tb = T0
        for i, m in enumerate(seq):
            synth(m, tb, 2.2, 0.16, 2600, -0.6 + 1.2 * (i % 5) / 4)
            tb += max(0.32, 0.62 - 0.025 * i)  # notele se apropie: tot mai mulți, împreună
        for j, m in enumerate([26, 38, 50, 54, 57, 62, 66]):
            bowed(m, tb, DUR, 0.06 if m > 45 else 0.1, 2400, 0.8, 3.0, -0.6 + 0.2 * j)
        for m in DM:  # toate odată: acordul strâns
            synth(m + 12, tb, 3.0, 0.05, 2600, 0.0)
        kick(tb, 0.5, 44, 4, 0.2)
        bell(tb + 0.05, 0.07)

# ---------------------------------------------------------------- spațiu, volum, export
ir_len = int(3.2 * SR)
ir = lp(rng.standard_normal(ir_len) * np.exp(-np.arange(ir_len) / SR * 1.8), 7000)
ir[0] = 0
ir /= np.sqrt((ir ** 2).sum())


def reverb(x, wet):
    nfft = 1 << (len(x) + ir_len - 1).bit_length()
    y = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)[: len(x)]
    return (1 - wet * 0.4) * x + wet * y


WET = {1: 0.35, 2: 0.6, 3: 0.35, 4: 0.3, 5: 0.45, 6: 0.38, 7: 0.45, 8: 0.55, 9: 0.32, 10: 0.5, 11: 0.55}[VAR]
L, R = reverb(L, WET), reverb(R, WET)
L, R = hp(L, 30), hp(R, 30)
peak = max(np.abs(L).max(), np.abs(R).max())
L, R = np.tanh(1.5 * L / peak) / np.tanh(1.5), np.tanh(1.5 * R / peak) / np.tanh(1.5)
fade = np.clip(t / 1.0, 0, 1) * np.clip((DUR - t) / 3.5, 0, 1)
st = np.stack([L * fade, R * fade], 1)
st = st / np.abs(st).max() * 0.92
with wave.open(OUT, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print("varianta", VAR, "scrisă:", OUT)
