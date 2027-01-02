# Voice + code-made sound for cartoon-test-4. Everything except the Kokoro voice lines is synthesised here
# with numpy: no samples, no third-party music. Writes work/mix_pre.wav (VO + hits) and work/bed.wav.
import numpy as np, soundfile as sf, json, os
from scipy.signal import butter, sosfilt, resample_poly
HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
T = json.load(open(os.path.join(HERE, 'vo/times.json')))
END = T['END']
N = int(END * SR)
rng = np.random.default_rng(7)


def put(buf, a, t, g=1.0):
    i = int(t * SR)
    j = min(len(buf), i + len(a))
    if j > i >= 0:
        buf[i:j] += a[:j - i] * g


def bp(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], btype='band', fs=SR, output='sos'), x)


def lp(x, hi):
    return sosfilt(butter(2, hi, btype='low', fs=SR, output='sos'), x)


def kick(f0=95, f1=42, dur=0.32):
    t = np.arange(int(dur * SR)) / SR
    f = f1 + (f0 - f1) * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11)


def whoosh(dur, f_a, f_b):
    n = int(dur * SR)
    x = rng.standard_normal(n)
    out = np.zeros(n)
    seg = 2048
    for i in range(0, n, seg):        # swept band-pass in blocks
        u = i / n
        fc = f_a * (f_b / f_a) ** u
        out[i:i + seg] = bp(x, fc * 0.6, fc * 1.6)[i:i + seg]
    env = np.sin(np.pi * np.linspace(0, 1, n)) ** 1.5
    return out * env


def thud():
    t = np.arange(int(0.5 * SR)) / SR
    body = np.sin(2 * np.pi * np.cumsum(50 + 110 * np.exp(-t * 40)) / SR) * np.exp(-t * 9)
    crack = lp(rng.standard_normal(len(t)), 2500) * np.exp(-t * 55) * 0.8
    return body + crack


def whistle(dur=0.55):
    t = np.arange(int(dur * SR)) / SR
    trill = 1 + 0.35 * np.sin(2 * np.pi * 38 * t)
    x = (np.sin(2 * np.pi * 2250 * t) + 0.4 * np.sin(2 * np.pi * 2290 * t) + 0.2 * np.sin(2 * np.pi * 4500 * t)) * trill
    env = np.minimum(1, t / 0.015) * np.minimum(1, (dur - t) / 0.06)
    return x * env * 0.5 + bp(rng.standard_normal(len(t)), 1800, 5000) * env * 0.08


def sting():
    t = np.arange(int(1.4 * SR)) / SR
    x = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((55, 1), (82.4, .6), (110, .5), (164.8, .25)))
    return x * np.exp(-t * 2.6) * np.minimum(1, t / 0.004)


# ---- voice
vo = np.zeros(N)
for i, t0 in enumerate(T['l']):
    a, sr = sf.read(os.path.join(HERE, f'vo/l{i + 1}.wav'))
    if a.ndim == 2:
        a = a.mean(1)
    if sr != SR:
        a = resample_poly(a, SR, sr)
    put(vo, a, t0)
vo *= 0.95 / max(1e-6, np.abs(vo).max())

# ---- hits
fx = np.zeros(N)
c = T['contact']
put(fx, whoosh(1.15, 300, 2400), c - 1.15, 0.30)       # the slide, stretched like the picture
put(fx, whoosh(0.5, 180, 500), T['s1b'] - 0.25, 0.14)  # cut into the run
put(fx, thud(), c, 0.85)
put(fx, whistle(), T['s3'] + 0.02, 0.16)
put(fx, sting(), T['card'] + 0.12, 0.42)
for k in range(12):                                     # footfalls under the run (jog cadence at 0.8x)
    put(fx, lp(kick(70, 45, 0.12), 300), T['s1b'] + 0.15 + k * (28 / 30 / 0.8 / 2), 0.10)

# ---- bed: low drone + slow heartbeat, thinning out for the red card
t = np.arange(N) / SR
drone = sum(np.sin(2 * np.pi * f * t + p) * a for f, a, p in ((55, .5, 0), (55.4, .4, 1), (82.5, .25, 2), (110.3, .12, .5)))
drone *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t)
air = lp(rng.standard_normal(N), 900) * 0.05            # distant crowd wash
bed = drone * 0.5 + air
beat = 60 / 84
k = kick()
tb = 0.0
while tb < T['s3'] - 0.2:
    put(bed, k, tb, 0.9)
    put(bed, k, tb + 0.21, 0.5)
    tb += beat * (2 if tb < T['s2'] else 1)             # heartbeat doubles for the challenge
fade = np.minimum(1, t / 0.6) * np.minimum(1, (END - t) / 1.0)
bed *= fade
bed *= 10 ** (-9 / 20) / np.abs(bed).max()              # bed peak at -9 dBFS, well under the -2 dBTP limit

os.makedirs(os.path.join(HERE, 'work'), exist_ok=True)
pre = vo + fx
pre *= min(1.0, 0.97 / np.abs(pre).max())
sf.write(os.path.join(HERE, 'work/mix_pre.wav'), np.stack([pre, pre], 1), SR)
sf.write(os.path.join(HERE, 'work/bed.wav'), np.stack([bed, bed], 1), SR)
print('audio', round(N / SR, 2), 's; bed peak dBFS', round(20 * np.log10(np.abs(bed).max()), 1))
