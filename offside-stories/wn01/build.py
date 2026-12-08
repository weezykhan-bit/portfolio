"""WN-01 After the Whistle #1: Gerard Pique, then (Barca 2009, six trophies) and now (Kings League founder, FC Andorra owner).
Collage kit from cs01/build.py (via nw01); cue times from vo/script.json. Facts: FACTS.md."""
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

piece('news2', 0, 880, 1240, 4, z=1); piece('news1', 1, 540, 1250, -2, z=1)
piece('news2', 2, 240, 760, -3.5, z=1); piece('news1', 3, 560, 1240, 177, z=1); piece('news2', 4, 820, 820, 3, z=1)

# S0 THEN (frame 0, moving): FC BARCELONA strip + 2009 + big 6 + cups + PIQUE; NOW: KINGS LEAGUE FOUNDER lands at 1.35 s
slap(piece('stripes', 0, 540, 205, -3, 0.95, z=6, show=False), 0.0, d=0.16, frm=1.25, dr=5, dy=-10)
n09 = piece('n_2009', 0, 290, 450, -5, 0.8, z=7, show=False); slap(n09, 0.0, d=0.16, frm=1.3, dr=-6, dy=0)
n6 = piece('n_6', 0, 720, 560, 4, 0.85, z=7, show=False); slap(n6, 0.0, d=0.18, frm=1.2, dr=8, dy=0); boil(n6, 0.3, s[1], amp=0.9)
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake(0.12)
slap(piece('l_then', 0, 900, 330, 6, 1.0, z=8, show=False), 0.05, dy=-10)
slap(piece('l_trophies', 0, 720, 815, -2, 0.8, z=8, show=False), 0.1, d=0.14, frm=1.5, dy=0)
slap(piece('l_oneyear', 0, 290, 600, 2, 1.0, z=8, show=False), 0.25, dy=-10)
for k in range(6):
    slap(piece(f'cup{k}', 0, 150 + k * 156, 1010 + (k % 2) * 18, (-1) ** k * 6, 0.72, z=5, show=False), 0.04 + k * 0.07, d=0.12, frm=1.6, dr=12, dy=-30)
sfx('pop.mp3', 0.05, 0.4, 0.7)
word('w_pique', 0, 540, 1235, 0.2, stag=0.04, maxw=700, z=6, t_end=s[1])
st = piece('stamp_now', 0, 280, 790, -10, 0.95, z=11, show=False); slap(st, 1.35, d=0.12, frm=2.2, dr=8, dy=0)
fd = piece('l_founder', 0, 560, 1015, -3, 1.0, z=10, show=False); slap(fd, 1.38, d=0.14, frm=1.8, dr=-6, dy=0); boil(fd, 1.7, s[1], amp=0.6)
sfx('impact-bass-1.mp3', 1.35, 0.5, 2.1); shake(1.37)
slap(piece('l_srcA', 0, 540, SRC_Y, 1, z=6, show=False), 0.5, dy=-20)
zoom(0.0, 1.08, '50% 45%', 1.6); zoom(1.6, 1.0, '50% 50%', 1.2); drift(0.0, s[1])
cap('Barça, 2009:', s[0], at(0, 0.27)); cap('six trophies.', at(0, 0.27), at(0, 0.52))
cap('Now, Gerard Piqué runs his own league.', at(0, 0.52), s[1] - 0.05)

# S1 Kings League
cam(1, s[1] - 0.15); sfx('whoosh-cinematic.mp3', s[1] - 0.2, 0.4, 1.0)
slap(piece('stamp_founder', 1, 800, 640, 8, 0.9, z=9, show=False), at(1, 0.12), d=0.12, frm=2.0, dr=6, dy=0); sfx('impact-bass-1.mp3', at(1, 0.12), 0.4, 2.1)
word('w_kings', 1, 540, 250, at(1, 0.2), stag=0.03, maxw=760, z=7, t_end=s[2])
word('w_league', 1, 540, 450, at(1, 0.27), stag=0.03, maxw=820, z=7, t_end=s[2])
sfx('pop.mp3', at(1, 0.2), 0.5, 0.7); shake(at(1, 0.3))
slap(piece('l_7aside', 1, 290, 690, -4, 0.9, z=8, show=False), at(1, 0.42), d=0.14, frm=1.7, dr=-8, dy=0); sfx('pop.mp3', at(1, 0.42), 0.6, 0.7)
b1 = piece('ball', 1, 250, 905, 0, 0.32, z=6, show=False)
js.append(f'tl.set("#{b1[0]}",{{opacity:1}},{at(1, 0.45):.3f});')
js.append(f'tl.fromTo("#{b1[0]}",{{x:-500,rotation:-300}},{{x:0,rotation:0,duration:0.6,ease:"steps(8)",immediateRender:false}},{at(1, 0.45):.3f});')
sc = piece('screen', 1, 650, 960, 3, 1.05, z=7, show=False); slap(sc, at(1, 0.66), d=0.16, frm=1.5, dr=-6, dy=-30); boil(sc, at(1, 0.66) + 0.3, s[2], amp=0.6)
sfx('whoosh.mp3', at(1, 0.66), 0.3, 0.57)
ls = piece('l_streamers', 1, 540, 1245, -2, 0.95, z=9, show=False); slap(ls, at(1, 0.8), d=0.14, frm=1.8, dr=6, dy=0)
sfx('impact-bass-2.mp3', at(1, 0.8), 0.4, 2.5); shake(at(1, 0.82))
slap(piece('l_srcB', 1, 540, SRC_Y, -1, z=6, show=False), at(1, 0.3), dy=-20)
zoom(at(1, 0.66), 1.05, '55% 52%', 0.5); zoom(s[2] - 0.5, 1.0, '50% 50%', 0.3); drift(s[1], s[2])
cap('He founded the Kings League:', s[1], at(1, 0.36)); cap('seven-a-side football,', at(1, 0.36), at(1, 0.66))
cap('with teams run by streamers.', at(1, 0.66), s[2] - 0.05)

# S2 money: $63m round (2026), $160m+ total, both reported
cam(2, s[2] - 0.15); sfx('whoosh.mp3', s[2] - 0.2, 0.35, 0.57)
slap(piece('l_round', 2, 540, 225, -1, 1.0, z=8, show=False), s[2] + 0.05, dy=-20); sfx('key-press.mp3', s[2] + 0.05, 0.6, 0.5)
slap(piece('l_rep', 2, 540, 640, 2, 1.0, z=9, show=False), at(2, 0.45), dy=-10)
m63 = piece('n_63m', 2, 540, 440, -3, 0.95, z=8, show=False); slap(m63, at(2, 0.6), d=0.16, frm=2.0, dr=8, dy=0); boil(m63, at(2, 0.6) + 0.3, s[4], amp=0.7)
sfx('impact-bass-2.mp3', at(2, 0.6), 0.55, 2.5); shake(at(2, 0.62))
for k, (xx, yy, r) in enumerate([(230, 800, 8), (850, 780, -6), (540, 830, 3)]):
    slap(piece(f'cash{k}', 2, xx, yy, r, 0.7, z=5 + k, show=False), at(2, 0.22) + k * 0.07, d=0.12, frm=1.5, dr=12, dy=-40)
sfx('pop.mp3', at(2, 0.22), 0.5, 0.7)
slap(piece('arrow', 2, 290, 1000, 90, 0.45, z=6, show=False), s[3] + 0.05, d=0.14, frm=1.3, dr=-10, dy=0); sfx('whoosh.mp3', s[3] + 0.05, 0.3, 0.57)
slap(piece('l_total', 2, 680, 990, -2, 1.0, z=8, show=False), s[3] + 0.15, dy=-20)
m160 = piece('n_160m', 2, 540, 1160, 3, 0.95, z=9, show=False); slap(m160, at(3, 0.55), d=0.16, frm=2.0, dr=-8, dy=0); boil(m160, at(3, 0.55) + 0.3, s[4], amp=0.7)
sfx('impact-bass-1.mp3', at(3, 0.55), 0.5, 2.1); shake(at(3, 0.57))
slap(piece('l_notpay', 2, 540, 1320, -1, 1.0, z=9, show=False), at(3, 0.8), dy=-10)
slap(piece('l_srcC', 2, 540, SRC_Y, 1, z=6, show=False), at(2, 0.3), dy=-20)
zoom(at(2, 0.6), 1.06, '50% 30%', 0.4); zoom(s[3] - 0.2, 1.0, '50% 50%', 0.3); zoom(at(3, 0.55), 1.05, '50% 60%', 0.4); zoom(s[4] - 0.5, 1.0, '50% 50%', 0.3)
drift(s[2], s[4])
cap('In 2026 it raised', s[2], at(2, 0.4)); cap('a reported $63 million,', at(2, 0.4), s[3] - 0.02)
cap('taking its total', s[3], at(3, 0.45)); cap('past $160 million.', at(3, 0.45), s[4] - 0.05)

# S3 FC Andorra
cam(3, s[4] - 0.15); sfx('whoosh-cinematic.mp3', s[4] - 0.2, 0.4, 1.0)
slap(piece('l_proclub', 3, 540, 240, -3, 1.0, z=8, show=False), s[4] + 0.05, d=0.14, frm=1.8, dy=0); sfx('impact-bass-1.mp3', s[4] + 0.05, 0.35, 2.1)
an = piece('l_andorra', 3, 540, 500, 2, 1.0, z=8, show=False); slap(an, at(4, 0.27), d=0.16, frm=1.9, dr=-6, dy=0); boil(an, at(4, 0.27) + 0.3, s[5], amp=0.6)
sfx('impact-bass-2.mp3', at(4, 0.27), 0.5, 2.5); shake(at(4, 0.4))
ow = piece('t_owner', 3, 540, 790, -5, 1.0, z=9, show=False); slap(ow, at(4, 0.45), d=0.14, frm=1.6, dr=10, dy=-40); sfx('pop.mp3', at(4, 0.45), 0.6, 0.7)
slap(piece('l_division', 3, 540, 1060, 2, 1.0, z=9, show=False), at(4, 0.78), d=0.14, frm=1.7, dy=-20); sfx('key-press.mp3', at(4, 0.78), 0.6, 0.5)
slap(piece('ball', 3, 860, 300, 0, 0.3, z=6, show=False), at(4, 0.18), d=0.14, frm=1.6, dr=-30, dy=-40)
slap(piece('l_srcD', 3, 540, SRC_Y, -1, z=6, show=False), at(4, 0.3), dy=-20)
zoom(at(4, 0.45), 1.05, '50% 35%', 0.4); zoom(s[5] - 0.5, 1.0, '50% 50%', 0.3); drift(s[4], s[5])
cap('And he owns a pro club too.', s[4], at(4, 0.46)); cap('FC Andorra,', at(4, 0.46), at(4, 0.63))
cap("in Spain's second division.", at(4, 0.63), s[5] - 0.05)

# S4 question; ends here so the Reel loops back to the 2009 / 6 / PIQUE hook
cam(4, s[5] - 0.15); sfx('whoosh.mp3', s[5] - 0.2, 0.35, 0.57)
q = piece('q', 4, 540, 560, -3, 1.0, z=8, show=False); slap(q, s[5] + 0.05, d=0.16, frm=1.7, dr=8, dy=0); boil(q, s[5] + 0.4, TOTAL, amp=0.7)
sfx('impact-bass-1.mp3', s[5] + 0.05, 0.35, 2.1)
slap(piece('l_series', 4, 540, 880, 3, 1.0, z=9, show=False), at(5, 0.6), d=0.14, frm=1.8, dy=0); sfx('pop.mp3', at(5, 0.6), 0.6, 0.7)
word('w_offside', 4, 540, 1100, s[5] + 1.0, stag=0.03, maxw=600, t_end=TOTAL)
word('w_stories', 4, 540, 1240, s[5] + 1.2, stag=0.03, maxw=600, t_end=TOTAL)
drift(s[5], TOTAL)
cap('Better career:', s[5], at(5, 0.4)); cap('on the pitch, or after?', at(5, 0.4), TOTAL)
exec(tail)
print('END', END)
