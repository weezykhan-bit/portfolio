# ================================================================== emit compositions
SEED = [0]

def compose(sid, t0, dur):
    bgf, draw, cam = SH[sid](dur)
    n = int(round(dur * FPS_D))
    defs = ''.join(f'<g id="{sid}-bg{v}">{bgf(Pen(1000 + v * 7 + int(t0 * 10)))}</g>' for v in range(3))
    cels, js = [], []
    for k in range(n):
        t = k / FPS_D
        SEED[0] += 1
        pen = Pen(SEED[0] * 3 + 11)
        sc, cx, cy, ox, oy = cam(t)
        tf = f'translate({f(cx * (1 - sc) + ox)},{f(cy * (1 - sc) + oy)}) scale({sc:.4f})'
        cels.append(f'<g id="{sid}-c{k}" visibility="hidden"><g transform="{tf}"><use href="#{sid}-bg{k % 3}"/>{draw(t, pen)}</g></g>')
        js.append(f'tl.set("#{sid}-c{k}",{{visibility:"visible"}},{t:.4f});')
        if k < n - 1: js.append(f'tl.set("#{sid}-c{k}",{{visibility:"hidden"}},{(k + 1) / FPS_D:.4f});')
    html = f'''<template>
  <style>
    #{sid}{{position:absolute;inset:0;overflow:hidden;background:{PAPER}}}
    #{sid} svg{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
  </style>
  <div id="{sid}" data-composition-id="{sid}" data-width="1080" data-height="1920">
    <svg viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"><defs>{defs}</defs>
{chr(10).join(cels)}
    </svg>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join('    ' + j for j in js)}
    window.__timelines["{sid}"] = tl;
  </script>
</template>
'''
    open(f'compositions/{sid}.html', 'w').write(html)
    return len(html)

# ------------------------------------------------------------------ captions: claim word by word, the rest 2-4 words, timed by word share
def chunks_for(i, words_per):
    d = S[i]; ws = d['show'].split(); n = len(ws); out = []; k = 0
    for size in words_per:
        part = ws[k:k + size]; a = d['start'] + d['dur'] * (k / n); out.append((' '.join(part), a)); k += size
    return out

def caption_plan():
    q = lambda x: round(x * 12) / 12
    C = [('1880.', 0.0, 'year')]
    claim = [('A', 15 / 12), ('CHURCH', 16 / 12), ('STARTED', 18 / 12), ('MAN CITY?', 19 / 12)]
    splits = {2: [3, 2, 3], 3: [3, 1, 4], 4: [3, 3, 2, 3], 5: [3, 3, 2, 3], 6: [3, 3, 2], 7: [3, 2, 4], 8: [3, 4], 9: [2], 10: [3], 11: [3, 4]}
    for i in range(2, 12):
        for (s, a) in chunks_for(i, splits[i]): C.append((s.upper(), q(a), S[i]['beat']))
    return claim, C

files_sizes = {}

if __name__ == "__main__":
    import sys
    only = set(sys.argv[1:])
    for (sid, t0, dur, *_r) in SHOTS:
        if only and sid not in only:
            SEED[0] += int(round(dur * 12)); continue
        files_sizes[sid] = compose(sid, t0, dur)
        print(sid, files_sizes[sid] // 1024, 'KB', flush=True)
    claim, C = caption_plan()
    caps, cj = [], []
    # claim: one box, words land one by one, then held until the next caption
    nxt = [a for (_, a, _) in C if a > 2][0]
    caps.append(f'<div id="claim" class="clip cap" data-start="{claim[0][1]:.4f}" data-duration="{nxt - claim[0][1]:.4f}" data-track-index="0"><span>' + ' '.join(f'<b id="w{j}">{w}</b>' for j, (w, a) in enumerate(claim)) + '</span></div>')
    for j, (w, a) in enumerate(claim):
        cj.append(f'tl.fromTo("#w{j}",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:0.0833,ease:"none",immediateRender:false}},{a - claim[0][1] + claim[0][1]:.4f});')
    body = [(s, a) for (s, a, _) in C if a < claim[0][1] or a > 2]
    ends = [b for (_, b) in body[1:]] + [TOTAL]
    for j, ((s, a), e) in enumerate(zip(body, ends)):
        if j == 0: e = claim[0][1]
        caps.append(f'<div id="cap{j}" class="clip cap" data-start="{a:.4f}" data-duration="{e - a:.4f}" data-track-index="0"><span>{s}</span></div>')
        cj.append(f'tl.fromTo("#cap{j} span",{{scale:1.18}},{{scale:1,duration:0.1667,ease:"power2.out",immediateRender:false}},{a:.4f});')
    capsh = f'''<template>
  <style>
    #caps{{position:absolute;inset:0;pointer-events:none}}
    #caps .cap{{position:absolute;left:110px;top:1290px;width:800px;text-align:center}} #caps #claim{{top:1205px}}
    #caps .cap span{{display:inline-block;font-family:'Archivo Black';font-size:82px;line-height:1.04;color:{CAPY};-webkit-text-stroke:14px {INK};paint-order:stroke fill;letter-spacing:1px;max-width:780px}}
    #caps .cap b{{display:inline-block;font-weight:400}}
    #caps #label{{position:absolute;left:110px;top:320px;width:800px;text-align:center}}
    #caps #label span{{display:inline-block;font-family:'Archivo Black';font-size:30px;color:{PAPER};background:{INK};padding:8px 18px 6px;letter-spacing:1px}}
  </style>
  <div id="caps" data-composition-id="caps" data-width="1080" data-height="1920">
    {chr(10).join('    ' + c for c in caps)}
    <div id="label" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="1"><span>Illustration · not real footage</span></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join('    ' + j for j in cj)}
    window.__timelines["caps"] = tl;
  </script>
</template>
'''
    open('compositions/caps.html', 'w').write(capsh)
    paper = open('../cartoon-test/compositions/paper.html').read().replace('k <= 120', f'k <= {int(TOTAL * 12)}')
    open('compositions/paper.html', 'w').write(paper)
    hosts = ''.join(f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{t0:.6f}" data-duration="{d:.6f}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:1"></div>\n' for (sid, t0, d, *_r) in SHOTS)
    open('index.html', 'w').write(f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: {PAPER}; }}
      #root {{ position: relative; width: 1080px; height: 1920px; background: {PAPER}; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-fps="24" data-width="1080" data-height="1920">
{hosts}      <div id="paper" data-composition-id="paper" data-composition-src="compositions/paper.html" data-start="0" data-duration="{TOTAL}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:5"></div>
      <div id="caps" data-composition-id="caps" data-composition-src="compositions/caps.html" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:9"></div>
      <audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="{TOTAL}" data-track-index="10" data-volume="1"></audio>
      <audio id="sfx" class="clip" src="assets/audio/sfx.wav" data-start="0" data-duration="{TOTAL}" data-track-index="11" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
''')
    json.dump([dict(id=a, start=b, dur=c, framing=d, what=e, line=g) for (a, b, c, d, e, g) in SHOTS], open('shots.json', 'w'), indent=1)
    print('built', sum(d for (_, _, d, *_r) in SHOTS))
