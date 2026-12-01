"""Per-act audio: scratch VO + SFX + original procedural score (ducked). Usage: audio.py <act>"""
import json, re, sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
act = int(sys.argv[1]); tm = json.load(open(f"act{act}/timing.json")); S = json.load(open(f"vo/act{act}.json"))
TOTAL = tm["total"]; B = tm["B"]
SR = 48000; N = int((TOTAL + 0.5) * SR); rng = np.random.default_rng(act * 17)
def lp(x, f, o=4): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def t_(d): return np.arange(int(d * SR)) / SR
def add(b, x, t, g=1.0):
    s = int(t * SR); e = min(len(b), s + len(x))
    if 0 <= s < len(b): b[s:e] += g * x[:e - s]
NOTE = {n: 440 * 2 ** ((i - 9) / 12) for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}
def hz(n): m = re.match(r"([A-G]#?)(\d)", n); return NOTE[m.group(1)] * 2 ** (int(m.group(2)) - 4)
CH = {"Dm": ["D2", "A2", "D3", "F3", "A3"], "Bb": ["A#1", "F2", "A#2", "D3", "F3"], "F": ["F2", "C3", "F3", "A3"], "Am": ["A1", "E2", "A2", "C3", "E3"],
      "Gm": ["G1", "D2", "G2", "A#2", "D3"], "C": ["C2", "G2", "C3", "E3", "G3"]}
def pad(ch, d, br=1600):
    tt = t_(d); o = np.zeros(len(tt))
    for n in CH[ch]:
        for det in (-.004, 0, .004):
            f = hz(n) * (1 + det); ph = rng.uniform(0, 6.28)
            for h in range(1, 8): o += np.sin(2 * np.pi * f * h * tt + ph * h) / h ** 1.7
    o = lp(o, br); a = int(.2 * SR); o[:a] *= np.linspace(0, 1, a); o[-a:] *= np.linspace(1, 0, a); return o
def kick(g=1): tt = t_(.4); f = 42 + 60 * np.exp(-tt * 30); return g * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 8)
def hat(g=.12): return g * hp(rng.normal(0, 1, int(.05 * SR)), 7000) * np.exp(-t_(.05) * 80)
def clap(g=.3): return g * hp(rng.normal(0, 1, int(.18 * SR)), 1200) * np.exp(-t_(.18) * 25)
def bass(n, d): tt = t_(d); f = hz(n) / 2; return lp(np.tanh(2 * np.sin(2 * np.pi * f * tt)) * np.exp(-tt * 2.5), 400)
def pluck(n, g=.25): tt = t_(1.6); f = hz(n) * 2; return g * lp(np.sin(2 * np.pi * f * tt) * np.exp(-tt * 3) + .3 * np.sin(4 * np.pi * f * tt) * np.exp(-tt * 5), 3000)
MOOD = {1: dict(a1card="tense", a1sys="tense", a1east="tense", a1quota="tense", a1meet="warm", a1cut="drive", a1dunk="drive", a1law="build", a1path="build", a1fall="sparse", a1empty="sparse"),
        2: dict(a2card="lift", a2two="lift", a2lock="drive", a2ajax="drive", a2davids="drive", a2kane="drive", a2macca="lift", a2phrase="lift", a2chelsea="drive", a2chart="drive", a2agent="tense", a2money="tense"),
        3: dict(a3card="tense", a3win="drive", a3lose="drive", a3study="tense", a3uefa="tense", a3last="sparse", a3cash="sparse", a3shirt="sparse", a3lille="sparse", a3dark="drone", a3quote1="sparse", a3quote2="warm", a3fifpro="tense", a3misson="sparse", a3para="build", a3end="swell", o_nap="lift", o_cta="warm")}[act]
def mood_at(t):
    m = "tense"
    for k, (a, d) in B.items():
        if a <= t < a + d: m = MOOD[k]
    return m
BPM = 84; beat = 60 / BPM; bar = 4 * beat
pads = np.zeros(N); drums = np.zeros(N); bs = np.zeros(N); pl = np.zeros(N)
PROG = {"tense": ["Dm", "Bb", "Dm", "Am"], "drive": ["Dm", "Bb", "F", "C"], "build": ["Gm", "Bb", "F", "Dm"], "lift": ["Bb", "F", "C", "Dm"], "warm": ["F", "C", "Dm", "Bb"],
        "sparse": ["Dm", "Am", "Bb", "Am"], "drone": ["Dm", "Dm", "Am", "Dm"], "swell": ["Bb", "C", "Dm", "Dm"]}
t = 0.0; k = 0
while t < TOTAL:
    m = mood_at(t + 0.01); ch = PROG[m][k % 4]
    br = {"sparse": 700, "drone": 500, "tense": 1100, "build": 1600, "drive": 1500, "lift": 2400, "warm": 2000, "swell": 3000}[m]
    add(pads, pad(ch, bar + 0.3, br), t, 0.55 if m not in ("drone",) else 0.4)
    for j in range(4):
        tb = t + j * beat
        if m in ("tense", "drive", "build", "lift"): add(drums, kick(0.55 if m == "tense" else 0.8), tb)
        if m in ("drive", "lift", "build"): add(drums, hat(), tb + beat / 2)
        if m == "lift" and j % 2 == 1: add(drums, clap(), tb)
        if m in ("tense", "drive", "build", "lift"): add(bs, bass(CH[ch][0], beat * 0.9), tb, 0.4)
        if m in ("sparse", "warm", "swell") and j in (0, 2): add(pl, pluck(CH[ch][2 + (j // 2) % 3]), tb)
    t += bar; k += 1
def norm(x): return x / max(1e-9, np.abs(x).max())
mus = norm(pads) * 0.6 + norm(drums) * 0.4 + norm(bs) * 0.3 + norm(pl) * 0.35
a = int(1.0 * SR); mus[:a] *= np.linspace(0, 1, a); mus[-a:] *= np.linspace(1, 0, a)
mus = np.stack([mus + 0.02 * np.roll(pads, 300), mus + 0.02 * np.roll(pads, -300)], 1); mus /= np.abs(mus).max()
# VO
vo = np.zeros(N)
for p in S:
    x, sr = sf.read(f"vo/p{p['i']:03d}.wav"); x = x if x.ndim == 1 else x.mean(1)
    add(vo, resample_poly(x, 2, 1) if sr == 24000 else x, p["start"])
# ducking envelope from VO
def ma(x, w):
    c = np.cumsum(np.concatenate([[0.0], x])); y = (c[w:] - c[:-w]) / w; return np.concatenate([np.full(w // 2, y[0]), y, np.full(len(x) - len(y) - w // 2, y[-1])])
env = np.abs(vo); w = int(0.25 * SR); env = ma(env, w); env = np.clip(env / (env.max() * 0.25), 0, 1); env = ma(env, w)
mus = mus * (1 - 0.62 * env)[:, None] * 0.32
fx = np.zeros((N, 2))
for name, at, vol in tm["sfx"]:
    x, sr = sf.read(f"sfx/{name}.wav"); s = int(at * SR); e = min(N, s + len(x))
    if 0 <= s < N: fx[s:e] += vol * x[:e - s]
mix = mus + fx * 0.8 + np.stack([vo, vo], 1) * 0.95
mix /= max(1.0, np.abs(mix).max() / 0.97)
sf.write(f"act{act}/mix.wav", mix[:int(TOTAL * SR)], SR, subtype="PCM_16"); print("act", act, TOTAL)
