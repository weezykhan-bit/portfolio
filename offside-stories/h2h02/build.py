# H2H-02 match-day head-to-head Reel, Tottenham v Arsenal (Sun 6 Dec 2026, 16:30 UK / 22:00 IST). Pattern: h2h01/build.py.
# Layout fix from the H2H-01 review: content spans the full safe height (headline y 250-530, chart y 600-1500,
# nothing below y 1536 = bottom 20% Instagram UI, nothing above y 192), headline 80 px, fine print >= 28 px.
import json, re, numpy as np, soundfile as sf
S = json.load(open('vo/script.json')); s = [x['start'] for x in S]; e = [x['start'] + x['dur'] for x in S]
END = round(e[-1] + 1.1, 2)
sr = 24000; vo = np.zeros(int(END * sr))
for i, x in enumerate(S):
    a, _ = sf.read(f'vo/p{i:03d}.wav'); k = int(x['start'] * sr); vo[k:k + len(a)] = a
sf.write('assets/audio/vo.wav', vo, sr)
json.dump(dict(s=s, e=e, END=END), open('vo/times.json', 'w'))

SP, AR, Y, DG = '#132257', '#EF0107', '#FFE600', '#6b6f78'
SPL, ARL = '#9db4f0', '#ff8a8a'  # light tints for text on black
js = []; sfx = []
def J(x): js.append(x)
def X(name, t, d, v=0.5): sfx.append((name, round(t, 3), d, v))
def num(var, el, a, b, t, d, ease='power2.out', suf=''):
    J(f'tl.fromTo({var},{{v:{a}}},{{v:{b},duration:{d},ease:"{ease}",immediateRender:false,onUpdate:function(){{document.getElementById("{el}").textContent=Math.round(this.targets()[0].v)+"{suf}"}}}},{t:.3f});')
def pop(sel, t, fr='scale:2.2,opacity:0', to='scale:1,opacity:1', d=0.16, ease='power4.in'):
    J(f'tl.fromTo("{sel}",{{{fr}}},{{{to},duration:{d},ease:"{ease}",immediateRender:false}},{t:.3f});tl.set("{sel}",{{opacity:0}},0);')
def pulse(sel, t, a=1.06):
    J(f'tl.fromTo("{sel}",{{scale:1}},{{scale:{a},duration:0.16,yoyo:true,repeat:1,immediateRender:false}},{t:.3f});')
def cup(fill, w, stroke='#fff', sw=2.5):
    h = round(w * 1.25)
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 40 50"><g fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round">'
            '<path d="M9 8 H3 C3 17 6 20 10 20" fill="none"/><path d="M31 8 H37 C37 17 34 20 30 20" fill="none"/>'
            '<path d="M8 3 H32 V15 C32 25 26 30 20 30 C14 30 8 25 8 15 Z"/><rect x="17.5" y="30" width="5" height="8"/>'
            '<rect x="11" y="38" width="18" height="7" rx="1.5"/></g></svg>')

# scene windows: A hook+draws, B semis+final, D last five, E cabinet, F today, G CTA
SC = ['A', 'B', 'D', 'E', 'F', 'G']
T0 = [0, s[2] - 0.1, s[4] - 0.1, s[5] - 0.1, s[6] - 0.1, s[7] - 0.1, END]
for i, k in enumerate(SC):
    if i: J(f'tl.set("#sc{k}",{{opacity:0}},0);tl.set("#sc{k}",{{opacity:1}},{T0[i]:.3f});')
    if i < 5: J(f'tl.to("#sc{k}",{{opacity:0,y:-30,duration:0.12}},{T0[i+1]-0.12:.3f});')
    if i: J(f'tl.fromTo("#sc{k}",{{y:60}},{{y:0,duration:0.3,ease:"power3.out",immediateRender:false}},{T0[i]:.3f});'); X('whoosh.mp3', T0[i] - 0.08, 0.57, 0.35)
J('tl.fromTo("#cam",{scale:1.06},{scale:1,duration:1.5,ease:"power2.out"},0);')
def punch(t, a=1.035):
    J(f'tl.fromTo("#cam",{{scale:{a}}},{{scale:1,duration:0.4,ease:"power2.out",immediateRender:false}},{t:.3f});')

H = []
# ---------------- A: bar race 61 / 52 / 86 (all competitive meetings since 1909)
BASE = 1390; K = 7.5
BARS = [('s', 100, 61, SP, 'SPURS WINS'), ('d', 405, 52, DG, 'DRAWS'), ('a', 710, 86, AR, 'ARSENAL WINS')]
a = []
for k, x, v, c, lab in BARS:
    h = round(v * K)
    a.append(f'<div class="bar" id="bar{k}" style="left:{x}px;top:{BASE-h}px;height:{h}px;background:{c}"><b class="val" id="val{k}">0</b></div>')
    a.append(f'<div class="blab" id="lab{k}" style="left:{x-35}px;top:{BASE+18}px"><span style="background:{c}">{lab}</span></div>')
    if k != 'd':
        cw = 120 if k == 's' else 150
        a.append(f'<img class="bc" id="cr{k}" src="assets/img/crest_{"thfc" if k=="s" else "afc"}.png" style="left:{x+115-cw//2}px;top:{BASE-h-190}px;width:{cw}px"/>')
a.append('<div id="lead" class="stamp" style="left:395px;top:640px">+25</div>')
a.append(f'<div class="fine" style="left:100px;top:{BASE+82}px">Competitive meetings since 1909 · all competitions</div>')
H.append(f'<div class="sc" id="scA"><div id="base" style="top:{BASE}px"></div>{"".join(a)}</div>')
for k, x, v, c, lab in BARS:
    h = round(v * K)
    t0 = 0.0 if k != 'd' else s[1] + 0.1
    dur = 1.6 if k != 'd' else 1.0
    J(f'tl.fromTo("#bar{k}",{{scaleY:{0.15 if k!="d" else 0}}},{{scaleY:1,duration:{dur},ease:"power2.out",immediateRender:false}},{t0:.3f});tl.set("#bar{k}",{{scaleY:0}},0);')
    num(f'V{k}', f'val{k}', 0, v, t0, dur)
    if k != 'd':
        J(f'tl.fromTo("#cr{k}",{{y:{round(h*0.85)},opacity:1}},{{y:0,opacity:1,duration:{dur},ease:"power2.out",immediateRender:false}},{t0:.3f});')
    pop(f'#lab{k}', t0 + 0.05, 'opacity:0,y:20', 'opacity:1,y:0', 0.25, 'power2.out')
X('slam_title.wav', 0.0, 0.5, 0.55); X('typing.mp3', 0.05, 1.4, 0.3); X('boom_deep.wav', 1.6, 0.33, 0.5)
t25 = s[0] + S[0]['dur'] * 0.82
pop('#lead', t25, 'scale:3,opacity:0,rotation:8', 'scale:1,opacity:1,rotation:-6')
J(f'tl.to("#lead",{{opacity:0,scale:0.6,duration:0.15}},{s[1]+0.05:.3f});')
X('slam_title.wav', t25, 0.5, 0.5); punch(t25 + 0.16)
pulse('#vala', t25 + 0.1, 1.25)
X('tick_wood.wav', s[1] + 0.15, 0.15, 0.5); X('pop.mp3', s[1] + 1.1, 0.7, 0.45)
pulse('#vald', s[1] + 1.1, 1.3)

# ---------------- B: three FA Cup semi-finals, then "cup finals between them: 0"
SEMI = [('1991', 'SPURS', SP, 'TOTTENHAM 3–1 ARSENAL', 'FA Cup semi-final · Wembley'),
        ('1993', 'ARSENAL', AR, 'ARSENAL 1–0 TOTTENHAM', 'FA Cup semi-final · Wembley'),
        ('2001', 'ARSENAL', AR, 'ARSENAL 2–1 TOTTENHAM', 'FA Cup semi-final · Old Trafford')]
b = ['<div class="chip" style="left:100px;top:600px">FA CUP SEMI-FINALS · 3</div>']
for i, (yr, w, c, sc_, meta) in enumerate(SEMI):
    b.append(f'<div class="row" id="sm{i}" style="top:{655+i*165}px"><em style="background:{c}"><big>{yr}</big><small>{w}</small></em><b>{sc_}</b><span>{meta}</span></div>')
b.append('<div id="zero"><b>0</b><span>CUP FINALS<br>BETWEEN THEM.<br><i>EVER.</i></span></div>')
H.append(f'<div class="sc" id="scB">{"".join(b)}</div>')
for i in range(3):
    t = T0[1] + 0.1 + i * 0.22
    pop(f'#sm{i}', t, 'x:-700,opacity:0', 'x:0,opacity:1', 0.28, 'power3.out')
    X('click-soft.mp3', t + 0.1, 0.3, 0.45)
pulse('#sm1,#sm2', s[2] + 2.2, 1.04); X('tick_wood.wav', s[2] + 2.2, 0.15, 0.55)
tz = s[3] + 0.3
pop('#zero', tz, 'scale:2.4,opacity:0,rotation:6', 'scale:1,opacity:1,rotation:-2', 0.2)
X('slam_title.wav', tz, 0.5, 0.55); X('boom_deep.wav', s[3] + 1.15, 0.33, 0.5); punch(s[3] + 1.15)
J(f'tl.fromTo("#zero i",{{scale:1}},{{scale:1.25,duration:0.16,yoyo:true,repeat:1,immediateRender:false}},{s[3]+1.15:.3f});')

# ---------------- D: last five meetings (newest first), all Arsenal wins
L5 = [('22 Feb 2026 · at Tottenham · Premier League', 'TOTTENHAM 1–4 ARSENAL'),
      ('23 Nov 2025 · at Emirates · Premier League', 'ARSENAL 4–1 TOTTENHAM'),
      ('15 Jan 2025 · at Emirates · Premier League', 'ARSENAL 2–1 TOTTENHAM'),
      ('15 Sep 2024 · at Tottenham · Premier League', 'TOTTENHAM 0–1 ARSENAL'),
      ('28 Apr 2024 · at Tottenham · Premier League', 'TOTTENHAM 2–3 ARSENAL')]
d = ['<div class="chip" style="left:100px;top:600px">LAST 5 DERBIES · NEWEST FIRST</div>']
for i, (meta, sc_) in enumerate(L5):
    d.append(f'<div class="row r5" id="r{i}" style="top:{655+i*145}px"><em style="background:{AR}"><big>ARS</big><small>WIN</small></em><b>{sc_}</b><span>{meta}</span></div>')
d.append(f'<div class="fine" id="lastw" style="left:100px;top:{655+5*145+20}px">Spurs\' last derby win: 3–0, May 2022</div>')
H.append(f'<div class="sc" id="scD">{"".join(d)}</div>')
for i in range(5):
    t = T0[2] + 0.1 + i * 0.16
    pop(f'#r{i}', t, 'x:-700,opacity:0', 'x:0,opacity:1', 0.28, 'power3.out')
    X('click-soft.mp3', t + 0.1, 0.3, 0.45)
pop('#lastw', T0[2] + 0.4, 'opacity:0,y:16', 'opacity:1,y:0', 0.25, 'power2.out')
tf = s[4] + 1.55
J(f'tl.fromTo(".r5",{{scale:1}},{{scale:1.04,duration:0.12,yoyo:true,repeat:1,stagger:0.08,immediateRender:false}},{tf:.3f});')
X('slam_title.wav', tf, 0.5, 0.45); punch(tf + 0.1)

# ---------------- E: trophy cabinet, icons stack in
CAB = [('LEAGUE TITLES', 2, 14), ('FA CUPS', 8, 14), ('LEAGUE CUPS', 4, 2), ('EUROPEAN TROPHIES', 4, 2)]
eh = ['<div class="chip" style="left:100px;top:600px">TROPHY CABINET · MAJOR HONOURS</div>']
y = 655; order = []
for j, (lab, ns, na) in enumerate(CAB):
    eh.append(f'<div class="clab" id="cl{j}" style="top:{y}px">{lab}</div>'); y += 44
    for team, n, col in [('SPURS', ns, SP), ('ARSENAL', na, AR)]:
        eh.append(f'<div class="tm" style="top:{y}px;background:{col}">{team}</div>')
        for q in range(n):
            eh.append(f'<div class="ic" id="ic{j}{team}{q}" style="left:{270+q*36}px;top:{y+3}px">{cup(col, 30, "#fff", 3)}</div>')
        eh.append(f'<b class="cn" id="cn{j}{team}" style="top:{y-10}px">0</b>')
        order.append((j, team, n)); y += 54
    y += 26
eh.append(f'<div class="fine" style="left:100px;top:{y+6}px;width:850px;font-size:28px" id="eufine">European trophies · Spurs: 1963, 1972, 1984, 2025 · Arsenal: 1970, 1994</div>')
H.append(f'<div class="sc" id="scE">{"".join(eh)}</div>')
pop('#eufine', T0[3] + 0.3, 'opacity:0,y:16', 'opacity:1,y:0', 0.25, 'power2.out')
for j, team, n in order:
    t = T0[3] + 0.15 + j * 0.5 + (0.12 if team == 'ARSENAL' else 0)
    st = min(0.035, 0.5 / n)
    J(f'tl.fromTo("[id^=ic{j}{team}]",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"back.out(2.5)",stagger:{st},immediateRender:false}},{t:.3f});tl.set("[id^=ic{j}{team}]",{{opacity:0}},0);')
    num(f'VE{j}{team}', f'cn{j}{team}', 0, n, t, st * n + 0.1, 'none')
    X('tick_wood.wav', t, 0.15, 0.4)
tl1 = s[5] + 0.6; te = s[5] + 2.6
X('pop.mp3', tl1, 0.7, 0.4); X('slam_title.wav', te, 0.5, 0.45)
pulse('#cn0SPURS,#cn0ARSENAL', tl1, 1.2)
pulse('#cn3SPURS', te, 1.35); punch(te + 0.1)

# ---------------- F: today, derby 200
f = ['<img class="big" id="fcs" src="assets/img/crest_thfc.png" style="left:150px;top:610px;width:260px"/>',
     '<div id="fv">v</div>',
     '<img class="big" id="fca" src="assets/img/crest_afc.png" style="left:640px;top:610px;width:300px"/>',
     '<div id="no200"><span>DERBY Nº</span><b id="n200">0</b></div>',
     '<div id="today">TODAY · 16:30 UK · 22:00 IST<br><small>TOTTENHAM HOTSPUR STADIUM</small></div>']
H.append(f'<div class="sc" id="scF">{"".join(f)}</div>')
pop('#fcs', T0[4] + 0.05, 'x:-300,opacity:0,rotation:-20', 'x:0,opacity:1,rotation:0', 0.3, 'power3.out')
pop('#fca', T0[4] + 0.15, 'x:300,opacity:0,rotation:20', 'x:0,opacity:1,rotation:0', 0.3, 'power3.out')
pop('#fv', T0[4] + 0.4, 'scale:3,opacity:0', 'scale:1,opacity:1')
pop('#no200', T0[4] + 0.5, 'opacity:0,y:30', 'opacity:1,y:0', 0.25, 'power3.out')
num('VN200', 'n200', 150, 200, T0[4] + 0.5, 1.4, 'power3.out')
pop('#today', s[6] + 2.2, 'scale:2,opacity:0,rotation:-8', 'scale:1,opacity:1,rotation:-2')
X('slam_title.wav', T0[4] + 0.4, 0.5, 0.5); X('typing.mp3', T0[4] + 0.5, 1.4, 0.25); X('boom_deep.wav', T0[4] + 1.9, 0.33, 0.5)
X('impact-bass-1.mp3', s[6] + 2.2, 2.1, 0.4); punch(s[6] + 2.35)

# ---------------- G: CTA
g = [f'<div class="btn" id="bts" style="top:820px;background:{SP}"><img src="assets/img/crest_thfc.png"/>SPURS</div>',
     f'<div class="btn" id="bta" style="top:1030px;background:{AR}"><img src="assets/img/crest_afc.png"/>ARSENAL</div>',
     '<div id="cmt">COMMENT YOUR PICK ↓</div>']
H.append(f'<div class="sc" id="scG">{"".join(g)}</div>')
pop('#bts', T0[5] + 0.1, 'x:-700,opacity:0', 'x:0,opacity:1', 0.3, 'power3.out')
pop('#bta', T0[5] + 0.2, 'x:700,opacity:0', 'x:0,opacity:1', 0.3, 'power3.out')
pop('#cmt', s[7] + 1.2, 'opacity:0,y:20', 'opacity:1,y:0', 0.25, 'power2.out')
nb = int((END - s[7] - 1.0) / 0.5)
J(f'tl.to("#bts",{{scale:1.06,duration:0.25,yoyo:true,repeat:{max(1, nb*2-1)},ease:"sine.inOut"}},{s[7]+1.0:.3f});')
J(f'tl.to("#bta",{{scale:1.06,duration:0.25,yoyo:true,repeat:{max(1, nb*2-1)},ease:"sine.inOut"}},{s[7]+1.25:.3f});')
X('sting_reveal.wav', T0[5], 0.81, 0.5)

# ---------------- captions (word by word)
txt = []
for n, x in enumerate(S):
    ws = re.findall(r'\*[^*]+\*\S*|\S+', x['show']); spans = []
    for k, w in enumerate(ws):
        bare = w.strip('.,?:')
        if w.startswith('*'): q = w.rindex('*'); w2 = f'<b class="hot">{w[1:q]}</b>{w[q+1:]}'
        elif bare == 'SPURS': w2 = f'<b class="hot" style="background:{SP};color:#fff">{bare}</b>{w[len(bare):]}'
        elif bare == 'ARSENAL': w2 = f'<b class="hot" style="background:{AR};color:#fff">{bare}</b>{w[len(bare):]}'
        else: w2 = w
        spans.append(f'<span class="w" id="l{n}w{k}">{w2}</span>')
        tk = 0.0 if (n == 0 and k == 0) else s[n] + (e[n] - s[n]) * 0.85 * k / len(ws)
        if n == 0 and k == 0:
            J('tl.fromTo("#l0w0",{opacity:1,scale:1.5},{scale:1,duration:0.35,ease:"power3.out"},0);'); continue
        J(f'tl.fromTo("#l{n}w{k}",{{opacity:0,y:22,scale:1.25}},{{opacity:1,y:0,scale:1,duration:0.12,ease:"power2.out",immediateRender:false}},{tk:.3f});tl.set("#l{n}w{k}",{{opacity:0}},0);')
    txt.append(f'<div class="ln{" end" if n == len(S)-1 else ""}" id="ln{n}">{" ".join(spans)}</div>')
    if n: J(f'tl.to("#ln{n-1}",{{opacity:0,duration:0.12}},{s[n]-0.12:.3f});')

sfx_html = ''.join(f'<audio id="x{i}" class="clip" src="assets/sfx/{nm}" data-start="{t:.3f}" data-duration="{d}" data-track-index="{20+i}" data-volume="{v}"></audio>' for i, (nm, t, d, v) in enumerate(sfx))
vars_ = sorted(set(re.findall(r'tl\.fromTo\((V\w+),', ''.join(js))))
stm = [q for j in js for q in re.split(r'(?<=\);)(?=tl\.)', j)]
hide = [m.group(1) for q in stm for m in [re.fullmatch(r'tl\.set\("([^"]+)",\{opacity:0\},0\);', q)] if m]
JS = chr(10).join(sorted([q for q in stm if not re.fullmatch(r'tl\.set\("([^"]+)",\{opacity:0\},0\);', q)], key=lambda q: 0 if re.fullmatch(r'tl\.set\(.*,0\);', q) else 1))
HIDE = ','.join(dict.fromkeys(hide)) + '{opacity:0}'
out = f'''<!doctype html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#0A0A0A}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0A0A0A;font-family:'Inter',sans-serif}}
#glow{{position:absolute;inset:0;background:radial-gradient(ellipse 60% 40% at 18% 52%,rgba(40,70,170,.42),transparent 70%),radial-gradient(ellipse 60% 40% at 82% 52%,rgba(239,1,7,.32),transparent 70%)}}
#cam{{position:absolute;inset:0;transform-origin:50% 45%}}
.sc{{position:absolute;inset:0}}
.strip{{position:absolute;top:196px;left:100px;width:850px;display:flex;justify-content:space-between;font:700 30px 'JetBrains Mono',monospace;color:rgba(245,245,240,.8)}}
.strip b{{color:{Y}}}
.ln{{position:absolute;left:100px;top:252px;width:860px;font:900 80px/1.08 'Inter',sans-serif;color:#F5F5F0;letter-spacing:-1.5px}}
.ln.end{{font-size:86px}}
.w{{display:inline-block}}
.hot{{background:{Y};color:#0A0A0A;padding:0 12px;border-radius:8px}}
#base{{position:absolute;left:90px;width:860px;height:10px;background:#F5F5F0;border-radius:5px;z-index:4}}
.bar{{position:absolute;width:230px;transform-origin:50% 100%;border:6px solid #F5F5F0;border-bottom:none;border-radius:16px 16px 0 0;z-index:3}}
.val{{display:block;text-align:center;margin-top:8px;font:400 128px/1 'League Gothic',sans-serif;color:#fff}}
.blab{{position:absolute;width:300px;white-space:nowrap;text-align:center;font:900 30px 'Inter',sans-serif;z-index:4;color:#fff}}
.blab span{{padding:4px 12px;border-radius:8px;border:2px solid rgba(255,255,255,.6)}}
.bc{{position:absolute;height:170px;object-fit:contain;z-index:6;filter:drop-shadow(0 8px 0 rgba(0,0,0,.45))}}
.fine{{position:absolute;width:850px;font:600 28px/1.3 'JetBrains Mono',monospace;color:rgba(245,245,240,.78)}}
.stamp{{position:absolute;font:400 170px/1 'League Gothic',sans-serif;color:#0A0A0A;background:{Y};border:8px solid #fff;border-radius:22px;padding:8px 30px 0;z-index:8}}
.chip{{position:absolute;font:700 32px 'JetBrains Mono',monospace;color:{Y};letter-spacing:1px}}
.row{{position:absolute;left:100px;width:850px;height:145px;background:rgba(245,245,240,.09);border-radius:14px;overflow:hidden}}
.row.r5{{height:128px}}
.row em{{position:absolute;left:0;top:0;width:170px;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;font-style:normal;color:#fff}}
.row em big{{font:400 66px/1 'League Gothic',sans-serif}}
.row em small{{font:900 28px/1.1 'Inter',sans-serif}}
.row b{{position:absolute;left:196px;top:14px;font:400 72px/1 'League Gothic',sans-serif;color:#F5F5F0;letter-spacing:.5px}}
.row.r5 b{{top:10px;font-size:66px}}
.row span{{position:absolute;left:196px;bottom:16px;width:670px;font:600 30px/1.2 'Inter',sans-serif;color:rgba(245,245,240,.85);white-space:nowrap}}
.row.r5 span{{bottom:12px;font-size:28px}}
#zero{{position:absolute;left:100px;top:1170px;width:850px;height:300px;background:{Y};border:8px solid #fff;border-radius:24px;display:flex;align-items:center;gap:36px;padding-left:56px;color:#0A0A0A;z-index:8;box-shadow:0 14px 0 rgba(0,0,0,.45)}}
#zero b{{font:400 260px/1 'League Gothic',sans-serif;margin-top:20px}}
#zero span{{font:900 52px/1.05 'Inter',sans-serif}}
#zero i{{display:inline-block;font-style:normal;color:{AR}}}
.clab{{position:absolute;left:100px;font:800 30px 'JetBrains Mono',monospace;color:{Y}}}
.tm{{position:absolute;left:100px;width:150px;height:44px;border-radius:8px;border:2px solid rgba(255,255,255,.6);font:900 28px/40px 'Inter',sans-serif;text-align:center;color:#fff}}
.ic{{position:absolute;width:30px;height:38px}}
.cn{{position:absolute;left:790px;width:150px;text-align:right;font:400 68px/1 'League Gothic',sans-serif;color:#F5F5F0}}
.big{{position:absolute;height:380px;object-fit:contain;filter:drop-shadow(0 12px 0 rgba(0,0,0,.45))}}
#fv{{position:absolute;left:470px;top:720px;width:140px;text-align:center;font:400 170px/1 'League Gothic',sans-serif;color:#F5F5F0}}
#no200{{position:absolute;left:0;top:1030px;width:1080px;text-align:center;color:#F5F5F0}}
#no200 span{{display:block;font:800 34px 'JetBrains Mono',monospace;color:{Y};letter-spacing:3px}}
#no200 b{{display:block;font:400 190px/1 'League Gothic',sans-serif}}
#today{{position:absolute;left:100px;top:1290px;width:850px;text-align:center;font:900 46px/1.15 'Inter',sans-serif;color:#0A0A0A;background:{Y};border:6px solid #fff;border-radius:18px;padding:18px 20px;box-shadow:0 12px 0 rgba(0,0,0,.45)}}
#today small{{font-size:36px}}
.btn{{position:absolute;left:130px;width:790px;height:170px;border:7px solid #F5F5F0;border-radius:85px;display:flex;align-items:center;gap:34px;padding-left:40px;font:400 118px/1 'League Gothic',sans-serif;color:#fff;letter-spacing:3px}}
.btn img{{height:124px;width:124px;object-fit:contain;background:#fff;border-radius:50%;padding:12px}}
#cmt{{position:absolute;left:130px;top:1260px;width:790px;text-align:center;font:800 40px 'JetBrains Mono',monospace;color:{Y}}}
{HIDE}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div id="glow"></div>
<div id="cam">
{"".join(H)}
<div class="strip"><span>// HEAD TO HEAD</span><span>TOTTENHAM <b>v</b> ARSENAL</span></div>
{"".join(txt)}
</div>
<audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="{END}" data-track-index="10" data-volume="1"></audio>
{sfx_html}
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
const {",".join(f"{v}={{v:0}}" for v in vars_)};
{JS}
window.__timelines["main"]=tl;
</script>
</div></body></html>'''
open('index.html', 'w').write(out)
print('END', END, 'sfx', len(sfx), 'scenes', [round(t, 2) for t in T0])
