"""ST-01 Ronaldo heart-at-15 story Reel (collage style, from o03). Kit (piece/slap/word/cam/cap/...) and writer from
cs01/build.py; cue times from vo/script.json (gen_vo.py). Seven stations. Facts: FACTS.md."""
import json, numpy as np, soundfile as sf
S = json.load(open('vo/script.json'))
s = [d['start'] for d in S]
e = [d['start'] + d['dur'] for d in S]
END = round(e[-1] + 1.2, 2)
sr = 24000; vo = np.zeros(int(END * sr))
for i, x in enumerate(S):
    a, _ = sf.read(f'vo/p{i:03d}.wav'); k = int(x['start'] * sr); vo[k:k + len(a)] = a
sf.write('assets/audio/vo.wav', vo, sr)
json.dump(dict(s=s, e=e, END=END), open('vo/times.json', 'w'))

src = open('../cs01/build.py').read().replace('TOTAL = 23.22', f'TOTAL = {END}').replace('{6 * W + 80}px', '{7 * W + 80}px')
head, rest = src.split('# ================================================================= dressing')
tail = rest.split('# ================================================================= write')[1]
exec(head)


def shake(t):
    js.append(f'tl.fromTo("#cam",{{x:0}},{{x:10,duration:0.035,yoyo:true,repeat:5,ease:"none",immediateRender:false}},{t:.3f});')


def at(i, f): return s[i] + S[i]['dur'] * f


def zoom(t, sc, org, d): js.append(f'tl.to("#cam",{{scale:{sc},transformOrigin:"{org}",duration:{d:.2f},ease:"power1.inOut"}},{t:.3f});')

def pulse(p, t0, t1, per, k=1.12):
    n = max(1, int((t1 - t0) / per))
    js.append(f'tl.fromTo("#{p[0]}",{{scale:{p[2]:.3f}}},{{scale:{p[2] * k:.3f},duration:{per / 2:.3f},yoyo:true,repeat:{2 * n - 1},ease:"power2.out",immediateRender:false}},{t0:.3f});')


piece('news2', 0, 860, 1180, 4, z=1); piece('news1', 1, 540, 1250, -2, z=1); piece('news2', 2, 240, 800, -3.5, z=1)
piece('news1', 3, 560, 1200, 177, z=1); piece('news2', 4, 820, 820, 3, z=1); piece('news1', 5, 520, 330, -2, z=1)
piece('news2', 6, 300, 900, -4, z=1)

# S0 HOOK "At 15, Ronaldo's heart could have ended his career." / "Sporting's medical checks found a problem."
# frame 0: Ronaldo (photo sticker, hero) + RONALDO slamming; 15 and the beating heart land ~1.2 s
d0 = piece('disc_red', 0, 560, 860, 0, 1.0, z=2, show=False); slap(d0, 0.0, d=0.16, frm=0.5, dr=20, dy=0)
pr = piece('p_ronaldo', 0, 640, 1080, 3, 0.95, z=4, show=False); slap(pr, 0.0, d=0.16, frm=1.15, dr=-5, dy=-30)
js.append(f'tl.fromTo("#{pr[0]}",{{y:0}},{{y:-26,duration:{s[2]:.2f},ease:"none",immediateRender:false}},0.16);')
word('w_ronaldo', 0, 540, 230, 0.0, stag=0.03, z=8, t_end=s[2])
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake(0.15)
t15 = at(0, 0.12)
n15 = piece('n15', 0, 230, 560, -6, 0.75, z=9, show=False); slap(n15, t15, d=0.14, frm=2.0, dr=8, dy=0); sfx('impact-bass-1.mp3', t15, 0.45, 2.1)
hb = piece('heart', 0, 260, 1000, -8, 0.6, z=9, show=False); slap(hb, at(0, 0.38), d=0.14, frm=1.8, dr=10, dy=0)
pulse(hb, at(0, 0.45), s[2], 0.42); sfx('boom_deep.wav', at(0, 0.45), 0.5, 0.5); sfx('boom_deep.wav', at(0, 0.45) + 0.42, 0.4, 0.5)
lsp = piece('l_sporting', 0, 540, 1560, -2, 0.95, z=10, show=False); slap(lsp, s[1] + 0.02, d=0.14, frm=1.7, dy=-20)
lpb = piece('l_problem', 0, 560, 1700, 3, 0.85, z=11, show=False); slap(lpb, at(1, 0.6), d=0.12, frm=2.1, dr=8, dy=0)
sfx('pop.mp3', s[1] + 0.02, 0.6, 0.7); sfx('impact-bass-2.mp3', at(1, 0.6), 0.45, 2.5); shake(at(1, 0.63))
zoom(0.3, 1.08, '45% 45%', 1.3); zoom(s[1] - 0.3, 1.0, '50% 60%', 0.6); drift(0.2, s[2])

# S1 "His heart was racing. Doctors called it tachycardia." / "His family feared he'd have to stop playing."
cam(1, s[2] - 0.15); sfx('whoosh-cinematic.mp3', s[2] - 0.2, 0.4, 1.0)
eg = piece('ecg', 1, 540, 420, -3, 1.0, z=6, show=False); slap(eg, s[2] + 0.05, d=0.16, frm=1.5, dr=-6, dy=-30)
js.append(f'tl.fromTo("#{eg[0]}",{{x:0}},{{x:-40,duration:{s[4] - s[2]:.2f},ease:"none",immediateRender:false}},{s[2] + 0.2:.3f});')
h1 = piece('heart', 1, 540, 830, 4, 0.85, z=7, show=False); slap(h1, s[2] + 0.15, d=0.14, frm=1.7, dr=-8, dy=0)
pulse(h1, s[2] + 0.3, s[4], 0.24, 1.15)
for k in range(int((s[3] - s[2]) / 0.48)): sfx('boom_deep.wav', s[2] + 0.3 + 0.48 * k, 0.32, 0.4)
lr = piece('l_racing', 1, 540, 1080, 1, z=8, show=False); slap(lr, at(2, 0.25), dy=-20); sfx('key-press.mp3', at(2, 0.25), 0.6, 0.43)
lt = piece('l_tachy', 1, 540, 1230, -3, 1.0, z=9, show=False); slap(lt, at(2, 0.62), d=0.14, frm=2.0, dr=8, dy=0)
sfx('impact-bass-1.mp3', at(2, 0.62), 0.45, 2.1); shake(at(2, 0.65))
for p_ in (lr, lt): js.append(f'tl.to("#{p_[0]}",{{opacity:0,duration:0.1}},{at(3, 0.5):.3f});')
lo = piece('l_over', 1, 560, 1160, 4, 1.0, z=10, show=False); slap(lo, at(3, 0.55), d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(3, 0.55), 0.5, 2.5); shake(at(3, 0.58)); boil(lo, at(3, 0.6), s[4], amp=1.0)
zoom(at(2, 0.5), 1.1, '50% 45%', 0.6); zoom(s[4] - 0.6, 1.0, '50% 50%', 0.4); drift(s[2], s[4])

# S2 "He'd left Madeira at 12 for this."
cam(2, s[4] - 0.15); sfx('whoosh.mp3', s[4] - 0.2, 0.35, 0.57)
n12 = piece('n12', 2, 540, 420, -4, 1.0, z=7, show=False); slap(n12, s[4] + 0.05, d=0.16, frm=1.9, dr=8, dy=0); sfx('impact-bass-1.mp3', s[4] + 0.05, 0.4, 2.1)
lm = piece('l_madeira', 2, 540, 720, 2, 1.0, z=8, show=False); slap(lm, at(4, 0.35), dy=-30); sfx('key-press.mp3', at(4, 0.35), 0.6, 0.43)
bl = piece('ball', 2, 540, 1150, -8, 0.8, z=5, show=False); slap(bl, at(4, 0.5), d=0.2, frm=1.7, dr=-40)
js.append(f'tl.to("#{bl[0]}",{{rotation:30,duration:{s[5] - at(4, 0.55):.2f},ease:"steps(10)"}},{at(4, 0.55):.3f});')
zoom(at(4, 0.3), 1.08, '50% 40%', 0.8); zoom(s[5] - 0.5, 1.0, '50% 50%', 0.35); drift(s[4], s[5])

# S3 "So doctors used a laser to fix it." / "Surgery in the morning. Out by the afternoon."
cam(3, s[5] - 0.15); sfx('whoosh-cinematic.mp3', s[5] - 0.2, 0.4, 1.0)
h3 = piece('heart', 3, 620, 620, -4, 0.85, z=6, show=False); slap(h3, s[5] + 0.05, d=0.14, frm=1.6, dr=8, dy=0)
pulse(h3, s[5] + 0.2, at(5, 0.7), 0.24, 1.12)
ll = piece('l_laser', 3, 400, 280, -5, 1.0, z=9, show=False); slap(ll, at(5, 0.4), d=0.14, frm=2.0, dr=8, dy=0); sfx('impact-bass-1.mp3', at(5, 0.4), 0.4, 2.1)
bm = piece('beam', 3, 300, 560, 14, 1.0, z=8, show=False)
js.append(f'tl.set("#{bm[0]}",{{opacity:1}},{at(5, 0.6):.3f});')
js.append(f'tl.fromTo("#{bm[0]}",{{scaleX:0,transformOrigin:"0% 50%"}},{{scaleX:1,duration:0.18,ease:"power2.out",immediateRender:false}},{at(5, 0.6):.3f});')
js.append(f'tl.to("#{bm[0]}",{{opacity:0,duration:0.1}},{at(5, 0.95):.3f});')
sfx('sparkle.mp3', at(5, 0.6), 0.5, 1.0)
pulse(h3, at(5, 0.75), s[7], 0.6, 1.05)
ok = piece('stamp_ok', 3, 780, 860, -10, 0.95, z=10, show=False); slap(ok, at(5, 0.9), d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(5, 0.9), 0.45, 2.5); shake(at(5, 0.93))
lmo = piece('l_morning', 3, 520, 1180, -2, 1.0, z=9, show=False); slap(lmo, s[6] + 0.05, dy=-30); sfx('key-press.mp3', s[6] + 0.05, 0.6, 0.43)
laf = piece('l_afternoon', 3, 560, 1340, 2, 1.0, z=9, show=False); slap(laf, at(6, 0.55), d=0.14, frm=1.8, dr=6, dy=0); sfx('pop.mp3', at(6, 0.55), 0.6, 0.7)
zoom(s[5] + 0.1, 1.1, '45% 30%', 1.0); zoom(s[6] - 0.2, 1.06, '50% 70%', 0.5); zoom(s[7] - 0.6, 1.0, '50% 50%', 0.4); drift(s[5], s[7])

# S4 "Within days, he was training again."
cam(4, s[7] - 0.15); sfx('whoosh.mp3', s[7] - 0.2, 0.35, 0.57)
b4 = piece('ball', 4, 300, 700, 0, 1.0, z=5, show=False); slap(b4, s[7] + 0.05, d=0.18, frm=1.8, dr=-40)
js.append(f'tl.fromTo("#{b4[0]}",{{x:0,rotation:0}},{{x:480,rotation:360,duration:{s[8] - s[7]:.2f},ease:"power1.in",immediateRender:false}},{s[7] + 0.25:.3f});')
ld = piece('l_days', 4, 540, 1100, -3, 1.0, z=8, show=False); slap(ld, at(7, 0.35), d=0.14, frm=2.0, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(7, 0.35), 0.45, 2.5); shake(at(7, 0.38)); boil(ld, at(7, 0.45), s[8], amp=0.7)
zoom(at(7, 0.3), 1.08, '50% 55%', 0.6); zoom(s[8] - 0.5, 1.0, '50% 50%', 0.35); drift(s[7], s[8])

# S5 "Then came five Ballon d'Ors." (2014 Ballon d'Or photo)
cam(5, s[8] - 0.15); sfx('whoosh-cinematic.mp3', s[8] - 0.2, 0.4, 1.0)
d5 = piece('disc_yel', 5, 600, 900, 0, 1.0, z=2, show=False); slap(d5, s[8] + 0.02, d=0.16, frm=0.5, dr=20, dy=0)
p5 = piece('p_ronaldo', 5, 640, 1020, -2, 0.95, z=5, show=False); slap(p5, s[8] + 0.05, d=0.16, frm=1.3, dr=6, dy=-30)
n5 = piece('n5', 5, 230, 520, -6, 0.9, z=9, show=False); slap(n5, at(8, 0.4), d=0.16, frm=2.0, dr=8, dy=0); boil(n5, at(8, 0.6), s[9], amp=0.6)
sfx('impact-bass-2.mp3', at(8, 0.4), 0.5, 2.5); shake(at(8, 0.43)); sfx('sparkle.mp3', at(8, 0.45), 0.4, 1.0)
lb = piece('l_bdo', 5, 330, 790, 3, 0.85, z=9, show=False); slap(lb, at(8, 0.6), d=0.14, frm=1.8, dy=-20); sfx('pop.mp3', at(8, 0.6), 0.5, 0.7)
slap(piece('l_years', 5, 540, 1640, 0, 1.0, z=10, show=False), at(8, 0.8), dy=-20)
slap(piece('l_photo', 5, 540, 1700, 0, 1.0, z=10, show=False), s[8] + 0.3, dy=0)
slap(piece('l_srcA', 5, 540, 1735, 0, 1.0, z=10, show=False), s[8] + 0.3, dy=0)
slap(piece('l_srcB', 5, 540, 1770, 0, 1.0, z=10, show=False), s[8] + 0.3, dy=0)
zoom(s[8] + 0.2, 1.08, '50% 45%', s[9] - s[8] - 0.5); drift(s[8], s[9])

# S6 the question, then the follow-hook (tomorrow's row: ST-02, fact-checked)
cam(6, s[9] - 0.15); sfx('whoosh.mp3', s[9] - 0.2, 0.35, 0.57)
q = piece('q', 6, 540, 560, -3, 1.0, z=8, show=False)
slap(q, s[9] + 0.03, d=0.16, frm=1.7, dr=8, dy=0); boil(q, s[9] + 0.4, TOTAL, amp=0.7)
sfx('impact-bass-1.mp3', s[9] + 0.03, 0.4, 2.1)
h6 = piece('heart', 6, 880, 870, 12, 0.4, z=9, show=False); slap(h6, s[9] + 0.3, d=0.14, frm=1.8, dr=10, dy=0); pulse(h6, s[9] + 0.45, TOTAL, 0.6, 1.08)
tm = piece('l_tomorrow', 6, 540, 1130, -2, 1.0, z=9, show=False); slap(tm, s[10] + 0.02, d=0.14, frm=1.8, dy=0); sfx('impact-bass-2.mp3', s[10] + 0.02, 0.45, 2.5)
nk = piece('l_napkin', 6, 540, 1300, 2, 1.0, z=10, show=False); slap(nk, at(10, 0.45), d=0.14, frm=1.9, dr=6, dy=0); sfx('pop.mp3', at(10, 0.45), 0.6, 0.7)
zoom(s[9] + 0.2, 1.05, '50% 45%', TOTAL - s[9] - 0.25); drift(s[9], TOTAL)

# captions: one line each (<= ~24 characters at 64 px), timed to the VO
C = [(0, 0.0, "At 15, Ronaldo's heart"), (0, 0.5, 'could have ended his career.'),
     (1, 0.0, "Sporting's medical checks"), (1, 0.6, 'found a problem.'),
     (2, 0.0, 'His heart was racing.'), (2, 0.45, 'Doctors called it'), (2, 0.7, 'tachycardia.'),
     (3, 0.0, 'His family feared'), (3, 0.45, "he'd have to stop playing."),
     (4, 0.0, "He'd left Madeira"), (4, 0.55, 'at 12 for this.'),
     (5, 0.0, 'So doctors used a laser'), (5, 0.65, 'to fix it.'),
     (6, 0.0, 'Surgery in the morning.'), (6, 0.55, 'Out by the afternoon.'),
     (7, 0.0, 'Within days,'), (7, 0.4, 'he was training again.'),
     (8, 0.0, 'Then came'), (8, 0.35, "five Ballon d'Ors."),
     (9, 0.0, 'Did you know? Yes or no.'),
     (10, 0.0, "Tomorrow: Messi's first"), (10, 0.5, 'contract, on a napkin.')]
for k, (i, f, t) in enumerate(C):
    t0 = at(i, f)
    t1 = at(*C[k + 1][:2]) - (0.05 if C[k + 1][1] == 0 else 0) if k + 1 < len(C) else TOTAL
    cap(t, t0, t1)

exec(tail)
