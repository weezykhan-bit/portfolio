"""O-03 Tottenham origin Reel (collage style, modelled on m01). Kit (piece/slap/word/cam/cap/...) and writer from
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


piece('news2', 0, 860, 1180, 4, z=1); piece('news1', 1, 540, 1250, -2, z=1); piece('news2', 2, 240, 800, -3.5, z=1)
piece('news1', 3, 560, 1200, 177, z=1); piece('news2', 4, 820, 820, 3, z=1); piece('news1', 5, 520, 330, -2, z=1)
piece('news2', 6, 300, 900, -4, z=1)

# S0 HOOK "Tottenham were started by schoolboys." / "From a cricket club."
# frame 0: the Spurs crest (hero) + TOTTENHAM already slamming; SCHOOLBOYS lands ~1.35 s; the snapback at s[1]
d0 = piece('disc_red', 0, 540, 760, 0, 0.9, z=2, show=False); slap(d0, 0.0, d=0.16, frm=0.5, dr=20, dy=0)
cr = piece('c_spurs', 0, 540, 780, -3, 1.0, z=4, show=False); slap(cr, 0.0, d=0.16, frm=1.15, dr=-5, dy=-30)
js.append(f'tl.fromTo("#{cr[0]}",{{y:0}},{{y:-22,duration:{s[2]:.2f},ease:"none",immediateRender:false}},0.16);')
word('w_tottenham', 0, 540, 250, 0.0, stag=0.03, z=8, t_end=s[2])
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake(0.15)
tb = at(0, 0.6)
sb = word('w_schoolboys', 0, 540, 1250, tb, stag=0.03, z=9, t_end=s[2])
sfx('impact-bass-1.mp3', tb, 0.45, 2.1); shake(tb + 0.12)
slap(piece('l_series', 0, 540, 420, -2, 0.9, z=8, show=False), 0.5, d=0.14, frm=1.6, dy=-20); sfx('pop.mp3', 0.5, 0.5, 0.7)
bt = piece('bat', 0, 170, 900, -24, 0.75, z=6, show=False); slap(bt, s[1] - 0.02, d=0.16, frm=1.6, dr=-20, dy=-40)
cb = piece('cball', 0, 900, 1060, 0, 1.0, z=7, show=False); slap(cb, s[1] + 0.12, d=0.14, frm=1.8, dr=40, dy=0)
lc = piece('l_cricket', 0, 560, 1100, 3, 0.95, z=10, show=False); slap(lc, s[1] + 0.05, d=0.14, frm=2.0, dr=6, dy=0)
sfx('pop.mp3', s[1] + 0.05, 0.6, 0.7); sfx('tick_wood.wav', s[1] + 0.12, 0.7, 0.15)
zoom(0.3, 1.08, '50% 40%', 1.3); zoom(1.9, 1.0, '50% 50%', 1.2); drift(0.2, s[2])

# S1 1882: the boys of Hotspur Cricket Club want a winter sport
cam(1, s[2] - 0.15); sfx('whoosh-cinematic.mp3', s[2] - 0.2, 0.4, 1.0)
n82 = piece('n1882', 1, 540, 330, -4, 0.9, z=7, show=False); slap(n82, s[2] + 0.05, d=0.16, frm=1.9, dr=8, dy=0); boil(n82, s[2] + 0.4, s[3], amp=0.6)
sfx('impact-bass-1.mp3', s[2] + 0.05, 0.4, 2.1)
hc = piece('l_hcc', 1, 540, 600, 2, 1.0, z=8, show=False); slap(hc, at(2, 0.35), dy=-30); sfx('key-press.mp3', at(2, 0.35), 0.6, 0.43)
b1 = piece('bat', 1, 330, 900, 18, 0.7, z=5, show=False); slap(b1, at(2, 0.4), d=0.18, frm=1.5, dr=12)
c1 = piece('cball', 1, 760, 830, 0, 1.2, z=6, show=False); slap(c1, at(2, 0.45), d=0.14, frm=1.8, dr=40, dy=0)
js.append(f'tl.to("#{c1[0]}",{{rotation:200,duration:{s[3] - at(2, 0.5):.2f},ease:"steps(14)"}},{at(2, 0.5):.3f});')
wi = piece('l_winter', 1, 640, 1130, -5, 1.0, z=9, show=False); slap(wi, at(2, 0.82), d=0.14, frm=2.0, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(2, 0.82), 0.4, 2.5); shake(at(2, 0.85)); boil(wi, at(2, 0.82) + 0.3, s[3], amp=0.8)
slap(piece('l_srcA', 1, 540, 1340, 1, z=6, show=False), at(2, 0.6), dy=-20)
zoom(at(2, 0.75), 1.1, '55% 60%', 0.4); zoom(s[3] - 0.6, 1.0, '50% 50%', 0.4); drift(s[2], s[3])

# S2 they start a football club. Same name. Sixpence to join.
cam(2, s[3] - 0.15); sfx('whoosh.mp3', s[3] - 0.2, 0.35, 0.57)
bl = piece('ball', 2, 540, 560, -8, 0.6, z=4, show=False); slap(bl, s[3] + 0.05, d=0.2, frm=1.7, dr=-40)
js.append(f'tl.to("#{bl[0]}",{{rotation:20,duration:{s[4] - s[3]:.2f},ease:"steps(12)"}},{s[3] + 0.3:.3f});')
word('w_hotspur', 2, 540, 250, at(3, 0.12), stag=0.03, z=8, t_end=s[4])
sfx('impact-bass-1.mp3', at(3, 0.12), 0.4, 2.1)
slap(piece('l_fc', 2, 540, 400, -1, z=8, show=False), at(3, 0.4), dy=-20)
sn = piece('l_samename', 2, 760, 820, 6, 0.9, z=9, show=False); slap(sn, at(3, 0.5), d=0.14, frm=1.9, dr=8, dy=0); sfx('pop.mp3', at(3, 0.5), 0.6, 0.7)
sp = piece('sub', 2, 420, 1070, -4, 1.0, z=7, show=False); slap(sp, at(3, 0.7), dy=-50); sfx('key-press.mp3', at(3, 0.7), 0.6, 0.43)
st6 = piece('stamp_6d', 2, 790, 1160, -12, 0.95, z=10, show=False); slap(st6, at(3, 0.82), d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(3, 0.82), 0.45, 2.5); shake(at(3, 0.85))
zoom(at(3, 0.75), 1.12, '55% 62%', 0.45); zoom(s[4] - 0.6, 1.0, '50% 50%', 0.4); drift(s[3], s[4])

# S3 the name: Harry Hotspur (Sir Henry Percy, a medieval knight) -> the cockerel on the crest
cam(3, s[4] - 0.15); sfx('whoosh-cinematic.mp3', s[4] - 0.2, 0.4, 1.0)
q1 = piece('l_q', 3, 840, 300, 8, 0.8, z=8, show=False); slap(q1, s[4] + 0.05, d=0.14, frm=2.0, dy=0); sfx('pop.mp3', s[4] + 0.05, 0.6, 0.7)
word('w_hotspur2', 3, 450, 300, s[4] + 0.05, stag=0.03, maxw=700, z=7, t_end=s[5])
hh = piece('l_harry', 3, 540, 560, -3, 1.0, z=9, show=False); slap(hh, at(4, 0.3), d=0.14, frm=2.0, dr=8, dy=0)
sfx('impact-bass-1.mp3', at(4, 0.3), 0.45, 2.1); shake(at(4, 0.33))
sur = piece('spur', 3, 540, 900, 6, 1.1, z=5, show=False); slap(sur, at(4, 0.4), d=0.2, frm=1.5, dr=-14)
js.append(f'tl.to("#{sur[0]}",{{rotation:-4,duration:{s[5] - at(4, 0.45):.2f},ease:"steps(10)"}},{at(4, 0.45):.3f});')
slap(piece('l_percy', 3, 540, 1140, 2, 1.0, z=8, show=False), at(4, 0.62), dy=-30); sfx('key-press.mp3', at(4, 0.62), 0.6, 0.43)
slap(piece('l_knight', 3, 540, 1250, -1, z=8, show=False), at(4, 0.82), dy=-20)
# cockerel: the spur and the labels clear; the crest slaps big
for p_ in (hh, sur): js.append(f'tl.to("#{p_[0]}",{{opacity:0,duration:0.12}},{s[5] - 0.1:.3f});')
cc = piece('c_spurs', 3, 540, 760, 4, 0.95, z=10, show=False); slap(cc, s[5] - 0.02, d=0.16, frm=1.7, dr=-10, dy=0)
sfx('impact-bass-2.mp3', s[5], 0.5, 2.5); shake(s[5] + 0.1)
ck = piece('l_cockerel', 3, 760, 470, 8, 0.85, z=11, show=False); slap(ck, at(5, 0.5), d=0.14, frm=1.9, dr=8, dy=0); sfx('pop.mp3', at(5, 0.5), 0.6, 0.7)
zoom(s[5] + 0.1, 1.12, '50% 30%', 1.4); zoom(s[6] - 0.6, 1.0, '50% 50%', 0.4); drift(s[4], s[6])

# S4 1884: mix-ups with another Hotspur -> TOTTENHAM HOTSPUR
cam(4, s[6] - 0.15); sfx('whoosh.mp3', s[6] - 0.2, 0.35, 0.57)
n84 = piece('n1884', 4, 540, 320, 3, 0.85, z=7, show=False); slap(n84, s[6] + 0.05, d=0.16, frm=1.9, dr=8, dy=0); boil(n84, s[6] + 0.4, s[7], amp=0.6)
sfx('impact-bass-1.mp3', s[6] + 0.05, 0.4, 2.1)
h_a = piece('l_fc', 4, 400, 640, -6, 1.1, z=6, show=False); slap(h_a, at(6, 0.28), dy=-30)
h_b = piece('l_fc', 4, 680, 780, 5, 1.1, z=6, show=False); slap(h_b, at(6, 0.36), dy=-30); sfx('key-press.mp3', at(6, 0.3), 0.6, 0.43)
mx = piece('l_mixup', 4, 560, 715, -8, 0.9, z=8, show=False); slap(mx, at(6, 0.45), d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(6, 0.45), 0.45, 2.5); shake(at(6, 0.48)); boil(mx, at(6, 0.5), at(6, 0.7), amp=1.2)
tt = at(6, 0.72)
for p_ in (h_a, h_b, mx): js.append(f'tl.to("#{p_[0]}",{{opacity:0,duration:0.1}},{tt - 0.1:.3f});')
word('w_tottenham2', 4, 540, 650, tt, stag=0.03, z=9, t_end=s[7])
word('w_hotspur', 4, 540, 860, tt + 0.25, stag=0.03, z=9, t_end=s[7])
sfx('impact-bass-2.mp3', tt, 0.5, 2.5); shake(tt + 0.3)
slap(piece('c_spurs_s', 4, 540, 1180, -4, 0.8, z=8, show=False), tt + 0.4, d=0.14, frm=1.8, dr=10, dy=0); sfx('pop.mp3', tt + 0.4, 0.5, 0.7)
zoom(tt, 1.08, '50% 42%', 0.6); zoom(s[7] - 0.6, 1.0, '50% 50%', 0.4); drift(s[6], s[7])

# S5 today: meets Arsenal for the 200th time
cam(5, s[7] - 0.15); sfx('whoosh-cinematic.mp3', s[7] - 0.2, 0.4, 1.0)
slap(piece('l_today', 5, 540, 270, -3, z=8, show=False), s[7] + 0.05, d=0.16, frm=1.7, dy=0); sfx('impact-bass-1.mp3', s[7] + 0.05, 0.35, 2.1)
slap(piece('c_spurs_s', 5, 240, 620, -6, 0.95, z=7, show=False), at(7, 0.2), d=0.14, frm=1.8, dr=-10, dy=0); sfx('pop.mp3', at(7, 0.2), 0.5, 0.7)
slap(piece('l_v', 5, 540, 620, 5, 0.8, z=6, show=False), at(7, 0.38), dy=0)
slap(piece('c_ars', 5, 840, 620, 6, 0.95, z=7, show=False), at(7, 0.48), d=0.14, frm=1.8, dr=10, dy=0); sfx('pop.mp3', at(7, 0.48), 0.5, 0.7)
slap(piece('l_arsenal', 5, 760, 380, 4, 0.7, z=8, show=False), at(7, 0.5), d=0.14, frm=1.8, dy=-20)
n2 = piece('n200', 5, 540, 1000, -4, 0.95, z=9, show=False); slap(n2, at(7, 0.75), d=0.16, frm=2.0, dr=8, dy=0); boil(n2, at(7, 0.75) + 0.3, s[8], amp=0.7)
sfx('impact-bass-2.mp3', at(7, 0.75), 0.5, 2.5); shake(at(7, 0.78))
slap(piece('l_meeting', 5, 540, 1180, 2, z=9, show=False), at(7, 0.85), dy=-20)
slap(piece('l_srcB', 5, 540, 1300, -1, z=8, show=False), at(7, 0.9), dy=-20)
zoom(at(7, 0.7), 1.1, '50% 55%', 0.5); zoom(s[8] - 0.6, 1.0, '50% 50%', 0.4); drift(s[7], s[8])

# S6 the question (one-word answer), held to the end so the Reel loops
cam(6, s[8] - 0.15); sfx('whoosh.mp3', s[8] - 0.2, 0.35, 0.57)
q = piece('q', 6, 540, 620, -3, 1.0, z=8, show=False)
slap(q, s[8] + 0.03, d=0.16, frm=1.7, dr=8, dy=0); boil(q, s[8] + 0.4, TOTAL, amp=0.7)
sfx('impact-bass-1.mp3', s[8] + 0.03, 0.4, 2.1)
slap(piece('c_spurs_s', 6, 540, 1080, 4, 0.9, z=7, show=False), s[8] + 0.35, d=0.14, frm=1.6, dr=-10, dy=0)
slap(piece('cball', 6, 250, 1150, 0, 1.0, z=6, show=False), s[8] + 0.5, d=0.14, frm=1.8, dr=40, dy=0)
slap(piece('bat', 6, 860, 1050, 22, 0.6, z=5, show=False), s[8] + 0.6, d=0.16, frm=1.5, dr=12)
zoom(s[8] + 0.2, 1.06, '50% 40%', TOTAL - s[8] - 0.25); drift(s[8], TOTAL)

# captions: one line each (<= ~24 characters at 64 px), word-by-word, timed to the VO
C = [(0, 0.0, 'Tottenham were started'), (0, 0.58, 'by schoolboys.'), (1, 0.0, 'From a cricket club.'),
     (2, 0.0, '1882. The boys of'), (2, 0.3, 'Hotspur Cricket Club'), (2, 0.58, 'want a sport'), (2, 0.75, 'for the winter.'),
     (3, 0.0, 'So they start'), (3, 0.22, 'a football club.'), (3, 0.45, 'Same name.'), (3, 0.66, 'Sixpence to join.'),
     (4, 0.0, 'Hotspur? That was'), (4, 0.28, 'Harry Hotspur.'), (4, 0.5, 'Sir Henry Percy,'), (4, 0.75, 'a medieval knight.'),
     (5, 0.0, "He's why there's"), (5, 0.42, 'a cockerel on the crest.'),
     (6, 0.0, '1884. Mix-ups with'), (6, 0.3, 'another Hotspur.'), (6, 0.56, 'So they become'), (6, 0.72, 'Tottenham Hotspur.'),
     (7, 0.0, 'Today, the'), (7, 0.18, "schoolboys' club"), (7, 0.42, 'meets Arsenal'), (7, 0.62, 'for the 200th time.'),
     (8, 0.0, 'Did you know?'), (8, 0.45, 'Yes or no.')]
for k, (i, f, t) in enumerate(C):
    t0 = at(i, f)
    t1 = at(*C[k + 1][:2]) - (0.05 if C[k + 1][1] == 0 else 0) if k + 1 < len(C) else TOTAL
    cap(t, t0, t1)

exec(tail)
