"""ST-02 Messi napkin-contract story Reel (collage style, from st01). Kit (piece/slap/word/cam/cap/...) and writer from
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


def fade(p, t): js.append(f'tl.to("#{p[0]}",{{opacity:0,duration:0.1}},{t:.3f});')


piece('news2', 0, 860, 1180, 4, z=1); piece('news1', 1, 540, 1250, -2, z=1); piece('news2', 2, 240, 800, -3.5, z=1)
piece('news1', 3, 560, 1200, 177, z=1); piece('news2', 4, 820, 820, 3, z=1); piece('news1', 5, 520, 330, -2, z=1)
piece('news2', 6, 300, 900, -4, z=1)

# S0 HOOK "Messi's first Barcelona contract was a napkin. It sold for £762,400."
# frame 0: Messi (photo sticker, hero) + NAPKIN slamming; the price lands at 1.2 s, the napkin when it is named
d0 = piece('disc_red', 0, 640, 880, 0, 1.0, z=2, show=False); slap(d0, 0.0, d=0.16, frm=0.5, dr=20, dy=0)
pm = piece('p_messi', 0, 760, 900, 3, 0.95, z=4, show=False); slap(pm, 0.0, d=0.16, frm=1.15, dr=-5, dy=-30)
js.append(f'tl.fromTo("#{pm[0]}",{{y:0}},{{y:-26,duration:{s[1]:.2f},ease:"none",immediateRender:false}},0.16);')
word('w_napkin', 0, 540, 220, 0.0, stag=0.0, z=8, t_end=s[1])
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake(0.15)
n7 = piece('n762', 0, 330, 520, -5, 0.8, z=9, show=False); slap(n7, 1.2, d=0.14, frm=2.0, dr=8, dy=0); sfx('impact-bass-1.mp3', 1.2, 0.45, 2.1)
st0 = piece('stripes', 0, 300, 760, 4, 0.62, z=7, show=False); slap(st0, 2.0, d=0.14, frm=1.7, dy=-20); sfx('pop.mp3', 2.0, 0.6, 0.7)
nb = piece('napkin_blank', 0, 330, 1080, -7, 0.5, z=6, show=False); slap(nb, at(0, 0.38), d=0.16, frm=1.6, dr=10, dy=-30)
sfx('whoosh.mp3', at(0, 0.38) - 0.05, 0.35, 0.57)
lfc = piece('l_firstcontract', 0, 330, 1300, -2, 0.95, z=8, show=False); slap(lfc, at(0, 0.48), dy=-20); sfx('key-press.mp3', at(0, 0.48), 0.6, 0.43)
ss0 = piece('stamp_sold', 0, 380, 1080, -12, 0.9, z=10, show=False); slap(ss0, at(0, 0.68), d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(0, 0.68), 0.45, 2.5); shake(at(0, 0.7))
boil(n7, at(0, 0.8), s[1], amp=0.8)
zoom(0.3, 1.08, '45% 40%', 1.3); zoom(2.4, 1.0, '40% 60%', 0.8); zoom(at(0, 0.66), 1.07, '35% 55%', 1.2); drift(0.2, s[1])

# S1 "December 2000. Messi was 13." / "He needed a club to pay for his growth hormone treatment."
cam(1, s[1] - 0.15); sfx('whoosh-cinematic.mp3', s[1] - 0.2, 0.4, 1.0)
n20 = piece('n2000', 1, 540, 380, -3, 0.9, z=7, show=False); slap(n20, s[1] + 0.05, d=0.16, frm=1.9, dr=8, dy=0); sfx('impact-bass-1.mp3', s[1] + 0.05, 0.4, 2.1)
n13 = piece('n13', 1, 600, 700, 4, 0.95, z=8, show=False); slap(n13, at(1, 0.6), d=0.14, frm=2.0, dr=-8, dy=0); sfx('impact-bass-2.mp3', at(1, 0.6), 0.45, 2.5); shake(at(1, 0.62))
bl = piece('ball', 1, 250, 1150, -8, 0.55, z=5, show=False); slap(bl, at(1, 0.3), d=0.2, frm=1.7, dr=-40)
js.append(f'tl.to("#{bl[0]}",{{rotation:40,duration:{s[3] - at(1, 0.35):.2f},ease:"steps(14)"}},{at(1, 0.35):.3f});')
ru = piece('ruler', 1, 860, 960, 4, 0.9, z=6, show=False); slap(ru, s[2] + 0.05, d=0.16, frm=1.5, dr=-6, dy=-40); sfx('pop.mp3', s[2] + 0.05, 0.6, 0.7)
for p_ in (n20,): fade(p_, at(2, 0.4))
lh = piece('l_hormone', 1, 500, 380, -2, 0.95, z=9, show=False); slap(lh, at(2, 0.42), d=0.14, frm=1.8, dr=8, dy=0); sfx('impact-bass-1.mp3', at(2, 0.42), 0.4, 2.1)
lw = piece('l_whopays', 1, 480, 1230, 3, 0.9, z=10, show=False); slap(lw, at(2, 0.72), d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(2, 0.72), 0.45, 2.5); shake(at(2, 0.75)); boil(lw, at(2, 0.8), s[3], amp=1.0)
zoom(at(1, 0.4), 1.08, '50% 40%', 0.8); zoom(s[2] - 0.2, 1.0, '50% 50%', 0.4); zoom(at(2, 0.5), 1.07, '50% 60%', 1.2); drift(s[1], s[3])

# S2 "Over lunch at a tennis club, Barcelona's Carles Rexach wrote on a paper napkin."
cam(2, s[3] - 0.15); sfx('whoosh.mp3', s[3] - 0.2, 0.35, 0.57)
tb = piece('tennis', 2, 860, 330, 0, 0.9, z=6, show=False); slap(tb, s[3] + 0.05, d=0.18, frm=1.8, dr=-40)
js.append(f'tl.fromTo("#{tb[0]}",{{rotation:0}},{{rotation:200,duration:{s[4] - s[3]:.2f},ease:"steps(16)",immediateRender:false}},{s[3] + 0.25:.3f});')
lt = piece('l_tennis', 2, 430, 330, -2, 0.95, z=7, show=False); slap(lt, s[3] + 0.25, dy=-20); sfx('key-press.mp3', s[3] + 0.25, 0.6, 0.43)
lr = piece('l_rexach', 2, 540, 560, 2, 1.0, z=8, show=False); slap(lr, at(3, 0.4), d=0.14, frm=1.9, dr=-6, dy=0); sfx('impact-bass-1.mp3', at(3, 0.4), 0.4, 2.1)
ld = piece('l_director', 2, 540, 680, -1, 1.0, z=8, show=False); slap(ld, at(3, 0.4) + 0.2, dy=-20)
nk = piece('napkin', 2, 540, 1020, -4, 0.62, z=6, show=False); slap(nk, at(3, 0.82), d=0.16, frm=1.6, dr=10, dy=-40)
sfx('whoosh-cinematic.mp3', at(3, 0.8), 0.35, 1.0); sfx('typing.mp3', at(3, 0.84), 0.3, 1.0)
zoom(s[3] + 0.1, 1.07, '50% 25%', 1.2); zoom(at(3, 0.45), 1.04, '50% 35%', 0.5); zoom(at(3, 0.8), 1.12, '50% 55%', 1.0); drift(s[3], s[4])

# S3 "He promised to sign Messi, regardless of any dissenting opinions." (+ the other two signatures, on screen)
cam(3, s[4] - 0.15); sfx('whoosh.mp3', s[4] - 0.2, 0.35, 0.57)
n3 = piece('napkin', 3, 540, 640, 3, 0.78, z=4, show=False); slap(n3, s[4] - 0.05, d=0.16, frm=1.3, dr=-6, dy=0)
dt = piece('l_date', 3, 540, 260, -3, 1.0, z=8, show=False); slap(dt, s[4] + 0.2, dy=-20); sfx('pop.mp3', s[4] + 0.2, 0.6, 0.7)
qt = piece('quote', 3, 540, 1210, -2, 0.95, z=8, show=False); slap(qt, at(4, 0.25), d=0.14, frm=1.8, dr=6, dy=0); sfx('key-press.mp3', at(4, 0.25), 0.6, 0.43)
sp = piece('stamp_promise', 3, 760, 860, -12, 0.95, z=9, show=False); slap(sp, at(4, 0.48), d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(4, 0.48), 0.45, 2.5); shake(at(4, 0.5))
fade(qt, at(4, 0.64))
la = piece('l_alsosigned', 3, 540, 1120, 0, 1.0, z=10, show=False); slap(la, at(4, 0.66), dy=-10)
lmg = piece('l_minguella', 3, 380, 1210, -3, 0.95, z=10, show=False); slap(lmg, at(4, 0.72), d=0.12, frm=1.8, dy=0); sfx('pop.mp3', at(4, 0.72), 0.5, 0.7)
lgg = piece('l_gaggioli', 3, 600, 1310, 2, 0.95, z=10, show=False); slap(lgg, at(4, 0.82), d=0.12, frm=1.8, dy=0); sfx('pop.mp3', at(4, 0.82), 0.5, 0.7)
zoom(s[4] + 0.2, 1.1, '50% 30%', 1.4); zoom(at(4, 0.6), 1.0, '50% 55%', 0.5); drift(s[4], s[5])

# S4 "Barcelona agreed to pay for the treatment." / "Messi scored 672 goals for them."
cam(4, s[5] - 0.15); sfx('whoosh-cinematic.mp3', s[5] - 0.2, 0.4, 1.0)
s4 = piece('stripes', 4, 540, 300, -3, 1.0, z=6, show=False); slap(s4, s[5] + 0.05, d=0.16, frm=1.6, dr=6, dy=-30)
lp = piece('l_paid', 4, 540, 520, 2, 1.0, z=8, show=False); slap(lp, at(5, 0.45), d=0.14, frm=1.9, dr=-6, dy=0)
sfx('impact-bass-1.mp3', at(5, 0.45), 0.4, 2.1); shake(at(5, 0.48))
r4 = piece('ruler', 4, 170, 1050, -6, 0.75, z=5, show=False); slap(r4, at(5, 0.8), d=0.14, frm=1.5, dy=-30)
d4 = piece('disc_yel', 4, 640, 1000, 0, 1.6, z=3, show=False); slap(d4, s[6] - 0.05, d=0.16, frm=0.5, dr=20, dy=0)
p4 = piece('p_messi_s', 4, 820, 1000, -3, 1.0, z=5, show=False); slap(p4, s[6], d=0.16, frm=1.3, dr=6, dy=-30)
n672 = piece('n672', 4, 420, 860, -5, 0.8, z=9, show=False); slap(n672, at(6, 0.4), d=0.16, frm=2.0, dr=8, dy=0); boil(n672, at(6, 0.6), s[7], amp=0.6)
sfx('impact-bass-2.mp3', at(6, 0.4), 0.5, 2.5); shake(at(6, 0.43)); sfx('sparkle.mp3', at(6, 0.45), 0.4, 1.0)
lg = piece('l_goals', 4, 420, 1080, 2, 0.85, z=9, show=False); slap(lg, at(6, 0.62), d=0.14, frm=1.8, dy=-20); sfx('pop.mp3', at(6, 0.62), 0.5, 0.7)
fade(lp, s[6] + 0.1); fade(s4, s[6] + 0.1)
zoom(s[5] + 0.2, 1.06, '50% 25%', 1.0); zoom(s[6] - 0.3, 1.0, '50% 50%', 0.4); zoom(at(6, 0.45), 1.08, '45% 50%', 1.4); drift(s[5], s[7])

# S5 "In 2024, bidding started at £300,000." / "It went for £762,400."
cam(5, s[7] - 0.15); sfx('whoosh.mp3', s[7] - 0.2, 0.35, 0.57)
gv = piece('gavel', 5, 780, 330, -8, 0.8, z=6, show=False); slap(gv, s[7] + 0.05, d=0.16, frm=1.6, dr=-20, dy=-40)
lbo = piece('l_bonhams', 5, 540, 560, -1, 1.0, z=8, show=False); slap(lbo, s[7] + 0.3, dy=-20); sfx('key-press.mp3', s[7] + 0.3, 0.6, 0.43)
n5 = piece('napkin', 5, 540, 1020, 4, 0.55, z=4, show=False); slap(n5, at(7, 0.3), d=0.16, frm=1.4, dr=-8, dy=-30)
ls = piece('l_start', 5, 300, 690, -2, 1.0, z=8, show=False); slap(ls, at(7, 0.6), dy=-20)
n3k = piece('n300', 5, 320, 820, -4, 0.9, z=9, show=False); slap(n3k, at(7, 0.68), d=0.14, frm=1.9, dr=8, dy=0); sfx('impact-bass-1.mp3', at(7, 0.68), 0.4, 2.1)
js.append(f'tl.to("#{gv[0]}",{{rotation:-30,duration:0.08,yoyo:true,repeat:1,ease:"power2.in"}},{at(8, 0.4) - 0.1:.3f});')
ssd = piece('stamp_sold', 5, 700, 1180, -12, 1.0, z=10, show=False); slap(ssd, at(8, 0.4), d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(8, 0.4), 0.5, 2.5); shake(at(8, 0.42))
nb5 = piece('n762b', 5, 540, 780, -3, 1.0, z=11, show=False); slap(nb5, at(8, 0.55), d=0.16, frm=2.0, dr=8, dy=0); boil(nb5, at(8, 0.75), s[9], amp=0.6)
sfx('impact-bass-1.mp3', at(8, 0.55), 0.45, 2.1); sfx('sparkle.mp3', at(8, 0.6), 0.4, 1.0)
zoom(s[7] + 0.2, 1.06, '50% 30%', 1.0); zoom(at(7, 0.55), 1.04, '30% 45%', 0.6); zoom(s[8] - 0.1, 1.0, '50% 60%', 0.5); zoom(at(8, 0.5), 1.06, '50% 45%', 1.2); drift(s[7], s[9])

# S6 the question, then the follow-hook (tomorrow's row), credits small at the bottom
cam(6, s[9] - 0.15); sfx('whoosh.mp3', s[9] - 0.2, 0.35, 0.57)
q = piece('q', 6, 540, 560, -3, 1.0, z=8, show=False)
slap(q, s[9] + 0.03, d=0.16, frm=1.7, dr=8, dy=0); boil(q, s[9] + 0.4, TOTAL, amp=0.7)
sfx('impact-bass-1.mp3', s[9] + 0.03, 0.4, 2.1)
n6 = piece('napkin', 6, 880, 900, 12, 0.28, z=9, show=False); slap(n6, s[9] + 0.3, d=0.14, frm=1.8, dr=10, dy=0); boil(n6, s[9] + 0.5, TOTAL, amp=1.0)
tm = piece('l_tomorrow', 6, 540, 1000, -2, 1.0, z=9, show=False); slap(tm, s[10] + 0.02, d=0.14, frm=1.8, dy=0); sfx('impact-bass-2.mp3', s[10] + 0.02, 0.45, 2.5)
nx1 = piece('l_next1', 6, 540, 1150, 2, 1.25, z=10, show=False); slap(nx1, at(10, 0.25), d=0.14, frm=1.9, dr=6, dy=0); sfx('pop.mp3', at(10, 0.25), 0.6, 0.7)
nx2 = piece('l_next2', 6, 540, 1290, -2, 1.1, z=10, show=False); slap(nx2, at(10, 0.62), d=0.14, frm=1.9, dr=-6, dy=0); sfx('pop.mp3', at(10, 0.62), 0.6, 0.7)
for k, nm in enumerate(('l_photo', 'l_drawn', 'l_srcA', 'l_srcB')):
    slap(piece(nm, 6, 540, 1680 + 36 * k, 0, 1.0, z=10, show=False), s[9] + 0.3, dy=0)
zoom(s[9] + 0.2, 1.05, '50% 40%', s[10] - s[9]); zoom(s[10], 1.0, '50% 55%', 0.4); zoom(at(10, 0.5), 1.04, '50% 60%', TOTAL - at(10, 0.5) - 0.05); drift(s[9], TOTAL)

# captions: one line each (<= ~24 characters at 64 px), timed to the VO
C = [(0, 0.0, "Messi's first Barcelona"), (0, 0.24, 'contract was a napkin.'), (0, 0.55, 'It sold for £762,400.'),
     (1, 0.0, 'December 2000.'), (1, 0.5, 'Messi was 13.'),
     (2, 0.0, 'He needed a club to pay'), (2, 0.5, 'for his growth hormone'), (2, 0.82, 'treatment.'),
     (3, 0.0, 'Over lunch'), (3, 0.14, 'at a tennis club,'), (3, 0.4, "Barcelona's Carles"), (3, 0.55, 'Rexach'), (3, 0.7, 'wrote on a paper napkin.'),
     (4, 0.0, 'He promised'), (4, 0.18, 'to sign Messi,'), (4, 0.42, 'regardless of any'), (4, 0.7, 'dissenting opinions.'),
     (5, 0.0, 'Barcelona agreed to pay'), (5, 0.6, 'for the treatment.'),
     (6, 0.0, 'Messi scored 672 goals'), (6, 0.65, 'for them.'),
     (7, 0.0, 'In 2024,'), (7, 0.3, 'bidding started'), (7, 0.58, 'at £300,000.'),
     (8, 0.0, 'It went for £762,400.'),
     (9, 0.0, 'Did you know? Yes or no.'),
     (10, 0.0, 'Tomorrow:'), (10, 0.18, "Haaland's father"), (10, 0.45, 'and Roy Keane:'), (10, 0.7, 'the 2001 tackle.')]
for k, (i, f, t) in enumerate(C):
    t0 = at(i, f) if (i, f) != (0, 0.0) else 0.0
    t1 = at(*C[k + 1][:2]) - (0.05 if C[k + 1][1] == 0 else 0) if k + 1 < len(C) else TOTAL
    cap(t, t0, t1)

exec(tail)

# frame-0 rule: the first caption is fully on screen at 0.0 (no word-by-word build)
_h = open('compositions/collage.html').read().split('\n')
_h = [l for l in _h if '"#c0w' not in l and '"#c0 .cw:not' not in l]
open('compositions/collage.html', 'w').write('\n'.join(_h))
