"""PM-LIV-COV sound: voice + a sound on every visual event (events.json from build.py) + the code-made bed from c00, following the
colour script (driving under the hook, tense under each goal build-up, out before each hit stop, light under the shape diagrams
and numbers, full for the man of the match, out for the last line). Bed ducked under the voice. No third-party music.
Writes assets/audio/mix.wav (FULL) and assets/audio/nomusic.wav (voice + SFX), 48 kHz stereo. Run with ../.venv/bin/python."""
import json, numpy as np, soundfile as sf
from scipy.signal import resample_poly
SR = 48000
E = json.load(open('events.json')); END = E['END']; N = int(END * SR)
T = {k: (a, b) for k, a, b, _ in E['lines']}


def load(p):
    a, sr = sf.read(p); a = a if a.ndim == 2 else np.stack([a, a], 1)
    if sr != SR: a = resample_poly(a, SR, sr, axis=0)
    return a


vo = load('assets/audio/vo.wav')[:N]; vo = np.pad(vo, ((0, N - len(vo)), (0, 0)))
fx = np.zeros((N, 2)); cache = {}
for name, t, vol in E['ev']:
    a = cache.setdefault(name, load(f'sfxwav/{name}.wav'))
    if name == 'riser': a = a[-int(2.5 * SR):] * np.linspace(0.2, 1, int(2.5 * SR))[:, None]   # the last 2.5 s of the riser, swelling
    if name == 'whoosh-cinematic': a = a[:int(1.6 * SR)] * np.linspace(1, 0, int(1.6 * SR))[:, None]
    i = int(t * SR); j = min(N, i + len(a)); fx[i:j] += a[:j - i] * vol
K, H, Sn, Tk = (load(f'mus/{n}.wav') for n in ('kick_punch', 'hat_closed', 'snare_tight', 'tick_wood'))
bed = np.zeros((N, 2)); beat = 0.5
AM = ([55.0, 43.65, 65.41, 49.0], [[220, 261.6, 329.6], [174.6, 220, 261.6], [261.6, 329.6, 392], [196, 246.9, 293.7]])        # Am F C G
SEC = [('h', 'full'), ('br', 'sparse'), ('f2', 'tense'), ('sk', 'pad'), ('tn', 'build'), ('t1', 'light'), ('e1', 'build'), ('w1', 'tense'), ('n1', 'light'), ('r1', 'half'), ('bb', 'sparse'), ('i1', 'pad'), ('mm', 'full'), ('tb', 'half'), ('cm', 'light'), ('cta', 'out')]
sec_t = [(0.0 if k == 'h' else T[k][0] - 0.15, m) for k, m in SEC]


def mode(t):
    cur = sec_t[0]
    for s in sec_t:
        if s[0] <= t: cur = s
    return cur[1]


def put(a, t, g):
    i = int(t * SR); j = min(N, i + len(a))
    if i < N: bed[i:j] += a[:j - i] * g


roots, chords = AM
bass = np.zeros(N); pad = np.zeros(N)
hits = [t for n, t, v in E['ev'] if n == 'impact-bass-2' and v >= 0.7]
for b in range(int(END / beat)):
    tb = b * beat; m = mode(tb); q = b % 4; ci = (b // 8) % 4
    if m == 'out' or any(h - 0.6 <= tb < h + 0.1 for h in hits): continue
    if m in ('full', 'build', 'light'): put(K, tb, 0.5 if q in (0, 2) else (0.3 if m != 'light' else 0))
    if m in ('sparse', 'half') and q == 0: put(K, tb, 0.5)
    if m == 'half' and q == 2: put(Sn, tb, 0.18)
    if m == 'full' and q in (1, 3): put(Sn, tb, 0.2)
    if m == 'build' and q == 3: put(Sn, tb, 0.18)
    if m in ('full', 'light', 'build'): put(H, tb + beat / 2, 0.16)
    if m in ('tense', 'pad'): put(Tk, tb, 0.16 if m == 'tense' else 0.07)
    if m == 'tense': put(Tk, tb + beat / 2, 0.08)
    if m not in ('pad', 'tense'):
        for h, g in ((0, 1.0), (0.5, 0.55)):
            if m in ('sparse', 'half') and h: continue
            i = int((tb + beat * h) * SR); L = int(0.24 * SR); j = min(N, i + L); n = np.arange(j - i)
            bass[i:j] += np.sin(2 * np.pi * roots[ci] * n / SR) * np.exp(-n / SR * 8) * g
seg = beat * 8
for k in range(int(END / seg) + 1):
    m = mode(k * seg + 0.01)
    if m == 'out': continue
    i = int(k * seg * SR); j = min(N, i + int(seg * SR)); tt = np.arange(j - i) / SR
    env = np.minimum(1, tt / 0.8) * np.minimum(1, (seg - tt) / 0.8)
    g = {'tense': 2.2, 'pad': 2.0}.get(m, 1.0)
    pad[i:j] += sum(np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2.003 * f * tt) for f in chords[k % 4]) * env * g
mono = bass * 0.34 + pad * 0.022
bed[:, 0] += mono; bed[:, 1] += mono
f0 = int((T['cta'][0] - 0.5) * SR); f1 = min(N, f0 + int(0.9 * SR)); fade = np.ones(N); fade[f0:f1] = np.linspace(1, 0.0, f1 - f0) ** 2; fade[f1:] = 0; bed *= fade[:, None]
bed /= np.abs(bed).max() / 0.8


def mavg(x, w):
    c = np.cumsum(np.concatenate([np.zeros(w), x, np.zeros(w)])); return (c[w:] - c[:-w])[w // 2:w // 2 + len(x)] / w


env = mavg(np.abs(vo).max(1), int(0.05 * SR)); envs = np.maximum(env, mavg(env, int(0.35 * SR)) * 1.5)
duck = 1 - 0.68 * np.clip(envs / 0.02, 0, 1)
for name, m in (('mix', vo * 1.0 + fx * 0.55 + bed * 0.50 * duck[:, None]), ('nomusic', vo * 1.0 + fx * 0.55)):
    m = m / max(1.0, np.abs(m).max() / 0.97)
    sf.write(f'assets/audio/{name}.wav', m, SR)
    print(name, round(N / SR, 2), 'peak', round(float(np.abs(m).max()), 3))
sf.write('assets/audio/bed.wav', bed * 0.50 * duck[:, None], SR)
print('sfx events', len(E['ev']), 'hit stops', [round(h, 2) for h in hits])
