"""ST-06 Messi quit Argentina in 2016 / won the World Cup in 2022 story Reel (collage style, from st05/st04). Kit (piece/slap/
word/cam/cap/...) and writer from cs01/build.py; cue times from vo/script.json (gen_vo.py). Eight stations. Facts: FACTS.md.
One CC BY 2.0 photo (Messi in 2010, Saadick Dhansay, labelled on screen); nobody is drawn. Neutral wording; no quotes."""
import json, numpy as np, soundfile as sf
S = json.load(open('vo/script.json'))
s = [d['start'] for d in S]
e = [d['start'] + d['dur'] for d in S]
END = round(e[-1] + 0.9, 2)
sr = 24000; vo = np.zeros(int(END * sr))
for i, x in enumerate(S):
    a, _ = sf.read(f'vo/p{i:03d}.wav'); k = int(x['start'] * sr); vo[k:k + len(a)] = a
sf.write('assets/audio/vo.wav', vo, sr)
json.dump(dict(s=s, e=e, END=END), open('vo/times.json', 'w'))

src = open('../cs01/build.py').read().replace('TOTAL = 23.22', f'TOTAL = {END}').replace('{6 * W + 80}px', '{8 * W + 80}px')
head, rest = src.split('# ================================================================= dressing')
tail = rest.split('# ================================================================= write')[1]
exec(head)


def shake(t):
    js.append(f'tl.fromTo("#cam",{{x:0}},{{x:10,duration:0.035,yoyo:true,repeat:5,ease:"none",immediateRender:false}},{t:.3f});')


def at(i, f): return s[i] + S[i]['dur'] * f


def zoom(t, sc, org, d): js.append(f'tl.to("#cam",{{scale:{sc},transformOrigin:"{org}",duration:{d:.2f},ease:"power1.inOut"}},{t:.3f});')


def fade(p, t): js.append(f'tl.to("#{p[0]}",{{opacity:0,duration:0.1}},{t:.3f});')


def hit(p, t, snd='impact-bass-1.mp3', frm=1.9, dr=8, dy=0, d=0.14):
    slap(p, t, d=d, frm=frm, dr=dr, dy=dy)
    sfx(snd, t, {'impact-bass-1.mp3': 0.4, 'impact-bass-2.mp3': 0.45, 'pop.mp3': 0.6, 'key-press.mp3': 0.6}[snd],
        {'impact-bass-1.mp3': 2.1, 'impact-bass-2.mp3': 2.5, 'pop.mp3': 0.7, 'key-press.mp3': 0.43}[snd])


piece('news2', 0, 860, 1180, 4, z=1); piece('news1', 1, 540, 1250, -2, z=1); piece('news2', 2, 240, 800, -3.5, z=1)
piece('news1', 3, 560, 1200, 177, z=1); piece('news1', 4, 800, 300, 5, z=1); piece('news1', 5, 520, 330, -2, z=1)
piece('news2', 6, 300, 900, -4, z=1); piece('news1', 7, 540, 1250, 3, z=1)

# S0 HOOK "Messi quit Argentina in 2016." / "Six years later, he won the World Cup."
# frame 0: MESSI (ransom) + the photo sticker (hero) already moving; 2016 by 0.08 s; the claim sticker at 1.35 s
d0 = piece('disc_red', 0, 780, 860, 0, 1.0, z=2, show=False); slap(d0, 0.0, d=0.16, frm=0.5, dr=20, dy=0)
pm = piece('p_messi', 0, 790, 860, 3, 0.88, z=4, show=False); slap(pm, 0.0, d=0.16, frm=1.15, dr=-5, dy=-30)
js.append(f'tl.fromTo("#{pm[0]}",{{y:0}},{{y:-22,duration:{s[2]:.2f},ease:"none",immediateRender:false}},0.16);')
word('w_messi', 0, 540, 215, 0.0, stag=0.0, z=8, t_end=s[2])
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake(0.15)
n16 = piece('n2016', 0, 260, 540, -5, 0.8, z=9, show=False); slap(n16, 0.08, d=0.14, frm=1.9, dr=8, dy=0); sfx('pop.mp3', 0.08, 0.5, 0.7)
cl = piece('l_claim', 0, 380, 1180, -4, 0.95, z=11, show=False); slap(cl, 1.35, d=0.14, frm=2.0, dr=8, dy=0)
sfx('impact-bass-1.mp3', 1.35, 0.45, 2.1); shake(1.37); boil(cl, 1.6, s[1], amp=0.7)
lp = piece('l_p2010', 0, 800, 1362, 0, 1.0, z=10, show=False); slap(lp, 0.5, dy=0)
# "Six years later, he won the World Cup."
fade(n16, s[1] - 0.05); fade(cl, s[1] - 0.05); sfx('whoosh.mp3', s[1] - 0.05, 0.35, 0.57)
l6 = piece('l_6yrs', 0, 290, 540, -4, 0.95, z=9, show=False); hit(l6, s[1] + 0.05, 'impact-bass-2.mp3', frm=1.6, dr=-8); shake(s[1] + 0.1)
st0 = piece('star', 0, 230, 850, -8, 0.6, z=6, show=False); hit(st0, at(1, 0.35), 'pop.mp3', frm=1.6, dr=40, d=0.2)
js.append(f'tl.to("#{st0[0]}",{{rotation:6,duration:{s[2] - at(1, 0.5):.2f},ease:"steps(8)"}},{at(1, 0.5):.3f});')
lw = piece('l_wcwon', 0, 480, 1190, -3, 0.9, z=12, show=False); hit(lw, at(1, 0.62), 'impact-bass-1.mp3', frm=2.1); shake(at(1, 0.64))
boil(lw, at(1, 0.8), s[2], amp=0.8); sfx('sparkle.mp3', at(1, 0.66), 0.25, 1.0)
zoom(0.3, 1.08, '55% 40%', 1.3); zoom(1.9, 1.0, '45% 58%', 0.6); zoom(s[1], 1.07, '35% 35%', 1.0)
zoom(at(1, 0.6), 1.08, '50% 62%', 1.0); drift(0.2, s[2])

# S1 "June 2016: the Copa America final against Chile went to penalties."
cam(1, s[2] - 0.15); sfx('whoosh-cinematic.mp3', s[2] - 0.2, 0.4, 1.0)
lj = piece('l_jun16', 1, 540, 280, -3, 0.9, z=8, show=False); hit(lj, s[2] + 0.05, 'impact-bass-1.mp3', frm=1.8, d=0.16)
lc = piece('l_copa', 1, 540, 450, 2, 1.0, z=9, show=False); hit(lc, at(2, 0.16), 'key-press.mp3', frm=1.8, dr=-6)
fa = piece('flag_arg', 1, 300, 700, -5, 1.0, z=6, show=False); hit(fa, at(2, 0.32), 'pop.mp3', frm=1.7, dr=-8, dy=-20)
fc = piece('flag_chi', 1, 790, 710, 5, 1.0, z=6, show=False); hit(fc, at(2, 0.4), 'pop.mp3', frm=1.7, dr=8, dy=-20)
lv = piece('l_vs', 1, 540, 930, -2, 1.0, z=9, show=False); hit(lv, at(2, 0.48), 'impact-bass-2.mp3', frm=1.9); shake(at(2, 0.5))
l00 = piece('l_00', 1, 540, 1075, 1, 1.0, z=9, show=False); hit(l00, at(2, 0.64), 'key-press.mp3', frm=1.6)
lpn = piece('l_pens', 1, 540, 1240, -3, 1.0, z=11, show=False); hit(lpn, at(2, 0.8), 'impact-bass-1.mp3', frm=2.1); shake(at(2, 0.82))
boil(lpn, at(2, 0.9), s[3], amp=0.8)
zoom(s[2] + 0.1, 1.07, '50% 22%', 1.0); zoom(at(2, 0.3), 1.0, '50% 40%', 0.3); zoom(at(2, 0.36), 1.07, '50% 40%', 1.2)
zoom(at(2, 0.62), 1.0, '50% 55%', 0.3); zoom(at(2, 0.7), 1.08, '50% 62%', 1.4); drift(s[2], s[3])

# S2 "Messi took Argentina's first. Over the bar."  (our goal frame + our ball; no footage)
cam(2, s[3] - 0.15); sfx('whoosh.mp3', s[3] - 0.2, 0.35, 0.57)
lf = piece('l_first', 2, 540, 280, -2, 1.0, z=8, show=False); hit(lf, s[3] + 0.05, 'impact-bass-1.mp3', frm=1.8, d=0.16)
gl = piece('goal', 2, 540, 720, 0, 1.15, z=4, show=False); hit(gl, at(3, 0.12), 'key-press.mp3', frm=1.4, dr=-4, dy=-20, d=0.16)
bl = piece('ball', 2, 470, 1240, 0, 0.32, z=7, show=False); hit(bl, at(3, 0.25), 'pop.mp3', frm=1.5, dr=20)
js.append(f'tl.to("#{bl[0]}",{{x:150,y:-880,rotation:540,scale:0.24,duration:0.55,ease:"power1.out"}},{at(3, 0.55):.3f});')
sfx('whoosh.mp3', at(3, 0.55), 0.4, 0.57)
so = piece('stamp_over', 2, 540, 1020, -9, 1.1, z=10, show=False); hit(so, at(3, 0.72), 'impact-bass-2.mp3', frm=2.2); shake(at(3, 0.74))
boil(so, at(3, 0.85), s[4], amp=0.8)
zoom(s[3] + 0.1, 1.06, '50% 40%', 0.9); zoom(at(3, 0.5), 1.0, '50% 40%', 0.3); zoom(at(3, 0.72), 1.08, '50% 50%', 1.0); drift(s[3], s[4])

# S3 "Chile won. His fourth lost final with Argentina." / "That night, at 29, he quit Argentina."
cam(3, s[4] - 0.15); sfx('whoosh-cinematic.mp3', s[4] - 0.2, 0.4, 1.0)
lch = piece('l_chile', 3, 440, 290, -3, 1.0, z=8, show=False); hit(lch, s[4] + 0.05, 'impact-bass-1.mp3', frm=1.8, d=0.16)
fc3 = piece('flag_chi', 3, 860, 300, 8, 0.55, z=7, show=False); hit(fc3, at(4, 0.18), 'pop.mp3', frm=1.7, dr=-8)
l4 = piece('l_fourth', 3, 540, 520, 2, 1.0, z=9, show=False); hit(l4, at(4, 0.4), 'impact-bass-2.mp3', frm=1.9, dr=-6); shake(at(4, 0.42))
lfn = piece('l_finals', 3, 540, 665, -1, 1.0, z=9, show=False); hit(lfn, at(4, 0.62), 'key-press.mp3', frm=1.6); sfx('typing.mp3', at(4, 0.62), 0.3, 1.0)
lnt = piece('l_night', 3, 300, 870, -4, 0.95, z=9, show=False); hit(lnt, s[5] + 0.03, 'impact-bass-1.mp3', frm=1.8)
n29 = piece('n29', 3, 790, 880, 4, 0.9, z=9, show=False); hit(n29, at(5, 0.3), 'pop.mp3', frm=1.9, dr=8)
sq = piece('stamp_quit', 3, 540, 1110, -8, 1.15, z=11, show=False); hit(sq, at(5, 0.6), 'impact-bass-2.mp3', frm=2.3); shake(at(5, 0.62))
boil(sq, at(5, 0.75), s[6], amp=0.9)
lov = piece('l_over', 3, 540, 1300, 1, 1.0, z=10, show=False); slap(lov, at(5, 0.8), dy=-10)
zoom(s[4] + 0.1, 1.07, '45% 20%', 1.2); zoom(at(4, 0.4), 1.0, '50% 35%', 0.3); zoom(at(4, 0.5), 1.06, '50% 35%', 1.2)
zoom(s[5] - 0.05, 1.0, '50% 55%', 0.3); zoom(s[5] + 0.3, 1.09, '50% 60%', 2.0); drift(s[4], s[6])

# S4 "Less than two months later, he came back."
cam(4, s[6] - 0.15); sfx('whoosh.mp3', s[6] - 0.2, 0.35, 0.57)
lau = piece('l_aug16', 4, 540, 290, -2, 0.9, z=8, show=False); hit(lau, s[6] + 0.05, 'impact-bass-1.mp3', frm=1.8, d=0.16)
l2m = piece('l_lt2m', 4, 540, 470, 2, 1.0, z=9, show=False); hit(l2m, at(6, 0.2), 'key-press.mp3', frm=1.8, dr=-6)
p4 = piece('p_messi_s', 4, 330, 960, -3, 0.85, z=5, show=False); hit(p4, at(6, 0.36), 'pop.mp3', frm=1.3, dr=6, dy=-30, d=0.16)
fa4 = piece('flag_arg', 4, 800, 760, 6, 0.75, z=4, show=False); hit(fa4, at(6, 0.44), 'pop.mp3', frm=1.6, dr=-8)
lp4 = piece('l_p2010', 4, 330, 1335, 0, 0.9, z=10, show=False); slap(lp4, at(6, 0.4), dy=0)
sb = piece('stamp_back', 4, 750, 1080, -10, 1.0, z=10, show=False); hit(sb, at(6, 0.66), 'impact-bass-2.mp3', frm=2.2); shake(at(6, 0.68))
boil(sb, at(6, 0.8), s[7], amp=0.8)
zoom(s[6] + 0.1, 1.06, '50% 22%', 0.8); zoom(at(6, 0.4), 1.08, '55% 55%', 1.4); drift(s[6], s[7])

# S5 "2021: he won the Copa America. His first major title with Argentina."
cam(5, s[7] - 0.15); sfx('whoosh-cinematic.mp3', s[7] - 0.2, 0.4, 1.0)
n21 = piece('n2021', 5, 540, 280, -3, 0.85, z=8, show=False); hit(n21, s[7] + 0.05, 'impact-bass-1.mp3', frm=1.8, d=0.16)
lcw = piece('l_copawin', 5, 540, 470, 2, 1.0, z=9, show=False); hit(lcw, at(7, 0.16), 'impact-bass-2.mp3', frm=1.9, dr=-6); shake(at(7, 0.18))
lbr = piece('l_bra', 5, 540, 615, -1, 1.0, z=9, show=False); hit(lbr, at(7, 0.32), 'key-press.mp3', frm=1.6)
d5 = piece('disc_red', 5, 540, 880, 0, 0.55, z=2, show=False); slap(d5, at(7, 0.44), d=0.16, frm=0.5, dr=20, dy=0)
st5 = piece('star', 5, 540, 870, -8, 0.8, z=5, show=False); hit(st5, at(7, 0.5), 'impact-bass-2.mp3', frm=1.6, dr=40, d=0.2); shake(at(7, 0.52))
js.append(f'tl.to("#{st5[0]}",{{rotation:10,duration:{s[8] - at(7, 0.65):.2f},ease:"steps(9)"}},{at(7, 0.65):.3f});'); sfx('sparkle.mp3', at(7, 0.55), 0.3, 1.0)
lfm = piece('l_firstmaj', 5, 540, 1150, -2, 1.0, z=10, show=False); hit(lfm, at(7, 0.6), 'impact-bass-1.mp3', frm=2.0, dr=-6); shake(at(7, 0.62))
fa5 = piece('flag_arg', 5, 540, 1300, 2, 0.6, z=9, show=False); hit(fa5, at(7, 0.82), 'pop.mp3', frm=1.6)
zoom(s[7] + 0.1, 1.06, '50% 22%', 1.2); zoom(at(7, 0.3), 1.0, '50% 40%', 0.3); zoom(at(7, 0.4), 1.08, '50% 48%', 1.4)
zoom(at(7, 0.6), 1.0, '50% 55%', 0.3); zoom(at(7, 0.66), 1.08, '50% 62%', 1.8); drift(s[7], s[8])

# S6 "2022: the World Cup final. Messi scored twice. Argentina won, on penalties."
cam(6, s[8] - 0.15); sfx('whoosh.mp3', s[8] - 0.2, 0.35, 0.57)
n22 = piece('n2022', 6, 540, 270, -2, 0.85, z=8, show=False); hit(n22, s[8] + 0.05, 'impact-bass-1.mp3', frm=1.8, d=0.16)
lwf = piece('l_wcf', 6, 540, 450, 2, 0.95, z=9, show=False); hit(lwf, at(8, 0.14), 'impact-bass-2.mp3', frm=1.9, dr=-6); shake(at(8, 0.16))
p6 = piece('p_messi_s', 6, 320, 930, 3, 0.85, z=5, show=False); hit(p6, at(8, 0.3), 'pop.mp3', frm=1.3, dr=-6, dy=-30, d=0.16)
lp6 = piece('l_p2010', 6, 300, 1360, 0, 0.9, z=13, show=False); slap(lp6, at(8, 0.34), dy=0)
ltw = piece('l_twice', 6, 760, 790, 5, 0.9, z=9, show=False); hit(ltw, at(8, 0.42), 'impact-bass-1.mp3', frm=2.0); shake(at(8, 0.44))
b6 = piece('ball', 6, 760, 1010, 0, 0.2, z=8, show=False); hit(b6, at(8, 0.5), 'pop.mp3', frm=1.6, dr=30)
b6b = piece('ball', 6, 880, 1030, 0, 0.2, z=8, show=False); hit(b6b, at(8, 0.56), 'pop.mp3', frm=1.6, dr=-30)
l33 = piece('l_333', 6, 540, 1170, -1, 1.0, z=10, show=False); hit(l33, at(8, 0.68), 'key-press.mp3', frm=1.6)
sc = piece('stamp_champ', 6, 600, 1300, -6, 0.95, z=12, show=False); hit(sc, at(8, 0.84), 'impact-bass-2.mp3', frm=2.2); shake(at(8, 0.86))
boil(sc, at(8, 0.92), s[9], amp=0.8); sfx('sparkle.mp3', at(8, 0.86), 0.3, 1.0)
zoom(s[8] + 0.1, 1.06, '50% 22%', 1.0); zoom(at(8, 0.28), 1.0, '50% 45%', 0.3); zoom(at(8, 0.34), 1.08, '50% 48%', 1.6)
zoom(at(8, 0.64), 1.0, '50% 60%', 0.3); zoom(at(8, 0.7), 1.08, '55% 66%', 1.6); drift(s[8], s[9])

# S7 the question, then the follow-hook (ST-07, in the queue for Sun 13 Dec), credits small above the caption band
cam(7, s[9] - 0.15); sfx('whoosh.mp3', s[9] - 0.2, 0.35, 0.57)
q = piece('q', 7, 540, 430, -3, 1.0, z=8, show=False)
slap(q, s[9] + 0.03, d=0.16, frm=1.7, dr=8, dy=0); boil(q, s[9] + 0.4, TOTAL, amp=0.7)
sfx('impact-bass-1.mp3', s[9] + 0.03, 0.4, 2.1)
tm = piece('l_tomorrow', 7, 540, 770, -2, 1.0, z=9, show=False); slap(tm, s[10] + 0.02, d=0.14, frm=1.8, dy=0); sfx('impact-bass-2.mp3', s[10] + 0.02, 0.45, 2.5)
nx1 = piece('l_next1', 7, 540, 910, 2, 1.0, z=10, show=False); slap(nx1, at(10, 0.25), d=0.14, frm=1.9, dr=6, dy=0); sfx('pop.mp3', at(10, 0.25), 0.6, 0.7)
for k, nm in enumerate(('l_photo', 'l_srcA', 'l_drawn', 'l_notaff')):
    slap(piece(nm, 7, 540, 1150 + 34 * k, 0, 1.0, z=10, show=False), s[9] + 0.3, dy=0)
zoom(s[9] + 0.2, 1.04, '50% 30%', s[10] - s[9]); zoom(s[10], 1.0, '50% 50%', 0.3); drift(s[9], TOTAL)

# captions: one line each (<= 22 characters at 64 px), timed to the VO by character share of each spoken line
C = [(0, ['Messi quit Argentina', 'in 2016.']),
     (1, ['Six years later,', 'he won the World Cup.']),
     (2, ['June 2016:', 'the Copa América final', 'against Chile', 'went to penalties.']),
     (3, ['Messi took', "Argentina's first.", 'Over the bar.']),
     (4, ['Chile won.', 'His fourth lost final', 'with Argentina.']),
     (5, ['That night, at 29,', 'he quit Argentina.']),
     (6, ['Less than two months', 'later, he came back.']),
     (7, ['2021: he won', 'the Copa América.', 'His first major title', 'with Argentina.']),
     (8, ['2022: World Cup final.', 'Messi scored twice.', 'Argentina won', 'on penalties.']),
     (9, ['Would you have quit?']),
     (10, ['Tomorrow: Derby 249', 'finished 1–1.'])]
flat = []
for i, chunks in C:
    tot = sum(len(c) for c in chunks); acc = 0
    for c in chunks:
        flat.append((i, acc / tot, c)); acc += len(c)
for k, (i, f, t) in enumerate(flat):
    t0 = at(i, f) if k else 0.0
    t1 = at(*flat[k + 1][:2]) - (0.05 if flat[k + 1][1] == 0 else 0) if k + 1 < len(flat) else TOTAL
    cap(t, t0, t1)

exec(tail)

# frame-0 rule: the first caption is fully on screen at 0.0 (no word-by-word build)
_h = open('compositions/collage.html').read().split('\n')
_h = [l for l in _h if '"#c0w' not in l and '"#c0 .cw:not' not in l]
open('compositions/collage.html', 'w').write('\n'.join(_h))
