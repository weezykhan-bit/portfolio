"""Cartoon test audio: VO track from vo/p*.wav (gen_vo.py), soft drum hit on every cut (synthesised here, no files)."""
import json, numpy as np, soundfile as sf
TOTAL = 10.0
CUTS = [0.0, 22/12, 44/12, 65/12, 84/12, 102/12]   # shot starts, on the 12 fps grid
S = json.load(open('vo/script.json'))
s = [d['start'] for d in S]; e = [d['start'] + d['dur'] for d in S]
json.dump(dict(s=s, e=e, END=TOTAL, cuts=CUTS), open('vo/times.json', 'w'))
sr = 24000; vo = np.zeros(int(TOTAL * sr))
for i, x in enumerate(S):
    a, _ = sf.read(f'vo/p{i:03d}.wav'); k = int(x['start'] * sr); vo[k:k + len(a)] = a[:len(vo) - k]
sf.write('assets/audio/vo.wav', vo, sr)
# soft floor-tom: pitch-dropping sine + a little filtered noise for the stick, deterministic (seeded)
SR = 48000; N = int(TOTAL * SR); dr = np.zeros(N); rng = np.random.default_rng(1880)
def tom(f0, f1, dec, g):
    L = int(0.45 * SR); t = np.arange(L) / SR
    f = f1 + (f0 - f1) * np.exp(-t * 18); ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * dec)
    n = rng.standard_normal(L) * np.exp(-t * 90); n = np.convolve(n, np.ones(12) / 12, 'same')
    att = np.minimum(1, t / 0.002)
    return (body + 0.25 * n) * att * g
for k, c in enumerate(CUTS):
    h = tom(150 if k % 2 else 130, 78 if k % 2 else 70, 9, 0.9 if k else 1.0)
    i = int(c * SR); j = min(N, i + len(h)); dr[i:j] += h[:j - i]
dr = dr / np.abs(dr).max() * 0.7
sf.write('assets/audio/drums.wav', np.stack([dr, dr], 1), SR)
print('vo end', round(e[-1], 2), 'cuts', [round(c, 3) for c in CUTS])
