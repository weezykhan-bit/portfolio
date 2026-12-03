"""Collage-style reel: one paper world, six stations, the camera travels between them.
Pieces are code-drawn PNGs (gen_assets.py); this writes the HyperFrames project."""
import json, os, random

M = json.load(open('assets/manifest.json'))
TOTAL = 23.22
W = 1080
random.seed(4)

html, js = [], []
uid = [0]


def nid(p='p'):
    uid[0] += 1
    return f'{p}{uid[0]}'


def piece(img, st, cx, cy, rot=0, scale=1.0, z=2, show=True, cls=''):
    """place a piece; returns its id. Hidden pieces are revealed by slap()/other tweens."""
    w, h = M[img]
    i = nid()
    x = st * W + cx - w / 2
    html.append(f'<div class="p {cls}" id="{i}" style="left:{x:.0f}px;top:{cy - h / 2:.0f}px;width:{w}px;height:{h}px;z-index:{z};'
                f'opacity:{1 if show else 0}"><img src="assets/img/{img}.png" width="{w}" height="{h}"></div>')
    js.append(f'gsap.set("#{i}",{{rotation:{rot},scale:{scale}}});')
    return i, rot, scale


def slap(p, t, d=0.2, frm=1.45, dr=-10, dy=-30):
    i, rot, sc = p
    js.append(f'tl.set("#{i}",{{opacity:1}},{t:.3f});')
    js.append(f'tl.fromTo("#{i}",{{scale:{sc * frm:.3f},rotation:{rot + dr},y:{dy}}},{{scale:{sc},rotation:{rot},y:0,duration:{d},ease:"steps(4)",immediateRender:false}},{t:.3f});')


def boil(p, t0, t1, amp=0.9, fps=5):
    """stop-motion wobble: the piece is nudged a hair every few frames (deterministic)"""
    i, rot, sc = p
    t = t0
    while t < t1:
        js.append(f'tl.set("#{i}",{{rotation:{rot + random.uniform(-amp, amp):.2f}}},{t:.3f});')
        t += 1 / fps


def word(name, st, cx, cy, t, stag=0.045, maxw=940, z=5, t_end=None):
    wd = M[name]
    k = min(1.0, maxw / wd['width'])
    out = []
    for n, l in enumerate(wd['letters']):
        i = nid('l')
        x = st * W + cx + (l['x'] - wd['width'] / 2) * k
        y = cy + l['y'] * k
        html.append(f'<div class="p" id="{i}" style="left:{x:.0f}px;top:{y:.0f}px;width:{l["w"]}px;height:{l["h"]}px;z-index:{z};opacity:0;transform-origin:0 0">'
                    f'<img src="assets/img/{l["img"]}.png" width="{l["w"]}" height="{l["h"]}"></div>')
        p = (i, l['rot'], k)
        js.append(f'gsap.set("#{i}",{{rotation:{l["rot"]},scale:{k:.3f},transformOrigin:"50% 50%"}});')
        slap(p, t + n * stag, d=0.14, frm=1.6, dr=random.choice([-14, 12]), dy=-20)
        if t_end: boil(p, t + n * stag + 0.3, t_end, amp=1.3, fps=4)
        out.append(p)
    return out


def cam(st, t, d=0.3):
    js.append(f'tl.to("#w",{{x:{-st * W},duration:{d},ease:"power3.inOut"}},{t:.3f});')
    js.append(f'tl.fromTo("#w",{{skewX:0}},{{skewX:-7,duration:{d / 2},yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{t:.3f});')
    js.append(f'tl.to("#cam",{{scale:1,duration:{d},ease:"power2.inOut"}},{t:.3f});')


def drift(t0, t1, a=18):
    js.append(f'tl.fromTo("#d",{{x:{a},y:{a * .6}}},{{x:{-a},y:{-a * .6},duration:{t1 - t0:.3f},ease:"none",immediateRender:false}},{t0:.3f});')


def sfx(src, t, vol, dur):
    sfx.items.append((src, t, vol, dur))


sfx.items = []
caps = []


def cap(text, t0, t1):
    caps.append((text, t0, t1))


# ================================================================= dressing (always there)
piece('news1', 1, 520, 330, -2.5, z=1)
piece('news2', 2, 680, 760, 3.5, z=1)
piece('news1', 4, 560, 1180, 178, z=1)
piece('news2', 5, 300, 900, -4, z=1)

# ================================================================= S0  "Most football transfers cost nothing."
d0 = piece('disc_red', 0, 540, 770, 0, 0.94, z=2, show=False)
slap(d0, 0.0, d=0.18, frm=0.5, dr=20, dy=0)
ball = piece('ball', 0, 540, 765, -8, 0.9, z=3, show=False)
slap(ball, 0.05, d=0.22, frm=1.7, dr=-40)
js.append(f'tl.to("#{ball[0]}",{{rotation:14,duration:2.3,ease:"steps(11)"}},0.3);')
sfx('impact-bass-2.mp3', 0.0, 0.45, 2.5)
word('w_most', 0, 540, 255, 0.0, stag=0.02, t_end=2.6)
word('w_transfers', 0, 540, 410, 0.06, stag=0.02, t_end=2.6)
word('w_cost', 0, 330, 1110, 1.50, maxw=520, t_end=2.6)
word('w_nothing', 0, 540, 1275, 1.85, t_end=2.6)
tag = piece('tag', 0, 870, 575, 9, 0.8, z=6, show=False)
slap(tag, 1.95, dy=-60)
st = piece('stamp_free', 0, 850, 620, -13, 0.78, z=7, show=False)
slap(st, 2.2, d=0.12, frm=2.2, dr=6, dy=0)
sfx('pop.mp3', 1.95, 0.6, 0.7); sfx('impact-bass-1.mp3', 2.2, 0.4, 2.1)
js.append('tl.fromTo("#cam",{x:0},{x:9,duration:0.035,yoyo:true,repeat:5,ease:"none",immediateRender:false},2.32);')
drift(0, 2.62)
cap('Most football transfers', 0.3, 1.5); cap('cost nothing.', 1.5, 2.7)

# ================================================================= S1  "In 2025, only 18% of international moves had a fee."
cam(1, 2.60); sfx('whoosh.mp3', 2.55, 0.35, 0.57)
slap(piece('l_2025', 1, 540, 205, -1.5, z=6, show=False), 2.95, dy=-40)
FEE = {3, 8, 14, 17, 22, 29, 31, 40, 46}
tks = []
for n in range(50):
    r, c = divmod(n, 10)
    x, y = 99 + c * 98 + random.uniform(-5, 5), 725 + r * 104 + random.uniform(-5, 5)
    rot = random.uniform(-6, 6)
    p = piece(f'tk{n % 6}', 1, x, y, rot, 0.9, z=3, show=False)
    slap(p, 3.05 + n * 0.02, d=0.1, frm=1.5, dr=15, dy=-14)
    if n in FEE:
        tks.append(piece(f'tf{n % 3}', 1, x, y, rot + random.uniform(-5, 5), 0.96, z=4, show=False))
sfx('typing.mp3', 3.05, 0.35, 1.1)
n18 = piece('n18', 1, 540, 425, -3, 1.0, z=7, show=False)
slap(n18, 4.22, d=0.16, frm=1.9, dr=8, dy=0)
boil(n18, 4.5, 7.4, amp=0.7)
sfx('impact-bass-1.mp3', 4.2, 0.45, 2.1)
js.append('tl.fromTo("#cam",{x:0},{x:9,duration:0.035,yoyo:true,repeat:5,ease:"none",immediateRender:false},4.36);')
for k, p in enumerate(tks):
    slap(p, 4.45 + k * 0.07, d=0.1, frm=1.8, dr=-20, dy=0)
sfx('pop.mp3', 4.45, 0.5, 0.7)
js.append('tl.to("#cam",{scale:1.045,transformOrigin:"50% 52%",duration:1.6,ease:"power1.inOut"},5.1);')
word('w_hadafee', 1, 540, 1285, 6.45, t_end=7.4)
slap(piece('l_src', 1, 540, 640, 1, z=6, show=False), 6.9, dy=-20)
drift(2.9, 7.4)
cap('In 2025, only 18%', 2.76, 5.1); cap('of international moves', 5.1, 6.4); cap('had a fee.', 6.4, 7.5)

# ================================================================= S2  "...it goes to the selling club. Up to 5% is shared..."
cam(2, 7.38); sfx('whoosh-cinematic.mp3', 7.3, 0.4, 1.0)
slap(piece('l_buying', 2, 300, 330, -3, z=6, show=False), 7.7, dy=-40)
chq = piece('cheque', 2, 420, 560, -6, 0.9, z=5, show=False)
slap(chq, 7.85, dr=-14)
js.append(f'tl.to("#{chq[0]}",{{x:120,y:430,rotation:3,duration:0.75,ease:"steps(9)"}},8.5);')
sfx('whoosh.mp3', 8.5, 0.35, 0.57)
slap(piece('l_sellingclub', 2, 540, 1215, -2, z=6, show=False), 9.25, d=0.16, frm=1.7, dy=0)
sfx('impact-bass-1.mp3', 9.25, 0.35, 2.1)
dy = piece('disc_yel', 2, 540, 990, 0, 0.3, z=6, show=False)
js.append(f'tl.set("#{dy[0]}",{{opacity:1}},10.35);')
js.append(f'tl.to("#{dy[0]}",{{x:270,y:-430,scale:1,rotation:40,duration:0.5,ease:"steps(7)"}},10.35);')
sfx('pop.mp3', 10.35, 0.7, 0.7)
js.append('tl.to("#cam",{scale:1.13,transformOrigin:"78% 30%",duration:0.7,ease:"power2.inOut"},10.35);')
n5 = piece('n5', 2, 800, 560, 7, 0.9, z=7, show=False)
slap(n5, 10.9, d=0.14, frm=1.8, dy=0); boil(n5, 11.2, 13.7, amp=0.8)
slap(piece('l_training', 2, 740, 745, -3, 0.92, z=7, show=False), 12.0, dy=-30)
sfx('key-press.mp3', 12.0, 0.6, 0.43)
slap(piece('l_src2', 2, 540, 1345, 1, z=6, show=False), 12.6, dy=-20)
js.append('tl.to("#cam",{scale:1,duration:0.8,ease:"power2.inOut"},12.7);')
drift(7.68, 13.76)
cap('When there is one,', 7.59, 8.6); cap('it goes to the selling club.', 8.6, 10.1)
cap('Up to 5% is shared', 10.2, 11.7); cap('with the clubs that trained him.', 11.7, 13.9)

# ================================================================= S3  "The player gets wages. Not the fee."
cam(3, 13.74); sfx('whoosh.mp3', 13.7, 0.35, 0.57)
slap(piece('l_player', 3, 540, 300, -2, z=6, show=False), 13.95, dy=-40)
sh = piece('shirt', 3, 540, 640, -4, 1.0, z=4, show=False)
slap(sh, 14.02, d=0.2, frm=1.6); boil(sh, 14.3, 16.2, amp=1.0)
pay = piece('payslip', 3, 340, 1040, -6, 1.0, z=6, show=False)
slap(pay, 14.55, dy=-60); sfx('sparkle.mp3', 14.55, 0.3, 1.5)
c2 = piece('cheque', 3, 760, 1150, 7, 0.6, z=5, show=False)
slap(c2, 15.1, dy=-40)
sn = piece('n_not', 3, 730, 1165, -9, 0.82, z=7, show=False)
slap(sn, 15.4, d=0.12, frm=2.2, dr=6, dy=0); sfx('impact-bass-1.mp3', 15.4, 0.4, 2.1)
js.append('tl.fromTo("#cam",{x:0},{x:9,duration:0.035,yoyo:true,repeat:5,ease:"none",immediateRender:false},15.52);')
drift(14.04, 16.25)
cap('The player gets wages.', 13.96, 15.2); cap('Not the fee.', 15.2, 16.3)

# ================================================================= S4  "And agents? Clubs paid them $1.37 billion last year."
cam(4, 16.22); sfx('whoosh-cinematic.mp3', 16.15, 0.4, 1.0)
word('w_agents', 4, 540, 330, 16.5, t_end=20.8)
d4 = piece('disc_red', 4, 540, 760, 30, 0.66, z=2, show=False)
slap(d4, 17.25, d=0.16, frm=0.5, dr=20, dy=0)
co = piece('coins', 4, 540, 765, -3, 0.95, z=4, show=False)
slap(co, 17.35, d=0.2, frm=1.6); boil(co, 17.7, 20.8, amp=0.8)
sfx('pop.mp3', 17.3, 0.6, 0.7)
n137 = piece('n137', 4, 540, 1120, -3, 0.98, z=7, show=False)
slap(n137, 18.9, d=0.16, frm=1.9, dr=8, dy=0); boil(n137, 19.2, 20.8, amp=0.6)
sfx('impact-bass-2.mp3', 18.9, 0.45, 2.5)
js.append('tl.fromTo("#cam",{x:0},{x:9,duration:0.035,yoyo:true,repeat:5,ease:"none",immediateRender:false},19.04);')
slap(piece('l_paid', 4, 540, 1275, 1.5, z=7, show=False), 19.5, dy=-30)
slap(piece('l_src3', 4, 540, 1345, -1, z=6, show=False), 19.9, dy=-20)
js.append('tl.to("#cam",{scale:1.07,transformOrigin:"50% 55%",duration:2.6,ease:"none"},17.4);')
drift(16.52, 20.9)
cap('And agents?', 16.45, 17.4); cap('Clubs paid them $1.37 billion', 17.4, 19.9); cap('last year.', 19.9, 20.95)

# ================================================================= S5  sign-off
cam(5, 20.86); sfx('whoosh.mp3', 20.82, 0.35, 0.57)
word('w_offside', 5, 540, 560, 21.1, stag=0.04, t_end=23.2)
word('w_stories', 5, 540, 770, 21.4, stag=0.04, t_end=23.2)
slap(piece('l_more', 5, 540, 1010, -2, z=6, show=False), 21.85, d=0.16, frm=1.7, dy=0)
sfx('impact-bass-1.mp3', 21.1, 0.3, 2.1)
b2 = piece('ball', 5, 540, 1230, 0, 0.42, z=5, show=False)
js.append(f'tl.set("#{b2[0]}",{{opacity:1}},21.3);')
js.append(f'tl.fromTo("#{b2[0]}",{{x:-700,rotation:-300}},{{x:0,rotation:0,duration:1.0,ease:"steps(12)",immediateRender:false}},21.3);')
drift(21.15, TOTAL)
cap('More on the channel.', 21.1, TOTAL)

# ================================================================= write
cap_html, cap_js = [], []
import re as _re
for n, (text, t0, t1) in enumerate(caps):
    # word-by-word: each word lands in time across the first 80% of the caption, weighted by length (runbook §3p)
    ws = text.split(); L = [len(x) + 2 for x in ws]; tot = sum(L); acc = 0; spans = []
    span = min(t1 - t0, max(0.4, (t1 - t0) * 0.8))
    for k, wd_ in enumerate(ws):
        tk = t0 + span * acc / tot; acc += L[k]
        hot = ' hot' if _re.search(r'[0-9£$%]|^free|^again', wd_, _re.I) else ''
        spans.append(f'<b class="cw{hot}" id="c{n}w{k}">{wd_}</b>')
        if k: cap_js.append(f'tl.fromTo("#c{n}w{k}",{{opacity:0,scale:1.35}},{{opacity:1,scale:1,duration:0.08,ease:"steps(2)",immediateRender:false}},{tk:.3f});')
    cap_html.append(f'<div class="cap" id="c{n}"><span>{" ".join(spans)}</span></div>')
    cap_js.append(f'tl.set("#c{n}",{{opacity:1}},{t0:.3f});tl.set("#c{n}",{{opacity:0}},{t1:.3f});')
    cap_js.append(f'tl.set("#c{n} .cw:not(:first-child)",{{opacity:0}},0);')

comp = f'''<template>
  <style>
    @font-face{{font-family:'Courier Prime';font-weight:700;src:url(fonts/courier-700-normal.ttf) format('truetype')}}
    #root{{position:absolute;inset:0;overflow:hidden;background:#151312}}
    #root *{{box-sizing:border-box;margin:0}}
    #cam{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
    #d{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
    #w{{position:absolute;left:-40px;top:-40px;width:{6 * W + 80}px;height:2000px;background:url(assets/img/board.jpg) 0 0/3240px 2000px repeat-x;transform-origin:540px 960px}}
    #w .in{{position:absolute;left:40px;top:40px}}
    #root .p{{position:absolute;filter:drop-shadow(7px 10px 7px rgba(0,0,0,.55))}}
    #root .p img{{display:block}}
    #vg{{position:absolute;inset:0;background:radial-gradient(ellipse 80% 62% at 50% 45%,rgba(0,0,0,0) 52%,rgba(0,0,0,.6) 100%);pointer-events:none;z-index:20}}
    #root .cap{{position:absolute;left:0;width:1080px;top:1420px;text-align:center;opacity:0;z-index:30}}
    #root .cap span{{display:inline-block;max-width:980px;background:#F1ECE0;color:#1f1c1a;font-family:'Courier Prime',monospace;font-weight:700;font-size:64px;line-height:1.12;padding:18px 30px 12px;transform:rotate(-1.2deg);box-shadow:6px 9px 0 rgba(0,0,0,.45)}}
    #root .cap .cw{{display:inline-block;font-weight:700}}
    #root .cap .hot{{background:#F2C200;padding:0 8px;margin:0 -4px}}
  </style>
  <div id="root" data-composition-id="collage" data-width="1080" data-height="1920">
    <div id="cam"><div id="d"><div id="w"><div class="in">
{chr(10).join(html)}
    </div></div></div></div>
    <div id="vg"></div>
{chr(10).join(cap_html)}
  </div>
  <script>
    window.__timelines = window.__timelines || {{}};
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join("    " + j for j in js)}
    {chr(10).join("    " + j for j in cap_js)}
    tl.to({{}}, {{ duration: 0.01 }}, {TOTAL - 0.01});
    window.__timelines["collage"] = tl;
  </script>
</template>
'''
os.makedirs('compositions', exist_ok=True)
open('compositions/collage.html', 'w').write(comp)

aud = ['<audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="%s" data-track-index="10" data-volume="1"></audio>' % TOTAL]
lanes = {}
for n, (src, t, vol, dur) in enumerate(sorted(sfx.items, key=lambda s: s[1])):
    lane = next(k for k in range(20, 40) if lanes.get(k, -1) <= t)
    dur = min(dur, TOTAL - t)
    lanes[lane] = t + dur
    aud.append(f'<audio id="x{n}" class="clip" src="assets/sfx/{src}" data-start="{t:.3f}" data-duration="{dur:.3f}" data-track-index="{lane}" data-volume="{vol}"></audio>')

index = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #0A0A0A; }}
      #root {{ position: relative; width: 1080px; height: 1920px; background: #0A0A0A; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <div id="collage" data-composition-id="collage" data-composition-src="compositions/collage.html" data-start="0" data-duration="{TOTAL}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:1"></div>
      {chr(10).join("      " + a for a in aud)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
'''
open('index.html', 'w').write(index)
print('pieces', uid[0], 'tweens', len(js), 'sfx', len(sfx.items))
