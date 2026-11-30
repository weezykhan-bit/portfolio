"""LF-01 Bosman cold open, COLLAGE style sample (16:9). Same VO/timings as lf01bos. Images: Wikimedia Commons (credited on screen)."""
import json, re, html
S = json.load(open("vo/script.json"))
W, H = 1920, 1080
Y, R, WH, BK, INK = "#FFE600", "#D7261E", "#F5F5F0", "#0A0A0A", "#1B1A17"
TOTAL = round(S[-1]["start"] + S[-1]["dur"] + 4.0, 2)
def weight(w):
    w = w.strip(".,!?…:"); return 9 if w.isdigit() else len(re.sub(r"[^\w]", "", w)) + 2
def word_times(i):
    p = S[i]; ws = p["show"].split(); k = [weight(w) for w in ws]; t = p["start"]; out = []
    for w, x in zip(ws, k): d = p["dur"] * x / sum(k); out.append((w, t, t + d)); t += d
    return out
def P(i): return S[i]["start"]
def WD(i, n):
    for w, a, b in word_times(i):
        if n.lower() in w.lower(): return a
    raise KeyError((i, n))
order = ["free", "lock", "sued", "broke", "nothing", "title"]
first = {b: min(k for k, p in enumerate(S) if p["beat"] == b) for b in order}
starts = {b: (0.0 if b == "free" else P(first[b]) - 0.25) for b in order}
B = {}
for k, n in enumerate(order):
    a = round(starts[n], 3); b = round(starts[order[k + 1]], 3) if k + 1 < len(order) else TOTAL; B[n] = (a, round(b - a, 3))
def L(n, t): return round(t - B[n][0], 3)
TORN = "polygon(0% 2%,6% 0%,14% 1.5%,23% 0%,31% 2%,40% .5%,52% 2%,61% 0%,72% 1.5%,83% 0%,92% 2%,100% .5%,99% 12%,100% 25%,98.5% 38%,100% 52%,99% 66%,100% 80%,98.5% 92%,100% 99%,91% 98%,80% 100%,69% 98.5%,57% 100%,45% 98%,33% 100%,21% 98.5%,10% 100%,0% 98%,1% 85%,0% 71%,1.5% 57%,0% 43%,1% 29%,0% 15%)"
BASE = f"""
    #root{{position:absolute;inset:0;overflow:hidden;background:#e9e3d4 url(assets/img/paper.jpg) center/cover;color:{INK};font-family:Inter,sans-serif}}
    #root *{{box-sizing:border-box;margin:0}}
    #root .a{{position:absolute}}
    #root .lg{{font-family:'League Gothic',sans-serif;line-height:.88;text-transform:uppercase;white-space:nowrap}}
    #root .card{{position:absolute;background:#fff;padding:14px;box-shadow:0 18px 40px rgba(0,0,0,.35),0 2px 4px rgba(0,0,0,.2)}}
    #root .card img{{display:block;width:100%;height:100%;object-fit:cover}}
    #root .bw img{{filter:grayscale(1) contrast(1.25) brightness(1.05)}}
    #root .torn{{clip-path:{TORN}}}
    #root .tape{{position:absolute;width:150px;height:44px;background:rgba(255,236,150,.72);box-shadow:0 1px 3px rgba(0,0,0,.15)}}
    #root .lbl{{position:absolute;background:#fbf8f0;padding:10px 20px 8px;font-family:'IBM Plex Mono',monospace;font-weight:700;font-size:32px;letter-spacing:.02em;box-shadow:0 6px 14px rgba(0,0,0,.25);white-space:nowrap}}
    #root .chip{{position:absolute;font-family:'League Gothic';font-size:78px;line-height:1;padding:10px 26px 2px;text-transform:uppercase;box-shadow:0 8px 18px rgba(0,0,0,.3);clip-path:{TORN};white-space:nowrap}}
    #root .stamp{{position:absolute;font-family:'League Gothic';text-transform:uppercase;color:{R};border:8px solid {R};padding:12px 28px 2px;line-height:1;white-space:nowrap;mix-blend-mode:multiply}}
    #root .cred{{position:absolute;font-family:'IBM Plex Mono',monospace;font-size:28px;color:rgba(27,26,23,.75);background:rgba(251,248,240,.85);padding:4px 12px}}
    #root .marker path{{fill:none;stroke:{R};stroke-width:9;stroke-linecap:round}}
"""
def stamp(sel, t, rot=-6, s=1.6):
    return (f'tl.fromTo("{sel}", {{ opacity: 0, scale: {s}, rotation: {rot} }}, {{ opacity: 1, scale: 1, rotation: {rot}, duration: 0.14, ease: "power4.in" }}, {t:.3f});\n'
            f'    tl.fromTo("{sel}", {{ x: 0 }}, {{ x: 6, duration: 0.03, yoyo: true, repeat: 3, ease: "none" }}, {t + 0.14:.3f});')
def slap(sel, t, rot=0, fr=-18, d=0.32):
    return f'tl.fromTo("{sel}", {{ opacity: 0, scale: 1.18, rotation: {fr} }}, {{ opacity: 1, scale: 1, rotation: {rot}, duration: {d}, ease: "back.out(1.6)" }}, {t:.3f});'
def fade(sel, t, d=0.3): return f'tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: {d} }}, {t:.3f});'
def draw(sel, t, d=0.5): return f'tl.fromTo("{sel}", {{ strokeDashoffset: 2000 }}, {{ strokeDashoffset: 0, duration: {d}, ease: "power2.out" }}, {t:.3f});'
def textswap(el_id, states, dur):
    js = json.dumps(states); v = el_id.replace("-", "_")
    return (f'const _s{v} = {js}, _e{v} = document.getElementById("{el_id}"), _o{v} = {{ v: 0 }};\n'
            f'    tl.fromTo(_o{v}, {{ v: 0 }}, {{ v: 1, duration: {dur}, ease: "none", onUpdate: () => {{ const t = _o{v}.v * {dur}; let c = _s{v}[0][1]; for (const x of _s{v}) if (t >= x[0]) c = x[1]; _e{v}.textContent = c; }} }}, 0);')
def scene(cid, css, body, js):
    return f"""<template>
  <style>{BASE}{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}">
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.to({{}}, {{ duration: {B[cid][1]} }}, 0);
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""
CIRCLE = '<svg class="marker" viewBox="0 0 400 520" width="100%" height="100%"><path pathLength="2000" stroke-dasharray="2000" d="M210 18 C 330 22, 392 150, 380 290 C 368 430, 280 505, 175 498 C 70 490, 12 380, 20 250 C 28 120, 110 25, 230 30"/></svg>'
LOCK = '<svg viewBox="0 0 200 240" width="100%" height="100%"><path class="sh" d="M50 110 V70 a50 50 0 0 1 100 0 V110" fill="none" stroke="#26231d" stroke-width="22" stroke-linecap="round"/><rect x="20" y="104" width="160" height="126" rx="18" fill="#26231d"/><circle cx="100" cy="156" r="16" fill="#e9e3d4"/><rect x="93" y="160" width="14" height="38" rx="5" fill="#e9e3d4"/></svg>'

# FREE
n = "free"
free = scene(n, f"""
    #f-ph{{left:820px;top:120px;width:960px;height:660px;transform:rotate(3deg)}}
    #f-k{{left:150px;top:150px;font-size:40px;transform:rotate(-2deg)}}
    #f-h{{left:140px;top:230px;font-size:150px;color:{INK}}}
    #f-st{{left:1000px;top:690px;font-size:110px}}
""", f"""
    <div id="f-ph" class="card bw torn"><img src="assets/img/ajax.jpg" alt=""></div>
    <div class="tape" style="left:1180px;top:100px;transform:rotate(-6deg)"></div>
    <div id="f-k" class="lbl">EVERY SUMMER…</div>
    <div id="f-h" class="a lg">Walks out<br>for nothing</div>
    <div id="c1" class="chip" style="left:150px;top:560px;background:#fff;transform:rotate(-3deg)">No fee</div>
    <div id="c2" class="chip" style="left:190px;top:680px;background:#fff;transform:rotate(2deg)">No permission</div>
    <div id="c3" class="chip" style="left:150px;top:800px;background:{Y};transform:rotate(-2deg)">+ Signing-on bonus</div>
    <div id="f-st" class="stamp">Free transfer</div>
    <div class="cred" style="right:40px;top:28px">Ajax, 1980s · Anefo / Nationaal Archief, CC0</div>
""", f"""
    {slap("#f-ph", 0.0, 3, 10, 0.4)}
    tl.fromTo("#f-ph", {{ scale: 1 }}, {{ scale: 1.05, duration: {B[n][1]}, ease: "none", immediateRender: false }}, 0.4);
    {slap("#f-k", 0.25, -2, -10)}
    {fade("#f-h", 0.6, 0.4)}
    {stamp("#f-st", WD(0, "nothing"), -7)}
    tl.to("#f-h", {{ opacity: 0, duration: 0.25 }}, {WD(1, "No") - 0.3:.3f});
    {slap("#c1", WD(1, "fee"), -3)}
    {slap("#c2", WD(1, "permission"), 2)}
    {slap("#c3", WD(2, "signing-on"), -2)}
    tl.fromTo("#c1, #c2", {{ textDecoration: "none" }}, {{ textDecoration: "line-through", duration: 0.01 }}, {WD(2, "signing-on") + 0.4:.3f});
""")

# LOCK
n = "lock"
lock = scene(n, f"""
    #l-card{{left:220px;top:130px;width:420px;height:560px;padding:12px;transform:rotate(-4deg)}}
    #l-card img{{object-fit:contain;background:#ff7a00}}
    #l-circ{{left:170px;top:90px;width:520px;height:650px}}
    #l-n1{{left:160px;top:760px;transform:rotate(-2deg)}}
    #l-n2{{left:220px;top:840px;transform:rotate(1.5deg)}}
    #l-doc{{left:900px;top:170px;width:760px;height:560px;background:#f7f2e4;padding:50px 60px;box-shadow:0 20px 40px rgba(0,0,0,.3);transform:rotate(2deg);font-family:'IBM Plex Mono',monospace;font-size:34px;line-height:1.9}}
    #l-doc .h{{font-family:'League Gothic';font-size:66px;line-height:1;border-bottom:4px solid {INK};margin-bottom:24px}}
    #l-exp{{left:1240px;top:520px;font-size:96px}}
    #l-note{{left:1450px;top:100px;width:380px;background:{Y};padding:22px 26px;font-family:'IBM Plex Mono',monospace;font-weight:700;font-size:30px;line-height:1.3;transform:rotate(5deg);box-shadow:0 12px 26px rgba(0,0,0,.25)}}
    #l-lock{{left:1030px;top:560px;width:200px;height:240px}}
    #l-ref{{left:960px;top:850px;font-size:84px}}
""", f"""
    <div id="l-card" class="card"><img src="assets/img/bosman.png" alt=""></div>
    <div class="tape" style="left:350px;top:100px;transform:rotate(8deg)"></div>
    <div id="l-circ" class="a">{CIRCLE}</div>
    <div id="l-n1" class="lbl">JEAN-MARC BOSMAN</div>
    <div id="l-n2" class="lbl" style="background:{Y}">1990 · AGE 25 · MIDFIELDER</div>
    <div id="l-doc" class="a"><div class="h">Player contract · RFC Liège</div><div>Player: BOSMAN, J.-M.</div><div>Expires: <span id="l-y"></span></div></div>
    <div id="l-exp" class="stamp">Expired</div>
    <div id="l-note" class="a">Offer received:<br>USL Dunkerque (France)</div>
    <div id="l-lock" class="a">{LOCK}</div>
    <div id="l-ref" class="stamp">Transfer refused</div>
    <div class="cred" style="right:40px;top:28px">Panini sticker, Standard Liège · Wikimedia Commons (public domain)</div>
""", f"""
    {slap("#l-card", 0.0, -4, -14, 0.4)}
    tl.fromTo("#l-card", {{ scale: 1 }}, {{ scale: 1.04, duration: {B[n][1]}, ease: "none", immediateRender: false }}, 0.4);
    {draw("#l-circ path", L(n, WD(3, "one")), 0.6)}
    {slap("#l-n1", L(n, WD(3, "man")), -2)}
    {slap("#l-n2", L(n, WD(4, "1990")), 1.5)}
    {slap("#l-doc", L(n, WD(5, "contract")) - 0.3, 2, 10)}
    {textswap("l-y", [[0, ""], [L(n, WD(5, "ended")) - 0.2, "1990"]], B[n][1])}
    {stamp("#l-exp", L(n, WD(5, "ended")), -10)}
    {slap("#l-note", L(n, WD(5, "Another")), 5, 18)}
    tl.fromTo("#l-lock", {{ opacity: 0, y: -300 }}, {{ opacity: 1, y: 0, duration: 0.26, ease: "power4.in" }}, {L(n, WD(6, "refused")) - 0.1:.3f});
    {stamp("#l-ref", L(n, WD(6, "go")), -3)}
""")

# SUED
n = "sued"
sued = scene(n, f"""
    #s-ph{{left:240px;top:110px;width:1000px;height:740px;transform:rotate(-2deg)}}
    #s-yr{{left:1170px;top:250px;font-size:300px;color:{R};background:#fbf8f0;padding:20px 34px 0;transform:rotate(3deg);box-shadow:0 14px 30px rgba(0,0,0,.3)}}
    #s-l{{left:1180px;top:640px;transform:rotate(-1deg)}}
""", f"""
    <div id="s-ph" class="card torn"><img src="assets/img/ecj.jpg" alt=""></div>
    <div class="tape" style="left:640px;top:85px;transform:rotate(-4deg)"></div>
    <div id="s-yr" class="a lg"><span id="s-y">1990</span></div>
    <div id="s-l" class="lbl">LIÈGE → LUXEMBOURG · 5 YEARS</div>
    <div class="cred" style="right:40px;top:28px">Court of Justice of the EU · Cédric Puisney, CC BY 2.0</div>
""", f"""
    {slap("#s-ph", 0.0, -2, -8, 0.35)}
    tl.fromTo("#s-ph", {{ scale: 1 }}, {{ scale: 1.05, duration: {B[n][1]}, ease: "none", immediateRender: false }}, 0.35);
    {slap("#s-yr", 0.25, 3, 14)}
    {textswap("s-y", [[0, "1990"]] + [[round(L(n, WD(7, "fighting")) + k * 0.32, 3), str(1990 + k)] for k in range(1, 6)], B[n][1])}
    {slap("#s-l", L(n, WD(7, "years")) - 0.3, -1)}
""")

# BROKE
n = "broke"
broke = scene(n, f"""
    #b-ph{{left:130px;top:90px;width:1100px;height:700px;transform:rotate(-1.5deg)}}
    #b-np{{left:1060px;top:160px;width:720px;background:#efe9da;padding:34px 40px;box-shadow:0 20px 40px rgba(0,0,0,.35);transform:rotate(3deg);font-family:'EB Garamond',serif;clip-path:{TORN}}}
    #b-np .mh{{font-size:28px;letter-spacing:.12em;text-transform:uppercase;border-bottom:3px double {INK};padding-bottom:8px}}
    #b-np .hd{{font-family:'League Gothic';font-size:110px;line-height:.9;margin-top:20px;text-transform:uppercase}}
    #b-np .sub{{font-size:32px;font-style:italic;margin-top:14px}}
    #root .pol{{position:absolute;width:360px;height:300px;background:#fff;padding:14px 14px 60px;box-shadow:0 16px 32px rgba(0,0,0,.35)}}
    #root .pol .im{{width:100%;height:100%;background:{BK};display:flex;align-items:center;justify-content:center;overflow:hidden}}
    #root .pol b{{position:absolute;left:0;right:0;bottom:10px;text-align:center;font-family:'League Gothic';font-weight:400;font-size:46px;text-transform:uppercase}}
""", f"""
    <div id="b-ph" class="card bw torn"><img src="assets/img/court.jpg" alt=""></div>
    <div id="b-np" class="a"><div class="mh">15 décembre 1995 · Luxembourg</div><div class="hd">La Cour donne<br>raison à Bosman</div><div class="sub">Court rules football's transfer system breaks EU law</div></div>
    <div id="p1" class="pol" style="left:260px;top:600px;transform:rotate(-5deg)"><div class="im"><img src="assets/img/ajax.jpg" style="width:100%;height:100%;object-fit:cover;filter:grayscale(1)" alt=""></div><b>Players: free</b></div>
    <div id="p2" class="pol" style="left:780px;top:590px;transform:rotate(3deg)"><div class="im"><svg viewBox="0 0 300 220" width="90%"><rect x="20" y="150" width="60" height="60" fill="{Y}"/><rect x="110" y="100" width="60" height="110" fill="{Y}"/><rect x="200" y="20" width="60" height="190" fill="{R}"/></svg></div><b>Wages: exploded</b></div>
    <div id="p3" class="pol" style="left:1300px;top:600px;transform:rotate(-2deg)"><div class="im"><span class="lg" style="font-size:220px;color:{Y}">%</span></div><b>Agents: in charge</b></div>
    <div class="cred" style="right:40px;top:28px">Grand courtroom, CJEU · Cédric Puisney, CC BY 2.0</div>
""", f"""
    {slap("#b-ph", 0.0, -1.5, -6, 0.35)}
    tl.fromTo("#b-ph", {{ scale: 1 }}, {{ scale: 1.04, duration: {B[n][1]}, ease: "none", immediateRender: false }}, 0.35);
    tl.fromTo("#b-np", {{ opacity: 0, y: -700, rotation: 12 }}, {{ opacity: 1, y: 0, rotation: 3, duration: 0.5, ease: "power3.out" }}, {L(n, WD(8, "broke")) - 0.2:.3f});
    {slap("#p1", L(n, WD(9, "freedom")), -5, -20)}
    {slap("#p2", L(n, WD(9, "exploded")), 3, 18)}
    {slap("#p3", L(n, WD(10, "Agents")), -2, -16)}
""")

# NOTHING
n = "nothing"
nothing = scene(n, f"""
    #root{{background:#0b0b0b}}
    #n-bg{{inset:0;background:url(assets/img/court.jpg) center/cover;filter:grayscale(1) brightness(.35) contrast(1.1)}}
    #n-card{{left:810px;top:180px;width:300px;height:400px;padding:10px;transform:rotate(-3deg)}}
    #n-card img{{object-fit:contain;filter:grayscale(1)}}
    #n-q{{left:0;width:{W}px;top:660px;text-align:center;font-size:44px;color:rgba(245,245,240,.8)}}
    #n-t{{left:560px;top:740px;font-size:120px;background:{R};color:{WH};padding:16px 40px 2px;clip-path:{TORN};transform:rotate(-1.5deg)}}
""", f"""
    <div id="n-bg" class="a"></div>
    <div id="n-card" class="card"><img src="assets/img/bosman.png" alt=""></div>
    <div id="n-q" class="a">And the man who made it all possible?</div>
    <div id="n-t" class="a lg">It left him with nothing.</div>
""", f"""
    tl.fromTo("#n-bg, #n-card", {{ scale: 1 }}, {{ scale: 1.1, duration: {B[n][1]}, ease: "none" }}, 0);
    {fade("#n-q", 0.2, 0.6)}
    tl.to("#n-q", {{ opacity: 0, duration: 0.4 }}, {L(n, P(12)) - 0.2:.3f});
    {slap("#n-t", L(n, P(12)), -1.5, -6, 0.5)}
""")

# TITLE
n = "title"
LET = lambda s, cls="": "".join(f'<span class="rl {cls}" style="transform:rotate({((i*37)%9)-4}deg);background:{["#fbf8f0", Y, "#fff", "#f2ead6"][i % 4] if cls != "br" else R};{"color:"+WH if cls=="br" else ""}">{c}</span>' if c != " " else '<span class="sp"></span>' for i, c in enumerate(s))
title = scene(n, f"""
    #t-k{{left:0;width:{W}px;top:240px;text-align:center}}
    #t-k span{{display:inline-block}}
    #t-name{{left:0;width:{W}px;top:330px;text-align:center;font-size:200px}}
    #t-card{{left:0;width:{W}px;top:180px;text-align:center}}
    #root .row{{display:flex;justify-content:center;gap:6px;margin-bottom:18px}}
    #root .rl{{display:inline-block;font-family:'League Gothic';font-size:150px;line-height:1;padding:8px 14px 0;box-shadow:0 6px 12px rgba(0,0,0,.25);text-transform:uppercase}}
    #root .sp{{display:inline-block;width:40px}}
    #t-tag{{left:0;width:{W}px;top:900px;text-align:center}}
""", f"""
    <div id="t-k" class="a"><span class="lbl" style="position:relative">THIS IS THE STORY OF</span></div>
    <div id="t-name" class="a lg">Jean-Marc Bosman</div>
    <div id="t-card" class="a"><div class="row">{LET("THE MAN WHO")}</div><div class="row">{LET("ACCIDENTALLY")}</div><div class="row">{LET("BROKE", "br")}<span class="sp"></span>{LET("FOOTBALL")}</div></div>
    <div id="t-tag" class="a"><span class="lbl" style="position:relative">OFFSIDE STORIES · BEYOND THE 90 MINUTES</span></div>
""", f"""
    {fade("#t-k", 0.1)}
    tl.fromTo("#t-name", {{ opacity: 0, scale: 1.2 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "expo.out" }}, {L(n, WD(13, "Jean-Marc")):.3f});
    tl.to("#t-name, #t-k", {{ opacity: 0, duration: 0.25 }}, {L(n, P(14)) + 2.4:.3f});
    tl.fromTo("#t-card .rl", {{ opacity: 0, y: -60, scale: 1.4 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.18, stagger: 0.045, ease: "back.out(2)" }}, {L(n, P(14)) + 2.6:.3f});
    {fade("#t-tag", L(n, WD(14, "people")))}
""")

# captions: short groups, small, bottom-centre
groups = []
for i in range(len(S)):
    cur = []; wt = word_times(i)
    for k, x in enumerate(wt):
        cur.append(x)
        if len(cur) == 4 or re.search(r"[.,!?…:]$", x[0]) or k == len(wt) - 1: groups.append(cur); cur = []
ch, cj = [], []
for gi, g in enumerate(groups):
    ch.append(f'<div class="cg" id="g{gi}">{html.escape(" ".join(w for w, a, b in g))}</div>')
    a = g[0][1]; nx = groups[gi + 1][0][1] if gi + 1 < len(groups) else TOTAL; e = min(g[-1][2] + 0.3, nx)
    cj.append(f'tl.set("#g{gi}", {{ opacity: 1 }}, {a - 0.03:.3f}); tl.set("#g{gi}", {{ opacity: 0 }}, {e:.3f});')
caps = f"""<template>
  <style>
    #root{{position:absolute;inset:0;pointer-events:none}}
    #root .cg{{position:absolute;left:0;right:0;bottom:70px;text-align:center;font-family:Inter,sans-serif;font-weight:800;font-size:44px;color:#fff;text-transform:uppercase;letter-spacing:.02em;-webkit-text-stroke:2px #000;paint-order:stroke;text-shadow:0 3px 8px rgba(0,0,0,.6);opacity:0}}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}">
    {chr(10).join(ch)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.to({{}}, {{ duration: {TOTAL} }}, 0);
    {chr(10).join(cj)}
    window.__timelines["captions"] = tl;
  </script>
</template>
"""
files = dict(free=free, lock=lock, sued=sued, broke=broke, nothing=nothing, title=title, captions=caps)
for k, v in files.items(): open(f"compositions/{k}.html", "w").write(v)
hosts = "\n".join(f'      <div id="{k}" data-composition-id="{k}" data-composition-src="compositions/{k}.html" data-start="{B[k][0]}" data-duration="{B[k][1]}" data-track-index="0" data-width="{W}" data-height="{H}" style="z-index:1"></div>' for k in order)
GR = open('compositions/components/grain-overlay.html').read().split('-->', 1)[1].replace('opacity: 0.15;', 'opacity: 0.07;').replace('z-index: 100;', 'z-index: 8;')
DUR = {"impact-bass-1": 2.1, "impact-bass-2": 2.5, "whoosh": 0.57, "whoosh-cinematic": 1.0, "riser": 4.0, "pop": 0.7, "key-press": 0.43, "click-soft": 0.36, "typing": 1.5, "sparkle": 1.5}
SFX = [("x1", "impact-bass-2", WD(0, "nothing") + .1, .35), ("x2", "pop", WD(1, "fee"), .5), ("x3", "pop", WD(1, "permission"), .5), ("x4", "pop", WD(2, "signing-on"), .5),
       ("x5", "whoosh", B["lock"][0] - .2, .4), ("x6", "pop", WD(3, "man"), .5), ("x7", "impact-bass-1", WD(5, "ended") + .1, .35), ("x8", "impact-bass-2", WD(6, "refused") + .15, .45),
       ("x9", "key-press", WD(7, "sued") + .1, .8), ("x10", "whoosh-cinematic", B["broke"][0] + WD(8, "broke") - B["broke"][0] - .3, .4), ("x11", "pop", WD(9, "freedom"), .45), ("x12", "pop", WD(9, "exploded"), .45), ("x13", "pop", WD(10, "Agents"), .45),
       ("x14", "riser", WD(14, "accidentally") - 2.2, .3), ("x15", "impact-bass-2", WD(14, "broke"), .45)]
ends, lanes = [], []
for sid, f, a, v in sorted(SFX, key=lambda x: x[2]):
    e = a + DUR[f]
    for li, le in enumerate(ends):
        if le <= a: ends[li] = e; break
    else: ends.append(e); li = len(ends) - 1
    lanes.append(f'      <audio id="{sid}" class="clip" src="assets/sfx/{f}.mp3" data-start="{max(0, round(a, 3))}" data-duration="{DUR[f]}" data-track-index="{20+li}" data-volume="{v}"></audio>')
open("index.html", "w").write(f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>* {{ margin: 0; padding: 0; box-sizing: border-box; }} html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #000; }} #root {{ position: relative; width: {W}px; height: {H}px; }}</style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
{hosts}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-width="{W}" data-height="{H}" style="z-index:5"></div>
{GR}
      <audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="{TOTAL}" data-track-index="10" data-volume="1"></audio>
{chr(10).join(lanes)}
    </div>
    <script>window.__timelines["main"] = gsap.timeline({{ paused: true }});</script>
  </body>
</html>
""")
print(B, TOTAL)
