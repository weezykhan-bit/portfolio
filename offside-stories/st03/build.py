"""ST-03 Keane / Haaland 2001 story Reel (collage style, from st01). Kit (piece/slap/word/cam/cap/...) and writer from
cs01/build.py; cue times from vo/script.json (gen_vo.py). Seven stations. Facts: FACTS.md."""
import json, numpy as np, soundfile as sf
S = json.load(open('vo/script.json'))
s = [d['start'] for d in S]
e = [d['start'] + d['dur'] for d in S]
END = round(e[-1] + 0.8, 2)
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

# S0 HOOK "Roy Keane was fined £5,000 for a tackle on Erling Haaland's dad." / "Then he wrote about it: £150,000."
# frame 0: KEANE (ransom) + the red KEANE shirt (hero, drawn) already moving; United crest by 0.1 s; £5,000 lands at 1.35 s
d0 = piece('disc_red', 0, 560, 800, 0, 1.0, z=2, show=False); slap(d0, 0.0, d=0.16, frm=0.5, dr=20, dy=0)
sk = piece('sh_keane', 0, 560, 790, 4, 1.05, z=4, show=False); slap(sk, 0.0, d=0.16, frm=1.2, dr=-6, dy=-30)
js.append(f'tl.fromTo("#{sk[0]}",{{y:0}},{{y:-24,duration:{s[1]:.2f},ease:"none",immediateRender:false}},0.16);')
word('w_keane', 0, 540, 230, 0.0, stag=0.0, z=8, t_end=s[2])
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake(0.15)
cu = piece('c_utd', 0, 880, 560, 8, 0.62, z=7, show=False); slap(cu, 0.1, d=0.14, frm=1.6, dr=10, dy=0); sfx('pop.mp3', 0.1, 0.5, 0.7)
n5 = piece('n5k', 0, 300, 1130, -5, 0.8, z=9, show=False); slap(n5, 1.35, d=0.14, frm=2.0, dr=8, dy=0); sfx('impact-bass-1.mp3', 1.35, 0.45, 2.1)
lt = piece('l_tackle', 0, 300, 1265, 2, 0.95, z=9, show=False); slap(lt, 1.7, dy=-20); sfx('key-press.mp3', 1.7, 0.6, 0.43)
ld = piece('l_dad', 0, 690, 1010, -3, 1.0, z=10, show=False); slap(ld, at(0, 0.72), d=0.14, frm=1.8, dy=0); sfx('pop.mp3', at(0, 0.72), 0.6, 0.7)
boil(n5, 1.6, s[1], amp=0.8)
fade(n5, s[1] - 0.05); fade(lt, s[1] - 0.05); fade(ld, s[1] - 0.05)
bk = piece('book', 0, 250, 1010, -9, 0.5, z=8, show=False); slap(bk, s[1] + 0.05, d=0.16, frm=1.7, dr=12, dy=-30); sfx('whoosh.mp3', s[1], 0.35, 0.57)
lfb = piece('l_forbook', 0, 640, 1290, 2, 0.95, z=10, show=False); slap(lfb, at(1, 0.3), dy=-20); sfx('key-press.mp3', at(1, 0.3), 0.6, 0.43)
nb = piece('n150k', 0, 640, 1140, -4, 0.78, z=11, show=False); slap(nb, at(1, 0.55), d=0.14, frm=2.1, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(1, 0.55), 0.5, 2.5); shake(at(1, 0.57)); boil(nb, at(1, 0.7), s[2], amp=0.7)
zoom(0.3, 1.08, '50% 40%', 1.3); zoom(1.9, 1.0, '40% 60%', 0.6); zoom(s[1], 1.06, '45% 58%', 1.4); drift(0.2, s[2])

# S1 "1997: Keane tore his own cruciate trying to trip Alf-Inge Haaland." / "Haaland accused him of faking it."
cam(1, s[2] - 0.15); sfx('whoosh-cinematic.mp3', s[2] - 0.2, 0.4, 1.0)
n97 = piece('n1997', 1, 300, 330, -3, 0.85, z=7, show=False); slap(n97, s[2] + 0.05, d=0.16, frm=1.9, dr=8, dy=0); sfx('impact-bass-1.mp3', s[2] + 0.05, 0.4, 2.1)
ll = piece('l_leeds', 1, 640, 520, 2, 0.95, z=8, show=False); slap(ll, s[2] + 0.35, dy=-20); sfx('key-press.mp3', s[2] + 0.35, 0.6, 0.43)
sk1 = piece('sh_keane', 1, 300, 850, -12, 0.62, z=5, show=False); slap(sk1, at(2, 0.2), d=0.16, frm=1.5, dr=-8, dy=-30)
lc = piece('l_cruciate', 1, 400, 1170, -3, 0.95, z=9, show=False); slap(lc, at(2, 0.42), d=0.14, frm=1.9, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(2, 0.42), 0.45, 2.5); shake(at(2, 0.44))
lw = piece('l_whose', 1, 400, 1290, 1, 1.0, z=9, show=False); slap(lw, at(2, 0.55), dy=-10)
shl = piece('sh_haaland_leeds', 1, 780, 850, 8, 0.62, z=6, show=False); slap(shl, at(2, 0.8), d=0.16, frm=1.5, dr=8, dy=-30); sfx('pop.mp3', at(2, 0.8), 0.6, 0.7)
fade(lc, s[3]); fade(lw, s[3])
bb = piece('bubble', 1, 600, 1210, -4, 0.95, z=10, show=False); slap(bb, s[3] + 0.08, d=0.14, frm=1.8, dr=-8, dy=0)
sfx('impact-bass-1.mp3', s[3] + 0.08, 0.4, 2.1); boil(bb, s[3] + 0.3, s[4], amp=1.0)
zoom(s[2] + 0.1, 1.07, '50% 30%', 1.0); zoom(at(2, 0.4), 1.05, '35% 60%', 0.6); zoom(s[3] - 0.1, 1.09, '60% 55%', 1.4); drift(s[2], s[4])

# S2 "2001, Manchester derby. Keane caught Haaland's right knee. Red card."
cam(2, s[4] - 0.15); sfx('whoosh.mp3', s[4] - 0.2, 0.35, 0.57)
n01 = piece('n2001', 2, 300, 320, 3, 0.85, z=7, show=False); slap(n01, s[4] + 0.05, d=0.16, frm=1.9, dr=-8, dy=0); sfx('impact-bass-1.mp3', s[4] + 0.05, 0.4, 2.1)
lde = piece('l_derby', 2, 560, 510, -2, 0.95, z=8, show=False); slap(lde, at(4, 0.12), d=0.14, frm=1.8, dy=0); sfx('pop.mp3', at(4, 0.12), 0.6, 0.7)
ldt = piece('l_date', 2, 560, 615, 0, 1.0, z=8, show=False); slap(ldt, at(4, 0.18), dy=-10)
cu2 = piece('c_utd', 2, 270, 830, -6, 0.62, z=6, show=False); slap(cu2, at(4, 0.22), d=0.14, frm=1.7, dr=-10, dy=0)
cc2 = piece('c_city', 2, 810, 830, 6, 0.65, z=6, show=False); slap(cc2, at(4, 0.27), d=0.14, frm=1.7, dr=10, dy=0); sfx('pop.mp3', at(4, 0.27), 0.5, 0.7)
lac = piece('l_atcity', 2, 760, 1010, 3, 0.85, z=8, show=False); slap(lac, at(4, 0.32), dy=-20)
lk = piece('l_knee', 2, 330, 1130, -4, 0.9, z=9, show=False); slap(lk, at(4, 0.6), d=0.14, frm=1.9, dr=8, dy=0); sfx('impact-bass-1.mp3', at(4, 0.6), 0.4, 2.1)
rc = piece('redcard', 2, 830, 1170, 14, 0.62, z=10, show=False); slap(rc, at(4, 0.84), d=0.12, frm=2.0, dr=20, dy=0)
lr = piece('l_red', 2, 470, 1280, -2, 0.85, z=11, show=False); slap(lr, at(4, 0.86), d=0.12, frm=2.0, dr=-6, dy=0)
sfx('impact-bass-2.mp3', at(4, 0.84), 0.5, 2.5); shake(at(4, 0.86)); boil(rc, at(4, 0.9), s[5], amp=1.2)
zoom(s[4] + 0.1, 1.06, '50% 25%', 0.9); zoom(at(4, 0.25), 1.0, '50% 45%', 0.5); zoom(at(4, 0.55), 1.08, '50% 62%', 1.4); drift(s[4], s[5])

# S3 "In his 2002 book, he later wrote: 'I'd waited long enough. I hit him hard.'"
cam(3, s[5] - 0.15); sfx('whoosh-cinematic.mp3', s[5] - 0.2, 0.4, 1.0)
b3 = piece('book', 3, 540, 560, 4, 0.68, z=5, show=False); slap(b3, s[5] + 0.03, d=0.16, frm=1.5, dr=-8, dy=-30)
lb2 = piece('l_book2002', 3, 540, 270, -2, 0.9, z=8, show=False); slap(lb2, s[5] + 0.25, dy=-20); sfx('key-press.mp3', s[5] + 0.25, 0.6, 0.43)
lwr = piece('l_wrote', 3, 540, 905, 0, 1.0, z=8, show=False); slap(lwr, at(5, 0.3), dy=-10); sfx('typing.mp3', at(5, 0.32), 0.3, 1.0)
qt = piece('quote', 3, 540, 1140, -2, 0.92, z=9, show=False); slap(qt, at(5, 0.42), d=0.14, frm=1.6, dr=6, dy=0)
sfx('impact-bass-2.mp3', at(5, 0.42), 0.4, 2.5); shake(at(5, 0.45)); boil(qt, at(5, 0.6), s[6], amp=0.6)
zoom(s[5] + 0.1, 1.06, '50% 30%', 1.0); zoom(at(5, 0.4), 1.1, '50% 60%', 1.8); drift(s[5], s[6])

# S4 "Keane was charged and banned by the FA: five games and a record £150,000 fine." / "Keane denied setting out to injure any player."
cam(4, s[6] - 0.15); sfx('whoosh.mp3', s[6] - 0.2, 0.35, 0.57)
lfa = piece('l_fa', 4, 300, 320, -3, 0.85, z=7, show=False); slap(lfa, s[6] + 0.05, d=0.16, frm=1.8, dr=8, dy=0); sfx('impact-bass-1.mp3', s[6] + 0.05, 0.4, 2.1)
ldr = piece('l_disrepute', 4, 540, 470, 0, 1.0, z=8, show=False); slap(ldr, s[6] + 0.3, dy=-10); sfx('key-press.mp3', s[6] + 0.3, 0.6, 0.43)
sc_ = piece('stamp_charged', 4, 770, 330, -10, 0.75, z=9, show=False); slap(sc_, at(6, 0.14), d=0.12, frm=2.2, dr=8, dy=0); sfx('impact-bass-2.mp3', at(6, 0.14), 0.4, 2.5)
sb = piece('stamp_banned', 4, 280, 700, 8, 0.8, z=9, show=False); slap(sb, at(6, 0.24), d=0.12, frm=2.2, dr=-8, dy=0); shake(at(6, 0.26))
n5g = piece('n5g', 4, 770, 720, -4, 0.8, z=9, show=False); slap(n5g, at(6, 0.45), d=0.14, frm=1.9, dr=8, dy=0); sfx('impact-bass-1.mp3', at(6, 0.45), 0.4, 2.1)
n4 = piece('n150k', 4, 540, 960, 3, 0.8, z=10, show=False); slap(n4, at(6, 0.7), d=0.14, frm=2.0, dr=-8, dy=0)
sfx('impact-bass-2.mp3', at(6, 0.7), 0.5, 2.5); shake(at(6, 0.72)); sfx('sparkle.mp3', at(6, 0.75), 0.3, 1.0)
lrec = piece('l_record', 4, 540, 1160, -2, 0.95, z=10, show=False); slap(lrec, at(6, 0.6), dy=-20)
fade(lrec, s[7] - 0.05)
dn = piece('denial', 4, 540, 1210, 2, 0.95, z=11, show=False); slap(dn, s[7] + 0.03, d=0.14, frm=1.6, dr=-6, dy=0); sfx('pop.mp3', s[7] + 0.03, 0.6, 0.7)
zoom(s[6] + 0.1, 1.06, '50% 25%', 1.0); zoom(at(6, 0.4), 1.0, '50% 45%', 0.4); zoom(at(6, 0.65), 1.07, '50% 58%', 1.2); zoom(s[7], 1.1, '50% 62%', 2.2); drift(s[6], s[8])

# S5 "Haaland retired in 2003. Whether the tackle ended his career is disputed." / "Now his son Erling plays for City."
cam(5, s[8] - 0.15); sfx('whoosh-cinematic.mp3', s[8] - 0.2, 0.4, 1.0)
sh5 = piece('sh_haaland_city', 5, 560, 760, -4, 0.85, z=5, show=False); slap(sh5, s[8] + 0.03, d=0.16, frm=1.4, dr=8, dy=-30)
n03 = piece('n2003', 5, 540, 330, -2, 0.9, z=8, show=False); slap(n03, at(8, 0.2), d=0.14, frm=1.8, dy=0); sfx('impact-bass-1.mp3', at(8, 0.2), 0.4, 2.1)
sd = piece('stamp_disputed', 5, 560, 1150, -8, 0.95, z=9, show=False); slap(sd, at(8, 0.8), d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(8, 0.8), 0.45, 2.5); shake(at(8, 0.82))
for p_ in (sh5, n03, sd): fade(p_, s[9] - 0.02)
d5 = piece('disc_yel', 5, 560, 760, 0, 1.6, z=3, show=False); slap(d5, s[9], d=0.16, frm=0.5, dr=20, dy=0)
se = piece('sh_erling', 5, 560, 770, 3, 0.9, z=6, show=False); slap(se, s[9] + 0.02, d=0.16, frm=1.4, dr=-6, dy=-30)
wh = word('w_haaland', 5, 540, 250, s[9] + 0.02, stag=0.03, z=8, t_end=s[10])
cc5 = piece('c_city', 5, 870, 520, 8, 0.55, z=7, show=False); slap(cc5, at(9, 0.4), d=0.14, frm=1.6, dr=10, dy=0); sfx('pop.mp3', at(9, 0.4), 0.6, 0.7)
ls_ = piece('l_son', 5, 540, 1140, -2, 0.85, z=9, show=False); slap(ls_, at(9, 0.25), d=0.14, frm=1.8, dy=0); sfx('impact-bass-1.mp3', at(9, 0.25), 0.4, 2.1)
lci = piece('l_city', 5, 540, 1270, 2, 0.95, z=9, show=False); slap(lci, at(9, 0.7), dy=-20)
zoom(s[8] + 0.1, 1.06, '50% 30%', 1.0); zoom(at(8, 0.7), 1.08, '50% 58%', 1.0); zoom(s[9] - 0.1, 1.0, '50% 50%', 0.3); zoom(s[9] + 0.3, 1.06, '50% 45%', 1.8); drift(s[8], s[10])

# S6 the question, then the follow-hook (ST-04, scheduled Thu 10 Dec), credits small above the caption band
cam(6, s[10] - 0.15); sfx('whoosh.mp3', s[10] - 0.2, 0.35, 0.57)
q = piece('q', 6, 540, 430, -3, 1.0, z=8, show=False)
slap(q, s[10] + 0.03, d=0.16, frm=1.7, dr=8, dy=0); boil(q, s[10] + 0.4, TOTAL, amp=0.7)
sfx('impact-bass-1.mp3', s[10] + 0.03, 0.4, 2.1)
cu6 = piece('c_utd_s', 6, 150, 240, -10, 0.6, z=9, show=False); slap(cu6, s[10] + 0.3, d=0.14, frm=1.6, dr=-10, dy=0)
cc6 = piece('c_city_s', 6, 930, 240, 10, 0.6, z=9, show=False); slap(cc6, s[10] + 0.4, d=0.14, frm=1.6, dr=10, dy=0)
tm = piece('l_tomorrow', 6, 540, 790, -2, 1.0, z=9, show=False); slap(tm, s[11] + 0.02, d=0.14, frm=1.8, dy=0); sfx('impact-bass-2.mp3', s[11] + 0.02, 0.45, 2.5)
nx1 = piece('l_next1', 6, 540, 920, 2, 1.25, z=10, show=False); slap(nx1, at(11, 0.3), d=0.14, frm=1.9, dr=6, dy=0); sfx('pop.mp3', at(11, 0.3), 0.6, 0.7)
nx2 = piece('l_next2', 6, 540, 1050, -2, 1.1, z=10, show=False); slap(nx2, at(11, 0.6), d=0.14, frm=1.9, dr=-6, dy=0); sfx('pop.mp3', at(11, 0.6), 0.6, 0.7)
for k, nm in enumerate(('l_srcA', 'l_srcB', 'l_drawn')):
    slap(piece(nm, 6, 540, 1180 + 34 * k, 0, 1.0, z=10, show=False), s[10] + 0.3, dy=0)
zoom(s[10] + 0.2, 1.04, '50% 35%', s[11] - s[10]); zoom(s[11], 1.0, '50% 50%', 0.3); drift(s[10], TOTAL)

# captions: one line each (<= ~24 characters at 64 px), timed to the VO
C = [(0, 0.0, 'Roy Keane was fined'), (0, 0.3, '£5,000 for a tackle'), (0, 0.62, "on Erling Haaland's dad."),
     (1, 0.0, 'Then he wrote about it:'), (1, 0.55, '£150,000.'),
     (2, 0.0, '1997: Keane tore'), (2, 0.3, 'his own cruciate'), (2, 0.55, 'trying to trip'), (2, 0.75, 'Alf-Inge Haaland.'),
     (3, 0.0, 'Haaland accused him'), (3, 0.55, 'of faking it.'),
     (4, 0.0, '2001, Manchester derby.'), (4, 0.4, "Keane caught Haaland's"), (4, 0.62, 'right knee.'), (4, 0.82, 'Red card.'),
     (5, 0.0, 'In his 2002 book,'), (5, 0.25, 'he later wrote:'), (5, 0.42, '"I\'d waited long enough.'), (5, 0.75, 'I hit him hard."'),
     (6, 0.0, 'Keane was charged'), (6, 0.2, 'and banned by the FA:'), (6, 0.42, 'five games'), (6, 0.55, 'and a record'), (6, 0.7, '£150,000 fine.'),
     (7, 0.0, 'Keane denied setting out'), (7, 0.55, 'to injure any player.'),
     (8, 0.0, 'Haaland retired in 2003.'), (8, 0.42, 'Whether the tackle'), (8, 0.65, 'ended his career'), (8, 0.84, 'is disputed.'),
     (9, 0.0, 'Now his son Erling'), (9, 0.55, 'plays for City.'),
     (10, 0.0, 'Was the ban fair? Yes or no.'),
     (11, 0.0, 'Tomorrow: Messi bathing baby Yamal.')]
for k, (i, f, t) in enumerate(C):
    t0 = at(i, f) if (i, f) != (0, 0.0) else 0.0
    t1 = at(*C[k + 1][:2]) - (0.05 if C[k + 1][1] == 0 else 0) if k + 1 < len(C) else TOTAL
    cap(t, t0, t1)

exec(tail)

# frame-0 rule: the first caption is fully on screen at 0.0 (no word-by-word build)
_h = open('compositions/collage.html').read().split('\n')
_h = [l for l in _h if '"#c0w' not in l and '"#c0 .cw:not' not in l]
open('compositions/collage.html', 'w').write('\n'.join(_h))
