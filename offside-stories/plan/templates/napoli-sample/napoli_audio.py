"""Music + SFX for the 30 s template sample (no voice)."""
import json, re, numpy as np, soundfile as sf
src = open("audio.py").read()
tm = json.load(open("napoli/timing.json")); TOTAL = tm["total"]; B = tm["B"]; act = 9
helpers = src.split("SR = 48000")[1].split("MOOD = ")[0]
from scipy.signal import butter, sosfilt, resample_poly
exec("SR = 48000" + helpers)
MOODS = dict(slam="tense", board="drive", decline="tense", split="lift", race="lift")
def mood_at(t):
    m = "tense"
    for k, (a, d) in B.items():
        if a <= t < a + d: m = MOODS[k]
    return m
BPM = 92; beat = 60 / BPM; bar = 4 * beat
pads = np.zeros(N); drums = np.zeros(N); bs = np.zeros(N)
PROG = {"tense": ["Dm", "Bb", "Dm", "Am"], "drive": ["Dm", "Bb", "F", "C"], "lift": ["Bb", "F", "C", "Dm"]}
t = 0.0; k = 0
while t < TOTAL:
    m = mood_at(t + 0.01); ch = PROG[m][k % 4]
    add(pads, pad(ch, bar + 0.3, {"tense": 1100, "drive": 1500, "lift": 2400}[m]), t, 0.55)
    for j in range(4):
        tb = t + j * beat
        add(drums, kick(0.6 if m == "tense" else 0.85), tb)
        if m != "tense": add(drums, hat(), tb + beat / 2)
        if m == "lift" and j % 2 == 1: add(drums, clap(), tb)
        add(bs, bass(CH[ch][0], beat * 0.9), tb, 0.4)
    t += bar; k += 1
norm = lambda x: x / max(1e-9, np.abs(x).max())
mus = norm(pads) * 0.6 + norm(drums) * 0.45 + norm(bs) * 0.32
a = int(0.8 * SR); mus[:a] *= np.linspace(0, 1, a); mus[-a:] *= np.linspace(1, 0, a)
mus = np.stack([mus + 0.02 * np.roll(pads, 300), mus + 0.02 * np.roll(pads, -300)], 1); mus /= np.abs(mus).max(); mus *= 0.5
fx = np.zeros((N, 2))
for name, at, vol in tm["sfx"]:
    x, sr = sf.read(f"sfx/{name}.wav"); s = int(at * SR); e = min(N, s + len(x))
    if 0 <= s < N: fx[s:e] += vol * x[:e - s]
mix = mus + fx * 0.9; mix /= max(1.0, np.abs(mix).max() / 0.97)
sf.write("napoli/mix.wav", mix[:int(TOTAL * SR)], SR, subtype="PCM_16"); print("ok", TOTAL)
