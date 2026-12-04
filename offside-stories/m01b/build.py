# M-01b match-day money Reel (bar race + avatar). Based on t04/build.py.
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


# ---------------- bar race. baseline y=1250, k px per £m
K=0.545; BASE=1250
BARS={'l':(130,980,'#C8102E'),'c':(420,918,'#034694')}
def num(obj,a,b,t,d,fmt):
    J(f'tl.fromTo({obj},{{v:{a}}},{{v:{b},duration:{d},ease:"power2.out",immediateRender:false,onUpdate:function(){{{fmt}}}}},{t:.2f});')
for k,(x,v,c) in BARS.items():
    h=round(v*K)
    html.append(f'<div class="bar" id="bar{k}" style="left:{x}px;top:{BASE-h}px;height:{h}px;background:{c}"><b class="val" id="val{k}">£0m</b></div>')
    html.append(f'<img class="bc" id="cr{k}" src="assets/img/crest_{ {"l":"lfc","c":"cfc"}[k]}.png" style="left:{x+120-70}px;top:{BASE-h-160}px"/>')
LH=round(257*K)
html.append(f'<div class="bar loan" id="loan" style="left:420px;top:{BASE-round(918*K)-LH}px;height:{LH}px"><b>+£257m</b></div>')
html.append(f'<div id="loanlab" style="top:{BASE-round(918*K)-LH+20}px">OUT ON<br>LOAN</div>')
# hook: crests slam in big and centred, then fly to the bars while the bars race up
J('tl.fromTo("#crl",{scale:3.2,opacity:0,x:150,y:230,rotation:-16},{scale:2.1,opacity:1,rotation:-6,duration:0.16,ease:"power4.in"},0.0);')
J('tl.fromTo("#crc",{scale:3.2,opacity:0,x:190,y:265,rotation:16},{scale:2.1,opacity:1,rotation:6,duration:0.16,ease:"power4.in"},0.1);')
J('tl.fromTo("#vs",{opacity:0,scale:3},{opacity:1,scale:1,duration:0.14,ease:"power4.in"},0.22);tl.to("#vs",{opacity:0,scale:0.5,duration:0.2},0.95);')
J('tl.fromTo("#cam",{x:-14},{x:0,duration:0.3,ease:"elastic.out(1,0.3)",immediateRender:false},0.26);')
J('tl.fromTo("#cam",{scale:1.06},{scale:1,duration:1.4,ease:"power2.out"},0);')
X('impact-bass-2.mp3',0.0,2.5,0.45); X('pop.mp3',0.1,0.7,0.5); X('impact-bass-1.mp3',0.22,2.1,0.45)
for k in 'lc':
    h=round(BARS[k][1]*K)
    J(f'tl.to("#cr{k}",{{x:0,y:{h},scale:1,rotation:0,duration:0.42,ease:"power3.inOut"}},1.0);')
    J(f'tl.fromTo("#bar{k}",{{scaleY:0}},{{scaleY:1,duration:{1.3 if k=="l" else 1.2},ease:"power2.out",immediateRender:false}},1.42);tl.set("#bar{k}",{{scaleY:0}},0);')
    J(f'tl.to("#cr{k}",{{y:0,duration:{1.3 if k=="l" else 1.2},ease:"power2.out"}},1.42);')
X('riser.mp3',1.0,1.5,0.35)
J(f'tl.fromTo("#more",{{opacity:0,scale:2.6}},{{opacity:1,scale:1,duration:0.15,ease:"power4.in",immediateRender:false}},2.3);tl.set("#more",{{opacity:0}},0);tl.to("#more",{{opacity:0,duration:0.2}},{s[2]-0.1:.2f});')
X('impact-bass-1.mp3',2.3,1.5,0.4)
J(f'tl.fromTo("#src",{{opacity:0}},{{opacity:1,duration:0.3,immediateRender:false}},1.4);tl.set("#src",{{opacity:0}},0);')
# L1 numbers count up
num('VL',0,980,1.42,1.3,'document.getElementById("vall").textContent="£"+Math.round(this.targets()[0].v)+"m"')
num('VC',0,918,1.42,1.2,'document.getElementById("valc").textContent="£"+Math.round(this.targets()[0].v)+"m"')
X('typing.mp3',1.42,1.2,0.3)
J(f'tl.fromTo("#vall,#valc",{{scale:1}},{{scale:1.25,duration:0.15,yoyo:true,repeat:1,immediateRender:false}},{s[1]+0.1:.2f});')
X('pop.mp3',s[1]+0.1,0.7,0.5)
J(f'tl.fromTo("#gap",{{opacity:0,scaleX:0}},{{opacity:1,scaleX:1,duration:0.3,ease:"back.out(2)",immediateRender:false}},{s[1]+1.5:.2f});tl.set("#gap",{{opacity:0}},0);tl.to("#gap",{{opacity:0,duration:0.2}},{s[2]+0.3:.2f});')
# L2 loan block stacks on Chelsea
J(f'tl.fromTo("#loan",{{scaleY:0}},{{scaleY:1,duration:0.6,ease:"back.out(1.5)",immediateRender:false}},{s[2]+1.2:.2f});tl.set("#loan",{{scaleY:0}},0);')
J(f'tl.to("#crc",{{y:-{LH},duration:0.6,ease:"back.out(1.5)"}},{s[2]+1.2:.2f});')
J(f'tl.fromTo("#loanlab",{{opacity:0,x:40}},{{opacity:1,x:0,duration:0.25,immediateRender:false}},{s[2]+1.6:.2f});tl.set("#loanlab",{{opacity:0}},0);')
X('whoosh.mp3',s[2]+1.15,0.57,0.45); X('pop.mp3',s[2]+1.6,0.7,0.5)
# L3 Liverpool's loans: a thin sliver
LL=12
html.append(f'<div class="bar loan" id="loanl" style="left:130px;top:{BASE-round(980*K)-LL}px;height:{LL}px;border-width:4px"></div>')
html.append(f'<div id="loanllab" style="left:110px;top:{BASE-round(980*K)-LL-210}px">+£9m</div>')
J(f'tl.fromTo("#loanl",{{scaleY:0}},{{scaleY:1,duration:0.3,ease:"back.out(2)",immediateRender:false}},{s[3]+1.3:.2f});tl.set("#loanl",{{scaleY:0}},0);')
J(f'tl.to("#crl",{{y:-{LL},duration:0.3}},{s[3]+1.3:.2f});')
J(f'tl.fromTo("#loanllab",{{opacity:0,scale:2.2}},{{opacity:1,scale:1,duration:0.15,ease:"power4.in",immediateRender:false}},{s[3]+1.35:.2f});tl.set("#loanllab",{{opacity:0}},0);tl.to("#loanllab",{{opacity:0,duration:0.2}},{s[4]-0.05:.2f});')
X('pop.mp3',s[3]+1.35,0.7,0.5); X('click-soft.mp3',s[3]+1.3,0.3,0.4)
# L4 total
num('VC',918,1175,s[4]+0.2,0.9,'var v=Math.round(this.targets()[0].v);document.getElementById("valc").textContent=v>=1000?"£"+(v/1000).toFixed(3)+"bn":"£"+v+"m"')
J(f'tl.to("#barl,#crl",{{opacity:0.35,duration:0.4}},{s[4]+0.2:.2f});')
J(f'tl.fromTo("#total",{{opacity:0,scale:2.8,rotation:2}},{{opacity:1,scale:1,rotation:-7,duration:0.16,ease:"power4.in",immediateRender:false}},{s[4]+1.0:.2f});tl.set("#total",{{opacity:0}},0);tl.to("#total",{{opacity:0,duration:0.2}},{s[5]-0.05:.2f});')
J(f'tl.fromTo("#cam",{{x:-16}},{{x:0,duration:0.35,ease:"elastic.out(1,0.3)",immediateRender:false}},{s[4]+1.16:.2f});')
X('impact-bass-1.mp3',s[4]+1.0,2.1,0.5)
# L4 today chip
J(f'tl.to("#barl,#crl",{{opacity:1,duration:0.3}},{s[5]:.2f});tl.to("#src",{{opacity:0,duration:0.15}},{s[5]+0.05:.2f});')
J(f'tl.fromTo("#today",{{opacity:0,scale:2.2,rotation:-10}},{{opacity:1,scale:1,rotation:-4,duration:0.16,ease:"power4.in",immediateRender:false}},{s[5]+0.2:.2f});tl.set("#today",{{opacity:0}},0);')
X('impact-bass-2.mp3',s[5]+0.2,2.0,0.4)
# L5 end card
J(f'tl.fromTo("#dark",{{opacity:0}},{{opacity:1,duration:0.35,immediateRender:false}},{s[6]-0.15:.2f});tl.set("#dark",{{opacity:0}},0);')
J(f'tl.to(".strip,#today,#loanlab,#src,#gap,#base,.bar,.bc",{{opacity:0,duration:0.2}},{s[6]-0.2:.2f});')
J(f'tl.to("#av",{{x:-235,scale:1.05,duration:0.5,ease:"power3.inOut"}},{s[6]-0.1:.2f});')
J(f'tl.fromTo("#endcr",{{opacity:0,scale:0.5}},{{opacity:1,scale:1,duration:0.4,ease:"back.out(1.8)",immediateRender:false}},{s[6]:.2f});tl.set("#endcr",{{opacity:0}},0);')
X('whoosh.mp3',s[6]-0.15,0.57,0.35)

# ---------------- avatar
J('tl.fromTo("#av",{y:760},{y:0,duration:0.38,ease:"back.out(1.6)"},0.0);')
J(f'tl.fromTo("#avbody,#armL,#armR",{{y:0}},{{y:-6,duration:0.5,ease:"sine.inOut",repeat:{int(END/0.5)-1},yoyo:true}},0.4);')
P = [(0.15,'point'),(s[1],'count'),(s[2],'point'),(s[3],'lines'),(s[4],'both'),(s[5],'up'),(s[6],'point')]
for t, n in P: J(pose(n, t))
J('tl.set("#armL",{rotation:8},0);tl.set("#armR",{rotation:-8},0);tl.set("#foreL,#foreR",{rotation:0},0);')
for t, arm, v, n in [(0.6,'foreL',4,3),(s[2]+0.45,'foreL',4,3)]:
    J(f'tl.to("#{arm}",{{rotation:{v},duration:0.22,yoyo:true,repeat:{n},ease:"sine.inOut"}},{t:.2f});')
J(f'tl.to("#armL",{{rotation:152,duration:0.15,yoyo:true,repeat:5,ease:"sine.inOut"}},{s[4]+0.42:.2f});tl.to("#armR",{{rotation:-152,duration:0.15,yoyo:true,repeat:5,ease:"sine.inOut"}},{s[4]+0.42:.2f});')
for t in [1.0, s[2] + 1.2, s[4] + 1.0]:
    J(f'tl.to("#brows",{{y:-14,duration:0.12,yoyo:true,repeat:1,repeatDelay:0.45}},{t:.2f});')
for t, r in [(s[1], -6), (s[2], 5), (s[4], -5), (s[6], 4)]:
    J(f'tl.to("#head",{{rotation:{r},duration:0.3,ease:"sine.inOut"}},{t:.2f});')
J('tl.set("#head",{rotation:0},0);')

# ---------------- text
lines = [x['show'] for x in S]
slots = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}
clear_before = {1, 2, 3, 4, 5, 6}
txt = []
for n, ln in enumerate(lines):
    ws = re.findall(r'\*[^*]+\*|\S+', ln); spans = []
    for k, w in enumerate(ws):
        w2 = f'<b class="hot">{w[1:-1]}</b>' if w.startswith('*') else w
        spans.append(f'<span class="w" id="l{n}w{k}">{w2}</span>')
        tk = s[n] + (e[n] - s[n]) * 0.85 * k / len(ws)
        J(f'tl.fromTo("#l{n}w{k}",{{opacity:0,y:22,scale:1.25}},{{opacity:1,y:0,scale:1,duration:0.12,ease:"power2.out",immediateRender:false}},{tk:.3f});tl.set("#l{n}w{k}",{{opacity:0}},0);')
    cls = 'ln end' if n == 6 else 'ln'
    txt.append(f'<div class="{cls}" id="ln{n}" data-slot="{slots[n]}">{" ".join(spans)}</div>')
    if n in clear_before:
        J(f'tl.to("' + ','.join(f'#ln{m}' for m in range(n)) + f'",{{opacity:0,duration:0.12}},{s[n]-0.12:.3f});')

sfx_html = ''.join(f'<audio id="x{i}" class="clip" src="assets/sfx/{nm}" data-start="{t:.3f}" data-duration="{d}" data-track-index="{20+i%4}" data-volume="{v}"></audio>' for i, (nm, t, d, v) in enumerate(sfx))
svg = open('../avatar/avatar.svg').read()
out = f'''<!doctype html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#0b1d33}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(ellipse at 50% 45%,#1d3f66 0%,#0f2440 60%,#08142a 100%);font-family:'Inter',sans-serif}}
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
.stamp{{position:absolute;text-align:center;font:900 170px/1 'Inter',sans-serif;letter-spacing:-5px;border-radius:26px;padding:10px 26px;z-index:8}}
.bar{{position:absolute;width:240px;transform-origin:50% 100%;border:6px solid #fff;border-bottom:none;border-radius:14px 14px 0 0;box-shadow:0 8px 0 rgba(0,0,0,.3);z-index:3}}
.val{{display:block;text-align:center;margin-top:18px;font:900 50px 'Inter',sans-serif;color:#fff;letter-spacing:-2px}}
.loan{{background:repeating-linear-gradient(45deg,#F2C200 0 22px,#e0b000 22px 44px);border-color:#fff}}
.loan b{{display:block;text-align:center;margin-top:40px;font:900 52px 'Inter',sans-serif;color:#111}}
.bc{{position:absolute;height:140px;width:140px;object-fit:contain;z-index:6;filter:drop-shadow(5px 0 0 #fbf8f1) drop-shadow(-5px 0 0 #fbf8f1) drop-shadow(0 5px 0 #fbf8f1) drop-shadow(0 -5px 0 #fbf8f1) drop-shadow(0 10px 0 rgba(0,0,0,.35))}}
#base{{position:absolute;left:90px;top:1250px;width:640px;height:8px;background:#fff;border-radius:4px;z-index:4}}
#loanlab{{position:absolute;left:690px;font:800 44px/1.05 'JetBrains Mono',monospace;color:#F2C200;z-index:6}}
#src{{position:absolute;left:90px;top:1275px;width:440px;font:600 24px/1.35 'JetBrains Mono',monospace;color:rgba(255,255,255,.7);z-index:4}}
#vs{{position:absolute;left:420px;top:1050px;font:900 150px 'Inter',sans-serif;color:#F2C200;text-shadow:0 8px 0 rgba(0,0,0,.45);z-index:9}}
#loanllab{{position:absolute;font:900 64px Inter,sans-serif;color:#111;background:#F2C200;border:8px solid #fff;border-radius:14px;padding:0 14px;z-index:8}}
#gap{{position:absolute;left:700px;top:720px;font:800 46px/1.05 'JetBrains Mono',monospace;color:#fff;transform-origin:0 50%;z-index:6}}
#more{{left:95px;top:880px;color:#111;background:#F2C200;border:12px solid #fff;font-size:110px;transform:rotate(-8deg)}}
#total{{left:380px;top:860px;color:#fff;background:#034694;border:12px solid #fff;font-size:110px}}
#today{{position:absolute;left:70px;top:1290px;font:900 40px/1.15 'Inter',sans-serif;color:#111;background:#fff;border-radius:14px;padding:12px 22px;z-index:8;box-shadow:0 10px 0 rgba(0,0,0,.35)}}
#endcr{{position:absolute;left:250px;top:820px;width:580px;height:300px;z-index:10;display:flex;justify-content:space-between;align-items:center}}
#endcr img{{height:230px}}
#endcr i{{font:900 90px 'Inter',sans-serif;color:#fff;font-style:normal}}
#dark{{position:absolute;inset:0;background:#0b0b0b;z-index:9}}
#endtxt{{position:absolute;inset:0;z-index:10}}
#av{{position:absolute;left:470px;top:1225px;width:600px;height:760px;z-index:11}}
#av svg{{overflow:visible}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div id="cam">
<div id="boardbg">
{"".join(html)}
<div id="base"></div>
<div id="src">Transfer fees paid for each current squad, after the summer 2026 window. Valuball via Kieran Maguire.</div>
<div id="gap">£62m<br>MORE</div>
</div>
<div class="strip"><span>// MATCH DAY · CHELSEA v LIVERPOOL</span><span>SQUAD <b>COST</b></span></div>
{"".join(t for t in txt if 'ln end' not in t)}
<div id="vs">VS</div>
<div class="stamp" id="more">MORE</div>
<div class="stamp" id="total">£1.175bn</div>
<div id="today">TODAY · STAMFORD BRIDGE<br>12:30 UK · 18:00 IST</div>
</div>
<div id="dark"></div>
<div id="endtxt">{"".join(t for t in txt if 'ln end' in t)}<div id="endcr"><img src="assets/img/crest_cfc.png"/><i>v</i><img src="assets/img/crest_lfc.png"/></div></div>
{avatar_html(svg)}
<audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="{END}" data-track-index="10" data-volume="1"></audio>
{sfx_html}
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});const VL={{v:0}},VC={{v:0}};
tl.set("#mouth",{{opacity:0}},0);tl.set("#mClosed",{{opacity:1}},0);
tl.set("#vs,#more,#total,#today,#loanlab,#gap,#src,#loanllab",{{opacity:0}},0);
{chr(10).join(js)}
window.__timelines["main"]=tl;
</script>
</div></body></html>'''
open('index.html', 'w').write(out)
print('END', END, 'sfx', len(sfx))
