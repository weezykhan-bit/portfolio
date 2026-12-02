"""M-01 match-day Reel v2 (collage style). Hook rebuilt 2 Dec: the claim lands in the first second.
Reuses the kit (piece/slap/word/cam/...) and writer from cs01/build.py; cue times come from vo/script.json."""
import json
S = json.load(open('vo/script.json'))
s = [d['start'] for d in S]
e = [d['start'] + d['dur'] for d in S]
END = round(e[-1] + 0.6, 2)

src = open('../cs01/build.py').read().replace('TOTAL = 23.22', f'TOTAL = {END}')
head, rest = src.split('# ================================================================= dressing')
tail = rest.split('# ================================================================= write')[1]
exec(head)


def shake(t):
    js.append(f'tl.fromTo("#cam",{{x:0}},{{x:10,duration:0.035,yoyo:true,repeat:5,ease:"none",immediateRender:false}},{t:.3f});')


def at(i, frac):
    """approximate time of a word: `frac` of the way through line i"""
    return s[i] + S[i]['dur'] * frac


piece('news2', 1, 700, 800, 3.5, z=1)
piece('news1', 2, 540, 1120, -2, z=1)
piece('news2', 3, 380, 800, -3.5, z=1)
piece('news1', 4, 540, 1180, 178, z=1)

# S0 HOOK  "Chelsea only exist because Fulham said no."  Frame 0: big pitch + NO. already slamming.
p0 = piece('pitch', 0, 540, 900, -3, 1.18, z=2, show=False)
slap(p0, 0.0, d=0.16, frm=1.08, dr=-4, dy=-20)
js.append(f'tl.to("#{p0[0]}",{{rotation:2,duration:{e[0]:.2f},ease:"none"}},0.16);')
no = piece('n_nobig', 0, 540, 930, -9, 1.0, z=7, show=False)
slap(no, 0.0, d=0.2, frm=2.4, dr=10, dy=0)
boil(no, 0.25, s[1], amp=0.9)
shake(0.2)
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5)
js.append(f'tl.to("#cam",{{scale:1.07,transformOrigin:"50% 16%",duration:{s[1]-0.5:.2f},ease:"power1.inOut"}},0.35);')
word('w_chelsea2', 0, 540, 300, 0.12, stag=0.03, z=8, t_end=s[1])
cc0 = piece('crest_cfc', 0, 880, 560, 8, 0.6, z=9, show=False)
slap(cc0, 0.4, d=0.16, frm=1.8, dr=-12, dy=0)
fl = piece('l_fulham', 0, 540, 1225, 4, 1.15, z=8, show=False)
slap(fl, at(0, 0.62), d=0.16, frm=1.7, dy=0)
sfx('pop.mp3', at(0, 0.62), 0.6, 0.7)
drift(0.2, s[1])
cap('Chelsea only exist because', s[0], at(0, 0.62)); cap('Fulham said no.', at(0, 0.62), s[1] - 0.05)

# S1 1905: the offer, turned down, Chelsea founded
cam(1, s[1] - 0.15); sfx('whoosh-cinematic.mp3', s[1] - 0.2, 0.4, 1.0)
n05 = piece('n1905', 1, 780, 330, 4, 0.9, z=7, show=False)
slap(n05, s[1] + 0.05, d=0.16, frm=1.9, dr=8, dy=0); boil(n05, s[1] + 0.4, s[4], amp=0.6)
p1 = piece('pitch', 1, 420, 830, -3, 0.72, z=3, show=False)
slap(p1, s[1] + 0.2, d=0.2, frm=1.5)
slap(piece('l_bridge', 1, 440, 545, 2, 0.9, z=6, show=False), at(1, 0.6), dy=-30)
slap(piece('l_fulham', 1, 800, 1290, -4, 0.85, z=9, show=False), at(1, 0.3), dy=-30)
of = piece('offer', 1, 420, 830, -5, 0.9, z=5, show=False)
slap(of, at(1, 0.55), dy=-30)
js.append(f'tl.to("#{of[0]}",{{x:340,y:270,rotation:6,duration:0.55,ease:"steps(7)"}},{at(1, 0.8):.3f});')
sfx('whoosh.mp3', at(1, 0.8), 0.35, 0.57)
js.append(f'tl.to("#cam",{{scale:1.15,transformOrigin:"72% 60%",duration:0.45,ease:"power2.inOut"}},{at(1, 0.8):.3f});')
n1 = piece('n_no', 1, 770, 1100, -10, 0.9, z=8, show=False)
slap(n1, s[2] + 0.1, d=0.12, frm=2.2, dr=6, dy=0); boil(n1, s[2] + 0.4, s[4], amp=0.8)
sfx('impact-bass-1.mp3', s[2] + 0.1, 0.45, 2.1); shake(s[2] + 0.22)
js.append(f'tl.to("#cam",{{scale:1,duration:0.35,ease:"power2.inOut"}},{s[3] - 0.1:.3f});')
word('w_chelsea', 1, 540, 760, at(3, 0.78), stag=0.03, z=10, t_end=s[4])
sfx('impact-bass-2.mp3', at(3, 0.78), 0.45, 2.5); shake(at(3, 0.78) + 0.3)
slap(piece('l_f1905', 1, 540, 990, -2, z=10, show=False), at(3, 0.85), dy=-20)
slap(piece('crest_cfc', 1, 210, 330, -6, 0.6, z=10, show=False), at(3, 0.82), d=0.16, frm=1.8, dr=10, dy=0)
slap(piece('l_srcB', 1, 540, 1350, 1, z=6, show=False), at(3, 0.9), dy=-20)
drift(s[1], s[4])
cap('1905. Fulham are offered', s[1], at(1, 0.55)); cap('Stamford Bridge.', at(1, 0.55), s[2] - 0.05)
cap('They turn it down.', s[2], s[3] - 0.05); cap('So the owner starts his own club.', s[3], at(3, 0.78))

# S2 "Liverpool? Same story."
cam(2, s[4] - 0.18); sfx('whoosh.mp3', s[4] - 0.2, 0.35, 0.57)
d2 = piece('disc_red', 2, 540, 760, 0, 0.7, z=2, show=False)
slap(d2, s[4] - 0.02, d=0.16, frm=0.5, dr=20, dy=0)
word('w_liverpool2', 2, 540, 700, s[4] + 0.02, stag=0.03, z=8, t_end=s[5])
slap(piece('crest_lfc', 2, 540, 1230, 4, 0.66, z=8, show=False), s[4] + 0.35, d=0.16, frm=1.8, dr=-10, dy=0)
sm = piece('l_same', 2, 540, 960, -4, 1.0, z=8, show=False)
slap(sm, at(4, 0.6), d=0.14, frm=1.9, dr=8, dy=0)
sfx('impact-bass-1.mp3', s[4], 0.4, 2.1); sfx('pop.mp3', at(4, 0.6), 0.6, 0.7)
drift(s[4], s[5])

# S3 1892: Everton walk out of Anfield; a ground, no team; Liverpool founded
cam(3, s[5] - 0.15); sfx('whoosh-cinematic.mp3', s[5] - 0.2, 0.4, 1.0)
n92 = piece('n1892', 3, 300, 330, -4, 0.9, z=7, show=False)
slap(n92, s[5] + 0.05, d=0.16, frm=1.9, dr=8, dy=0); boil(n92, s[5] + 0.4, s[7], amp=0.6)
p3 = piece('pitch', 3, 640, 830, 3, 0.72, z=3, show=False)
slap(p3, s[5] + 0.25, d=0.2, frm=1.5)
ev = piece('l_everton', 3, 640, 830, 4, 1.0, z=6, show=False)
slap(ev, at(5, 0.3), dy=-30)
js.append(f'tl.to("#{ev[0]}",{{x:-1000,y:120,rotation:-24,duration:0.6,ease:"steps(8)"}},{at(5, 0.5):.3f});')
sfx('whoosh.mp3', at(5, 0.5), 0.35, 0.57)
slap(piece('l_anfield', 3, 640, 545, -2, z=6, show=False), at(5, 0.6), dy=-30)
slap(piece('rent', 3, 300, 1150, -7, 0.95, z=6, show=False), at(5, 0.85), dy=-50); sfx('key-press.mp3', at(5, 0.85), 0.6, 0.43)
js.append(f'tl.to("#cam",{{scale:1.15,transformOrigin:"28% 58%",duration:0.45,ease:"power2.inOut"}},{at(5, 0.82):.3f});')
js.append(f'tl.to("#cam",{{scale:1,duration:0.35,ease:"power2.inOut"}},{s[6] - 0.1:.3f});')
nt = piece('l_noteam', 3, 640, 830, -3, z=7, show=False)
slap(nt, at(6, 0.2), dy=-30); sfx('pop.mp3', at(6, 0.2), 0.6, 0.7)
js.append(f'tl.set("#{nt[0]}",{{opacity:0}},{at(6, 0.78):.3f});')
word('w_liverpool', 3, 540, 760, at(6, 0.8), stag=0.03, z=10, t_end=s[7])
sfx('impact-bass-2.mp3', at(6, 0.8), 0.45, 2.5); shake(at(6, 0.8) + 0.3)
slap(piece('l_f1892', 3, 540, 990, 2, z=10, show=False), at(6, 0.88), dy=-20)
slap(piece('crest_lfc', 3, 860, 330, 6, 0.6, z=10, show=False), at(6, 0.84), d=0.16, frm=1.8, dr=-10, dy=0)
slap(piece('l_srcA', 3, 540, 1350, -1, z=6, show=False), at(6, 0.92), dy=-20)
drift(s[5], s[7])
cap('1892. Everton walk out', s[5], at(5, 0.55)); cap('of Anfield over the rent.', at(5, 0.55), s[6] - 0.05)
cap('The owner has a ground and no team.', s[6], at(6, 0.62)); cap('So he starts Liverpool.', at(6, 0.62), s[7] - 0.05)

# S4 "On Saturday, they meet."
cam(4, s[7] - 0.15); sfx('whoosh.mp3', s[7] - 0.2, 0.35, 0.57)
slap(piece('l_sat', 4, 540, 290, -3, z=6, show=False), s[7] + 0.05, d=0.16, frm=1.7, dy=0)
word('w_chelsea2', 4, 540, 520, s[7] + 0.25, stag=0.03, t_end=s[8])
slap(piece('l_v', 4, 540, 720, 5, 0.8, z=6, show=False), s[7] + 0.55, dy=0)
slap(piece('crest_cfc', 4, 215, 720, -6, 0.5, z=7, show=False), s[7] + 0.4, d=0.14, frm=1.8, dy=0)
slap(piece('crest_lfc', 4, 865, 720, 6, 0.5, z=7, show=False), s[7] + 0.85, d=0.14, frm=1.8, dy=0)
word('w_liverpool2', 4, 540, 910, s[7] + 0.7, stag=0.03, t_end=s[8])
sfx('impact-bass-1.mp3', s[7] + 0.25, 0.35, 2.1)
b4 = piece('ball', 4, 540, 1150, 0, 0.36, z=5, show=False)
js.append(f'tl.set("#{b4[0]}",{{opacity:1}},{s[7] + 0.9:.3f});')
js.append(f'tl.fromTo("#{b4[0]}",{{x:-700,rotation:-300}},{{x:0,rotation:0,duration:0.8,ease:"steps(10)",immediateRender:false}},{s[7] + 0.9:.3f});')
js.append(f'tl.to("#cam",{{scale:1.05,transformOrigin:"50% 45%",duration:{s[8] - s[7]:.2f},ease:"none"}},{s[7]:.3f});')
drift(s[7], s[8])
cap('On Saturday, they meet.', s[7], s[8] - 0.05)

# S5 the question (comment prompt) + sign-off
cam(5, s[8] - 0.15); sfx('whoosh.mp3', s[8] - 0.2, 0.35, 0.57)
q = piece('q2', 5, 540, 520, -3, 1.0, z=8, show=False)
slap(q, s[8] + 0.05, d=0.16, frm=1.7, dr=8, dy=0); boil(q, s[8] + 0.4, TOTAL, amp=0.7)
sfx('impact-bass-1.mp3', s[8] + 0.05, 0.35, 2.1)
slap(piece('stadium_sb', 5, 540, 905, -2, 0.85, z=6, show=False), s[8] + 0.45, d=0.18, frm=1.3, dy=40)
sfx('whoosh.mp3', s[8] + 0.45, 0.3, 0.57)
word('w_offside', 5, 540, 1170, s[8] + 1.2, stag=0.03, maxw=600, t_end=TOTAL)
word('w_stories', 5, 540, 1300, s[8] + 1.4, stag=0.03, maxw=600, t_end=TOTAL)
drift(s[8], TOTAL)

exec(tail)
