"""LF-01 Bosman: cold-open sample (16:9). Script v2 P01–P06. Facts: ../../portfolio/offside-stories/lf-01-bosman/FACTS.md"""
import json, re, html
S = json.load(open("vo/script.json"))
W, H = 1920, 1080
Y, R, WH, BK, PAPER, INK = "#FFE600", "#D7261E", "#F5F5F0", "#0A0A0A", "#ECE5D3", "#1B1A17"
TOTAL = round(S[-1]["start"] + S[-1]["dur"] + 4.0, 2)
def weight(w):
    w = w.strip(".,!?…:")
    if w.isdigit(): return 9
    return len(re.sub(r"[^\w]", "", w)) + 2
def word_times(i):
    p = S[i]; words = p["show"].split(); ws = [weight(w) for w in words]; tot = sum(ws); t = p["start"]; out = []
    for w, k in zip(words, ws):
        d = p["dur"] * k / tot; out.append((w, t, t + d)); t += d
    return out
def P(i): return S[i]["start"]
def WD(i, needle, end=False):
    for w, a, b in word_times(i):
        if needle.lower() in w.lower(): return b if end else a
    raise KeyError((i, needle))
order = ["free", "lock", "sued", "broke", "nothing", "title"]
first = {b: min(k for k, p in enumerate(S) if p["beat"] == b) for b in order}
starts = {b: (0.0 if b == "free" else P(first[b]) - 0.25) for b in order}
B = {}
for k, n in enumerate(order):
    a = round(starts[n], 3); b = round(starts[order[k + 1]], 3) if k + 1 < len(order) else TOTAL
    B[n] = (a, round(b - a, 3))
def L(n, t): return round(t - B[n][0], 3)

BASE = f"""
    #root{{position:absolute;inset:0;overflow:hidden;background:{BK};color:{WH};font-family:Inter,sans-serif}}
    #root *{{box-sizing:border-box;margin:0}}
    #root .a{{position:absolute}}
    #root .lg{{font-family:'League Gothic',sans-serif;font-weight:400;line-height:.88;text-transform:uppercase;white-space:nowrap}}
    #root .tw{{font-family:'IBM Plex Mono',monospace;font-weight:700}}
    #root .kick{{font-weight:800;font-size:30px;letter-spacing:.16em;text-transform:uppercase}}
    #root .stamp{{font-family:'League Gothic';text-transform:uppercase;color:{R};border:8px solid {R};padding:14px 30px 4px;line-height:1;white-space:nowrap;mix-blend-mode:multiply}}
    #root .paper{{position:absolute;inset:0;background:{PAPER};background-image:radial-gradient(ellipse 120% 90% at 50% 40%,rgba(255,255,255,.35),rgba(120,100,60,.25)),url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3'/%3E%3CfeColorMatrix values='0 0 0 0 .35 0 0 0 0 .3 0 0 0 0 .2 0 0 0 .18 0'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)'/%3E%3C/svg%3E")}}
    #root .vig{{position:absolute;inset:0;background:radial-gradient(ellipse 75% 70% at 50% 50%,rgba(0,0,0,0) 55%,rgba(0,0,0,.55) 100%);pointer-events:none}}
"""
def stamp(sel, t, rot=-6, s=1.6):
    return (f'tl.fromTo("{sel}", {{ opacity: 0, scale: {s}, rotation: {rot} }}, {{ opacity: 1, scale: 1, rotation: {rot}, duration: 0.14, ease: "power4.in" }}, {t:.3f});\n'
            f'    tl.fromTo("{sel}", {{ x: 0 }}, {{ x: 6, duration: 0.03, yoyo: true, repeat: 3, ease: "none" }}, {t + 0.14:.3f});')
def blur_in(sel, t, d=0.3): return f'tl.fromTo("{sel}", {{ opacity: 0, filter: "blur(12px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: {d}, ease: "power3.out" }}, {t:.3f});'
def pop(sel, t, d=0.35): return f'tl.fromTo("{sel}", {{ opacity: 0, y: 30, scale: .9 }}, {{ opacity: 1, y: 0, scale: 1, duration: {d}, ease: "back.out(1.8)" }}, {t:.3f});'
def textswap(el_id, states, dur):
    js = json.dumps(states); v = el_id.replace("-", "_")
    return (f'const _s{v} = {js}, _e{v} = document.getElementById("{el_id}"), _o{v} = {{ v: 0 }};\n'
            f'    tl.fromTo(_o{v}, {{ v: 0 }}, {{ v: 1, duration: {dur}, ease: "none", onUpdate: () => {{ const t = _o{v}.v * {dur}; let c = _s{v}[0][1]; for (const x of _s{v}) if (t >= x[0]) c = x[1]; _e{v}.textContent = c; }} }}, 0);')
def typed(el_id, text, t0, cps=28, dur=None):
    st = [[0, ""]] + [[round(t0 + k / cps, 3), text[:k]] for k in range(1, len(text) + 1)]
    return textswap(el_id, st, dur)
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
# silhouette footballer (generic, faceless)
FIG = f'''<svg viewBox="0 0 240 440" width="100%" height="100%"><g fill="currentColor">
<ellipse cx="120" cy="430" rx="95" ry="9" fill="rgba(0,0,0,.6)"/>
<circle cx="128" cy="40" r="27"/>
<path d="M100 76 Q128 66 156 78 L164 150 L150 214 Q124 222 98 212 L92 150 Z"/>
<path d="M102 84 L64 150 L54 196 L70 200 L84 158 L116 104 Z"/>
<path d="M154 86 L186 132 L204 176 L188 182 L168 142 L140 110 Z"/>
<path d="M100 206 L80 290 L52 352 L40 414 L64 418 L80 360 L112 292 L126 220 Z"/>
<path d="M150 206 L170 286 L196 330 L224 380 L204 392 L172 342 L140 290 L122 222 Z"/>
<circle cx="214" cy="404" r="20" fill="#F5F5F0"/><path d="M214 384 l7 10 -4 12 h-6 l-4 -12z" fill="#0A0A0A" opacity=".5"/>
</g></svg>'''
LOCK = '''<svg viewBox="0 0 200 240" width="100%" height="100%"><path class="sh" d="M50 110 V70 a50 50 0 0 1 100 0 V110" fill="none" stroke="currentColor" stroke-width="22" stroke-linecap="round"/>
<rect x="20" y="104" width="160" height="126" rx="18" fill="currentColor"/><circle cx="100" cy="156" r="16" fill="#0A0A0A"/><rect x="93" y="160" width="14" height="38" rx="5" fill="#0A0A0A"/></svg>'''

# ---------------- FREE (stadium night)
n = "free"
free = scene(n, f"""
    #f-sky{{inset:0;background:radial-gradient(ellipse 60% 55% at 22% -5%,rgba(245,245,240,.55),rgba(245,245,240,0) 60%),radial-gradient(ellipse 60% 55% at 80% -5%,rgba(245,245,240,.45),rgba(245,245,240,0) 60%),linear-gradient(180deg,#0d1424 0%,#05070c 62%,#0b2a17 62.2%,#06180d 100%)}}
    #f-lines{{left:-200px;right:-200px;top:672px;height:420px;background:repeating-linear-gradient(90deg,rgba(255,255,255,0) 0 180px,rgba(255,255,255,.05) 180px 360px);transform:perspective(600px) rotateX(55deg);transform-origin:50% 0}}
    #f-fig{{left:1150px;top:330px;width:330px;height:605px;color:#020305;filter:drop-shadow(0 0 24px rgba(245,245,240,.35)) drop-shadow(-6px 0 0 rgba(245,245,240,.18))}}
    #f-beam{{left:1000px;top:-100px;width:700px;height:1100px;background:conic-gradient(from 180deg at 50% 0%,rgba(245,245,240,0) 160deg,rgba(245,245,240,.16) 176deg,rgba(245,245,240,.22) 180deg,rgba(245,245,240,.16) 184deg,rgba(245,245,240,0) 200deg);filter:blur(6px)}}
    #f-k{{left:140px;top:250px}}
    #f-h{{left:132px;top:300px;font-size:150px;color:{WH}}}
    #f-st{{left:1050px;top:470px;font-size:130px}}
    #f-chips{{left:140px;top:560px;display:flex;flex-direction:column;gap:18px}}
    #f-chips span{{font-family:'League Gothic';font-size:76px;line-height:1;padding:10px 26px 2px;text-transform:uppercase;align-self:flex-start}}
""", f"""
    <div id="f-sky" class="a"></div><div id="f-lines" class="a" data-layout-ignore></div><div class="vig"></div>
    <div id="f-beam" class="a"></div><div id="f-fig" class="a" data-layout-ignore>{FIG}</div>
    <div id="f-k" class="a kick" style="color:{Y}">Every summer</div>
    <div id="f-h" class="a lg">Walks out<br>for nothing</div>
    <div id="f-st" class="a stamp" style="color:{Y};border-color:{Y};mix-blend-mode:normal">Free transfer</div>
    <div id="f-chips" class="a"><span id="c1" style="background:{WH};color:{BK}">No fee</span><span id="c2" style="background:{WH};color:{BK}">No permission</span><span id="c3" style="background:{Y};color:{BK}">+ Signing-on bonus</span></div>
""", f"""
    tl.fromTo("#f-fig", {{ x: -120 }}, {{ x: 120, duration: {B[n][1]}, ease: "none" }}, 0);
    tl.fromTo("#f-sky", {{ scale: 1.08 }}, {{ scale: 1, duration: {B[n][1]}, ease: "none" }}, 0);
    {blur_in("#f-k", 0.3)}
    {blur_in("#f-h", 0.6, 0.5)}
    {stamp("#f-st", WD(0, "nothing"), -8)}
    tl.to("#f-h", {{ opacity: 0, duration: 0.3 }}, {WD(1, "No") - 0.3:.3f});
    {pop("#c1", WD(1, "fee"))}
    {pop("#c2", WD(1, "permission"))}
    {pop("#c3", WD(2, "signing-on"))}
    tl.fromTo("#c1, #c2", {{ textDecoration: "none" }}, {{ textDecoration: "line-through", duration: 0.01 }}, {WD(2, "signing-on") + 0.4:.3f});
""")

# ---------------- LOCK (contract on paper)
n = "lock"
lock = scene(n, f"""
    #l-doc{{left:560px;top:90px;width:800px;height:900px;background:#F7F2E4;box-shadow:0 30px 80px rgba(0,0,0,.35);padding:70px 80px;color:{INK};transform:rotate(-1.5deg)}}
    #l-doc .h{{font-family:'League Gothic';font-size:64px;letter-spacing:.04em;text-transform:uppercase;border-bottom:4px solid {INK};padding-bottom:10px;margin-bottom:36px}}
    #l-doc .row{{display:flex;gap:20px;font-size:34px;line-height:1.9}}
    #l-doc .row b{{width:220px;flex:none;font-weight:700;color:#6b6456;font-family:Inter;font-size:28px;letter-spacing:.12em;text-transform:uppercase;padding-top:10px}}
    #l-exp{{left:1010px;top:560px;font-size:110px}}
    #l-note{{left:1330px;top:250px;width:420px;background:{Y};color:{BK};padding:26px 30px;font-size:32px;line-height:1.3;transform:rotate(4deg);box-shadow:0 14px 30px rgba(0,0,0,.25)}}
    #l-lock{{left:700px;top:640px;width:250px;height:300px;color:#26231d;filter:drop-shadow(0 20px 30px rgba(0,0,0,.45))}}
    #l-ref{{left:1080px;top:820px;font-size:100px}}
    #l-k{{left:120px;top:120px;color:{INK}}}
    #l-age{{left:120px;top:170px;font-size:120px;color:{INK}}}
""", f"""
    <div class="paper"></div><div class="vig"></div>
    <div id="l-k" class="a kick">1990 · Belgium</div>
    <div id="l-age" class="a lg">Age 25<br>Midfielder</div>
    <div id="l-doc" class="a tw">
      <div class="h">Player contract</div>
      <div class="row"><b>Club</b><span id="t1"></span></div>
      <div class="row"><b>Player</b><span id="t2"></span></div>
      <div class="row"><b>Position</b><span id="t3"></span></div>
      <div class="row"><b>Expires</b><span id="t4"></span></div>
    </div>
    <div id="l-exp" class="a stamp">Expired</div>
    <div id="l-note" class="a tw">Offer received:<br>USL Dunkerque (France)</div>
    <div id="l-lock" class="a">{LOCK}</div>
    <div id="l-ref" class="a stamp" style="font-size:90px">Transfer refused</div>
""", f"""
    {blur_in("#l-doc", 0.0, 0.4)}
    tl.fromTo("#l-doc", {{ scale: 1.06 }}, {{ scale: 1, duration: {B[n][1]}, ease: "none" }}, 0);
    {typed("t1", "RFC Liège", L(n, WD(3, "one")) - 0.2, 24, B[n][1])}
    {typed("t2", "BOSMAN, Jean-Marc", L(n, WD(3, "man")), 24, B[n][1])}
    {blur_in("#l-k, #l-age", L(n, WD(4, "1990")))}
    {typed("t3", "Midfielder", L(n, WD(4, "midfielder")), 24, B[n][1])}
    {typed("t4", "1990", L(n, WD(5, "contract")), 18, B[n][1])}
    {stamp("#l-exp", L(n, WD(5, "ended")), -10)}
    {pop("#l-note", L(n, WD(5, "Another")))}
    tl.fromTo("#l-lock", {{ opacity: 0, y: -260, scale: 1.2 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.28, ease: "power4.in" }}, {L(n, WD(6, "refused")) - 0.1:.3f});
    tl.fromTo("#l-doc, #l-note", {{ x: 0 }}, {{ x: 5, duration: 0.03, yoyo: true, repeat: 3 }}, {L(n, WD(6, "refused")) + 0.18:.3f});
    {stamp("#l-ref", L(n, WD(6, "go")), -4)}
""")

# ---------------- SUED (five years)
n = "sued"
sued = scene(n, f"""
    #s-yr{{left:0;width:{W}px;top:250px;text-align:center;font-size:400px;color:{INK}}}
    #s-k{{left:0;width:{W}px;top:180px;text-align:center;color:{R}}}
    #s-tl{{left:260px;top:760px;width:1400px;height:6px;background:{INK};transform-origin:0 50%}}
    #root .stp{{top:800px;font-size:44px;border-width:5px;padding:8px 18px 0}}
""", f"""
    <div class="paper"></div><div class="vig"></div>
    <div id="s-k" class="a kick">Bosman v. RFC Liège, URBSFA &amp; UEFA</div>
    <div id="s-yr" class="a lg"><span id="s-y">1990</span></div>
    <div id="s-tl" class="a"></div>
    <div id="s1" class="a stamp stp" style="left:220px">1990 · Liège</div>
    <div id="s2" class="a stamp stp" style="left:740px">1993 · Appeal court</div>
    <div id="s3" class="a stamp stp" style="left:1330px">1995 · Luxembourg</div>
""", f"""
    {blur_in("#s-k", 0.1)}
    {textswap("s-y", [[0, "1990"]] + [[round(L(n, WD(7, "fighting")) + k * 0.32, 3), str(1990 + k)] for k in range(1, 6)], B[n][1])}
    tl.fromTo("#s-tl", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 2.2, ease: "none" }}, {L(n, WD(7, "fighting")) - 0.2:.3f});
    {stamp("#s1", L(n, WD(7, "sued")), -3, 1.4)}
    {stamp("#s2", L(n, WD(7, "fighting")) + 0.9, 2, 1.4)}
    {stamp("#s3", L(n, WD(7, "years")), -2, 1.4)}
""")

# ---------------- BROKE (front page, lock breaks, three effects)
n = "broke"
broke = scene(n, f"""
    #b-np{{left:300px;top:70px;width:1320px;height:760px;background:#EFE9DA;color:{INK};padding:40px 60px;box-shadow:0 30px 80px rgba(0,0,0,.4);transform:rotate(1deg);font-family:'EB Garamond',serif}}
    #b-np .mh{{display:flex;justify-content:space-between;border-bottom:3px double {INK};padding-bottom:10px;font-size:28px;letter-spacing:.14em;text-transform:uppercase}}
    #b-np .hd{{font-family:'League Gothic';font-size:150px;line-height:.9;margin-top:30px;text-transform:uppercase}}
    #b-np .sub{{font-size:34px;margin-top:22px;font-style:italic;width:900px}}
    #b-np .cols{{margin-top:30px;height:220px;background:repeating-linear-gradient(180deg,rgba(27,26,23,.35) 0 4px,transparent 4px 18px);width:1200px}}
    #b-lock{{left:1470px;top:500px;width:220px;height:264px;color:{Y};filter:drop-shadow(0 12px 24px rgba(0,0,0,.4))}}
    #b-tiles{{left:150px;top:840px;width:1620px;display:flex;gap:30px}}
    #b-tiles div{{flex:1;background:{BK};color:{WH};padding:24px 30px 16px;display:flex;align-items:center;gap:22px;box-shadow:0 14px 30px rgba(0,0,0,.35)}}
    #b-tiles b{{font-family:'League Gothic';font-weight:400;font-size:80px;line-height:1;color:{Y}}}
    #b-tiles span{{font-family:'League Gothic';font-size:60px;line-height:1;text-transform:uppercase}}
""", f"""
    <div class="paper"></div><div class="vig"></div>
    <div id="b-np" class="a">
      <div class="mh"><span>Édition spéciale</span><span>Vendredi 15 décembre 1995</span><span>Luxembourg</span></div>
      <div class="hd">La Cour donne<br>raison à Bosman</div>
      <div class="sub">The European Court of Justice rules for Jean-Marc Bosman: football's transfer system breaks EU law.</div>
      <div class="cols"></div>
    </div>
    <div id="b-lock" class="a" data-layout-ignore>{LOCK}</div>
    <div id="b-tiles" class="a"><div id="bt1"><b>01</b><span>Players: free</span></div><div id="bt2"><b>02</b><span>Wages: exploded</span></div><div id="bt3"><b>03</b><span>Agents: in charge</span></div></div>
""", f"""
    tl.fromTo("#b-np", {{ opacity: 0, y: 900, rotation: 8 }}, {{ opacity: 1, y: 0, rotation: 1, duration: 0.55, ease: "power3.out" }}, 0.1);
    tl.fromTo("#b-np", {{ scale: 1 }}, {{ scale: 1.05, duration: {B[n][1]}, ease: "none" }}, 0.6);
    tl.fromTo("#b-lock", {{ opacity: 0, scale: .6 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)" }}, {L(n, WD(8, "won")):.3f});
    tl.fromTo("#b-lock .sh", {{ y: 0 }}, {{ y: -34, duration: 0.22, ease: "back.out(3)" }}, {L(n, WD(8, "broke")):.3f});
    {pop("#bt1", L(n, WD(9, "freedom")))}
    {pop("#bt2", L(n, WD(9, "exploded")))}
    {pop("#bt3", L(n, WD(10, "Agents")))}
""")

# ---------------- NOTHING
n = "nothing"
nothing = scene(n, f"""
    #n-spot{{inset:0;background:radial-gradient(ellipse 22% 60% at 50% 30%,rgba(245,245,240,.22),rgba(0,0,0,0) 70%),#030303}}
    #n-fig{{left:880px;top:330px;width:165px;height:302px;color:#000;filter:drop-shadow(0 0 30px rgba(245,245,240,.35))}}
    #n-q{{left:0;width:{W}px;top:760px;text-align:center;font-size:44px;color:rgba(245,245,240,.75);font-weight:300;letter-spacing:.02em}}
    #n-t{{left:0;width:{W}px;top:820px;text-align:center;font-size:120px;color:{WH}}}
""", f"""
    <div id="n-spot" class="a"></div>
    <div id="n-fig" class="a" data-layout-ignore>{FIG}</div>
    <div id="n-q" class="a">And the man who made it all possible?</div>
    <div id="n-t" class="a lg">It left him with nothing.</div>
""", f"""
    tl.fromTo("#n-spot, #n-fig", {{ scale: 1 }}, {{ scale: 1.12, transformOrigin: "50% 40%", duration: {B[n][1]}, ease: "none" }}, 0);
    {blur_in("#n-q", 0.2, 0.6)}
    tl.to("#n-q", {{ opacity: 0, duration: 0.4 }}, {L(n, P(12)) - 0.2:.3f});
    tl.fromTo("#n-t", {{ opacity: 0, scale: 1.15, filter: "blur(10px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 1.4, ease: "power2.out" }}, {L(n, P(12)):.3f});
""")

# ---------------- TITLE
n = "title"
title = scene(n, f"""
    #t-name{{left:0;width:{W}px;top:300px;text-align:center;font-size:220px;color:{WH}}}
    #t-k{{left:0;width:{W}px;top:250px;text-align:center;color:{Y}}}
    #t-card{{left:0;width:{W}px;top:250px;text-align:center;font-size:190px;line-height:.92;color:{WH}}}
    #t-card .br{{color:{R};display:inline-block}}
    #t-tag{{left:0;width:{W}px;top:880px;text-align:center;color:rgba(245,245,240,.7)}}
""", f"""
    <div id="t-k" class="a kick">This is the story of</div>
    <div id="t-name" class="a lg">Jean-Marc Bosman</div>
    <div id="t-card" class="a lg">The man who<br>accidentally <span class="br">broke</span><br>football</div>
    <div id="t-tag" class="a kick">Offside Stories · Beyond the 90 minutes</div>
""", f"""
    {blur_in("#t-k", 0.1)}
    tl.fromTo("#t-name", {{ opacity: 0, scale: 1.25 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "expo.out" }}, {L(n, WD(13, "Jean-Marc")):.3f});
    tl.fromTo("#t-name", {{ scale: 1 }}, {{ scale: 1.06, duration: 3, ease: "none", immediateRender: false }}, {L(n, WD(13, "Jean-Marc")) + 0.5:.3f});
    tl.to("#t-name, #t-k", {{ opacity: 0, duration: 0.25 }}, {L(n, P(14)) + 2.4:.3f});
    tl.fromTo("#t-card", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {L(n, P(14)) + 2.6:.3f});
    tl.fromTo("#t-card .br", {{ rotation: 0, y: 0 }}, {{ rotation: -4, y: 8, duration: 0.12, ease: "power4.in" }}, {L(n, WD(14, "broke")):.3f});
    {blur_in("#t-tag", L(n, WD(14, "people")))}
""")

files = dict(free=free, lock=lock, sued=sued, broke=broke, nothing=nothing, title=title)
for k, v in files.items(): open(f"compositions/{k}.html", "w").write(v)
hosts = "\n".join(f'      <div id="{k}" data-composition-id="{k}" data-composition-src="compositions/{k}.html" data-start="{B[k][0]}" data-duration="{B[k][1]}" data-track-index="0" data-width="{W}" data-height="{H}" style="z-index:1"></div>' for k in order)
GR = open('compositions/components/grain-overlay.html').read().split('-->', 1)[1].replace('opacity: 0.15;', 'opacity: 0.08;').replace('z-index: 100;', 'z-index: 8;')
DUR = {"impact-bass-1": 2.1, "impact-bass-2": 2.5, "whoosh": 0.57, "whoosh-cinematic": 1.0, "riser": 4.0, "pop": 0.7, "key-press": 0.43, "click-soft": 0.36, "typing": 1.5, "sparkle": 1.5}
SFX = [("x-ft", "impact-bass-2", WD(0, "nothing") + 0.1, 0.35), ("x-c1", "pop", WD(1, "fee"), 0.5), ("x-c2", "pop", WD(1, "permission"), 0.5), ("x-c3", "pop", WD(2, "signing-on"), 0.5),
       ("x-w1", "whoosh", B["lock"][0] - 0.2, 0.4), ("x-ty1", "typing", WD(3, "man"), 0.35), ("x-ty2", "typing", WD(5, "contract"), 0.3), ("x-exp", "impact-bass-1", WD(5, "ended") + 0.1, 0.35),
       ("x-lock", "impact-bass-2", WD(6, "refused") + 0.15, 0.45), ("x-s1", "key-press", WD(7, "sued") + 0.12, 0.8), ("x-s3", "impact-bass-1", WD(7, "years") + 0.12, 0.35),
       ("x-np", "whoosh-cinematic", B["broke"][0] - 0.1, 0.4), ("x-brk", "click-soft", WD(8, "broke"), 0.9), ("x-t1", "pop", WD(9, "freedom"), 0.45), ("x-t2", "pop", WD(9, "exploded"), 0.45), ("x-t3", "pop", WD(10, "Agents"), 0.45),
       ("x-rise", "riser", WD(14, "accidentally") - 2.2, 0.3), ("x-ttl", "impact-bass-2", WD(14, "broke"), 0.45)]
ends, lanes = [], []
for sid, f, a, v in sorted(SFX, key=lambda x: x[2]):
    e = a + DUR[f]
    for li, le in enumerate(ends):
        if le <= a: ends[li] = e; break
    else: ends.append(e); li = len(ends) - 1
    lanes.append(f'      <audio id="{sid}" class="clip" src="assets/sfx/{f}.mp3" data-start="{max(0, round(a, 3))}" data-duration="{DUR[f]}" data-track-index="{20+li}" data-volume="{v}"></audio>')
idx = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {BK}; }}
      #root {{ position: relative; width: {W}px; height: {H}px; background: {BK}; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
{hosts}
{GR}
      <audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="{TOTAL}" data-track-index="10" data-volume="1"></audio>
{chr(10).join(lanes)}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
open("index.html", "w").write(idx)
print({k: B[k] for k in order}, TOTAL)
