"""O-04 Reel: Man City began as a church team (collage style). Kit from cs01/build.py (via c01/o03); cue times from vo/script.json. Facts: FACTS.md."""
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
def hide(p, t): js.append(f'tl.to("#{p[0]}",{{opacity:0,duration:0.1}},{t:.3f});')
SRC_Y = 1340  # source lines sit above the caption band (y 1390-1600) and the bottom-15% IG UI band

piece('news2', 0, 880, 1200, 4, z=1); piece('news1', 1, 540, 1250, -2, z=1)
piece('news2', 2, 240, 760, -3.5, z=1); piece('news1', 3, 560, 1240, 177, z=1); piece('news2', 4, 820, 820, 3, z=1)
piece('news1', 5, 540, 1280, 2, z=1)

# S0 HOOK "Why were Man City started by a church?": crest + church + MAN CITY moving at frame 0; claim sticker ~1.05 s
cr = piece('c_city', 0, 290, 800, -6, 1.0, z=6, show=False); slap(cr, 0.0, d=0.16, frm=1.15, dr=-6, dy=-20)
ch = piece('church', 0, 770, 830, 5, 0.9, z=5, show=False); slap(ch, 0.04, d=0.16, frm=1.15, dr=6, dy=-20)
word('w_mancity', 0, 540, 300, 0.0, stag=0.012, z=8, t_end=s[1])
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake(0.15)
slap(piece('l_series', 0, 540, 500, -2, 0.9, z=8, show=False), 0.3, d=0.14, frm=1.6, dy=-20); sfx('pop.mp3', 0.3, 0.5, 0.7)
wy = piece('l_why', 0, 300, 1090, -8, 0.9, z=9, show=False); slap(wy, 0.55, d=0.12, frm=1.8, dr=8, dy=0)
cl = piece('l_claim', 0, 540, 1250, -3, 1.0, z=10, show=False); slap(cl, at(0, 0.4), d=0.14, frm=2.0, dr=8, dy=0)
sfx('impact-bass-1.mp3', at(0, 0.4), 0.45, 2.1); shake(at(0, 0.42)); boil(cl, at(0, 0.4) + 0.3, s[1], amp=1.0)
boil(cr, 0.4, s[1], amp=0.8); boil(ch, 0.45, s[1], amp=0.8)
zoom(0.2, 1.08, '50% 45%', 1.4); zoom(1.7, 1.0, '50% 50%', s[1] - 1.9); drift(0.2, s[1])

# S1 1880: St Mark's Church, West Gorton, forms a football team
cam(1, s[1] - 0.15); sfx('whoosh-cinematic.mp3', s[1] - 0.2, 0.4, 1.0)
n80 = piece('n1880', 1, 540, 300, -4, 0.9, z=7, show=False); slap(n80, s[1] + 0.05, d=0.16, frm=1.9, dr=8, dy=0); boil(n80, s[1] + 0.4, s[2], amp=0.6)
sfx('impact-bass-2.mp3', s[1] + 0.05, 0.5, 2.5); shake(s[1] + 0.1)
c1 = piece('church', 1, 300, 820, -4, 0.8, z=5, show=False); slap(c1, at(1, 0.24), d=0.18, frm=1.5, dr=-10)
slap(piece('l_stmarks', 1, 560, 560, 2, 1.0, z=8, show=False), at(1, 0.26), d=0.14, frm=1.8, dy=-20); sfx('pop.mp3', at(1, 0.26), 0.6, 0.7)
slap(piece('l_wg', 1, 560, 680, -1, 1.0, z=8, show=False), at(1, 0.5), dy=-20); sfx('key-press.mp3', at(1, 0.5), 0.6, 0.5)
bl = piece('ball', 1, 790, 900, -8, 0.55, z=6, show=False); slap(bl, at(1, 0.68), d=0.2, frm=1.7, dr=-40)
js.append(f'tl.to("#{bl[0]}",{{rotation:60,duration:{s[2] - at(1, 0.72):.2f},ease:"steps(12)"}},{at(1, 0.72):.3f});')
tm = piece('l_team', 1, 560, 1130, -3, 1.0, z=9, show=False); slap(tm, at(1, 0.72), d=0.14, frm=1.9, dr=8, dy=0)
sfx('impact-bass-1.mp3', at(1, 0.72), 0.45, 2.1); shake(at(1, 0.74))
slap(piece('l_first', 1, 560, 1240, 1, 1.0, z=9, show=False), at(1, 0.88), dy=-10)
slap(piece('l_srcA', 1, 540, SRC_Y, -1, z=6, show=False), at(1, 0.4), dy=-20)
zoom(at(1, 0.7), 1.07, '60% 55%', 0.4); zoom(s[2] - 0.5, 1.0, '50% 50%', 0.3); drift(s[1], s[2])

# S2 the reported reason: gang fights ("scuttling") -> football instead
cam(2, s[2] - 0.15); sfx('whoosh.mp3', s[2] - 0.2, 0.35, 0.57)
slap(piece('l_reported', 2, 540, 290, -2, 1.0, z=8, show=False), s[2] + 0.05, d=0.14, frm=1.7, dy=-20); sfx('pop.mp3', s[2] + 0.05, 0.6, 0.7)
gf = piece('l_gang', 2, 540, 600, -4, 1.0, z=9, show=False); slap(gf, at(2, 0.7), d=0.14, frm=2.2, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(2, 0.7), 0.55, 2.5); shake(at(2, 0.72)); boil(gf, at(2, 0.7) + 0.3, s[3], amp=0.9)
slap(piece('l_scut', 2, 540, 800, 2, 1.0, z=9, show=False), at(2, 0.82), dy=-10); sfx('key-press.mp3', at(2, 0.82), 0.6, 0.5)
slap(piece('l_500', 2, 540, 890, -1, 1.0, z=9, show=False), at(2, 0.92), dy=-10)
b2 = piece('ball', 2, 260, 1090, -8, 0.45, z=6, show=False); slap(b2, at(2, 0.3), d=0.2, frm=1.7, dr=-40)
js.append(f'tl.to("#{b2[0]}",{{rotation:40,duration:{s[3] - at(2, 0.35):.2f},ease:"steps(10)"}},{at(2, 0.35):.3f});')
slap(piece('l_instead', 2, 640, 1110, 3, 0.9, z=8, show=False), at(2, 0.34), d=0.14, frm=1.8, dy=-20); sfx('pop.mp3', at(2, 0.34), 0.5, 0.7)
slap(piece('l_srcB', 2, 540, SRC_Y, 1, z=6, show=False), at(2, 0.3), dy=-20)
zoom(at(2, 0.7), 1.07, '50% 32%', 0.4); zoom(s[3] - 0.5, 1.0, '50% 50%', 0.3); drift(s[2], s[3])

# S3 who: Anna Connell often gets the credit / the club's historian says there's no evidence
cam(3, s[3] - 0.15); sfx('whoosh-cinematic.mp3', s[3] - 0.2, 0.4, 1.0)
fo = piece('l_founder', 3, 540, 290, 3, 1.0, z=8, show=False); slap(fo, s[3] + 0.05, d=0.14, frm=1.8, dr=-8, dy=0); sfx('pop.mp3', s[3] + 0.05, 0.6, 0.7)
an = piece('anna', 3, 540, 590, -3, 1.0, z=7, show=False); slap(an, at(3, 0.3), d=0.16, frm=1.6, dr=-6, dy=-30)
sfx('impact-bass-1.mp3', at(3, 0.3), 0.45, 2.1); boil(an, at(3, 0.3) + 0.3, s[4], amp=0.6)
c3 = piece('church', 3, 270, 1160, -6, 0.4, z=5, show=False); slap(c3, at(3, 0.6), d=0.16, frm=1.5, dr=-10)
slap(piece('c_city_s', 3, 810, 1170, 7, 0.75, z=6, show=False), at(3, 0.75), d=0.14, frm=1.8, dr=10, dy=0); sfx('pop.mp3', at(3, 0.75), 0.5, 0.7)
slap(piece('l_hist', 3, 540, 1008, 1, 1.0, z=9, show=False), s[4] + 0.05, dy=-20); sfx('key-press.mp3', s[4] + 0.05, 0.6, 0.5)
ne = piece('stamp_noev', 3, 540, 850, -9, 1.0, z=10, show=False); slap(ne, at(4, 0.62), d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(4, 0.62), 0.55, 2.5); shake(at(4, 0.64))
slap(piece('l_srcC', 3, 540, SRC_Y, -1, z=6, show=False), at(3, 0.4), dy=-20)
zoom(at(3, 0.3), 1.05, '50% 35%', 0.4); zoom(s[4] - 0.3, 1.0, '50% 50%', 0.3)
zoom(at(4, 0.62), 1.08, '50% 45%', 0.35); zoom(s[5] - 0.5, 1.0, '50% 50%', 0.3); drift(s[3], s[5])

# S4 names: 1887 Ardwick -> 1894 Manchester City
cam(4, s[5] - 0.15); sfx('whoosh.mp3', s[5] - 0.2, 0.35, 0.57)
n87 = piece('n1887', 4, 300, 290, -4, 1.0, z=7, show=False); slap(n87, s[5] + 0.05, d=0.16, frm=1.9, dr=8, dy=0)
sfx('impact-bass-1.mp3', s[5] + 0.05, 0.4, 2.1)
ar = piece('l_ardwick', 4, 600, 500, 2, 1.0, z=8, show=False); slap(ar, at(5, 0.3), d=0.14, frm=1.9, dr=-8, dy=0); sfx('pop.mp3', at(5, 0.3), 0.6, 0.7)
slap(piece('l_arrow', 4, 540, 660, 0, 0.9, z=6, show=False), at(5, 0.46), dy=-30)
t94 = at(5, 0.52)
n94 = piece('n1894', 4, 300, 810, 4, 1.0, z=7, show=False); slap(n94, t94, d=0.16, frm=1.9, dr=-8, dy=0)
sfx('impact-bass-1.mp3', t94, 0.4, 2.1)
tc = at(5, 0.76)
word('w_manchester', 4, 600, 940, tc, stag=0.025, maxw=900, z=9, t_end=s[6])
word('w_city', 4, 700, 1130, tc + 0.3, stag=0.03, maxw=520, z=9, t_end=s[6])
sfx('impact-bass-2.mp3', tc, 0.55, 2.5); shake(tc + 0.3)
slap(piece('c_city_s', 4, 270, 1180, -6, 1.0, z=8, show=False), tc + 0.35, d=0.14, frm=1.8, dr=-10, dy=0); sfx('pop.mp3', tc + 0.35, 0.5, 0.7)
slap(piece('l_srcD', 4, 540, SRC_Y + 15, 1, z=6, show=False), at(5, 0.3), dy=-20)
zoom(at(5, 0.3), 1.06, '50% 25%', 0.4); zoom(t94 - 0.1, 1.0, '50% 50%', 0.25)
zoom(tc, 1.07, '50% 55%', 0.5); zoom(s[6] - 0.5, 1.0, '50% 50%', 0.3); drift(s[5], s[6])

# S5 question; ends here so the Reel loops back to the crest/church hook
cam(5, s[6] - 0.15); sfx('whoosh.mp3', s[6] - 0.2, 0.35, 0.57)
qq = piece('q', 5, 540, 470, -3, 1.0, z=8, show=False); slap(qq, s[6] + 0.05, d=0.16, frm=1.7, dr=8, dy=0); boil(qq, s[6] + 0.4, TOTAL, amp=0.7)
sfx('impact-bass-1.mp3', s[6] + 0.05, 0.35, 2.1)
slap(piece('c_city_s', 5, 250, 860, -8, 0.95, z=7, show=False), at(6, 0.3), d=0.12, frm=1.6, dy=0); sfx('pop.mp3', at(6, 0.3), 0.6, 0.7)
slap(piece('church', 5, 820, 850, 6, 0.48, z=7, show=False), at(6, 0.4), d=0.12, frm=1.6, dy=0)
word('w_offside', 5, 540, 1080, s[6] + 1.0, stag=0.03, maxw=520, t_end=TOTAL)
word('w_stories', 5, 540, 1210, s[6] + 1.2, stag=0.03, maxw=520, t_end=TOTAL)
zoom(s[6] + 0.2, 1.05, '50% 35%', TOTAL - s[6] - 0.25); drift(s[6], TOTAL)

# captions: one line each (<= ~24 characters at 64 px), word-by-word, timed to the VO
C = [(0, 0.0, 'Why were Man City'), (0, 0.42, 'started by a church?'),
     (1, 0.0, "1880. St Mark's Church,"), (1, 0.45, 'West Gorton,'), (1, 0.66, 'forms a football team.'),
     (2, 0.0, 'The reported reason:'), (2, 0.36, 'to pull young men away'), (2, 0.72, 'from gang fights.'),
     (3, 0.0, "The rector's daughter,"), (3, 0.36, 'Anna Connell,'), (3, 0.62, 'often gets the credit.'),
     (4, 0.0, "The club's historian"), (4, 0.46, "says there's"), (4, 0.68, 'no evidence.'),
     (5, 0.0, '1887: they become'), (5, 0.3, 'Ardwick.'), (5, 0.5, '1894:'), (5, 0.74, 'Manchester City.'),
     (6, 0.0, 'Did you know?'), (6, 0.5, 'Yes or no.')]
for k, (i, f, t) in enumerate(C):
    t0 = at(i, f)
    t1 = at(*C[k + 1][:2]) - (0.05 if C[k + 1][1] == 0 else 0) if k + 1 < len(C) else TOTAL
    cap(t, t0, t1)
exec(tail)
print('END', END)
