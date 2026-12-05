# H2H-01 match-day head-to-head Reel, Chelsea v Liverpool (Sat 5 Dec 2026, 12:30 UK). Pattern: m01b/build.py, no avatar.
import json, re, numpy as np, soundfile as sf
S = json.load(open('vo/script.json')); s = [x['start'] for x in S]; e = [x['start'] + x['dur'] for x in S]
END = round(e[-1] + 1.1, 2)
sr = 24000; vo = np.zeros(int(END * sr))
for i, x in enumerate(S):
    a, _ = sf.read(f'vo/p{i:03d}.wav'); k = int(x['start'] * sr); vo[k:k + len(a)] = a
sf.write('assets/audio/vo.wav', vo, sr)
json.dump(dict(s=s, e=e, END=END), open('vo/times.json', 'w'))

CB, LR, Y, DG = '#034694', '#C8102E', '#FFE600', '#6b6f78'
js = []; sfx = []
def J(x): js.append(x)
def X(name, t, d, v=0.5): sfx.append((name, round(t, 3), d, v))
def num(var, el, a, b, t, d, ease='power2.out', suf=''):
    J(f'tl.fromTo({var},{{v:{a}}},{{v:{b},duration:{d},ease:"{ease}",immediateRender:false,onUpdate:function(){{document.getElementById("{el}").textContent=Math.round(this.targets()[0].v)+"{suf}"}}}},{t:.3f});')
def pop(sel, t, fr='scale:2.2,opacity:0', to='scale:1,opacity:1', d=0.16, ease='power4.in'):
    J(f'tl.fromTo("{sel}",{{{fr}}},{{{to},duration:{d},ease:"{ease}",immediateRender:false}},{t:.3f});tl.set("{sel}",{{opacity:0}},0);')
def cup(fill, w, stroke='#fff', sw=2.5):
    h = round(w * 1.25)
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 40 50"><g fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round">'
            '<path d="M9 8 H3 C3 17 6 20 10 20" fill="none"/><path d="M31 8 H37 C37 17 34 20 30 20" fill="none"/>'
            '<path d="M8 3 H32 V15 C32 25 26 30 20 30 C14 30 8 25 8 15 Z"/><rect x="17.5" y="30" width="5" height="8"/>'
            '<rect x="11" y="38" width="18" height="7" rx="1.5"/></g></svg>')

# scene windows
SC = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
T0 = [0, s[2] - 0.1, s[4] - 0.1, s[5] - 0.1, s[6] - 0.1, s[7] - 0.1, s[8] - 0.1, END]
for i, k in enumerate(SC):
    if i: J(f'tl.set("#sc{k}",{{opacity:0}},0);tl.set("#sc{k}",{{opacity:1}},{T0[i]:.3f});')
    if i < 6: J(f'tl.to("#sc{k}",{{opacity:0,y:-30,duration:0.12}},{T0[i+1]-0.12:.3f});')
    if i: J(f'tl.fromTo("#sc{k}",{{y:60}},{{y:0,duration:0.3,ease:"power3.out",immediateRender:false}},{T0[i]:.3f});'); X('whoosh.mp3', T0[i] - 0.08, 0.57, 0.35)
J('tl.fromTo("#cam",{scale:1.05},{scale:1,duration:1.4,ease:"power2.out"},0);')
def punch(t, a=1.035):
    J(f'tl.fromTo("#cam",{{scale:{a}}},{{scale:1,duration:0.4,ease:"power2.out",immediateRender:false}},{t:.3f});')

H = []  # scene html
# ---------------- A: bar race 84 / 67 / 51
BASE = 1125; K = 5.0
BARS = [('c', 130, 67, CB, 'CHELSEA', 'wins'), ('d', 345, 51, DG, 'DRAWS', ''), ('l', 560, 84, LR, 'LIVERPOOL', 'wins')]
a = []
for k, x, v, c, lab, sub in BARS:
    h = round(v * K)
    a.append(f'<div class="bar" id="bar{k}" style="left:{x}px;top:{BASE-h}px;height:{h}px;background:{c}"><b class="val" id="val{k}">0</b></div>')
    a.append(f'<div class="blab" id="lab{k}" style="left:{x-20}px;top:{BASE+14}px;color:{"#fff" if k=="d" else c};{"text-shadow:0 0 0 #fff;" if k!="d" else ""}"><span style="background:{c};color:#fff;padding:2px 10px;border-radius:6px">{lab}</span></div>')
    if k != 'd':
        a.append(f'<img class="bc" id="cr{k}" src="assets/img/crest_{"cfc" if k=="c" else "lfc"}.png" style="left:{x+95-55}px;top:{BASE-h-150}px"/>')
a.append(f'<div id="lead" class="stamp" style="left:330px;top:640px;opacity:0">+17</div>')
a.append(f'<div class="fine" style="left:120px;top:{BASE+70}px">All competitions · shoot-outs counted as draws</div>')
H.append(f'<div class="sc" id="scA"><div id="base" style="top:{BASE}px"></div>{"".join(a)}</div>')
for k, x, v, c, lab, sub in BARS:
    h = round(v * K)
    t0 = 0.0 if k != 'd' else s[1] + 0.1
    dur = 1.5 if k != 'd' else 1.0
    J(f'tl.fromTo("#bar{k}",{{scaleY:{0.15 if k!="d" else 0}}},{{scaleY:1,duration:{dur},ease:"power2.out",immediateRender:false}},{t0:.3f});tl.set("#bar{k}",{{scaleY:0}},0);')
    num(f'V{k}', f'val{k}', 0, v, t0, dur)
    if k != 'd':
        J(f'tl.fromTo("#cr{k}",{{y:{round(h*0.85)},opacity:1}},{{y:0,opacity:1,duration:{dur},ease:"power2.out",immediateRender:false}},{t0:.3f});')
    pop(f'#lab{k}', t0 + 0.05, 'opacity:0,y:20', 'opacity:1,y:0', 0.25, 'power2.out')
X('slam_title.wav', 0.0, 0.5, 0.55); X('typing.mp3', 0.05, 1.3, 0.3); X('boom_deep.wav', 1.5, 0.33, 0.5)
t17 = s[0] + S[0]['dur'] * 0.80
pop('#lead', t17, 'scale:3,opacity:0,rotation:8', 'scale:1,opacity:1,rotation:-6')
J(f'tl.to("#lead",{{opacity:0,scale:0.6,duration:0.15}},{s[1]+0.05:.3f});')
X('slam_title.wav', t17, 0.5, 0.5); punch(t17 + 0.16)
J(f'tl.fromTo("#vall",{{scale:1}},{{scale:1.25,duration:0.14,yoyo:true,repeat:1,immediateRender:false}},{t17+0.1:.3f});')
X('tick_wood.wav', s[1] + 0.15, 0.15, 0.5); X('pop.mp3', s[1] + 1.1, 0.7, 0.45)
J(f'tl.fromTo("#vald",{{scale:1}},{{scale:1.3,duration:0.14,yoyo:true,repeat:1,immediateRender:false}},{s[1]+1.1:.3f});')

# ---------------- B: Champions League 3 / 5 / 2 + four ties
b = ['<div class="chip" style="left:120px;top:600px">UEFA CHAMPIONS LEAGUE · 10 MEETINGS</div>']
for k, x, v, c, lab in [('bc', 130, 3, CB, 'CHELSEA<br>WINS'), ('bd', 345, 5, DG, 'DRAWS'), ('bl', 560, 2, LR, 'LIVERPOOL<br>WINS')]:
    b.append(f'<div class="box" id="{k}" style="left:{x}px;top:670px;background:{c}"><b id="n{k}">0</b><i>{lab}</i></div>')
TIES = [('2005', 'SEMI-FINAL', 'LIVERPOOL', '1–0 agg', LR), ('2007', 'SEMI-FINAL', 'LIVERPOOL', 'on penalties', LR),
        ('2008', 'SEMI-FINAL', 'CHELSEA', '4–3 agg', CB), ('2009', 'QUARTER-FINAL', 'CHELSEA', '7–5 agg', CB)]
for i, (yr, rd, w, sc, c) in enumerate(TIES):
    b.append(f'<div class="tie" id="tie{i}" style="top:{950+i*70}px;border-left-color:{c}"><b>{yr}</b><span>{rd}</span><em style="background:{c}">{w}</em><small>{sc}</small></div>')
H.append(f'<div class="sc" id="scB">{"".join(b)}</div>')
tB = s[2] + 0.9
for i, (k, v) in enumerate([('bc', 3), ('bd', 5), ('bl', 2)]):
    pop(f'#{k}', T0[1] + 0.05 + i * 0.1, 'scale:0.4,opacity:0', 'scale:1,opacity:1', 0.3, 'back.out(1.8)')
    num(f'V{k}', f'n{k}', 0, v, tB + i * 0.35, 0.6, 'power1.out')
    X('tick_wood.wav', tB + i * 0.35 + 0.6, 0.15, 0.55)
punch(s[2] + 2.2)
X('boom_deep.wav', s[2] + 2.2, 0.33, 0.45)
for i in range(4):
    t = s[3] + 0.15 + i * 0.32
    pop(f'#tie{i}', t, 'x:500,opacity:0', 'x:0,opacity:1', 0.25, 'power3.out')
    X('click-soft.mp3', t, 0.3, 0.5)

# ---------------- C: five finals, cups fill in the winner's colour
FIN = [('2005', 'LEAGUE CUP', 'CHE 3–2 aet', CB), ('2012', 'FA CUP', 'CHE 2–1', CB), ('2022', 'LEAGUE CUP', '0–0 · LIV pens', LR),
       ('2022', 'FA CUP', '0–0 · LIV pens', LR), ('2024', 'LEAGUE CUP', 'LIV 1–0 aet', LR)]
c = ['<div class="chip" style="left:120px;top:600px">FA CUP &amp; LEAGUE CUP FINALS</div>']
for i, (yr, cp, r, col) in enumerate(FIN):
    x = 120 + i * 132
    c.append(f'<div class="fin" style="left:{x}px"><div class="cupo">{cup("none", 96, "rgba(255,255,255,.35)", 2.5)}</div>'
             f'<div class="cupf" id="cf{i}">{cup(col, 96)}</div><b>{yr}</b><span>{cp}</span><i style="color:{"#7fb0ff" if col==CB else "#ff8a99"}">{r}</i></div>')
c.append(f'<div class="tally" id="tC" style="left:120px;top:1000px;background:{CB}"><b id="nfc">0</b><span>CHELSEA</span></div>')
c.append(f'<div class="tally" id="tL" style="left:460px;top:1000px;background:{LR}"><b id="nfl">0</b><span>LIVERPOOL</span></div>')
H.append(f'<div class="sc" id="scC">{"".join(c)}</div>')
cc = cl = 0
for i, (yr, cp, r, col) in enumerate(FIN):
    t = s[4] + 0.2 + i * 0.42
    pop(f'#cf{i}', t, 'scale:0.2,opacity:0,y:30', 'scale:1,opacity:1,y:0', 0.3, 'back.out(2)')
    X('pop.mp3', t, 0.7, 0.4)
    if col == CB:
        num(f'VFC{i}', 'nfc', cc, cc + 1, t + 0.1, 0.05); cc += 1
    else:
        num(f'VFL{i}', 'nfl', cl, cl + 1, t + 0.1, 0.05); cl += 1
pop('#tC,#tL', T0[2] + 0.1, 'opacity:0,y:40', 'opacity:1,y:0', 0.3, 'power3.out')
tw = s[4] + 0.2 + 4 * 0.42 + 0.35
J(f'tl.fromTo("#tL",{{scale:1}},{{scale:1.12,duration:0.16,yoyo:true,repeat:1,immediateRender:false}},{tw:.3f});')
X('slam_title.wav', tw, 0.5, 0.45); punch(tw)

# ---------------- D: last five meetings (newest first)
L5 = [('28 Oct 2026 · Anfield · LIV won 6–5 pens', 'LIVERPOOL 1–1 CHELSEA', 'DRAW', DG, ''),
      ('9 May 2026 · Anfield · Premier League', 'LIVERPOOL 1–1 CHELSEA', 'DRAW', DG, ''),
      ('4 Oct 2025 · Stamford Bridge · PL', 'CHELSEA 2–1 LIVERPOOL', 'CHE WIN', CB, ''),
      ('4 May 2025 · Stamford Bridge · PL', 'CHELSEA 3–1 LIVERPOOL', 'CHE WIN', CB, ''),
      ('20 Oct 2024 · Anfield · Premier League', 'LIVERPOOL 2–1 CHELSEA', 'LIV WIN', LR, '')]
d = ['<div class="chip" style="left:120px;top:600px">LAST 5 MEETINGS · NEWEST FIRST</div>']
for i, (meta, sc_, res, col, note) in enumerate(L5):
    d.append(f'<div class="row" id="r{i}" style="top:{665+i*112}px"><em style="background:{col}">{res}</em><b>{sc_}</b><span>{meta}{(" · " + note) if note else ""}</span></div>')
H.append(f'<div class="sc" id="scD">{"".join(d)}</div>')
for i in range(5):
    t = T0[3] + 0.1 + i * 0.18
    pop(f'#r{i}', t, 'x:-520,opacity:0', 'x:0,opacity:1', 0.28, 'power3.out')
    X('click-soft.mp3', t + 0.1, 0.3, 0.45)
# highlight rows as the line names them: Chelsea wins (2,3), Liverpool (4), draws (0,1)
for t, rows in [(s[5] + 1.6, (2, 3)), (s[5] + 2.7, (4,)), (s[5] + 3.6, (0, 1))]:
    sel = ','.join(f'#r{r}' for r in rows)
    J(f'tl.fromTo("{sel}",{{scale:1}},{{scale:1.05,duration:0.16,yoyo:true,repeat:1,immediateRender:false}},{t:.3f});')
    X('tick_wood.wav', t, 0.15, 0.55)

# ---------------- E: trophy cabinet, icons stack in
CAB = [('LEAGUE TITLES', 6, 20), ('FA CUPS', 8, 8), ('LEAGUE CUPS', 5, 10), ('EUROPEAN CUPS', 2, 6)]
eh = ['<div class="chip" style="left:120px;top:600px">TROPHY CABINET · MAJOR HONOURS</div>']
y = 665; order = []
for j, (lab, nc, nl) in enumerate(CAB):
    eh.append(f'<div class="clab" style="top:{y}px">{lab}</div>'); y += 38
    for team, n, col in [('CHE', nc, CB), ('LIV', nl, LR)]:
        eh.append(f'<div class="tm" style="top:{y}px;background:{col}">{team}</div>')
        for q in range(n):
            eh.append(f'<div class="ic" id="ic{j}{team}{q}" style="left:{205+q*25}px;top:{y+2}px">{cup(col, 22, "#fff", 3)}</div>')
        eh.append(f'<b class="cn" id="cn{j}{team}" style="top:{y-8}px">0</b>')
        order.append((j, team, n)); y += 44
    y += 18
H.append(f'<div class="sc" id="scE">{"".join(eh)}</div>')
for j, team, n in order:
    t = T0[4] + 0.15 + j * 0.55 + (0.12 if team == 'LIV' else 0)
    st = min(0.035, 0.5 / n)
    J(f'tl.fromTo("[id^=ic{j}{team}]",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"back.out(2.5)",stagger:{st},immediateRender:false}},{t:.3f});tl.set("[id^=ic{j}{team}]",{{opacity:0}},0);')
    num(f'VE{j}{team}', f'cn{j}{team}', 0, n, t, st * n + 0.1, 'none')
    X('tick_wood.wav', t, 0.15, 0.4)
X('pop.mp3', s[6] + 0.9, 0.7, 0.4); X('pop.mp3', s[6] + 2.3, 0.7, 0.4)
J(f'tl.fromTo("#cn0LIV,#cn0CHE",{{scale:1}},{{scale:1.2,duration:0.15,yoyo:true,repeat:1,immediateRender:false}},{s[6]+0.9:.3f});')
J(f'tl.fromTo("#cn1LIV,#cn1CHE",{{scale:1}},{{scale:1.2,duration:0.15,yoyo:true,repeat:1,immediateRender:false}},{s[6]+2.3:.3f});')

# ---------------- F: today
f = ['<img class="big" id="fcc" src="assets/img/crest_cfc.png" style="left:150px;top:640px"/>',
     '<div id="fv">v</div>',
     '<img class="big" id="fcl" src="assets/img/crest_lfc.png" style="left:560px;top:640px"/>',
     '<div id="today">TODAY · STAMFORD BRIDGE<br>12:30 UK · 18:00 IST</div>']
H.append(f'<div class="sc" id="scF">{"".join(f)}</div>')
pop('#fcc', T0[5] + 0.05, 'x:-300,opacity:0,rotation:-20', 'x:0,opacity:1,rotation:0', 0.3, 'power3.out')
pop('#fcl', T0[5] + 0.15, 'x:300,opacity:0,rotation:20', 'x:0,opacity:1,rotation:0', 0.3, 'power3.out')
pop('#fv', T0[5] + 0.4, 'scale:3,opacity:0', 'scale:1,opacity:1')
pop('#today', s[7] + 0.45, 'scale:2,opacity:0,rotation:-8', 'scale:1,opacity:1,rotation:-3')
X('slam_title.wav', T0[5] + 0.4, 0.5, 0.5); X('impact-bass-1.mp3', s[7] + 0.45, 2.1, 0.4); punch(s[7] + 0.6)

# ---------------- G: CTA
g = [f'<div class="btn" id="btc" style="top:700px;background:{CB}"><img src="assets/img/crest_cfc.png"/>CHELSEA</div>',
     f'<div class="btn" id="btl" style="top:880px;background:{LR}"><img src="assets/img/crest_lfc.png"/>LIVERPOOL</div>',
     '<div id="cmt">COMMENT YOUR PICK</div>']
H.append(f'<div class="sc" id="scG">{"".join(g)}</div>')
pop('#btc', T0[6] + 0.1, 'x:-600,opacity:0', 'x:0,opacity:1', 0.3, 'power3.out')
pop('#btl', T0[6] + 0.2, 'x:600,opacity:0', 'x:0,opacity:1', 0.3, 'power3.out')
pop('#cmt', s[8] + 1.2, 'opacity:0,y:20', 'opacity:1,y:0', 0.25, 'power2.out')
nb = int((END - s[8] - 1.0) / 0.5)
J(f'tl.to("#btc",{{scale:1.07,duration:0.25,yoyo:true,repeat:{max(1, nb*2-1)},ease:"sine.inOut"}},{s[8]+1.0:.3f});')
J(f'tl.to("#btl",{{scale:1.07,duration:0.25,yoyo:true,repeat:{max(1, nb*2-1)},ease:"sine.inOut"}},{s[8]+1.25:.3f});')
X('sting_reveal.wav', T0[6], 0.81, 0.5)

# ---------------- captions (word by word, as m01b)
txt = []
for n, x in enumerate(S):
    ws = re.findall(r'\*[^*]+\*\S*|\S+', x['show']); spans = []
    for k, w in enumerate(ws):
        bare = w.strip('.,?')
        if w.startswith('*'): q = w.rindex('*'); w2 = f'<b class="hot">{w[1:q]}</b>{w[q+1:]}'
        elif bare == 'CHELSEA': w2 = f'<b class="hot" style="background:{CB};color:#fff">{bare}</b>'
        elif bare == 'LIVERPOOL': w2 = f'<b class="hot" style="background:{LR};color:#fff">{bare}</b>{w[len(bare):]}'
        else: w2 = w
        spans.append(f'<span class="w" id="l{n}w{k}">{w2}</span>')
        tk = 0.0 if (n == 0 and k == 0) else s[n] + (e[n] - s[n]) * 0.85 * k / len(ws)
        if n == 0 and k == 0:
            J('tl.fromTo("#l0w0",{opacity:1,scale:1.5},{scale:1,duration:0.35,ease:"power3.out"},0);'); continue
        J(f'tl.fromTo("#l{n}w{k}",{{opacity:0,y:22,scale:1.25}},{{opacity:1,y:0,scale:1,duration:0.12,ease:"power2.out",immediateRender:false}},{tk:.3f});tl.set("#l{n}w{k}",{{opacity:0}},0);')
    txt.append(f'<div class="ln{" end" if n == 8 else ""}" id="ln{n}">{" ".join(spans)}</div>')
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
#glow{{position:absolute;inset:0;background:radial-gradient(ellipse 60% 45% at 18% 62%,rgba(3,70,148,.45),transparent 70%),radial-gradient(ellipse 60% 45% at 82% 62%,rgba(200,16,46,.38),transparent 70%)}}
#cam{{position:absolute;inset:0;transform-origin:50% 50%}}
.sc{{position:absolute;inset:0}}
.strip{{position:absolute;top:305px;left:120px;width:755px;display:flex;justify-content:space-between;font:700 26px 'JetBrains Mono',monospace;color:rgba(245,245,240,.75)}}
.strip b{{color:{Y}}}
.ln{{position:absolute;left:120px;top:352px;width:770px;font:900 60px/1.1 'Inter',sans-serif;color:#F5F5F0;letter-spacing:-1.2px}}
.ln.end{{font-size:68px}}
.w{{display:inline-block}}
.hot{{background:{Y};color:#0A0A0A;padding:0 10px;border-radius:6px}}
#base{{position:absolute;left:110px;width:670px;height:8px;background:#F5F5F0;border-radius:4px;z-index:4}}
.bar{{position:absolute;width:190px;transform-origin:50% 100%;border:5px solid #F5F5F0;border-bottom:none;border-radius:14px 14px 0 0;z-index:3}}
.val{{display:block;text-align:center;margin-top:6px;font:400 104px/1 'League Gothic',sans-serif;color:#fff}}
.blab{{position:absolute;width:230px;text-align:center;font:900 28px 'Inter',sans-serif;z-index:4}}
.bc{{position:absolute;height:130px;width:110px;object-fit:contain;z-index:6;filter:drop-shadow(0 6px 0 rgba(0,0,0,.4))}}
.fine{{position:absolute;width:660px;font:600 24px 'JetBrains Mono',monospace;color:rgba(245,245,240,.7)}}
.stamp{{position:absolute;font:400 150px/1 'League Gothic',sans-serif;color:#0A0A0A;background:{Y};border:8px solid #fff;border-radius:20px;padding:6px 24px 0;z-index:8}}
.chip{{position:absolute;font:700 28px 'JetBrains Mono',monospace;color:{Y};letter-spacing:1px}}
.box{{position:absolute;width:200px;height:262px;border:5px solid #F5F5F0;border-radius:18px;text-align:center;color:#fff}}
.box b{{display:block;font:400 160px/1.1 'League Gothic',sans-serif;margin-top:8px}}
.box i{{display:block;font:900 24px/1.1 'Inter',sans-serif;font-style:normal}}
.tie{{position:absolute;left:120px;width:660px;height:60px;display:flex;align-items:center;gap:14px;background:rgba(245,245,240,.08);border-left:12px solid;border-radius:8px;padding:0 14px;color:#F5F5F0}}
.tie b{{font:400 44px 'League Gothic',sans-serif;color:{Y}}}
.tie span{{font:700 24px 'Inter',sans-serif;width:180px}}
.tie em{{font:900 26px 'Inter',sans-serif;font-style:normal;padding:2px 10px;border-radius:6px;color:#fff}}
.tie small{{font:600 24px 'Inter',sans-serif;color:rgba(245,245,240,.8)}}
.fin{{position:absolute;top:660px;width:128px;text-align:center;color:#F5F5F0}}
.cupo,.cupf{{position:absolute;left:16px;top:0}}
.fin b{{display:block;margin-top:134px;font:400 48px/1 'League Gothic',sans-serif;color:{Y}}}
.fin span{{display:block;font:800 20px/1.15 'Inter',sans-serif;margin-top:4px;height:48px}}
.fin i{{display:block;font:800 21px/1.15 'Inter',sans-serif;font-style:normal}}
.tally{{position:absolute;width:320px;height:190px;border:5px solid #F5F5F0;border-radius:18px;text-align:center;color:#fff}}
.tally b{{display:block;font:400 130px/1.05 'League Gothic',sans-serif}}
.tally span{{display:block;font:900 28px 'Inter',sans-serif}}
.row{{position:absolute;left:120px;width:660px;height:100px;background:rgba(245,245,240,.08);border-radius:10px;overflow:hidden}}
.row em{{position:absolute;left:0;top:0;width:128px;height:100px;display:flex;align-items:center;justify-content:center;text-align:center;font:900 26px/1.05 'Inter',sans-serif;font-style:normal;color:#fff}}
.row b{{position:absolute;left:146px;top:6px;font:400 54px/1 'League Gothic',sans-serif;color:#F5F5F0;letter-spacing:.5px}}
.row span{{position:absolute;left:146px;top:62px;width:505px;font:600 24px/1.2 'Inter',sans-serif;color:rgba(245,245,240,.8);white-space:nowrap}}
.clab{{position:absolute;left:120px;font:800 26px 'JetBrains Mono',monospace;color:{Y}}}
.tm{{position:absolute;left:120px;width:72px;height:36px;border-radius:6px;font:900 22px/36px 'Inter',sans-serif;text-align:center;color:#fff}}
.ic{{position:absolute;width:22px;height:28px}}
.cn{{position:absolute;left:700px;width:70px;text-align:right;font:400 52px/1 'League Gothic',sans-serif;color:#F5F5F0}}
.big{{position:absolute;height:300px;width:240px;object-fit:contain;filter:drop-shadow(0 10px 0 rgba(0,0,0,.45))}}
#fv{{position:absolute;left:440px;top:700px;width:100px;text-align:center;font:400 150px/1 'League Gothic',sans-serif;color:#F5F5F0}}
#today{{position:absolute;left:150px;top:1010px;font:900 40px/1.2 'Inter',sans-serif;color:#0A0A0A;background:{Y};border-radius:14px;padding:14px 26px;box-shadow:0 10px 0 rgba(0,0,0,.4)}}
.btn{{position:absolute;left:150px;width:600px;height:140px;border:6px solid #F5F5F0;border-radius:70px;display:flex;align-items:center;gap:26px;padding-left:34px;font:400 96px/1 'League Gothic',sans-serif;color:#fff;letter-spacing:2px}}
.btn img{{height:100px;width:100px;object-fit:contain;background:#fff;border-radius:50%;padding:10px}}
#cmt{{position:absolute;left:150px;top:1070px;width:600px;text-align:center;font:800 30px 'JetBrains Mono',monospace;color:{Y}}}
{HIDE}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div id="glow"></div>
<div id="cam">
{"".join(H)}
<div class="strip"><span>// HEAD TO HEAD</span><span>CHELSEA <b>v</b> LIVERPOOL</span></div>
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
