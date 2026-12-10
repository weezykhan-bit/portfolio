"""ST-05 Mbappé / Real Madrid 2022-2024 / PSG unpaid-wages ruling story Reel (collage style, from st04). Kit (piece/slap/
word/cam/cap/...) and writer from cs01/build.py; cue times from vo/script.json (gen_vo.py). Seven stations. Facts: FACTS.md.
Graphic only: no photos, nobody is drawn. Legal wording only (did not pay / PSG said / ordered / did not appeal / reported)."""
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

src = open('../cs01/build.py').read().replace('TOTAL = 23.22', f'TOTAL = {END}').replace('{6 * W + 80}px', '{7 * W + 80}px')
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
piece('news2', 6, 300, 900, -4, z=1)

# S0 HOOK "Mbappé turned down Real Madrid in 2022." / "Two years later, he joined them for free."
# frame 0: MBAPPÉ (ransom) + the PSG-colour name shirt (hero, no photo) already moving; 2022 by 0.08 s; the claim at 1.35 s
d0 = piece('disc_red', 0, 660, 860, 0, 1.0, z=2, show=False); slap(d0, 0.0, d=0.16, frm=0.5, dr=20, dy=0)
hp = piece('sh_psg', 0, 700, 850, 4, 1.5, z=4, show=False); slap(hp, 0.0, d=0.16, frm=1.15, dr=-5, dy=-30)
js.append(f'tl.fromTo("#{hp[0]}",{{y:0}},{{y:-22,duration:{s[1]:.2f},ease:"none",immediateRender:false}},0.16);')
word('w_mbappe', 0, 540, 215, 0.0, stag=0.0, z=8, t_end=s[2])
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake(0.15)
n22 = piece('n2022', 0, 250, 520, -5, 0.8, z=9, show=False); slap(n22, 0.08, d=0.14, frm=1.9, dr=8, dy=0); sfx('pop.mp3', 0.08, 0.5, 0.7)
cl = piece('l_claim', 0, 500, 1215, -4, 1.0, z=11, show=False); slap(cl, 1.35, d=0.14, frm=2.0, dr=8, dy=0)
sfx('impact-bass-1.mp3', 1.35, 0.45, 2.1); shake(1.37); boil(cl, 1.6, s[1], amp=0.7)
lp = piece('l_nophoto', 0, 850, 1362, 0, 1.0, z=10, show=False); slap(lp, 0.5, dy=0)
# "Two years later, he joined them for free."
fade(n22, s[1] - 0.05); fade(cl, s[1] - 0.05)
js.append(f'tl.to("#{hp[0]}",{{x:160,rotation:12,scale:1.05,duration:0.25,ease:"steps(5)"}},{s[1]:.3f});')
hr = piece('sh_real', 0, 400, 880, -5, 1.45, z=5, show=False); hit(hr, s[1] + 0.05, 'impact-bass-2.mp3', frm=1.4, dr=-8, dy=-30, d=0.16); shake(s[1] + 0.1)
sfx('whoosh.mp3', s[1] - 0.05, 0.35, 0.57)
n24 = piece('n2024', 0, 250, 500, -5, 0.8, z=9, show=False); hit(n24, at(1, 0.12), 'pop.mp3')
lj = piece('l_joined', 0, 420, 1290, 2, 0.95, z=10, show=False); hit(lj, at(1, 0.4), 'key-press.mp3', frm=1.8, dr=-6)
sf0 = piece('stamp_free', 0, 760, 1130, -12, 1.05, z=12, show=False); hit(sf0, at(1, 0.72), 'impact-bass-1.mp3', frm=2.2); shake(at(1, 0.74))
boil(sf0, at(1, 0.9), s[2], amp=0.8)
zoom(0.3, 1.08, '55% 40%', 1.3); zoom(1.9, 1.0, '45% 58%', 0.6); zoom(s[1], 1.07, '35% 40%', 1.0)
zoom(at(1, 0.6), 1.1, '62% 60%', 1.0); drift(0.2, s[2])

# S1 "Instead, he signed a new PSG deal."
cam(1, s[2] - 0.15); sfx('whoosh-cinematic.mp3', s[2] - 0.2, 0.4, 1.0)
lm = piece('l_may22', 1, 540, 290, -3, 0.95, z=8, show=False); hit(lm, s[2] + 0.05, 'impact-bass-1.mp3', frm=1.8, d=0.16)
sp1 = piece('strip_psg', 1, 540, 540, 2, 1.0, z=7, show=False); hit(sp1, at(2, 0.2), 'pop.mp3', frm=1.7, dr=-6, dy=-20)
dl = piece('deal', 1, 450, 900, -4, 1.0, z=5, show=False); hit(dl, at(2, 0.38), 'key-press.mp3', frm=1.5, dr=-8, dy=-30, d=0.16)
ss = piece('stamp_signed', 1, 770, 1040, -10, 1.05, z=9, show=False); hit(ss, at(2, 0.62), 'impact-bass-2.mp3', frm=2.2); shake(at(2, 0.64))
boil(dl, at(2, 0.7), s[3], amp=0.7)
lu = piece('l_until', 1, 540, 1310, 1, 1.0, z=9, show=False); slap(lu, at(2, 0.8), dy=-10)
zoom(s[2] + 0.1, 1.07, '50% 28%', 0.8); zoom(at(2, 0.4), 1.0, '50% 50%', 0.3); zoom(at(2, 0.6), 1.07, '60% 52%', 1.0); drift(s[2], s[3])

# S2 "In 2024 his contract ran out. PSG's record scorer left for no fee."
cam(2, s[3] - 0.15); sfx('whoosh.mp3', s[3] - 0.2, 0.35, 0.57)
n24b = piece('n2024', 2, 540, 280, -3, 0.85, z=8, show=False); hit(n24b, s[3] + 0.05, 'impact-bass-1.mp3', frm=1.8, d=0.16)
lr = piece('l_ranout', 2, 540, 490, 2, 1.0, z=9, show=False); hit(lr, at(3, 0.2), 'impact-bass-2.mp3', dr=-6); shake(at(3, 0.22))
n256 = piece('n256', 2, 400, 730, -4, 1.0, z=9, show=False); hit(n256, at(3, 0.46), 'impact-bass-1.mp3'); boil(n256, at(3, 0.6), s[4], amp=0.7)
lrec = piece('l_record', 2, 540, 910, 2, 1.0, z=9, show=False); hit(lrec, at(3, 0.58), 'pop.mp3', frm=1.8, dr=-6)
sr2 = piece('strip_real', 2, 385, 1120, -3, 0.95, z=7, show=False); hit(sr2, at(3, 0.76), 'key-press.mp3', frm=1.7, dy=-20)
sf2 = piece('stamp_free', 2, 880, 1105, -12, 0.8, z=12, show=False); hit(sf2, at(3, 0.84), 'impact-bass-2.mp3', frm=2.2); shake(at(3, 0.86))
ln = piece('l_nofee', 2, 540, 1295, 1, 0.9, z=10, show=False); hit(ln, at(3, 0.9), 'pop.mp3', frm=1.8, dr=6)
zoom(s[3] + 0.1, 1.07, '50% 25%', 1.2); zoom(at(3, 0.42), 1.0, '50% 45%', 0.3); zoom(at(3, 0.5), 1.06, '45% 45%', 1.2)
zoom(at(3, 0.74), 1.0, '50% 55%', 0.3); zoom(at(3, 0.82), 1.07, '60% 60%', 1.0); drift(s[3], s[4])

# S3 "Then PSG did not pay his last wages and bonuses." / "PSG said he had agreed to give them up."
cam(3, s[4] - 0.15); sfx('whoosh-cinematic.mp3', s[4] - 0.2, 0.4, 1.0)
sp3 = piece('strip_psg', 3, 540, 270, -2, 0.85, z=7, show=False); hit(sp3, s[4] + 0.05, 'impact-bass-1.mp3', frm=1.7, d=0.16)
pay = piece('payslip', 3, 440, 600, -4, 1.0, z=5, show=False); hit(pay, at(4, 0.22), 'key-press.mp3', frm=1.5, dr=-8, dy=-30, d=0.16)
su = piece('stamp_unpaid', 3, 760, 730, -11, 1.05, z=9, show=False); hit(su, at(4, 0.42), 'impact-bass-2.mp3', frm=2.2); shake(at(4, 0.44))
boil(su, at(4, 0.6), s[6], amp=0.8)
lps = piece('l_psgsays', 3, 340, 905, -3, 0.95, z=9, show=False); hit(lps, s[5] + 0.03, 'impact-bass-1.mp3')
wv = piece('waive', 3, 540, 1140, 2, 0.98, z=10, show=False); hit(wv, at(5, 0.35), 'impact-bass-2.mp3', frm=1.6, dr=-6); shake(at(5, 0.37))
boil(wv, at(5, 0.6), s[6], amp=0.6); sfx('typing.mp3', at(5, 0.4), 0.3, 1.0)
ld = piece('l_disputed', 3, 540, 1340, -1, 1.0, z=10, show=False); slap(ld, at(5, 0.8), dy=-10)
zoom(s[4] + 0.1, 1.07, '45% 30%', 1.2); zoom(at(4, 0.4), 1.1, '62% 38%', 1.6)
zoom(s[5] - 0.05, 1.0, '50% 55%', 0.3); zoom(s[5] + 0.3, 1.07, '50% 60%', 1.8); drift(s[4], s[6])

# S4 "In December 2025, a Paris labour court ordered PSG to pay him a reported 61 million euros." / "PSG did not appeal."
cam(4, s[6] - 0.15); sfx('whoosh.mp3', s[6] - 0.2, 0.35, 0.57)
ldc = piece('l_dec25', 4, 540, 270, -2, 0.95, z=8, show=False); hit(ldc, s[6] + 0.05, 'impact-bass-1.mp3', frm=1.8, d=0.16)
lco = piece('l_court', 4, 540, 460, 2, 1.0, z=9, show=False); hit(lco, at(6, 0.24), 'impact-bass-2.mp3', dr=-6); shake(at(6, 0.26))
so = piece('stamp_ordered', 4, 540, 680, -6, 1.1, z=10, show=False); hit(so, at(6, 0.44), 'impact-bass-1.mp3', frm=2.2); shake(at(6, 0.46))
d4 = piece('disc_red', 4, 540, 930, 0, 0.72, z=2, show=False); slap(d4, at(6, 0.66), d=0.16, frm=0.5, dr=20, dy=0)
n61 = piece('n61', 4, 540, 930, -3, 0.92, z=9, show=False); hit(n61, at(6, 0.74), 'impact-bass-2.mp3', frm=2.0); shake(at(6, 0.76))
boil(n61, at(6, 0.9), s[8], amp=0.7); sfx('sparkle.mp3', at(6, 0.78), 0.25, 1.0)
lre = piece('l_rep', 4, 860, 770, 9, 1.0, z=12, show=False); hit(lre, at(6, 0.66), 'pop.mp3', frm=1.9, dr=-8)
lwg = piece('l_wages', 4, 540, 1158, 1, 1.0, z=10, show=False); slap(lwg, at(6, 0.86), dy=-10)
lfb = piece('l_feb26', 4, 310, 1290, -3, 0.9, z=10, show=False); hit(lfb, s[7] + 0.03, 'key-press.mp3', frm=1.8)
sna = piece('stamp_noappeal', 4, 770, 1290, -6, 0.85, z=12, show=False); hit(sna, at(7, 0.3), 'impact-bass-2.mp3', frm=2.2); shake(at(7, 0.32))
zoom(s[6] + 0.1, 1.07, '50% 22%', 1.4); zoom(at(6, 0.4), 1.0, '50% 40%', 0.3); zoom(at(6, 0.46), 1.06, '50% 38%', 1.2)
zoom(at(6, 0.68), 1.0, '50% 50%', 0.3); zoom(at(6, 0.76), 1.1, '50% 50%', 1.6); zoom(s[7] - 0.05, 1.0, '50% 60%', 0.3)
zoom(s[7] + 0.3, 1.08, '55% 68%', 1.5); drift(s[6], s[8])

# S5 "But the season after he left, PSG won the Champions League."
cam(5, s[8] - 0.15); sfx('whoosh-cinematic.mp3', s[8] - 0.2, 0.4, 1.0)
l25 = piece('l_2425', 5, 540, 290, -2, 0.9, z=8, show=False); hit(l25, s[8] + 0.05, 'impact-bass-1.mp3', frm=1.8, d=0.16)
la = piece('l_after', 5, 540, 480, 2, 1.0, z=9, show=False); hit(la, at(8, 0.18), 'pop.mp3', frm=1.8, dr=-6)
d5 = piece('disc_red', 5, 540, 790, 0, 0.78, z=2, show=False); slap(d5, at(8, 0.4), d=0.16, frm=0.5, dr=20, dy=0)
stt = piece('star', 5, 540, 780, -8, 0.95, z=5, show=False); hit(stt, at(8, 0.44), 'impact-bass-2.mp3', frm=1.6, dr=40, d=0.2); shake(at(8, 0.46))
js.append(f'tl.to("#{stt[0]}",{{rotation:10,duration:{s[9] - at(8, 0.6):.2f},ease:"steps(9)"}},{at(8, 0.6):.3f});'); sfx('sparkle.mp3', at(8, 0.5), 0.3, 1.0)
sp5 = piece('strip_psg', 5, 540, 1070, -2, 0.9, z=7, show=False); hit(sp5, at(8, 0.52), 'key-press.mp3', frm=1.7, dy=-20)
lcl = piece('l_ucl', 5, 540, 1255, 2, 0.98, z=10, show=False); hit(lcl, at(8, 0.66), 'impact-bass-1.mp3', frm=2.0, dr=-6); shake(at(8, 0.68))
zoom(s[8] + 0.1, 1.06, '50% 25%', 1.2); zoom(at(8, 0.4), 1.0, '50% 45%', 0.3); zoom(at(8, 0.5), 1.08, '50% 58%', 1.6); drift(s[8], s[9])

# S6 the question, then the follow-hook (ST-06, in the queue for Sat 12 Dec), credits small above the caption band
cam(6, s[9] - 0.15); sfx('whoosh.mp3', s[9] - 0.2, 0.35, 0.57)
q = piece('q', 6, 540, 430, -3, 1.0, z=8, show=False)
slap(q, s[9] + 0.03, d=0.16, frm=1.7, dr=8, dy=0); boil(q, s[9] + 0.4, TOTAL, amp=0.7)
sfx('impact-bass-1.mp3', s[9] + 0.03, 0.4, 2.1)
tm = piece('l_tomorrow', 6, 540, 760, -2, 1.0, z=9, show=False); slap(tm, s[10] + 0.02, d=0.14, frm=1.8, dy=0); sfx('impact-bass-2.mp3', s[10] + 0.02, 0.45, 2.5)
nx1 = piece('l_next1', 6, 540, 890, 2, 1.0, z=10, show=False); slap(nx1, at(10, 0.2), d=0.14, frm=1.9, dr=6, dy=0); sfx('pop.mp3', at(10, 0.2), 0.6, 0.7)
nx2 = piece('l_next2', 6, 540, 1010, -2, 1.0, z=10, show=False); slap(nx2, at(10, 0.6), d=0.14, frm=1.9, dr=-6, dy=0); sfx('pop.mp3', at(10, 0.6), 0.6, 0.7)
for k, nm in enumerate(('l_srcA', 'l_drawn', 'l_notaff')):
    slap(piece(nm, 6, 540, 1160 + 34 * k, 0, 1.0, z=10, show=False), s[9] + 0.3, dy=0)
zoom(s[9] + 0.2, 1.04, '50% 30%', s[10] - s[9]); zoom(s[10], 1.0, '50% 50%', 0.3); drift(s[9], TOTAL)

# captions: one line each (<= 22 characters at 64 px), timed to the VO by character share of each spoken line
C = [(0, ['Mbappé turned down', 'Real Madrid in 2022.']),
     (1, ['Two years later,', 'he joined them', 'for free.']),
     (2, ['Instead, he signed', 'a new PSG deal.']),
     (3, ['In 2024 his contract', 'ran out.', "PSG's record scorer", 'left for no fee.']),
     (4, ['Then PSG did not pay', 'his last wages', 'and bonuses.']),
     (5, ['PSG said he had', 'agreed to give', 'them up.']),
     (6, ['In December 2025,', 'a Paris labour court', 'ordered PSG to pay him', 'a reported', '61 million euros.']),
     (7, ['PSG did not appeal.']),
     (8, ['But the season after', 'he left, PSG won the', 'Champions League.']),
     (9, ['Who won the split:', 'Mbappé or PSG?']),
     (10, ['Tomorrow: Messi quit', 'Argentina in 2016', 'after missing', 'a final penalty.'])]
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
