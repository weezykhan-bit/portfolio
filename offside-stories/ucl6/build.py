"""UCL-6 Reel: Champions League Matchday 6 recap, style C "data broadcast" + style A scorer ladder as the result card.
Cue times from vo/script.json (gen_vo.py). Facts: FACTS.md section 8 (only facts with 2 sources are on screen or spoken).
Run: python3 gen_vo.py && python3 build.py && python3 make_bed.py, then render body.mp4 and ./mix.sh.
No real crests (text tiles in club colours for every club), no photos, no footage."""
import json, numpy as np, soundfile as sf
S = json.load(open('vo/script.json'))
s = [d['start'] for d in S]; e = [d['start'] + d['dur'] for d in S]
END = round(e[-1] + 1.25, 2)
json.dump(dict(s=s, e=e, END=END), open('vo/times.json', 'w'))
sr = 24000; vo = np.zeros(int(END * sr))
for i, x in enumerate(S):
    a, _ = sf.read(f'vo/p{i:03d}.wav'); k = int(x['start'] * sr); vo[k:k + len(a)] = a
sf.write('assets/audio/vo.wav', vo, sr)
def at(i, f): return round(s[i] + S[i]['dur'] * f, 3)

Y, R, CR, INK = '#F2C200', '#D7261E', '#F1ECE0', '#1f1c1a'
CLUB = dict(ARS=('#EF0107', '#fff', '#fff'), RMA=('#fff', '#1b2a5c', '#D9B44A'), LIV=('#C8102E', '#fff', '#fff'), POR=('#00428C', '#fff', '#fff'),
            BAR=('#A50044', '#fff', '#004D98'), PSG=('#004170', '#fff', '#DA291C'), COM=('#1c3f94', '#fff', '#fff'), BET=('#0BB363', '#fff', '#fff'),
            BVB=('#FDE100', '#111', '#111'), SCP=('#008057', '#fff', '#fff'))
def tile(code, size, id_='', extra=''):
    bg, fg, bd = CLUB[code]
    return (f'<div {f"id={id_!r}" if id_ else ""} class="tile" style="width:{size}px;height:{size}px;font-size:{round(size * .5)}px;'
            f'background:{bg};color:{fg};border:{max(4, round(size * .05))}px solid {bd};{extra}">{code}</div>')

SC = []      # (id, start, dur, html)
js = []      # timeline lines
AUD = []     # sfx
def sfx(f, t, v, d): AUD.append((f, max(0, t), v, d))
def J(x): js.append(x)
def pop(sel, t, frm=1.7, rot=0, dr=0, dx=0, dy=0, d=0.16):
    J(f'pop("{sel}",{t:.3f},{{frm:{frm},rot:{rot},dr:{dr},dx:{dx},dy:{dy},d:{d}}});')
def slide(sel, t, dx=0, dy=0, d=0.22): J(f'slide("{sel}",{t:.3f},{dx},{dy},{d});')
def grow(sel, t, d=0.4, to=1): J(f'grow("{sel}",{t:.3f},{d},{to});')
def pulse(sel, t, sc=1.12, d=0.14): J(f'tl.to("{sel}",{{scale:{sc},duration:{d},yoyo:true,repeat:1,ease:"power2.out"}},{t:.3f});')
def shake(cam, t): J(f'tl.fromTo("{cam}",{{x:0}},{{x:10,duration:0.035,yoyo:true,repeat:5,ease:"none",immediateRender:false}},{t:.3f});')
def zoom(cam, t, sc, org, d):
    sc = round(1 + (sc - 1) * 0.45, 3); J(f'tl.to("{cam}",{{scale:{sc},transformOrigin:"{org}",duration:{d:.2f},ease:"power1.inOut"}},{t:.3f});')
def show(sel, t): J(f'tl.set("{sel}",{{opacity:1}},{t:.3f});')
def hide(sel, t): J(f'tl.set("{sel}",{{opacity:0}},{t:.3f});')
def fade(sel, t, o, d=0.2): J(f'tl.to("{sel}",{{opacity:{o},duration:{d},ease:"none"}},{t:.3f});')
def scene(id_, t0, t1, html):
    SC.append((id_, t0, t1 - t0, f'<div class="drift" id="{id_}d"><div class="cam" id="{id_}c">{html}</div></div>'))
    J(f'tl.fromTo("#{id_}d",{{scale:1}},{{scale:1.045,duration:{t1 - t0:.2f},ease:"none"}},{t0:.3f});')

# ---------------------------------------------------------------- S0 hook (0 - s[2])
T0, T1 = 0, s[2]
h = f'''<div class="strap" id="h_strap" style="top:212px">CHAMPIONS LEAGUE · MATCHDAY 6</div>
{tile('ARS', 128, 'h_tile', 'left:56px;top:272px;z-index:3')}
<div class="lg" id="h_w1" style="left:206px;top:274px;font-size:130px;z-index:3">ARSENAL</div>
<div class="lg" id="h_w2" style="left:572px;top:274px;font-size:130px;z-index:3">CONCEDED</div>
<div class="panel" id="h_pan" style="left:50px;top:430px;width:450px;height:720px"></div>
<div class="lg y" id="h_four" style="left:50px;top:416px;width:450px;text-align:center;font-size:980px;line-height:760px">4</div>
<div class="lg" id="h_goals" style="left:540px;top:432px;font-size:236px">GOALS</div>
<div class="lg y" id="h_in5" style="left:540px;top:658px;font-size:150px">IN 5 GAMES</div>
<div class="mono" id="h_450" style="left:544px;top:818px;font-size:34px;color:{CR}">= 450 MINUTES</div>
<div class="red" id="h_then" style="left:530px;top:884px;width:500px;height:130px"><span class="lg" style="font-size:128px">THEN 4</span></div>
<div class="red" id="h_in45" style="left:530px;top:1014px;width:500px;height:136px"><span class="lg" style="font-size:128px">IN 45 MIN</span></div>
<div class="mono dim" id="h_lab" style="left:52px;top:1186px;font-size:30px">MINUTES IT TOOK TO CONCEDE 4</div>
<div class="bar cr" id="h_b1" style="left:50px;top:1232px;width:980px;height:62px"></div>
<div class="lg ink" id="h_b1n" style="left:900px;top:1232px;width:120px;text-align:right;font-size:60px;line-height:68px">450</div>
<div class="mono ink" id="h_b1l" style="left:66px;top:1245px;font-size:32px">FIRST 5 GAMES</div>
<div class="bar yb" id="h_b2" style="left:50px;top:1312px;width:98px;height:62px"></div>
<div class="bar yb" id="h_b2x" style="left:50px;top:1312px;width:980px;height:62px"></div>
<div class="lg y" id="h_b2n" style="left:164px;top:1312px;font-size:60px;line-height:68px">45</div>
<div class="mono y" id="h_b2l" style="left:240px;top:1326px;font-size:32px">v REAL MADRID</div>
<div class="mono ink" id="h_b2xl" style="left:500px;top:1326px;font-size:32px">45 MIN v REAL MADRID</div>
''' + ''.join(f'<div class="tick" id="h_t{k}" style="left:{50 + round(m / 48 * 940) + 20}px;top:1300px"></div>' for k, m in enumerate((2, 4, 19, 48)))
scene('s0', T0, T1, h)
# frame 0: the 4, the tile and ARSENAL are already on screen and moving
J('tl.fromTo("#h_four",{scale:1.22,rotation:-4,transformOrigin:"50% 75%"},{scale:1,rotation:0,duration:0.55,ease:"back.out(1.6)"},0);')
J('tl.fromTo("#h_pan",{scaleY:0.2,transformOrigin:"50% 0%"},{scaleY:1,duration:0.4,ease:"power3.out"},0);')
J('tl.fromTo("#h_tile",{scale:1.4,rotation:-12},{scale:1,rotation:-4,duration:0.3,ease:"back.out(2)"},0);')
J('tl.fromTo("#h_w1",{x:90},{x:0,duration:0.28,ease:"power3.out"},0);')
J('tl.fromTo("#h_strap",{x:-60},{x:0,duration:0.4,ease:"power2.out"},0);')
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake('#s0c', 0.12)
pop('#h_w2', 0.22, frm=1.5, dy=-20); sfx('pop.mp3', 0.22, 0.45, 0.7)
pop('#h_goals', 0.42, frm=1.5, dx=40); pop('#h_in5', 0.66, frm=1.5, dx=40); sfx('pop.mp3', 0.66, 0.45, 0.7)
slide('#h_450', 0.8, dx=40)
slide('#h_lab', 0.85, dy=20); grow('#h_b1', 0.85, 0.5); slide('#h_b1n', 1.2, dx=20); slide('#h_b1l', 1.0, dx=-20)
pop('#h_then', 1.15, frm=2.0, rot=-3, dr=8, d=0.14); sfx('impact-bass-1.mp3', 1.15, 0.5, 2.1); shake('#s0c', 1.2)
pop('#h_in45', 1.4, frm=2.0, rot=-3, dr=-8, d=0.14); sfx('impact-bass-2.mp3', 1.4, 0.45, 2.5); shake('#s0c', 1.45)
grow('#h_b2', 1.45, 0.25); slide('#h_b2n', 1.6, dx=-20); slide('#h_b2l', 1.7, dx=-20)
J('gsap.set("#h_b2x",{opacity:0,scaleX:0.1,transformOrigin:"0% 50%"}); gsap.set("#h_b2xl",{opacity:0}); gsap.set(".tick",{opacity:0,scale:0});')
# keeps moving while the first sentence is spoken
J(f'tl.to("#h_four",{{rotation:3,duration:1.1,yoyo:true,repeat:1,ease:"sine.inOut"}},0.7);')
zoom('#s0c', 1.9, 1.06, '50% 40%', 1.6)
pulse('#h_in5', at(0, 0.52), 1.08); pulse('#h_b1', at(0, 0.6), 1.02)
# second sentence: "Then four in forty-five minutes" - the 4 turns red, the 45 bar opens up and Madrid's four goals tick in
t = s[1]
zoom('#s0c', t - 0.15, 1.0, '50% 50%', 0.3); sfx('whoosh.mp3', t - 0.2, 0.35, 0.57)
J(f'tl.to("#h_four",{{color:"{R}",scale:1.12,duration:0.18,ease:"power2.out"}},{t:.3f}); tl.to("#h_four",{{scale:1,duration:0.3,ease:"back.out(2)"}},{t + 0.18:.3f});')
pulse('#h_then', t + 0.05, 1.1); pulse('#h_in45', at(1, 0.45), 1.1)
fade('#h_b1', t, 0.25); fade('#h_b1n', t, 0.3); fade('#h_b1l', t, 0.3); fade('#h_in5', t, 0.3); fade('#h_450', t, 0.3)
J(f'tl.set("#h_b2x",{{opacity:1}},{t + 0.1:.3f}); tl.to("#h_b2x",{{scaleX:1,duration:0.45,ease:"power3.out"}},{t + 0.1:.3f});')
hide('#h_b2n', t + 0.1); hide('#h_b2l', t + 0.1); fade('#h_b2xl', t + 0.4, 1, 0.1)
for k in range(4):
    tk = t + 0.55 + k * 0.36
    J(f'tl.to("#h_t{k}",{{opacity:1,scale:1,duration:0.14,ease:"back.out(3)"}},{tk:.3f});'); sfx('key-press.mp3', tk, 0.55, 0.5)
sfx('impact-bass-1.mp3', t, 0.45, 2.1); shake('#s0c', t + 0.05)
zoom('#s0c', t + 0.3, 1.07, '50% 75%', T1 - t - 0.5)

# ---------------------------------------------------------------- S1 goal timeline (s[2] - s[4])
T0, T1 = s[2], s[4]
X0, XW = 90, 900
def X(m): return X0 + round(m / 48 * XW)
def flap(id_, x, y, w, hgt, fs, vals):
    return (f'<div class="flap" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{hgt}px;font-size:{fs}px;line-height:{round(hgt * 1.04)}px">'
            + ''.join(f'<span id="{id_}_{k}" style="opacity:{1 if k == 0 else 0}">{v}</span>' for k, v in enumerate(vals)) + '</div>')
def flip(id_, k, t):
    J(f'tl.set("#{id_}_{k - 1}",{{opacity:0}},{t:.3f}); tl.set("#{id_}_{k}",{{opacity:1}},{t:.3f}); tl.fromTo("#{id_}",{{scaleY:0.55}},{{scaleY:1,duration:0.2,ease:"back.out(3)",immediateRender:false}},{t:.3f});')
PINS = [  # (id, minute, label, team, level)
    ('p1', 2, "MBAPPÉ 2'", 'R', 0), ('p2', 4, "DIOMANDE 4'", 'R', 1), ('p3', 13, "ØDEGAARD 13'", 'A', 0),
    ('p4', 19, "MBAPPÉ 19'", 'R', 0), ('p6', 48, "BELLINGHAM 45+3'", 'R', 1)]
BY = 1096
h = f'''<div class="strap" style="top:212px">ARSENAL v REAL MADRID · FIRST HALF</div>
{tile('ARS', 170, 't_ta', 'left:60px;top:300px')}{tile('RMA', 170, 't_tr', 'left:850px;top:300px')}
{flap('t_fa', 268, 268, 212, 262, 300, '012')}<div class="lg" id="t_dash" style="left:494px;top:300px;font-size:200px;width:92px;text-align:center">–</div>{flap('t_fr', 600, 268, 212, 262, 300, '01234')}
<div class="lg y" id="t_clk" style="left:60px;top:590px;width:330px;text-align:right;font-size:330px;line-height:300px"><span id="t_min">0</span></div>
<div class="lg y" id="t_ap" style="left:394px;top:590px;font-size:330px;line-height:300px">'</div>
<div class="mono dim" id="t_ml" style="left:64px;top:878px;font-size:32px">MINUTE</div>
<div class="lg y" id="t_gc" style="left:60px;top:590px;width:330px;text-align:center;font-size:330px;line-height:300px"><span id="t_gc_0">4</span><span id="t_gc_1">5</span><span id="t_gc_2">6</span></div>
<div class="mono y" id="t_gl" style="left:64px;top:878px;width:330px;text-align:center;font-size:32px">GOALS</div>
<div class="lg" id="t_h1" style="left:500px;top:606px;font-size:132px">REAL MADRID</div>
<div class="lg y" id="t_h2" style="left:500px;top:738px;font-size:160px">2–0 UP</div>
<div class="lg" id="t_h3" style="left:470px;top:606px;font-size:132px">ALL 6 GOALS</div>
<div class="lg y" id="t_h4" style="left:470px;top:742px;font-size:96px">BEFORE HALF-TIME</div>
<div class="bar track" id="t_bar" style="left:{X0}px;top:{BY}px;width:{XW}px;height:26px"></div>
<div class="bar yb" id="t_fill" style="left:{X0}px;top:{BY}px;width:{XW}px;height:26px"></div>
<div class="mono dim" style="left:{X0 - 30}px;top:{BY - 6}px;font-size:28px">0'</div><div class="mono dim" style="left:{X0 + XW + 12}px;top:{BY - 6}px;font-size:28px">HT</div>
<div class="head" id="t_head" style="left:{X0 - 9}px;top:{BY - 16}px"></div>
'''
for id_, m, lab, team, lv in PINS:
    x = X(m); up = team == 'R'
    ly = (BY - 170 + lv * 78) if up else (BY + 56)
    y0, y1 = (ly + 64, BY) if up else (BY + 26, ly)
    right = x > 800
    h += f'<div class="stem {"sy" if up else "sr"}" id="t_{id_}s" style="left:{x - 3}px;top:{y0}px;height:{y1 - y0}px"></div>'
    h += f'<div class="pin {"py" if up else "pr"}" id="t_{id_}d" style="left:{x - 17}px;top:{BY - 4}px"></div>'
    h += (f'<div class="chip {"cy" if up else "crd"}" id="t_{id_}" style="{"right:" + str(1080 - x - 3) if right else "left:" + str(x - 3)}px;top:{ly}px">{lab}</div>')
h += f'''<div class="span" id="t_gs" style="left:{X(19) + 30}px;top:{BY + 104}px;width:{X(45) - X(19) - 60}px"></div>
<div class="chip crd" id="t_p5" style="left:{X(19) + 60}px;top:{BY + 136}px">GYÖKERES · 1ST HALF</div>
<div class="bar yb" id="t_hb1" style="left:50px;top:1318px;width:640px;height:84px"></div>
<div class="mono ink" id="t_hb1l" style="left:70px;top:1342px;font-size:36px">1ST HALF</div><div class="lg ink" id="t_hb1n" style="left:600px;top:1318px;width:70px;text-align:right;font-size:80px;line-height:92px">6</div>
<div class="dash" id="t_hb2" style="left:710px;top:1318px;width:320px;height:84px"></div>
<div class="mono dim" id="t_hb2l" style="left:728px;top:1342px;font-size:36px">2ND HALF</div><div class="lg dim" id="t_hb2n" style="left:950px;top:1318px;width:60px;text-align:right;font-size:80px;line-height:92px">0</div>
'''
scene('s1', T0, T1, h)
t = T0
sfx('whoosh-cinematic.mp3', t - 0.2, 0.4, 1.0)
pop('#t_ta', t + 0.02, frm=1.6, dr=-10); pop('#t_tr', t + 0.08, frm=1.6, dr=10); pop('#t_fa', t + 0.05, frm=1.3); pop('#t_fr', t + 0.1, frm=1.3)
slide('#t_clk', t + 0.1, dx=-40); slide('#t_ap', t + 0.1, dx=-40); slide('#t_ml', t + 0.15, dy=20); grow('#t_bar', t + 0.1, 0.3)
J('gsap.set("#t_fill",{scaleX:0,transformOrigin:"0% 50%"}); gsap.set("#t_gc,#t_gl,#t_h3,#t_h4",{opacity:0}); gsap.set("#t_gc_1,#t_gc_2",{opacity:0});')
def run(t0, t1, m0, m1):
    J(f'tl.fromTo("#t_min",{{innerText:{m0}}},{{innerText:{m1},snap:{{innerText:1}},duration:{t1 - t0:.3f},ease:"none",immediateRender:false}},{t0:.3f});')
    J(f'tl.to("#t_fill",{{scaleX:{m1 / 48:.4f},duration:{t1 - t0:.3f},ease:"none"}},{t0:.3f}); tl.to("#t_head",{{x:{m1 / 48 * XW:.1f},duration:{t1 - t0:.3f},ease:"none"}},{t0:.3f});')
def goal(id_, t, fa=None, fr=None, big=True):
    pop(f'#t_{id_}d', t, frm=3, d=0.14); grow(f'#t_{id_}s', t, 0.12); pop(f'#t_{id_}', t + 0.05, frm=1.6, dy=-10, d=0.14)
    if fa: flip('t_fa', fa, t)
    if fr: flip('t_fr', fr, t)
    sfx('impact-bass-1.mp3' if big else 'pop.mp3', t, 0.45 if big else 0.6, 2.1 if big else 0.7)
for id_, m, lab, team, lv in PINS:
    J(f'gsap.set("#t_{id_}s",{{transformOrigin:"50% {"100%" if team == "R" else "0%"}"}});')
g1, g2 = at(2, 0.13), at(2, 0.30)
run(t + 0.2, g1, 0, 2); goal('p1', g1, fr=1); shake('#s1c', g1)
run(g1 + 0.15, g2, 2, 4); goal('p2', g2, fr=2); shake('#s1c', g2)
pop('#t_h1', at(2, 0.02), frm=1.4, dx=40); pop('#t_h2', g2 + 0.12, frm=1.9, dr=6); sfx('impact-bass-2.mp3', g2 + 0.12, 0.5, 2.5)
zoom('#s1c', g2 + 0.2, 1.07, '50% 30%', 0.5); zoom('#s1c', at(2, 0.56), 1.0, '50% 50%', 0.3)
pulse('#t_p1', at(2, 0.64), 1.18); pulse('#t_p1d', at(2, 0.64), 1.6); sfx('pop.mp3', at(2, 0.64), 0.5, 0.7)
pulse('#t_p2', at(2, 0.80), 1.18); pulse('#t_p2d', at(2, 0.80), 1.6); sfx('pop.mp3', at(2, 0.80), 0.5, 0.7)
zoom('#s1c', at(2, 0.6), 1.08, '40% 58%', 0.4); zoom('#s1c', at(2, 0.95), 1.0, '50% 50%', 0.25)
# "Six goals, all of them before half-time": the other four arrive, the clock becomes a goal counter
t3 = s[3]; g3, g4, g5, g6 = t3 - 0.1, t3 + 0.22, t3 + 0.62, t3 + 1.05
hide('#t_h1', g3 - 0.1); hide('#t_h2', g3 - 0.1)
run(g3 - 0.3, g3, 4, 13); goal('p3', g3, fa=1, big=False)
run(g3 + 0.05, g4, 13, 19); goal('p4', g4, fr=3, big=False)
J(f'tl.set("#t_clk,#t_ap,#t_ml",{{opacity:0}},{g4 + 0.1:.3f}); tl.set("#t_gc,#t_gl",{{opacity:1}},{g4 + 0.1:.3f}); tl.fromTo("#t_gc",{{scale:1.5}},{{scale:1,duration:0.2,ease:"back.out(2)",immediateRender:false}},{g4 + 0.1:.3f});')
J(f'tl.to("#t_fill",{{scaleX:1,duration:{g6 - g4 - 0.1:.3f},ease:"none"}},{g4 + 0.1:.3f}); tl.to("#t_head",{{x:{XW},duration:{g6 - g4 - 0.1:.3f},ease:"none"}},{g4 + 0.1:.3f});')
grow('#t_gs', g5, 0.15); pop('#t_p5', g5, frm=1.6, dy=10, d=0.14); flip('t_fa', 2, g5); sfx('pop.mp3', g5, 0.6, 0.7)
J(f'tl.set("#t_gc_0",{{opacity:0}},{g5:.3f}); tl.set("#t_gc_1",{{opacity:1}},{g5:.3f}); tl.fromTo("#t_gc",{{scale:1.3}},{{scale:1,duration:0.18,ease:"back.out(2)",immediateRender:false}},{g5:.3f});')
goal('p6', g6, fr=4); shake('#s1c', g6)
J(f'tl.set("#t_gc_1",{{opacity:0}},{g6:.3f}); tl.set("#t_gc_2",{{opacity:1}},{g6:.3f}); tl.fromTo("#t_gc",{{scale:1.5}},{{scale:1,duration:0.2,ease:"back.out(2)",immediateRender:false}},{g6:.3f});')
pop('#t_h3', at(3, 0.02), frm=1.5, dx=40); pop('#t_h4', at(3, 0.5), frm=1.8, dr=5); sfx('impact-bass-2.mp3', at(3, 0.5), 0.5, 2.5)
grow('#t_hb1', g6 + 0.1, 0.35); slide('#t_hb1l', g6 + 0.2, dx=-20); pop('#t_hb1n', g6 + 0.4, frm=2)
pop('#t_hb2', g6 + 0.5, frm=1.2); slide('#t_hb2l', g6 + 0.55, dx=20); pop('#t_hb2n', g6 + 0.7, frm=2); sfx('key-press.mp3', g6 + 0.7, 0.6, 0.5)
zoom('#s1c', g6 + 0.3, 1.06, '50% 70%', T1 - g6 - 0.45)

# ---------------------------------------------------------------- S2 result card: style A scorer ladder (s[4] - s[5])
T0, T1 = s[4], s[5]
LAD = [("2'", 'MBAPPÉ', 'R', '0–1'), ("4'", 'DIOMANDE', 'R', '0–2'), ("13'", 'ØDEGAARD', 'A', '1–2'),
       ("19'", 'MBAPPÉ', 'R', '1–3'), ('1H', 'GYÖKERES', 'A', '2–3'), ("45+3'", 'BELLINGHAM', 'R', '2–4')]
h = f'''<div class="paper lab" id="r_ft" style="left:230px;top:208px;font-size:40px">FULL TIME · EMIRATES STADIUM</div>
{tile('ARS', 180, 'r_ta', 'left:60px;top:300px')}{tile('RMA', 180, 'r_tr', 'left:840px;top:300px')}
<div class="flap" id="r_fa" style="left:270px;top:280px;width:220px;height:240px;font-size:290px;line-height:250px"><span>2</span></div>
<div class="lg" id="r_dash" style="left:494px;top:300px;font-size:200px;width:92px;text-align:center">–</div>
<div class="flap fy" id="r_fr" style="left:590px;top:280px;width:220px;height:240px;font-size:290px;line-height:250px"><span>4</span></div>
'''
for k, (m, n, tm, sc_) in enumerate(LAD):
    y = 560 + k * 102; x = 380 if tm == 'R' else 60
    h += (f'<div class="strip {"sm" if tm == "R" else "sa"}" id="r_s{k}" style="left:{x}px;top:{y}px"><b>{m}</b><span>{n}</span><i>{sc_}</i></div>')
h += f'''<div class="panel" id="r_pan" style="left:50px;top:1190px;width:980px;height:196px"></div>
{tile('RMA', 120, 'r_t2', 'left:74px;top:1228px')}
<div class="lg" id="r_66" style="left:216px;top:1204px;font-size:84px">6 WINS · 18 PTS</div>
''' + ''.join(f'<div class="w" id="r_w{k}" style="left:{218 + k * 62}px;top:1304px">W</div>' for k in range(6)) + f'''
<div class="stamp" id="r_thr" style="left:672px;top:1200px">FIRST CLUB<br>THROUGH</div>'''
scene('s2', T0, T1, h)
t = T0; sfx('whoosh.mp3', t - 0.2, 0.35, 0.57)
pop('#r_ft', t + 0.02, frm=1.4, rot=-2, dy=-20)
pop('#r_ta', t + 0.05, frm=1.6, dr=-10); pop('#r_fa', at(4, 0.1), frm=2, d=0.14); sfx('impact-bass-1.mp3', at(4, 0.1), 0.45, 2.1)
slide('#r_dash', at(4, 0.14), dy=-20)
pop('#r_tr', at(4, 0.16), frm=1.6, dr=10); pop('#r_fr', at(4, 0.3), frm=2.2, d=0.14); sfx('impact-bass-2.mp3', at(4, 0.3), 0.55, 2.5); shake('#s2c', at(4, 0.3) + 0.03)
for k, (m, n, tm, sc_) in enumerate(LAD):
    tk = t + 0.35 + k * 0.24
    pop(f'#r_s{k}', tk, frm=1.25, rot=(-1.2 if k % 2 else 1.0), dx=(160 if tm == 'R' else -160), d=0.18); sfx('pop.mp3' if k % 2 else 'key-press.mp3', tk, 0.5, 0.5)
zoom('#s2c', t + 0.4, 1.05, '50% 45%', 1.6)
tm6 = at(4, 0.44)
zoom('#s2c', tm6 - 0.2, 1.0, '50% 50%', 0.3)
grow('#r_pan', tm6 - 0.1, 0.25); pop('#r_t2', tm6, frm=1.6, dr=-8); pop('#r_66', at(4, 0.5), frm=1.5, dx=40); sfx('impact-bass-1.mp3', at(4, 0.5), 0.4, 2.1)
for k in range(6):
    tk = at(4, 0.52) + k * 0.13; pop(f'#r_w{k}', tk, frm=2.4, d=0.12); sfx('key-press.mp3', tk, 0.5, 0.5)
tt = at(4, 0.8)
pop('#r_thr', tt, frm=2.6, rot=-7, dr=10, d=0.14); sfx('impact-bass-2.mp3', tt, 0.6, 2.5); shake('#s2c', tt + 0.03)
zoom('#s2c', tt, 1.07, '60% 68%', T1 - tt - 0.2)
J(f'tl.to("#r_thr",{{rotation:-4,duration:{T1 - tt - 0.3:.2f},ease:"sine.inOut"}},{tt + 0.2:.3f});')

# ---------------------------------------------------------------- S3 Liverpool 1-2 Porto (s[5] - s[6])
T0, T1 = s[5], s[6]
h = f'''<div class="strap" style="top:212px">ANFIELD · WEDNESDAY 9 DECEMBER</div>
{tile('LIV', 200, 'l_ta', 'left:60px;top:300px')}{tile('POR', 200, 'l_tp', 'left:820px;top:300px')}
<div class="lg" id="l_na" style="left:40px;top:514px;width:240px;text-align:center;font-size:64px">LIVERPOOL</div>
<div class="lg" id="l_np" style="left:800px;top:514px;width:240px;text-align:center;font-size:64px">PORTO</div>
{flap('l_fa', 286, 286, 212, 280, 320, '1')}<div class="lg" id="l_dash" style="left:494px;top:330px;font-size:200px;width:92px;text-align:center">–</div>{flap('l_fp', 582, 286, 212, 280, 320, '012')}
<div class="lg y" id="l_led" style="left:50px;top:640px;width:980px;text-align:center;font-size:190px">LIVERPOOL LED</div>
<div class="red" id="l_lost" style="left:190px;top:646px;width:700px;height:190px"><span class="lg" style="font-size:176px">LOST 2–1</span></div>
<div class="dash" style="left:50px;top:900px;width:296px;height:160px"></div><div class="dash" style="left:392px;top:900px;width:296px;height:160px"></div><div class="dash" style="left:734px;top:900px;width:296px;height:160px"></div>
<div class="step s1" id="l_s1" style="left:50px;top:900px"><small>AHEAD</small>1–0</div>
<div class="lg dim" id="l_a1" style="left:330px;top:930px;font-size:110px">›</div>
<div class="step s2" id="l_s2" style="left:392px;top:900px"><small>LATE GOAL</small>1–1</div>
<div class="lg dim" id="l_a2" style="left:672px;top:930px;font-size:110px">›</div>
<div class="step s3" id="l_s3" style="left:734px;top:900px"><small>LATE GOAL</small>1–2</div>
<div class="tr" id="l_row" style="left:50px;top:1222px"><b>7</b>{tile('LIV', 76)}<span class="nm">LIVERPOOL</span><span class="pb" id="l_pb" style="width:{12 * 20}px"></span><em>12</em></div>
<div class="mono dim" id="l_rl" style="left:52px;top:1330px;font-size:32px">LEAGUE PHASE TABLE · AFTER 6 OF 8 GAMES</div>
<div class="lg y" id="l_7" style="left:60px;top:1092px;font-size:110px">NOW 7TH</div><div class="lg" id="l_12" style="left:400px;top:1092px;font-size:110px">· 12 POINTS</div>'''
scene('s3', T0, T1, h)
t = T0; sfx('whoosh-cinematic.mp3', t - 0.2, 0.4, 1.0)
pop('#l_ta', t + 0.02, frm=1.7, dr=-10); pop('#l_tp', t + 0.1, frm=1.7, dr=10); slide('#l_na', t + 0.15, dy=-20); slide('#l_np', t + 0.2, dy=-20)
pop('#l_fa', t + 0.06, frm=1.8, d=0.14); pop('#l_fp', t + 0.12, frm=1.8, d=0.14); slide('#l_dash', t + 0.1, dy=-20)
sfx('impact-bass-1.mp3', t + 0.06, 0.45, 2.1)
slide('#l_row', t + 0.45, dx=-200, d=0.25); grow('#l_pb', t + 0.6, 0.6); slide('#l_rl', t + 0.7, dy=20)
pop('#l_led', at(5, 0.1), frm=1.6, dr=-4); pop('#l_s1', at(5, 0.16), frm=1.5, dy=30)
zoom('#s3c', t + 0.3, 1.05, '30% 35%', 1.0)
tl1 = at(5, 0.42)
zoom('#s3c', tl1 - 0.2, 1.0, '50% 50%', 0.25)
hide('#l_led', tl1); pop('#l_lost', tl1, frm=2.2, rot=-3, dr=8, d=0.14); sfx('impact-bass-2.mp3', tl1, 0.55, 2.5); shake('#s3c', tl1 + 0.03)
flip('l_fp', 1, tl1 + 0.02); slide('#l_a1', tl1 + 0.05, dx=-20); pop('#l_s2', tl1 + 0.1, frm=1.5, dy=30)
tl2 = at(5, 0.6)
flip('l_fp', 2, tl2); slide('#l_a2', tl2, dx=-20); pop('#l_s3', tl2 + 0.05, frm=1.7, dy=30); sfx('impact-bass-1.mp3', tl2, 0.45, 2.1)
J(f'tl.to("#l_fp",{{color:"{Y}",duration:0.1}},{tl2:.3f});')
tl3 = at(5, 0.74)
pulse('#l_s2', tl3, 1.1); pulse('#l_s3', tl3 + 0.22, 1.12); sfx('pop.mp3', tl3, 0.5, 0.7); sfx('pop.mp3', tl3 + 0.22, 0.5, 0.7)
pop('#l_7', tl3 + 0.1, frm=1.6, dx=-40); slide('#l_12', tl3 + 0.3, dx=30)
pulse('#l_row', tl3 + 0.1, 1.04)
zoom('#s3c', tl3 + 0.1, 1.06, '50% 72%', T1 - tl3 - 0.25)

# ---------------------------------------------------------------- S4 table (s[6] - s[7])
T0, T1 = s[6], s[7]
TABLE = [(1, 'RMA', 'REAL MADRID', 18), (2, 'BAR', 'BARCELONA', 15), (3, 'PSG', 'PARIS SG', 14), (4, 'COM', 'COMO', 13), (5, 'BET', 'REAL BETIS', 13),
         (6, 'BVB', 'DORTMUND', 13), (7, 'LIV', 'LIVERPOOL', 12), (8, 'SCP', 'SPORTING CP', 11), (9, 'ARS', 'ARSENAL', 11)]
h = f'''<div class="strap" style="top:212px">LEAGUE PHASE · AFTER 6 OF 8 GAMES</div>
<div class="lg" id="b_h" style="left:50px;top:256px;width:980px;text-align:center;font-size:150px">THE TOP 8 LINE</div>'''
for pos, code, name, pts in TABLE:
    y = 424 + (pos - 1) * 88 + (56 if pos == 9 else 0)
    cls = 'tr' + (' tr1' if pos == 1 else ' tra' if pos == 9 else '')
    tag = '<u id="b_tag">THROUGH</u>' if pos == 1 else ''
    h += (f'<div class="{cls}" id="b_r{pos}" style="left:50px;top:{y}px"><b>{pos}</b>{tile(code, 68)}<span class="nm">{name}</span>{tag}'
          f'<span class="pb" id="b_p{pos}" style="width:{pts * 17}px"></span><em>{pts}</em></div>')
h += f'''<div class="cutl" id="b_cut" style="left:0;top:{424 + 8 * 88 + 8}px"></div>
<div class="mono y" id="b_cl" style="left:52px;top:{424 + 8 * 88 + 14}px;font-size:30px">TOP 8 LINE</div>
<div class="stamp sr2" id="b_out" style="left:470px;top:1172px">ONE PLACE OUT</div>
<div class="panel" id="b_pan" style="left:50px;top:1290px;width:980px;height:100px"></div>
<div class="lg" id="b_lv" style="left:80px;top:1306px;font-size:62px">LEVEL ON 11 POINTS WITH 8TH</div>
<div class="lg y" id="b_2l" style="left:700px;top:1306px;font-size:62px">· 2 TO PLAY</div>'''
scene('s4', T0, T1, h)
t = T0; sfx('whoosh.mp3', t - 0.2, 0.35, 0.57)
pop('#b_h', t + 0.02, frm=1.4, dy=-20); sfx('impact-bass-1.mp3', t + 0.02, 0.4, 2.1)
for pos in range(1, 9):
    tk = t + 0.08 + (pos - 1) * 0.07
    slide(f'#b_r{pos}', tk, dx=(-240 if pos % 2 else 240), d=0.2); grow(f'#b_p{pos}', tk + 0.15, 0.45)
    if pos % 2: sfx('key-press.mp3', tk, 0.4, 0.5)
pop('#b_tag', t + 0.75, frm=2, dr=-6)
J(f'tl.to("#b_r7",{{scale:1.07,x:14,duration:0.16,ease:"power2.out"}},{at(6, 0.14):.3f}); tl.to("#b_r7",{{scale:1,x:0,duration:0.3,ease:"power2.inOut"}},{at(6, 0.3):.3f});')
J(f'tl.to("#b_r7",{{backgroundColor:"#3a2f12",duration:0.16}},{at(6, 0.14):.3f});'); sfx('pop.mp3', at(6, 0.14), 0.6, 0.7)
zoom('#s4c', at(6, 0.1), 1.06, '50% 55%', 0.4)
ta = at(6, 0.34)
zoom('#s4c', ta - 0.15, 1.0, '50% 50%', 0.25)
pop('#b_r9', ta, frm=1.5, dr=-4, dy=60, d=0.16); grow('#b_p9', ta + 0.15, 0.4); sfx('impact-bass-2.mp3', ta, 0.6, 2.5); shake('#s4c', ta + 0.03)
tc = at(6, 0.56)
grow('#b_cut', tc, 0.4); slide('#b_cl', tc + 0.2, dx=-20); sfx('whoosh.mp3', tc, 0.3, 0.57)
to = at(6, 0.66)
pop('#b_out', to, frm=2.6, rot=-6, dr=10, d=0.14); sfx('impact-bass-1.mp3', to, 0.5, 2.1); shake('#s4c', to + 0.03)
grow('#b_pan', ta + 0.3, 0.25); slide('#b_lv', ta + 0.4, dx=-30); slide('#b_2l', ta + 0.6, dx=30)
zoom('#s4c', to, 1.07, '50% 78%', T1 - to - 0.2)
J(f'tl.to("#b_r9",{{x:8,duration:0.5,yoyo:true,repeat:3,ease:"sine.inOut"}},{ta + 0.3:.3f});')

# ---------------------------------------------------------------- S5 question (s[7] - END); the loop returns to the hook
T0, T1 = s[7], END
h = f'''<div class="strap" style="top:212px">2 GAMES LEFT · YOUR CALL</div>
{tile('ARS', 250, 'q_t', 'left:415px;top:290px')}
<div class="lg" id="q_1" style="left:50px;top:560px;width:980px;text-align:center;font-size:220px">DO ARSENAL</div>
<div class="lg y" id="q_2" style="left:50px;top:780px;width:980px;text-align:center;font-size:172px">MAKE THE TOP 8?</div>
<div class="btn by" id="q_y" style="left:80px;top:990px">YES</div><div class="btn bn" id="q_n" style="left:560px;top:990px">NO</div>
<div class="lg" id="q_c" style="left:50px;top:1236px;width:980px;text-align:center;font-size:104px">COMMENT YES OR NO</div>
<div class="mono dim" id="q_b" style="left:50px;top:1356px;width:980px;text-align:center;font-size:30px">9TH · 11 POINTS · OFFSIDE STORIES</div>'''
scene('s5', T0, T1, h)
t = T0; sfx('whoosh.mp3', t - 0.2, 0.35, 0.57)
pop('#q_t', t + 0.02, frm=1.8, rot=-5, dr=-12); pop('#q_1', t + 0.08, frm=1.5, dy=-20); pop('#q_2', at(7, 0.25), frm=1.7, dr=3)
sfx('impact-bass-1.mp3', t + 0.05, 0.4, 2.1); sfx('impact-bass-2.mp3', at(7, 0.25), 0.45, 2.5)
ty, tn = at(7, 0.45), at(7, 0.72)
pop('#q_y', ty, frm=1.9, rot=-3, dr=-8, d=0.14); sfx('pop.mp3', ty, 0.6, 0.7)
pop('#q_n', tn, frm=1.9, rot=3, dr=8, d=0.14); sfx('pop.mp3', tn, 0.6, 0.7)
slide('#q_c', tn + 0.2, dy=20); slide('#q_b', tn + 0.35, dy=20)
k = 0; tk = tn + 0.35
while tk < END - 0.3:
    pulse('#q_y' if k % 2 == 0 else '#q_n', tk, 1.1, 0.16); k += 1; tk += 0.36
J(f'tl.to("#q_t",{{rotation:5,duration:0.9,yoyo:true,repeat:{int((END - T0) / 0.9)},ease:"sine.inOut"}},{t + 0.4:.3f});')
zoom('#s5c', t + 0.3, 1.05, '50% 45%', END - t - 0.35)

# ---------------------------------------------------------------- captions (band y 1452-1590, above the bottom 15%)
C = [(0, 0.0, 'Arsenal conceded 4 goals'), (0, 0.46, 'in 5 Champions League games.'),
     (1, 0.0, 'Then 4'), (1, 0.38, 'in 45 minutes.'),
     (2, 0.0, 'Real Madrid led 2-0'), (2, 0.36, 'after four minutes.'), (2, 0.6, 'Mbappé,'), (2, 0.76, 'then Diomande.'),
     (3, 0.0, 'Six goals,'), (3, 0.36, 'all of them before half-time.'),
     (4, 0.0, 'Arsenal 2,'), (4, 0.16, 'Real Madrid 4.'), (4, 0.42, 'Madrid: six wins from six,'), (4, 0.74, 'and first club through.'),
     (5, 0.0, 'Liverpool led Porto,'), (5, 0.4, 'then lost 2-1'), (5, 0.68, 'to two late goals.'),
     (6, 0.0, 'Liverpool are 7th.'), (6, 0.3, 'Arsenal are 9th,'), (6, 0.56, 'one place outside the top eight.'),
     (7, 0.0, 'Do Arsenal make it?'), (7, 0.56, 'Yes or no.')]
caps = ''
for k, (i, f, txt) in enumerate(C):
    t0 = at(i, f); t1 = (at(*C[k + 1][:2]) - (0.05 if C[k + 1][1] == 0 else 0)) if k + 1 < len(C) else END
    caps += f'<div class="cap" id="cp{k}"><span>{txt}</span></div>'
    J(f'gsap.set("#cp{k}",{{opacity:0}}); tl.set("#cp{k}",{{opacity:1}},{t0:.3f}); tl.fromTo("#cp{k} span",{{scale:0.86,y:10}},{{scale:1,y:0,duration:0.12,ease:"back.out(2)",immediateRender:false}},{t0:.3f}); tl.set("#cp{k}",{{opacity:0}},{t1:.3f});')

# ---------------------------------------------------------------- background + bottom band (decorative, always moving)
bg = ('<div class="slash" id="sl1" style="left:-260px;top:420px"></div><div class="slash s2" id="sl2" style="left:480px;top:1150px"></div>'
      '<div class="grid" id="grid"></div>'
      '<div class="band" id="band"><div class="mq" id="mq">' + ('OFFSIDE STORIES <i>/</i> MATCHDAY 6 <i>/</i> ' * 8) + '</div>'
      '<div class="eq">' + ''.join(f'<span id="eq{k}" style="left:{k * 36}px"></span>' for k in range(30)) + '</div></div>')
J(f'tl.fromTo("#sl1",{{x:-120}},{{x:260,duration:{END},ease:"none"}},0); tl.fromTo("#sl2",{{x:160}},{{x:-240,duration:{END},ease:"none"}},0);')
J(f'tl.fromTo("#grid",{{y:0}},{{y:-240,duration:{END},ease:"none"}},0); tl.fromTo("#mq",{{x:0}},{{x:-{round(END * 42)},duration:{END},ease:"none"}},0);')
for k in range(30):
    d = 0.32 + (k * 7 % 5) * 0.07
    J(f'tl.fromTo("#eq{k}",{{scaleY:{0.25 + (k * 3 % 4) * 0.12:.2f}}},{{scaleY:{0.7 + (k * 5 % 4) * 0.1:.2f},duration:{d:.2f},yoyo:true,repeat:{int(END / d)},ease:"sine.inOut"}},0);')

# ---------------------------------------------------------------- write
CSS = open('video.css').read()
clips = ''.join(f'<div id="{i}" class="clip scene" data-start="{t0:.3f}" data-duration="{d:.3f}" data-track-index="{1 + n % 2}" data-track-kind="graphics">{h}</div>\n'
                for n, (i, t0, d, h) in enumerate(SC))
aud = f'<audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="{END}" data-track-index="10" data-volume="1"></audio>\n'
AUD.sort(key=lambda a: a[1])
for n, (f, t, v, d) in enumerate(AUD):
    d = min(d, END - t)
    if d > 0.05: aud += f'<audio id="x{n}" class="clip" src="assets/sfx/{f}" data-start="{t:.3f}" data-duration="{d:.3f}" data-track-index="{20 + n % 6}" data-volume="{v}"></audio>\n'
HELP = '''
const tl = gsap.timeline({ paused: true });
function pop(sel,t,o){ gsap.set(sel,{opacity:0,rotation:o.rot||0}); tl.set(sel,{opacity:1},t);
  tl.fromTo(sel,{scale:o.frm,rotation:(o.rot||0)+(o.dr||0),x:o.dx||0,y:o.dy||0},{scale:1,rotation:o.rot||0,x:0,y:0,duration:o.d,ease:"back.out(1.8)",immediateRender:false},t); }
function slide(sel,t,dx,dy,d){ gsap.set(sel,{opacity:0}); tl.set(sel,{opacity:1},t); tl.fromTo(sel,{x:dx,y:dy},{x:0,y:0,duration:d,ease:"power3.out",immediateRender:false},t); }
function grow(sel,t,d,to){ const v=document.querySelector(sel).classList.contains("stem"); gsap.set(sel, v?{scaleY:0}:{scaleX:0,transformOrigin:"0% 50%"}); tl.to(sel, v?{scaleY:1,duration:d,ease:"power2.out"}:{scaleX:to,duration:d,ease:"power3.out"},t); }
'''
html = f'''<!doctype html>
<html lang="en"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
{CSS}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div id="bg" class="clip" data-start="0" data-duration="{END}" data-track-index="0" data-track-kind="graphics" data-layout-ignore aria-hidden="true">{bg}</div>
{clips}<div id="caps" class="clip" data-start="0" data-duration="{END}" data-track-index="5" data-track-kind="captions">{caps}</div>
{aud}</div>
<script>
{HELP}
{chr(10).join(js)}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script>
</body></html>'''
open('index.html', 'w').write(html)
print('END', END, 'scenes', [(i, round(t0, 2)) for i, t0, d, h in SC], 'sfx', len(AUD))
