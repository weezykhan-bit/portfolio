"""S-01 Pogba Reel (collage style). Kit from cs01/build.py; cue times from vo/script.json."""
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

# S0 "Manchester United let Paul Pogba leave for free in 2012."
# frame 0: Pogba photo cut-out (hero, ~60% of frame) + United crest already moving; FREE lands at 1.35 s (§3j/§3p)
pg = piece('p_pogba', 0, 640, 1010, 3, 1.0, z=4, show=False); slap(pg, 0.0, d=0.16, frm=1.12, dr=-4, dy=-30)
js.append(f'tl.fromTo("#{pg[0]}",{{y:0}},{{y:-26,duration:{s[1]:.2f},ease:"none",immediateRender:false}},0.16);')
word('w_pogba', 0, 540, 250, 0.0, stag=0.04, z=8, t_end=s[1])
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake(0.15)
slap(piece('c_utd', 0, 880, 640, 8, 1.1, z=10, show=False), 0.06, d=0.14, frm=1.8, dr=10, dy=0); sfx('pop.mp3', 0.06, 0.5, 0.7)
slap(piece('l_series', 0, 300, 440, -3, 0.9, z=8, show=False), 0.55, d=0.14, frm=1.6, dy=-20); sfx('pop.mp3', 0.55, 0.6, 0.7)
st = piece('stamp_free', 0, 330, 960, -14, 1.2, z=12, show=False); slap(st, 1.35, d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-1.mp3', 1.35, 0.45, 2.1); shake(1.4)
n12 = piece('n2012', 0, 300, 1250, -6, 0.8, z=9, show=False); slap(n12, at(0, 0.82), d=0.16, frm=2.0, dr=8, dy=0); boil(n12, at(0, 0.82) + 0.3, s[1], amp=0.8)
sfx('pop.mp3', at(0, 0.82), 0.6, 0.7)
zoom(0.3, 1.08, '55% 35%', 1.6); zoom(2.2, 1.0, '50% 50%', s[1] - 2.4); drift(0.2, s[1])
cap('Manchester United let Paul Pogba', s[0], at(0, 0.55)); cap('leave for free in 2012.', at(0, 0.55), s[1] - 0.05)

# S1 Juventus + four titles
cam(1, s[1] - 0.15); sfx('whoosh-cinematic.mp3', s[1] - 0.2, 0.4, 1.0)
word('w_juventus', 1, 540, 300, s[1] + 0.02, stag=0.03, z=8, t_end=s[3])
jv = piece('t_juve12', 1, 540, 620, -4, 1.1, z=6, show=False); slap(jv, at(1, 0.5), d=0.14, frm=1.7, dy=-20); sfx('key-press.mp3', at(1, 0.5), 0.6, 0.5)
ti = piece('titles', 1, 540, 1000, 3, 0.95, z=7, show=False); slap(ti, s[2] + 0.05, d=0.16, frm=1.6, dy=-30)
sfx('impact-bass-1.mp3', at(2, 0.55), 0.45, 2.1); shake(at(2, 0.6)); boil(ti, at(2, 0.6), s[3], amp=0.6)
slap(piece('ball', 1, 860, 1270, 0, 0.3, z=6, show=False), at(2, 0.7), d=0.14, frm=1.6, dy=0)
slap(piece('l_srcA', 1, 540, 1360, 1, z=6, show=False), at(1, 0.3), dy=-20)
drift(s[1], s[3])
cap('He joined Juventus.', s[1], s[2] - 0.05); cap('And won four Serie A titles.', s[2], s[3] - 0.05)
slap(piece('c_juve', 1, 880, 620, 7, 1.3, z=9, show=False), at(1, 0.65), d=0.14, frm=1.8, dr=10, dy=0)

# S2 2016: United buy him back, world record
cam(2, s[3] - 0.15); sfx('whoosh.mp3', s[3] - 0.2, 0.35, 0.57)
n16 = piece('n2016', 2, 540, 380, -4, 0.95, z=7, show=False); slap(n16, s[3] + 0.05, d=0.16, frm=1.9, dr=8, dy=0)
ut = piece('t_utd16', 2, 540, 700, 4, 1.1, z=6, show=False); slap(ut, at(3, 0.55), dy=-30); sfx('whoosh.mp3', at(3, 0.55), 0.35, 0.57)
m = piece('n_89m', 2, 500, 1000, -5, 0.9, z=9, show=False); slap(m, at(4, 0.45), d=0.16, frm=2.2, dr=8, dy=0); boil(m, at(4, 0.45) + 0.3, s[5], amp=0.9)
sfx('impact-bass-2.mp3', at(4, 0.45), 0.5, 2.5); shake(at(4, 0.5))
rc = piece('l_record', 2, 500, 1190, 3, 1.0, z=10, show=False); slap(rc, at(4, 0.2), d=0.14, frm=1.8, dy=0); sfx('pop.mp3', at(4, 0.2), 0.6, 0.7)
slap(piece('l_srcB', 2, 500, 1310, -1, z=9, show=False), at(4, 0.6), dy=-20)
zoom(s[4] - 0.1, 1.1, '50% 55%', 0.4)
pg2 = piece('p_pogba', 2, 880, 900, -3, 0.62, z=5, show=False); slap(pg2, at(3, 0.3), d=0.14, frm=1.3, dr=6, dy=-20); sfx('whoosh.mp3', at(3, 0.3), 0.3, 0.57)
drift(s[3], s[5])
cap('Four years later,', s[3], at(3, 0.45)); cap('United wanted him back.', at(3, 0.45), s[4] - 0.05)
cap('They paid a world-record £89 million.', s[4], s[5] - 0.05)
slap(piece('c_utd', 2, 245, 720, -8, 1.0, z=8, show=False), at(3, 0.6), d=0.14, frm=1.8, dr=-10, dy=0)

# S3 2022: contract out, free again
cam(3, s[5] - 0.15); sfx('whoosh-cinematic.mp3', s[5] - 0.2, 0.4, 1.0)
n22 = piece('n2022', 3, 540, 420, -4, 0.95, z=7, show=False); slap(n22, s[5] + 0.05, d=0.16, frm=1.9, dr=8, dy=0); boil(n22, s[5] + 0.4, s[6], amp=0.6)
slap(piece('l_contract', 3, 540, 640, 2, z=7, show=False), at(5, 0.6), dy=-20); sfx('key-press.mp3', at(5, 0.6), 0.6, 0.5)
st2 = piece('stamp_free2', 3, 540, 930, 12, 1.15, z=10, show=False); slap(st2, s[6] + 0.1, d=0.12, frm=2.2, dr=-8, dy=0)
sfx('impact-bass-1.mp3', s[6] + 0.1, 0.45, 2.1); shake(s[6] + 0.15)
ag = piece('l_again', 3, 560, 1230, -8, 1.0, z=11, show=False); slap(ag, at(6, 0.72), d=0.12, frm=2.3, dr=8, dy=0); boil(ag, at(6, 0.72) + 0.3, s[7], amp=0.9)
sfx('impact-bass-2.mp3', at(6, 0.72), 0.5, 2.5); shake(at(6, 0.76))
drift(s[5], s[7])
cap('In 2022, his contract ran out.', s[5], s[6] - 0.05); cap('And he left for free. Again.', s[6], s[7] - 0.05)
slap(piece('c_utd', 3, 890, 400, 8, 1.0, z=8, show=False), at(5, 0.3), d=0.14, frm=1.8, dr=10, dy=0)

# S4 Juventus got him for free both times
cam(4, s[7] - 0.15); sfx('whoosh.mp3', s[7] - 0.2, 0.35, 0.57)
a = piece('t_juve12', 4, 360, 520, -6, 1.0, z=6, show=False); slap(a, s[7] + 0.05, d=0.14, frm=1.7, dy=-20); sfx('pop.mp3', s[7] + 0.05, 0.6, 0.7)
b = piece('t_juve22', 4, 720, 800, 5, 1.0, z=7, show=False); slap(b, at(7, 0.4), d=0.14, frm=1.7, dy=-20); sfx('key-press.mp3', at(7, 0.4), 0.6, 0.5)
bt = piece('l_both', 4, 540, 1330, -3, 1.0, z=9, show=False); slap(bt, at(7, 0.7), d=0.14, frm=2.0, dy=0)
sfx('impact-bass-1.mp3', at(7, 0.7), 0.45, 2.1); shake(at(7, 0.74))
drift(s[7], s[8])
cap('Juventus got him for free both times.', s[7], s[8] - 0.05)
cj = piece('c_juve', 4, 300, 1020, -6, 1.3, z=8, show=False); slap(cj, at(7, 0.55), d=0.16, frm=2.0, dr=8, dy=0)

# S5 question; ends here so the Reel loops
cam(5, s[8] - 0.15); sfx('whoosh.mp3', s[8] - 0.2, 0.35, 0.57)
q = piece('q', 5, 540, 560, -3, 1.0, z=8, show=False); slap(q, s[8] + 0.05, d=0.16, frm=1.7, dr=8, dy=0); boil(q, s[8] + 0.4, TOTAL, amp=0.7)
sfx('impact-bass-1.mp3', s[8] + 0.05, 0.35, 2.1)
yn = piece('l_yesno', 5, 540, 880, 4, 1.0, z=9, show=False); slap(yn, at(8, 0.5), d=0.14, frm=2.0, dy=0); sfx('pop.mp3', at(8, 0.5), 0.6, 0.7)
word('w_offside', 5, 540, 1150, s[8] + 1.0, stag=0.03, maxw=600, t_end=TOTAL)
word('w_stories', 5, 540, 1280, s[8] + 1.2, stag=0.03, maxw=600, t_end=TOTAL)
drift(s[8], TOTAL)
cap('Worth it?', s[8], at(8, 0.45)); cap('Yes or no.', at(8, 0.45), TOTAL)
exec(tail)
