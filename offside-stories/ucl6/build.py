"""UCL-6 Reel v2: Champions League Matchday 6 recap, style C "data broadcast" + style A scorer ladder as the result card.
Cue times from vo/script.json (gen_vo.py). Facts: FACTS.md section 8 (only facts with 2 sources are on screen or spoken).
Run: python3 gen_vo.py && python3 build.py && python3 make_bed.py, then render body.mp4 and ./mix.sh.
No real crests (text tiles in club colours for every club), no photos, no footage.
Carried elements: the flip scoreboard lives on its own layer from frame 0 to the table (hook -> timeline -> result -> Liverpool);
the three table rows under the Liverpool beat travel into the table; the Arsenal tile travels from its row into the question.
Rolling numbers use the registry component compositions/components/number-wheel.html (same strip technique for the flaps)."""
import json, re, numpy as np, soundfile as sf
S = json.load(open('vo/script.json'))
s = [d['start'] for d in S]; e = [d['start'] + d['dur'] for d in S]
END = round(e[-1] + 1.0, 2)
json.dump(dict(s=s, e=e, END=END), open('vo/times.json', 'w'))
sr = 24000; vo = np.zeros(int(END * sr))
for i, x in enumerate(S):
    a, _ = sf.read(f'vo/p{i:03d}.wav'); k = int(x['start'] * sr); vo[k:k + len(a)] = a[:len(vo) - k]
sf.write('assets/audio/vo.wav', vo, sr)
def at(i, f): return round(s[i] + S[i]['dur'] * f, 3)

Y, R, CR, INK = '#F2C200', '#D7261E', '#F1ECE0', '#151312'
CLUB = dict(ARS=('#EF0107', '#fff', '#fff'), RMA=('#fff', '#1b2a5c', '#D9B44A'), LIV=('#C8102E', '#fff', '#fff'), POR=('#00428C', '#fff', '#fff'),
            BAR=('#A50044', '#fff', '#004D98'), PSG=('#004170', '#fff', '#DA291C'), COM=('#1c3f94', '#fff', '#fff'), BET=('#0BB363', '#fff', '#fff'),
            BVB=('#FDE100', '#111', '#111'), SCP=('#008057', '#fff', '#fff'))
def tile(code, size, id_='', extra=''):
    bg, fg, bd = CLUB[code]
    return (f'<div {f"id={id_!r}" if id_ else ""} class="tile" style="width:{size}px;height:{size}px;font-size:{round(size * .5)}px;'
            f'background:{bg};color:{fg};border:{max(4, round(size * .05))}px solid {bd};{extra}">{code}</div>')
def flap(id_, x, y, w, h, fs, vals, cls=''):
    return (f'<div class="flap {cls}" id="{id_}" data-h="{h}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;font-size:{fs}px;line-height:{round(h * 1.04)}px">'
            f'<div class="st">' + ''.join(f'<span style="height:{h}px">{v}</span>' for v in vals) + '</div></div>')
def wheel(id_, val, style): return f'<span class="lg hf-number-wheel" id="{id_}" data-value="{val}" style="{style}"></span>'

SC, js, AUD = [], [], []
def sfx(f, t, v, d): AUD.append((f, max(0, t), v, d))
def J(x): js.append(x)
def pop(sel, t, frm=1.7, rot=0, dr=0, dx=0, dy=0, d=0.16): J(f'pop("{sel}",{t:.3f},{{frm:{frm},rot:{rot},dr:{dr},dx:{dx},dy:{dy},d:{d}}});')
def slide(sel, t, dx=0, dy=0, d=0.22): J(f'slide("{sel}",{t:.3f},{dx},{dy},{d});')
def grow(sel, t, d=0.4, to=1): J(f'grow("{sel}",{t:.3f},{d},{to});')
def roll(id_, idx, t, d=0.3, ease='back.out(1.4)'): J(f'roll("{id_}",{idx},{t:.3f},{d},"{ease}");')
def spin(sel, t, d=0.9): J(f'spin("{sel}",{t:.3f},{d});')
def pulse(sel, t, sc=1.12, d=0.14): J(f'tl.to("{sel}",{{scale:{sc},duration:{d},yoyo:true,repeat:1,ease:"power2.out"}},{t:.3f});')
def shake(cam, t): J(f'tl.fromTo("{cam}",{{x:0}},{{x:10,duration:0.035,yoyo:true,repeat:5,ease:"none",immediateRender:false}},{t:.3f});')
def zoom(cam, t, sc, org, d):
    sc = round(1 + (sc - 1) * 0.45, 3); J(f'tl.to("{cam}",{{scale:{sc},transformOrigin:"{org}",duration:{d:.2f},ease:"power1.inOut"}},{t:.3f});')
def show(sel, t): J(f'tl.set("{sel}",{{opacity:1}},{t:.3f});')
def hide(sel, t): J(f'tl.set("{sel}",{{opacity:0}},{t:.3f});')
def fade(sel, t, o, d=0.2): J(f'tl.to("{sel}",{{opacity:{o},duration:{d},ease:"none"}},{t:.3f});')
XT = 0.28  # outgoing scene overlaps the next one by this long while it leaves
def scene(id_, t0, t1, html, out=(0, -160)):
    last = t1 >= END
    SC.append((id_, t0, (t1 - t0) + (0 if last else XT), f'<div class="drift" id="{id_}d"><div class="cam" id="{id_}c"><div class="out" id="{id_}o">{html}</div></div></div>'))
    J(f'tl.fromTo("#{id_}d",{{scale:1}},{{scale:1.035,duration:{t1 - t0:.2f},ease:"none"}},{t0:.3f});')
    if not last and out: J(f'tl.to("#{id_}o",{{x:{out[0]},y:{out[1]},opacity:0,duration:0.2,ease:"power1.in"}},{t1 - 0.1:.3f});')

# ================================================================ scoreboard layer (0 -> table), carried across four beats
SB_END = s[6] + XT
sb = f'''<div id="sbw"><div id="sbi">
<div class="sbt" id="sb_a1" style="left:60px;top:300px">{tile('ARS', 170)}</div><div class="sbt" id="sb_a2" style="left:60px;top:300px">{tile('LIV', 170)}</div>
<div class="sbt" id="sb_b1" style="left:850px;top:300px">{tile('RMA', 170)}</div><div class="sbt" id="sb_b2" style="left:850px;top:300px">{tile('POR', 170)}</div>
<div class="lg sbn" id="sb_n1" style="left:25px;top:488px">ARSENAL</div><div class="lg sbn" id="sb_n2" style="left:25px;top:488px">LIVERPOOL</div>
<div class="lg sbn" id="sb_m1" style="left:815px;top:488px">REAL MADRID</div><div class="lg sbn" id="sb_m2" style="left:815px;top:488px">PORTO</div>
{flap('sb_l', 268, 268, 212, 262, 300, '012')}<div class="lg" id="sb_dash" style="position:absolute;left:494px;top:300px;font-size:200px;width:92px;text-align:center">–</div>{flap('sb_r', 600, 268, 212, 262, 300, '01234')}
</div></div>'''
HOOKY = 906  # the scoreboard sits in the lower half during the hook, then flies to the top
J(f'gsap.set("#sbw",{{y:{HOOKY},scale:0.9,transformOrigin:"50% 268px"}}); gsap.set("#sb_a2,#sb_b2,#sb_n2,#sb_m2",{{opacity:0}});')
# frame 0: both flaps are already rolling towards 2-4
J('tl.fromTo("#sbi",{y:70,scale:1.08,transformOrigin:"50% 400px"},{y:0,scale:1,duration:0.5,ease:"back.out(1.5)"},0);')
J('tl.fromTo("#sb_a1",{rotation:-16,scale:1.3},{rotation:0,scale:1,duration:0.45,ease:"back.out(2)"},0); tl.fromTo("#sb_b1",{rotation:16,scale:1.3},{rotation:0,scale:1,duration:0.45,ease:"back.out(2)"},0.06);')
roll('sb_l', 2, 0.0, 0.7, 'power2.out'); roll('sb_r', 4, 0.0, 0.95, 'power2.out')
sfx('key-press.mp3', 0.3, 0.4, 0.5); sfx('key-press.mp3', 0.6, 0.4, 0.5); sfx('key-press.mp3', 0.9, 0.45, 0.5)
def sb_swap(t, a, b):  # tile flips to the next match
    for o, n in ((f'#sb_{a}1', f'#sb_{a}2'), (f'#sb_{b}1', f'#sb_{b}2')):
        J(f'tl.to("{o}",{{scaleX:0,duration:0.12,ease:"power2.in"}},{t:.3f}); tl.set("{o}",{{opacity:0}},{t + 0.12:.3f}); tl.set("{n}",{{opacity:1}},{t + 0.12:.3f}); tl.fromTo("{n}",{{scaleX:0}},{{scaleX:1,duration:0.2,ease:"back.out(2.5)",immediateRender:false}},{t + 0.12:.3f});')

# ================================================================ S0 hook (0 - s[2])
T0, T1 = 0, s[2]
h = f'''<div class="strap" id="h_strap" style="top:212px">CHAMPIONS LEAGUE · MATCHDAY 6</div>
{tile('ARS', 128, 'h_tile', 'left:56px;top:272px;z-index:3')}
<div class="lg" id="h_w1" style="left:206px;top:274px;font-size:130px;z-index:3">ARSENAL</div>
<div class="lg" id="h_w2" style="left:572px;top:274px;font-size:130px;z-index:3">CONCEDED</div>
<div class="panel" id="h_pan" style="left:50px;top:422px;width:450px;height:598px"></div>
<div class="lg y" id="h_four" style="left:50px;top:404px;width:450px;text-align:center;font-size:820px;line-height:640px">4</div>
<div class="lg" id="h_goals" style="left:540px;top:424px;font-size:226px">GOALS</div>
<div class="lg y" id="h_in5" style="left:540px;top:646px;font-size:150px">IN 5 GAMES</div>
<div class="red" id="h_then" style="left:536px;top:806px;width:494px;height:106px"><span class="lg" style="font-size:108px">THEN 4</span></div>
<div class="red" id="h_in45" style="left:536px;top:912px;width:494px;height:108px"><span class="lg" style="font-size:108px">IN 45 MIN</span></div>
<div class="bar track" style="left:50px;top:1046px;width:980px;height:56px"></div>
<div class="bar cr" id="h_b1" style="left:50px;top:1046px;width:980px;height:56px"></div>
<div class="mono ink" id="h_b1l" style="left:66px;top:1058px;font-size:30px">FIRST 5 GAMES · MINUTES</div>
{wheel('h_b1n', 450, 'left:920px;top:1047px;font-size:58px;color:#151312')}
<div class="bar track" style="left:50px;top:1110px;width:980px;height:56px"></div>
<div class="bar yb" id="h_b2" style="left:50px;top:1110px;width:98px;height:56px"></div>
<div class="bar yb" id="h_b2x" style="left:50px;top:1110px;width:980px;height:56px"></div>
{wheel('h_b2n', 45, 'left:164px;top:1111px;font-size:58px;color:#F2C200')}
<div class="mono y" id="h_b2l" style="left:240px;top:1122px;font-size:30px">MINUTES v REAL MADRID</div>
<div class="mono ink" id="h_b2xl" style="left:480px;top:1122px;font-size:30px">45 MINUTES v REAL MADRID</div>
''' + ''.join(f'<div class="tick" id="h_t{k}" style="left:{50 + round(m / 48 * 940) + 20}px;top:1098px"></div>' for k, m in enumerate((2, 4, 19, 48)))
scene('s0', T0, T1, h)
J('tl.fromTo("#h_four",{scale:1.25,rotation:-4,transformOrigin:"50% 70%"},{scale:1,rotation:0,duration:0.5,ease:"back.out(1.6)"},0);')
J('tl.fromTo("#h_pan",{scaleY:0.2,transformOrigin:"50% 0%"},{scaleY:1,duration:0.4,ease:"power3.out"},0);')
J('tl.fromTo("#h_tile",{scale:1.4,rotation:-12},{scale:1,rotation:-4,duration:0.3,ease:"back.out(2)"},0);')
J('tl.fromTo("#h_w1",{x:90},{x:0,duration:0.28,ease:"power3.out"},0); tl.fromTo("#h_strap",{x:-60},{x:0,duration:0.4,ease:"power2.out"},0);')
J('tl.fromTo("#h_goals",{x:120,scale:1.15,transformOrigin:"0% 50%"},{x:0,scale:1,duration:0.4,ease:"back.out(1.6)"},0);')
J('tl.fromTo("#h_b1",{scaleX:0.12,transformOrigin:"0% 50%"},{scaleX:1,duration:1.05,ease:"power2.out"},0); tl.fromTo("#h_b1l",{x:-30},{x:0,duration:0.4,ease:"power2.out"},0);')
spin('#h_b1n', 0.0, 1.05)
sfx('impact-bass-2.mp3', 0.0, 0.5, 2.5); shake('#s0c', 0.12)
pop('#h_w2', 0.22, frm=1.5, dy=-20); sfx('pop.mp3', 0.22, 0.45, 0.7)
pop('#h_in5', 0.66, frm=1.5, dx=40); sfx('pop.mp3', 0.66, 0.45, 0.7)
pop('#h_then', 1.15, frm=2.0, rot=-3, dr=8, d=0.14); sfx('impact-bass-1.mp3', 1.15, 0.5, 2.1); shake('#s0c', 1.2)
pop('#h_in45', 1.4, frm=2.0, rot=-3, dr=-8, d=0.14); sfx('impact-bass-2.mp3', 1.4, 0.45, 2.5); shake('#s0c', 1.45)
grow('#h_b2', 1.2, 0.25); J('gsap.set("#h_b2n",{opacity:0});'); show('#h_b2n', 1.2); spin('#h_b2n', 1.2, 0.5); slide('#h_b2l', 1.4, dx=-20)
J('gsap.set("#h_b2x",{opacity:0,scaleX:0.1,transformOrigin:"0% 50%"}); gsap.set("#h_b2xl",{opacity:0}); gsap.set(".tick",{opacity:0,scale:0});')
J('tl.to("#h_four",{rotation:3,duration:1.1,yoyo:true,repeat:1,ease:"sine.inOut"},0.7);')
pulse('#h_in5', at(0, 0.52), 1.08); pulse('#h_b1', at(0, 0.6), 1.02); pulse('#sb_l', at(0, 0.3), 1.06); pulse('#sb_r', at(0, 0.8), 1.06)
zoom('#s0c', 1.9, 1.05, '50% 40%', 1.6)
t = s[1]
zoom('#s0c', t - 0.15, 1.0, '50% 50%', 0.3); sfx('whoosh.mp3', t - 0.2, 0.35, 0.57)
J(f'tl.to("#h_four",{{color:"{R}",scale:1.12,duration:0.18,ease:"power2.out"}},{t:.3f}); tl.to("#h_four",{{scale:1,duration:0.3,ease:"back.out(2)"}},{t + 0.18:.3f});')
pulse('#h_then', t + 0.05, 1.1); pulse('#h_in45', at(1, 0.45), 1.1)
fade('#h_b1', t, 0.25); fade('#h_b1n', t, 0.3); fade('#h_b1l', t, 0.3); fade('#h_in5', t, 0.3)
J(f'tl.set("#h_b2x",{{opacity:1}},{t + 0.1:.3f}); tl.to("#h_b2x",{{scaleX:1,duration:0.45,ease:"power3.out"}},{t + 0.1:.3f});')
hide('#h_b2n', t + 0.1); hide('#h_b2l', t + 0.1); fade('#h_b2xl', t + 0.4, 1, 0.1)
for k in range(4):
    tk = t + 0.5 + k * 0.33
    J(f'tl.to("#h_t{k}",{{opacity:1,scale:1,duration:0.14,ease:"back.out(3)"}},{tk:.3f});'); sfx('key-press.mp3', tk, 0.55, 0.5)
J(f'tl.to("#sb_r .st",{{color:"{Y}",duration:0.15}},{t + 0.5:.3f}); tl.to("#sb_r",{{scale:1.14,duration:0.16,yoyo:true,repeat:1,ease:"power2.out"}},{t + 0.5 + 3 * 0.33:.3f});')
sfx('impact-bass-1.mp3', t, 0.45, 2.1); shake('#s0c', t + 0.05)

# ================================================================ S1 goal timeline (s[2] - s[4])
T0, T1 = s[2], s[4]
# the scoreboard flies up from the hook and rewinds to 0-0
J(f'tl.to("#sbw",{{y:0,scale:1,duration:0.42,ease:"power3.inOut"}},{T0 - 0.08:.3f});')
roll('sb_l', 0, T0 - 0.05, 0.4, 'power2.inOut'); roll('sb_r', 0, T0 - 0.05, 0.4, 'power2.inOut')
J(f'tl.to("#sb_r .st",{{color:"{CR}",duration:0.2}},{T0:.3f});')
X0, XW, BY = 90, 900, 1050
def X(m): return X0 + round(m / 48 * XW)
PINS = [('p1', 2, "MBAPPÉ 2'", 'R', 0), ('p2', 4, "DIOMANDE 4'", 'R', 1), ('p3', 13, "ØDEGAARD 13'", 'A', 0),
        ('p4', 19, "MBAPPÉ 19'", 'R', 0), ('p6', 48, "BELLINGHAM 45+3'", 'R', 1)]
CLK = ["0'", "2'", "4'", "13'", "19'", '››', "45+3'"]
h = f'''<div class="strap" id="t_strap" style="top:212px">FIRST HALF · EMIRATES STADIUM</div>
<div class="reel y" id="t_clk" data-h="250" style="left:50px;top:566px;width:420px;height:250px;font-size:250px;line-height:262px"><div class="st">{''.join(f'<span style="height:250px;font-size:{250 if len(v) < 4 else 170}px">{v}</span>' for v in CLK)}</div></div>
<div class="mono dim" id="t_ml" style="left:50px;top:826px;width:420px;text-align:center;font-size:30px">MATCH CLOCK</div>
<div class="lg" id="t_h1" style="left:500px;top:584px;font-size:122px">REAL MADRID</div>
<div class="lg y" id="t_h2" style="left:500px;top:706px;font-size:150px">2–0 UP</div>
<div class="lg" id="t_h3" style="left:500px;top:584px;font-size:122px">ALL 6 GOALS</div>
<div class="lg y" id="t_h4" style="left:500px;top:716px;font-size:92px">BEFORE HALF-TIME</div>
<div class="bar track" id="t_bar" style="left:{X0}px;top:{BY}px;width:{XW}px;height:26px"></div>
<div class="bar yb" id="t_fill" style="left:{X0}px;top:{BY}px;width:{XW}px;height:26px"></div>
<div class="mono dim" id="t_0" style="left:{X0 - 44}px;top:{BY - 4}px;font-size:28px">0'</div><div class="mono dim" id="t_ht" style="left:{X0 + XW + 10}px;top:{BY - 4}px;font-size:28px">HT</div>
<div class="head" id="t_head" style="left:{X0 - 9}px;top:{BY - 16}px"></div>
'''
for id_, m, lab, team, lv in PINS:
    x = X(m); up = team == 'R'
    ly = (BY - 172 + lv * 80) if up else (BY + 56)
    y0, y1 = (ly + 64, BY) if up else (BY + 26, ly)
    right = x > 800
    h += f'<div class="stem {"sy" if up else "sr"}" id="t_{id_}s" style="left:{x - 3}px;top:{y0}px;height:{y1 - y0}px"></div>'
    h += f'<div class="pin {"py" if up else "pr"}" id="t_{id_}d" style="left:{x - 17}px;top:{BY - 4}px"></div>'
    h += f'<div class="chip {"cy" if up else "crd"}" id="t_{id_}" style="{"right:" + str(1080 - x - 3) if right else "left:" + str(x - 3)}px;top:{ly}px">{lab}</div>'
h += f'''<div class="span" id="t_gs" style="left:{X(19) + 30}px;top:{BY + 34}px;width:{X(45) - X(19) - 60}px"></div>
<div class="chip crd" id="t_p5" style="left:650px;top:{BY + 56}px">GYÖKERES</div>
<div class="mono dim" id="t_p5l" style="left:884px;top:{BY + 76}px;font-size:26px">1ST HALF</div>
<div class="panel" id="t_hp1" style="left:50px;top:1212px;width:640px;height:208px"></div>
<div class="mono" id="t_hl1" style="left:74px;top:1236px;font-size:34px;color:{CR}">1ST HALF GOALS</div>
''' + ''.join(f'<div class="pip" id="t_pip{k}" style="left:{74 + k * 62}px;top:1300px"></div><div class="pip {"on" if tm == "R" else "onr"}" id="t_pipf{k}" style="left:{74 + k * 62}px;top:1300px"></div>'
              for k, tm in enumerate('RRARAR')) + f'''
{flap('t_cnt', 488, 1236, 176, 164, 186, '0123456', 'fy')}
<div class="dash" id="t_hp2" style="left:710px;top:1212px;width:320px;height:208px"></div>
<div class="mono dim" id="t_hl2" style="left:734px;top:1236px;font-size:34px">2ND HALF</div>
<div class="lg dim" id="t_hn2" style="left:734px;top:1272px;width:272px;text-align:center;font-size:150px">0</div>'''
scene('s1', T0, T1, h)
t = T0
sfx('whoosh-cinematic.mp3', t - 0.2, 0.4, 1.0)
slide('#t_strap', t + 0.05, dx=-60); pop('#t_clk', t + 0.15, frm=1.3, dx=-40); slide('#t_ml', t + 0.25, dy=20)
grow('#t_bar', t + 0.15, 0.35); slide('#t_0', t + 0.2, dx=-10); slide('#t_ht', t + 0.4, dx=10); pop('#t_head', t + 0.3, frm=2)
grow('#t_hp1', t + 0.2, 0.3); slide('#t_hl1', t + 0.3, dx=-20); pop('#t_cnt', t + 0.35, frm=1.4)
for k in range(6): pop(f'#t_pip{k}', t + 0.3 + k * 0.05, frm=2, d=0.12)
pop('#t_hp2', t + 0.4, frm=1.15); slide('#t_hl2', t + 0.45, dx=20); pop('#t_hn2', t + 0.5, frm=1.6)
J('gsap.set("#t_fill",{scaleX:0,transformOrigin:"0% 50%"}); gsap.set("#t_h3,#t_h4",{opacity:0}); gsap.set(".pip.on,.pip.onr",{opacity:0,scale:0});')
for id_, m, lab, team, lv in PINS: J(f'gsap.set("#t_{id_}s",{{transformOrigin:"50% {"100%" if team == "R" else "0%"}"}});')
def run(t0, t1, m1):
    J(f'tl.to("#t_fill",{{scaleX:{m1 / 48:.4f},duration:{t1 - t0:.3f},ease:"none"}},{t0:.3f}); tl.to("#t_head",{{x:{m1 / 48 * XW:.1f},duration:{t1 - t0:.3f},ease:"none"}},{t0:.3f});')
NG = [0]
def goal(id_, t, l=None, r=None, big=True, clk=None):
    NG[0] += 1; n = NG[0]
    if id_:  # pin drops from above onto the bar, stem grows, chip slams
        J(f'gsap.set("#t_{id_}d",{{opacity:0}}); tl.set("#t_{id_}d",{{opacity:1}},{t - 0.16:.3f}); tl.fromTo("#t_{id_}d",{{y:-260,scale:1.6}},{{y:0,scale:1,duration:0.16,ease:"power2.in",immediateRender:false}},{t - 0.16:.3f});')
        J(f'tl.fromTo("#t_{id_}d",{{scale:1.9}},{{scale:1,duration:0.25,ease:"back.out(3)",immediateRender:false}},{t:.3f});')
        grow(f'#t_{id_}s', t, 0.12); pop(f'#t_{id_}', t + 0.04, frm=1.7, dy=-14, d=0.16)
    if l is not None: roll('sb_l', l, t, 0.28)
    if r is not None: roll('sb_r', r, t, 0.28)
    if clk is not None: roll('t_clk', clk, t - 0.25, 0.3)
    roll('t_cnt', n, t, 0.28)
    J(f'tl.to("#t_pipf{n - 1}",{{opacity:1,scale:1,duration:0.16,ease:"back.out(3)"}},{t:.3f});')
    sfx('impact-bass-1.mp3' if big else 'pop.mp3', t, 0.45 if big else 0.6, 2.1 if big else 0.7)
g1, g2 = at(2, 0.3), at(2, 0.62)
run(t + 0.3, g1, 2); goal('p1', g1, r=1, clk=1); shake('#s1c', g1)
run(g1 + 0.1, g2, 4); goal('p2', g2, r=2, clk=2); shake('#s1c', g2)
pop('#t_h1', at(2, 0.05), frm=1.4, dx=40); pop('#t_h2', g2 + 0.1, frm=1.9, dr=6); sfx('impact-bass-2.mp3', g2 + 0.1, 0.5, 2.5)
zoom('#s1c', g2 + 0.2, 1.06, '50% 45%', 0.5); zoom('#s1c', at(2, 0.97), 1.0, '50% 50%', 0.25)
t3 = s[3]; g3, g4, g5, g6 = t3 - 0.05, t3 + 0.32, t3 + 0.72, t3 + 1.15
hide('#t_h1', g3 - 0.05); hide('#t_h2', g3 - 0.05)
run(g3 - 0.25, g3, 13); goal('p3', g3, l=1, big=False, clk=3)
run(g3 + 0.05, g4, 19); goal('p4', g4, r=3, big=False, clk=4)
roll('t_clk', 5, g4 + 0.12, 0.2); run(g4 + 0.1, g6, 48)
J(f'tl.to("#t_clk",{{x:14,duration:0.12,yoyo:true,repeat:5,ease:"sine.inOut"}},{g4 + 0.3:.3f});')
grow('#t_gs', g5 - 0.1, 0.15); pop('#t_p5', g5, frm=1.7, dy=14, d=0.16); slide('#t_p5l', g5 + 0.1, dx=-10); goal(None, g5, l=2, big=False)
goal('p6', g6, r=4, clk=6); shake('#s1c', g6)
pop('#t_h3', at(3, 0.02), frm=1.5, dx=40); pop('#t_h4', at(3, 0.5), frm=1.8, dr=5); sfx('impact-bass-2.mp3', at(3, 0.5), 0.5, 2.5)
pulse('#t_cnt', g6 + 0.3, 1.18, 0.16); pulse('#t_hn2', g6 + 0.6, 1.25, 0.16); sfx('key-press.mp3', g6 + 0.6, 0.6, 0.5)
zoom('#s1c', g6 + 0.3, 1.05, '50% 70%', T1 - g6 - 0.45)

# ================================================================ S2 result card: style A scorer ladder (s[4] - s[5])
T0, T1 = s[4], s[5]
LAD = [("2'", 'MBAPPÉ', 'R', '0–1'), ("4'", 'DIOMANDE', 'R', '0–2'), ("13'", 'ØDEGAARD', 'A', '1–2'),
       ("19'", 'MBAPPÉ', 'R', '1–3'), ('1H', 'GYÖKERES', 'A', '2–3'), ("45+3'", 'BELLINGHAM', 'R', '2–4')]
h = f'<div class="paper lab" id="r_ft" style="left:238px;top:204px;font-size:40px">FULL TIME · EMIRATES STADIUM</div>'
for k, (m, n, tm, sc_) in enumerate(LAD):
    y = 560 + k * 113; x = 360 if tm == 'R' else 60
    h += f'<div class="dash slot" id="r_g{k}" style="left:{x}px;top:{y}px;width:660px;height:100px"></div>'
    h += f'<div class="strip {"sm" if tm == "R" else "sa"}" id="r_s{k}" style="left:{x}px;top:{y}px"><b>{m}</b><span>{n}</span><i>{sc_}</i></div>'
h += f'''<div class="panel" id="r_pan" style="left:50px;top:1244px;width:980px;height:176px"></div>
{tile('RMA', 124, 'r_t2', 'left:72px;top:1272px')}
<div class="lg" id="r_66" style="left:220px;top:1258px;font-size:80px">6 WINS FROM 6</div>
''' + ''.join(f'<div class="w wg" id="r_x{k}" style="left:{222 + k * 62}px;top:1346px"></div><div class="w" id="r_w{k}" style="left:{222 + k * 62}px;top:1346px">W</div>' for k in range(6)) + f'''
<div class="stamp" id="r_thr" style="left:672px;top:1250px">FIRST CLUB<br>THROUGH</div>'''
scene('s2', T0, T1, h, out=(0, 160))
t = T0; sfx('whoosh.mp3', t - 0.2, 0.35, 0.57)
pop('#r_ft', t + 0.05, frm=1.5, rot=-2, dy=-30); sfx('impact-bass-1.mp3', t + 0.05, 0.4, 2.1)
pulse('#sb_l', at(4, 0.08), 1.14, 0.14); pulse('#sb_r', at(4, 0.27), 1.16, 0.14); sfx('impact-bass-2.mp3', at(4, 0.27), 0.5, 2.5); shake('#s2c', at(4, 0.27) + 0.03)
J(f'tl.to("#sb_r .st",{{color:"{Y}",duration:0.12}},{at(4, 0.27):.3f});')
for k in range(6): pop(f'#r_g{k}', t + 0.12 + k * 0.04, frm=1.05, d=0.12)
grow('#r_pan', t + 0.2, 0.3); pop('#r_t2', t + 0.35, frm=1.6, dr=-8)
for k in range(6): pop(f'#r_x{k}', t + 0.4 + k * 0.04, frm=1.6, d=0.12)
for k, (m, n, tm, sc_) in enumerate(LAD):
    tk = t + 0.3 + k * 0.22
    pop(f'#r_s{k}', tk, frm=1.3, rot=(-1.2 if k % 2 else 1.0), dx=(260 if tm == 'R' else -260), d=0.2); hide(f'#r_g{k}', tk + 0.1)
    sfx('impact-bass-1.mp3' if tm == 'R' else 'pop.mp3', tk, 0.35 if tm == 'R' else 0.55, 0.9 if tm == 'R' else 0.7)
    J(f'tl.fromTo("#s2c",{{y:0}},{{y:6,duration:0.05,yoyo:true,repeat:1,ease:"none",immediateRender:false}},{tk + 0.12:.3f});')
tm6 = at(4, 0.44)
pop('#r_66', tm6, frm=1.5, dx=40); sfx('impact-bass-1.mp3', tm6, 0.4, 2.1)
for k in range(6):
    tk = at(4, 0.5) + k * 0.13; pop(f'#r_w{k}', tk, frm=2.4, d=0.12); sfx('key-press.mp3', tk, 0.5, 0.5)
tt = at(4, 0.8)
pop('#r_thr', tt, frm=2.6, rot=-7, dr=10, d=0.14); sfx('impact-bass-2.mp3', tt, 0.6, 2.5); shake('#s2c', tt + 0.03)
zoom('#s2c', tt, 1.05, '60% 70%', T1 - tt - 0.2)
J(f'tl.to("#r_thr",{{rotation:-4,duration:{T1 - tt - 0.3:.2f},ease:"sine.inOut"}},{tt + 0.2:.3f});')

# ================================================================ S3 Liverpool 1-2 Porto (s[5] - s[6])
T0, T1 = s[5], s[6]
sb_swap(T0 - 0.05, 'a', 'b')
J(f'tl.set("#sb_n1,#sb_m1",{{opacity:0}},{T0 + 0.07:.3f}); tl.set("#sb_n2,#sb_m2",{{opacity:1}},{T0 + 0.07:.3f});')
roll('sb_l', 1, T0, 0.35, 'power2.inOut'); roll('sb_r', 0, T0, 0.45, 'power2.inOut'); J(f'tl.to("#sb_r .st",{{color:"{CR}",duration:0.2}},{T0:.3f});')
TR3 = [(6, 'BVB', 'DORTMUND', 13), (7, 'LIV', 'LIVERPOOL', 12), (8, 'SCP', 'SPORTING CP', 11)]
RY = [1088, 1198, 1308]
def trow(id_, pos, code, name, pts, y, cls='tr', tag=''):
    return (f'<div class="{cls}" id="{id_}" style="left:50px;top:{y}px"><b>{pos}</b>{tile(code, 68)}<span class="nm">{name}</span>{tag}'
            f'<span class="pb" id="{id_}p" style="width:{pts * 17}px"></span><em>{wheel(id_ + "n", pts, "font-size:68px")}</em></div>')
h = f'''<div class="strap" id="l_strap" style="top:212px">ANFIELD · WEDNESDAY 9 DECEMBER</div>
<div class="lg y" id="l_led" style="left:50px;top:566px;width:980px;text-align:center;font-size:206px">LIVERPOOL LED</div>
<div class="red" id="l_lost" style="left:150px;top:574px;width:780px;height:196px"><span class="lg" style="font-size:186px">LOST 2–1</span></div>
<div class="dash" id="l_d1" style="left:50px;top:806px;width:300px;height:196px"></div><div class="dash" id="l_d2" style="left:390px;top:806px;width:300px;height:196px"></div><div class="dash" id="l_d3" style="left:730px;top:806px;width:300px;height:196px"></div>
<div class="step s1" id="l_s1" style="left:50px;top:806px"><small>AHEAD</small>1–0</div>
<div class="lg dim" id="l_a1" style="left:352px;top:846px;font-size:110px">›</div>
<div class="step s2" id="l_s2" style="left:390px;top:806px"><small>LATE GOAL</small>1–1</div>
<div class="lg dim" id="l_a2" style="left:692px;top:846px;font-size:110px">›</div>
<div class="step s3" id="l_s3" style="left:730px;top:806px"><small>LATE GOAL</small>1–2</div>
<div class="mono dim" id="l_rl" style="left:52px;top:1036px;font-size:30px">LEAGUE PHASE TABLE · AFTER 6 OF 8 GAMES</div>
''' + ''.join(trow(f'l_r{p}', p, c, n, pts, RY[k]) for k, (p, c, n, pts) in enumerate(TR3)) + '<div class="stamp st7" id="l_7" style="left:560px;top:1176px">NOW 7TH</div>'
scene('s3', T0, T1, h, out=None)
t = T0; sfx('whoosh-cinematic.mp3', t - 0.2, 0.4, 1.0)
slide('#l_strap', t + 0.05, dx=-60)
pop('#l_led', t + 0.12, frm=1.5, dr=-4); sfx('impact-bass-1.mp3', t + 0.12, 0.45, 2.1)
for k in (1, 2, 3): pop(f'#l_d{k}', t + 0.15 + k * 0.06, frm=1.1, d=0.12)
pop('#l_s1', at(5, 0.14), frm=1.6, dy=30); sfx('pop.mp3', at(5, 0.14), 0.5, 0.7)
slide('#l_rl', t + 0.3, dy=20)
for k, (p, c, n, pts) in enumerate(TR3):
    slide(f'#l_r{p}', t + 0.3 + k * 0.08, dx=(-240 if k % 2 == 0 else 240), d=0.22); grow(f'#l_r{p}p', t + 0.45 + k * 0.08, 0.5); spin(f'#l_r{p}n', t + 0.45 + k * 0.08, 0.6)
zoom('#s3c', t + 0.3, 1.04, '40% 45%', 1.0)
tl1 = at(5, 0.42)
zoom('#s3c', tl1 - 0.2, 1.0, '50% 50%', 0.25)
hide('#l_led', tl1); pop('#l_lost', tl1, frm=2.2, rot=-3, dr=8, d=0.14); sfx('impact-bass-2.mp3', tl1, 0.55, 2.5); shake('#s3c', tl1 + 0.03)
roll('sb_r', 1, tl1 + 0.02, 0.28); slide('#l_a1', tl1 + 0.05, dx=-20); pop('#l_s2', tl1 + 0.1, frm=1.6, dy=30)
tl2 = at(5, 0.6)
roll('sb_r', 2, tl2, 0.28); slide('#l_a2', tl2, dx=-20); pop('#l_s3', tl2 + 0.05, frm=1.8, dy=30); sfx('impact-bass-1.mp3', tl2, 0.45, 2.1)
J(f'tl.to("#sb_r .st",{{color:"{Y}",duration:0.1}},{tl2:.3f});')
tl3 = at(5, 0.74)
pulse('#l_s2', tl3, 1.1); pulse('#l_s3', tl3 + 0.22, 1.12); sfx('pop.mp3', tl3, 0.5, 0.7); sfx('pop.mp3', tl3 + 0.22, 0.5, 0.7)
J(f'tl.to("#l_r7",{{backgroundColor:"#3a2f12",scale:1.04,duration:0.16,ease:"power2.out"}},{tl3 + 0.3:.3f}); tl.to("#l_r7",{{scale:1,duration:0.25}},{tl3 + 0.5:.3f});')
pop('#l_7', tl3 + 0.32, frm=2.4, rot=-5, dr=10, d=0.14); sfx('impact-bass-1.mp3', tl3 + 0.32, 0.45, 2.1)
# hand-over: everything but the three table rows leaves; the rows stay put until the table scene takes them
J(f'tl.to("#l_strap,#l_lost,#l_d1,#l_d2,#l_d3,#l_s1,#l_s2,#l_s3,#l_a1,#l_a2,#l_rl,#l_7",{{opacity:0,y:-60,duration:0.2,ease:"power2.in"}},{T1 - 0.2:.3f});')
J(f'tl.set("#l_r6,#l_r7,#l_r8",{{opacity:0}},{T1:.3f});')

# ================================================================ S4 table (s[6] - s[7])
T0, T1 = s[6], s[7]
J(f'tl.to("#sbw",{{y:-520,opacity:0,duration:0.26,ease:"power2.in"}},{T0 - 0.06:.3f});')
TABLE = [(1, 'RMA', 'REAL MADRID', 18), (2, 'BAR', 'BARCELONA', 15), (3, 'PSG', 'PARIS SG', 14), (4, 'COM', 'COMO', 13), (5, 'BET', 'REAL BETIS', 13),
         (6, 'BVB', 'DORTMUND', 13), (7, 'LIV', 'LIVERPOOL', 12), (8, 'SCP', 'SPORTING CP', 11), (9, 'ARS', 'ARSENAL', 11)]
RY0, RP = 424, 96
def ry(pos): return RY0 + (pos - 1) * RP
A9 = ry(9) + 58  # Arsenal's resting place below the line
h = f'''<div class="strap" id="b_strap" style="top:212px">LEAGUE PHASE · AFTER 6 OF 8 GAMES</div>
<div class="lg" id="b_h" style="left:50px;top:256px;width:980px;text-align:center;font-size:150px">THE TOP 8 LINE</div>'''
for pos, code, name, pts in TABLE:
    cls = 'tr' + (' tr1' if pos == 1 else ' tra' if pos == 9 else '')
    h += trow(f'b_r{pos}', pos, code, name, pts, ry(pos), cls, '<u id="b_tag">THROUGH</u>' if pos == 1 else '')
h += f'''<div class="cutl" id="b_cut" style="left:0;top:{ry(9) + 10}px"></div>
<div class="mono y" id="b_cl" style="left:52px;top:{ry(9) + 18}px;font-size:28px">TOP 8 LINE</div>
<div class="stamp sr2" id="b_out" style="left:470px;top:{A9 - 6}px">ONE PLACE OUT</div>
<div class="panel" id="b_pan" style="left:50px;top:1356px;width:980px;height:70px"></div>
<div class="lg" id="b_p1" style="left:50px;top:1368px;width:980px;text-align:center;font-size:54px">8 GAMES EACH · 2 STILL TO PLAY</div>
<div class="lg" id="b_p2" style="left:50px;top:1368px;width:980px;text-align:center;font-size:54px">ARSENAL: LEVEL ON 11 POINTS WITH 8TH</div>'''
scene('s4', T0, T1, h, out=None)
t = T0; sfx('whoosh.mp3', t - 0.2, 0.35, 0.57)
slide('#b_strap', t + 0.02, dx=-60); pop('#b_h', t + 0.05, frm=1.4, dy=-20); sfx('impact-bass-1.mp3', t + 0.05, 0.4, 2.1)
for k, pos in enumerate((6, 7, 8)):  # carried from the Liverpool beat: same rows, same place, then they travel to their slots
    J(f'tl.fromTo("#b_r{pos}",{{y:{RY[k] - ry(pos)}}},{{y:0,duration:0.42,ease:"power3.inOut"}},{t + 0.02 + k * 0.03:.3f});')
    spin(f'#b_r{pos}n', 0.0, 0.01)
J(f'gsap.set("#b_r7",{{backgroundColor:"#3a2f12"}});')
for pos in range(1, 6):
    tk = t + 0.1 + (pos - 1) * 0.06
    slide(f'#b_r{pos}', tk, dx=(-260 if pos % 2 else 260), d=0.22); grow(f'#b_r{pos}p', tk + 0.12, 0.5); spin(f'#b_r{pos}n', tk + 0.12, 0.6)
    if pos % 2: sfx('key-press.mp3', tk, 0.4, 0.5)
pop('#b_tag', t + 0.7, frm=2, dr=-6)
grow('#b_pan', t + 0.3, 0.25); slide('#b_p1', t + 0.42, dy=14); J('gsap.set("#b_p2",{opacity:0});')
# Arsenal arrive in the queue right under 8th, dim, within the first half second
J(f'gsap.set("#b_r9",{{opacity:0,backgroundColor:"#1d1a22"}}); tl.set("#b_r9",{{opacity:1}},{t + 0.4:.3f}); tl.fromTo("#b_r9",{{x:260}},{{x:0,duration:0.22,ease:"power3.out",immediateRender:false}},{t + 0.4:.3f});')
grow('#b_r9p', t + 0.55, 0.5); spin('#b_r9n', t + 0.55, 0.6)
J(f'tl.to("#b_r7",{{scale:1.06,x:12,duration:0.16,ease:"power2.out"}},{at(6, 0.12):.3f}); tl.to("#b_r7",{{scale:1,x:0,duration:0.3,ease:"power2.inOut"}},{at(6, 0.28):.3f});'); sfx('pop.mp3', at(6, 0.12), 0.6, 0.7)
ta = at(6, 0.36)
# the beat: the line cuts in under 8th, Arsenal's row turns red and drops below it
grow('#b_cut', ta - 0.22, 0.22); sfx('whoosh.mp3', ta - 0.22, 0.3, 0.57)
J(f'tl.to("#b_r9",{{y:-16,duration:0.14,ease:"power2.out"}},{ta - 0.14:.3f}); tl.to("#b_r9",{{y:58,backgroundColor:"{R}",duration:0.2,ease:"power3.in"}},{ta:.3f});')
J(f'tl.to("#b_r9",{{y:44,duration:0.09,ease:"power2.out"}},{ta + 0.2:.3f}); tl.to("#b_r9",{{y:58,duration:0.12,ease:"power2.in"}},{ta + 0.29:.3f});')
sfx('impact-bass-2.mp3', ta + 0.2, 0.65, 2.5); shake('#s4c', ta + 0.2); slide('#b_cl', ta + 0.1, dx=-20)
J(f'tl.fromTo("#s4c",{{y:0}},{{y:14,duration:0.06,yoyo:true,repeat:1,ease:"none",immediateRender:false}},{ta + 0.2:.3f});')
to = at(6, 0.64)
pop('#b_out', to, frm=2.6, rot=-5, dr=10, d=0.14); sfx('impact-bass-1.mp3', to, 0.5, 2.1); shake('#s4c', to + 0.03)
hide('#b_p1', to + 0.25); pop('#b_p2', to + 0.25, frm=1.3, d=0.14)
zoom('#s4c', to, 1.05, '50% 80%', T1 - to - 0.2)
J(f'tl.to("#b_out",{{rotation:-2,duration:0.5,yoyo:true,repeat:3,ease:"sine.inOut"}},{to + 0.2:.3f});')
# hand-over: rows 1-8 leave, Arsenal's tile becomes the question's tile
J(f'tl.to("#b_strap,#b_h,#b_r1,#b_r2,#b_r3,#b_r4,#b_r5,#b_r6,#b_r7,#b_r8,#b_cut,#b_cl,#b_out,#b_pan,#b_p2",{{opacity:0,y:-80,duration:0.2,stagger:0.008,ease:"power2.in"}},{T1 - 0.2:.3f});')
J(f'tl.to("#b_r9",{{opacity:0,duration:0.12,ease:"none"}},{T1 + 0.06:.3f});')

# ================================================================ S5 question (s[7] - END); the loop returns to the hook
T0, T1 = s[7], END
h = f'''<div class="strap" id="q_strap" style="top:212px">2 GAMES LEFT · YOUR CALL</div>
{tile('ARS', 250, 'q_t', 'left:415px;top:270px')}
<div class="lg" id="q_1" style="left:50px;top:546px;width:980px;text-align:center;font-size:230px">DO ARSENAL</div>
<div class="lg y" id="q_2" style="left:50px;top:770px;width:980px;text-align:center;font-size:172px">MAKE THE TOP 8?</div>
<div class="btn by" id="q_y" style="left:80px;top:968px">YES</div><div class="btn bn" id="q_n" style="left:560px;top:968px">NO</div>
<div class="lg" id="q_c" style="left:50px;top:1216px;width:980px;text-align:center;font-size:118px">COMMENT YES OR NO</div>
<div class="mono dim" id="q_b" style="left:50px;top:1362px;width:980px;text-align:center;font-size:30px">9TH · 11 POINTS · OFFSIDE STORIES</div>'''
scene('s5', T0, T1, h)
t = T0; sfx('whoosh.mp3', t - 0.2, 0.35, 0.57)
# tile travels from Arsenal's table row (centre 176,{A9}+46) to the top
J(f'gsap.set("#q_t",{{opacity:0}}); tl.set("#q_t",{{opacity:1}},{t:.3f}); tl.fromTo("#q_t",{{x:{176 - 540},y:{A9 + 46 - 395},scale:{68 / 250:.3f},rotation:0}},{{x:0,y:0,scale:1,rotation:-5,duration:0.45,ease:"back.out(1.3)",immediateRender:false}},{t:.3f});')
slide('#q_strap', t + 0.1, dx=-60)
pop('#q_1', t + 0.1, frm=1.5, dy=-20); pop('#q_2', at(7, 0.22), frm=1.7, dr=3)
sfx('impact-bass-1.mp3', t + 0.1, 0.4, 2.1); sfx('impact-bass-2.mp3', at(7, 0.22), 0.45, 2.5)
ty, tn = t + 0.3, t + 0.45
pop('#q_y', ty, frm=1.9, rot=-3, dr=-8, d=0.14); sfx('pop.mp3', ty, 0.6, 0.7)
pop('#q_n', tn, frm=1.9, rot=3, dr=8, d=0.14); sfx('pop.mp3', tn, 0.6, 0.7)
slide('#q_c', t + 0.55, dy=20); slide('#q_b', t + 0.7, dy=20)
k = 0; tk = tn + 0.4
while tk < END - 0.3:
    pulse('#q_y' if k % 2 == 0 else '#q_n', tk, 1.1, 0.16); k += 1; tk += 0.36
pulse('#q_y', at(7, 0.6), 1.16, 0.16); pulse('#q_n', at(7, 0.82), 1.16, 0.16)
J(f'tl.to("#q_t",{{rotation:5,duration:0.9,yoyo:true,repeat:{int((END - T0) / 0.9)},ease:"sine.inOut"}},{t + 0.5:.3f});')
zoom('#s5c', t + 0.5, 1.04, '50% 45%', END - t - 0.55)

# ================================================================ captions (band y 1462-1560, above the bottom 15%)
C = [(0, 0.0, 'Arsenal conceded 4 goals'), (0, 0.46, 'in 5 Champions League games.'),
     (1, 0.0, 'Then 4'), (1, 0.38, 'in 45 minutes.'),
     (2, 0.0, 'Real Madrid led 2-0'), (2, 0.58, 'after four minutes.'),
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

# ================================================================ background + bottom band (decorative, always moving)
bg = ('<div class="slash" id="sl1" style="left:-260px;top:420px"></div><div class="slash s2" id="sl2" style="left:480px;top:1150px"></div>'
      '<div class="grid" id="grid"></div>'
      '<div class="band" id="band"><div class="mq" id="mq">' + ('OFFSIDE STORIES <i>/</i> MATCHDAY 6 <i>/</i> ' * 8) + '</div>'
      '<div class="eq">' + ''.join(f'<span id="eq{k}" style="left:{k * 36}px"></span>' for k in range(30)) + '</div></div>')
J(f'tl.fromTo("#sl1",{{x:-120}},{{x:260,duration:{END},ease:"none"}},0); tl.fromTo("#sl2",{{x:160}},{{x:-240,duration:{END},ease:"none"}},0);')
J(f'tl.fromTo("#grid",{{y:0}},{{y:-240,duration:{END},ease:"none"}},0); tl.fromTo("#mq",{{x:0}},{{x:-{round(END * 42)},duration:{END},ease:"none"}},0);')
for k in range(30):
    d = 0.32 + (k * 7 % 5) * 0.07
    J(f'tl.fromTo("#eq{k}",{{scaleY:{0.25 + (k * 3 % 4) * 0.12:.2f}}},{{scaleY:{0.7 + (k * 5 % 4) * 0.1:.2f},duration:{d:.2f},yoyo:true,repeat:{int(END / d)},ease:"sine.inOut"}},0);')

# ================================================================ write
CSS = open('video.css').read()
NW = re.sub(r'<!--.*?-->', '', open('compositions/components/number-wheel.html').read(), flags=re.S)
NW_CSS = re.search(r'<style[^>]*>(.*?)</style>', NW, re.S).group(1); NW_JS = re.search(r'<script>(.*?)</script>', NW, re.S).group(1)
clips = ''.join(f'<div id="{i}" class="clip scene" data-start="{t0:.3f}" data-duration="{d:.3f}" data-track-index="{1 + n % 2}" data-track-kind="graphics">{h}</div>\n'
                for n, (i, t0, d, h) in enumerate(SC))
aud = f'<audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="{END}" data-track-index="10" data-volume="1"></audio>\n'
AUD.sort(key=lambda a: a[1])
for n, (f, t, v, d) in enumerate(AUD):
    d = min(d, END - t)
    if d > 0.05: aud += f'<audio id="x{n}" class="clip" src="assets/sfx/{f}" data-start="{t:.3f}" data-duration="{d:.3f}" data-track-index="{20 + n % 8}" data-volume="{v}"></audio>\n'
HELP = '''
const tl = gsap.timeline({ paused: true });
document.querySelectorAll(".hf-number-wheel,.st").forEach(e=>{e.setAttribute("data-layout-ignore","");});
function pop(sel,t,o){ gsap.set(sel,{opacity:0,rotation:o.rot||0}); tl.set(sel,{opacity:1},t);
  tl.fromTo(sel,{scale:o.frm,rotation:(o.rot||0)+(o.dr||0),x:o.dx||0,y:o.dy||0},{scale:1,rotation:o.rot||0,x:0,y:0,duration:o.d,ease:"back.out(1.8)",immediateRender:false},t); }
function slide(sel,t,dx,dy,d){ gsap.set(sel,{opacity:0}); tl.set(sel,{opacity:1},t); tl.fromTo(sel,{x:dx,y:dy},{x:0,y:0,duration:d,ease:"power3.out",immediateRender:false},t); }
function grow(sel,t,d,to){ const v=document.querySelector(sel).classList.contains("stem"); gsap.set(sel, v?{scaleY:0}:{scaleX:0,transformOrigin:"0% 50%"}); tl.to(sel, v?{scaleY:1,duration:d,ease:"power2.out"}:{scaleX:to,duration:d,ease:"power3.out"},t); }
function roll(id,idx,t,d,ease){ const el=document.getElementById(id); tl.to("#"+id+" .st",{y:-idx*Number(el.dataset.h),duration:d,ease:ease},t); }
function spin(sel,t,d){ tl.to(sel+" .hf-number-wheel-strip",{y:(i,el)=>el.style.getPropertyValue("--hf-number-target-y"),duration:d,ease:"power3.out",stagger:0.06},t); }
'''
html = f'''<!doctype html>
<html lang="en"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
{CSS}
{NW_CSS}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div id="bg" class="clip" data-start="0" data-duration="{END}" data-track-index="0" data-track-kind="graphics" data-layout-ignore aria-hidden="true">{bg}</div>
{clips}<div id="sb" class="clip" data-start="0" data-duration="{SB_END:.3f}" data-track-index="3" data-track-kind="graphics">{sb}</div>
<div id="caps" class="clip" data-start="0" data-duration="{END}" data-track-index="5" data-track-kind="captions">{caps}</div>
{aud}</div>
<script>{NW_JS}</script>
<script>
{HELP}
{chr(10).join(js)}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script>
</body></html>'''
open('index.html', 'w').write(html)
print('END', END, 'scenes', [(i, round(t0, 2)) for i, t0, d, h in SC], 'sfx', len(AUD))
