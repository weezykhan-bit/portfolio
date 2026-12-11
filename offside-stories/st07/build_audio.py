"""ST-07 audio (round-2 engine, new cues): VO track from vo/p*.wav, and an SFX track synthesised here in numpy (seeded, no sound files):
punches, kicks, ball thuds, bat crack, church bell, rubber stamp, whooshes, wind, a crowd made of filtered-noise voices,
and a soft tom on every cut. Cue times come from build.py's shot table (same numbers)."""
import json, numpy as np, soundfile as sf
from build import SHOTS, TOTAL

SR = 48000
rng = np.random.default_rng(249)
S = json.load(open('vo/script.json'))
s = [d['start'] for d in S]; e = [d['start'] + d['dur'] for d in S]
json.dump(dict(s=s, e=e, END=TOTAL, cuts=[x[1] for x in SHOTS]), open('vo/times.json', 'w'))
vo = np.zeros(int(TOTAL * 24000))
for i, x in enumerate(S):
    a, _ = sf.read(f'vo/p{i:03d}.wav'); k = int(x['start'] * 24000); vo[k:k + len(a)] = a[:len(vo) - k]
sf.write('assets/audio/vo.wav', vo, 24000)

N = int(TOTAL * SR); L = np.zeros(N); R = np.zeros(N)
T = lambda d: np.arange(int(d * SR)) / SR

def lp(x, k):  # one-pole low-pass, k in 0..1 (smaller = darker)
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)): acc += k * (x[i] - acc); y[i] = acc
    return y

def bp(x, f0, q=4.0):  # simple biquad band-pass
    w = 2 * np.pi * f0 / SR; al = np.sin(w) / (2 * q)
    b0, b1, b2, a0, a1, a2 = al, 0, -al, 1 + al, -2 * np.cos(w), 1 - al
    y = np.zeros_like(x); x1 = x2 = y1 = y2 = 0.0
    for i in range(len(x)):
        yy = (b0 * x[i] + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2) / a0
        x2, x1, y2, y1 = x1, x[i], y1, yy; y[i] = yy
    return y

def put(sig, t, g=1.0, pan=0.0):
    i = int(t * SR); j = min(N, i + len(sig))
    if j <= i: return
    L[i:j] += sig[:j - i] * g * (1 - max(0, pan)); R[i:j] += sig[:j - i] * g * (1 + min(0, pan))

def punch(pitch=1.0):
    t = T(0.35)
    f = (55 + 140 * np.exp(-t * 40)) * pitch
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)
    smack = lp(rng.standard_normal(len(t)), 0.35) * np.exp(-t * 70)
    crack = bp(rng.standard_normal(len(t)), 2600 * pitch, 2) * np.exp(-t * 160)
    return np.tanh(1.6 * (body * 0.9 + smack * 0.8 + crack * 1.2))

def kick():  # boot on leather ball: hollow thud + slap
    t = T(0.3)
    f = 160 * np.exp(-t * 18) + 90
    return np.tanh(1.4 * (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 22) + bp(rng.standard_normal(len(t)), 900, 1.5) * np.exp(-t * 90) * 1.5))

def thud(p=1.0):
    t = T(0.25)
    return np.sin(2 * np.pi * np.cumsum(110 * p * np.exp(-t * 10) + 60) / SR) * np.exp(-t * 26) + lp(rng.standard_normal(len(t)), 0.2) * np.exp(-t * 60) * 0.5

def bat():  # willow crack: two resonances, very short
    t = T(0.25)
    n = rng.standard_normal(len(t)) * np.exp(-t * 240)
    return bp(n, 1250, 9) * 4 + bp(n, 2900, 7) * 2.5 + np.sin(2 * np.pi * 520 * t) * np.exp(-t * 50) * 0.4

def bell(f0=392.0, d=3.2):  # inharmonic church-bell partials (hum, prime, tierce, quint, nominal...)
    t = T(d); out = np.zeros(len(t))
    for ratio, amp, dec in [(0.5, 0.5, 0.9), (1.0, 1.0, 1.3), (1.19, 0.6, 1.8), (1.5, 0.4, 2.2), (2.0, 0.7, 2.0), (2.5, 0.3, 3.4), (3.0, 0.25, 4.0), (4.2, 0.15, 5.5)]:
        out += amp * np.sin(2 * np.pi * f0 * ratio * t + ratio) * np.exp(-t * dec)
    strike = bp(rng.standard_normal(len(t)), 3000, 3) * np.exp(-t * 120) * 0.6
    return (out + strike) * np.minimum(1, t / 0.002)

def whoosh(d=0.45, f0=500, f1=2400):
    t = T(d); n = rng.standard_normal(len(t)); out = np.zeros(len(t)); seg = 960
    for k in range(0, len(t), seg):
        ff = f0 + (f1 - f0) * (k / len(t)); out[k:k + seg] = bp(n[k:k + seg], ff, 1.2)
    return out * np.sin(np.pi * t / d) ** 2 * 1.6

def stamp():
    t = T(0.4)
    return np.tanh(2 * (np.sin(2 * np.pi * np.cumsum(90 + 120 * np.exp(-t * 50)) / SR) * np.exp(-t * 20) + bp(rng.standard_normal(len(t)), 700, 2) * np.exp(-t * 50) * 1.5))

def wind(d):
    t = T(d); n = rng.standard_normal(len(t)); out = np.zeros(len(t)); seg = 2400
    for k in range(0, len(t), seg):
        out[k:k + seg] = bp(n[k:k + seg], 380 + 220 * np.sin(k / SR * 2.1), 2.5)
    return out * np.minimum(1, t / 0.3) * np.minimum(1, (d - t) / 0.3) * 1.4

def crowd(d, roar=0.4, seed=0):
    """Many voices: noise through vowel-ish formants, each with its own syllable rhythm; plus a low roar bed."""
    t = T(d); out = np.zeros(len(t)); r = np.random.default_rng(seed)
    for v in range(14):
        n = r.standard_normal(len(t))
        f1, f2 = r.uniform(350, 800), r.uniform(1000, 2200)
        voice = bp(n, f1, 6) + 0.6 * bp(n, f2, 8)
        rate = r.uniform(2.5, 6); ph = r.uniform(0, 6.28)
        env = np.clip(np.sin(2 * np.pi * rate * t + ph), 0, 1) ** 1.5 * (0.6 + 0.4 * np.sin(2 * np.pi * r.uniform(0.3, 0.9) * t + ph))
        out += voice * env * r.uniform(0.5, 1.0)
    out += lp(r.standard_normal(len(t)), 0.05) * 6 * roar
    return out / np.abs(out).max() * np.minimum(1, t / 0.15) * np.minimum(1, (d - t) / 0.3)

def tom(f0, f1, g):
    t = T(0.45); f = f1 + (f0 - f1) * np.exp(-t * 18)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) + 0.25 * lp(rng.standard_normal(len(t)), 0.3) * np.exp(-t * 90)) * np.minimum(1, t / 0.002) * g

st = {x[0]: x[1] for x in SHOTS}
CUES = []
def cue(fn, t, g, pan=0.0, name=''):
    put(fn() if callable(fn) else fn, t, g, pan); CUES.append((round(t, 3), name))

def whistle(d=0.5, f0=2900):  # pea whistle: tone with a fast trill (the pea) and breath noise
    t = T(d); trill = 1 + 0.035 * np.sin(2 * np.pi * 38 * t)
    tone = np.sin(2 * np.pi * np.cumsum(f0 * trill) / SR) + 0.3 * np.sin(2 * np.pi * np.cumsum(2 * f0 * trill) / SR)
    am = 0.75 + 0.25 * np.sin(2 * np.pi * 38 * t)
    return (tone * am + bp(rng.standard_normal(len(t)), f0, 3) * 0.4) * np.minimum(1, t / 0.01) * np.minimum(1, (d - t) / 0.04) * 0.6

def slap():  # card / paper slap
    t = T(0.12)
    return bp(rng.standard_normal(len(t)), 1800, 1.2) * np.exp(-t * 60) * 2.2

def netswish():
    t = T(0.6)
    return bp(rng.standard_normal(len(t)), 3200, 1.5) * np.exp(-t * 7) * 1.4 + lp(rng.standard_normal(len(t)), 0.1) * np.exp(-t * 12) * 2

cue(lambda: whoosh(0.5, 900, 3200), 0.0, 0.5, -0.2, 'card flick (frame 0)')
for k in range(5): cue(lambda: whoosh(0.18, 1500, 3500), 0.25 + k * 0.32, 0.22, 0.2 * (k % 3 - 1), 'card spin')
cue(lambda: crowd(2.3, 0.5, 11), 0.0, 0.22, 0.0, 'stadium bed')
cue(lambda: whistle(0.55), st['s02'] + 0.35, 0.45, 0.1, 'whistle')
cue(lambda: crowd(2.0, 0.7, 12), st['s02'] + 0.4, 0.35, 0.0, 'crowd reacts')
cue(lambda: crowd(1.6, 0.6, 13), st['s03'], 0.5, 0.0, 'both ends sing')
cue(lambda: whistle(0.3), st['s04'] + 0.6, 0.35, 0.0, 'kick-off whistle')
cue(lambda: whoosh(0.3, 600, 2200), st['s05'] + 0.25, 0.4, -0.2, 'swing'); cue(kick, st['s05'] + 0.45, 1.0, 0.0, 'strike'); cue(lambda: whoosh(0.6, 400, 2200), st['s05'] + 0.5, 0.35, 0.3, 'ball flies')
cue(netswish, st['s06'] + 0.22, 0.9, 0.0, 'net'); cue(lambda: crowd(1.4, 0.9, 14), st['s06'] + 0.25, 0.6, 0.2, 'red end roars')
cue(kick, st['s07'] + 0.5, 0.7, 0.0, 'deflection'); cue(netswish, st['s07'] + 0.78, 0.8, 0.2, 'net')
cue(lambda: crowd(1.9, 0.9, 15), st['s08'], 0.65, -0.2, 'blue end roars')
cue(stamp, st['s09'] + 0.2, 0.7, 0.0, 'scoreboard flip')
cue(lambda: whoosh(0.3, 500, 1600), st['s10'] + 0.6, 0.25, 0.0, 'hand to pocket'); cue(lambda: whistle(0.45), st['s10'] + 1.1, 0.4, 0.1, 'whistle')
for k in range(16): cue(slap, st['s11'] + 0.05 + k * 0.12, 0.35 + 0.02 * (k % 4), 0.3 * ((k % 3) - 1), 'card slap')
cue(stamp, st['s12'] + 0.25, 1.0, 0.0, '25 stamp')
cue(lambda: thud(0.9), st['s13'] + 0.1, 0.5, 0.0, 'plinth')
cue(lambda: wind(1.4), st['s14'], 0.3, 0.0, 'night air'); cue(lambda: crowd(1.4, 0.4, 16), st['s14'], 0.3, 0.0, 'distant crowd')
cue(lambda: whistle(0.25), st['s15'] + 0.15, 0.4, 0.0, 'final whistle 1'); cue(lambda: whistle(0.25), st['s15'] + 0.45, 0.4, 0.0, 'final whistle 2'); cue(lambda: whistle(0.6), st['s15'] + 0.75, 0.45, 0.0, 'final whistle 3')
for k, dt in enumerate([0.05, 0.4, 0.75, 1.05]): cue(lambda k=k: thud(0.8 + 0.2 * (k % 2)), st['s16'] + dt, 0.5, -0.4 + 0.27 * k, 'shove')
cue(lambda: crowd(1.4, 0.8, 17), st['s16'], 0.45, 0.0, 'crowd boils')
for k in range(4): cue(slap, st['s17'] + k * (1.27 / 4) + 0.02, 0.8, 0.0, 'card %d' % (k + 1))
for k in range(6): cue(lambda: thud(1.3), st['s18'] + 0.1 + k * 0.4, 0.25, -0.2 + 0.08 * k, 'footsteps')
cue(lambda: crowd(2.4, 0.5, 18), st['s18'], 0.35, 0.0, 'boos')
cue(lambda: crowd(2.4, 0.3, 19), st['s19'], 0.3, 0.0, 'shouting'); cue(lambda: whoosh(0.3, 1200, 3000), st['s19'] + 0.5, 0.3, 0.0, 'question pop')
cue(lambda: whoosh(0.25, 600, 2000), st['s20'] + 0.3, 0.3, 0.0, 'turn')
cue(lambda: whoosh(0.3, 1200, 3000), st['s21'] + 0.05, 0.3, 0.0, 'tomorrow pop')
for k, (sid, t0, *_r) in enumerate(SHOTS):
    put(tom(150 if k % 2 else 130, 78 if k % 2 else 70, 0.35), t0, 1.0, 0.0)

mix = np.stack([L, R], 1)
mix = np.tanh(mix / np.abs(mix).max() * 1.2) * 0.8
sf.write('assets/audio/sfx.wav', mix, SR)
json.dump(CUES, open('vo/sfx_cues.json', 'w'), indent=0)
print('sfx cues', len(CUES), 'vo end', round(e[-1], 2))
