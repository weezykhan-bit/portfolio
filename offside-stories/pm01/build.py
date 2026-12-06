# PM-01 Match Explained: Tottenham 1-1 Arsenal (PL, 6 Dec 2026). Avatar (owner's v4 + t03 rig) + crests + tactics board.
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

def wt(n, word):  # caption time of a word (same formula as the captions below)
    ws = re.findall(r'\*[^*]+\*\S*|\S+', S[n]['show']); k = next(i for i, w in enumerate(ws) if word in w)
    return s[n] + (e[n] - s[n]) * 0.8 * k / len(ws)

# ---------------- board: Spurs (white) attack the top goal, Arsenal (red) defend it. Pitch x 90-990, y 430-1170.
AR = [(330,560),(460,575),(620,575),(750,560),(300,730),(450,740),(630,740),(780,730),(430,900),(660,900)]  # a1 = Gabriel
SP = [(520,640),(640,620),(860,690),(170,720),(400,820),(700,820),(540,950),(300,1060),(780,1060),(540,1110)] # s0 Kudus, s3 Robertson, s5 Porro
for k, (x, y) in enumerate(SP): html.append(f'<div class="dw" id="b{k}" style="left:{x-26}px;top:{y-26}px"><div class="dot wht"></div></div>')
for k, (x, y) in enumerate(AR): html.append(f'<div class="dw" id="r{k}" style="left:{x-26}px;top:{y-26}px"><div class="dot red"></div></div>')
html.append('<div class="dw" id="rgk" style="left:514px;top:434px"><div class="dot gk2"></div></div>')
home = {f'b{k}': SP[k] for k in range(10)}; home.update({f'r{k}': AR[k] for k in range(10)})
def mv(i, p, t, d=0.5, ease='power2.inOut'):
    hx, hy = home[i]; J(f'tl.to("#{i}",{{x:{p[0]-hx},y:{p[1]-hy},duration:{d},ease:"{ease}"}},{t:.3f});')
BH = (540, 930)
def bto(p, t, d=0.4, ease='power1.inOut'): J(f'tl.to("#ball",{{x:{p[0]-BH[0]},y:{p[1]-BH[1]},duration:{d},ease:"{ease}"}},{t:.3f});')
def bset(p, t): J(f'tl.set("#ball",{{x:{p[0]-BH[0]},y:{p[1]-BH[1]}}},{t:.3f});')
def arrow(i, t, d=0.35): J(f'tl.fromTo("#{i}",{{strokeDashoffset:900,opacity:1}},{{strokeDashoffset:0,opacity:1,duration:{d},ease:"power2.out",immediateRender:false}},{t:.3f});tl.set("#{i}",{{opacity:0}},0);')
ARROWS = {'a_cross': 'M170 720 Q300 520 520 560', 'a_volley': 'M520 560 L560 432',
          'a_fk': 'M250 760 Q330 520 470 560', 'a_head': 'M470 560 L500 432',
          'a_post': 'M700 640 L589 440', 'a_reb': 'M589 440 L690 650', 'a_bar': 'M690 650 Q640 380 545 412'}
def goal_fx(t, stamp, score, k=16):
    pop_in('#goalfx', t, 'opacity:0,scale:0.3', 'opacity:1,scale:1', 0.2, 'power4.out'); out('#goalfx', t + 0.6, 0.3)
    pop_in(stamp, t + 0.05, 'opacity:0,scale:2.6,rotation:-12', 'opacity:1,scale:1,rotation:-5', 0.16, 'power4.in')
    punch(t + 0.2, k); X('impact-bass-1.mp3', t, 2.0, 0.55); X('sparkle.mp3', t + 0.05, 1.5, 0.3)
    J(f'tl.set("#sc",{{textContent:"{score}"}},{t:.2f});')

# L1 stakes: derby record chips (7 W + 1 D) over a dimmed board
pop_in('#rec', s[1] - 0.05, 'opacity:0,y:60', 'opacity:1,y:0', 0.25, 'back.out(1.5)')
for k in range(8):
    pop_in(f'#ch{k}', s[1] + 0.9 + k * 0.17, 'opacity:0,scale:2.2,rotation:-15', 'opacity:1,scale:1,rotation:0', 0.14, 'power4.in')
    X('pop.mp3', s[1] + 0.9 + k * 0.17, 0.4, 0.35)
count('#recw', 0, 7, s[1] + 0.9, 1.3); X('slam_title.wav', s[1], 1.0, 0.35)
out('#rec', s[2] - 0.1)
# board appears with L2
J(f'tl.fromTo("#boardbg",{{opacity:0.22}},{{opacity:1,duration:0.4,immediateRender:false}},{s[2]-0.1:.2f});tl.set("#boardbg",{{opacity:0.22}},0);')
for k in range(10):
    J(f'tl.fromTo("#b{k}",{{scale:0}},{{scale:1,duration:0.2,ease:"back.out(2.5)",immediateRender:false}},{s[2]-0.05+k*0.025:.3f});tl.set("#b{k}",{{scale:0}},0);')
    J(f'tl.fromTo("#r{k}",{{scale:0}},{{scale:1,duration:0.2,ease:"back.out(2.5)",immediateRender:false}},{s[2]+0.1+k*0.025:.3f});tl.set("#r{k}",{{scale:0}},0);')
J(f'tl.set("#rgk,#ball",{{scale:0}},0);tl.to("#rgk,#ball",{{scale:1,duration:0.2}},{s[2]+0.1:.2f});')
J(f'tl.fromTo(".dot",{{y:-3}},{{y:3,duration:0.45,ease:"sine.inOut",repeat:{int(END/0.45)},yoyo:true,stagger:{{each:0.06,from:"edges"}}}},0);')
X('pop.mp3', s[2], 0.7, 0.4)
# L2 goal 1: Robertson (b3) crosses from the left, Kudus (b0) volleys
bset((170, 720), s[2] + 0.3)
arrow('a_cross', wt(2, 'crosses') - 0.1, 0.45); bto((520, 560), wt(2, 'crosses') - 0.05, 0.5, 'sine.inOut'); X('whoosh.mp3', wt(2, 'crosses') - 0.1, 0.57, 0.4)
mv('b0', (520, 575), wt(2, 'crosses') - 0.1, 0.45)
tv = wt(2, 'volleys'); arrow('a_volley', tv, 0.15); bto((560, 412), tv, 0.16, 'power3.in')
goal_fx(tv + 0.2, '#g37', '1–0', 18)
out('#g37,#a_cross,#a_volley', s[3] - 0.1)
# L3 goal 2: Rice free kick from the left channel, Gabriel (r1) header (Arsenal attack the BOTTOM? keep board, flip labels: Arsenal now attack top goal)
J(f'tl.to(".dot.wht",{{background:"#d6332b",borderColor:"#ffe2df",duration:0.2}},{s[3]-0.05:.2f});tl.to(".dot.red",{{background:"#f4f4f4",borderColor:"#132257",duration:0.2}},{s[3]-0.05:.2f});')
J(f'tl.set(".dot.wht",{{background:"#f4f4f4",borderColor:"#132257"}},0);tl.set(".dot.red",{{background:"#d6332b",borderColor:"#ffe2df"}},0);')
pop_in('#swap', s[3] - 0.05, 'opacity:0,y:-20', 'opacity:1,y:0', 0.2); out('#swap', s[4] - 0.1)
mv('b0', SP[0], s[3], 0.3); bset((250, 760), s[3] + 0.1); mv('b3', (250, 775), s[3], 0.3)
tf = wt(3, 'free'); arrow('a_fk', tf - 0.1, 0.45); bto((470, 560), tf - 0.05, 0.5, 'sine.inOut'); X('whoosh.mp3', tf - 0.1, 0.57, 0.4)
mv('b1', (470, 575), tf, 0.45)
th = wt(3, 'heads'); arrow('a_head', th, 0.15); bto((500, 412), th, 0.16, 'power3.in')
goal_fx(th + 0.2, '#g74', '1–1', 18)
out('#g74,#a_fk,#a_head', s[4] - 0.1)
# L4 woodwork: back to Spurs attacking; Porro (b5) shot hits post, rebound, curl hits bar
J(f'tl.to(".dot.wht",{{background:"#f4f4f4",borderColor:"#132257",duration:0.2}},{s[4]-0.05:.2f});tl.to(".dot.red",{{background:"#d6332b",borderColor:"#ffe2df",duration:0.2}},{s[4]-0.05:.2f});')
mv('b1', SP[1], s[4], 0.3); mv('b3', SP[3], s[4], 0.3); bset((700, 640), s[4] + 0.05); mv('b5', (700, 655), s[4], 0.3)
tp = wt(4, 'post'); arrow('a_post', tp - 0.1, 0.2); bto((589, 440), tp - 0.1, 0.2, 'power3.in')
pop_in('#ping1', tp + 0.1, 'opacity:0,scale:0.3', 'opacity:1,scale:1', 0.12, 'power4.out'); out('#ping1', tp + 0.6, 0.2)
X('tick_wood.wav', tp + 0.1, 0.5, 0.6); punch(tp + 0.12, 10)
arrow('a_reb', tp + 0.3, 0.25); bto((690, 650), tp + 0.3, 0.28)
tb = wt(4, 'bar'); arrow('a_bar', tb - 0.25, 0.3); bto((545, 412), tb - 0.25, 0.3, 'power2.in')
pop_in('#ping2', tb + 0.05, 'opacity:0,scale:0.3', 'opacity:1,scale:1', 0.12, 'power4.out'); out('#ping2', tb + 0.6, 0.2)
X('tick_wood.wav', tb + 0.05, 0.5, 0.6); punch(tb + 0.07, 12)
pop_in('#wood', tb + 0.3, 'opacity:0,scale:2.4,rotation:10', 'opacity:1,scale:1,rotation:4', 0.16, 'power4.in'); X('slam_title.wav', tb + 0.3, 1.0, 0.4)
out('#wood,#a_post,#a_reb,#a_bar', s[5] - 0.1)
# L5 draws: 4 D chips
J(f'tl.to("#boardbg",{{opacity:0.15,duration:0.3}},{s[5]-0.1:.2f});')
pop_in('#drw', s[5] - 0.05, 'opacity:0,y:60', 'opacity:1,y:0', 0.25, 'back.out(1.5)')
for k in range(4):
    pop_in(f'#dd{k}', s[5] + 0.3 + k * 0.22, 'opacity:0,scale:2.2,rotation:12', 'opacity:1,scale:1,rotation:0', 0.14, 'power4.in'); X('pop.mp3', s[5] + 0.3 + k * 0.22, 0.4, 0.4)
out('#drw', s[6] - 0.1)
# L6 table
pop_in('#tbl', s[6] - 0.05, 'opacity:0,x:-80', 'opacity:1,x:0', 0.25, 'back.out(1.6)')
J(f'tl.fromTo("#gap",{{scale:0,rotation:-20}},{{scale:1,rotation:-6,duration:0.25,ease:"back.out(2)",immediateRender:false}},{wt(6,"4")+0.05:.2f});tl.set("#gap",{{scale:0}},0);')
X('whoosh.mp3', s[6], 0.57, 0.35); X('sparkle.mp3', wt(6, '4'), 1.2, 0.3)
out('#tbl', s[7] - 0.1)
# end question
pop_in('#endq', s[7] - 0.05, 'opacity:0,scale:2,rotation:-6', 'opacity:1,scale:1,rotation:-2', 0.18, 'power4.in')
pop_in('#yes', s[7] + 1.0, 'opacity:0,scale:2.2,x:-60', 'opacity:1,scale:1,x:0', 0.16, 'power4.in')
pop_in('#no', s[7] + 1.35, 'opacity:0,scale:2.2,x:60', 'opacity:1,scale:1,x:0', 0.16, 'power4.in')
J(f'tl.to("#yes,#no",{{scale:1.06,duration:0.35,yoyo:true,repeat:{int((END-s[7]-1.9)/0.35)},ease:"sine.inOut",stagger:0.17}},{s[7]+1.6:.2f});')
X('slam_title.wav', s[7], 1.2, 0.45); X('pop.mp3', s[7] + 1.0, 0.7, 0.5); X('pop.mp3', s[7] + 1.35, 0.7, 0.5)

# ---------------- PEOPLE: name cards (no licence-clean photos checked in time), slap in when the name is spoken
CRS = {'T': 'crest_thfc.png', 'A': 'crest_afc.png'}
people = []
def card(pid, name, sub, club, t, t_out, x, y, w=420, fs=92, rot=-3):
    people.append(f'<div class="nc" id="{pid}" style="left:{x}px;top:{y}px;width:{w}px"><small>{sub}</small><b style="font-size:{fs}px">{name}</b>'
                  f'<img class="pcr" src="assets/img/{CRS[club]}"/></div>')
    pop_in(f'#{pid}', t, f'opacity:0,scale:0.35,rotation:{rot*4}', f'opacity:1,scale:1,rotation:{rot}', 0.2, 'back.out(1.8)')
    out(f'#{pid}', t_out); X('pop.mp3', t, 0.6, 0.45)
BLx, BLy = 30, 1200
card('ncArt', 'ARTETA', 'ARSENAL MANAGER', 'A', wt(1, 'Arteta'), s[2] - 0.1, BLx, BLy, 420, 92, -3)
card('ncRob', 'ROBERTSON', 'SPURS', 'T', wt(2, 'Robertson'), wt(2, 'Kudus') - 0.05, BLx, BLy, 440, 74, -3)
card('ncKud', 'KUDUS', "SPURS · 37'", 'T', wt(2, 'Kudus'), s[3] - 0.1, BLx, BLy, 420, 100, 3)
card('ncRic', 'RICE', 'ARSENAL · FREE KICK', 'A', wt(3, 'Rice'), wt(3, 'Gabriel') - 0.05, BLx, BLy, 420, 110, -3)
card('ncGab', 'GABRIEL', "ARSENAL · 74'", 'A', wt(3, 'Gabriel'), s[4] - 0.1, BLx, BLy, 420, 90, 3)
card('ncPor', 'PORRO', "SPURS · 78'", 'T', wt(4, 'Porro'), s[5] - 0.1, BLx, BLy, 420, 104, -3)

# ---------------- hook: crests + 1–1 on frame 0, already moving
J('tl.fromTo("#hC",{scale:1.35,rotation:-14},{scale:1,rotation:-6,duration:0.22,ease:"power4.in"},0.0);')
J('tl.fromTo("#hL",{scale:1.35,rotation:16},{scale:1,rotation:7,duration:0.22,ease:"power4.in"},0.0);')
J('tl.fromTo("#h30",{scale:1.7,rotation:-16},{scale:1,rotation:-5,duration:0.24,ease:"power4.in"},0.0);')
J('tl.fromTo("#hC",{y:0},{y:-16,duration:2.6,ease:"none",immediateRender:false},0.2);tl.fromTo("#hL",{y:0},{y:14,duration:2.6,ease:"none",immediateRender:false},0.2);')
J('tl.fromTo("#h30",{x:0},{x:12,duration:0.12,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false},0.2);')
J('tl.fromTo("#cam",{scale:1.08},{scale:1,duration:1.6,ease:"power2.out"},0);'); punch(1.0, 14)
# hook woodwork pings on "post" and "bar"
for n, w in enumerate(['post', 'bar']):
    t = 0.1 + 1.12 * [k for k, x in enumerate(re.findall(r'\*[^*]+\*\S*|\S+', S[0]['show'])) if w in x.lower()][0] / len(re.findall(r'\*[^*]+\*\S*|\S+', S[0]['show']))
    X('tick_wood.wav', t, 0.5, 0.5)
X('impact-bass-2.mp3', 0.0, 2.4, 0.45); X('pop.mp3', 0.0, 0.7, 0.5); X('slam_title.wav', 0.05, 1.2, 0.4)
J(f'tl.to("#hC",{{x:{40-90},y:{30-470},scale:0.24,rotation:0,duration:0.45,ease:"power3.inOut"}},{s[1]-0.15:.2f});')
J(f'tl.to("#hL",{{x:{968-640},y:{30-470},scale:0.24,rotation:0,duration:0.45,ease:"power3.inOut"}},{s[1]-0.12:.2f});')
J(f'tl.to("#h30",{{y:300,rotation:15,opacity:0,duration:0.35,ease:"power2.in"}},{s[1]-0.15:.2f});')
J(f'tl.fromTo(".strip",{{opacity:0,y:-30}},{{opacity:1,y:0,duration:0.3,immediateRender:false}},{s[1]+0.2:.2f});tl.set(".strip",{{opacity:0}},0);')
J(f'tl.set("#sc",{{textContent:"0–0"}},{s[1]:.2f});tl.set("#sc",{{textContent:"1–1"}},0);')
X('whoosh.mp3', s[1] - 0.15, 0.57, 0.4)

# ---------------- avatar (owner's, never redrawn)
J('tl.fromTo("#av",{y:90},{y:0,duration:0.35,ease:"back.out(1.6)"},0.0);')
J(f'tl.fromTo("#avbody,#armL,#armR",{{y:0}},{{y:-6,duration:0.5,ease:"sine.inOut",repeat:{int(END/0.5)-1},yoyo:true}},0.4);')
J('tl.set("#armL",{rotation:8},0);tl.set("#armR",{rotation:-148},0);tl.set("#foreL",{rotation:0},0);tl.set("#foreR",{rotation:-12},0);')
J('tl.fromTo("#foreR",{rotation:-30},{rotation:10,duration:0.18,yoyo:true,repeat:7,ease:"sine.inOut",immediateRender:false},0.0);')
P = sorted([(1.5,'up'),(s[1],'count'),(s[2],'point'),(s[3],'point'),(s[3]+1.8,'both'),(s[4],'point'),(s[4]+1.6,'shrug'),
            (s[5],'count'),(s[6],'up'),(s[7],'shrug'),(s[7]+1.0,'point')])
for t, n in P: J(pose(n, t))
for t in [s[1] + 0.4]: J(f'tl.to("#foreL",{{rotation:-30,duration:0.2,yoyo:true,repeat:3,ease:"sine.inOut"}},{t:.2f});')
for t in [s[2] + 2.0, s[3] + 2.2, s[4] + 1.2, s[7]]:
    J(f'tl.to("#brows",{{y:-14,duration:0.12,yoyo:true,repeat:1,repeatDelay:0.45}},{t:.2f});')
for t, r in [(s[1], -6), (s[2], 5), (s[3], -5), (s[4], 4), (s[5], -4), (s[6], 5), (s[7], -3)]:
    J(f'tl.to("#head",{{rotation:{r},duration:0.3,ease:"sine.inOut"}},{t:.2f});')
J('tl.set("#head",{rotation:0},0);')
# ---------------- word-by-word captions (cs01 style): numbers, YES/NO, RED highlighted
NUM = re.compile(r"[0-9£$%]|^(YES|NO|RED|AND)\b")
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
.ln{{position:absolute;left:60px;top:212px;width:960px;font:800 64px/1.1 'Inter',sans-serif;color:#fff;letter-spacing:-1.2px;text-shadow:0 5px 0 rgba(0,0,0,.45);z-index:12}}
.w{{display:inline-block}}
.hot{{background:#F2C200;color:#111;padding:0 10px;border-radius:6px;text-shadow:none}}
#boardbg{{position:absolute;inset:0;opacity:.22;transform:translateY(46px)}}
.dw{{position:absolute;width:52px;height:52px}}
.dot{{width:52px;height:52px;border-radius:50%;border:6px solid #fff;box-shadow:0 5px 0 rgba(0,0,0,.35)}}
.wht{{background:#f4f4f4;border-color:#132257}} .red{{background:#d6332b;border-color:#ffe2df}} .gk2{{background:#222;border-color:#ffe2df}}
#ball{{position:absolute;left:{BH[0]-14}px;top:{BH[1]-14}px;width:28px;height:28px;border-radius:50%;background:#fff;border:4px solid #111;box-shadow:0 4px 0 rgba(0,0,0,.4);z-index:5}}
.tag{{position:absolute;font:800 34px 'JetBrains Mono',monospace;color:#111;background:#F2C200;padding:4px 14px;border-radius:8px;z-index:6;white-space:nowrap}}
.stamp{{position:absolute;text-align:center;font:900 120px/1 'Inter',sans-serif;letter-spacing:-3px;border-radius:22px;padding:10px 26px;z-index:8;border:10px solid #fff;color:#fff;box-shadow:0 12px 0 rgba(0,0,0,.35)}}
.stamp small{{display:block;font:800 34px 'JetBrains Mono',monospace;letter-spacing:0}}
#hC{{position:absolute;left:90px;top:470px;height:420px;transform-origin:0 0;z-index:7;{CUT}}}
#hL{{position:absolute;left:640px;top:470px;height:420px;transform-origin:0 0;z-index:7;{CUT}}}
#h30{{left:250px;top:930px;background:#132257;font-size:250px;padding:6px 40px}}
#goalfx{{position:absolute;left:340px;top:330px;width:400px;height:180px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.95),rgba(242,194,0,.6) 40%,rgba(242,194,0,0) 70%);z-index:6}}
.ping{{position:absolute;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle,#fff,rgba(242,194,0,.85) 45%,rgba(242,194,0,0) 72%);z-index:6}}
.panel{{position:absolute;left:60px;top:470px;width:960px;background:linear-gradient(180deg,rgba(8,26,16,.95),rgba(4,14,9,.95));border:6px solid #F2C200;border-radius:28px;z-index:8;padding:40px 40px 46px;text-align:center}}
.panel small{{display:block;font:800 38px 'JetBrains Mono',monospace;color:#F2C200;letter-spacing:1px}}
.panel .big{{font:900 120px/1.05 'Inter',sans-serif;color:#fff;margin:18px 0 26px;letter-spacing:-3px}}
.panel .big b{{color:#F2C200}}
.chips{{display:flex;justify-content:center;gap:14px;flex-wrap:wrap}}
.chip{{width:96px;height:96px;border-radius:18px;border:6px solid #fff;font:900 64px/84px 'Inter',sans-serif;color:#fff;box-shadow:0 8px 0 rgba(0,0,0,.35)}}
.cw{{background:#1c8c3c}} .cd{{background:#6b7280}}
#tbl{{position:absolute;left:90px;top:520px;width:900px;z-index:8}}
.row{{display:flex;align-items:center;gap:24px;font:900 70px 'Inter',sans-serif;color:#fff;background:rgba(0,0,0,.6);border-radius:18px;padding:18px 28px;margin-bottom:24px;border:5px solid transparent}}
.row img{{height:100px}} .row b{{font-family:'JetBrains Mono',monospace;color:#F2C200;width:150px}} .row span{{margin-left:auto;font-family:'JetBrains Mono',monospace}}
#tA{{border-color:#F2C200;background:#9c1c1c}}
#gap{{position:absolute;right:150px;top:150px;z-index:9;font:900 64px 'Inter',sans-serif;color:#111;background:#F2C200;padding:10px 24px;border-radius:16px;border:6px solid #fff;box-shadow:0 10px 0 rgba(0,0,0,.35)}}
#endq{{left:70px;top:500px;width:940px;background:#F2C200;color:#111;font-size:112px;line-height:1.0}}
#endq small{{color:#111;margin-bottom:14px}}
.btn{{position:absolute;top:950px;width:400px;text-align:center;font:900 140px/1 'Inter',sans-serif;color:#fff;border:10px solid #fff;border-radius:26px;padding:22px 0;z-index:9;box-shadow:0 12px 0 rgba(0,0,0,.35)}}
#yes{{left:90px;background:#1c8c3c}} #no{{left:540px;background:#c0262d}}
.nc .pcr{{position:absolute;right:-30px;top:-78px;height:118px;{CUT}}}
.nc{{position:absolute;padding-right:40px !important;z-index:10;opacity:0;background:#fbf8f1;color:#111;border-radius:24px;padding:26px 30px 30px;box-shadow:0 0 0 8px #fff,0 16px 0 8px rgba(0,0,0,.35)}}
.nc small{{display:block;font:800 30px 'JetBrains Mono',monospace;color:#132257;margin-bottom:6px}}
.nc b{{display:block;margin-top:14px;font-family:'Inter',sans-serif;font-weight:900;line-height:1.02;letter-spacing:-3px}}
#av{{position:absolute;left:470px;top:1150px;width:600px;height:760px;z-index:11}}
#av svg{{overflow:visible}}
#goalfx,.ping,#g37,#g74,#wood,#rec,#drw,#tbl,#endq,#yes,#no,#swap,#mouth,.ln .w,.chip{{opacity:0}}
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
{"".join(html)}
<div id="ball"></div>
<div id="goalfx"></div>
<div class="ping" id="ping1" style="left:514px;top:365px"></div><div class="ping" id="ping2" style="left:470px;top:330px"></div>
<div class="tag" id="swap" style="left:610px;top:1110px">ARSENAL ATTACK ↑</div>
</div>
<div class="strip"><i>MATCH EXPLAINED</i><span id="sc">1–1</span><i>PREMIER LEAGUE</i></div>
<img id="hC" src="assets/img/crest_thfc.png"/><img id="hL" src="assets/img/crest_afc.png"/>
<div class="stamp" id="h30">1–1</div>
<div class="stamp" id="g37" style="left:560px;top:700px;background:#132257">37'<small>KUDUS · 1–0</small></div>
<div class="stamp" id="g74" style="left:560px;top:700px;background:#9c1c1c">74'<small>GABRIEL · 1–1</small></div>
<div class="stamp" id="wood" style="left:420px;top:720px;background:#132257;font-size:96px">POST<br>+ BAR<small>PORRO · 78'</small></div>
<div class="panel" id="rec"><small>ARTETA v SPURS · LAST 8 DERBIES</small><div class="big"><b id="recw">0</b> WINS · <b>1</b> DRAW</div>
 <div class="chips">{"".join(f'<div class="chip {"cw" if k<7 else "cd"}" id="ch{k}">{"W" if k<7 else "D"}</div>' for k in range(8))}</div></div>
<div class="panel" id="drw"><small>ARSENAL · PREMIER LEAGUE</small><div class="big"><b>4</b> DRAWS<br>IN A ROW</div>
 <div class="chips">{"".join(f'<div class="chip cd" id="dd{k}">D</div>' for k in range(4))}</div></div>
<div id="tbl"><div class="row" id="tA"><b>1st</b><img src="assets/img/crest_afc.png"/>ARSENAL<span>31</span></div>
 <div class="row"><b>2nd</b>MAN CITY<span>27</span></div>
 <div class="row"><b>10th</b><img src="assets/img/crest_thfc.png"/>SPURS<span>20</span></div><div id="gap">+4</div></div>
<div class="stamp" id="endq"><small>POST · BAR · 1–1</small>DID SPURS DESERVE TO WIN?</div>
<div class="btn" id="yes">YES</div><div class="btn" id="no">NO</div>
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
tl.set("#goalfx,.ping,#g37,#g74,#wood,#rec,#drw,#tbl,#endq,#yes,#no,#swap",{{opacity:0}},0);
{chr(10).join(js)}
tl.to({{}},{{duration:0.01}},{END-0.01:.2f});
window.__timelines["main"]=tl;
</script>
</div></body></html>'''
open('index.html', 'w').write(html_out)
print('END', END, 'sfx', len(sfx))
