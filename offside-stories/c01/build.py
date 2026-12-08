"""C-01 Reel: Arsenal v Real Madrid wage-bill gap (collage style). Kit from cs01/build.py (via nw01); cue times from vo/script.json."""
import json, numpy as np, soundfile as sf
S = json.load(open('vo/script.json'))
s = [d['start'] for d in S]
e = [d['start'] + d['dur'] for d in S]
END = round(e[-1] + 1.25, 2)
json.dump(dict(s=s, e=e, END=END), open('vo/times.json', 'w'))
sr = 24000; vo = np.zeros(int(END * sr))
for i, x in enumerate(S):
    a, _ = sf.read(f'vo/p{i:03d}.wav'); k = int(x['start'] * sr); vo[k:k + len(a)] = a
sf.write('assets/audio/vo.wav', vo, sr)
src = open('../cs01/build.py').read().replace('TOTAL = 23.22', f'TOTAL = {END}')
head, rest = src.split('# ================================================================= dressing')
tail = rest.split('# ================================================================= write')[1]
exec(head)
def shake(t):
    js.append(f'tl.fromTo("#cam",{{x:0}},{{x:10,duration:0.035,yoyo:true,repeat:5,ease:"none",immediateRender:false}},{t:.3f});')
def at(i, f): return s[i] + S[i]['dur'] * f
def zoom(t, sc, org, d): js.append(f'tl.to("#cam",{{scale:{sc},transformOrigin:"{org}",duration:{d:.2f},ease:"power1.inOut"}},{t:.3f});')
SRC_Y = 1585  # source lines stay above the bottom-15% IG UI band (y > 1632)

piece('news2', 0, 880, 1200, 4, z=1); piece('news1', 1, 540, 1250, -2, z=1)
piece('news2', 2, 240, 760, -3.5, z=1); piece('news1', 3, 560, 1240, 177, z=1); piece('news2', 4, 820, 820, 3, z=1)
piece('news1', 5, 540, 1280, 2, z=1)

# S0 hook: both crests + €? on screen and moving at frame 0; match stake kicker by 0.3 s
ca = piece('c_afc', 0, 250, 640, -7, 1.0, z=6, show=False); slap(ca, 0.0, d=0.16, frm=1.15, dr=-6, dy=-20)
cr = piece('c_rma', 0, 830, 640, 7, 1.0, z=6, show=False); slap(cr, 0.08, d=0.16, frm=1.15, dr=6, dy=-20)
vs = piece('l_vs', 0, 540, 640, -4, 0.9, z=7, show=False); slap(vs, 0.12, d=0.12, frm=1.6, dr=8, dy=0)
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake(0.15)
slap(piece('l_match', 0, 540, 250, -2, 1.0, z=8, show=False), 0.25, d=0.14, frm=1.6, dy=-20); sfx('pop.mp3', 0.25, 0.5, 0.7)
slap(piece('l_ucl', 0, 540, 340, 1, 1.0, z=8, show=False), 0.45, dy=-10)
q = piece('n_q', 0, 540, 1080, -5, 0.95, z=9, show=False); slap(q, at(0, 0.4), d=0.14, frm=2.0, dr=8, dy=0)
sfx('impact-bass-1.mp3', at(0, 0.4), 0.45, 2.1); shake(at(0, 0.42)); boil(q, at(0, 0.4) + 0.3, s[1], amp=1.2)
slap(piece('l_srcA', 0, 540, 420, 1, z=8, show=False), at(0, 0.5), dy=-20)
boil(ca, 0.4, s[1], amp=0.8); boil(cr, 0.45, s[1], amp=0.8)
zoom(0.2, 1.08, '50% 40%', 1.4); zoom(1.8, 1.0, '50% 50%', s[1] - 2.0); drift(0.2, s[1])
cap('How much more do', s[0], at(0, 0.4)); cap('Real Madrid pay their squad than Arsenal?', at(0, 0.4), s[1] - 0.05)

# S1 the gap
cam(1, s[1] - 0.15); sfx('whoosh-cinematic.mp3', s[1] - 0.2, 0.4, 1.0)
g = piece('n_100', 1, 540, 520, -4, 1.0, z=8, show=False); slap(g, s[1] + 0.25, d=0.16, frm=2.2, dr=8, dy=0)
sfx('impact-bass-2.mp3', s[1] + 0.25, 0.55, 2.5); shake(s[1] + 0.28); boil(g, s[1] + 0.6, s[2], amp=0.8)
slap(piece('l_more', 1, 540, 760, 3, 1.0, z=9, show=False), at(1, 0.45), d=0.14, frm=1.8, dy=0); sfx('pop.mp3', at(1, 0.45), 0.6, 0.7)
slap(piece('l_est', 1, 540, 880, -1, 1.0, z=9, show=False), at(1, 0.7), dy=-10); sfx('key-press.mp3', at(1, 0.7), 0.6, 0.5)
for k, (xx, yy, r) in enumerate([(240, 1110, 8), (840, 1080, -6), (540, 1170, 3)]):
    slap(piece(f'cash{k}', 1, xx, yy, r, 0.72, z=5 + k, show=False), at(1, 0.55) + k * 0.07, d=0.12, frm=1.5, dr=12, dy=-40)
slap(piece('l_srcW', 1, 540, SRC_Y, -1, z=6, show=False), at(1, 0.3), dy=-20)
zoom(s[1] + 0.25, 1.07, '50% 30%', 0.4); zoom(s[2] - 0.6, 1.0, '50% 50%', 0.35)
drift(s[1], s[2])
cap('Over €100m a year more,', s[1], at(1, 0.62)); cap('on the estimates.', at(1, 0.62), s[2] - 0.05)

# S2 Real Madrid
cam(2, s[2] - 0.15); sfx('whoosh.mp3', s[2] - 0.2, 0.35, 0.57)
slap(piece('c_rma', 2, 540, 420, -4, 0.85, z=7, show=False), s[2] + 0.05, d=0.14, frm=1.8, dr=8, dy=0); sfx('pop.mp3', s[2] + 0.05, 0.6, 0.7)
slap(piece('l_rma', 2, 540, 720, 2, 1.0, z=8, show=False), at(2, 0.15), d=0.14, frm=1.7, dy=-20); sfx('impact-bass-1.mp3', at(2, 0.15), 0.4, 2.1)
n3 = piece('n_350', 2, 540, 960, -3, 1.0, z=9, show=False); slap(n3, at(2, 0.45), d=0.16, frm=2.2, dr=-8, dy=0)
sfx('impact-bass-2.mp3', at(2, 0.45), 0.55, 2.5); shake(at(2, 0.47)); boil(n3, at(2, 0.45) + 0.3, s[3], amp=0.8)
slap(piece('l_range', 2, 540, 1140, 1, 1.0, z=10, show=False), at(2, 0.65), dy=-10); sfx('key-press.mp3', at(2, 0.65), 0.6, 0.5)
slap(piece('l_est', 2, 540, 1230, -1, 1.0, z=10, show=False), at(2, 0.8), dy=-10)
slap(piece('l_srcW', 2, 540, SRC_Y, 1, z=6, show=False), at(2, 0.3), dy=-20)
zoom(at(2, 0.45), 1.06, '50% 50%', 0.4); zoom(s[3] - 0.5, 1.0, '50% 50%', 0.3)
drift(s[2], s[3])
cap('Real Madrid: about', s[2], at(2, 0.32)); cap('€350m a year,', at(2, 0.32), at(2, 0.66)); cap('in fixed wages.', at(2, 0.66), s[3] - 0.05)

# S3 Arsenal (Real's number stays small, top right, for contrast)
cam(3, s[3] - 0.15); sfx('whoosh-cinematic.mp3', s[3] - 0.2, 0.4, 1.0)
slap(piece('c_afc', 3, 300, 470, -6, 0.85, z=7, show=False), s[3] + 0.05, d=0.14, frm=1.8, dr=-8, dy=0); sfx('pop.mp3', s[3] + 0.05, 0.6, 0.7)
slap(piece('n_350s', 3, 790, 400, 6, 1.0, z=7, show=False), s[3] + 0.15, d=0.14, frm=1.6, dy=-10)
slap(piece('c_rma', 3, 900, 600, 8, 0.4, z=8, show=False), s[3] + 0.2, d=0.12, frm=1.6, dy=0)
slap(piece('l_afc', 3, 540, 790, 2, 1.0, z=8, show=False), at(3, 0.2), d=0.14, frm=1.7, dy=-20)
n2 = piece('n_200', 3, 540, 1020, -3, 1.0, z=9, show=False); slap(n2, at(3, 0.5), d=0.16, frm=2.2, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(3, 0.5), 0.5, 2.5); shake(at(3, 0.52)); boil(n2, at(3, 0.5) + 0.3, s[4], amp=0.8)
slap(piece('l_afcsrc', 3, 540, 1210, 1, 1.0, z=10, show=False), at(3, 0.75), dy=-10); sfx('key-press.mp3', at(3, 0.75), 0.6, 0.5)
slap(piece('l_srcW', 3, 540, SRC_Y, -1, z=6, show=False), at(3, 0.3), dy=-20)
drift(s[3], s[4])
cap('Arsenal:', s[3], at(3, 0.3)); cap('about £200m.', at(3, 0.3), s[4] - 0.05)

# S4 never beaten + 5-1 (lines 4-5)
cam(4, s[4] - 0.15); sfx('whoosh.mp3', s[4] - 0.2, 0.35, 0.57)
h = piece('h2h', 4, 540, 330, 2, 1.0, z=7, show=False); slap(h, s[4] + 0.05, d=0.16, frm=1.6, dr=-6, dy=-30); sfx('key-press.mp3', s[4] + 0.1, 0.6, 0.5)
nb = piece('stamp_never', 4, 540, 600, -7, 1.0, z=10, show=False); slap(nb, at(4, 0.72), d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-1.mp3', at(4, 0.72), 0.5, 2.1); shake(at(4, 0.74))
slap(piece('c_afc', 4, 220, 900, -8, 0.6, z=8, show=False), s[5] + 0.05, d=0.14, frm=1.8, dr=-10, dy=0); sfx('pop.mp3', s[5] + 0.05, 0.5, 0.7)
f = piece('n_51', 4, 640, 950, 4, 0.9, z=9, show=False); slap(f, at(5, 0.6), d=0.16, frm=2.2, dr=-8, dy=0)
sfx('impact-bass-2.mp3', at(5, 0.6), 0.55, 2.5); shake(at(5, 0.62)); boil(f, at(5, 0.6) + 0.3, s[6], amp=0.8)
slap(piece('l_agg', 4, 540, 1210, -2, 1.0, z=10, show=False), at(5, 0.75), dy=-10)
slap(piece('l_srcH', 4, 540, SRC_Y, 1, z=6, show=False), at(4, 0.3), dy=-20)
zoom(at(4, 0.72), 1.06, '50% 30%', 0.4); zoom(s[5] - 0.3, 1.0, '50% 50%', 0.3)
zoom(at(5, 0.6), 1.06, '55% 50%', 0.4); zoom(s[6] - 0.5, 1.0, '50% 50%', 0.3)
drift(s[4], s[6])
cap('But in four European', s[4], at(4, 0.38)); cap('meetings, Real have', at(4, 0.38), at(4, 0.66)); cap('never beaten Arsenal.', at(4, 0.66), s[5] - 0.03)
cap('Last time, Arsenal', s[5], at(5, 0.5)); cap('won 5-1 on aggregate.', at(5, 0.5), s[6] - 0.05)

# S5 question; ends here so the Reel loops back to the crests / €? hook
cam(5, s[6] - 0.15); sfx('whoosh.mp3', s[6] - 0.2, 0.35, 0.57)
qq = piece('q', 5, 540, 520, -3, 1.0, z=8, show=False); slap(qq, s[6] + 0.05, d=0.16, frm=1.7, dr=8, dy=0); boil(qq, s[6] + 0.4, TOTAL, amp=0.7)
sfx('impact-bass-1.mp3', s[6] + 0.05, 0.35, 2.1)
yn = piece('l_yesno', 5, 540, 840, 4, 1.0, z=9, show=False); slap(yn, at(6, 0.6), d=0.14, frm=2.0, dy=0); sfx('pop.mp3', at(6, 0.6), 0.6, 0.7)
slap(piece('c_afc', 5, 165, 860, -8, 0.5, z=7, show=False), at(6, 0.3), d=0.12, frm=1.6, dy=0)
slap(piece('c_rma', 5, 915, 860, 8, 0.5, z=7, show=False), at(6, 0.35), d=0.12, frm=1.6, dy=0)
word('w_offside', 5, 540, 1080, s[6] + 1.0, stag=0.03, maxw=520, t_end=TOTAL)
word('w_stories', 5, 540, 1210, s[6] + 1.2, stag=0.03, maxw=520, t_end=TOTAL)
drift(s[6], TOTAL)
cap('Does money win?', s[6], at(6, 0.6)); cap('Yes or no.', at(6, 0.6), TOTAL)
exec(tail)
print('END', END)
