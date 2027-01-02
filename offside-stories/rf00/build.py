"""RF-00 Rivalry File: Tottenham 3-4 Man City, FA Cup fourth-round replay, 4 Feb 2004 (paper-collage / kinetic-type look, from st32).
Kit (piece/slap/word/cam/cap/...) and writer from cs01/build.py; cue times from vo/script.json (gen_vo.py).
Ten stations. Facts: FACTS.md, nothing else. Type, numbers and paper shapes only: no photo, no footage, no crests,
nobody drawn. Drawn objects: a scoreboard whose City digit flips 0-1-2-3-4, a clock, cards, two plain shirts."""
import json, numpy as np, soundfile as sf
S = json.load(open('vo/script.json'))
s = [d['start'] for d in S]
e = [d['start'] + d['dur'] for d in S]
END = round(e[-1] + 0.7, 2)
sr = 24000; vo = np.zeros(int(END * sr))
for i, x in enumerate(S):
    a, _ = sf.read(f'vo/p{i:03d}.wav'); k = int(x['start'] * sr); vo[k:k + len(a)] = a
sf.write('assets/audio/vo.wav', vo, sr)
json.dump(dict(s=s, e=e, END=END), open('vo/times.json', 'w'))

src = open('../cs01/build.py').read().replace('TOTAL = 23.22', f'TOTAL = {END}').replace('{6 * W + 80}px', '{10 * W + 80}px')
head, rest = src.split('# ================================================================= dressing')
tail = rest.split('# ================================================================= write')[1]
exec(head)
VOL = {'impact-bass-1.mp3': 0.4, 'impact-bass-2.mp3': 0.45, 'pop.mp3': 0.6, 'key-press.mp3': 0.6, 'click-soft.mp3': 0.7}
DUR = {'impact-bass-1.mp3': 2.1, 'impact-bass-2.mp3': 2.5, 'pop.mp3': 0.7, 'key-press.mp3': 0.43, 'click-soft.mp3': 0.3}


def shake(t):
    js.append(f'tl.fromTo("#cam",{{x:0}},{{x:10,duration:0.035,yoyo:true,repeat:5,ease:"none",immediateRender:false}},{t:.3f});')


def at(i, f): return s[i] + S[i]['dur'] * f


def on(i, sub):
    """cue: when the spoken line i reaches the words `sub` (by character share)"""
    say = S[i]['say']; return at(i, say.index(sub) / len(say))


def zoom(t, sc, org, d): js.append(f'tl.to("#cam",{{scale:{sc},transformOrigin:"{org}",duration:{d:.2f},ease:"power1.inOut"}},{t:.3f});')


def hit(p, t, snd='impact-bass-1.mp3', frm=1.9, dr=8, dy=0, d=0.14):
    slap(p, t, d=d, frm=frm, dr=dr, dy=dy); sfx(snd, t, VOL[snd], DUR[snd])


def P(img, st, cx, cy, rot=0, sc=1.0, z=5): return piece(img, st, cx, cy, rot, sc, z=z, show=False)


def scoreboard(st, cx, cy, sc, t, city='0', rot=-2, z=6, f0=False):
    """the board, Spurs' 3 and City's digit; returns the City digit piece (for flip). f0: gentle landing, all three on screen at once"""
    b = P('sb', st, cx, cy, rot, sc, z=z); slap(b, t, d=0.16, frm=1.06 if f0 else 1.25, dr=-3 if f0 else -6, dy=-14 if f0 else -30)
    d3 = P('dg_s3', st, cx - 230 * sc, cy + 62 * sc, rot - 2, sc * 0.9, z=z + 1); slap(d3, t if f0 else t + 0.03, d=0.2 if f0 else 0.14, frm=1.3 if f0 else 1.7, dr=10, dy=0)
    dc = P(f'dg_c{city}', st, cx + 230 * sc, cy + 62 * sc, rot + 2, sc * 0.9, z=z + 1); slap(dc, t if f0 else t + 0.06, d=0.24 if f0 else 0.14, frm=1.3 if f0 else 1.7, dr=-10, dy=0)
    return dict(st=st, x=cx + 230 * sc, y=cy + 62 * sc, rot=rot + 2, sc=sc * 0.9, z=z + 1, cur=dc, n=0)


def flip(B, to, t, snd='impact-bass-1.mp3'):
    """the City digit card flips over to the next number"""
    B['n'] += 1
    new = P(f'dg_c{to}', B['st'], B['x'], B['y'], B['rot'] + (1.5 if B['n'] % 2 else -1.5), B['sc'], z=B['z'] + B['n'])
    js.append(f'tl.to("#{B["cur"][0]}",{{scaleY:0,duration:0.07,ease:"steps(2)"}},{t:.3f});')
    js.append(f'tl.set("#{new[0]}",{{opacity:1}},{t + 0.07:.3f});')
    js.append(f'tl.fromTo("#{new[0]}",{{scaleY:0,scaleX:{B["sc"] * 1.25:.3f}}},{{scaleY:{B["sc"]:.3f},scaleX:{B["sc"]:.3f},duration:0.12,ease:"steps(3)",immediateRender:false}},{t + 0.07:.3f});')
    sfx(snd, t + 0.07, VOL[snd], DUR[snd]); shake(t + 0.1); B['cur'] = new
    return new


def clock(st, cx, cy, sc, t, a0, a1, t0, t1, z=7):
    c = P('clock', st, cx, cy, 0, sc, z=z); hit(c, t, 'pop.mp3', frm=1.6, dr=20, d=0.16)
    h = P('hand', st, cx, cy, a0, sc, z=z + 1); js.append(f'tl.set("#{h[0]}",{{opacity:1}},{t + 0.1:.3f});')
    js.append(f'tl.to("#{h[0]}",{{rotation:{a1},duration:{t1 - t0:.2f},ease:"steps({max(4, int((t1 - t0) * 8))})"}},{t0:.3f});')
    sfx('click-soft.mp3', t1, 0.7, 0.3)


for st, (n, cx, cy, r) in enumerate([('news2', 860, 1180, 4), ('news1', 540, 1250, -2), ('news2', 240, 800, -3.5), ('news1', 560, 1200, 177),
                                     ('news1', 800, 300, 5), ('news2', 820, 900, 3), ('news1', 520, 330, -2), ('news2', 300, 900, -4),
                                     ('news1', 540, 1250, 3), ('news2', 800, 1000, -3)]):
    piece(n, st, cx, cy, r, z=1)

# S0 HOOK "Tottenham were 3-0 up at half-time. Man City had 10 men. City won."
# frame 0: the scoreboard (both names, 3-0) and HALF-TIME are already landing; 10 MEN at "Man City"; the 0 flips to 4 at "City won"
B0 = scoreboard(0, 540, 690, 1.06, 0.0, f0=True)
ss0 = P('shirt_spurs', 0, 250, 1200, -8, 0.6, z=4); slap(ss0, 0.0, d=0.2, frm=1.2, dr=10, dy=-20); boil(ss0, 0.4, s[1], amp=1.2)
sc0 = P('shirt_city', 0, 830, 1200, 7, 0.6, z=4); slap(sc0, 0.0, d=0.24, frm=1.2, dr=-10, dy=-20); boil(sc0, 0.5, s[1], amp=1.2)
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake(0.15)
lht = P('l_ht', 0, 540, 270, -3, 1.15, z=9); slap(lht, 0.0, d=0.2, frm=1.15, dr=6, dy=-14); boil(lht, 0.4, s[1], amp=0.7)
t10 = on(0, 'Man City'); tw = on(0, 'City won')
l10 = P('l_10men', 0, 540, 1050, 2, 1.3, z=11); hit(l10, t10, 'impact-bass-1.mp3', frm=2.0, dr=-8); shake(t10 + 0.02); boil(l10, t10 + 0.25, s[1], amp=0.7)
flip(B0, '4', tw, 'impact-bass-2.mp3')
sw = P('l_won', 0, 560, 1260, -5, 1.0, z=13); hit(sw, tw + 0.22, 'impact-bass-1.mp3', frm=2.3); shake(tw + 0.24); boil(sw, tw + 0.4, s[1], amp=0.9)
sfx('sparkle.mp3', tw + 0.1, 0.25, 1.0)
zoom(0.55, 1.06, '50% 36%', t10 - 0.75); zoom(t10 - 0.12, 1.0, '50% 55%', 0.25); zoom(t10 + 0.2, 1.06, '50% 58%', tw - t10 - 0.4)
zoom(tw - 0.1, 1.0, '60% 40%', 0.2); zoom(tw + 0.12, 1.1, '64% 40%', 0.5); zoom(tw + 0.7, 1.04, '50% 55%', 0.6); drift(0.2, s[1])

# S1 "FA Cup replay, 2004. White Hart Lane."
cam(1, s[1] - 0.15); sfx('whoosh-cinematic.mp3', s[1] - 0.2, 0.4, 1.0)
lfa = P('l_facup', 1, 540, 290, -3, 1.0, z=8); hit(lfa, s[1] + 0.03, 'impact-bass-1.mp3', frm=1.8, d=0.16)
lrp = P('l_replay', 1, 540, 470, 2, 1.3, z=9); hit(lrp, on(1, 'replay'), 'key-press.mp3', frm=1.7, dr=-5)
ldt = P('l_date', 1, 540, 690, -2, 1.1, z=10); hit(ldt, on(1, 'two thousand'), 'impact-bass-2.mp3', frm=2.0); shake(on(1, 'two thousand') + 0.02); boil(ldt, on(1, 'two thousand') + 0.2, s[2], amp=0.6)
lwh = P('l_whl', 1, 540, 920, 2, 1.4, z=10); hit(lwh, on(1, 'White'), 'impact-bass-1.mp3', frm=1.9, dr=-6); shake(on(1, 'White') + 0.02)
ss1 = P('shirt_spurs', 1, 320, 1180, -7, 0.52, z=6); hit(ss1, on(1, 'White') + 0.12, 'pop.mp3', frm=1.5, dr=10, dy=-20, d=0.16)
sc1 = P('shirt_city', 1, 760, 1180, 6, 0.52, z=6); slap(sc1, on(1, 'White') + 0.24, d=0.16, frm=1.5, dr=-10, dy=-20)
lf1 = P('l_first', 1, 540, 1368, 0, 1.0, z=12); slap(lf1, on(1, 'replay') + 0.15, dy=-10)
zoom(s[1] + 0.1, 1.07, '50% 18%', 1.0); zoom(on(1, 'two thousand') - 0.1, 1.0, '50% 40%', 0.25); zoom(on(1, 'two thousand') + 0.2, 1.06, '50% 40%', 0.9)
zoom(on(1, 'White') - 0.1, 1.0, '50% 50%', 0.2); zoom(on(1, 'White') + 0.15, 1.07, '50% 56%', 1.0); drift(s[1], s[2])

# S2 "King. Keane. Ziege. 3-0 Spurs."
cam(2, s[2] - 0.15); sfx('whoosh.mp3', s[2] - 0.2, 0.35, 0.57)
for k, (nm, key, cx, cy, r) in enumerate([('g_king', 'King', 420, 290, -3), ('g_keane', 'Keane', 640, 490, 2), ('g_ziege', 'Zeeguh', 450, 690, -2)]):
    t = on(2, key) + (0.03 if k == 0 else 0)
    g = P(nm, 2, cx, cy, r, 1.05, z=9 + k); hit(g, t, 'impact-bass-1.mp3', frm=1.9, dr=-6 if k % 2 else 6); shake(t + 0.02)
    b = P('ball', 2, cx + (330 if k != 1 else -360), cy + 10, 0, 0.2, z=8); slap(b, t + 0.08, d=0.1, frm=1.8, dr=40, dy=-20)
    js.append(f'tl.to("#{b[0]}",{{rotation:{160 if k % 2 else -160},duration:{s[3] - t - 0.2:.2f},ease:"steps(8)"}},{t + 0.2:.3f});')
t3 = on(2, 'Three nil')
n30 = P('n_30', 2, 680, 1030, -4, 1.1, z=12); hit(n30, t3, 'impact-bass-2.mp3', frm=2.2, dr=8); shake(t3 + 0.02); boil(n30, t3 + 0.2, s[3], amp=0.8)
lsp = P('l_spurs', 2, 270, 940, 3, 1.1, z=11); hit(lsp, on(2, 'Spurs'), 'key-press.mp3', frm=1.8, dr=-6)
ss2 = P('shirt_spurs', 2, 250, 1180, -6, 0.5, z=7); slap(ss2, on(2, 'Spurs') + 0.05, d=0.16, frm=1.5, dr=10, dy=-20)
zoom(s[2] + 0.1, 1.07, '50% 22%', t3 - s[2] - 0.2); zoom(t3 - 0.1, 1.0, '50% 50%', 0.2); zoom(t3 + 0.12, 1.08, '55% 62%', 0.8); drift(s[2], s[3])

# S3 "City lose Anelka to injury."
cam(3, s[3] - 0.15); sfx('whoosh-cinematic.mp3', s[3] - 0.2, 0.4, 1.0)
lts = P('l_topsc', 3, 540, 260, -2, 1.3, z=8); hit(lts, s[3] + 0.03, 'key-press.mp3', frm=1.7, d=0.16)
ta = on(3, 'Annelka'); ti = on(3, 'to injury')
word('w_anelka', 3, 540, 470, ta - 0.05, stag=0.03, maxw=960, z=9, t_end=s[4]); sfx('impact-bass-1.mp3', ta - 0.05, 0.4, 2.1); shake(ta + 0.1)
sc3 = P('shirt_city', 3, 290, 900, -4, 0.78, z=6); hit(sc3, s[3] + 0.1, 'pop.mp3', frm=1.5, dr=10, dy=-20, d=0.16)
js.append(f'tl.to("#{sc3[0]}",{{rotation:-24,y:46,duration:0.3,ease:"steps(4)"}},{ti:.3f});')
lin = P('l_injured', 3, 640, 1010, 3, 1.15, z=11); hit(lin, ti, 'impact-bass-2.mp3', frm=2.1, dr=-8); shake(ti + 0.02); boil(lin, ti + 0.2, s[4], amp=0.8)
lfh = P('l_fh', 3, 760, 800, -4, 1.0, z=10); hit(lfh, ti + 0.25, 'pop.mp3', frm=1.7)
lsb = P('l_sub', 3, 540, 1300, -1, 1.25, z=12); slap(lsb, ti + 0.4, dy=-10)
zoom(s[3] + 0.1, 1.07, '50% 22%', 0.8); zoom(ti - 0.1, 1.0, '50% 50%', 0.2); zoom(ti + 0.12, 1.07, '55% 55%', 0.9); drift(s[3], s[4])

# S4 "Then, on the half-time whistle, Joey Barton is sent off. Reported reason: dissent."
cam(4, s[4] - 0.15); sfx('whoosh.mp3', s[4] - 0.2, 0.35, 0.57)
tb = on(4, 'Joey'); tso = on(4, 'sent off'); tr = on(4, 'Reported')
clock(4, 210, 330, 0.78, s[4] + 0.03, 180, 270, s[4] + 0.15, on(4, 'whistle') + 0.1)
lwi = P('l_whistle', 4, 690, 300, 3, 1.0, z=9); hit(lwi, on(4, 'half-time'), 'impact-bass-1.mp3', frm=1.8, dr=-6)
lba = P('l_barton', 4, 540, 580, -2, 1.3, z=10); hit(lba, tb, 'impact-bass-2.mp3', frm=1.9, dr=6); shake(tb + 0.02)
cy1 = P('card_yel', 4, 170, 850, -9, 1.0, z=8); hit(cy1, tb + 0.2, 'pop.mp3', frm=1.7, dr=-20)
cy2 = P('card_yel', 4, 300, 880, 7, 1.0, z=9); hit(cy2, tb + 0.38, 'pop.mp3', frm=1.7, dr=20)
cr = P('card_red', 4, 870, 800, 9, 1.05, z=13); hit(cr, tso - 0.05, 'impact-bass-2.mp3', frm=2.6, dr=-25, d=0.16); shake(tso); boil(cr, tso + 0.2, s[5], amp=1.5)
lso = P('l_sentoff', 4, 560, 990, -3, 1.15, z=12); hit(lso, tso + 0.1, 'impact-bass-1.mp3', frm=2.1); boil(lso, tso + 0.3, s[5], amp=0.7)
lre = P('l_reason', 4, 540, 1185, 1, 0.9, z=12); hit(lre, tr, 'key-press.mp3', frm=1.5, dr=-3)
l1 = P('l_10', 4, 540, 1310, -3, 0.85, z=11); hit(l1, on(4, 'dissent'), 'impact-bass-1.mp3', frm=1.9)
zoom(s[4] + 0.1, 1.09, '30% 18%', tb - s[4] - 0.3); zoom(tb - 0.12, 1.0, '50% 40%', 0.25); zoom(tb + 0.15, 1.06, '40% 38%', tso - tb - 0.3)
zoom(tso - 0.1, 1.0, '60% 45%', 0.2); zoom(tso + 0.1, 1.1, '64% 46%', 0.7); zoom(tr - 0.1, 1.0, '50% 60%', 0.25); zoom(tr + 0.2, 1.05, '50% 62%', 1.0); drift(s[4], s[5])

# S5 "Kevin Keegan asks his coach: 'Where's the nearest job centre?'"
cam(5, s[5] - 0.15); sfx('whoosh-cinematic.mp3', s[5] - 0.2, 0.4, 1.0)
tq = on(5, "where's")
lke = P('l_keegan', 5, 540, 270, 2, 1.2, z=9); hit(lke, s[5] + 0.03, 'impact-bass-1.mp3', frm=1.9, dr=-6); shake(s[5] + 0.05)
lmg = P('l_mgr', 5, 540, 400, -1, 1.1, z=10); hit(lmg, on(5, 'asks'), 'key-press.mp3', frm=1.5)
ldn = P('l_down', 5, 540, 545, -2, 1.25, z=8); hit(ldn, on(5, 'asks') + 0.25, 'pop.mp3', frm=1.7)
q1 = P('q1', 5, 500, 780, -3, 1.2, z=9); hit(q1, tq, 'impact-bass-2.mp3', frm=1.8, dr=6); shake(tq + 0.02)
q2 = P('q2', 5, 400, 965, 2, 1.2, z=10); hit(q2, on(5, 'nearest'), 'key-press.mp3', frm=1.8, dr=-6)
q3 = P('q3', 5, 580, 1150, -2, 1.25, z=11); hit(q3, on(5, 'job'), 'impact-bass-1.mp3', frm=2.1); shake(on(5, 'job') + 0.02); boil(q3, on(5, 'job') + 0.2, s[6], amp=0.8)
lqs = P('l_qsrc', 5, 540, 1330, 0, 1.0, z=12); slap(lqs, tq + 0.2, dy=-10)
zoom(s[5] + 0.1, 1.06, '50% 18%', tq - s[5] - 0.3); zoom(tq - 0.12, 1.0, '50% 45%', 0.25); zoom(tq + 0.15, 1.09, '50% 52%', s[6] - tq - 0.4); drift(s[5], s[6])

# S6 "Second half. Distin. 3-1." / "Bosvelt. 3-2." / "Wright-Phillips. 3-3."  the City digit flips on each score
cam(6, s[6] - 0.15); sfx('whoosh.mp3', s[6] - 0.2, 0.35, 0.57)
l2 = P('l_2nd', 6, 540, 250, -3, 1.1, z=9); hit(l2, s[6] + 0.03, 'impact-bass-1.mp3', frm=1.8, d=0.16)
B6 = scoreboard(6, 540, 640, 1.0, s[6] + 0.03, rot=2)
gd = P('g_distin', 6, 300, 1010, -4, 1.1, z=10); hit(gd, on(6, 'Distan'), 'pop.mp3', frm=1.9, dr=8)
flip(B6, '1', on(6, 'Three one'), 'impact-bass-2.mp3')
gb = P('g_bosvelt', 6, 770, 1060, 3, 1.1, z=11); hit(gb, s[7] + 0.02, 'pop.mp3', frm=1.9, dr=-8)
flip(B6, '2', on(7, 'Three two'), 'impact-bass-2.mp3')
gs = P('g_swp', 6, 540, 1230, -2, 1.4, z=12); hit(gs, s[8] + 0.02, 'pop.mp3', frm=1.9, dr=8); boil(gs, s[8] + 0.3, s[9], amp=0.6)
flip(B6, '3', on(8, 'Three all'), 'impact-bass-2.mp3'); sfx('sparkle.mp3', on(8, 'Three all') + 0.1, 0.25, 1.0)
lt6 = P('l_ten6', 6, 540, 1362, 0, 1.0, z=13); slap(lt6, on(6, 'Distan') + 0.2, dy=-10)
zoom(s[6] + 0.1, 1.05, '50% 20%', 0.6)
for i, org in ((6, '60% 36%'), (7, '62% 36%'), (8, '64% 36%')):
    tf = on(i, 'Three'); zoom(tf - 0.12, 1.0, '50% 45%', 0.15); zoom(tf + 0.08, 1.12, org, 0.35); zoom(tf + 0.5, 1.03, '50% 55%', 0.4)
drift(s[6], s[9])

# S7 "Stoppage time. Jon Macken, on for Anelka, heads it in. 4-3."
cam(7, s[9] - 0.15); sfx('whoosh-cinematic.mp3', s[9] - 0.2, 0.4, 1.0)
tm = on(9, 'Jon'); tof = on(9, 'on for'); th = on(9, 'heads'); t4 = on(9, 'Four three')
lst = P('l_stop', 7, 540, 250, -2, 1.3, z=9); hit(lst, s[9] + 0.03, 'impact-bass-1.mp3', frm=1.8, d=0.16); shake(s[9] + 0.05)
clock(7, 200, 520, 0.72, s[9] + 0.1, 270, 360, s[9] + 0.25, tm)
word('w_macken', 7, 700, 500, tm, stag=0.03, maxw=620, z=10, t_end=s[10]); sfx('impact-bass-2.mp3', tm, 0.45, 2.5); shake(tm + 0.12)
lof = P('l_onfor', 7, 290, 770, -3, 1.0, z=10); hit(lof, tof, 'key-press.mp3', frm=1.7)
b7 = P('ball', 7, 560, 690, 0, 0.22, z=9); js.append(f'tl.set("#{b7[0]}",{{opacity:1}},{th:.3f});')
js.append(f'tl.fromTo("#{b7[0]}",{{x:-520,y:-260,rotation:-200}},{{x:0,y:0,rotation:0,duration:0.3,ease:"steps(6)",immediateRender:false}},{th:.3f});')
lhd = P('l_header', 7, 760, 775, 3, 1.05, z=11); hit(lhd, th + 0.1, 'impact-bass-1.mp3', frm=2.0, dr=-8); shake(th + 0.12)
B7 = scoreboard(7, 540, 1090, 0.82, s[9] + 0.2, city='3', rot=-2)
flip(B7, '4', t4, 'impact-bass-2.mp3'); sfx('sparkle.mp3', t4 + 0.1, 0.3, 1.0)
lft = P('l_ft', 7, 540, 1366, 0, 1.0, z=14); slap(lft, t4 + 0.25, dy=-10)
zoom(s[9] + 0.1, 1.07, '40% 20%', tm - s[9] - 0.3); zoom(tm - 0.1, 1.0, '50% 35%', 0.2); zoom(tm + 0.15, 1.06, '55% 32%', th - tm - 0.3)
zoom(t4 - 0.12, 1.0, '50% 55%', 0.15); zoom(t4 + 0.08, 1.14, '62% 58%', 0.4); zoom(t4 + 0.6, 1.05, '50% 55%', 0.4); drift(s[9], s[10])

# S8 "They meet again this Sunday."  (the date of the fixture and nothing else)
cam(8, s[10] - 0.15); sfx('whoosh.mp3', s[10] - 0.2, 0.35, 0.57)
lag = P('l_again', 8, 540, 290, -3, 1.2, z=9); hit(lag, s[10] + 0.03, 'impact-bass-1.mp3', frm=1.8, d=0.16); shake(s[10] + 0.05)
sc8 = P('shirt_city', 8, 310, 800, -6, 0.72, z=6); hit(sc8, s[10] + 0.12, 'pop.mp3', frm=1.5, dr=10, dy=-20, d=0.16)
ss8 = P('shirt_spurs', 8, 770, 800, 6, 0.72, z=6); slap(ss8, s[10] + 0.22, d=0.16, frm=1.5, dr=-10, dy=-20)
lsu = P('l_sun', 8, 540, 520, 2, 1.28, z=10); hit(lsu, on(10, 'this Sunday'), 'impact-bass-2.mp3', frm=2.0, dr=-6); shake(on(10, 'this Sunday') + 0.02); boil(lsu, on(10, 'this Sunday') + 0.2, s[11], amp=0.6)
lfx = P('l_fix', 8, 540, 1110, -2, 1.3, z=11); hit(lfx, on(10, 'again'), 'key-press.mp3', frm=1.7)
lpl = P('l_pl', 8, 540, 1275, 2, 1.0, z=12); slap(lpl, on(10, 'this Sunday') + 0.15, dy=-10)
zoom(s[10] + 0.1, 1.06, '50% 28%', 1.1); drift(s[10], s[11])

# S9 "Send this to a Spurs fan." + credits, clear of the caption band
cam(9, s[11] - 0.15); sfx('whoosh-cinematic.mp3', s[11] - 0.2, 0.4, 1.0)
ls = P('l_send', 9, 540, 300, -3, 1.2, z=8); hit(ls, s[11] + 0.03, 'impact-bass-1.mp3', frm=1.8, d=0.16)
lfn = P('l_fan', 9, 540, 540, 2, 1.25, z=9); hit(lfn, on(11, 'a Spurs'), 'impact-bass-2.mp3', frm=2.0, dr=-6); shake(on(11, 'a Spurs') + 0.02); boil(lfn, on(11, 'a Spurs') + 0.2, TOTAL, amp=0.8)
sh9 = P('shirt_spurs', 9, 540, 900, 4, 0.74, z=6); hit(sh9, s[11] + 0.12, 'pop.mp3', frm=1.5, dr=-10, dy=-20, d=0.16); boil(sh9, s[11] + 0.3, TOTAL, amp=1.2)
for k, nm in enumerate(('l_srcA', 'l_drawn', 'l_notaff')):
    slap(P(nm, 9, 540, 1240 + 38 * k, 0, 1.0, z=10), s[11] + 0.3, dy=0)
zoom(s[11] + 0.1, 1.06, '50% 28%', 1.2); zoom(on(11, 'a Spurs') + 0.5, 1.03, '50% 40%', 1.0); drift(s[11], TOTAL)

# captions: one line each (<= 22 characters at 64 px), timed to the VO by character share of each spoken line
C = [(0, ['Tottenham were 3-0 up', 'at half-time.', 'Man City had 10 men.', 'City won.']),
     (1, ['FA Cup replay, 2004.', 'White Hart Lane.']),
     (2, ['King. Keane. Ziege.', '3-0 Spurs.']),
     (3, ['City lose Anelka', 'to injury.']),
     (4, ['Then, on the', 'half-time whistle,', 'Joey Barton', 'is sent off.', 'Reported reason:', 'dissent.']),
     (5, ['Kevin Keegan', 'asks his coach:', '“Where\'s the nearest', 'job centre?”']),
     (6, ['Second half.', 'Distin. 3-1.']),
     (7, ['Bosvelt. 3-2.']),
     (8, ['Wright-Phillips. 3-3.']),
     (9, ['Stoppage time.', 'Jon Macken,', 'on for Anelka,', 'heads it in. 4-3.']),
     (10, ['They meet again', 'this Sunday.']),
     (11, ['Send this to', 'a Spurs fan.'])]
assert all(len(c) <= 22 for _, ch in C for c in ch)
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
print('END', END)
