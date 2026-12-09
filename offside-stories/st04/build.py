"""ST-04 Messi / Lamine Yamal 2007 charity-calendar story Reel (collage style, from st03/st02). Kit (piece/slap/word/cam/
cap/...) and writer from cs01/build.py; cue times from vo/script.json (gen_vo.py). Seven stations. Facts: FACTS.md.
The 2007 photograph is never shown or redrawn: the tub is empty, nobody is drawn."""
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


def bubbles(st, cx, cy, t, t_end, sc=1.0):
    """soap bubbles popping up over the (empty) tub, then wobbling; deterministic"""
    out = []
    for k, (n, dx, dy) in enumerate((('bub0', -150, -10), ('bub1', -40, -60), ('bub2', 70, -20), ('bub0', 160, -70),
                                     ('bub3', -100, -105), ('bub1', 215, 0), ('bub3', 20, -125), ('bub2', -215, -45))):
        b = piece(n, st, cx + dx * sc, cy + dy * sc, 0, sc, z=7, show=False)
        slap(b, t + 0.06 * k, d=0.12, frm=0.3, dr=0, dy=30); boil(b, t + 0.06 * k + 0.2, t_end, amp=2.5, fps=4)
        out.append(b)
    return out


piece('news2', 0, 860, 1180, 4, z=1); piece('news1', 1, 540, 1250, -2, z=1); piece('news2', 2, 240, 800, -3.5, z=1)
piece('news1', 3, 560, 1200, 177, z=1); piece('news2', 4, 820, 820, 3, z=1); piece('news1', 5, 520, 330, -2, z=1)
piece('news2', 6, 300, 900, -4, z=1)

# S0 HOOK "In 2007, Messi bathed a baby for a charity calendar." / "That baby was Lamine Yamal." / "Messi was 20. Yamal, a few months old."
# frame 0: MESSI (ransom) + the Messi photo sticker (hero) already moving; 2007 by 0.1 s; the claim lands at 1.35 s
d0 = piece('disc_red', 0, 660, 880, 0, 1.0, z=2, show=False); slap(d0, 0.0, d=0.16, frm=0.5, dr=20, dy=0)
pm = piece('p_messi', 0, 790, 900, 3, 0.95, z=4, show=False); slap(pm, 0.0, d=0.16, frm=1.15, dr=-5, dy=-30)
js.append(f'tl.fromTo("#{pm[0]}",{{y:0}},{{y:-26,duration:{s[3]:.2f},ease:"none",immediateRender:false}},0.16);')
word('w_messi', 0, 540, 215, 0.0, stag=0.0, z=8, t_end=s[3])
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake(0.15)
n07 = piece('n2007', 0, 290, 520, -5, 0.8, z=9, show=False); slap(n07, 0.08, d=0.14, frm=1.9, dr=8, dy=0); sfx('pop.mp3', 0.08, 0.5, 0.7)
cl = piece('l_claim', 0, 400, 1190, -4, 0.92, z=11, show=False); slap(cl, 1.35, d=0.14, frm=2.0, dr=8, dy=0)
sfx('impact-bass-1.mp3', 1.35, 0.45, 2.1); shake(1.37); boil(cl, 1.6, s[2], amp=0.7)
tb0 = piece('tub', 0, 300, 890, -5, 0.62, z=6, show=False); slap(tb0, 1.9, d=0.16, frm=1.6, dr=10, dy=-30); sfx('whoosh.mp3', 1.85, 0.35, 0.57)
bb0 = bubbles(0, 300, 800, 2.1, s[2], 0.62); sfx('pop.mp3', 2.1, 0.5, 0.7); sfx('sparkle.mp3', 2.2, 0.25, 1.0)
lc = piece('l_calendar', 0, 330, 1310, 2, 0.95, z=10, show=False); slap(lc, at(0, 0.7), dy=-20); sfx('key-press.mp3', at(0, 0.7), 0.6, 0.43)
lp = piece('l_p2010', 0, 800, 1362, 0, 1.0, z=10, show=False); slap(lp, 0.5, dy=0)
# "That baby was Lamine Yamal."
fade(n07, s[1] - 0.05)
word('w_yamal', 0, 310, 500, s[1] + 0.25, stag=0.03, maxw=540, z=9, t_end=s[3])
sfx('impact-bass-2.mp3', s[1] + 0.25, 0.5, 2.5); shake(s[1] + 0.3)
# "Messi was 20. Yamal, a few months old."
fade(cl, s[2] - 0.05); fade(lc, s[2] - 0.05)
n20 = piece('n20', 0, 760, 1200, 5, 0.85, z=11, show=False); slap(n20, s[2] + 0.2, d=0.14, frm=2.0, dr=-8, dy=0)
sfx('impact-bass-1.mp3', s[2] + 0.2, 0.45, 2.1); boil(n20, s[2] + 0.5, s[3], amp=0.8)
lm = piece('l_months', 0, 320, 1180, -3, 0.82, z=11, show=False); slap(lm, at(2, 0.5), d=0.14, frm=1.9, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(2, 0.5), 0.45, 2.5); shake(at(2, 0.52))
zoom(0.3, 1.08, '55% 40%', 1.3); zoom(1.9, 1.0, '40% 60%', 0.6); zoom(s[1], 1.07, '30% 35%', 1.4)
zoom(s[2], 1.0, '50% 50%', 0.3); zoom(s[2] + 0.4, 1.06, '50% 62%', 1.6); drift(0.2, s[3])

# S1 "It was for the 2008 calendar, by the newspaper Sport, and UNICEF."
cam(1, s[3] - 0.15); sfx('whoosh-cinematic.mp3', s[3] - 0.2, 0.4, 1.0)
ls = piece('l_shoot', 1, 380, 290, -3, 0.95, z=8, show=False); slap(ls, s[3] + 0.05, d=0.16, frm=1.8, dr=8, dy=0); sfx('impact-bass-1.mp3', s[3] + 0.05, 0.4, 2.1)
cal = piece('calendar', 1, 310, 780, -4, 0.92, z=5, show=False); slap(cal, at(3, 0.18), d=0.16, frm=1.5, dr=-8, dy=-30); sfx('pop.mp3', at(3, 0.18), 0.6, 0.7)
le = piece('l_edition', 1, 660, 430, 2, 0.95, z=9, show=False); slap(le, at(3, 0.3), d=0.14, frm=1.9, dr=-6, dy=0)
sfx('impact-bass-2.mp3', at(3, 0.3), 0.45, 2.5); shake(at(3, 0.32)); boil(cal, at(3, 0.4), s[4], amp=0.7)
lsp = piece('l_sport', 1, 760, 760, 4, 0.8, z=9, show=False); slap(lsp, at(3, 0.6), d=0.14, frm=1.8, dr=8, dy=0); sfx('impact-bass-1.mp3', at(3, 0.6), 0.4, 2.1)
lu = piece('l_unicef', 1, 790, 960, -4, 0.9, z=9, show=False); slap(lu, at(3, 0.84), d=0.14, frm=1.9, dr=-8, dy=0); sfx('impact-bass-1.mp3', at(3, 0.84), 0.4, 2.1)
st1 = piece('stripes', 1, 560, 1190, -2, 0.8, z=8, show=False); slap(st1, at(3, 0.45), d=0.14, frm=1.7, dy=-20); sfx('key-press.mp3', at(3, 0.45), 0.6, 0.43)
lf = piece('l_funds', 1, 540, 1330, 1, 1.0, z=9, show=False); slap(lf, at(3, 0.9), dy=-10)
zoom(s[3] + 0.1, 1.07, '45% 28%', 1.0); zoom(at(3, 0.5), 1.0, '50% 50%', 0.4); zoom(at(3, 0.6), 1.06, '65% 50%', 1.6); drift(s[3], s[4])

# S2 "Yamal's family won a raffle in Mataro: a photo with a Barca player." / "By chance, they got Messi."
cam(2, s[4] - 0.15); sfx('whoosh.mp3', s[4] - 0.2, 0.35, 0.57)
tk = piece('ticket', 2, 430, 400, -5, 1.0, z=6, show=False); slap(tk, s[4] + 0.05, d=0.16, frm=1.6, dr=10, dy=-30); sfx('impact-bass-1.mp3', s[4] + 0.05, 0.4, 2.1)
sw = piece('stamp_won', 2, 830, 320, -12, 0.9, z=9, show=False); slap(sw, at(4, 0.28), d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(4, 0.28), 0.45, 2.5); shake(at(4, 0.3)); boil(tk, at(4, 0.3), s[6], amp=0.8)
lma = piece('l_mataro', 2, 470, 650, 3, 0.9, z=8, show=False); slap(lma, at(4, 0.45), d=0.14, frm=1.8, dr=-6, dy=0); sfx('pop.mp3', at(4, 0.45), 0.6, 0.7)
lpr = piece('l_prize', 2, 500, 790, -1, 1.0, z=8, show=False); slap(lpr, at(4, 0.62), dy=-10); sfx('key-press.mp3', at(4, 0.62), 0.6, 0.43)
st2 = piece('stripes', 2, 430, 940, -3, 0.62, z=7, show=False); slap(st2, at(4, 0.8), d=0.14, frm=1.7, dy=-20); sfx('pop.mp3', at(4, 0.8), 0.5, 0.7)
p2 = piece('p_messi_s', 2, 810, 960, 3, 0.9, z=5, show=False); slap(p2, s[5] + 0.3, d=0.16, frm=1.3, dr=6, dy=-30)
lch = piece('l_chance', 2, 300, 1120, -4, 0.9, z=9, show=False); slap(lch, s[5] + 0.03, d=0.14, frm=1.9, dr=8, dy=0); sfx('impact-bass-1.mp3', s[5] + 0.03, 0.4, 2.1)
word('w_messi', 2, 350, 1265, s[5] + 0.3, stag=0.03, maxw=520, z=9, t_end=s[6])
sfx('impact-bass-2.mp3', s[5] + 0.3, 0.5, 2.5); shake(s[5] + 0.35)
zoom(s[4] + 0.1, 1.07, '45% 25%', 1.0); zoom(at(4, 0.42), 1.0, '50% 45%', 0.4); zoom(at(4, 0.6), 1.05, '45% 45%', 1.2)
zoom(s[5] - 0.05, 1.08, '55% 62%', 1.4); drift(s[4], s[6])

# S3 "The photographer says Messi didn't know how to hold him at first."
cam(3, s[6] - 0.15); sfx('whoosh-cinematic.mp3', s[6] - 0.2, 0.4, 1.0)
lcn = piece('l_campnou', 3, 540, 280, -1, 1.0, z=8, show=False); slap(lcn, s[6] + 0.25, dy=-10); sfx('key-press.mp3', s[6] + 0.25, 0.6, 0.43)
tb3 = piece('tub', 3, 540, 640, 3, 1.05, z=5, show=False); slap(tb3, s[6] + 0.03, d=0.16, frm=1.5, dr=-8, dy=-30); sfx('impact-bass-1.mp3', s[6] + 0.03, 0.4, 2.1)
bubbles(3, 540, 470, s[6] + 0.2, s[7], 1.05); sfx('sparkle.mp3', s[6] + 0.25, 0.25, 1.0)
lmo = piece('l_monfort', 3, 540, 930, -2, 0.95, z=9, show=False); slap(lmo, at(6, 0.12), d=0.14, frm=1.8, dr=6, dy=0); sfx('pop.mp3', at(6, 0.12), 0.6, 0.7)
hd = piece('hold', 3, 540, 1160, 2, 0.98, z=10, show=False); slap(hd, at(6, 0.42), d=0.14, frm=1.6, dr=-6, dy=0)
sfx('impact-bass-2.mp3', at(6, 0.42), 0.4, 2.5); shake(at(6, 0.45)); boil(hd, at(6, 0.6), s[7], amp=0.6)
ltn = piece('l_tubnote', 3, 540, 1356, 0, 1.0, z=10, show=False); slap(ltn, s[6] + 0.3, dy=0)
zoom(s[6] + 0.1, 1.07, '50% 32%', 1.2); zoom(at(6, 0.4), 1.09, '50% 60%', 1.8); drift(s[6], s[7])

# S4 "The photos were forgotten until July 2024, when Yamal's father posted one." / "He wrote: 'The beginning of two legends.'"
cam(4, s[7] - 0.15); sfx('whoosh.mp3', s[7] - 0.2, 0.35, 0.57)
c4 = piece('calendar', 4, 250, 500, -8, 0.6, z=4, show=False); slap(c4, s[7] + 0.03, d=0.16, frm=1.5, dr=8, dy=-30)
sf_ = piece('stamp_forgot', 4, 330, 800, -8, 0.95, z=9, show=False); slap(sf_, at(7, 0.25), d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(7, 0.25), 0.45, 2.5); shake(at(7, 0.27))
n24 = piece('n2024', 4, 700, 340, 4, 0.82, z=8, show=False); slap(n24, at(7, 0.45), d=0.14, frm=1.9, dr=-8, dy=0); sfx('impact-bass-1.mp3', at(7, 0.45), 0.4, 2.1)
leu = piece('l_euro', 4, 720, 540, -3, 0.9, z=9, show=False); slap(leu, at(7, 0.6), d=0.14, frm=1.8, dr=6, dy=0); sfx('pop.mp3', at(7, 0.6), 0.6, 0.7)
lfa = piece('l_father', 4, 600, 930, 1, 1.0, z=9, show=False); slap(lfa, at(7, 0.75), dy=-10); sfx('key-press.mp3', at(7, 0.75), 0.6, 0.43)
qt = piece('quote', 4, 540, 1160, -2, 0.98, z=10, show=False); slap(qt, s[8] + 0.2, d=0.14, frm=1.6, dr=6, dy=0)
sfx('impact-bass-2.mp3', s[8] + 0.2, 0.4, 2.5); shake(s[8] + 0.23); boil(qt, s[8] + 0.5, s[9], amp=0.6); sfx('typing.mp3', s[8] + 0.3, 0.3, 1.0)
zoom(s[7] + 0.1, 1.06, '35% 30%', 1.0); zoom(at(7, 0.42), 1.0, '50% 40%', 0.4); zoom(at(7, 0.55), 1.06, '60% 35%', 1.4)
zoom(s[8], 1.1, '50% 60%', 2.0); drift(s[7], s[9])

# S5 "This July, they met in the World Cup final."
cam(5, s[9] - 0.15); sfx('whoosh-cinematic.mp3', s[9] - 0.2, 0.4, 1.0)
n26 = piece('n2026', 5, 540, 290, -2, 0.9, z=8, show=False); slap(n26, s[9] + 0.05, d=0.16, frm=1.8, dr=8, dy=0); sfx('impact-bass-1.mp3', s[9] + 0.05, 0.4, 2.1)
shm = piece('sh_messi', 5, 290, 790, -6, 0.72, z=5, show=False); slap(shm, at(9, 0.25), d=0.16, frm=1.4, dr=-8, dy=-30)
shy = piece('sh_yamal', 5, 790, 790, 6, 0.72, z=5, show=False); slap(shy, at(9, 0.32), d=0.16, frm=1.4, dr=8, dy=-30); sfx('pop.mp3', at(9, 0.3), 0.6, 0.7)
fa = piece('flag_arg', 5, 150, 600, -10, 0.5, z=7, show=False); slap(fa, at(9, 0.38), d=0.14, frm=1.6, dr=-10, dy=0)
fe = piece('flag_esp', 5, 930, 600, 10, 0.5, z=7, show=False); slap(fe, at(9, 0.42), d=0.14, frm=1.6, dr=10, dy=0)
n39 = piece('n39', 5, 290, 1010, -3, 0.9, z=9, show=False); slap(n39, at(9, 0.5), d=0.14, frm=1.8, dy=0)
n19 = piece('n19', 5, 790, 1010, 3, 0.9, z=9, show=False); slap(n19, at(9, 0.55), d=0.14, frm=1.8, dy=0); sfx('key-press.mp3', at(9, 0.5), 0.6, 0.43)
lw = piece('l_wcf', 5, 540, 480, 2, 0.9, z=10, show=False); slap(lw, at(9, 0.62), d=0.14, frm=2.0, dr=-6, dy=0)
sfx('impact-bass-2.mp3', at(9, 0.62), 0.5, 2.5); shake(at(9, 0.64))
lsc = piece('l_score', 5, 540, 1190, -2, 0.95, z=10, show=False); slap(lsc, at(9, 0.85), d=0.14, frm=1.8, dr=6, dy=0); sfx('pop.mp3', at(9, 0.85), 0.6, 0.7)
lae = piece('l_aet', 5, 540, 1300, 1, 1.0, z=10, show=False); slap(lae, at(9, 0.92), dy=-10)
zoom(s[9] + 0.1, 1.06, '50% 28%', 0.9); zoom(at(9, 0.45), 1.0, '50% 45%', 0.4); zoom(at(9, 0.6), 1.05, '50% 50%', 1.6); drift(s[9], s[10])

# S6 the question, then the follow-hook (ST-05, scheduled Fri 11 Dec), credits small above the caption band
cam(6, s[10] - 0.15); sfx('whoosh.mp3', s[10] - 0.2, 0.35, 0.57)
q = piece('q', 6, 540, 430, -3, 1.0, z=8, show=False)
slap(q, s[10] + 0.03, d=0.16, frm=1.7, dr=8, dy=0); boil(q, s[10] + 0.4, TOTAL, amp=0.7)
sfx('impact-bass-1.mp3', s[10] + 0.03, 0.4, 2.1)
tm = piece('l_tomorrow', 6, 540, 760, -2, 1.0, z=9, show=False); slap(tm, s[11] + 0.02, d=0.14, frm=1.8, dy=0); sfx('impact-bass-2.mp3', s[11] + 0.02, 0.45, 2.5)
nx1 = piece('l_next1', 6, 540, 890, 2, 1.0, z=10, show=False); slap(nx1, at(11, 0.25), d=0.14, frm=1.9, dr=6, dy=0); sfx('pop.mp3', at(11, 0.25), 0.6, 0.7)
nx2 = piece('l_next2', 6, 540, 1010, -2, 1.0, z=10, show=False); slap(nx2, at(11, 0.6), d=0.14, frm=1.9, dr=-6, dy=0); sfx('pop.mp3', at(11, 0.6), 0.6, 0.7)
for k, nm in enumerate(('l_photo', 'l_srcA', 'l_drawn', 'l_notaff')):
    slap(piece(nm, 6, 540, 1150 + 34 * k, 0, 1.0, z=10, show=False), s[10] + 0.3, dy=0)
zoom(s[10] + 0.2, 1.04, '50% 35%', s[11] - s[10]); zoom(s[11], 1.0, '50% 50%', 0.3); drift(s[10], TOTAL)

# captions: one line each (<= 22 characters at 64 px), timed to the VO by character share of each spoken line
C = [(0, ['In 2007, Messi bathed', 'a baby for a', 'charity calendar.']),
     (1, ['That baby was', 'Lamine Yamal.']),
     (2, ['Messi was 20.', 'Yamal, a few', 'months old.']),
     (3, ['It was for the 2008', 'calendar by the', 'newspaper Sport', 'and UNICEF.']),
     (4, ["Yamal's family won", 'a raffle in Mataró:', 'a photo with', 'a Barça player.']),
     (5, ['By chance,', 'they got Messi.']),
     (6, ['The photographer says', "Messi didn't know how", 'to hold him at first.']),
     (7, ['The photos were', 'forgotten until', 'July 2024, when', "Yamal's father", 'posted one.']),
     (8, ['He wrote:', '"The beginning', 'of two legends."']),
     (9, ['This July, they met in', 'the World Cup final.']),
     (10, ['Coincidence,', 'or destiny?']),
     (11, ['Tomorrow: Mbappé', 'turned down', 'Real Madrid,', 'then joined them', 'for free.'])]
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
