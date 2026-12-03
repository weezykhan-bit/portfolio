# T-03 Ranieri's Leicester 4-4-2. Avatar + photo badge + crest + moving tactics board.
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

# ---------------- board (screen coords). Leicester defend the bottom goal.
BL0 = [(300,1190),(450,1195),(630,1190),(780,1195),(290,1095),(440,1110),(640,1100),(800,1105),(500,1000),(600,990)]
BL  = [(280,1200),(450,1200),(630,1200),(800,1200),(260,1110),(450,1110),(630,1110),(820,1110),(470,1010),(610,1010)]
RD0 = [(270,820),(440,800),(640,800),(810,820),(390,930),(540,905),(690,930),(260,1010),(540,995),(820,1010)]
RD1 = [(x, y + 45) for x, y in RD0]
for k, (x, y) in enumerate(BL0):
    html.append(f'<div class="dw" id="b{k}" style="left:{x-30}px;top:{y-30}px"><div class="dot blue"></div></div>')
for k, (x, y) in enumerate(RD0):
    html.append(f'<div class="dw" id="r{k}" style="left:{x-30}px;top:{y-30}px"><div class="dot red"></div></div>')
html.append('<div class="dw" id="bgk" style="left:510px;top:1232px"><div class="dot gk"></div></div>')
html.append('<div class="dw" id="rgk" style="left:510px;top:645px"><div class="dot gk2"></div></div>')
cur = {f'b{k}': BL0[k] for k in range(10)}; cur.update({f'r{k}': RD0[k] for k in range(10)})
home = dict(cur)
def mv(i, p, t, d=0.6, ease='power2.inOut'):
    hx, hy = home[i]; J(f'tl.to("#{i}",{{x:{p[0]-hx},y:{p[1]-hy},duration:{d},ease:"{ease}"}},{t:.3f});'); cur[i] = p
ball = [(540, 905)]
def bto(p, t, d=0.4, ease='power1.inOut'):
    J(f'tl.to("#ball",{{x:{p[0]-14},y:{p[1]-14},duration:{d},ease:"{ease}"}},{t:.3f});'); ball.append(p)
def shift_blue(bx, t, d=0.4):  # block slides toward the ball
    J(f'tl.to("#blue",{{x:{(bx-540)*0.2:.0f},duration:{d},ease:"sine.inOut"}},{t:.3f});')

# dots appear (hook end) staggered; idle breathing on inner dots
for k in range(10):
    J(f'tl.fromTo("#b{k}",{{scale:0}},{{scale:1,duration:0.2,ease:"back.out(2.5)",immediateRender:false}},{s[1]+0.1+k*0.03:.3f});tl.set("#b{k}",{{scale:0}},0);')
    J(f'tl.fromTo("#r{k}",{{scale:0}},{{scale:1,duration:0.2,ease:"back.out(2.5)",immediateRender:false}},{s[1]+0.45+k*0.03:.3f});tl.set("#r{k}",{{scale:0}},0);')
J(f'tl.set("#bgk,#rgk,#ball",{{scale:0}},0);tl.to("#bgk,#rgk,#ball",{{scale:1,duration:0.2}},{s[1]+0.3:.2f});')
J(f'tl.fromTo(".dot",{{y:-4}},{{y:4,duration:0.45,ease:"sine.inOut",repeat:{int(END/0.45)},yoyo:true,stagger:{{each:0.07,from:"random"}}}},0);'.replace('from:"random"', 'from:"edges"'))
J(f'tl.set("#ball",{{x:526,y:891}},0);')
X('pop.mp3', s[1] + 0.1, 0.7, 0.5); X('pop.mp3', s[1] + 0.45, 0.7, 0.4)

# L2: opponents keep the ball (passes), Leicester block slides with it
seq = [5, 4, 7, 8, 6, 9, 5, 4]; t = s[2] + 0.1
for i in seq:
    p = cur[f'r{i}']; bto(p, t, 0.36); shift_blue(p[0], t + 0.05); X('click-soft.mp3', t + 0.34, 0.3, 0.35); t += 0.42
# L3: two flat lines of four
for k in range(10): mv(f'b{k}', BL[k], s[3] + 0.1, 0.55, 'back.out(1.4)')
X('whoosh.mp3', s[3] + 0.05, 0.57, 0.45)
J(f'tl.fromTo("#ln_a",{{strokeDashoffset:640}},{{strokeDashoffset:0,duration:0.35,immediateRender:false}},{s[3]+0.75:.2f});tl.set("#ln_a",{{strokeDashoffset:640}},0);')
J(f'tl.fromTo("#ln_b",{{strokeDashoffset:640}},{{strokeDashoffset:0,duration:0.35,immediateRender:false}},{s[3]+1.05:.2f});tl.set("#ln_b",{{strokeDashoffset:640}},0);')
J(f'tl.fromTo("#lab442",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:0.2,ease:"back.out(2)",immediateRender:false}},{s[3]+1.3:.2f});tl.set("#lab442",{{opacity:0}},0);')
X('pop.mp3', s[3] + 1.3, 0.7, 0.5)
# L4: opponents push up, more passes, block shuffles
for k in range(10): mv(f'r{k}', RD1[k], s[4] - 0.1, 0.7)
J(f'tl.to("#ln_a,#ln_b",{{opacity:0.35,duration:0.3}},{s[4]+0.2:.2f});')
t = s[4] + 0.5
for i in [6, 9, 7]:
    p = cur[f'r{i}']; bto(p, t, 0.34); shift_blue(p[0], t + 0.05, 0.35); X('click-soft.mp3', t + 0.32, 0.3, 0.35); t += 0.4
# L5: win it, go long, run
ti = s[5] + 0.05
bto((300, 1075), ti, 0.25); mv('b4', (300, 1075), ti - 0.05, 0.25, 'power3.out'); X('impact-bass-1.mp3', ti + 0.2, 1.5, 0.35)
J(f'tl.to("#blue",{{x:0,duration:0.3}},{ti:.2f});')
J(f'tl.to("#ln_a,#ln_b",{{opacity:0,duration:0.2}},{ti:.2f});')
tl_ = s[5] + 0.75
mv('b9', (650, 720), tl_ - 0.1, 0.85, 'power2.in'); mv('b8', (470, 760), tl_ - 0.05, 0.85, 'power2.in')
for k in range(4): mv(f'r{k}', (RD1[k][0], RD1[k][1] - 70), tl_ + 0.1, 0.9, 'power1.in')
J(f'tl.to("#ball",{{keyframes:[{{x:{480-14},y:{860-14},scale:1.6,duration:0.35,ease:"power1.out"}},{{x:{650-14},y:{720-14},scale:1,duration:0.35,ease:"power1.in"}}]}},{tl_:.2f});')
X('whoosh-cinematic.mp3', tl_, 1.0, 0.45)
for aid, d0 in [('arw1', tl_ - 0.05), ('arw2', tl_)]:
    J(f'tl.fromTo("#{aid}",{{strokeDashoffset:400}},{{strokeDashoffset:0,duration:0.8,ease:"power2.in",immediateRender:false}},{d0:.2f});tl.set("#{aid}",{{strokeDashoffset:400}},0);')
tg = tl_ + 0.85
mv('b9', (600, 690), tg, 0.25); bto((600, 690), tg, 0.25); bto((520, 652), tg + 0.3, 0.2, 'power2.in')
J(f'tl.fromTo("#goal",{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:0.14,ease:"power4.in",immediateRender:false}},{tg+0.48:.2f});tl.set("#goal",{{opacity:0}},0);tl.to("#goal",{{opacity:0,duration:0.2}},{s[6]-0.05:.2f});')
X('impact-bass-2.mp3', tg + 0.5, 2.0, 0.45)
J(f'tl.fromTo("#cam",{{scale:1}},{{scale:1.08,duration:0.9,ease:"power2.in",immediateRender:false}},{tl_:.2f});tl.to("#cam",{{scale:1,duration:0.4,ease:"power2.out"}},{tg+0.55:.2f});')
# L6 champions
J(f'tl.fromTo("#champ",{{opacity:0,scale:2.8,rotation:-4}},{{opacity:1,scale:1,rotation:-8,duration:0.16,ease:"power4.in",immediateRender:false}},{s[6]:.2f});tl.set("#champ",{{opacity:0}},0);')
J(f'tl.fromTo("#cam",{{x:-16}},{{x:0,duration:0.35,ease:"elastic.out(1,0.3)",immediateRender:false}},{s[6]+0.16:.2f});')
J(f'tl.set("#odds,#oddsL",{{opacity:0}},{s[6]+0.1:.2f});tl.set("#oddsC",{{opacity:1}},{s[6]+0.1:.2f});tl.set("#oddsC",{{opacity:0}},0);')
X('impact-bass-1.mp3', s[6], 2.1, 0.5); X('sparkle.mp3', s[6] + 0.15, 1.5, 0.4)
J(f'tl.fromTo("#trophy",{{opacity:0,scale:0.2,rotation:-25,y:220}},{{opacity:1,scale:1,rotation:6,y:0,duration:0.45,ease:"back.out(1.8)",immediateRender:false}},{s[6]-0.08:.2f});tl.set("#trophy",{{opacity:0}},0);')
J(f'tl.to("#trophy",{{rotation:-3,y:-14,duration:0.6,ease:"sine.inOut",yoyo:true,repeat:1}},{s[6]+0.4:.2f});')
J(f'tl.to("#trophy",{{opacity:0,duration:0.2}},{s[7]-0.15:.2f});')
# L7/L8: dark end card
J(f'tl.fromTo("#dark",{{opacity:0}},{{opacity:1,duration:0.35,immediateRender:false}},{s[7]-0.15:.2f});tl.set("#dark",{{opacity:0}},0);')
J(f'tl.to("#champ",{{opacity:0,duration:0.2}},{s[7]-0.15:.2f});')
J(f'tl.to(".strip,#lab442",{{opacity:0,duration:0.2}},{s[7]-0.2:.2f});')
J(f'tl.to("#av",{{x:-235,scale:1.05,duration:0.5,ease:"power3.inOut"}},{s[7]-0.1:.2f});')
X('whoosh.mp3', s[7] - 0.15, 0.57, 0.35)

# ---------------- hook: badge + crest + 5000-1
J('tl.fromTo("#badge",{scale:2.2,opacity:0,rotation:-12},{scale:1,opacity:1,rotation:-4,duration:0.18,ease:"power4.in"},0.0);')
J('tl.fromTo("#crest",{scale:2.6,opacity:0,rotation:14},{scale:1,opacity:1,rotation:8,duration:0.16,ease:"power4.in"},0.08);')
J('tl.fromTo("#badge",{y:0},{y:-18,duration:2.6,ease:"none",immediateRender:false},0.2);')
J('tl.fromTo("#odds5k",{opacity:0,scale:3},{opacity:1,scale:1,duration:0.16,ease:"power4.in"},1.3);tl.set("#odds5k",{opacity:0},0);')
J('tl.fromTo("#cam",{x:-14},{x:0,duration:0.3,ease:"elastic.out(1,0.3)",immediateRender:false},1.46);')
J('tl.fromTo("#cam",{scale:1.07},{scale:1,duration:1.3,ease:"power2.out"},0);')
X('impact-bass-2.mp3', 0.0, 2.5, 0.45); X('pop.mp3', 0.08, 0.7, 0.5); X('impact-bass-1.mp3', 1.3, 2.1, 0.5)
# move badge+crest to the corner, stamp away
J(f'tl.to("#badge",{{x:-260,y:-250,scale:0.36,rotation:0,duration:0.5,ease:"power3.inOut"}},{s[1]:.2f});')
J(f'tl.to("#crest",{{x:150,y:-372,scale:0.62,rotation:0,duration:0.5,ease:"power3.inOut"}},{s[1]+0.05:.2f});')
J(f'tl.to("#odds5k",{{x:520,rotation:20,opacity:0,duration:0.35,ease:"power2.in"}},{s[1]:.2f});')
J(f'tl.fromTo("#boardbg",{{opacity:0.25}},{{opacity:1,duration:0.4,immediateRender:false}},{s[1]:.2f});tl.set("#boardbg",{{opacity:0.25}},0);')
X('whoosh.mp3', s[1], 0.57, 0.4)

# ---------------- avatar poses, head and brows
J('tl.fromTo("#av",{y:760},{y:0,duration:0.38,ease:"back.out(1.6)"},0.0);')
J(f'tl.fromTo("#avbody,#armL,#armR",{{y:0}},{{y:-6,duration:0.5,ease:"sine.inOut",repeat:{int(END/0.5)-1},yoyo:true}},0.4);')
P = [(0.15,'point'),(s[1],'up'),(s[2],'shrug'),(s[3],'lines'),(s[4],'point'),(s[5],'up'),(s[5]+0.75,'point'),(s[6],'both'),(s[7],'point'),(s[8],'wave')]
for t, n in P: J(pose(n, t))
J('tl.set("#armL",{rotation:8},0);tl.set("#armR",{rotation:-8},0);tl.set("#foreL,#foreR",{rotation:0},0);')
# gesture wiggles while pointing / waving
for t, arm, v, n in [(0.6,'foreL',4,3),(s[4]+0.45,'foreL',4,3),(s[8]+0.45,'foreR',-4,3)]:
    J(f'tl.to("#{arm}",{{rotation:{v},duration:0.22,yoyo:true,repeat:{n},ease:"sine.inOut"}},{t:.2f});')
J(f'tl.to("#armL",{{rotation:152,duration:0.15,yoyo:true,repeat:5,ease:"sine.inOut"}},{s[6]+0.42:.2f});tl.to("#armR",{{rotation:-152,duration:0.15,yoyo:true,repeat:5,ease:"sine.inOut"}},{s[6]+0.42:.2f});')
for t in [1.32, s[3] + 1.3, s[6]]:
    J(f'tl.to("#brows",{{y:-14,duration:0.12,yoyo:true,repeat:1,repeatDelay:0.45}},{t:.2f});')
for t, r in [(s[1], -6), (s[2], 6), (s[4], -5), (s[7], 4), (s[8], -6)]:
    J(f'tl.to("#head",{{rotation:{r},duration:0.3,ease:"sine.inOut"}},{t:.2f});')
J('tl.set("#head",{rotation:0},0);')

# ---------------- text, word by word
lines = [x['show'] for x in S]
slots = {0: 0, 1: 1, 2: 0, 3: 0, 4: 1, 5: 0, 6: 0, 7: 0, 8: 1}
clear_before = {2, 3, 5, 6, 7}
txt = []
for n, ln in enumerate(lines):
    ws = re.findall(r'\*[^*]+\*|\S+', ln); spans = []
    for k, w in enumerate(ws):
        w2 = f'<b class="hot">{w[1:-1]}</b>' if w.startswith('*') else w
        spans.append(f'<span class="w" id="l{n}w{k}">{w2}</span>')
        tk = s[n] + (e[n] - s[n]) * 0.85 * k / len(ws)
        J(f'tl.fromTo("#l{n}w{k}",{{opacity:0,y:22,scale:1.25}},{{opacity:1,y:0,scale:1,duration:0.12,ease:"power2.out",immediateRender:false}},{tk:.3f});tl.set("#l{n}w{k}",{{opacity:0}},0);')
    cls = 'ln end' if n >= 7 else 'ln'
    txt.append(f'<div class="{cls}" id="ln{n}" data-slot="{slots[n]}">{" ".join(spans)}</div>')
    if n in clear_before:
        J(f'tl.to("' + ','.join(f'#ln{m}' for m in range(n)) + f'",{{opacity:0,duration:0.12}},{s[n]-0.12:.3f});')

cap = "".join(txt)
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
.ln.end{{top:520px;font-size:84px;width:960px}} .ln.end[data-slot="1"]{{top:740px;color:#F2C200}}
.w{{display:inline-block}}
.hot{{background:#F2C200;color:#111;padding:0 10px;border-radius:6px}}
#boardbg{{position:absolute;inset:0}}
.dw{{position:absolute;width:60px;height:60px}}
.dot{{width:60px;height:60px;border-radius:50%;border:6px solid #fff;box-shadow:0 6px 0 rgba(0,0,0,.35)}}
.blue{{background:#0053A0}} .red{{background:#d6332b;border-color:#ffe2df}} .gk{{background:#F2C200}} .gk2{{background:#222;border-color:#ffe2df}}
#ball{{position:absolute;left:0;top:0;width:28px;height:28px;border-radius:50%;background:#fff;border:4px solid #111;box-shadow:0 4px 0 rgba(0,0,0,.4);z-index:5}}
#lab442{{position:absolute;left:130px;top:1305px;font:800 60px 'JetBrains Mono',monospace;color:#F2C200}}
.stamp{{position:absolute;text-align:center;font:900 170px/1 'Inter',sans-serif;letter-spacing:-5px;border-radius:26px;padding:10px 26px;z-index:8}}
#odds5k{{left:110px;top:1060px;color:#ff3b30;border:14px solid #ff3b30;background:rgba(8,20,14,.7);transform:rotate(-8deg)}}
#champ{{left:90px;top:880px;color:#111;background:#F2C200;border:12px solid #fff;font-size:132px;transform:rotate(-8deg)}}
#trophy{{position:absolute;left:400px;top:380px;height:560px;z-index:7;filter:drop-shadow(0 0 30px rgba(242,194,0,.75)) drop-shadow(0 12px 0 rgba(0,0,0,.35))}}
#goal{{position:absolute;left:330px;top:560px;font:900 96px 'Inter',sans-serif;color:#F2C200;text-shadow:0 8px 0 rgba(0,0,0,.4);z-index:8}}
#badge{{position:absolute;left:190px;top:560px;width:700px;height:700px;z-index:7;filter:drop-shadow(0 14px 0 rgba(0,0,0,.35))}}
#crest{{position:absolute;left:700px;top:1030px;height:250px;z-index:7;filter:drop-shadow(5px 0 0 #fbf8f1) drop-shadow(-5px 0 0 #fbf8f1) drop-shadow(0 5px 0 #fbf8f1) drop-shadow(0 -5px 0 #fbf8f1) drop-shadow(0 10px 0 rgba(0,0,0,.35))}}
#tag{{position:absolute;left:250px;top:1215px;width:580px;text-align:center;font:800 40px 'JetBrains Mono',monospace;color:#fff;z-index:7}}
#dark{{position:absolute;inset:0;background:#0b0b0b;z-index:9}}
#endtxt{{position:absolute;inset:0;z-index:10}}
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
 <path id="ln_a" d="M230 1200 L850 1200" stroke="#F2C200" stroke-width="10" stroke-dasharray="640" stroke-linecap="round"/>
 <path id="ln_b" d="M210 1110 L870 1110" stroke="#F2C200" stroke-width="10" stroke-dasharray="640" stroke-linecap="round"/>
 <path id="arw1" d="M610 1000 C640 900 660 800 650 730" stroke="#F2C200" stroke-width="9" stroke-dasharray="400" stroke-linecap="round"/>
 <path id="arw2" d="M470 1000 C460 900 465 830 470 770" stroke="#F2C200" stroke-width="9" stroke-dasharray="400" stroke-linecap="round"/>
</svg>
<div id="blue" style="position:absolute;inset:0">{"".join(h for h in html if 'id="b' in h)}</div>
{"".join(h for h in html if 'id="b' not in h)}
<div id="ball"></div>
<div id="lab442">4-4-2</div>
</div>
<div class="strip"><span>// RANIERI · LEICESTER 2015–16</span><span style="position:relative"><i id="oddsL" style="font-style:normal">ODDS </i><b id="odds">5000–1</b><b id="oddsC" style="position:absolute;right:0;opacity:0;background:#F2C200;color:#111;padding:0 8px">CHAMPIONS</b></span></div>
{"".join(t for t in txt if 'ln end' not in t)}
<img id="badge" src="assets/img/b_ranieri.png"/>
<img id="crest" src="assets/img/leicester.png"/>
<div class="stamp" id="odds5k">5000–1</div>
<div id="goal">GOAL</div>
<img id="trophy" src="assets/img/trophy_pl.png"/>
<div class="stamp" id="champ">CHAMPIONS</div>
</div>
<div id="dark"></div>
<div id="endtxt">{"".join(t for t in txt if 'ln end' in t)}</div>
{avatar_html(svg)}
<audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="{END}" data-track-index="10" data-volume="1"></audio>
{sfx_html}
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
tl.set("#mouth",{{opacity:0}},0);tl.set("#mClosed",{{opacity:1}},0);
{chr(10).join(js)}
window.__timelines["main"]=tl;
</script>
</div></body></html>'''
open('index.html', 'w').write(out)
print('END', END, 'sfx', len(sfx))
