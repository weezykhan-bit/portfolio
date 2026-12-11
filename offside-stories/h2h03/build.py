# H2H-03 match-day head-to-head Reel, Manchester City v Chelsea (Sat 12 Dec 2026, 17:30 UK / 23:00 IST, Etihad). Pattern: h2h02/build.py.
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

MC, CH, Y, DG = '#6CABDD', '#034694', '#FFE600', '#6b6f78'
MCT, CHT = '#0A0A0A', '#FFFFFF'  # text colour on each team fill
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
def badge(team):
    return {'CHE': (CH, CHT, 'CHE', 'WIN'), 'MCI': (MC, MCT, 'CITY', 'WIN'), 'D': (DG, '#fff', 'DRAW', ''), 'P': (DG, '#fff', 'PENS', 'CITY 4–3')}[team]

# scene windows: A record (lines 0-1), B Europe (2), C finals (3), D last five (4), E cabinet (5), F tonight (6), G CTA (7)
SC = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
T0 = [0, s[2] - 0.1, s[3] - 0.1, s[4] - 0.1, s[5] - 0.1, s[6] - 0.1, s[7] - 0.1, END]
for i, k in enumerate(SC):
    if i: J(f'tl.set("#sc{k}",{{opacity:0}},0);tl.set("#sc{k}",{{opacity:1}},{T0[i]:.3f});')
    if i < len(SC) - 1: J(f'tl.to("#sc{k}",{{opacity:0,y:-30,duration:0.12}},{T0[i+1]-0.12:.3f});')
    if i: J(f'tl.fromTo("#sc{k}",{{y:60}},{{y:0,duration:0.3,ease:"power3.out",immediateRender:false}},{T0[i]:.3f});'); X('whoosh.mp3', T0[i] - 0.08, 0.57, 0.35)
J('tl.fromTo("#cam",{scale:1.07},{scale:1,duration:1.6,ease:"power2.out"},0);')
def punch(t, a=1.035):
    J(f'tl.fromTo("#cam",{{scale:{a}}},{{scale:1,duration:0.4,ease:"power2.out",immediateRender:false}},{t:.3f});')

H = []
# ---------------- A: bar race City 69 / draws 43 / Chelsea 71 (all competitions, shoot-outs = draws)
BASE = 1390; K = 7.5
BARS = [('m', 100, 69, MC, MCT, 'CITY WINS'), ('d', 405, 43, DG, '#fff', 'DRAWS'), ('c', 710, 71, CH, CHT, 'CHELSEA WINS')]
a = []
for k, x, v, c, tc, lab in BARS:
    h = round(v * K)
    a.append(f'<div class="bar" id="bar{k}" style="left:{x}px;top:{BASE-h}px;height:{h}px;background:{c}"><b class="val" id="val{k}" style="color:{tc}">{round(v * 0.6)}</b></div>')
    a.append(f'<div class="blab" id="lab{k}" style="left:{x-35}px;top:{BASE+18}px"><span style="background:{c};color:{tc}">{lab}</span></div>')
    if k != 'd':
        a.append(f'<img class="bc" id="cr{k}" src="assets/img/crest_{"mcfc" if k=="m" else "cfc"}.png" style="left:{x+30}px;top:{BASE-h-190}px;width:170px"/>')
a.append('<div id="lead" class="stamp" style="left:372px;top:660px">2 APART</div>')
a.append(f'<div class="fine" style="left:100px;top:{BASE+82}px">183 games · all competitions · penalty shoot-outs counted as draws</div>')
H.append(f'<div class="sc" id="scA"><div id="base" style="top:{BASE}px"></div>{"".join(a)}</div>')
for k, x, v, c, tc, lab in BARS:
    h = round(v * K)
    t0 = 0.0 if k != 'd' else 0.35
    dur = 1.25
    J(f'tl.fromTo("#bar{k}",{{scaleY:0.6}},{{scaleY:1,duration:{dur},ease:"power2.out",immediateRender:false}},{t0:.3f});tl.set("#bar{k}",{{scaleY:0}},0);')
    num(f'V{k}', f'val{k}', round(v * 0.6), v, t0, dur)
    if k != 'd':
        J(f'tl.fromTo("#cr{k}",{{y:{round(h*0.4)},opacity:1}},{{y:0,opacity:1,duration:{dur},ease:"power2.out",immediateRender:false}},{t0:.3f});')
    pop(f'#lab{k}', t0 + 0.05, 'opacity:0,y:20', 'opacity:1,y:0', 0.25, 'power2.out')
X('slam_title.wav', 0.0, 0.5, 0.55); X('typing.mp3', 0.05, 1.3, 0.3); X('boom_deep.wav', 1.3, 0.33, 0.5)
t2 = s[0] + S[0]['dur'] * 0.80
pop('#lead', t2, 'scale:3,opacity:0,rotation:8', 'scale:1,opacity:1,rotation:-6')
J(f'tl.to("#lead",{{opacity:0,scale:0.6,duration:0.15}},{s[1]+0.05:.3f});')
X('slam_title.wav', t2, 0.5, 0.5); punch(t2 + 0.16)
pulse('#valc', s[1] + 0.3, 1.25); X('tick_wood.wav', s[1] + 0.3, 0.15, 0.5)
pulse('#valm', s[1] + 1.3, 1.25); X('tick_wood.wav', s[1] + 1.3, 0.15, 0.5)
pulse('#vald', s[1] + 2.4, 1.3); X('pop.mp3', s[1] + 2.4, 0.7, 0.45)

def rows(scid, chip, R, t0, h=150, gap=160, top=655):
    out = [f'<div class="chip" style="left:100px;top:600px">{chip}</div>']
    for i, (team, sc_, meta) in enumerate(R):
        c, tc, big, small = badge(team)
        out.append(f'<div class="row" id="{scid}{i}" style="top:{top+i*gap}px;height:{h}px"><em style="background:{c};color:{tc}"><big>{big}</big><small>{small}</small></em><b>{sc_}</b><span>{meta}</span></div>')
    for i in range(len(R)):
        t = t0 + 0.1 + i * 0.18
        pop(f'#{scid}{i}', t, 'x:-700,opacity:0', 'x:0,opacity:1', 0.28, 'power3.out')
        X('click-soft.mp3', t + 0.1, 0.3, 0.45)
    return out

# ---------------- B: Europe, 3 meetings, 3 Chelsea wins
EU = [('CHE', 'CHELSEA 1–0 MAN CITY', '14 Apr 1971 · Cup Winners\' Cup semi, 1st leg'),
      ('CHE', 'MAN CITY 0–1 CHELSEA', '28 Apr 1971 · Cup Winners\' Cup semi, 2nd leg'),
      ('CHE', 'MAN CITY 0–1 CHELSEA', '29 May 2021 · Champions League final')]
b = rows('eu', 'EUROPEAN MEETINGS · 3', EU, T0[1])
b.append('<div id="zero"><b>3–0</b><span>CHELSEA<br>IN EUROPE</span></div>')
H.append(f'<div class="sc" id="scB">{"".join(b)}</div>')
tz = s[2] + 0.9
pop('#zero', tz, 'scale:2.4,opacity:0,rotation:6', 'scale:1,opacity:1,rotation:-2', 0.2)
X('slam_title.wav', tz, 0.5, 0.55); punch(tz + 0.15)

# ---------------- C: four cup finals
FIN = [('CHE', 'CHELSEA WON', '23 Mar 1986 · Full Members\' Cup final'),
       ('P', '0–0 · CITY ON PENS', '24 Feb 2019 · League Cup final · Wembley'),
       ('CHE', 'MAN CITY 0–1 CHELSEA', '29 May 2021 · Champions League final'),
       ('MCI', 'CHELSEA 0–1 MAN CITY', '16 May 2026 · FA Cup final · Wembley')]
c_ = rows('fi', 'CUP FINALS BETWEEN THEM · 4', FIN, T0[2], h=140, gap=152)
c_.append(f'<div class="fine" style="left:100px;top:{655+4*152+14}px">Shoot-out counted as a draw · Community Shield not counted</div>')
H.append(f'<div class="sc" id="scC">{"".join(c_)}</div>')
tp = s[3] + S[3]['dur'] * 0.78
J(f'tl.fromTo("#fi1",{{scale:1}},{{scale:1.05,duration:0.14,yoyo:true,repeat:1,immediateRender:false}},{tp:.3f});'); X('tick_wood.wav', tp, 0.15, 0.55)

# ---------------- D: last five meetings (newest first)
L5 = [('MCI', 'CHELSEA 0–1 MAN CITY', '16 May 2026 · FA Cup final'),
      ('MCI', 'CHELSEA 0–3 MAN CITY', '12 Apr 2026 · Premier League'),
      ('D', 'MAN CITY 1–1 CHELSEA', '4 Jan 2026 · Premier League'),
      ('MCI', 'MAN CITY 3–1 CHELSEA', '25 Jan 2025 · Premier League'),
      ('MCI', 'CHELSEA 0–2 MAN CITY', '18 Aug 2024 · Premier League')]
d = rows('r', 'LAST 5 MEETINGS · NEWEST FIRST', L5, T0[3], h=128, gap=145)
d.append(f'<div class="fine" id="lastw" style="left:100px;top:{655+5*145+20}px">Chelsea\'s last win over City: 1–0, May 2021</div>')
H.append(f'<div class="sc" id="scD">{"".join(d)}</div>')
pop('#lastw', T0[3] + 0.5, 'opacity:0,y:16', 'opacity:1,y:0', 0.25, 'power2.out')
tf = s[4] + 1.2
J(f'tl.fromTo("#r0,#r1,#r3,#r4",{{scale:1}},{{scale:1.04,duration:0.12,yoyo:true,repeat:1,stagger:0.08,immediateRender:false}},{tf:.3f});')
X('slam_title.wav', tf, 0.5, 0.45); punch(tf + 0.1)

# ---------------- E: trophy cabinet
CAB = [('LEAGUE TITLES', 10, 6), ('FA CUPS', 8, 8), ('LEAGUE CUPS', 9, 5), ('CHAMPIONS LEAGUES', 1, 2)]
eh = ['<div class="chip" style="left:100px;top:600px">TROPHY CABINET · AS OF DEC 2026</div>']
y = 655; order = []
for j, (lab, nm, nc) in enumerate(CAB):
    eh.append(f'<div class="clab" id="cl{j}" style="top:{y}px">{lab}</div>'); y += 44
    for team, n, col, tc in [('CITY', nm, MC, MCT), ('CHELSEA', nc, CH, CHT)]:
        eh.append(f'<div class="tm" style="top:{y}px;background:{col};color:{tc}">{team}</div>')
        for q in range(n):
            eh.append(f'<div class="ic" id="ic{j}{team}{q}" style="left:{290+q*44}px;top:{y+3}px">{cup(col, 30, "#fff", 3)}</div>')
        eh.append(f'<b class="cn" id="cn{j}{team}" style="top:{y-10}px">0</b>')
        order.append((j, team, n)); y += 54
    y += 26
H.append(f'<div class="sc" id="scE">{"".join(eh)}</div>')
for j, team, n in order:
    t = T0[4] + 0.15 + j * 0.4 + (0.12 if team == 'CHELSEA' else 0)
    st = min(0.035, 0.5 / n)
    J(f'tl.fromTo("[id^=ic{j}{team}]",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"back.out(2.5)",stagger:{st},immediateRender:false}},{t:.3f});tl.set("[id^=ic{j}{team}]",{{opacity:0}},0);')
    num(f'VE{j}{team}', f'cn{j}{team}', 0, n, t, st * n + 0.1, 'none')
    X('tick_wood.wav', t, 0.15, 0.4)
tl1 = s[5] + 0.5; te = s[5] + S[5]['dur'] * 0.62
X('pop.mp3', tl1, 0.7, 0.4); X('slam_title.wav', te, 0.5, 0.45)
pulse('#cn0CITY,#cn0CHELSEA', tl1, 1.2)
pulse('#cn3CHELSEA', te, 1.35); punch(te + 0.1)

# ---------------- F: tonight, game 184
f = ['<img class="big" id="fcm" src="assets/img/crest_mcfc.png" style="left:110px;top:640px;width:320px;height:320px"/>',
     '<div id="fv">v</div>',
     '<img class="big" id="fcc" src="assets/img/crest_cfc.png" style="left:650px;top:640px;width:320px;height:320px"/>',
     '<div id="no200"><span>GAME Nº</span><b id="n200">0</b></div>',
     '<div id="today">TONIGHT · 17:30 UK · 23:00 IST<br><small>ETIHAD STADIUM · PREMIER LEAGUE</small></div>']
H.append(f'<div class="sc" id="scF">{"".join(f)}</div>')
pop('#fcm', T0[5] + 0.05, 'x:-300,opacity:0,rotation:-20', 'x:0,opacity:1,rotation:0', 0.3, 'power3.out')
pop('#fcc', T0[5] + 0.15, 'x:300,opacity:0,rotation:20', 'x:0,opacity:1,rotation:0', 0.3, 'power3.out')
pop('#fv', T0[5] + 0.4, 'scale:3,opacity:0', 'scale:1,opacity:1')
pop('#no200', T0[5] + 0.5, 'opacity:0,y:30', 'opacity:1,y:0', 0.25, 'power3.out')
num('VN200', 'n200', 140, 184, T0[5] + 0.5, 1.4, 'power3.out')
pop('#today', s[6] + 2.0, 'scale:2,opacity:0,rotation:-8', 'scale:1,opacity:1,rotation:-2')
X('slam_title.wav', T0[5] + 0.4, 0.5, 0.5); X('typing.mp3', T0[5] + 0.5, 1.4, 0.25); X('boom_deep.wav', T0[5] + 1.9, 0.33, 0.5)
X('impact-bass-1.mp3', s[6] + 2.0, 2.1, 0.4); punch(s[6] + 2.15)

# ---------------- G: CTA
g = [f'<div class="btn" id="btm" style="top:820px;background:{MC};color:{MCT}"><img src="assets/img/crest_mcfc.png"/>CITY</div>',
     f'<div class="btn" id="btc" style="top:1030px;background:{CH};color:{CHT}"><img src="assets/img/crest_cfc.png"/>CHELSEA</div>',
     '<div id="cmt">COMMENT YOUR PICK ↓</div>']
H.append(f'<div class="sc" id="scG">{"".join(g)}</div>')
pop('#btm', T0[6] + 0.1, 'x:-700,opacity:0', 'x:0,opacity:1', 0.3, 'power3.out')
pop('#btc', T0[6] + 0.2, 'x:700,opacity:0', 'x:0,opacity:1', 0.3, 'power3.out')
pop('#cmt', s[7] + 1.2, 'opacity:0,y:20', 'opacity:1,y:0', 0.25, 'power2.out')
nb = int((END - s[7] - 1.0) / 0.5)
J(f'tl.to("#btm",{{scale:1.06,duration:0.25,yoyo:true,repeat:{max(1, nb*2-1)},ease:"sine.inOut"}},{s[7]+1.0:.3f});')
J(f'tl.to("#btc",{{scale:1.06,duration:0.25,yoyo:true,repeat:{max(1, nb*2-1)},ease:"sine.inOut"}},{s[7]+1.25:.3f});')
X('sting_reveal.wav', T0[6], 0.81, 0.5)

# ---------------- captions (word by word)
txt = []
for n, x in enumerate(S):
    ws = re.findall(r'\*[^*]+\*\S*|\S+', x['show']); spans = []
    for k, w in enumerate(ws):
        bare = w.strip('.,?:')
        if w.startswith('*'): q = w.rindex('*'); w2 = f'<b class="hot">{w[1:q]}</b>{w[q+1:]}'
        elif bare == 'CITY': w2 = f'<b class="hot" style="background:{MC};color:{MCT}">{bare}</b>{w[len(bare):]}'
        elif bare == 'CHELSEA': w2 = f'<b class="hot" style="background:{CH};color:{CHT}">{bare}</b>{w[len(bare):]}'
        else: w2 = w
        spans.append(f'<span class="w" id="l{n}w{k}">{w2}</span>')
        tk = 0.0 if n == 0 else ( s[n] + (e[n] - s[n]) * 0.85 * k / len(ws))
        if n == 0: continue  # hook line fully readable on frame 0
        J(f'tl.fromTo("#l{n}w{k}",{{opacity:0,y:22,scale:1.25}},{{opacity:1,y:0,scale:1,duration:0.12,ease:"power2.out",immediateRender:false}},{tk:.3f});tl.set("#l{n}w{k}",{{opacity:0}},0);')
    txt.append(f'<div class="ln{" end" if n == len(S)-1 else ""}{" long" if len(x["show"].replace("*",""))>40 else ""}" id="ln{n}">{" ".join(spans)}</div>')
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
#glow{{position:absolute;inset:0;background:radial-gradient(ellipse 60% 40% at 18% 52%,rgba(108,171,221,.38),transparent 70%),radial-gradient(ellipse 60% 40% at 82% 52%,rgba(3,70,148,.55),transparent 70%)}}
#cam{{position:absolute;inset:0;transform-origin:50% 45%}}
.sc{{position:absolute;inset:0}}
.strip{{position:absolute;top:196px;left:100px;width:850px;display:flex;justify-content:space-between;font:700 30px 'JetBrains Mono',monospace;color:rgba(245,245,240,.8)}}
.strip b{{color:{Y}}}
.ln{{position:absolute;left:100px;top:252px;width:860px;font:900 80px/1.08 'Inter',sans-serif;color:#F5F5F0;letter-spacing:-1.5px}}
.ln.end{{font-size:86px}}
.ln.long{{font-size:68px}}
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
.row em{{position:absolute;left:0;top:0;width:170px;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;font-style:normal}}
.row em big{{font:400 66px/1 'League Gothic',sans-serif}}
.row em small{{font:900 28px/1.1 'Inter',sans-serif}}
.row b{{position:absolute;left:196px;top:14px;font:400 64px/1 'League Gothic',sans-serif;color:#F5F5F0;letter-spacing:.5px}}
.row.r5 b{{top:10px;font-size:66px}}
.row span{{position:absolute;left:196px;bottom:16px;width:670px;font:600 30px/1.2 'Inter',sans-serif;color:rgba(245,245,240,.85);white-space:nowrap}}
.row.r5 span{{bottom:12px;font-size:28px}}
#zero{{position:absolute;left:100px;top:1160px;width:850px;height:300px;background:{Y};border:8px solid #fff;border-radius:24px;display:flex;align-items:center;gap:36px;padding-left:56px;color:#0A0A0A;z-index:8;box-shadow:0 14px 0 rgba(0,0,0,.45)}}
#zero b{{font:400 220px/1 'League Gothic',sans-serif;margin-top:20px}}
#zero span{{font:900 52px/1.05 'Inter',sans-serif}}

.clab{{position:absolute;left:100px;font:800 30px 'JetBrains Mono',monospace;color:{Y}}}
.tm{{position:absolute;left:100px;width:150px;height:44px;border-radius:8px;border:2px solid rgba(255,255,255,.6);font:900 28px/40px 'Inter',sans-serif;text-align:center;color:#fff}}
.ic{{position:absolute;width:30px;height:38px}}
.cn{{position:absolute;left:790px;width:150px;text-align:right;font:400 68px/1 'League Gothic',sans-serif;color:#F5F5F0}}
.big{{position:absolute;object-fit:contain;filter:drop-shadow(0 12px 0 rgba(0,0,0,.45))}}
#fv{{position:absolute;left:470px;top:715px;width:140px;text-align:center;font:400 170px/1 'League Gothic',sans-serif;color:#F5F5F0}}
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
<div class="strip"><span>// HEAD TO HEAD</span><span>MAN CITY <b>v</b> CHELSEA</span></div>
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
