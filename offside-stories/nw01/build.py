"""NW-01 Liverpool stake Reel (news, collage style). Kit from cs01/build.py (via s02); cue times from vo/script.json."""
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
src = open('../cs01/build.py').read().replace('TOTAL = 23.22', f'TOTAL = {END}').replace('{6 * W + 80}', '{7 * W + 80}')
head, rest = src.split('# ================================================================= dressing')
tail = rest.split('# ================================================================= write')[1]
exec(head)
def shake(t):
    js.append(f'tl.fromTo("#cam",{{x:0}},{{x:10,duration:0.035,yoyo:true,repeat:5,ease:"none",immediateRender:false}},{t:.3f});')
def at(i, f): return s[i] + S[i]['dur'] * f
def zoom(t, sc, org, d): js.append(f'tl.to("#cam",{{scale:{sc},transformOrigin:"{org}",duration:{d:.2f},ease:"power1.inOut"}},{t:.3f});')
def move(p, t, d, **kw):
    js.append(f'tl.to("#{p[0]}",{{{",".join(f"{k}:{v}" for k, v in kw.items())},duration:{d},ease:"steps(5)"}},{t:.3f});')
SRC_Y = 1585  # source lines stay above the bottom-15% IG UI band (y > 1632)

piece('news2', 0, 880, 1240, 4, z=1); piece('news1', 1, 540, 1250, -2, z=1)
piece('news2', 2, 240, 760, -3.5, z=1); piece('news1', 3, 560, 1240, 177, z=1); piece('news2', 4, 820, 820, 3, z=1)
piece('news1', 5, 540, 1280, 2, z=1); piece('news2', 6, 260, 900, -3, z=1)

# S0 hook (lines 0-1): £300m -> £2bn contrast already on screen at frame 0
n300 = piece('n_300m', 0, 540, 470, -3, 0.95, z=6, show=False); slap(n300, 0.0, d=0.16, frm=1.12, dr=-4, dy=-30)
ar = piece('arrow', 0, 540, 705, 90, 0.62, z=5, show=False); slap(ar, 0.0, d=0.16, frm=1.15, dr=-10, dy=-20)
b2 = piece('n_2bn', 0, 540, 975, 4, 0.95, z=7, show=False); slap(b2, 0.0, d=0.16, frm=1.12, dr=6, dy=-20)
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake(0.15)
js.append(f'tl.fromTo("#{n300[0]}",{{y:0}},{{y:-22,duration:{s[1]:.2f},ease:"none",immediateRender:false}},0.16);')
n10 = piece('n2010', 0, 270, 215, -6, 0.62, z=8, show=False); slap(n10, 0.25, d=0.14, frm=1.7, dr=8, dy=0); sfx('pop.mp3', 0.25, 0.5, 0.7)
slap(piece('t_fsg', 0, 810, 235, 6, 0.68, z=7, show=False), 0.7, dy=-30); sfx('key-press.mp3', 0.7, 0.6, 0.5)
cr = piece('c_lfc', 0, 900, 700, 8, 0.72, z=9, show=False); slap(cr, 0.45, d=0.14, frm=1.8, dr=10, dy=0)
slap(piece('l_whole', 0, 250, 640, -3, 0.9, z=8, show=False), at(0, 0.75), dy=-20)
boil(b2, 0.4, s[1], amp=0.6)
# line 1: pie lands, £2bn slides right, re-hit on "two billion"
pie62 = piece('pie62', 0, 250, 1000, 0, 0.56, z=8, show=False); slap(pie62, s[1] + 0.05, d=0.14, frm=1.5, dr=-20, dy=0)
pie38 = piece('pie38', 0, 250, 1000, 0, 0.56, z=9, show=False); slap(pie38, at(1, 0.22), d=0.16, frm=1.7, dr=25, dy=0)
sfx('whoosh.mp3', s[1], 0.35, 0.57); sfx('impact-bass-1.mp3', at(1, 0.22), 0.45, 2.1)
js.append(f'tl.to("#{pie38[0]}",{{x:18,y:-12,duration:0.3,ease:"steps(4)"}},{at(1, 0.4):.3f});')
move(b2, s[1] + 0.05, 0.25, x=200, scale=0.78)
slap(piece('stamp_sold', 0, 300, 790, -12, 0.62, z=11, show=False), at(1, 0.45), d=0.12, frm=2.2, dr=8, dy=0); sfx('pop.mp3', at(1, 0.45), 0.6, 0.7)
slap(piece('l_rep', 0, 760, 1195, 2, 1.0, z=10, show=False), 0.3, dy=-10)
js.append(f'tl.fromTo("#{b2[0]}",{{scale:0.92}},{{scale:0.78,duration:0.14,ease:"steps(3)",immediateRender:false}},{at(1, 0.78):.3f});')
sfx('impact-bass-2.mp3', at(1, 0.78), 0.45, 2.5); shake(at(1, 0.8))
slap(piece('l_now38', 0, 540, 1300, -2, 0.95, z=10, show=False), at(1, 0.3), d=0.14, frm=1.6, dy=-20)
slap(piece('l_srcA', 0, 540, SRC_Y, 1, z=6, show=False), at(0, 0.6), dy=-20)
zoom(0.3, 1.05, '50% 40%', min(2.6, s[1] - 0.35)); zoom(s[1], 1.0, '50% 50%', 0.35); zoom(at(1, 0.78), 1.07, '60% 55%', 0.4); zoom(s[2] - 0.47, 1.0, '50% 50%', 0.3)
drift(0.2, s[2])
cap('In 2010, Liverpool', s[0], at(0, 0.5)); cap('cost £300m.', at(0, 0.5), s[1] - 0.03)
cap('Now 38% sold', s[1], at(1, 0.45)); cap('for a reported £2bn.', at(1, 0.45), s[2] - 0.05)

# S1 the buyer: 1892 Holdings
cam(1, s[2] - 0.15); sfx('whoosh-cinematic.mp3', s[2] - 0.2, 0.4, 1.0)
slap(piece('l_buyer', 1, 540, 215, -3, 0.9, z=7, show=False), s[2] + 0.05, d=0.14, frm=1.7, dy=-20); sfx('pop.mp3', s[2] + 0.05, 0.5, 0.7)
y92 = piece('n1892', 1, 540, 500, -4, 0.95, z=8, show=False); slap(y92, at(2, 0.14), d=0.16, frm=2.0, dr=8, dy=0); boil(y92, at(2, 0.14) + 0.3, s[3], amp=0.6)
sfx('impact-bass-1.mp3', at(2, 0.14), 0.45, 2.1); shake(at(2, 0.16))
word('w_holdings', 1, 540, 800, at(2, 0.3), stag=0.03, maxw=900, z=8, t_end=s[3])
sfx('typing.mp3', at(2, 0.3), 0.3, 0.6)
slap(piece('l_founded', 1, 540, 1010, 2, 1.0, z=9, show=False), at(2, 0.62), dy=-20); sfx('key-press.mp3', at(2, 0.62), 0.6, 0.5)
slap(piece('c_lfc', 1, 540, 1240, -5, 0.62, z=9, show=False), at(2, 0.72), d=0.14, frm=1.8, dr=-10, dy=0); sfx('pop.mp3', at(2, 0.72), 0.5, 0.7)
slap(piece('l_srcB', 1, 540, SRC_Y, -1, z=6, show=False), at(2, 0.5), dy=-20)
drift(s[2], s[3])
cap('Buyer: 1892 Holdings,', s[2], at(2, 0.42)); cap("named after Liverpool's", at(2, 0.42), at(2, 0.78)); cap('founding year.', at(2, 0.78), s[3] - 0.05)

# S2 who: name cards + money (typography only, no faces)
cam(2, s[3] - 0.15); sfx('whoosh.mp3', s[3] - 0.2, 0.35, 0.57)
slap(piece('card_bhatia', 2, 540, 320, -2, 1.0, z=7, show=False), s[3] + 0.08, d=0.16, frm=1.6, dr=8, dy=-30); sfx('impact-bass-1.mp3', s[3] + 0.08, 0.35, 2.1)
for k, (x, y, r) in enumerate([(250, 800, -8), (310, 870, 5), (270, 945, -2)]):
    slap(piece(f'cash{k}', 2, x, y, r, 0.78, z=5 + k, show=False), at(3, 0.38) + k * 0.08, d=0.12, frm=1.5, dr=12, dy=-40)
sfx('pop.mp3', at(3, 0.38), 0.5, 0.7)
slap(piece('card_bezos', 2, 730, 680, 4, 0.92, z=9, show=False), at(3, 0.45), d=0.14, frm=1.7, dr=-8, dy=0); sfx('impact-bass-1.mp3', at(3, 0.45), 0.35, 2.1)
slap(piece('card_saverin', 2, 560, 1110, -3, 0.95, z=10, show=False), at(3, 0.72), d=0.14, frm=1.7, dr=8, dy=0); sfx('impact-bass-1.mp3', at(3, 0.72), 0.35, 2.1); shake(at(3, 0.74))
slap(piece('l_srcB', 2, 540, SRC_Y, 1, z=6, show=False), at(3, 0.3), dy=-20)
drift(s[3], s[4])
cap('Led by Amit Bhatia,', s[3], at(3, 0.33)); cap('backed by Jeff Bezos', at(3, 0.33), at(3, 0.68)); cap('and Eduardo Saverin.', at(3, 0.68), s[4] - 0.05)

# S3 approved
cam(3, s[4] - 0.15); sfx('whoosh-cinematic.mp3', s[4] - 0.2, 0.4, 1.0)
slap(piece('l_date', 3, 540, 230, -2, 1.0, z=7, show=False), s[4] + 0.05, dy=-20); sfx('key-press.mp3', s[4] + 0.05, 0.6, 0.5)
slap(piece('l_ifr', 3, 540, 480, -2, 1.0, z=8, show=False), at(4, 0.12), d=0.14, frm=1.6, dy=-20); sfx('pop.mp3', at(4, 0.12), 0.5, 0.7)
slap(piece('l_pl', 3, 520, 680, 2, 1.0, z=8, show=False), at(4, 0.38), d=0.14, frm=1.6, dy=-20); sfx('pop.mp3', at(4, 0.38), 0.5, 0.7)
slap(piece('l_wsl', 3, 560, 870, -1, 1.0, z=8, show=False), at(4, 0.55), d=0.14, frm=1.6, dy=-20); sfx('pop.mp3', at(4, 0.55), 0.5, 0.7)
ok = piece('stamp_ok', 3, 540, 1150, -10, 1.15, z=11, show=False); slap(ok, at(4, 0.72), d=0.12, frm=2.2, dr=8, dy=0)
sfx('impact-bass-2.mp3', at(4, 0.72), 0.5, 2.5); shake(at(4, 0.74)); boil(ok, at(4, 0.72) + 0.3, s[5], amp=0.6)
slap(piece('l_srcC', 3, 540, SRC_Y, -1, z=6, show=False), at(4, 0.3), dy=-20)
drift(s[4], s[5])
cap('The regulator and', s[4], at(4, 0.28)); cap('the Premier League', at(4, 0.28), at(4, 0.62)); cap('approved it yesterday.', at(4, 0.62), s[5] - 0.05)

# S4 the option on the other 62%
cam(4, s[5] - 0.15); sfx('whoosh.mp3', s[5] - 0.2, 0.35, 0.57)
p62 = piece('pie62', 4, 540, 560, 0, 0.8, z=6, show=False); slap(p62, s[5] + 0.05, d=0.14, frm=1.5, dr=-20, dy=0)
p38 = piece('pie38', 4, 540, 560, 0, 0.8, z=7, show=False); slap(p38, s[5] + 0.1, d=0.14, frm=1.5, dr=20, dy=0)
sfx('impact-bass-1.mp3', s[5] + 0.05, 0.35, 2.1)
slap(piece('l_to1892', 4, 540, 190, -2, 1.0, z=9, show=False), s[5] + 0.2, dy=-20)
py = piece('pie62y', 4, 540, 560, 0, 0.8, z=8, show=False); slap(py, at(5, 0.62), d=0.16, frm=1.25, dr=-6, dy=0)
js.append(f'tl.to("#{py[0]}",{{x:-26,y:12,duration:0.3,ease:"steps(4)"}},{at(5, 0.62) + 0.2:.3f});')
sfx('impact-bass-2.mp3', at(5, 0.62), 0.5, 2.5); shake(at(5, 0.64))
slap(piece('l_option', 4, 540, 990, -2, 0.95, z=9, show=False), at(5, 0.45), d=0.14, frm=1.6, dy=-20); sfx('pop.mp3', at(5, 0.45), 0.5, 0.7)
slap(piece('l_12m', 4, 540, 1110, 2, 1.0, z=9, show=False), at(5, 0.75), dy=-20); sfx('key-press.mp3', at(5, 0.75), 0.6, 0.5)
slap(piece('l_srcD', 4, 540, SRC_Y, 1, z=6, show=False), at(5, 0.3), dy=-20)
zoom(at(5, 0.6), 1.06, '50% 30%', 0.5); zoom(s[6] - 0.5, 1.0, '50% 50%', 0.3)
drift(s[5], s[6])
cap('They reportedly have', s[5], at(5, 0.36)); cap('an option on the', at(5, 0.36), at(5, 0.66)); cap('other 62%,', at(5, 0.66), s[6] - 0.03)

# S5 valuation: £300m (2010) -> £5.3bn
cam(5, s[6] - 0.15); sfx('whoosh-cinematic.mp3', s[6] - 0.2, 0.4, 1.0)
slap(piece('l_v2010', 5, 250, 330, -6, 1.0, z=8, show=False), s[6] + 0.05, dy=-20)
s3 = piece('n_300s', 5, 540, 330, -4, 1.0, z=7, show=False); slap(s3, s[6] + 0.05, d=0.14, frm=1.6, dr=8, dy=0); sfx('pop.mp3', s[6] + 0.05, 0.5, 0.7)
slap(piece('arrow', 5, 540, 520, 90, 0.55, z=6, show=False), s[6] + 0.3, d=0.14, frm=1.3, dr=-10, dy=0); sfx('whoosh.mp3', s[6] + 0.3, 0.3, 0.57)
v = piece('n_53bn', 5, 540, 790, 3, 1.05, z=9, show=False); slap(v, at(6, 0.5), d=0.16, frm=2.2, dr=-8, dy=0); boil(v, at(6, 0.5) + 0.3, s[7], amp=0.8)
sfx('impact-bass-2.mp3', at(6, 0.5), 0.55, 2.5); shake(at(6, 0.52))
slap(piece('l_vnow', 5, 540, 1030, -2, 1.0, z=9, show=False), at(6, 0.68), dy=-20)
for k, (x, y, r) in enumerate([(230, 1210, 8), (850, 1180, -6), (540, 1260, 3)]):
    slap(piece(f'cash{k}', 5, x, y, r, 0.72, z=5 + k, show=False), at(6, 0.6) + k * 0.07, d=0.12, frm=1.5, dr=12, dy=-40)
slap(piece('l_srcD', 5, 540, SRC_Y, -1, z=6, show=False), at(6, 0.3), dy=-20)
zoom(at(6, 0.5), 1.08, '50% 42%', 0.4); zoom(s[7] - 0.6, 1.0, '50% 50%', 0.35)
drift(s[6], s[7])
cap('valuing the club', s[6], at(6, 0.4)); cap('at about £5.3bn.', at(6, 0.4), s[7] - 0.05)

# S6 question; ends here so the Reel loops back to the £300m -> £2bn hook
cam(6, s[7] - 0.15); sfx('whoosh.mp3', s[7] - 0.2, 0.35, 0.57)
slap(piece('l_fsg', 6, 540, 250, -2, 1.0, z=7, show=False), s[7] + 0.05, dy=-20)
q = piece('q', 6, 540, 520, -3, 1.0, z=8, show=False); slap(q, s[7] + 0.05, d=0.16, frm=1.7, dr=8, dy=0); boil(q, s[7] + 0.4, TOTAL, amp=0.7)
sfx('impact-bass-1.mp3', s[7] + 0.05, 0.35, 2.1)
yn = piece('l_yesno', 6, 540, 870, 4, 1.0, z=9, show=False); slap(yn, at(7, 0.6), d=0.14, frm=2.0, dy=0); sfx('pop.mp3', at(7, 0.6), 0.6, 0.7)
word('w_offside', 6, 540, 1100, s[7] + 1.0, stag=0.03, maxw=600, t_end=TOTAL)
word('w_stories', 6, 540, 1240, s[7] + 1.2, stag=0.03, maxw=600, t_end=TOTAL)
drift(s[7], TOTAL)
cap('FSG out within a year?', s[7], at(7, 0.62)); cap('Yes or no.', at(7, 0.62), TOTAL)
exec(tail)
print('END', END)
