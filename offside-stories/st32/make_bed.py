# Original underscore for ST-32: 120 bpm percussion from earshot one-shots + synthesized sub-bass/pad. No third-party music.
import numpy as np, soundfile as sf, json
SR = 48000; T = json.load(open('vo/times.json')); END = T['END']; s = T['s']
N = int((END + 0.5) * SR); out = np.zeros((N, 2))
def load(n):
    a, sr = sf.read(f'mus/{n}.wav'); a = a if a.ndim == 2 else np.stack([a, a], 1); return a
K, H, Sn = load('kick_punch'), load('hat_closed'), load('snare_tight')
def put(a, t, g):
    i = int(t * SR); j = min(N, i + len(a)); out[i:j] += a[:j - i] * g
beat = 0.5
roots = [55.0, 43.65, 65.41, 49.0]  # A1 F1 C2 G1, 2 bars each
chords = [[220, 261.6, 329.6], [174.6, 220, 261.6], [261.6, 329.6, 392], [196, 246.9, 293.7]]
t = np.arange(N) / SR
bass = np.zeros(N); pad = np.zeros(N)
drops = [(s[4] - 0.8, s[4]), (s[11] - 1.0, s[11])]  # thin out before "Then November happened"; drop out 1 s before "So what changed?"
for b in range(int(END / beat) + 1):
    tb = b * beat
    if any(a <= tb < b for a, b in drops): continue
    bar = b // 4; ci = (bar // 2) % 4
    put(K, tb, 0.55 if b % 4 in (0, 2) else 0.35)
    put(H, tb + beat / 2, 0.18); put(H, tb, 0.08)
    if tb > 3.5 and b % 4 in (1, 3): put(Sn, tb, 0.22)
    for h in (0, 0.25):
        i = int((tb + h) * SR); L = int(0.22 * SR); j = min(N, i + L)
        env = np.exp(-np.arange(j - i) / SR * 9)
        bass[i:j] += np.sin(2 * np.pi * roots[ci] * np.arange(j - i) / SR) * env * (1 if h == 0 else 0.6)
for seg in range(int(END / 4) + 1):
    i = int(seg * 4 * SR); j = min(N, i + 4 * SR); tt = np.arange(j - i) / SR
    env = np.minimum(1, tt / 0.8) * np.minimum(1, (4 - tt) / 0.8)
    pad[i:j] += sum(np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2.003 * f * tt) for f in chords[seg % 4]) * env
out[:, 0] += bass * 0.35 + pad * 0.025; out[:, 1] += bass * 0.35 + pad * 0.025
fade = np.ones(N); fe = int((END - 0.8) * SR); fade[fe:] = np.linspace(1, 0, N - fe)
out *= fade[:, None]; out /= np.abs(out).max() / 0.8
sf.write('assets/audio/bed.wav', out, SR)
print('bed', round(N / SR, 2))
