"""ST-32 Florian Wirtz, "from flop to hit: what changed?" story Reel (photo-collage / kinetic-type look, from st06).
Kit (piece/slap/word/cam/cap/...) and writer from cs01/build.py; cue times from vo/script.json (gen_vo.py).
Ten stations. Facts: FACTS.md (nine checked facts, nothing else). Type, numbers and paper shapes only: no photo,
no footage, no crests, nobody drawn. "Flop" appears only as what people called him; the one quote is Carragher's."""
import json, numpy as np, soundfile as sf
S = json.load(open('vo/script.json'))
s = [d['start'] for d in S]
e = [d['start'] + d['dur'] for d in S]
END = round(e[-1] + 0.24, 2)
sr = 24000; vo = np.zeros(int(END * sr))
for i, x in enumerate(S):
    a, _ = sf.read(f'vo/p{i:03d}.wav'); k = int(x['start'] * sr); vo[k:k + len(a)] = a
sf.write('assets/audio/vo.wav', vo, sr)
json.dump(dict(s=s, e=e, END=END), open('vo/times.json', 'w'))

src = open('../cs01/build.py').read().replace('TOTAL = 23.22', f'TOTAL = {END}').replace('{6 * W + 80}px', '{10 * W + 80}px')
head, rest = src.split('# ================================================================= dressing')
tail = rest.split('# ================================================================= write')[1]
exec(head)
VOL = {'impact-bass-1.mp3': 0.4, 'impact-bass-2.mp3': 0.45, 'pop.mp3': 0.6, 'key-press.mp3': 0.6}
DUR = {'impact-bass-1.mp3': 2.1, 'impact-bass-2.mp3': 2.5, 'pop.mp3': 0.7, 'key-press.mp3': 0.43}


def shake(t):
    js.append(f'tl.fromTo("#cam",{{x:0}},{{x:10,duration:0.035,yoyo:true,repeat:5,ease:"none",immediateRender:false}},{t:.3f});')


def at(i, f): return s[i] + S[i]['dur'] * f


def zoom(t, sc, org, d): js.append(f'tl.to("#cam",{{scale:{sc},transformOrigin:"{org}",duration:{d:.2f},ease:"power1.inOut"}},{t:.3f});')


def fade(p, t): js.append(f'tl.to("#{p[0]}",{{opacity:0,duration:0.1}},{t:.3f});')


def hit(p, t, snd='impact-bass-1.mp3', frm=1.9, dr=8, dy=0, d=0.14):
    slap(p, t, d=d, frm=frm, dr=dr, dy=dy); sfx(snd, t, VOL[snd], DUR[snd])


def P(img, st, cx, cy, rot=0, sc=1.0, z=5): return piece(img, st, cx, cy, rot, sc, z=z, show=False)


for st, (n, cx, cy, r) in enumerate([('news2', 860, 1180, 4), ('news1', 540, 1250, -2), ('news2', 240, 800, -3.5), ('news1', 560, 1200, 177),
                                     ('news1', 800, 300, 5), ('news2', 820, 900, 3), ('news1', 520, 330, -2), ('news2', 300, 900, -4),
                                     ('news1', 540, 1250, 3), ('news2', 800, 1000, -3)]):
    piece(n, st, cx, cy, r, z=1)

# S0 HOOK "Liverpool paid up to a reported £116m for Florian Wirtz."
# frame 0: the fee sheet (41% of the frame) and WIRTZ already moving; the claim strip (15 · 0 · 0) lands at 1.35 s
n116 = P('n116', 0, 540, 770, -2, 1.0, z=4); slap(n116, 0.0, d=0.16, frm=1.25, dr=-6, dy=-30)
js.append(f'tl.fromTo("#{n116[0]}",{{y:0}},{{y:-16,duration:{s[1] - 0.2:.2f},ease:"none",immediateRender:false}},0.16);')
word('w_wirtz', 0, 540, 215, 0.0, stag=0.0, z=8, t_end=s[1])
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake(0.15)
cl = P('l_claim', 0, 540, 1275, -3, 1.18, z=11); slap(cl, 1.35, d=0.14, frm=2.0, dr=8, dy=0)
sfx('impact-bass-1.mp3', 1.35, 0.45, 2.1); shake(1.37); boil(cl, 1.6, s[1], amp=0.7)
lf = P('l_from', 0, 540, 336, 1, 1.08, z=10); hit(lf, at(0, 0.55), 'key-press.mp3', frm=1.5, dr=-3)
zoom(0.3, 1.08, '50% 40%', 1.0); zoom(1.32, 1.0, '50% 60%', 0.3); zoom(1.7, 1.06, '50% 64%', 0.9)
zoom(at(0, 0.5), 1.0, '60% 50%', 0.3); zoom(at(0, 0.58), 1.07, '50% 26%', 1.0); zoom(at(0, 0.82), 1.03, '50% 45%', 0.8); drift(0.2, s[1])

# S1 "15 league games: no goals. No assists." / "People called him a flop."
cam(1, s[1] - 0.15); sfx('whoosh-cinematic.mp3', s[1] - 0.2, 0.4, 1.0)
l15 = P('l_15', 1, 540, 270, -2, 1.15, z=8); hit(l15, s[1] + 0.03, 'impact-bass-1.mp3', frm=1.8, d=0.16)
g0 = P('n_0g', 1, 470, 500, 3, 1.0, z=9); hit(g0, at(1, 0.42), 'impact-bass-2.mp3', frm=2.0, dr=-6); shake(at(1, 0.44)); boil(g0, at(1, 0.55), s[3], amp=0.7)
a0 = P('n_0a', 1, 600, 745, -3, 1.0, z=10); hit(a0, at(1, 0.74), 'impact-bass-1.mp3', frm=2.0); shake(at(1, 0.76)); boil(a0, at(1, 0.85), s[3], amp=0.7)
sh1 = P('shirt', 1, 300, 1090, -6, 0.66, z=6); hit(sh1, at(1, 0.2), 'pop.mp3', frm=1.5, dr=10, dy=-20, d=0.16)
lc = P('l_called', 1, 690, 975, 2, 1.0, z=9); hit(lc, s[2] + 0.02, 'key-press.mp3', frm=1.7, dr=-5)
sf_ = P('stamp_flop', 1, 720, 1140, -9, 1.0, z=12); hit(sf_, at(2, 0.62), 'impact-bass-2.mp3', frm=2.3); shake(at(2, 0.64)); boil(sf_, at(2, 0.75), s[3], amp=0.9)
fg = P('l_firstgoal', 1, 540, 1338, 0, 1.0, z=10); slap(fg, s[2] + 0.12, dy=-10)
zoom(s[1] + 0.1, 1.06, '50% 18%', 0.8); zoom(at(1, 0.4), 1.0, '50% 30%', 0.25); zoom(at(1, 0.48), 1.07, '50% 34%', 1.4)
zoom(s[2] - 0.05, 1.0, '55% 55%', 0.3); zoom(s[2] + 0.3, 1.06, '50% 60%', 1.2); drift(s[1], s[3])

# S2 "This autumn, Jamie Carragher said: 'Wirtz would not be in my Liverpool team.'"
cam(2, s[3] - 0.15); sfx('whoosh.mp3', s[3] - 0.2, 0.35, 0.57)
la = P('l_autumn', 2, 300, 260, -4, 1.0, z=8); hit(la, s[3] + 0.03, 'pop.mp3', frm=1.7)
lca = P('l_carra', 2, 540, 420, 2, 1.0, z=9); hit(lca, at(3, 0.14), 'impact-bass-1.mp3', frm=1.9, dr=-6); shake(at(3, 0.16))
q1 = P('q1', 2, 500, 700, -3, 1.12, z=9); hit(q1, at(3, 0.42), 'impact-bass-2.mp3', frm=1.8, dr=6); shake(at(3, 0.44))
q2 = P('q2', 2, 430, 890, 2, 1.12, z=10); hit(q2, at(3, 0.64), 'key-press.mp3', frm=1.8, dr=-6)
q3 = P('q3', 2, 560, 1085, -2, 1.18, z=11); hit(q3, at(3, 0.78), 'impact-bass-1.mp3', frm=2.1); shake(at(3, 0.8)); boil(q3, at(3, 0.88), s[4], amp=0.8)
zoom(s[3] + 0.1, 1.06, '45% 18%', 1.0); zoom(at(3, 0.38), 1.0, '50% 40%', 0.25); zoom(at(3, 0.46), 1.09, '50% 48%', 2.4); drift(s[3], s[4])

# S3 "Then November happened." / "A goal and an assist at Palace."
cam(3, s[4] - 0.15); sfx('whoosh-cinematic.mp3', s[4] - 0.2, 0.4, 1.0)
word('w_nov', 3, 540, 300, s[4] + 0.02, stag=0.03, maxw=960, z=8, t_end=s[6]); sfx('impact-bass-2.mp3', s[4] + 0.02, 0.45, 2.5); shake(s[4] + 0.2)
n26 = P('n2026', 3, 540, 520, -3, 1.0, z=7); hit(n26, at(4, 0.55), 'pop.mp3', frm=1.8)
lp = P('l_palace', 3, 540, 720, 2, 1.35, z=9); hit(lp, s[5] + 0.02, 'impact-bass-1.mp3', frm=1.7, dr=-5)
b3 = P('ball', 3, 250, 960, 0, 0.34, z=6); hit(b3, at(5, 0.12), 'pop.mp3', frm=1.6, dr=30)
js.append(f'tl.to("#{b3[0]}",{{rotation:200,x:40,duration:{s[6] - at(5, 0.2):.2f},ease:"steps(10)"}},{at(5, 0.2):.3f});')
p1g = P('n_1g', 3, 620, 935, -4, 1.0, z=9); hit(p1g, at(5, 0.22), 'impact-bass-2.mp3', frm=2.0); shake(at(5, 0.24))
p1a = P('n_1a', 3, 560, 1180, 3, 1.0, z=10); hit(p1a, at(5, 0.58), 'impact-bass-1.mp3', frm=2.0, dr=-6); shake(at(5, 0.6)); boil(p1a, at(5, 0.7), s[6], amp=0.7)
zoom(s[4] + 0.1, 1.07, '50% 18%', 1.1); zoom(s[5] - 0.05, 1.0, '50% 45%', 0.25); zoom(s[5] + 0.25, 1.08, '50% 55%', 1.4); drift(s[4], s[6])

# S4 "Same again against Man United. 4-0."
cam(4, s[6] - 0.15); sfx('whoosh.mp3', s[6] - 0.2, 0.35, 0.57)
l22 = P('l_22nov', 4, 540, 270, -3, 1.0, z=8); hit(l22, s[6] + 0.03, 'impact-bass-1.mp3', frm=1.8, d=0.16)
lu = P('l_utd', 4, 540, 450, 2, 1.1, z=9); hit(lu, at(6, 0.3), 'impact-bass-2.mp3', frm=1.9, dr=-6); shake(at(6, 0.32))
lag = P('l_again', 4, 540, 1240, -2, 1.12, z=10); hit(lag, at(6, 0.08), 'key-press.mp3', frm=1.7)
n40 = P('n_40', 4, 540, 820, -3, 1.25, z=11); hit(n40, at(6, 0.72), 'impact-bass-2.mp3', frm=2.2, dr=8); shake(at(6, 0.74)); boil(n40, at(6, 0.82), s[7], amp=0.9)
sfx('sparkle.mp3', at(6, 0.74), 0.25, 1.0)
zoom(s[6] + 0.1, 1.06, '50% 66%', 0.8); zoom(at(6, 0.3), 1.0, '50% 30%', 0.25); zoom(at(6, 0.7), 1.1, '50% 44%', 0.9); drift(s[6], s[7])

# S5 "That day he created 10 chances. The most in a Premier League game since 2015."
cam(5, s[7] - 0.15); sfx('whoosh-cinematic.mp3', s[7] - 0.2, 0.4, 1.0)
n10 = P('n_10', 5, 540, 520, -3, 1.0, z=8); hit(n10, at(7, 0.12), 'impact-bass-2.mp3', frm=2.0, dr=8); shake(at(7, 0.14)); boil(n10, at(7, 0.3), s[8], amp=0.6)
lch = P('l_chances', 5, 540, 890, 2, 1.1, z=9); hit(lch, at(7, 0.24), 'impact-bass-1.mp3', frm=1.9, dr=-6)
lo = P('l_open', 5, 540, 1030, -1, 1.0, z=9); hit(lo, at(7, 0.36), 'key-press.mp3', frm=1.6)
for k in range(10):                                            # ten balls, one per chance, counted in
    b = P('ball', 5, 98 + k * 98, 1150 + (8 if k % 2 else -8), 0, 0.15, z=7)
    slap(b, at(7, 0.1) + k * 0.09, d=0.1, frm=1.8, dr=40, dy=-20)
    if k % 3 == 0: sfx('pop.mp3', at(7, 0.1) + k * 0.09, 0.4, 0.7)
lm = P('l_most', 5, 540, 1290, -2, 1.28, z=11); hit(lm, at(7, 0.5), 'impact-bass-2.mp3', frm=2.0); shake(at(7, 0.52)); boil(lm, at(7, 0.62), s[8], amp=0.6)
zoom(s[7] + 0.1, 1.08, '50% 28%', 1.0); zoom(at(7, 0.34), 1.0, '50% 50%', 0.3); zoom(at(7, 0.48), 1.07, '50% 64%', 1.2)
zoom(at(7, 0.74), 1.0, '50% 50%', 0.3); zoom(at(7, 0.8), 1.05, '50% 35%', 1.0); drift(s[7], s[8])

# S6 "Player of the Month. His first."
cam(6, s[8] - 0.15); sfx('whoosh.mp3', s[8] - 0.2, 0.35, 0.57)
d6 = piece('disc_red', 6, 540, 700, 0, 0.72, z=2, show=False); slap(d6, s[8], d=0.16, frm=0.5, dr=20, dy=0)
st6 = P('star', 6, 540, 690, -8, 1.05, z=5); hit(st6, s[8] + 0.05, 'impact-bass-2.mp3', frm=1.6, dr=40, d=0.2); shake(s[8] + 0.1)
js.append(f'tl.to("#{st6[0]}",{{rotation:10,duration:{s[9] - s[8] - 0.3:.2f},ease:"steps(8)"}},{s[8] + 0.25:.3f});'); sfx('sparkle.mp3', s[8] + 0.1, 0.3, 1.0)
lpl = P('l_pl', 6, 540, 215, -2, 1.0, z=8); slap(lpl, s[8] + 0.05, dy=-20)
lpo = P('l_potm', 6, 540, 350, 2, 1.12, z=9); hit(lpo, s[8] + 0.1, 'impact-bass-1.mp3', frm=1.9, dr=-6)
ln6 = P('l_nov26', 6, 540, 1010, -2, 1.0, z=9); hit(ln6, at(8, 0.4), 'key-press.mp3', frm=1.7)
sf6 = P('stamp_first', 6, 560, 1210, -7, 1.2, z=11); hit(sf6, at(8, 0.68), 'impact-bass-2.mp3', frm=2.2); shake(at(8, 0.7)); boil(sf6, at(8, 0.8), s[9], amp=0.8)
zoom(s[8] + 0.1, 1.07, '50% 32%', 0.9); zoom(at(8, 0.6), 1.0, '50% 55%', 0.25); zoom(at(8, 0.7), 1.07, '50% 62%', 0.8); drift(s[8], s[9])

# S7 "Villa away. 2-0 down." / "Wirtz: 1 goal, 2 assists. 5-2."
cam(7, s[9] - 0.15); sfx('whoosh-cinematic.mp3', s[9] - 0.2, 0.4, 1.0)
l30 = P('l_30dec', 7, 540, 265, -3, 1.0, z=8); hit(l30, s[9] + 0.03, 'impact-bass-1.mp3', frm=1.8, d=0.16)
lv = P('l_villa', 7, 540, 440, 2, 1.12, z=9); hit(lv, at(9, 0.2), 'key-press.mp3', frm=1.8, dr=-6)
l20 = P('l_20down', 7, 540, 650, -3, 1.0, z=10); hit(l20, at(9, 0.55), 'impact-bass-2.mp3', frm=2.1); shake(at(9, 0.57)); boil(l20, at(9, 0.7), s[11], amp=0.6)
sh7 = P('shirt', 7, 250, 960, -5, 0.68, z=6); hit(sh7, s[10] + 0.02, 'pop.mp3', frm=1.5, dr=10, dy=-20, d=0.16); boil(sh7, s[10] + 0.2, s[11], amp=1.0)
v1 = P('n_v1g', 7, 720, 820, 3, 1.0, z=9); hit(v1, at(10, 0.24), 'impact-bass-1.mp3', frm=2.0, dr=-6)
v2 = P('n_v2a', 7, 730, 975, -2, 1.0, z=10); hit(v2, at(10, 0.5), 'impact-bass-1.mp3', frm=2.0); shake(at(10, 0.52))
n52 = P('n_52', 7, 640, 1200, -4, 0.85, z=12); hit(n52, at(10, 0.8), 'impact-bass-2.mp3', frm=2.3, dr=8); shake(at(10, 0.82)); sfx('sparkle.mp3', at(10, 0.82), 0.3, 1.0)
lft = P('l_ft', 7, 540, 1362, 0, 1.0, z=13); slap(lft, at(10, 0.86), dy=-10)
zoom(s[9] + 0.1, 1.07, '50% 22%', 1.2); zoom(s[10] - 0.05, 1.0, '50% 50%', 0.25); zoom(s[10] + 0.25, 1.08, '58% 52%', 1.2)
zoom(at(10, 0.76), 1.0, '50% 60%', 0.2); zoom(at(10, 0.84), 1.07, '50% 64%', 0.6); drift(s[9], s[11])

# S8 "So what changed?" / "The numbers say he was creating chances all along. The end product caught up."
cam(8, s[11] - 0.15); sfx('whoosh.mp3', s[11] - 0.2, 0.35, 0.57)
q = P('q', 8, 540, 440, -3, 1.0, z=8); slap(q, s[11] + 0.03, d=0.16, frm=1.7, dr=8, dy=0); boil(q, s[11] + 0.4, s[13], amp=0.7)
sfx('impact-bass-1.mp3', s[11] + 0.03, 0.4, 2.1); shake(s[11] + 0.1)
lnm = P('l_numbers', 8, 540, 730, 1, 1.0, z=9); hit(lnm, s[12] + 0.02, 'key-press.mp3', frm=1.6)
lal = P('l_along', 8, 540, 860, -2, 1.12, z=10); hit(lal, at(12, 0.14), 'impact-bass-2.mp3', frm=1.9, dr=-6); shake(at(12, 0.16))
lpr = P('l_poor', 8, 540, 1000, 2, 1.0, z=9); hit(lpr, at(12, 0.38), 'pop.mp3', frm=1.7)
lcu = P('l_caught', 8, 540, 1170, -3, 1.1, z=11); hit(lcu, at(12, 0.68), 'impact-bass-2.mp3', frm=2.1); shake(at(12, 0.7)); boil(lcu, at(12, 0.8), s[13], amp=0.8)
lsb = P('l_srcB', 8, 540, 1320, 0, 1.0, z=10); slap(lsb, at(12, 0.8), dy=-10)
zoom(s[11] + 0.1, 1.07, '50% 24%', 0.9); zoom(s[12] - 0.05, 1.0, '50% 45%', 0.25); zoom(s[12] + 0.3, 1.06, '50% 45%', 1.6)
zoom(at(12, 0.64), 1.0, '50% 55%', 0.25); zoom(at(12, 0.72), 1.08, '50% 60%', 1.2); drift(s[11], s[13])

# S9 "Send this to the Liverpool fan who wanted him sold." + credits, clear of the caption band
cam(9, s[13] - 0.15); sfx('whoosh-cinematic.mp3', s[13] - 0.2, 0.4, 1.0)
ls = P('l_send', 9, 540, 300, -3, 1.0, z=8); hit(ls, s[13] + 0.03, 'impact-bass-1.mp3', frm=1.8, d=0.16)
lfn = P('l_fan', 9, 540, 480, 2, 1.1, z=9); hit(lfn, at(13, 0.25), 'impact-bass-2.mp3', frm=2.0, dr=-6); shake(at(13, 0.27))
lso = P('l_sold', 9, 540, 670, -2, 1.1, z=10); hit(lso, at(13, 0.55), 'impact-bass-1.mp3', frm=2.0); shake(at(13, 0.57)); boil(lso, at(13, 0.65), TOTAL, amp=0.8)
sh9 = P('shirt', 9, 540, 960, 4, 0.7, z=6); hit(sh9, at(13, 0.1), 'pop.mp3', frm=1.5, dr=-10, dy=-20, d=0.16); boil(sh9, at(13, 0.2), TOTAL, amp=1.2)
for k, nm in enumerate(('l_srcA', 'l_drawn', 'l_notaff')):
    slap(P(nm, 9, 540, 1240 + 38 * k, 0, 1.0, z=10), s[13] + 0.3, dy=0)
zoom(s[13] + 0.1, 1.06, '50% 28%', 1.4); zoom(at(13, 0.6), 1.03, '50% 40%', 1.2); drift(s[13], TOTAL)

# captions: one line each (<= 22 characters at 64 px), timed to the VO by character share of each spoken line
C = [(0, ['Liverpool paid up to', 'a reported £116m', 'for Florian Wirtz.']),
     (1, ['15 league games:', '0 goals. 0 assists.']),
     (2, ['People called him', 'a flop.']),
     (3, ['This autumn,', 'Jamie Carragher said:', '“Wirtz would not be', 'in my Liverpool team.”']),
     (4, ['Then November', 'happened.']),
     (5, ['A goal and an assist', 'at Palace.']),
     (6, ['Same again against', 'Man United. 4-0.']),
     (7, ['That day he created', '10 chances.', 'The most in a Premier', 'League game since 2015.']),
     (8, ['Player of the Month.', 'His first.']),
     (9, ['Villa away.', '2-0 down.']),
     (10, ['Wirtz: 1 goal,', '2 assists. 5-2.']),
     (11, ['So what changed?']),
     (12, ['The numbers say he was', 'creating chances', 'all along.', 'The end product', 'caught up.']),
     (13, ['Send this to the', 'Liverpool fan who', 'wanted him sold.'])]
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
print('END', END)
