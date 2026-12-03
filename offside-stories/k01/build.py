"""K-01 Kane Reel (collage style). Kit from cs01/build.py; cue times from vo/script.json."""
import json
S = json.load(open('vo/script.json'))
s = [d['start'] for d in S]
e = [d['start'] + d['dur'] for d in S]
END = round(e[-1] + 1.9, 2)
src = open('../cs01/build.py').read().replace('TOTAL = 23.22', f'TOTAL = {END}')
head, rest = src.split('# ================================================================= dressing')
tail = rest.split('# ================================================================= write')[1]
exec(head)
def shake(t):
    js.append(f'tl.fromTo("#cam",{{x:0}},{{x:10,duration:0.035,yoyo:true,repeat:5,ease:"none",immediateRender:false}},{t:.3f});')
def at(i, f): return s[i] + S[i]['dur'] * f
def zoom(t, sc, org, d): js.append(f'tl.to("#cam",{{scale:{sc},transformOrigin:"{org}",duration:{d:.2f},ease:"power1.inOut"}},{t:.3f});')

piece('news2', 0, 860, 1200, 4, z=1); piece('news1', 1, 540, 1250, -2, z=1)
piece('news2', 2, 260, 800, -3.5, z=1); piece('news1', 3, 560, 1200, 177, z=1); piece('news2', 4, 800, 820, 3, z=1)

# S0 "Tottenham loaned Harry Kane out four times."  frame 0: shirt + KANE already slamming
sh = piece('shirt_spurs', 0, 540, 860, -4, 1.12, z=3, show=False); slap(sh, 0.0, d=0.16, frm=1.1, dr=-5, dy=-20)
word('w_kane', 0, 540, 260, 0.0, stag=0.04, z=8, t_end=s[1])
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake(0.15)
ld = piece('l_loaned', 0, 540, 1160, 3, 1.0, z=8, show=False); slap(ld, at(0, 0.35), d=0.14, frm=1.8, dy=0); sfx('pop.mp3', at(0, 0.35), 0.6, 0.7)
x4 = piece('n_x4', 0, 600, 1300, -6, 1.0, z=9, show=False); slap(x4, at(0, 0.78), d=0.16, frm=2.0, dr=8, dy=0); boil(x4, at(0, 0.78) + 0.3, s[1], amp=0.8)
sfx('impact-bass-1.mp3', at(0, 0.78), 0.45, 2.1); shake(at(0, 0.82))
zoom(0.3, 1.06, '50% 30%', s[1] - 0.6); drift(0.2, s[1])
cap('Tottenham loaned Harry Kane', s[0], at(0, 0.7)); cap('out four times.', at(0, 0.7), s[1] - 0.05)

# S1 the four loans, one tag per club on the beat
cam(1, s[1] - 0.15); sfx('whoosh-cinematic.mp3', s[1] - 0.2, 0.4, 1.0)
for k, (img, cx, cy, r, f) in enumerate([('t_orient', 330, 420, -6, 0.0), ('t_millwall', 760, 640, 5, 0.27),
                                         ('t_norwich', 330, 870, 4, 0.55), ('t_leicester', 750, 1090, -5, 0.78)]):
    t = at(1, f) + 0.02
    slap(piece(img, 1, cx, cy, r, 0.95, z=4 + k, show=False), t, d=0.14, frm=1.7, dy=-20)
    sfx('key-press.mp3' if k % 2 else 'pop.mp3', t, 0.6, 0.5)
st = piece('stamp_loan', 1, 560, 760, -14, 1.0, z=12, show=False); slap(st, e[1] - 0.15, d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-1.mp3', e[1] - 0.15, 0.45, 2.1); shake(e[1] - 0.05)
slap(piece('l_srcA', 1, 540, 1330, 1, z=6, show=False), at(1, 0.5), dy=-20)
drift(s[1], s[2])
cap('Leyton Orient. Millwall.', s[1], at(1, 0.55)); cap('Norwich. Leicester.', at(1, 0.55), s[2] - 0.05)

# S2 Spurs: chance, top scorer, won nothing
cam(2, s[2] - 0.15); sfx('whoosh.mp3', s[2] - 0.2, 0.35, 0.57)
word('w_tottenham', 2, 540, 300, s[2] + 0.02, stag=0.03, z=8, t_end=s[5])
slap(piece('l_chance', 2, 540, 470, -2, z=7, show=False), at(2, 0.6), dy=-20)
b = piece('ball', 2, 820, 760, 0, 0.34, z=5, show=False)
js.append(f'tl.set("#{b[0]}",{{opacity:1}},{s[3]:.3f});')
js.append(f'tl.fromTo("#{b[0]}",{{x:600,rotation:300}},{{x:0,rotation:0,duration:0.6,ease:"steps(8)",immediateRender:false}},{s[3]:.3f});')
n1 = piece('n_no1', 2, 380, 760, -5, 0.9, z=7, show=False); slap(n1, at(3, 0.2), d=0.16, frm=1.9, dr=8, dy=0)
sfx('impact-bass-1.mp3', at(3, 0.2), 0.4, 2.1)
slap(piece('l_topscorer', 2, 540, 960, 2, z=8, show=False), at(3, 0.55), dy=-20)
cb = piece('cabinet', 2, 540, 1180, 3, 0.85, z=9, show=False); slap(cb, s[4] - 0.05, d=0.16, frm=1.5, dy=-30)
nn = piece('n_nothing', 2, 560, 1220, -9, 1.0, z=11, show=False); slap(nn, at(4, 0.55), d=0.12, frm=2.3, dr=8, dy=0); boil(nn, at(4, 0.55) + 0.3, s[5], amp=0.9)
sfx('impact-bass-2.mp3', at(4, 0.55), 0.5, 2.5); shake(at(4, 0.6))
zoom(s[4] - 0.1, 1.12, '50% 62%', 0.4)
drift(s[2], s[5])
cap('Then Tottenham finally', s[2], at(2, 0.5)); cap('gave him a chance.', at(2, 0.5), s[3] - 0.05)
cap('He became their all-time top scorer.', s[3], s[4] - 0.05); cap('And won nothing.', s[4], s[5] - 0.05)

# S3 2023 Bayern Munich
cam(3, s[5] - 0.15); sfx('whoosh-cinematic.mp3', s[5] - 0.2, 0.4, 1.0)
n23 = piece('n2023', 3, 540, 420, -4, 0.95, z=7, show=False); slap(n23, s[5] + 0.05, d=0.16, frm=1.9, dr=8, dy=0); boil(n23, s[5] + 0.4, s[6], amp=0.6)
mu = piece('t_munich', 3, 540, 820, 4, 1.15, z=6, show=False); slap(mu, at(5, 0.45), dy=-30)
js.append(f'tl.fromTo("#{mu[0]}",{{x:0}},{{x:-60,duration:{s[6] - at(5, 0.45):.2f},ease:"none",immediateRender:false}},{at(5, 0.6):.3f});')
by = piece('l_bayern', 3, 540, 1060, -3, 1.0, z=8, show=False); slap(by, at(5, 0.62), d=0.14, frm=1.9, dy=0)
sfx('impact-bass-1.mp3', at(5, 0.62), 0.45, 2.1); sfx('whoosh.mp3', at(5, 0.45), 0.35, 0.57)
drift(s[5], s[6])
cap('In 2023, he left for Bayern Munich.', s[5], s[6] - 0.05)

# S4 Ballon d'Or + first Englishman since Owen 2001
cam(4, s[6] - 0.15); sfx('whoosh-cinematic.mp3', s[6] - 0.2, 0.4, 1.0)
dg = piece('disc_gold', 4, 540, 620, 0, 0.9, z=3, show=False); slap(dg, s[6] + 0.02, d=0.16, frm=0.5, dr=20, dy=0)
bl = piece('ball', 4, 540, 620, 0, 0.42, z=4, show=False); slap(bl, s[6] + 0.15, d=0.16, frm=1.6, dy=0)
js.append(f'tl.to("#{bl[0]}",{{rotation:40,duration:{s[8] - s[6]:.2f},ease:"none"}},{s[6] + 0.3:.3f});')
bo = piece('l_ballon', 4, 540, 1000, -3, 1.0, z=8, show=False); slap(bo, at(6, 0.55), d=0.16, frm=1.8, dy=0)
sfx('sparkle.mp3', at(6, 0.55), 0.5, 1.0); sfx('impact-bass-2.mp3', at(6, 0.55), 0.45, 2.5); shake(at(6, 0.6))
wn = piece('l_winner', 4, 540, 1120, 2, z=8, show=False); slap(wn, at(6, 0.75), dy=-20)
js.append(f'tl.to(["#{bo[0]}","#{wn[0]}"],{{y:-700,rotation:-20,opacity:0,duration:0.3,ease:"steps(5)"}},{s[7] - 0.12:.3f});')
js.append(f'tl.to("#cam",{{scale:1.1,transformOrigin:"50% 75%",duration:0.4,ease:"power2.inOut"}},{s[7] - 0.1:.3f});')
fi = piece('l_first', 4, 540, 1000, 2, 1.0, z=10, show=False); slap(fi, s[7] + 0.05, d=0.14, frm=1.6, dy=-20)
n01 = piece('n2001', 4, 330, 1220, -6, 0.75, z=11, show=False); slap(n01, at(7, 0.82), d=0.16, frm=1.9, dr=8, dy=0)
ow = piece('l_owen', 4, 720, 1240, 4, 0.8, z=12, show=False); slap(ow, at(7, 0.55), d=0.14, frm=1.8, dy=0)
sfx('impact-bass-1.mp3', at(7, 0.55), 0.4, 2.1); sfx('pop.mp3', at(7, 0.82), 0.6, 0.7)
slap(piece('l_srcB', 4, 540, 1370, -1, z=9, show=False), at(7, 0.3), dy=-20)
drift(s[6], s[8])
cap("In October, he won the Ballon d'Or.", s[6], s[7] - 0.05)
cap('The first Englishman since', s[7], at(7, 0.5)); cap('Michael Owen in 2001.', at(7, 0.5), s[8] - 0.05)

# S5 question; ends here so the Reel loops
cam(5, s[8] - 0.15); sfx('whoosh.mp3', s[8] - 0.2, 0.35, 0.57)
q = piece('q', 5, 540, 560, -3, 1.0, z=8, show=False); slap(q, s[8] + 0.05, d=0.16, frm=1.7, dr=8, dy=0); boil(q, s[8] + 0.4, TOTAL, amp=0.7)
sfx('impact-bass-1.mp3', s[8] + 0.05, 0.35, 2.1)
yn = piece('l_yesno', 5, 540, 900, 4, 1.0, z=9, show=False); slap(yn, at(8, 0.72), d=0.14, frm=2.0, dy=0); sfx('pop.mp3', at(8, 0.72), 0.6, 0.7)
word('w_offside', 5, 540, 1150, s[8] + 1.2, stag=0.03, maxw=600, t_end=TOTAL)
word('w_stories', 5, 540, 1280, s[8] + 1.4, stag=0.03, maxw=600, t_end=TOTAL)
drift(s[8], TOTAL)
cap('Would he have won it at Tottenham?', s[8], at(8, 0.85)); cap('Yes or no.', at(8, 0.85), TOTAL)
exec(tail)
