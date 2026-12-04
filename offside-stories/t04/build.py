# T-04 Mourinho's Chelsea 2004-05. Avatar + photo badge + crest + moving tactics board.
import json, re, numpy as np, soundfile as sf
exec(open('rig.py').read())
S = json.load(open('vo/script.json')); s = [x['start'] for x in S]; e = [x['start'] + x['dur'] for x in S]
END = round(e[-1] + 1.6, 2)
sr = 24000; vo = np.zeros(int(END * sr))
for i, x in enumerate(S):
    a, _ = sf.read(f'vo/p{i:03d}.wav'); k = int(x['start'] * sr); vo[k:k + len(a)] = a
sf.write('assets/audio/vo.wav', vo, sr)
hop = sr // 15; rms = [float(np.sqrt(np.mean(vo[k:k + hop] ** 2) + 1e-12)) for k in range(0, len(vo), hop)]
thr = max(rms) * 0.12
js = []; html = []; sfx = []
def J(x): js.append(x)
def X(name, t, d, v=0.5): sfx.append((name, t, d, v))
prev = None
for k, r in enumerate(rms):
    st = r > thr
    if st != prev:
        J(f'tl.set("#mouth",{{opacity:{int(st)}}},{k/15:.3f});tl.set("#mClosed",{{opacity:{int(not st)}}},{k/15:.3f});'); prev = st

# ---------------- board. Chelsea defend the bottom goal.
DIA = [(280,1200),(450,1200),(630,1200),(800,1200),(540,1115),(330,1055),(750,1055),(540,995),(470,920),(610,920)]
F433= [(280,1200),(450,1200),(630,1200),(800,1200),(540,1120),(390,1050),(690,1050),(540,890),(220,975),(860,975)]
RD  = [(300,745),(450,735),(630,735),(780,745),(250,820),(430,810),(650,810),(830,820),(420,950),(660,950)]
for k, (x, y) in enumerate(DIA):
    html.append(f'<div class="dw" id="b{k}" style="left:{x-30}px;top:{y-30}px"><div class="dot blue"></div></div>')
for k, (x, y) in enumerate(RD):
    html.append(f'<div class="dw" id="r{k}" style="left:{x-30}px;top:{y-30}px"><div class="dot red"></div></div>')
html.append('<div class="dw" id="bgk" style="left:510px;top:1232px"><div class="dot gk"></div></div>')
html.append('<div class="dw" id="rgk" style="left:510px;top:645px"><div class="dot gk2"></div></div>')
cur = {f'b{k}': DIA[k] for k in range(10)}; cur.update({f'r{k}': RD[k] for k in range(10)}); home = dict(cur)
def mv(i, p, t, d=0.6, ease='power2.inOut'):
    hx, hy = home[i]; J(f'tl.to("#{i}",{{x:{p[0]-hx},y:{p[1]-hy},duration:{d},ease:"{ease}"}},{t:.3f});'); cur[i] = p
def bto(p, t, d=0.4, ease='power1.inOut'):
    J(f'tl.to("#ball",{{x:{p[0]-14},y:{p[1]-14},duration:{d},ease:"{ease}"}},{t:.3f});')

for k in range(10):
    J(f'tl.fromTo("#b{k}",{{scale:0}},{{scale:1,duration:0.2,ease:"back.out(2.5)",immediateRender:false}},{s[1]+0.1+k*0.03:.3f});tl.set("#b{k}",{{scale:0}},0);')
    J(f'tl.fromTo("#r{k}",{{scale:0}},{{scale:1,duration:0.2,ease:"back.out(2.5)",immediateRender:false}},{s[1]+0.45+k*0.03:.3f});tl.set("#r{k}",{{scale:0}},0);')
J(f'tl.set("#bgk,#rgk,#ball",{{scale:0}},0);tl.to("#bgk,#rgk,#ball",{{scale:1,duration:0.2}},{s[1]+0.3:.2f});')
J(f'tl.fromTo(".dot",{{y:-4}},{{y:4,duration:0.45,ease:"sine.inOut",repeat:{int(END/0.45)},yoyo:true,stagger:{{each:0.07,from:"edges"}}}},0);')
J('tl.set("#ball",{x:626,y:836},0);')
X('pop.mp3', s[1] + 0.1, 0.7, 0.5); X('pop.mp3', s[1] + 0.45, 0.7, 0.4)
J(f'tl.fromTo("#labdia",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:0.2,ease:"back.out(2)",immediateRender:false}},{s[1]+0.9:.2f});tl.set("#labdia",{{opacity:0}},0);')
# L2 diamond -> 4-3-3
for k in range(10): mv(f'b{k}', F433[k], s[2] + 1.1, 0.6, 'back.out(1.4)')
X('whoosh.mp3', s[2] + 1.05, 0.57, 0.45)
J(f'tl.to("#labdia",{{opacity:0,y:-20,duration:0.2}},{s[2]+1.0:.2f});')
J(f'tl.fromTo("#lab433",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:0.2,ease:"back.out(2)",immediateRender:false}},{s[2]+1.7:.2f});tl.set("#lab433",{{opacity:0}},0);')
X('pop.mp3', s[2] + 1.7, 0.7, 0.5)
# L3 Makelele: ring + interception
J(f'tl.fromTo("#ring",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:0.25,ease:"back.out(2)",immediateRender:false}},{s[3]+0.1:.2f});tl.set("#ring",{{opacity:0}},0);')
J(f'tl.fromTo("#labmak",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:0.2,immediateRender:false}},{s[3]+0.3:.2f});tl.set("#labmak",{{opacity:0}},0);')
J(f'tl.to("#ring",{{scale:1.15,duration:0.3,yoyo:true,repeat:5,ease:"sine.inOut"}},{s[3]+0.4:.2f});')
t = s[3] + 0.4
for i in [5, 6, 9]:
    p = cur[f'r{i}']; bto(p, t, 0.3); X('click-soft.mp3', t + 0.28, 0.3, 0.35); t += 0.38
bto((560, 1075), t, 0.3); mv('b4', (560, 1080), t + 0.05, 0.25, 'power3.out'); X('impact-bass-1.mp3', t + 0.28, 1.5, 0.35)
J(f'tl.fromTo("#stop",{{opacity:0,scale:2.2}},{{opacity:1,scale:1,duration:0.14,ease:"power4.in",immediateRender:false}},{t+0.3:.2f});tl.set("#stop",{{opacity:0}},0);tl.to("#stop",{{opacity:0,duration:0.2}},{s[4]-0.1:.2f});')
J(f'tl.to("#ring,#labmak",{{opacity:0,duration:0.2}},{s[4]-0.1:.2f});')
# L4 clean sheets: shots blocked, counter 0 -> 25
mv('b4', F433[4], s[4], 0.3)
shots = [((420,950),(470,1180)), ((660,950),(630,1185)), ((430,810),(450,1185))]
t = s[4] + 0.2
for a, b in shots:
    bto(a, t, 0.18); bto(b, t + 0.22, 0.22, 'power2.in'); bto((a[0] + 40, a[1] - 60), t + 0.46, 0.25, 'power2.out')
    J(f'tl.fromTo("#blk",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:0.1,immediateRender:false}},{t+0.44:.2f});tl.to("#blk",{{opacity:0,duration:0.12}},{t+0.62:.2f});')
    X('impact-bass-1.mp3', t + 0.44, 1.0, 0.3); t += 0.72
J('tl.set("#blk",{opacity:0},0);')
J(f'tl.set("#c_lab",{{textContent:"CLEAN SHEETS"}},{s[4]:.2f});tl.set("#c_lab",{{textContent:"CONCEDED"}},0);')
J(f'tl.fromTo(CN,{{v:0}},{{v:25,duration:{e[4]-s[4]-0.2:.2f},ease:"power1.out",immediateRender:false,onUpdate:function(){{document.querySelector("#cnt b").textContent=Math.round(this.targets()[0].v)}}}},{s[4]:.2f});')
# L5 champions
J(f'tl.set("#c_lab",{{textContent:"POINTS"}},{s[5]:.2f});')
J(f'tl.fromTo(CN,{{v:0}},{{v:95,duration:0.8,ease:"power2.out",immediateRender:false,onUpdate:function(){{document.querySelector("#cnt b").textContent=Math.round(this.targets()[0].v)}}}},{s[5]:.2f});')
J(f'tl.fromTo("#trophy",{{opacity:0,scale:0.2,rotation:-25,y:220}},{{opacity:1,scale:1,rotation:6,y:0,duration:0.45,ease:"back.out(1.8)",immediateRender:false}},{s[5]-0.08:.2f});tl.set("#trophy",{{opacity:0}},0);')
J(f'tl.to("#trophy",{{rotation:-3,y:-14,duration:0.6,ease:"sine.inOut",yoyo:true,repeat:1}},{s[5]+0.4:.2f});')
J(f'tl.fromTo("#champ",{{opacity:0,scale:2.8,rotation:-4}},{{opacity:1,scale:1,rotation:-8,duration:0.16,ease:"power4.in",immediateRender:false}},{s[5]+0.6:.2f});tl.set("#champ",{{opacity:0}},0);')
J(f'tl.fromTo("#cam",{{x:-16}},{{x:0,duration:0.35,ease:"elastic.out(1,0.3)",immediateRender:false}},{s[5]+0.76:.2f});')
X('impact-bass-1.mp3', s[5] + 0.6, 2.1, 0.5); X('sparkle.mp3', s[5] + 0.1, 1.5, 0.4)
# L6 Invincibles comparison
J(f'tl.fromTo("#cmp15",{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:0.15,ease:"power4.in",immediateRender:false}},{s[6]+0.05:.2f});tl.set("#cmp15",{{opacity:0}},0);')
J(f'tl.fromTo("#inv",{{opacity:0,scale:2.6,rotation:12}},{{opacity:1,scale:1,rotation:6,duration:0.15,ease:"power4.in",immediateRender:false}},{s[6]+1.6:.2f});tl.set("#inv",{{opacity:0}},0);')
J(f'tl.fromTo("#cam",{{x:-14}},{{x:0,duration:0.3,ease:"elastic.out(1,0.3)",immediateRender:false}},{s[6]+1.75:.2f});')
J(f'tl.set("#c_lab",{{textContent:"CONCEDED"}},{s[6]:.2f});')
J(f'tl.fromTo(CN,{{v:95}},{{v:15,duration:0.5,ease:"power2.out",immediateRender:false,onUpdate:function(){{document.querySelector("#cnt b").textContent=Math.round(this.targets()[0].v)}}}},{s[6]:.2f});')
X('impact-bass-1.mp3', s[6] + 0.05, 1.5, 0.4); X('impact-bass-2.mp3', s[6] + 1.6, 2.0, 0.45)
# L7 end card
J(f'tl.fromTo("#dark",{{opacity:0}},{{opacity:1,duration:0.35,immediateRender:false}},{s[7]-0.15:.2f});tl.set("#dark",{{opacity:0}},0);')
J(f'tl.to("#champ,#trophy",{{opacity:0,duration:0.2}},{s[6]-0.15:.2f});')
J(f'tl.to(".strip,#lab433,#cmp15,#inv",{{opacity:0,duration:0.2}},{s[7]-0.2:.2f});')
J(f'tl.to("#av",{{x:-235,scale:1.05,duration:0.5,ease:"power3.inOut"}},{s[7]-0.1:.2f});')
J(f'tl.fromTo("#endbadge",{{opacity:0,scale:0.5}},{{opacity:1,scale:1,duration:0.4,ease:"back.out(1.8)",immediateRender:false}},{s[7]:.2f});tl.set("#endbadge",{{opacity:0}},0);')
X('whoosh.mp3', s[7] - 0.15, 0.57, 0.35)

# ---------------- hook: badge + crest + 15
J('tl.fromTo("#badge",{scale:2.2,opacity:0,rotation:-12},{scale:1,opacity:1,rotation:-4,duration:0.18,ease:"power4.in"},0.0);')
J('tl.fromTo("#crest",{scale:2.6,opacity:0,rotation:14},{scale:1,opacity:1,rotation:8,duration:0.16,ease:"power4.in"},0.08);')
J('tl.fromTo("#badge",{y:0},{y:-18,duration:2.6,ease:"none",immediateRender:false},0.2);')
J('tl.fromTo("#big15",{opacity:0,scale:3},{opacity:1,scale:1,duration:0.16,ease:"power4.in"},1.2);tl.set("#big15",{opacity:0},0);')
J('tl.fromTo("#cam",{x:-14},{x:0,duration:0.3,ease:"elastic.out(1,0.3)",immediateRender:false},1.36);')
J('tl.fromTo("#cam",{scale:1.07},{scale:1,duration:1.3,ease:"power2.out"},0);')
X('impact-bass-2.mp3', 0.0, 2.5, 0.45); X('pop.mp3', 0.08, 0.7, 0.5); X('impact-bass-1.mp3', 1.2, 2.1, 0.5)
J(f'tl.to("#badge",{{x:-260,y:-250,scale:0.36,rotation:0,duration:0.5,ease:"power3.inOut"}},{s[1]:.2f});')
J(f'tl.to("#crest",{{x:150,y:-372,scale:0.62,rotation:0,duration:0.5,ease:"power3.inOut"}},{s[1]+0.05:.2f});')
J(f'tl.to("#big15",{{x:520,rotation:20,opacity:0,duration:0.35,ease:"power2.in"}},{s[1]:.2f});')
J(f'tl.fromTo("#boardbg",{{opacity:0.25}},{{opacity:1,duration:0.4,immediateRender:false}},{s[1]:.2f});tl.set("#boardbg",{{opacity:0.25}},0);')
X('whoosh.mp3', s[1], 0.57, 0.4)

# ---------------- avatar
J('tl.fromTo("#av",{y:760},{y:0,duration:0.38,ease:"back.out(1.6)"},0.0);')
J(f'tl.fromTo("#avbody,#armL,#armR",{{y:0}},{{y:-6,duration:0.5,ease:"sine.inOut",repeat:{int(END/0.5)-1},yoyo:true}},0.4);')
P = [(0.15,'point'),(s[1],'up'),(s[2],'lines'),(s[3],'point'),(s[4],'up'),(s[5],'both'),(s[6],'lines'),(s[7],'point')]
for t, n in P: J(pose(n, t))
J('tl.set("#armL",{rotation:8},0);tl.set("#armR",{rotation:-8},0);tl.set("#foreL,#foreR",{rotation:0},0);')
for t, arm, v, n in [(0.6,'foreL',4,3),(s[3]+0.45,'foreL',4,3)]:
    J(f'tl.to("#{arm}",{{rotation:{v},duration:0.22,yoyo:true,repeat:{n},ease:"sine.inOut"}},{t:.2f});')
J(f'tl.to("#armL",{{rotation:152,duration:0.15,yoyo:true,repeat:5,ease:"sine.inOut"}},{s[5]+0.42:.2f});tl.to("#armR",{{rotation:-152,duration:0.15,yoyo:true,repeat:5,ease:"sine.inOut"}},{s[5]+0.42:.2f});')
for t in [1.22, s[3] + 0.3, s[5] + 0.6]:
    J(f'tl.to("#brows",{{y:-14,duration:0.12,yoyo:true,repeat:1,repeatDelay:0.45}},{t:.2f});')
for t, r in [(s[1], -6), (s[2], 5), (s[3], -5), (s[7], 4)]:
    J(f'tl.to("#head",{{rotation:{r},duration:0.3,ease:"sine.inOut"}},{t:.2f});')
J('tl.set("#head",{rotation:0},0);')

# ---------------- text
lines = [x['show'] for x in S]
slots = {0: 0, 1: 1, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0, 7: 0}
clear_before = {2, 3, 4, 5, 6, 7}
txt = []
for n, ln in enumerate(lines):
    ws = re.findall(r'\*[^*]+\*|\S+', ln); spans = []
    for k, w in enumerate(ws):
        w2 = f'<b class="hot">{w[1:-1]}</b>' if w.startswith('*') else w
        spans.append(f'<span class="w" id="l{n}w{k}">{w2}</span>')
        tk = s[n] + (e[n] - s[n]) * 0.85 * k / len(ws)
        J(f'tl.fromTo("#l{n}w{k}",{{opacity:0,y:22,scale:1.25}},{{opacity:1,y:0,scale:1,duration:0.12,ease:"power2.out",immediateRender:false}},{tk:.3f});tl.set("#l{n}w{k}",{{opacity:0}},0);')
    cls = 'ln end' if n == 7 else 'ln'
    txt.append(f'<div class="{cls}" id="ln{n}" data-slot="{slots[n]}">{" ".join(spans)}</div>')
    if n in clear_before:
        J(f'tl.to("' + ','.join(f'#ln{m}' for m in range(n)) + f'",{{opacity:0,duration:0.12}},{s[n]-0.12:.3f});')

sfx_html = ''.join(f'<audio id="x{i}" class="clip" src="assets/sfx/{nm}" data-start="{t:.3f}" data-duration="{d}" data-track-index="{20+i%4}" data-volume="{v}"></audio>' for i, (nm, t, d, v) in enumerate(sfx))
svg = open('../avatar/avatar.svg').read()
out = f'''<!doctype html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#0d3b28}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(ellipse at 50% 50%,#17603f 0%,#0d3b28 60%,#072216 100%);font-family:'Inter',sans-serif}}
#cam{{position:absolute;inset:0;transform-origin:50% 55%}}
.strip{{position:absolute;top:240px;left:60px;right:90px;display:flex;justify-content:space-between;font:600 30px 'JetBrains Mono',monospace;color:rgba(255,255,255,.75);letter-spacing:1px}}
.strip b{{color:#F2C200;font-weight:800}}
.ln{{position:absolute;left:60px;top:300px;width:900px;font:800 64px/1.1 'Inter',sans-serif;color:#fff;letter-spacing:-1.2px}}
.ln[data-slot="1"]{{top:450px}}
.ln.end{{top:560px;font-size:96px;width:960px;color:#F2C200}}
.w{{display:inline-block}}
.hot{{background:#F2C200;color:#111;padding:0 10px;border-radius:6px}}
#boardbg{{position:absolute;inset:0}}
.dw{{position:absolute;width:60px;height:60px}}
.dot{{width:60px;height:60px;border-radius:50%;border:6px solid #fff;box-shadow:0 6px 0 rgba(0,0,0,.35)}}
.blue{{background:#034694}} .red{{background:#d6332b;border-color:#ffe2df}} .gk{{background:#F2C200}} .gk2{{background:#222;border-color:#ffe2df}}
#ball{{position:absolute;left:0;top:0;width:28px;height:28px;border-radius:50%;background:#fff;border:4px solid #111;box-shadow:0 4px 0 rgba(0,0,0,.4);z-index:5}}
.lab{{position:absolute;left:130px;top:1305px;font:800 60px 'JetBrains Mono',monospace;color:#F2C200}}
#ring{{position:absolute;left:490px;top:1070px;width:100px;height:100px;border-radius:50%;border:8px solid #F2C200;box-shadow:0 0 24px rgba(242,194,0,.8);z-index:4}}
#labmak{{position:absolute;left:605px;top:1092px;font:800 40px 'JetBrains Mono',monospace;color:#111;background:#F2C200;padding:4px 12px;border-radius:6px;z-index:6}}
#stop,#blk{{position:absolute;font:900 88px 'Inter',sans-serif;color:#F2C200;text-shadow:0 8px 0 rgba(0,0,0,.45);z-index:8}}
#stop{{left:120px;top:960px}} #blk{{left:300px;top:1090px}}
.stamp{{position:absolute;text-align:center;font:900 170px/1 'Inter',sans-serif;letter-spacing:-5px;border-radius:26px;padding:10px 26px;z-index:8}}
#big15{{left:300px;top:1060px;color:#fff;background:#034694;border:14px solid #fff;font-size:240px;transform:rotate(-8deg)}}
#champ{{left:90px;top:880px;color:#111;background:#F2C200;border:12px solid #fff;font-size:132px;transform:rotate(-8deg)}}
#trophy{{position:absolute;left:400px;top:380px;height:560px;z-index:7;filter:drop-shadow(0 0 30px rgba(242,194,0,.75)) drop-shadow(0 12px 0 rgba(0,0,0,.35))}}
#badge{{position:absolute;left:190px;top:560px;width:700px;height:700px;z-index:7;filter:drop-shadow(0 14px 0 rgba(0,0,0,.35))}}
#crest{{position:absolute;left:700px;top:1030px;height:250px;z-index:7;filter:drop-shadow(5px 0 0 #fbf8f1) drop-shadow(-5px 0 0 #fbf8f1) drop-shadow(0 5px 0 #fbf8f1) drop-shadow(0 -5px 0 #fbf8f1) drop-shadow(0 10px 0 rgba(0,0,0,.35))}}
#cmp15{{left:110px;top:900px;color:#fff;background:#034694;border:12px solid #fff;font-size:120px;line-height:.95;transform:rotate(-6deg)}}
#cmp15 small,#inv small{{display:block;font-size:34px;letter-spacing:0;font-family:'JetBrains Mono',monospace}}
#inv{{left:560px;top:960px;color:#fff;background:#b3121f;border:12px solid #fff;font-size:120px;line-height:.95}}
#dark{{position:absolute;inset:0;background:#0b0b0b;z-index:9}}
#endtxt{{position:absolute;inset:0;z-index:10}}
#endbadge{{position:absolute;left:330px;top:780px;width:420px;height:420px;z-index:10}}
#av{{position:absolute;left:470px;top:1225px;width:600px;height:760px;z-index:11}}
#av svg{{overflow:visible}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div id="cam">
<div id="boardbg">
<svg width="1080" height="1920" viewBox="0 0 1080 1920" fill="none" stroke="rgba(255,255,255,.5)" stroke-width="6" style="position:absolute;left:0;top:0">
 <rect x="120" y="640" width="840" height="650" rx="4"/><path d="M120 965 L960 965"/><circle cx="540" cy="965" r="90"/>
 <rect x="370" y="640" width="340" height="110"/><rect x="460" y="640" width="160" height="45"/>
 <rect x="370" y="1180" width="340" height="110"/><rect x="460" y="1245" width="160" height="45"/>
</svg>
<div id="ring"></div>
{"".join(html)}
<div id="ball"></div>
<div class="lab" id="labdia">DIAMOND</div>
<div class="lab" id="lab433">4-3-3</div>
<div id="labmak">MAKÉLÉLÉ</div>
</div>
<div class="strip"><span>// MOURINHO · CHELSEA 2004–05</span><span id="cnt"><i id="c_lab" style="font-style:normal">CONCEDED</i> <b>15</b></span></div>
{"".join(t for t in txt if 'ln end' not in t)}
<img id="badge" src="assets/img/b_mourinho.png"/>
<img id="crest" src="assets/img/chelsea.png"/>
<div class="stamp" id="big15">15</div>
<div id="stop">STOPPED</div>
<div id="blk">BLOCKED</div>
<img id="trophy" src="assets/img/trophy_pl.png"/>
<div class="stamp" id="champ">CHAMPIONS</div>\n<div class="stamp" id="cmp15"><small>CHELSEA 04–05</small>15</div>\n<div class="stamp" id="inv"><small>ARSENAL 03–04</small>26</div>
</div>
<div id="dark"></div>
<div id="endtxt">{"".join(t for t in txt if 'ln end' in t)}<img id="endbadge" src="assets/img/b_mourinho.png"/></div>
{avatar_html(svg)}
<audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="{END}" data-track-index="10" data-volume="1"></audio>
{sfx_html}
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});const CN={{v:15}};
tl.set("#mouth",{{opacity:0}},0);tl.set("#mClosed",{{opacity:1}},0);
tl.set("#ring,#labmak,#stop,#blk,#lab433,#labdia,#trophy,#champ,#big15,#cmp15,#inv",{{opacity:0}},0);
{chr(10).join(js)}
window.__timelines["main"]=tl;
</script>
</div></body></html>'''
open('index.html', 'w').write(out)
print('END', END, 'sfx', len(sfx))
