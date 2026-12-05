"""LF-15 per-act audio (copied from LF-07 audio2.py): original procedural score (no samples, nothing licensed) + scratch VO + SFX.
Score: 100 BPM, D minor. Layered kick/snare/hats, sidechained sub bass and pads, a recurring 4-note motif,
risers into chapter cards, stop-time drops before every big hit, VO ducking. Usage: audio2.py <act> (from the work dir)."""
import json, re, sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
import os
act = int(sys.argv[1]); VERT = os.environ.get("VERT") == "1"; D = f"act{act}v" if VERT else f"act{act}"; VO = "vov" if VERT else "vo"
tm = json.load(open(f"{D}/timing.json")); S = json.load(open(f"{VO}/act{act}.json"))
TOTAL = tm["total"]; B = tm["B"]
SR = 48000; N = int((TOTAL + 0.5) * SR); rng = np.random.default_rng(act * 31 + 5)
def lp(x, f, o=4): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
def tt(d): return np.arange(int(d * SR)) / SR
def add(buf, x, t, g=1.0):
    s = int(t * SR); e = min(len(buf), s + len(x))
    if 0 <= s < len(buf) and e > s: buf[s:e] += g * x[:e - s]
NOTE = {n: 440 * 2 ** ((i - 9) / 12) for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}
def hz(n): m = re.match(r"([A-G]#?)(-?\d)", n); return NOTE[m.group(1)] * 2 ** (int(m.group(2)) - 4)
CH = {"Dm": ["D3", "F3", "A3", "D4"], "Bb": ["A#2", "D3", "F3", "A#3"], "F": ["F2", "A2", "C3", "F3"], "C": ["C3", "E3", "G3", "C4"],
      "Gm": ["G2", "A#2", "D3", "G3"], "Am": ["A2", "C3", "E3", "A3"]}
ROOT = {"Dm": "D1", "Bb": "A#0", "F": "F1", "C": "C1", "Gm": "G1", "Am": "A1"}
# ---- instruments
def kick(g=1.0):
    t = tt(0.45); f = 45 + 110 * np.exp(-t * 38); body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
    click = hp(rng.normal(0, 1, len(t)), 3000) * np.exp(-t * 300) * 0.4
    return g * np.tanh(1.6 * (body + click))
def snare(g=0.5):
    t = tt(0.3); n = bp(rng.normal(0, 1, len(t)), 1500, 9000) * np.exp(-t * 18)
    tone = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30)
    return g * (0.8 * n + 0.6 * tone)
def hat(g=0.12, open_=False):
    t = tt(0.25 if open_ else 0.06); return g * hp(rng.normal(0, 1, len(t)), 8000) * np.exp(-t * (14 if open_ else 70))
def crash(g=0.25):
    t = tt(2.5); return g * hp(rng.normal(0, 1, len(t)), 4500) * np.exp(-t * 1.8)
def sub(n, d):
    t = tt(d); f = hz(n); x = np.sin(2 * np.pi * f * t) + 0.35 * np.tanh(3 * np.sin(2 * np.pi * f * 2 * t))
    env = np.minimum(1, t / 0.01) * np.exp(-t * 1.5); return lp(x * env, 600)
def pad(ch, d, br):
    t = tt(d); o = np.zeros(len(t))
    for n in CH[ch]:
        for det in (-0.006, 0, 0.006):
            f = hz(n) * (1 + det); ph = rng.uniform(0, 6.28)
            saw = sum(np.sin(2 * np.pi * f * h * t + ph * h) / h for h in range(1, 10))
            o += saw
    o = lp(o, br); a = int(0.3 * SR); o[:a] *= np.linspace(0, 1, a); o[-a:] *= np.linspace(1, 0, a); return o / 12
def keys(n, g=0.3, d=1.8):  # soft piano-ish tone
    t = tt(d); f = hz(n); x = sum(np.sin(2 * np.pi * f * h * t) * np.exp(-t * (2.2 + h * 1.3)) / h ** 1.4 for h in range(1, 7))
    return g * x * np.minimum(1, t / 0.004)
def pluck(n, g=0.25):
    t = tt(0.9); f = hz(n); x = np.sign(np.sin(2 * np.pi * f * t)) * 0.5 + np.sin(2 * np.pi * f * 2 * t) * 0.5
    return g * lp(x * np.exp(-t * 6), 2600)
def riser(d, g=0.35):
    t = tt(d); n = hp(rng.normal(0, 1, len(t)), 2500) * 0.6
    swell = np.sin(2 * np.pi * np.cumsum(180 + 900 * (t / d) ** 2) / SR) * 0.3
    return g * (n + swell) * (t / d) ** 2.2
def boom(g=0.8):
    t = tt(1.6); f = 30 + 70 * np.exp(-t * 6); return g * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2)
# ---- arrangement
BPM = 100; beat = 60 / BPM; bar = 4 * beat
MOOD = dict(c_hook="drive", c_loop="tense", c_title="swell",
            a1card="hit", a1wool="sparse", a1move="build", a1obj="tense", a1hook="tense",
            a2card="hit", a2war="sparse", a2exp="build", a2vote="drive", a2why="tense", a2back="lift", a2hook="tense",
            a3card="hit", a3war="sparse", a3_71="lift", a3_91="drive", a3_01="tense", a3_04="lift", a3_17="drive", a3_now="build",
            a3num="drive", a3verdict="swell", a3cta="warm", p_tail="warm")
PROG = {"drive": ["Dm", "Bb", "F", "C"], "tense": ["Dm", "Dm", "Bb", "Am"], "build": ["Gm", "Bb", "F", "C"], "lift": ["Bb", "F", "C", "Dm"],
        "warm": ["F", "C", "Dm", "Bb"], "sparse": ["Dm", "Am", "Bb", "Am"], "swell": ["Bb", "C", "Dm", "Dm"], "hit": ["Dm", "Dm", "Dm", "Dm"]}
MOTIF = ["D4", "F4", "A4", "G4", "F4", "E4", "D4", "A3"]
def mood_at(t):
    m = "tense"
    for k, (a, d) in B.items():
        if a <= t < a + d: m = MOOD.get(k, "tense")
    return m
drums = np.zeros(N); bass = np.zeros(N); pads = np.zeros(N); lead = np.zeros(N); fxm = np.zeros(N); kicks = []
t = 0.0; k = 0
while t < TOTAL:
    m = mood_at(t + 0.01); ch = PROG[m][k % 4]
    br = dict(drive=2200, tense=1300, build=1800, lift=3200, warm=2600, sparse=900, swell=3500, hit=700)[m]
    add(pads, pad(ch, bar + 0.4, br), t, 0.9 if m != "sparse" else 0.6)
    for j in range(4):
        tb = t + j * beat
        full = m in ("drive", "lift", "build")
        if m in ("drive", "lift", "build", "tense", "swell") or (m == "warm" and j % 2 == 0):
            if not (m == "tense" and j % 2): add(drums, kick(0.9 if full else 0.65), tb); kicks.append(tb)
        if full and j in (1, 3): add(drums, snare(0.55), tb)
        if m == "tense" and j == 3: add(drums, snare(0.3), tb)
        if full:
            for h in range(4): add(drums, hat(0.14 if h % 2 == 0 else 0.08, open_=(h == 2 and j == 3)), tb + h * beat / 4)
        elif m in ("tense", "swell", "warm"): add(drums, hat(0.08), tb + beat / 2)
        if m not in ("sparse", "hit"):
            for h in (0, 0.5) if full else (0,):
                add(bass, sub(ROOT[ch], beat * (0.48 if full else 0.95)), tb + h * beat, 0.9)
        if m in ("lift", "drive") and k % 2 == 0:
            for q in range(2): add(lead, pluck(MOTIF[(j * 2 + q) % 8], 0.22), tb + q * beat / 2)
        if m in ("sparse", "warm", "tense") and j in (0, 2):
            add(lead, keys(CH[ch][1 + (j // 2 + k) % 3], 0.28), tb)
    if m in ("drive", "lift") and k % 4 == 0: add(drums, crash(0.18), t)
    t += bar; k += 1
# risers into chapter cards + boom on the card; crash at each new beat
for kname, (a, d) in B.items():
    if MOOD.get(kname) == "hit" or kname in ("c_title", "a3verdict"):
        if a > 2.5: add(fxm, riser(2.2), a - 2.2)
        add(fxm, boom(0.9), a + 0.25); add(drums, crash(0.3), a + 0.25)
    elif a > 0.5: add(drums, crash(0.12), a)
# stop-time: carve the music out just before each big hit, then hit hard
gate = np.ones(N)
for name, at, vol in tm["sfx"]:
    if name in ("impact-bass-2",) or (name == "impact-bass-1" and vol >= 0.45):
        s0 = int((at - 0.32) * SR); s1 = int(at * SR)
        if s0 > 0:
            gate[s0:s1] = np.minimum(gate[s0:s1], np.linspace(1, 0.08, s1 - s0)); r = int(0.25 * SR)
            gate[s1:s1 + r] = np.minimum(gate[s1:s1 + r], np.linspace(0.5, 1, len(gate[s1:s1 + r])))
        add(fxm, boom(0.45), at)
# sidechain pump on pads + bass from kicks
pump = np.ones(N)
for kt in kicks:
    s0 = int(kt * SR); r = int(0.28 * SR); e = min(N, s0 + r)
    if s0 < N: pump[s0:e] = np.minimum(pump[s0:e], 0.35 + 0.65 * (np.arange(e - s0) / r) ** 0.6)
def norm(x): return x / max(1e-9, np.abs(x).max())
mus = norm(drums) * 0.55 + norm(bass) * pump * 0.45 + norm(pads) * pump * 0.42 + norm(lead) * 0.32 + norm(fxm) * 0.4
mus *= gate
a = int(0.03 * SR); mus[:a] *= np.linspace(0, 1, a); a = int(1.5 * SR); mus[-a:] *= np.linspace(1, 0, a)
mus = np.tanh(1.3 * mus / max(1e-9, np.abs(mus).max())) / np.tanh(1.3)
st = np.stack([mus + 0.08 * np.roll(norm(pads), 400) * pump, mus + 0.08 * np.roll(norm(pads), -400) * pump], 1); st /= np.abs(st).max()
# VO
vo = np.zeros(N)
for p in S:
    x, sr = sf.read(f"{VO}/p{p['i']:03d}.wav"); x = x if x.ndim == 1 else x.mean(1)
    add(vo, resample_poly(x, 2, 1) if sr == 24000 else x, p["start"])
def ma(x, w):
    c = np.cumsum(np.concatenate([[0.0], x])); y = (c[w:] - c[:-w]) / w
    return np.concatenate([np.full(w // 2, y[0]), y, np.full(len(x) - len(y) - w // 2, y[-1])])
env = ma(np.abs(vo), int(0.12 * SR)); env = np.clip(env / (env.max() * 0.2), 0, 1); env = ma(env, int(0.18 * SR))
st = st * (1 - 0.72 * env)[:, None] * 0.42
fx = np.zeros((N, 2))
for name, at, vol in tm["sfx"]:
    x, sr = sf.read(f"sfx/{name}.wav"); x = x if x.ndim == 2 else np.stack([x, x], 1)
    if sr != SR: x = resample_poly(x, SR, sr, axis=0)
    s0 = int(at * SR); e = min(N, s0 + len(x))
    if 0 <= s0 < N: fx[s0:e] += vol * x[:e - s0]
mix = st + fx * 0.75 + np.stack([vo, vo], 1) * 0.95
mix /= max(1.0, np.abs(mix).max() / 0.97)
sf.write(f"{D}/mix.wav", mix[:int(TOTAL * SR)], SR, subtype="PCM_16"); print("act", act, TOTAL)
