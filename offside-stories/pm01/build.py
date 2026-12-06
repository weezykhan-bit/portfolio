# PM-00 Match Explained: Chelsea 3-0 Liverpool (PL, 5 Dec 2026). Avatar (owner's v4 + t03 rig) + crests + tactics board.
# Built from t04/build.py. Facts: FACTS.md. Run: python gen_vo.py && python build.py && python make_bed.py
import json, re, numpy as np, soundfile as sf
exec(open('rig.py').read())
S = json.load(open('vo/script.json')); s = [x['start'] for x in S]; e = [x['start'] + x['dur'] for x in S]
END = round(e[-1] + 1.5, 2)
sr = 24000; vo = np.zeros(int(END * sr))
for i, x in enumerate(S):
    a, _ = sf.read(f'vo/p{i:03d}.wav'); k = int(x['start'] * sr); vo[k:k + len(a)] = a
sf.write('assets/audio/vo.wav', vo, sr)
json.dump({'END': END, 's': s, 'e': e}, open('vo/times.json', 'w'))
hop = sr // 15; rms = [float(np.sqrt(np.mean(vo[k:k + hop] ** 2) + 1e-12)) for k in range(0, len(vo), hop)]
thr = max(rms) * 0.12
js = []; html = []; sfx = []
def J(x): js.append(x)
def X(name, t, d, v=0.5): sfx.append((name, t, d, v))
def pop_in(sel, t, fr='opacity:0,scale:1.8', to='opacity:1,scale:1', d=0.18, ease='back.out(2)'):
    J(f'tl.fromTo("{sel}",{{{fr}}},{{{to},duration:{d},ease:"{ease}",immediateRender:false}},{t:.3f});tl.set("{sel}",{{opacity:0}},0);')
def out(sel, t, d=0.15): J(f'tl.to("{sel}",{{opacity:0,duration:{d}}},{t:.3f});')
def punch(t, k=14): J(f'tl.fromTo("#cam",{{x:-{k}}},{{x:0,duration:0.3,ease:"elastic.out(1,0.3)",immediateRender:false}},{t:.3f});')
def count(sel, a, b, t, d, dec=0, init=True):
    J(f'tl.fromTo({{v:{a}}},{{v:{a}}},{{v:{b},duration:{d},ease:"power2.out",immediateRender:false,onUpdate:function(){{document.querySelector("{sel}").textContent=this.targets()[0].v.toFixed({dec})}}}},{t:.3f});')
    if init: J(f'tl.set("{sel}",{{textContent:"{a:.{dec}f}"}},0);')
prev = None
for k, r in enumerate(rms):
    st = r > thr
    if st != prev:
        J(f'tl.set("#mouth",{{opacity:{int(st)}}},{k/15:.3f});tl.set("#mClosed",{{opacity:{int(not st)}}},{k/15:.3f});'); prev = st

# ---------------- board: Chelsea (blue) attack the top goal, Liverpool (red) defend it. Pitch x 90-990, y 430-1170 (half pitch).
RD = [(330,560),(460,575),(620,575),(750,560),(300,730),(450,740),(630,740),(780,730),(430,900),(660,900)]   # r9 = Barcola
BL = [(500,640),(610,620),(860,690),(220,700),(400,820),(680,820),(540,950),(300,1060),(780,1060),(540,1110)] # b5 = Chavarria
for k, (x, y) in enumerate(BL): html.append(f'<div class="dw" id="b{k}" style="left:{x-26}px;top:{y-26}px"><div class="dot blue"></div></div>')
for k, (x, y) in enumerate(RD): html.append(f'<div class="dw" id="r{k}" style="left:{x-26}px;top:{y-26}px"><div class="dot red"></div></div>')
html.append('<div class="dw" id="rgk" style="left:514px;top:434px"><div class="dot gk2"></div></div>')
home = {f'b{k}': BL[k] for k in range(10)}; home.update({f'r{k}': RD[k] for k in range(10)})
def mv(i, p, t, d=0.5, ease='power2.inOut'):
    hx, hy = home[i]; J(f'tl.to("#{i}",{{x:{p[0]-hx},y:{p[1]-hy},duration:{d},ease:"{ease}"}},{t:.3f});')
BH = (540, 930)
def bto(p, t, d=0.4, ease='power1.inOut'): J(f'tl.to("#ball",{{x:{p[0]-BH[0]},y:{p[1]-BH[1]},duration:{d},ease:"{ease}"}},{t:.3f});')
def arrow(i, t, d=0.35): J(f'tl.fromTo("#{i}",{{strokeDashoffset:900,opacity:1}},{{strokeDashoffset:0,opacity:1,duration:{d},ease:"power2.out",immediateRender:false}},{t:.3f});tl.set("#{i}",{{opacity:0}},0);')
ARROWS = {'a_corner': 'M975 440 Q760 380 500 625', 'a_kick': 'M660 900 Q760 840 1000 880', 'a_foul': 'M660 900 Q690 950 705 1000',
          'a_post': 'M420 800 L492 445', 'a_reb': 'M492 445 L560 560', 'a_run': 'M860 690 Q760 650 640 560', 'a_shot2': 'M640 560 L575 432'}

# L1 stakes: board up, dots pop, red card, 10 men
J(f'tl.fromTo("#boardbg",{{opacity:0.22}},{{opacity:1,duration:0.4,immediateRender:false}},{s[1]-0.1:.2f});tl.set("#boardbg",{{opacity:0.22}},0);')
for k in range(10):
    J(f'tl.fromTo("#b{k}",{{scale:0}},{{scale:1,duration:0.2,ease:"back.out(2.5)",immediateRender:false}},{s[1]+0.05+k*0.03:.3f});tl.set("#b{k}",{{scale:0}},0);')
    J(f'tl.fromTo("#r{k}",{{scale:0}},{{scale:1,duration:0.2,ease:"back.out(2.5)",immediateRender:false}},{s[1]+0.3+k*0.03:.3f});tl.set("#r{k}",{{scale:0}},0);')
J(f'tl.set("#rgk,#ball",{{scale:0}},0);tl.to("#rgk,#ball",{{scale:1,duration:0.2}},{s[1]+0.3:.2f});')
J(f'tl.fromTo(".dot",{{y:-3}},{{y:3,duration:0.45,ease:"sine.inOut",repeat:{int(END/0.45)},yoyo:true,stagger:{{each:0.06,from:"edges"}}}},0);')
X('pop.mp3', s[1] + 0.05, 0.7, 0.45); X('pop.mp3', s[1] + 0.3, 0.7, 0.4)
pop_in('#pRed', s[1] + 0.55, 'opacity:0,rotationY:90,scale:1.6', 'opacity:1,rotationY:0,scale:1', 0.25)
count('#men', 11, 10, s[1] + 0.9, 0.5)
pop_in('#pMen', s[1] + 0.75, 'opacity:0,x:-40', 'opacity:1,x:0', 0.2)
X('slam_title.wav', s[1] + 0.55, 1.2, 0.45)
out('#pRed,#pMen', s[2] + 0.9)
# L2 open loop: ball kicked away, question mark
bto((660, 900), s[2], 0.3); bto((1010, 860), s[2] + 0.45, 0.35, 'power2.out'); X('whoosh.mp3', s[2] + 0.45, 0.57, 0.35)
pop_in('#qm', s[2] + 0.8, 'opacity:0,scale:2.4,rotation:-30', 'opacity:1,scale:1,rotation:8', 0.22)
J(f'tl.to("#qm",{{rotation:-6,duration:0.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{s[2]+1.05:.2f});')
out('#qm', s[3] - 0.1)
# L3 goal 1: corner -> Caicedo (b0) header
J(f'tl.set("#ball",{{x:{975-BH[0]},y:{440-BH[1]}}},{s[3]-0.05:.3f});')
pop_in('#flag', s[3], 'opacity:0,scale:2', 'opacity:1,scale:1', 0.2)
mv('b0', (500, 625), s[3] + 0.1, 0.4)
arrow('a_corner', s[3] + 0.4, 0.45); bto((500, 625), s[3] + 0.45, 0.5, 'sine.inOut'); X('whoosh.mp3', s[3] + 0.4, 0.57, 0.4)
bto((540, 412), s[3] + 1.0, 0.22, 'power3.in')
pop_in('#goalfx', s[3] + 1.2, 'opacity:0,scale:0.3', 'opacity:1,scale:1', 0.2, 'power4.out'); out('#goalfx', s[3] + 1.9, 0.3)
pop_in('#g17', s[3] + 1.25, 'opacity:0,scale:2.6,rotation:-12', 'opacity:1,scale:1,rotation:-5', 0.16, 'power4.in')
punch(s[3] + 1.4, 18); X('impact-bass-1.mp3', s[3] + 1.2, 2.0, 0.55); X('sparkle.mp3', s[3] + 1.25, 1.5, 0.3)
J(f'tl.set("#sc",{{textContent:"1–0"}},{s[3]+1.2:.2f});')
out('#g17,#flag', s[4] - 0.1); out('#a_corner', s[4] - 0.1)
# L4 VAR: two checks, both no penalty
mv('b0', BL[0], s[4], 0.4); bto((540, 930), s[4], 0.3)
for n, (x, y, lab, t) in enumerate([(330, 575, 'KERKEZ · HANDBALL?', s[4] + 0.2), (610, 620, 'VAN DIJK · WELBECK?', s[4] + 1.6)]):
    pop_in(f'#ring{n}', t, 'opacity:0,scale:2.2', 'opacity:1,scale:1', 0.22)
    pop_in(f'#vt{n}', t + 0.15, 'opacity:0,x:-30', 'opacity:1,x:0', 0.18)
    J(f'tl.set("#vt{n} b",{{textContent:"NO PENALTY ✓"}},{t+1.0:.2f});tl.set("#vt{n} b",{{textContent:"VAR CHECK"}},0);')
    J(f'tl.to("#ring{n}",{{scale:1.15,duration:0.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{t+0.25:.2f});')
    X('click-soft.mp3', t, 0.3, 0.4); X('tick_wood.wav', t + 1.0, 0.5, 0.45)
pop_in('#pVar', s[4] + 2.95, 'opacity:0,x:-40', 'opacity:1,x:0', 0.2)
out('#ring0,#ring1,#vt0,#vt1', s[5] - 0.1); out('#pVar', s[5] + 0.85)
# L5 card 1: Barcola (r9) kicks the ball away
J(f'tl.set("#ball",{{x:{660-BH[0]+30},y:{900-BH[1]-10}}},{s[5]-0.05:.3f});')
J(f'tl.fromTo("#r9 .dot",{{boxShadow:"0 0 0 0 rgba(242,194,0,0)"}},{{boxShadow:"0 0 0 14px rgba(242,194,0,.85)",duration:0.25,yoyo:true,repeat:3,immediateRender:false}},{s[5]:.2f});')
arrow('a_kick', s[5] + 0.5, 0.3); bto((1000, 880), s[5] + 0.5, 0.35, 'power2.out'); X('whoosh.mp3', s[5] + 0.5, 0.57, 0.4)
pop_in('#y1', s[5] + 0.9, 'opacity:0,rotationY:90,scale:1.8,rotation:8', 'opacity:1,rotationY:0,scale:1,rotation:8', 0.22)
pop_in('#pY1', s[5] + 1.0, 'opacity:0,x:-40', 'opacity:1,x:0', 0.2); X('pop.mp3', s[5] + 0.9, 0.7, 0.5)
out('#a_kick', s[6] - 0.1)
# L6 card 2: 60', foul on Chavarria (b5 moves to 705,1010), second yellow -> red
J(f'tl.set("#ball",{{x:{720-BH[0]},y:{1030-BH[1]}}},{s[6]:.3f});')
mv('b5', (705, 1010), s[6], 0.4)
pop_in('#chav', s[6] + 0.45, 'opacity:0,y:20', 'opacity:1,y:0', 0.18)
arrow('a_foul', s[6] + 0.6, 0.25); mv('r9', (700, 985), s[6] + 0.6, 0.3, 'power3.in')
pop_in('#hit', s[6] + 0.9, 'opacity:0,scale:0.2', 'opacity:1,scale:1', 0.12, 'power4.out'); out('#hit', s[6] + 1.3, 0.2)
X('impact-bass-2.mp3', s[6] + 0.9, 1.8, 0.5); punch(s[6] + 0.92, 16)
pop_in('#y2', s[6] + 1.5, 'opacity:0,rotationY:90,scale:1.8,rotation:16', 'opacity:1,rotationY:0,scale:1,rotation:16', 0.22)
pop_in('#pY2', s[6] + 1.5, 'opacity:0,x:-40', 'opacity:1,x:0', 0.2)
pop_in('#red2', s[6] + 2.3, 'opacity:0,scale:2.6,rotation:20', 'opacity:1,scale:1,rotation:6', 0.16, 'power4.in')
J(f'tl.to("#r9",{{scale:0,opacity:0,duration:0.3,ease:"back.in(2)"}},{s[6]+2.5:.2f});')
X('slam_title.wav', s[6] + 2.3, 1.2, 0.5); X('pop.mp3', s[6] + 1.5, 0.7, 0.45)
out('#a_foul,#chav,#y1,#y2,#pY1,#pY2', s[7] - 0.1)
# L7 law card
pop_in('#law', s[7] + 0.05, 'opacity:0,scale:2.2,rotation:-8', 'opacity:1,scale:1,rotation:-3', 0.18, 'power4.in')
out('#red2', s[7] - 0.05)
J(f'tl.to("#law",{{y:-12,duration:0.7,ease:"sine.inOut",yoyo:true,repeat:2}},{s[7]+0.3:.2f});')
X('impact-bass-1.mp3', s[7] + 0.05, 1.6, 0.4)
out('#law', s[8] - 0.1)
# L8 goals vs 10: post + rebound (Emegha b1), then run + shot (Estevao b2)
J(f'tl.set("#ball",{{x:{420-BH[0]},y:{800-BH[1]}}},{s[8]:.3f});')
mv('b4', (420, 800), s[8], 0.3); mv('b1', (560, 575), s[8] + 0.1, 0.4)
arrow('a_post', s[8] + 0.3, 0.2); bto((492, 445), s[8] + 0.3, 0.2, 'power3.in'); X('tick_wood.wav', s[8] + 0.5, 0.5, 0.5)
arrow('a_reb', s[8] + 0.55, 0.2); bto((560, 565), s[8] + 0.55, 0.22); bto((548, 412), s[8] + 0.85, 0.15, 'power3.in')
pop_in('#goalfx', s[8] + 0.98, 'opacity:0,scale:0.3', 'opacity:1,scale:1', 0.2, 'power4.out'); out('#goalfx', s[8] + 1.5, 0.25)
pop_in('#g82', s[8] + 1.0, 'opacity:0,scale:2.6,rotation:12', 'opacity:1,scale:1,rotation:4', 0.16, 'power4.in')
J(f'tl.set("#sc",{{textContent:"2–0"}},{s[8]+1.0:.2f});'); punch(s[8] + 1.1, 14); X('impact-bass-1.mp3', s[8] + 1.0, 1.6, 0.5)
out('#a_post,#a_reb', s[8] + 1.6)
J(f'tl.set("#ball",{{x:{860-BH[0]},y:{700-BH[1]}}},{s[8]+1.6:.3f});')
arrow('a_run', s[8] + 1.65, 0.4); mv('b2', (640, 560), s[8] + 1.65, 0.45); bto((640, 572), s[8] + 1.65, 0.45)
arrow('a_shot2', s[8] + 2.15, 0.15); bto((575, 412), s[8] + 2.15, 0.15, 'power3.in')
pop_in('#goalfx', s[8] + 2.3, 'opacity:0,scale:0.3', 'opacity:1,scale:1', 0.2, 'power4.out'); out('#goalfx', s[8] + 2.8, 0.25)
pop_in('#g87', s[8] + 2.32, 'opacity:0,scale:2.6,rotation:-12', 'opacity:1,scale:1,rotation:-4', 0.16, 'power4.in')
J(f'tl.set("#sc",{{textContent:"3–0"}},{s[8]+2.3:.2f});'); punch(s[8] + 2.4, 18); X('impact-bass-2.mp3', s[8] + 2.3, 1.8, 0.5)
out('#g82,#g87,#a_run,#a_shot2', s[9] - 0.1)
# ---------------- STATS DEEP-DIVE (L9-L15): broadcast panel, crests on top, twin bars from the middle, max 3 rows
I_H1, I_H2, I_SH, I_XG, I_AL, I_CA, I_FO, I_TB, I_END = range(9, 18)
ROWS = {  # id: (label, chelsea, liverpool, decimals, slot)
 'rH1': ('1ST HALF · SHOTS', 13, 6, 0, 0), 'rH2': ('2ND HALF · SHOTS', 10, 3, 0, 1),
 'rSH': ('SHOTS', 23, 9, 0, 0), 'rOT': ('ON TARGET', 10, 2, 0, 1),
 'rXG': ('EXPECTED GOALS (xG)', 2.73, 0.65, 2, 0), 'rBC': ('BIG CHANCES', 2, 1, 0, 1),
 'rFO': ('FOULS', 13, 13, 0, 0), 'rRC': ('RED CARDS', 0, 1, 0, 1)}
rows_html = []
for rid, (lab, c, l, dec, slot) in ROWS.items():
    lc = ' lead' if c > l else ''; ll = ' lead' if l > c else ''
    rows_html.append(f'<div class="srow" id="{rid}" style="top:{190+slot*200}px"><div class="slab">{lab}</div>'
                     f'<div class="sn sl{lc}" id="{rid}c">{0:.{dec}f}</div><div class="sn sr{ll}" id="{rid}l">{0:.{dec}f}</div>'
                     f'<div class="bar bl" id="{rid}bc"></div><div class="bar br" id="{rid}bl"></div></div>')
def row_in(rid, t, d=0.9):
    lab, c, l, dec, slot = ROWS[rid]; m = max(c, l) or 1
    pop_in(f'#{rid}', t, 'opacity:0,x:-60', 'opacity:1,x:0', 0.22, 'back.out(1.6)')
    count(f'#{rid}c', 0, c, t + 0.1, d, dec); count(f'#{rid}l', 0, l, t + 0.1, d, dec)
    for side, v in (('bc', c), ('bl', l)):
        J(f'tl.fromTo("#{rid}{side}",{{scaleX:0}},{{scaleX:{v/m:.3f},duration:{d},ease:"power2.out",immediateRender:false}},{t+0.1:.2f});tl.set("#{rid}{side}",{{scaleX:0}},0);')
    J(f'tl.fromTo("#{rid} .lead",{{scale:1.25}},{{scale:1,duration:0.3,ease:"back.out(2)",immediateRender:false}},{t+d+0.1:.2f});')
    X('pop.mp3', t, 0.5, 0.45); X('tick_wood.wav', t + d + 0.1, 0.3, 0.35)
def title(txt, t): J(f'tl.set("#spT",{{textContent:"{txt}"}},{t:.2f});')
J(f'tl.to("#boardbg",{{opacity:0.15,duration:0.3}},{s[I_H1]-0.1:.2f});')
pop_in('#sp', s[I_H1] - 0.1, 'opacity:0,y:80', 'opacity:1,y:0', 0.28, 'back.out(1.5)')
J(f'tl.fromTo("#sp .spc",{{scale:2.2,rotation:-14}},{{scale:1,rotation:-5,duration:0.18,ease:"power4.in",immediateRender:false}},{s[I_H1]:.2f});')
J(f'tl.fromTo("#sp .spl",{{scale:2.2,rotation:14}},{{scale:1,rotation:6,duration:0.18,ease:"power4.in",immediateRender:false}},{s[I_H1]+0.1:.2f});')
J('tl.set("#spT",{textContent:"SHOTS BY HALF"},0);')
X('whoosh.mp3', s[I_H1] - 0.1, 0.57, 0.4); X('slam_title.wav', s[I_H1], 1.0, 0.35)
row_in('rH1', s[I_H1] + 0.35)
row_in('rH2', s[I_H2] + 0.15)
pop_in('#redmk', s[I_H2] + 1.4, 'opacity:0,scale:2,rotation:-10', 'opacity:1,scale:1,rotation:-4', 0.16, 'power4.in')
out('#rH1,#rH2,#redmk', s[I_SH] - 0.12, 0.12)
title('FULL MATCH', s[I_SH] - 0.1); row_in('rSH', s[I_SH] + 0.05); row_in('rOT', s[I_SH] + 1.45)
out('#rSH,#rOT', s[I_XG] - 0.12, 0.12)
title('QUALITY OF CHANCES', s[I_XG] - 0.1); row_in('rXG', s[I_XG] + 0.1, 1.2); row_in('rBC', s[I_XG] + 2.6)
J(f'tl.fromTo("#cam",{{scale:1.03}},{{scale:1,duration:0.5,ease:"power2.out",immediateRender:false}},{s[I_XG]+1.4:.2f});')
out('#sp,#rXG,#rBC', s[I_AL] - 0.12, 0.15)
# player cards (Alisson saves, Caicedo) come from the person sticker system below
pop_in('#stA', s[I_AL] + 0.45, 'opacity:0,scale:1.8,x:60', 'opacity:1,scale:1,x:0', 0.18, 'power4.in')
count('#stAn', 0, 7, s[I_AL] + 0.5, 0.9)
out('#stA', s[I_CA] - 0.1)
pop_in('#stC1', s[I_CA] + 0.5, 'opacity:0,x:-60', 'opacity:1,x:0', 0.2, 'back.out(1.6)')
pop_in('#stC2', s[I_CA] + 1.3, 'opacity:0,x:-60', 'opacity:1,x:0', 0.2, 'back.out(1.6)')
X('pop.mp3', s[I_CA] + 0.5, 0.5, 0.45); X('pop.mp3', s[I_CA] + 1.3, 0.5, 0.45)
out('#stC1,#stC2', s[I_FO] - 0.12)
J(f'tl.fromTo("#sp",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.25,ease:"back.out(1.5)",immediateRender:false}},{s[I_FO]-0.1:.2f});')
title('DISCIPLINE', s[I_FO] - 0.1); row_in('rFO', s[I_FO] + 0.1, 0.7); row_in('rRC', s[I_FO] + 1.5, 0.4)
out('#sp,#rFO,#rRC', s[I_TB] - 0.1)
# table
pop_in('#tbl', s[I_TB] - 0.05, 'opacity:0,x:-80', 'opacity:1,x:0', 0.25, 'back.out(1.6)')
J(f'tl.fromTo("#tC",{{y:120}},{{y:0,duration:0.5,ease:"back.out(1.8)",immediateRender:false}},{s[I_TB]+0.15:.2f});')
J(f'tl.fromTo("#arr",{{y:30,opacity:0}},{{y:-10,opacity:1,duration:0.3,repeat:3,yoyo:true,immediateRender:false}},{s[I_TB]+0.25:.2f});tl.set("#arr",{{opacity:0}},0);')
X('whoosh.mp3', s[I_TB], 0.57, 0.35); X('sparkle.mp3', s[I_TB] + 0.3, 1.2, 0.3)
out('#tbl', s[I_END] - 0.1)
# end question (held to the loop point)
pop_in('#endq', s[I_END] - 0.05, 'opacity:0,scale:2,rotation:-6', 'opacity:1,scale:1,rotation:-2', 0.18, 'power4.in')
pop_in('#yes', s[I_END] + 1.0, 'opacity:0,scale:2.2,x:-60', 'opacity:1,scale:1,x:0', 0.16, 'power4.in')
pop_in('#no', s[I_END] + 1.35, 'opacity:0,scale:2.2,x:60', 'opacity:1,scale:1,x:0', 0.16, 'power4.in')
J(f'tl.to("#yes,#no",{{scale:1.06,duration:0.35,yoyo:true,repeat:{int((END-s[I_END]-1.6)/0.35)},ease:"sine.inOut",stagger:0.17}},{s[I_END]+1.6:.2f});')
J(f'tl.to("#endq",{{rotation:1,duration:0.6,yoyo:true,repeat:3,ease:"sine.inOut"}},{s[I_END]+0.3:.2f});')
X('slam_title.wav', s[I_END], 1.2, 0.45); X('pop.mp3', s[I_END] + 1.0, 0.7, 0.5); X('pop.mp3', s[I_END] + 1.35, 0.7, 0.5)


# ---------------- PEOPLE (runbook §3p): CC0 photo stickers on the beat the name is spoken; name cards where no licence-clean photo
# photos: ../players/<id>.png = Commons file -> rembg isnet-general-use -> players/prep.py; die-cut here with the s01 crest() pattern
from PIL import Image, ImageFilter
def sticker(name, src, h, border=14):
    im = Image.open(src).convert('RGBA'); im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    W, H = im.width + 4 * border, im.height + 4 * border
    a = Image.new('L', (W, H), 0); a.paste(im.split()[3], (2 * border, 2 * border))
    a = a.point(lambda v: 255 if v > 20 else 0).filter(ImageFilter.MaxFilter(2 * border + 1)).filter(ImageFilter.GaussianBlur(1.2))
    o = Image.new('RGBA', (W, H), (246, 242, 230, 0)); o.putalpha(a); o.alpha_composite(im, (2 * border, 2 * border))
    o.save(f'assets/img/p_{name}.png'); return W, H
def wt(n, word):  # caption time of a word (same formula as the captions below)
    ws = re.findall(r'\*[^*]+\*\S*|\S+', S[n]['show']); k = next(i for i, w in enumerate(ws) if word in w)
    return s[n] + (e[n] - s[n]) * 0.8 * k / len(ws)
CRS = {'C': 'chelsea', 'L': 'liverpool'}
people = []
def photo(pid, src, club, label, t, t_out, x, y, h, rot=-3):
    W, H = sticker(src, f'../players/{src}.png', h)
    people.append(f'<div class="pp" id="{pid}" style="left:{x}px;top:{y}px;width:{W}px"><img class="ph" src="assets/img/p_{src}.png"/>'
                  f'<img class="pcr" src="assets/img/{CRS[club]}.svg"/><div class="plab">{label}</div></div>')
    pop_in(f'#{pid}', t, f'opacity:0,scale:0.35,rotation:{rot*4}', f'opacity:1,scale:1,rotation:{rot}', 0.2, 'back.out(1.8)')
    out(f'#{pid}', t_out); X('pop.mp3', t, 0.6, 0.45)
def card(pid, name, sub, club, t, t_out, x, y, w=420, fs=92, rot=-3, extra=''):
    people.append(f'<div class="nc" id="{pid}" style="left:{x}px;top:{y}px;width:{w}px"><small>{sub}</small><b style="font-size:{fs}px">{name}</b>{extra}'
                  f'<img class="pcr" src="assets/img/{CRS[club]}.svg"/></div>')
    pop_in(f'#{pid}', t, f'opacity:0,scale:0.35,rotation:{rot*4}', f'opacity:1,scale:1,rotation:{rot}', 0.2, 'back.out(1.8)')
    out(f'#{pid}', t_out); X('pop.mp3', t, 0.6, 0.45)
BLx, BLy = 30, 1185   # bottom-left slot (left of the avatar, below the board)
# hook: Alonso (no licence-clean photo) -> big name card, slaps in on "Xabi Alonso"
card('ncAlo', 'XABI<br>ALONSO', 'CHELSEA MANAGER', 'C', 0.18, s[1] - 0.15, BLx, 1170, 440, 112, -4,
     '<div class="ncx" id="aloX">Liverpool player 2004–09</div>')
pop_in('#aloX', 1.35, 'opacity:0,scale:2,rotation:-8', 'opacity:1,scale:1,rotation:-2', 0.16, 'power4.in')
# L3 goal 1
photo('ppCa1', 'caicedo', 'C', 'MOISÉS CAICEDO', wt(3, 'Caicedo'), s[4] - 0.1, BLx, BLy - 15, 470)
# L4 VAR tags name Kerkez, then Van Dijk
photo('ppKe', 'kerkez', 'L', 'MILOŠ KERKEZ', s[4] + 0.2, s[4] + 1.5, BLx, BLy, 470, 3)
photo('ppVd', 'vandijk', 'L', 'VIRGIL VAN DIJK', s[4] + 1.6, s[4] + 2.9, BLx + 40, BLy - 20, 540)
# L5/L6 cards: board's left half is empty during these beats
card('ncBa', 'BARCOLA', 'LIVERPOOL', 'L', wt(5, 'Barcola'), s[7] - 0.1, 95, 480, 450, 82, -3)
card('ncCh', 'CHAVARRÍA', 'CHELSEA', 'C', wt(6, 'Chavarr'), s[7] - 0.1, 95, 740, 480, 72, 3)
# L8 goals
card('ncEm', 'EMEGHA', "CHELSEA · 82'", 'C', wt(8, 'Emegha'), wt(8, 'Est') - 0.05, BLx, BLy + 10, 420, 96, -3)
card('ncEs', 'ESTÊVÃO', "CHELSEA · 87'", 'C', wt(8, 'Est'), s[9] - 0.12, BLx, BLy + 10, 430, 92, 3)
# stats: player stickers on the right, stat card on the left
photo('ppAl', 'alisson', 'L', 'ALISSON', wt(13, 'Alisson'), s[14] - 0.1, 600, 470, 540, 3)
photo('ppCa2', 'caicedo', 'C', 'MOISÉS CAICEDO', wt(14, 'Caicedo'), s[15] - 0.12, 540, 490, 500, 3)

# ---------------- hook: crests + 3-0 on frame 0, already moving; claim lands word by word by ~1.3 s
J('tl.fromTo("#hC",{scale:1.35,rotation:-14},{scale:1,rotation:-6,duration:0.22,ease:"power4.in"},0.0);')
J('tl.fromTo("#hL",{scale:1.35,rotation:16},{scale:1,rotation:7,duration:0.22,ease:"power4.in"},0.0);')
J('tl.fromTo("#h30",{scale:1.7,rotation:-16},{scale:1,rotation:-5,duration:0.24,ease:"power4.in"},0.0);')
J('tl.fromTo("#hC",{y:0},{y:-16,duration:2.6,ease:"none",immediateRender:false},0.2);tl.fromTo("#hL",{y:0},{y:14,duration:2.6,ease:"none",immediateRender:false},0.2);')
J('tl.fromTo("#h30",{x:0},{x:12,duration:0.12,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false},0.2);')
J('tl.fromTo("#cam",{scale:1.08},{scale:1,duration:1.6,ease:"power2.out"},0);'); punch(1.35, 14)
X('impact-bass-2.mp3', 0.0, 2.4, 0.45); X('pop.mp3', 0.0, 0.7, 0.5); X('slam_title.wav', 0.05, 1.2, 0.4); X('pop.mp3', 1.35, 0.7, 0.45)
# crests fly to the score strip; strip shows the running score
J(f'tl.to("#hC",{{x:{40-90},y:{30-470},scale:0.27,rotation:0,duration:0.45,ease:"power3.inOut"}},{s[1]-0.15:.2f});')
J(f'tl.to("#hL",{{x:{968-640},y:{26-450},scale:0.24,rotation:0,duration:0.45,ease:"power3.inOut"}},{s[1]-0.12:.2f});')
J(f'tl.to("#h30",{{y:300,rotation:15,opacity:0,duration:0.35,ease:"power2.in"}},{s[1]-0.15:.2f});')
J(f'tl.fromTo(".strip",{{opacity:0,y:-30}},{{opacity:1,y:0,duration:0.3,immediateRender:false}},{s[1]+0.2:.2f});tl.set(".strip",{{opacity:0}},0);')
J(f'tl.set("#sc",{{textContent:"0–0"}},{s[1]:.2f});tl.set("#sc",{{textContent:"3–0"}},0);')
X('whoosh.mp3', s[1] - 0.15, 0.57, 0.4)

# ---------------- avatar (owner's v4, never redrawn): on screen and waving at frame 0
J('tl.fromTo("#av",{y:90},{y:0,duration:0.35,ease:"back.out(1.6)"},0.0);')
J(f'tl.fromTo("#avbody,#armL,#armR",{{y:0}},{{y:-6,duration:0.5,ease:"sine.inOut",repeat:{int(END/0.5)-1},yoyo:true}},0.4);')
J('tl.set("#armL",{rotation:8},0);tl.set("#armR",{rotation:-148},0);tl.set("#foreL",{rotation:0},0);tl.set("#foreR",{rotation:-12},0);')
J('tl.fromTo("#foreR",{rotation:-30},{rotation:10,duration:0.18,yoyo:true,repeat:7,ease:"sine.inOut",immediateRender:false},0.0);')
P = [(1.5,'up'),(s[1],'both'),(s[2],'shrug'),(s[3],'point'),(s[4],'up'),(s[5],'point'),(s[6]+0.8,'both'),(s[7],'count'),
     (s[8],'point'),(s[9]+0.35,'point'),(s[9]+1.4,'lines'),(s[10]+0.15,'point'),(s[11]+0.05,'point'),(s[11]+1.0,'lines'),(s[11]+1.45,'point'),
     (s[12]+0.1,'point'),(s[12]+1.4,'up'),(s[12]+2.6,'point'),(s[13],'shrug'),(s[14],'up'),(s[15]+0.1,'point'),(s[15]+1.5,'point'),
     (s[16],'up'),(s[17],'shrug'),(s[17]+1.0,'point')]
P = sorted(P)
for t, n in P: J(pose(n, t))
for t in [s[7] + 0.4]: J(f'tl.to("#foreL",{{rotation:-30,duration:0.2,yoyo:true,repeat:3,ease:"sine.inOut"}},{t:.2f});')
for t in [s[3] + 1.25, s[6] + 0.9, s[8] + 2.3, s[10] + 1.4, s[13] + 0.5, s[17]]:
    J(f'tl.to("#brows",{{y:-14,duration:0.12,yoyo:true,repeat:1,repeatDelay:0.45}},{t:.2f});')
for t, r in [(s[1], -6), (s[3], 5), (s[5], -5), (s[7], 4), (s[9], -4), (s[11], 5), (s[13], -5), (s[15], 4), (s[17], -3)]:
    J(f'tl.to("#head",{{rotation:{r},duration:0.3,ease:"sine.inOut"}},{t:.2f});')
J('tl.set("#head",{rotation:0},0);')

# ---------------- word-by-word captions (cs01 style): numbers, YES/NO, RED highlighted
NUM = re.compile(r"[0-9£$%]|^(YES|NO|RED)\b")
txt = []
for n, x in enumerate(S):
    ws = re.findall(r'\*[^*]+\*\S*|\S+', x['show']); spans = []
    for k, w in enumerate(ws):
        hot = w.startswith('*') or bool(NUM.search(w)); w = w.replace('*', '')
        w2 = f'<b class="hot">{w}</b>' if hot else w
        spans.append(f'<span class="w" id="l{n}w{k}">{w2}</span>')
        tk = 0.1 + 1.12 * k / len(ws) if n == 0 else s[n] + (e[n] - s[n]) * 0.8 * k / len(ws)
        J(f'tl.fromTo("#l{n}w{k}",{{opacity:0,y:22,scale:1.25}},{{opacity:1,y:0,scale:1,duration:0.1,ease:"power2.out",immediateRender:false}},{tk:.3f});tl.set("#l{n}w{k}",{{opacity:0}},0);')
    txt.append(f'<div class="ln cap" id="ln{n}">{" ".join(spans)}</div>')
    if n: J(f'tl.to("#ln{n-1}",{{opacity:0,duration:0.1}},{s[n]-0.1:.3f});')

import subprocess
def alen(n): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/sfx/{n}'],capture_output=True,text=True).stdout)
sfx = [(nm, t, round(min(d, alen(nm)), 3), v) for nm, t, d, v in sfx]
sfx_html = ''.join(f'<audio id="x{i}" class="clip" src="assets/sfx/{nm}" data-start="{t:.3f}" data-duration="{d}" data-track-index="{20+i%4}" data-volume="{v}"></audio>' for i, (nm, t, d, v) in enumerate(sfx))
arrows = ''.join(f'<path id="{k}" d="{v}" stroke="#F2C200" stroke-width="9" stroke-linecap="round" fill="none" stroke-dasharray="900" stroke-dashoffset="900" style="opacity:0"/>' for k, v in ARROWS.items())
svg = open('../avatar/avatar.svg').read()
CUT = "filter:drop-shadow(7px 0 0 #fbf8f1) drop-shadow(-7px 0 0 #fbf8f1) drop-shadow(0 7px 0 #fbf8f1) drop-shadow(0 -7px 0 #fbf8f1) drop-shadow(0 12px 0 rgba(0,0,0,.35))"
INIT = [m for j in js for m in re.findall(r'tl\.set\(([^;]*?),0\);', j)]
init_js = ''.join(f'gsap.set({m});' for m in INIT)
svg_av = avatar_html(svg).replace('stroke-width="6" style="opacity:0"/><g id="mouth">', 'stroke-width="6" style="opacity:1"/><g id="mouth">')
html_out = f'''<!doctype html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#0d3b28}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(ellipse at 50% 40%,#17603f 0%,#0d3b28 60%,#072216 100%);font-family:'Inter',sans-serif}}
#cam{{position:absolute;inset:0;transform-origin:50% 40%}}
.strip{{opacity:0;position:absolute;top:40px;left:170px;right:170px;height:96px;display:flex;align-items:center;justify-content:center;gap:24px;font:800 44px 'JetBrains Mono',monospace;color:#fff;background:rgba(0,0,0,.35);border-radius:18px}}
.strip i{{font-style:normal;font-size:28px;color:#F2C200;letter-spacing:1px}}
#sc{{font:900 64px 'Inter',sans-serif;background:#fff;color:#111;padding:0 18px;border-radius:12px}}
.ln{{position:absolute;left:60px;top:212px;width:960px;font:800 64px/1.1 'Inter',sans-serif;color:#fff;letter-spacing:-1.2px;text-shadow:0 5px 0 rgba(0,0,0,.45)}}
.w{{display:inline-block}}
.hot{{background:#F2C200;color:#111;padding:0 10px;border-radius:6px;text-shadow:none}}
#boardbg{{position:absolute;inset:0;opacity:.22;transform:translateY(46px)}}
.dw{{position:absolute;width:52px;height:52px}}
.dot{{width:52px;height:52px;border-radius:50%;border:6px solid #fff;box-shadow:0 5px 0 rgba(0,0,0,.35)}}
.blue{{background:#034694}} .red{{background:#d6332b;border-color:#ffe2df}} .gk2{{background:#222;border-color:#ffe2df}}
#ball{{position:absolute;left:{BH[0]-14}px;top:{BH[1]-14}px;width:28px;height:28px;border-radius:50%;background:#fff;border:4px solid #111;box-shadow:0 4px 0 rgba(0,0,0,.4);z-index:5}}
.tag{{position:absolute;font:800 34px 'JetBrains Mono',monospace;color:#111;background:#F2C200;padding:4px 14px;border-radius:8px;z-index:6;white-space:nowrap}}
.ring{{position:absolute;width:120px;height:120px;border-radius:50%;border:8px solid #F2C200;box-shadow:0 0 24px rgba(242,194,0,.8);z-index:4}}
.stamp{{position:absolute;text-align:center;font:900 120px/1 'Inter',sans-serif;letter-spacing:-3px;border-radius:22px;padding:10px 26px;z-index:8;border:10px solid #fff;color:#fff;box-shadow:0 12px 0 rgba(0,0,0,.35)}}
.stamp small{{display:block;font:800 34px 'JetBrains Mono',monospace;letter-spacing:0}}
.card{{position:absolute;width:110px;height:150px;border-radius:12px;border:6px solid #fff;box-shadow:0 8px 0 rgba(0,0,0,.35);z-index:7}}
.yc{{background:#F2C200}} .rc{{background:#e01b24}}
.pan{{position:absolute;left:40px;width:500px;font:800 46px/1.1 'Inter',sans-serif;color:#fff;background:rgba(0,0,0,.55);border:5px solid #F2C200;border-radius:18px;padding:20px 24px;z-index:9}}
.pan small{{display:block;font:700 28px 'JetBrains Mono',monospace;color:#F2C200;margin-bottom:8px}}
#hC{{position:absolute;left:90px;top:470px;width:400px;height:400px;transform-origin:0 0;z-index:7;{CUT}}}
#hL{{position:absolute;left:640px;top:450px;height:460px;transform-origin:0 0;z-index:7;{CUT}}}
#h30{{left:190px;top:930px;background:#034694;font-size:250px;padding:6px 40px}}

#stats{{position:absolute;left:60px;top:470px;width:900px;height:700px;background:rgba(5,20,12,.85);border:6px solid #F2C200;border-radius:28px;z-index:8}}
#sLab{{position:absolute;left:0;right:0;top:30px;text-align:center;font:800 44px 'JetBrains Mono',monospace;color:#F2C200}}
#stats img{{position:absolute;top:120px;height:260px;{CUT}}}
#stats .num{{position:absolute;top:400px;width:400px;text-align:center;font:900 150px/1 'Inter',sans-serif;color:#fff}}
.bar{{position:absolute;left:60px;height:44px;width:780px;border-radius:10px;transform-origin:0 50%}}
#sp{{position:absolute;left:60px;top:440px;width:960px;height:760px;background:linear-gradient(180deg,rgba(8,26,16,.94),rgba(4,14,9,.94));border:6px solid #F2C200;border-radius:28px;z-index:8;overflow:visible}}
#sp .spc,#sp .spl{{position:absolute;top:-40px;height:150px;{CUT}}} #sp .spc{{left:30px}} #sp .spl{{right:40px}}
#spT{{position:absolute;left:200px;right:200px;top:40px;text-align:center;font:800 40px 'JetBrains Mono',monospace;color:#F2C200;letter-spacing:1px}}
.srow{{position:absolute;left:30px;width:900px;height:180px;opacity:0}}
.slab{{position:absolute;left:0;right:0;top:0;text-align:center;font:800 34px 'JetBrains Mono',monospace;color:#fff;letter-spacing:1px}}
.sn{{position:absolute;top:40px;width:230px;font:900 104px/1 'Inter',sans-serif;color:#fff;border-radius:16px;padding:4px 0;text-align:center}}
.sn.sl{{left:0}} .sn.sr{{right:0}} .sn.lead{{background:#F2C200;color:#111}}
.srow .bar{{position:absolute;top:70px;height:40px;width:200px;border-radius:8px}}
.bar.bl{{left:250px;background:#3a7bd5;transform-origin:100% 50%}} .bar.br{{left:450px;background:#e0463f;transform-origin:0 50%}}
#redmk{{position:absolute;left:330px;top:600px;z-index:9;font:800 34px 'JetBrains Mono',monospace;color:#fff;background:#e01b24;padding:6px 16px;border-radius:8px;border:4px solid #fff}}
.stc{{position:absolute;left:40px;width:520px;font:900 60px/1.05 'Inter',sans-serif;color:#fff;background:rgba(0,0,0,.72);border:6px solid #F2C200;border-radius:22px;padding:22px 26px;z-index:9}}
.stc small{{display:block;font:800 30px 'JetBrains Mono',monospace;color:#F2C200;margin-bottom:6px}}
.stc b{{color:#F2C200;font-size:120px}}
#tbl{{position:absolute;left:90px;top:560px;width:830px;z-index:8}}
.row{{display:flex;align-items:center;gap:24px;font:900 76px 'Inter',sans-serif;color:#fff;background:rgba(0,0,0,.6);border-radius:18px;padding:18px 28px;margin-bottom:24px;border:5px solid transparent}}
.row img{{height:110px}} .row b{{font-family:'JetBrains Mono',monospace;color:#F2C200;width:130px}}
#tC{{border-color:#F2C200;background:#034694}}
#arr{{font-size:90px;color:#F2C200;margin-left:auto}}
#quote{{position:absolute;left:80px;top:500px;width:920px;padding:50px 50px 40px;background:#fbf8f1;color:#111;border-radius:26px;font:900 92px/1.05 'Inter',sans-serif;letter-spacing:-2px;z-index:8;box-shadow:0 14px 0 rgba(0,0,0,.35)}}
#quote small{{display:block;margin-top:26px;font:700 34px 'JetBrains Mono',monospace;letter-spacing:0;color:#b3121f}}
#qcrest{{position:absolute;left:820px;top:400px;height:230px;z-index:9;{CUT}}}
#endq{{left:70px;top:500px;width:890px;background:#F2C200;color:#111;font-size:118px;line-height:1.0}}
#endq small{{color:#111;margin-bottom:14px}}
.btn{{position:absolute;top:950px;width:400px;text-align:center;font:900 140px/1 'Inter',sans-serif;color:#fff;border:10px solid #fff;border-radius:26px;padding:22px 0;z-index:9;box-shadow:0 12px 0 rgba(0,0,0,.35)}}
#yes{{left:90px;background:#1c8c3c}} #no{{left:540px;background:#c0262d}}
#law{{left:90px;top:560px;width:900px;background:#111;font-size:110px;line-height:1.02}}
#law small{{color:#F2C200;margin-bottom:16px;font-size:40px}}
#goalfx{{position:absolute;left:340px;top:330px;width:400px;height:180px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.95),rgba(242,194,0,.6) 40%,rgba(242,194,0,0) 70%);z-index:6}}
#hit{{position:absolute;left:640px;top:930px;width:140px;height:140px;border-radius:50%;background:radial-gradient(circle,#fff,rgba(242,194,0,.8) 45%,rgba(242,194,0,0) 72%);z-index:6}}
.pp{{position:absolute;z-index:10;opacity:0;transform-origin:50% 60%}}
.pp .ph{{display:block;width:100%;filter:drop-shadow(0 14px 0 rgba(0,0,0,.35))}}
.pp .pcr{{position:absolute;right:-26px;top:-30px;height:120px;{CUT}}}
.nc .pcr{{position:absolute;right:-30px;top:-78px;height:118px;{CUT}}}
.plab{{position:relative;margin:-34px auto 0;width:max-content;font:900 40px 'Inter',sans-serif;color:#111;background:#F2C200;padding:6px 18px;border-radius:10px;border:5px solid #fff;box-shadow:0 8px 0 rgba(0,0,0,.35)}}
.nc{{position:absolute;padding-right:40px !important;z-index:10;opacity:0;background:#fbf8f1;color:#111;border-radius:24px;padding:26px 30px 30px;box-shadow:0 0 0 8px #fff,0 16px 0 8px rgba(0,0,0,.35)}}
.nc small{{display:block;font:800 30px 'JetBrains Mono',monospace;color:#034694;margin-bottom:6px}}
.nc b{{display:block;margin-top:14px;font-family:'Inter',sans-serif;font-weight:900;line-height:1.02;letter-spacing:-3px}}
.ncx{{margin-top:14px;font:800 34px 'Inter',sans-serif;color:#fff;background:#d6332b;padding:6px 14px;border-radius:10px;display:inline-block;opacity:0}}
#av{{position:absolute;left:470px;top:1150px;width:600px;height:760px;z-index:11}}
#av svg{{overflow:visible}}
#ring0,#ring1,#vt0,#vt1,#flag,#goalfx,#hit,#chav,#y1,#y2,#red2,#qm,#g17,#g82,#g87,#law,#sp,#stA,#stC1,#stC2,#redmk,#tbl,#endq,#yes,#no,#pRed,#pMen,#pVar,#pY1,#pY2,#mouth,.ln .w,.ps{{opacity:0}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div id="cam">
<div id="boardbg">
<svg width="1080" height="1920" viewBox="0 0 1080 1920" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="6" style="position:absolute;left:0;top:0">
 <rect x="90" y="430" width="900" height="740" rx="4"/><path d="M90 1170 L990 1170"/><path d="M408 1170 A132 132 0 0 1 672 1170"/>
 <rect x="273" y="430" width="534" height="235"/><rect x="419" y="430" width="242" height="80"/><circle cx="540" cy="585" r="6" fill="rgba(255,255,255,.55)"/>
 <path d="M455 665 A110 110 0 0 0 625 665"/><rect x="491" y="398" width="98" height="32" stroke="#fff" stroke-width="8"/>
 {arrows}
</svg>
<div id="flag" style="position:absolute;left:958px;top:388px;font:900 56px Inter;color:#F2C200;z-index:5">⚑</div>
<div class="ring" id="ring0" style="left:270px;top:515px"></div><div class="ring" id="ring1" style="left:550px;top:560px"></div>
<div class="tag" id="vt0" style="left:110px;top:680px">KERKEZ · HANDBALL? <b>VAR CHECK</b></div>
<div class="tag" id="vt1" style="left:300px;top:800px">VAN DIJK on WELBECK? <b>VAR CHECK</b></div>
{"".join(html)}
<div id="ball"></div>
<div id="goalfx"></div><div id="hit"></div>
<div class="tag" id="chav" style="left:760px;top:1040px">CHAVARRÍA</div>
<div class="card yc" id="y1" style="left:720px;top:820px"></div>
<div class="card yc" id="y2" style="left:790px;top:830px"></div>
<div class="stamp" id="red2" style="left:600px;top:820px;background:#e01b24;font-size:96px">60'<small>BARCOLA · RED</small></div>
<div class="tag" id="qm" style="left:880px;top:760px;font-size:110px;padding:0 26px">?</div>
</div>
<div class="strip"><i>MATCH EXPLAINED</i><span id="sc">3–0</span><i>PREMIER LEAGUE</i></div>
<img id="hC" src="assets/img/chelsea.svg"/><img id="hL" src="assets/img/liverpool.svg"/>
<div class="stamp" id="h30">3–0</div>
<div class="stamp" id="g17" style="left:120px;top:760px;background:#034694">17'<small>CAICEDO · HEADER</small></div>
<div class="stamp" id="g82" style="left:110px;top:780px;background:#034694">82'<small>EMEGHA</small></div>
<div class="stamp" id="g87" style="left:560px;top:780px;background:#034694">87'<small>ESTÊVÃO</small></div>
<div class="stamp" id="law"><small>IFAB · LAW 12</small>2nd YELLOW = RED</div>
<div id="sp"><img class="spc" src="assets/img/chelsea.svg"/><img class="spl" src="assets/img/liverpool.svg"/><div id="spT">SHOTS BY HALF</div>{"".join(rows_html)}<div id="redmk">60' RED · 10 MEN</div></div>
<div class="stc" id="stA" style="top:760px"><small>ALISSON · LIVERPOOL</small><b id="stAn">0</b> SAVES</div>
<div class="stc" id="stC1" style="top:640px"><small>CAICEDO · 17'</small>Headed goal</div>
<div class="stc" id="stC2" style="top:880px"><small>CAICEDO · THE THIRD GOAL</small>Won the ball back → Estêvão scores</div>
<div id="tbl"><div class="row" id="tL"><b>3rd</b><img src="assets/img/liverpool.svg"/>LIVERPOOL</div>
 <div class="row" id="tC"><b>6th</b><img src="assets/img/chelsea.svg"/>CHELSEA<span id="arr">▲</span></div></div>
<div class="stamp" id="endq"><small>BARCOLA · KICKING THE BALL AWAY</small>FIRST YELLOW: RIGHT CALL?</div>
<div class="btn" id="yes">YES</div><div class="btn" id="no">NO</div>
<div class="pan" id="pRed" style="top:1250px;width:170px;height:220px;padding:0;background:#e01b24;border-color:#fff"></div>
<div class="pan" id="pMen" style="left:240px;top:1260px;width:300px"><small>LIVERPOOL</small><span id="men">11</span> MEN</div>
<div class="pan" id="pVar" style="top:1250px"><small>PL MATCH CENTRE</small>Referee's call checked and confirmed by VAR</div>
<div class="pan" id="pY1" style="top:1250px"><small>YELLOW 1 · BARCOLA</small>Kicked the ball away</div>
<div class="pan" id="pY2" style="top:1490px"><small>YELLOW 2 · 60'</small>Foul on Chavarría</div>
{"".join(people)}
{"".join(txt)}
</div>
{svg_av}
<audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="{END}" data-track-index="10" data-volume="1"></audio>
{sfx_html}
<script>
window.__timelines=window.__timelines||{{}};
{init_js}
const tl=gsap.timeline({{paused:true}});
tl.set("#mouth",{{opacity:0}},0);tl.set("#mClosed",{{opacity:1}},0);
tl.set("#ring0,#ring1,#vt0,#vt1,#flag,#goalfx,#hit,#chav,#y1,#y2,#red2,#qm,#g17,#g82,#g87,#law,#sp,#stA,#stC1,#stC2,#redmk,#tbl,#endq,#yes,#no,#pRed,#pMen,#pVar,#pY1,#pY2",{{opacity:0}},0);
{chr(10).join(js)}
tl.to({{}},{{duration:0.01}},{END-0.01:.2f});
window.__timelines["main"]=tl;
</script>
</div></body></html>'''
open('index.html', 'w').write(html_out)
print('END', END, 'sfx', len(sfx))
