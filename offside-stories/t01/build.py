# T-01 test (5-7 s): format T hook. Avatar + word-by-word text + formation morph + counter.
import subprocess, json, re, numpy as np, soundfile as sf
G=[0.25,0.2,0.2]; segs=[]; t=0; parts=[]
for i in range(3):
    a,sr=sf.read(f'vo/p{i}.wav'); t+=G[i]; segs.append((t,t+len(a)/sr))
    parts.append(np.zeros(int(G[i]*sr))); parts.append(a); t+=len(a)/sr
END=round(t+1.4,2); parts.append(np.zeros(int(1.4*sr)))
vo=np.concatenate(parts); sf.write('assets/audio/vo.wav',vo,sr)
# mouth envelope at 15 fps
hop=sr//15; rms=[float(np.sqrt(np.mean(vo[k:k+hop]**2))) for k in range(0,len(vo),hop)]
thr=max(rms)*0.12; mouth=[]; prev=None
for k,r in enumerate(rms):
    st='o' if r>thr else 'c'
    if st!=prev: mouth.append((round(k/15,3),st)); prev=st
# avatar svg inline with switchable mouth + brows group
sv=open('../avatar/avatar.svg').read()
sv=sv.replace('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 760" width="600" height="760">','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 760" width="600" height="760" id="avsvg">')
sv=sv.replace('<g id="mouth">','<path id="mClosed" d="M276 446 C290 452 310 452 324 446" fill="none" stroke="#7d302d" stroke-width="6" style="opacity:0"/><g id="mouth">')
sv=sv.replace(' <!-- brows -->',' <g id="brows">').replace(' <!-- sunglasses -->',' </g>\n <!-- sunglasses -->')
for i in ['faceclip','faceP','lens','skin','beard','side','hair','shirt']:
    sv=sv.replace(f'id="{i}"',f'id="av_{i}"').replace(f'url(#{i})',f'url(#av_{i})').replace(f'href="#{i}"',f'href="#av_{i}"')
# formation dots: 4-1-4-1 -> 3-4-3 (y grows toward own goal)
A=[(250,1040),(430,1040),(650,1040),(830,1040),(540,950),(230,850),(430,850),(650,850),(850,850),(540,680)]
B=[(170,880),(330,1040),(540,1060),(910,880),(750,1040),(300,690),(430,880),(650,880),(780,690),(540,660)]
js=[]; html=[]
for k,(x,y) in enumerate(A):
    html.append(f'<div class="dot" id="d{k}" style="left:{x-34}px;top:{y-34}px"></div>')
    js.append(f'tl.fromTo("#d{k}",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:0.22,ease:"back.out(2.5)"}},{0.05+k*0.035:.3f});')
    bx,by=B[k]; js.append(f'tl.to("#d{k}",{{x:{bx-x},y:{by-y},duration:0.7,ease:"power3.inOut"}},3.05);')
html.append('<div class="dot gk" id="gk" style="left:506px;top:1116px"></div>')
js.append('tl.fromTo("#gk",{scale:0},{scale:1,duration:0.2,ease:"back.out(2.5)"},0.02);')
# word-by-word lines
lines=[("Chelsea lost <b class=hot>3–0</b> at Arsenal.",0),("Conte changed <b class=hot2>one thing.</b>",1),("Then won <b class=hot>13</b> in a row.",2)]
txt=[]
for n,(ln,si) in enumerate(lines):
    s0,s1=segs[si]; words=re.findall(r'<b[^>]*>.*?</b>|\S+',ln); spans=[]
    for k,w in enumerate(words):
        spans.append(f'<span class="w" id="l{n}w{k}">{w}</span>')
        tk=s0+(s1-s0)*0.85*k/len(words)
        js.append(f'tl.fromTo("#l{n}w{k}",{{opacity:0,y:24,scale:1.25}},{{opacity:1,y:0,scale:1,duration:0.12,ease:"power2.out",immediateRender:false}},{tk:.3f});')
        js.append(f'tl.set("#l{n}w{k}",{{opacity:0}},0);')
    txt.append(f'<div class="ln" id="ln{n}">{" ".join(spans)}</div>')
# line 0 and 1 stay, line 2 replaces both
js.append(f'tl.to("#ln0,#ln1",{{opacity:0,duration:0.15}},{segs[2][0]-0.12:.3f});')
for k,(tm,st) in enumerate(mouth):
    js.append(f'tl.set("#mouth",{{opacity:{1 if st=="o" else 0}}},{tm});tl.set("#mClosed",{{opacity:{0 if st=="o" else 1}}},{tm});')
js.append('tl.set("#mouth",{opacity:0},0);tl.set("#mClosed",{opacity:1},0);')
body=f'''<!doctype html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#0d3b28}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(ellipse at 50% 45%,#16573a 0%,#0d3b28 60%,#082618 100%);font-family:'Inter',sans-serif}}
#cam{{position:absolute;inset:0;transform-origin:50% 45%}}
.strip{{position:absolute;top:235px;left:60px;right:60px;display:flex;justify-content:space-between;font:600 30px 'JetBrains Mono',monospace;color:rgba(255,255,255,.72);letter-spacing:1px}}
.strip b{{color:#F2C200;font-weight:800}}
.ln{{position:absolute;left:60px;top:330px;width:960px;font:800 76px/1.08 'Inter',sans-serif;color:#fff;letter-spacing:-1.5px}}
#ln1{{top:500px}} #ln2{{top:330px;font-size:92px}}
.w{{display:inline-block}}
.hot{{background:#F2C200;color:#111;padding:0 10px;border-radius:6px}}
.hot2{{color:#F2C200}}
svg.pitch{{position:absolute;left:0;top:0}}
.dot{{position:absolute;width:68px;height:68px;border-radius:50%;background:#1f4fd6;border:6px solid #fff;box-shadow:0 6px 0 rgba(0,0,0,.35)}}
.dot.gk{{background:#F2C200}}
.lab{{position:absolute;font:800 64px 'JetBrains Mono',monospace;color:#fff}}
#stamp{{position:absolute;left:250px;top:760px;width:580px;text-align:center;font:900 230px/1 'Inter',sans-serif;color:#ff3b30;border:16px solid #ff3b30;border-radius:28px;transform:rotate(-10deg);background:rgba(8,20,14,.55);letter-spacing:-6px}}
#big13{{position:absolute;left:150px;top:690px;font:900 380px/1 'Inter',sans-serif;color:#F2C200;letter-spacing:-12px;text-shadow:0 14px 0 rgba(0,0,0,.35)}}
#av{{position:absolute;left:470px;top:1180px;width:600px;height:760px;transform-origin:50% 100%}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div id="cam">
<div class="strip"><span>// 01 — CONTE · 2016–17</span><span>WINS IN A ROW <b id="ctr">0</b></span></div>
{"".join(txt)}
<div id="board" style="position:absolute;left:0;top:0;width:1080px;height:1920px;transform:translate(0,120px) scale(.8);transform-origin:540px 560px">
<svg class="pitch" width="1080" height="1920" viewBox="0 0 1080 1920" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="6" stroke-linecap="round">
 <rect x="80" y="560" width="920" height="640" rx="4"/>
 <path d="M80 560 L1000 560"/><circle cx="540" cy="560" r="120"/>
 <rect x="320" y="1050" width="440" height="150"/><rect x="430" y="1140" width="220" height="60"/>
 <path d="M440 1050 A110 110 0 0 1 640 1050"/>
</svg>
{"".join(html)}
<div class="lab" id="labA" style="left:700px;top:585px">4-1-4-1</div>
<svg id="cross" width="1080" height="1920" style="position:absolute;left:0;top:0" fill="none" stroke="#ff3b30" stroke-width="12" stroke-linecap="round"><path id="xline" d="M690 622 L960 614" stroke-dasharray="260" stroke-dashoffset="260"/></svg>
<div class="lab" id="labB" style="left:700px;top:585px;color:#F2C200">3-4-3</div>
</div>
<div id="stamp">3–0</div>
<div id="big13">13</div>
</div>
<div id="av">{sv}</div>
<audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="{END}" data-track-index="10" data-volume="1"></audio>
<audio id="x0" class="clip" src="assets/sfx/pop.mp3" data-start="0.05" data-duration="0.7" data-track-index="20" data-volume="0.45"></audio>
<audio id="x1" class="clip" src="assets/sfx/impact-bass-1.mp3" data-start="1.05" data-duration="2.1" data-track-index="21" data-volume="0.5"></audio>
<audio id="x2" class="clip" src="assets/sfx/whoosh.mp3" data-start="3.0" data-duration="0.57" data-track-index="22" data-volume="0.45"></audio>
<audio id="x3" class="clip" src="assets/sfx/pop.mp3" data-start="3.75" data-duration="0.7" data-track-index="20" data-volume="0.5"></audio>
<audio id="x4" class="clip" src="assets/sfx/impact-bass-1.mp3" data-start="{segs[2][0]+0.75:.2f}" data-duration="2.1" data-track-index="23" data-volume="0.45"></audio>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#av",{{y:700}},{{y:0,duration:0.38,ease:"back.out(1.6)"}},0);
tl.fromTo("#av",{{rotation:-3}},{{rotation:3,duration:0.5,ease:"sine.inOut",repeat:{int(END/0.5)-1},yoyo:true}},0.38);
tl.fromTo("#cam",{{scale:1.06}},{{scale:1,duration:1.2,ease:"power2.out"}},0);
tl.set("#stamp",{{opacity:0}},0);tl.set("#big13",{{opacity:0}},0);tl.set("#labB",{{opacity:0}},0);
tl.fromTo("#labA",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:0.2}},0.45);
tl.fromTo("#stamp",{{opacity:0,scale:2.6}},{{opacity:1,scale:1,duration:0.16,ease:"power4.in",immediateRender:false}},1.05);
tl.fromTo("#cam",{{x:-14}},{{x:0,duration:0.3,ease:"elastic.out(1,0.3)",immediateRender:false}},1.21);
tl.fromTo("#brows",{{y:0}},{{y:-14,duration:0.12,yoyo:true,repeat:1,repeatDelay:0.5}},1.1);
tl.to("#stamp",{{opacity:0,scale:0.8,duration:0.15}},2.85);
tl.to("#xline",{{strokeDashoffset:0,duration:0.25}},3.0);
tl.to("#labA,#xline",{{opacity:0,duration:0.12}},3.62);
tl.fromTo("#labB",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:0.18,ease:"back.out(2)",immediateRender:false}},3.75);
tl.fromTo("#brows",{{y:0}},{{y:-14,duration:0.12,yoyo:true,repeat:1,repeatDelay:0.4,immediateRender:false}},3.8);
const c={{v:0}};
tl.to(c,{{v:13,duration:0.75,ease:"power1.in",onUpdate:()=>{{document.getElementById("ctr").textContent=Math.round(c.v)}}}},{segs[2][0]+0.1:.2f});
tl.fromTo("#big13",{{opacity:0,scale:3}},{{opacity:1,scale:1,duration:0.16,ease:"power4.in",immediateRender:false}},{segs[2][0]+1.05:.2f});
tl.to(".dot",{{opacity:0.35,duration:0.2}},{segs[2][0]+1.0:.2f});
{chr(10).join(js)}
window.__timelines["main"]=tl;
</script>
</div></body></html>'''
open('index.html','w').write(body)
print('END',END,'segs',segs,'mouth changes',len(mouth))
