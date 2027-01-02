"""LF-21 sound: voice + a sound on every visual event (events.json from build.py) + an original code-made bed that follows the colour
script (sparse under set-ups, busier in the goal runs, pad-and-tick tension under the hearing scenes, out before each hit stop,
soft under the credits card). Bed is ducked about 10 dB under the voice. No third-party music. Writes assets/audio/mix.wav (48 kHz stereo)."""
import json, numpy as np, soundfile as sf
from scipy.signal import resample_poly
SR = 48000
E = json.load(open('events.json')); END = E['END']; N = int(END * SR)
T = {k: (a, b) for k, ch, a, b in E['lines']}


def load(p):
    a, sr = sf.read(p); a = a if a.ndim == 2 else np.stack([a, a], 1)
    if sr != SR: a = resample_poly(a, SR, sr, axis=0)
    return a


# ---- voice
vo = load('assets/audio/vo.wav')[:N]; vo = np.pad(vo, ((0, N - len(vo)), (0, 0)))
# ---- sound effects
fx = np.zeros((N, 2)); cache = {}
for name, t, vol in E['ev']:
    a = cache.setdefault(name, load(f'sfxwav/{name}.wav'))
    if name == 'riser': a = a[-int(2.6 * SR):] * np.linspace(0.2, 1, int(2.6 * SR))[:, None]   # the last 2.6 s of the riser, swelling
    if name == 'whoosh-cinematic': a = a[:int(1.6 * SR)] * np.linspace(1, 0, int(1.6 * SR))[:, None]
    i = int(t * SR); j = min(N, i + len(a)); fx[i:j] += a[:j - i] * vol
# ---- bed
K, H, Sn, Tk = (load(f'mus/{n}.wav') for n in ('kick_punch', 'hat_closed', 'snare_tight', 'tick_wood'))
bed = np.zeros((N, 2)); beat = 0.6
AM = ([55.0, 43.65, 65.41, 49.0], [[220, 261.6, 329.6], [174.6, 220, 261.6], [261.6, 329.6, 392], [196, 246.9, 293.7]])        # Am F C G
DM = ([73.42, 58.27, 43.65, 65.41], [[293.7, 349.2, 440], [233.1, 293.7, 349.2], [174.6, 220, 261.6], [261.6, 329.6, 392]])    # Dm Bb F C
CM = ([65.41, 49.0, 55.0, 43.65], [[261.6, 329.6, 392], [196, 246.9, 293.7], [220, 261.6, 329.6], [174.6, 220, 261.6]])        # C G Am F
SEC = [  # (from line, mode): the bed follows the colour script
    ('o1', 'full', AM), ('o4', 'half', AM), ('o5', 'full', AM), ('t1', 'card', AM), ('a1', 'light', AM), ('a5', 'tense', AM),
    ('t2', 'card', DM), ('b1', 'sparse', DM), ('b3', 'half', DM), ('b5', 'pad', DM), ('b6', 'busy', DM), ('b8', 'tense', DM),
    ('t3', 'card', AM), ('c1', 'half', AM), ('c4', 'sparse', AM), ('c5', 'tense', AM), ('c6', 'half', AM), ('c8', 'light', AM),
    ('t4', 'card', CM), ('d1', 'build', CM), ('d3', 'full', CM), ('d8', 'pad', CM),
    ('t5', 'card', DM), ('e1', 'half', DM), ('e3', 'busy', DM), ('e5', 'tense', DM), ('e7', 'pad', DM), ('e9', 'sparse', DM),
    ('t6', 'card', AM), ('f1', 'sparse', AM), ('f3', 'half', AM), ('f6', 'build', AM), ('f8', 'pad', AM), ('f10', 'light', AM), ('f12', 'tense', AM),
    ('t7', 'card', CM), ('g1', 'light', CM), ('g3', 'full', CM), ('z1', 'full', CM), ('z2', 'half', CM)]
sec_t = [(0.0 if k == 'o1' else T[k][0] - 0.2, m, c) for k, m, c in SEC]


def mode(t):
    cur = sec_t[0]
    for s in sec_t:
        if s[0] <= t: cur = s
    return cur


def put(a, t, g):
    i = int(t * SR); j = min(N, i + len(a))
    if i < N: bed[i:j] += a[:j - i] * g


bass = np.zeros(N); pad = np.zeros(N)
hits = [t for n, t, v in E['ev'] if n == 'impact-bass-2' and v >= 0.7]
for b in range(int(END / beat)):
    tb = b * beat; _, m, (roots, chords) = mode(tb); q = b % 4; ci = (b // 8) % 4
    if m == 'out' or any(h - 0.75 <= tb < h + 0.1 for h in hits): continue
    if m in ('full', 'build', 'busy', 'light'): put(K, tb, 0.5 if q in (0, 2) else (0.3 if m != 'light' else 0))
    if m in ('sparse', 'half') and q == 0: put(K, tb, 0.5)
    if m == 'half' and q == 2: put(Sn, tb, 0.2)
    if m in ('full', 'busy') and q in (1, 3): put(Sn, tb, 0.2)
    if m == 'build' and q == 3: put(Sn, tb, 0.18)
    if m in ('full', 'busy', 'light', 'build'): put(H, tb + beat / 2, 0.16)
    if m == 'busy':
        for h in (0.25, 0.75): put(H, tb + beat * h, 0.09)
    if m in ('tense', 'pad', 'card'): put(Tk, tb, 0.16 if m == 'tense' else 0.07)
    if m == 'tense': put(Tk, tb + beat / 2, 0.08)
    if m not in ('card', 'pad', 'tense'):
        for h, g in ((0, 1.0), (0.5, 0.55)):
            if m in ('sparse', 'half') and h: continue
            i = int((tb + beat * h) * SR); L = int(0.26 * SR); j = min(N, i + L); n = np.arange(j - i)
            bass[i:j] += np.sin(2 * np.pi * roots[ci] * n / SR) * np.exp(-n / SR * 8) * g
seg = beat * 8
for k in range(int(END / seg) + 1):
    _, m, (roots, chords) = mode(k * seg + 0.01)
    if m == 'out': continue
    i = int(k * seg * SR); j = min(N, i + int(seg * SR)); tt = np.arange(j - i) / SR
    env = np.minimum(1, tt / 1.0) * np.minimum(1, (seg - tt) / 1.0)
    g = {'tense': 2.2, 'pad': 2.0, 'card': 1.6}.get(m, 1.0)
    pad[i:j] += sum(np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2.003 * f * tt) for f in chords[k % 4]) * env * g
mono = bass * 0.34 + pad * 0.022
bed[:, 0] += mono; bed[:, 1] += mono
# lower under the credits card and a fade at the very end
f0 = int((T['z3'][1] + 0.3) * SR); f1 = N - int(2.5 * SR); fade = np.ones(N); fade[f0:f1] = np.linspace(1, 0.55, f1 - f0); fade[f1:] = np.linspace(0.55, 0.0, N - f1) ** 2; bed *= fade[:, None]
bed /= np.abs(bed).max() / 0.8
# duck under the voice: envelope follower, about -10 dB while speaking
def mavg(x, w):
    c = np.cumsum(np.concatenate([np.zeros(w), x, np.zeros(w)])); return (c[w:] - c[:-w])[w // 2:w // 2 + len(x)] / w


env = mavg(np.abs(vo).max(1), int(0.05 * SR)); envs = np.maximum(env, mavg(env, int(0.35 * SR)) * 1.5)
duck = 1 - 0.68 * np.clip(envs / 0.02, 0, 1)
mix = vo * 1.0 + fx * 0.55 + bed * 0.50 * duck[:, None]
mix /= max(1.0, np.abs(mix).max() / 0.97)
sf.write('assets/audio/mix.wav', mix, SR)
sf.write('assets/audio/bed.wav', bed * 0.50 * duck[:, None], SR)
print('mix', round(N / SR, 2), 'sfx', len(E['ev']), 'peak', round(float(np.abs(mix).max()), 3))
