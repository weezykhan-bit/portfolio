"""S-02 Sancho Reel (Sold Too Soon #2, collage style). Kit from cs01/build.py (via s01); cue times from vo/script.json."""
import json, numpy as np, soundfile as sf
S = json.load(open('vo/script.json'))
s = [d['start'] for d in S]
e = [d['start'] + d['dur'] for d in S]
END = round(e[-1] + 2.3, 2)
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

piece('news2', 0, 860, 1200, 4, z=1); piece('news1', 1, 540, 1250, -2, z=1)
piece('news2', 2, 260, 800, -3.5, z=1); piece('news1', 3, 560, 1200, 177, z=1); piece('news2', 4, 800, 820, 3, z=1)
piece('news1', 5, 540, 1300, 2, z=1)

# S0 hook: City shirt hero on frame 0 + City crest by 0.1 s; £8m lands ~1.35 s
sh = piece('shirt_city', 0, 600, 980, 3, 1.25, z=4, show=False); slap(sh, 0.0, d=0.16, frm=1.12, dr=-4, dy=-30)
js.append(f'tl.fromTo("#{sh[0]}",{{y:0}},{{y:-26,duration:{s[1]:.2f},ease:"none",immediateRender:false}},0.16);')
word('w_sancho', 0, 540, 250, 0.0, stag=0.04, z=8, t_end=s[1])
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake(0.15)
slap(piece('c_city', 0, 880, 600, 8, 1.1, z=10, show=False), 0.06, d=0.14, frm=1.8, dr=10, dy=0); sfx('pop.mp3', 0.06, 0.5, 0.7)
slap(piece('l_series', 0, 300, 440, -3, 0.9, z=8, show=False), 0.55, d=0.14, frm=1.6, dy=-20); sfx('pop.mp3', 0.55, 0.6, 0.7)
m8 = piece('n_8m', 0, 300, 1000, -10, 1.0, z=12, show=False); slap(m8, 1.35, d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-1.mp3', 1.35, 0.45, 2.1); shake(1.4); boil(m8, 1.7, s[1], amp=0.8)
slap(piece('l_reported', 0, 300, 1160, 2, 1.0, z=12, show=False), 1.6, d=0.12, frm=1.6, dy=-10)
slap(piece('l_srcA', 0, 540, 1680, 1, z=6, show=False), at(0, 0.7), dy=-20)
zoom(0.3, 1.08, '55% 40%', 1.6); zoom(2.2, 1.0, '50% 50%', s[1] - 2.4); drift(0.2, s[1])
cap('Why did Man City sell', s[0], at(0, 0.5)); cap('Jadon Sancho for just £8m?', at(0, 0.5), s[1] - 0.05)

# S1 age 17, rejected contract, first-team chances
cam(1, s[1] - 0.15); sfx('whoosh-cinematic.mp3', s[1] - 0.2, 0.4, 1.0)
a17 = piece('n17', 1, 300, 380, -5, 0.9, z=7, show=False); slap(a17, s[1] + 0.05, d=0.16, frm=1.9, dr=8, dy=0)
ct = piece('contract', 1, 560, 700, 3, 1.0, z=6, show=False); slap(ct, at(1, 0.4), d=0.14, frm=1.6, dy=-20); sfx('key-press.mp3', at(1, 0.4), 0.6, 0.5)
no = piece('stamp_no', 1, 600, 720, -12, 1.1, z=10, show=False); slap(no, at(1, 0.78), d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-1.mp3', at(1, 0.78), 0.45, 2.1); shake(at(1, 0.8))
ch = piece('l_chances', 1, 540, 1060, 2, 1.0, z=9, show=False); slap(ch, s[2] + 0.1, d=0.14, frm=1.8, dy=0); sfx('pop.mp3', s[2] + 0.1, 0.6, 0.7)
boil(ch, s[2] + 0.4, s[3], amp=0.6)
slap(piece('shirt_city', 1, 870, 380, 8, 0.55, z=5, show=False), at(2, 0.4), d=0.14, frm=1.4, dr=6, dy=-20); sfx('whoosh.mp3', at(2, 0.4), 0.3, 0.57)
slap(piece('c_city', 1, 230, 1250, -6, 0.9, z=8, show=False), at(2, 0.6), d=0.14, frm=1.8, dr=-10, dy=0)
drift(s[1], s[3])
cap('At 17, he turned down', s[1], at(1, 0.5)); cap('a new City contract.', at(1, 0.5), s[2] - 0.05)
cap('He was worried about', s[2], at(2, 0.5)); cap('his first-team chances.', at(2, 0.5), s[3] - 0.05)

# S2 2017 sold to Dortmund
cam(2, s[3] - 0.15); sfx('whoosh.mp3', s[3] - 0.2, 0.35, 0.57)
n17y = piece('n2017', 2, 540, 360, -4, 0.95, z=7, show=False); slap(n17y, s[3] + 0.05, d=0.16, frm=1.9, dr=8, dy=0); boil(n17y, s[3] + 0.4, s[4], amp=0.6)
word('w_dortmund', 2, 540, 620, at(3, 0.55), stag=0.03, z=8, t_end=s[4])
sb = piece('shirt_bvb', 2, 420, 1000, -4, 1.0, z=6, show=False); slap(sb, at(3, 0.6), d=0.14, frm=1.6, dy=-20)
sfx('impact-bass-1.mp3', at(3, 0.6), 0.45, 2.1); shake(at(3, 0.62))
slap(piece('c_bvb', 2, 840, 1000, 7, 1.2, z=9, show=False), at(3, 0.7), d=0.14, frm=1.8, dr=10, dy=0); sfx('pop.mp3', at(3, 0.7), 0.5, 0.7)
slap(piece('t_bvb', 2, 540, 1290, 3, 1.0, z=8, show=False), at(3, 0.3), dy=-20); sfx('key-press.mp3', at(3, 0.3), 0.6, 0.5)
drift(s[3], s[4])
cap('So in 2017, City', s[3], at(3, 0.45)); cap('sold him to Dortmund.', at(3, 0.45), s[4] - 0.05)

# S3 2021 United pay £73m
cam(3, s[4] - 0.15); sfx('whoosh-cinematic.mp3', s[4] - 0.2, 0.4, 1.0)
n21 = piece('n2021', 3, 540, 360, -4, 0.95, z=7, show=False); slap(n21, s[4] + 0.05, d=0.16, frm=1.9, dr=8, dy=0)
slap(piece('t_utd21', 3, 540, 620, 4, 1.0, z=6, show=False), at(4, 0.3), dy=-30); sfx('whoosh.mp3', at(4, 0.3), 0.35, 0.57)
su = piece('shirt_utd', 3, 850, 980, 6, 0.75, z=5, show=False); slap(su, at(4, 0.4), d=0.14, frm=1.4, dr=6, dy=-20)
m73 = piece('n_73m', 3, 420, 960, -5, 1.0, z=9, show=False); slap(m73, at(4, 0.7), d=0.16, frm=2.2, dr=8, dy=0); boil(m73, at(4, 0.7) + 0.3, s[5], amp=0.9)
sfx('impact-bass-2.mp3', at(4, 0.7), 0.5, 2.5); shake(at(4, 0.72))
slap(piece('c_utd', 3, 240, 620, -8, 1.0, z=8, show=False), at(4, 0.45), d=0.14, frm=1.8, dr=-10, dy=0); sfx('pop.mp3', at(4, 0.45), 0.5, 0.7)
slap(piece('l_srcB', 3, 540, 1680, -1, z=9, show=False), at(4, 0.8), dy=-20)
zoom(at(4, 0.68), 1.1, '45% 50%', 0.4); zoom(s[5] - 0.6, 1.0, '50% 50%', 0.4)
drift(s[4], s[5])
cap('Four years later,', s[4], at(4, 0.35)); cap('Man United paid £73m.', at(4, 0.35), s[5] - 0.05)

# S4 15% sell-on
cam(4, s[5] - 0.15); sfx('whoosh.mp3', s[5] - 0.2, 0.35, 0.57)
slap(piece('c_city', 4, 300, 420, -6, 1.2, z=8, show=False), s[5] + 0.05, d=0.14, frm=1.8, dr=8, dy=0); sfx('pop.mp3', s[5] + 0.05, 0.6, 0.7)
p15 = piece('n_15', 4, 660, 700, 5, 1.0, z=9, show=False); slap(p15, at(5, 0.55), d=0.16, frm=2.2, dr=-8, dy=0); boil(p15, at(5, 0.55) + 0.3, s[6], amp=0.8)
sfx('impact-bass-1.mp3', at(5, 0.55), 0.45, 2.1); shake(at(5, 0.58))
slap(piece('l_sellon', 4, 540, 1000, -2, 1.0, z=9, show=False), at(5, 0.75), dy=-20); sfx('key-press.mp3', at(5, 0.75), 0.6, 0.5)
slap(piece('c_utd', 4, 820, 1220, 8, 0.8, z=7, show=False), at(5, 0.3), d=0.14, frm=1.8, dr=10, dy=0)
drift(s[5], s[6])
cap('City reportedly kept', s[5], at(5, 0.45)); cap('a 15% sell-on cut.', at(5, 0.45), s[6] - 0.05)

# S5 question; ends here so the Reel loops
cam(5, s[6] - 0.15); sfx('whoosh.mp3', s[6] - 0.2, 0.35, 0.57)
q = piece('q', 5, 540, 560, -3, 1.0, z=8, show=False); slap(q, s[6] + 0.05, d=0.16, frm=1.7, dr=8, dy=0); boil(q, s[6] + 0.4, TOTAL, amp=0.7)
sfx('impact-bass-1.mp3', s[6] + 0.05, 0.35, 2.1)
yn = piece('l_yesno', 5, 540, 880, 4, 1.0, z=9, show=False); slap(yn, at(6, 0.55), d=0.14, frm=2.0, dy=0); sfx('pop.mp3', at(6, 0.55), 0.6, 0.7)
word('w_offside', 5, 540, 1150, s[6] + 1.0, stag=0.03, maxw=600, t_end=TOTAL)
word('w_stories', 5, 540, 1280, s[6] + 1.2, stag=0.03, maxw=600, t_end=TOTAL)
drift(s[6], TOTAL)
cap('Mistake by City?', s[6], at(6, 0.75)); cap('Yes or no.', at(6, 0.75), TOTAL)
exec(tail)
