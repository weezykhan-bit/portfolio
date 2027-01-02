# Round 3 sound. Everything except the three Kokoro voice lines (unchanged) is synthesised here with numpy: no samples,
# no third-party music. A sound on every visual event, a crowd made from filtered noise that swells with the story, and
# a music bed that builds beat by beat and ducks 11 dB under the voice. Levelled to about -14 LUFS, true peak under
# -1.5 dBTP. Writes work/mix3.wav (round 2's work/mix_pre.wav and work/bed.wav are left alone; its script is in round2/).
import numpy as np, soundfile as sf, json, os, subprocess, re
from scipy.signal import butter, sosfilt, resample_poly
import captions
HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
T = json.load(open(os.path.join(HERE, 'vo/times.json')))
END = T['END']
N = int(END * SR)
rng = np.random.default_rng(7)
HOOK_END, HOOK_FREEZE, T_C, HIT_STOP = captions.HOOK_END, captions.HOOK_FREEZE, captions.T_C, captions.HIT_STOP
DUCK_DB = 11.0
tt = np.arange(N) / SR


def put(buf, a, t, g=1.0):
    i = int(t * SR)
    if i < 0:
        a, i = a[-i:], 0
    j = min(len(buf), i + len(a))
    if j > i:
        buf[i:j] += a[:j - i] * g


def bp(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], btype='band', fs=SR, output='sos'), x)


def lp(x, hi):
    return sosfilt(butter(2, hi, btype='low', fs=SR, output='sos'), x)


def hp(x, lo):
    return sosfilt(butter(2, lo, btype='high', fs=SR, output='sos'), x)


def kick(f0=95, f1=42, dur=0.32):
    t = np.arange(int(dur * SR)) / SR
    f = f1 + (f0 - f1) * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11)


def whoosh(dur, f_a, f_b, shape=1.5):
    n = int(dur * SR)
    x = rng.standard_normal(n)
    out = np.zeros(n)
    seg = 2048
    for i in range(0, n, seg):        # swept band-pass in blocks
        u = i / n
        fc = f_a * (f_b / f_a) ** u
        out[i:i + seg] = bp(x, fc * 0.6, fc * 1.6)[i:i + seg]
    env = np.sin(np.pi * np.linspace(0, 1, n)) ** shape
    return out * env


def thud():
    t = np.arange(int(0.5 * SR)) / SR
    body = np.sin(2 * np.pi * np.cumsum(50 + 110 * np.exp(-t * 40)) / SR) * np.exp(-t * 9)
    crack = lp(rng.standard_normal(len(t)), 2500) * np.exp(-t * 55) * 0.8
    return body + crack


def sub_drop(dur=0.9, f0=72, f1=30):
    t = np.arange(int(dur * SR)) / SR
    f = f1 + (f0 - f1) * np.exp(-t * 5.0)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.6) * np.minimum(1, t / 0.006)


def riser(dur):
    """Noise sweep plus a rising tone cluster that swells into the hit."""
    t = np.arange(int(dur * SR)) / SR
    u = t / dur
    n = whoosh(dur, 250, 5200, shape=0.01) * u ** 2.4
    f = 110 * 2 ** (u * 1.58)
    tone = sum(np.sin(2 * np.pi * np.cumsum(f * k) / SR + k) * a for k, a in ((1, 1.0), (1.498, 0.6), (2.0, 0.35)))
    return (n * 0.9 + tone * 0.16 * u ** 3) * np.minimum(1, (dur - t) / 0.02)


def whistle(dur=0.55):
    t = np.arange(int(dur * SR)) / SR
    trill = 1 + 0.35 * np.sin(2 * np.pi * 38 * t)
    x = (np.sin(2 * np.pi * 2250 * t) + 0.4 * np.sin(2 * np.pi * 2290 * t) + 0.2 * np.sin(2 * np.pi * 4500 * t)) * trill
    env = np.minimum(1, t / 0.015) * np.minimum(1, (dur - t) / 0.06)
    return x * env * 0.5 + bp(rng.standard_normal(len(t)), 1800, 5000) * env * 0.08


def sting():
    t = np.arange(int(1.6 * SR)) / SR
    x = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((55, 1), (82.4, .6), (110, .5), (130.8, .3), (164.8, .25)))
    return x * np.exp(-t * 2.4) * np.minimum(1, t / 0.004)


def pluck(f, dur=0.30):
    t = np.arange(int(dur * SR)) / SR
    x = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 14) + 0.25 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 22)
    return x * np.exp(-t * 9) * np.minimum(1, t / 0.003)


def tick(f=1900, dur=0.05):
    t = np.arange(int(dur * SR)) / SR
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 90)


def env_curve(points):
    """Piecewise-linear gain curve over the whole film: [(time, gain), ...]."""
    xs, ys = zip(*points)
    return np.interp(tt, xs, ys)


# ---- voice (same three lines, same timing as rounds 1 and 2)
vo = np.zeros(N)
for i, t0 in enumerate(T['l']):
    a, sr = sf.read(os.path.join(HERE, f'vo/l{i + 1}.wav'))
    if a.ndim == 2:
        a = a.mean(1)
    if sr != SR:
        a = resample_poly(a, SR, sr)
    put(vo, a, t0)
vo *= 0.95 / max(1e-6, np.abs(vo).max())

# ---- a sound on every visual event
fx = np.zeros(N)
events = []


def ev(name, a, t, g):
    put(fx, a, t, g)
    events.append((round(t, 2), name))


s1b, s2, s3 = T['s1b'], T['s2'], T['s3']
ev('hook: slide whoosh (slowing with the picture)', whoosh(1.75, 320, 1500), 0.12, 0.26)
ev('hook: riser into the freeze', riser(1.45), HOOK_FREEZE - 1.45, 0.20)
ev('hook: impact on the hit stop', thud(), HOOK_FREEZE, 0.80)
ev('hook: sub drop', sub_drop(0.8), HOOK_FREEZE, 0.55)
ev('name tag in: Keane', tick(1500), 0.75, 0.10)
ev('whip-pan whoosh', whoosh(0.42, 500, 3800, shape=0.8), HOOK_END - 0.24, 0.42)
ev('name tag in: Haaland', tick(1500), 3.10, 0.10)
ev('cut to the run: whoosh', whoosh(0.5, 180, 500), s1b - 0.25, 0.16)
for k in range(11):                                     # footfalls under the run (jog cadence at 0.8x), after the wind-up
    put(fx, lp(kick(70, 45, 0.12), 300), s1b + 0.85 + k * (28 / 30 / 0.8 / 2), 0.11)
events.append((round(s1b + 0.85, 2), 'footfalls under the run'))
c150 = T['l'][1] + 3.42
for k in range(14):                                     # the fine counter races up, then locks
    put(fx, tick(1700 + 60 * k, 0.035), c150 + 0.85 * (1 - (1 - k / 14) ** 2), 0.045)
ev('counter locks on 150,000', pluck(880, 0.5) + pluck(1320, 0.5) * 0.5, c150 + 0.85, 0.12)
events.append((round(c150, 2), 'counter ticks'))
ev('cut over the shoulder: low whoosh', whoosh(0.45, 160, 420), s2 - 0.2, 0.14)
ev('riser into the tackle', riser(T_C - s2 - 0.9), s2 + 0.9, 0.30)
ev('speed ramp down: pitch-drop whoom', sub_drop(1.0, 140, 48), T_C - 1.75, 0.22)
ev('slide whoosh (stretched like the picture)', whoosh(1.15, 300, 2400), T_C - 1.15, 0.30)
ev('tackle: impact on the hit stop', thud(), T_C, 0.95)
ev('tackle: sub drop', sub_drop(1.0), T_C, 0.80)
ev('whistle', whistle(), s3 + 0.02, 0.16)
ev('card up: sting', sting(), T['card'] + 0.12, 0.42)

# ---- crowd, made in code: band-limited noise with slow independent swells; it follows the story
crowd = np.zeros(N)
for lo, hi, rate, g in ((250, 700, 0.23, 1.0), (500, 1400, 0.31, 0.8), (900, 2600, 0.43, 0.5), (1800, 4200, 0.61, 0.22)):
    ph = rng.uniform(0, 6.28, 3)
    mod = 0.62 + 0.38 * (np.sin(2 * np.pi * rate * tt + ph[0]) * 0.5 + np.sin(2 * np.pi * rate * 2.3 * tt + ph[1]) * 0.3 + np.sin(2 * np.pi * rate * 0.37 * tt + ph[2]) * 0.2)
    crowd += bp(rng.standard_normal(N), lo, hi) * mod * g
crowd /= np.abs(crowd).max()
crowd *= env_curve([(0, 0.55), (HOOK_FREEZE - 0.05, 0.85), (HOOK_FREEZE, 0.12), (HOOK_END, 0.30), (s1b, 0.34), (s2, 0.45), (T_C - 1.75, 0.70),
                    (T_C - 0.05, 1.00), (T_C, 0.06), (T_C + HIT_STOP, 0.10), (s3, 0.80), (s3 + 0.7, 1.00), (END - 0.8, 0.85), (END, 0.0)])
events += [(round(T_C - 1.75, 2), 'crowd swell into the tackle'), (round(s3, 2), 'crowd roar after the card')]

# ---- music bed, built up beat by beat: drone -> heartbeat -> low plucks (run) -> ticking hats (challenge) -> silence on the hit -> sting
drone = sum(np.sin(2 * np.pi * f * tt + p) * a for f, a, p in ((55, .5, 0), (55.4, .4, 1), (82.5, .25, 2), (110.3, .12, .5)))
drone *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * tt)
music = drone * 0.5 * env_curve([(0, 0.6), (HOOK_END, 0.7), (s2, 1.0), (T_C, 1.0), (T_C + 0.02, 0.0), (s3, 0.0), (s3 + 0.5, 0.7), (END, 0.5)])
beat = 60 / 84
k_ = kick()
tb = HOOK_END
while tb < T_C - 0.25:
    put(music, k_, tb, 0.9)
    put(music, k_, tb + 0.21, 0.5)
    tb += beat * (2 if tb < s1b else 1)                 # heartbeat doubles once he breaks into the run
notes = [110.0, 130.81, 164.81, 130.81, 110.0, 146.83, 164.81, 196.0]       # A minor, eighth notes
tb, i = s1b + 0.3, 0
while tb < T_C - 0.3:
    build = min(1.0, (tb - s1b) / (s2 - s1b))
    put(music, pluck(notes[i % 8] * (2 if tb > s2 and i % 2 else 1)), tb, 0.16 + 0.16 * build)
    tb += beat / 2
    i += 1
tb = s2
while tb < T_C - 0.2:                                   # hats: sixteenths under the challenge, getting louder
    put(music, hp(rng.standard_normal(int(0.03 * SR)), 6000) * np.exp(-np.arange(int(0.03 * SR)) / SR * 140), tb, 0.03 + 0.07 * (tb - s2) / (T_C - s2))
    tb += beat / 4
music *= np.minimum(1, tt / 0.3) * np.minimum(1, (END - tt) / 1.0)

# ---- ducking: bed (music + crowd) drops DUCK_DB under the voice, with a 40 ms attack and 300 ms release
e = np.abs(vo)
a_att, a_rel = np.exp(-1 / (0.040 * SR)), np.exp(-1 / (0.300 * SR))
envv = np.zeros(N)
blk = 64
ev_b = np.maximum.reduceat(e, np.arange(0, N, blk))
cur = 0.0
att_b, rel_b = a_att ** blk, a_rel ** blk
out_b = np.zeros(len(ev_b))
for i_, x in enumerate(ev_b):
    cur = att_b * cur + (1 - att_b) * x if x > cur else rel_b * cur + (1 - rel_b) * x
    out_b[i_] = cur
envv = np.repeat(out_b, blk)[:N]
duck = np.clip(envv / 0.06, 0, 1)                        # fully ducked whenever the voice is speaking
gain = 10 ** (-DUCK_DB * duck / 20)
bed = (music * 0.55 + crowd * 0.20)
bed *= 10 ** (-10 / 20) / np.abs(bed).max()
mix = vo + fx * 0.9 + bed * gain * 3.1
speaking = duck > 0.9
quiet = duck < 0.1
rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
print(f'bed level while the voice speaks {rms((bed * gain * 3.1)[speaking]):.1f} dBFS, in the gaps {rms((bed * gain * 3.1)[quiet]):.1f} dBFS, duck depth {DUCK_DB:.0f} dB; '
      f'voice {rms(vo[speaking]):.1f} dBFS')


def measure(x):
    p = os.path.join(HERE, 'work/_m.wav')
    sf.write(p, np.stack([x, x], 1), SR)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    os.remove(p)
    summ = r[r.rfind('Summary:'):]
    return float(re.search(r'I:\s*(-?[\d.]+) LUFS', summ).group(1)), float(re.search(r'Peak:\s*(-?[\d.]+) dBFS', summ).group(1))


def limit(x, ceil_db=-2.0):
    """Look-ahead-free soft limiter: gain follows the peak envelope (5 ms window) so nothing passes the ceiling."""
    c = 10 ** (ceil_db / 20)
    win = int(0.005 * SR)
    pk = np.abs(x)
    pad = np.concatenate([pk, np.zeros(win)])
    env = np.max(np.lib.stride_tricks.sliding_window_view(pad, win)[::1], axis=1)[:len(x)] if len(x) < 2_000_000 else pk
    env = np.maximum(env, np.concatenate([np.zeros(win // 2), env[:-(win // 2)]]))
    env = lp(np.maximum(env, 1e-6), 200)
    g = np.minimum(1.0, c / np.maximum(env, c * 0.5))
    return np.clip(x * g, -c, c)


for _ in range(3):                                       # level to -14 LUFS, then hold the peaks under the ceiling
    I, pk = measure(mix)
    mix = limit(mix * 10 ** ((-14.0 - I) / 20))
I, pk = measure(mix)
os.makedirs(os.path.join(HERE, 'work'), exist_ok=True)
sf.write(os.path.join(HERE, 'work/mix3.wav'), np.stack([mix, mix], 1), SR)
json.dump({'lufs': I, 'true_peak_dbtp': pk, 'duck_db': DUCK_DB, 'events': sorted(events)}, open(os.path.join(HERE, 'work/audio3.json'), 'w'), indent=1)
print(f'audio {N / SR:.2f} s; integrated {I:.1f} LUFS, true peak {pk:.1f} dBTP; {len(events)} sound events')
for t_, n_ in sorted(events):
    print(f'  {t_:5.2f}  {n_}')
