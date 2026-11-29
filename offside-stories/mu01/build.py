"""Offside Stories MU01: Manchester United relegation-zone stats Reel. Facts: see FACTS.md.
Old header: Ep 003: Barcelona 6-1 PSG (La Remontada). Graphics only.
Cues derive from vo/script.json. Facts checked against ESPN match report and the match record:
1st leg 14 Feb 2017 PSG 4-0 (Di Maria 18', 55'; Draxler 40'; Cavani 72').
2nd leg 8 Mar 2017 Camp Nou: Suarez 3', Kurzawa og 40', Messi pen 50', Cavani 62', Neymar 88' and 90+1' pen, Sergi Roberto 90+5'. Agg 6-5."""
import json, re, html

S = json.load(open("vo/script.json"))
W, H = 1080, 1920
Y, R, WH, BK = "#FFE600", "#E10600", "#F5F5F0", "#0A0A0A"
MU, BRE = "#DA291C", "#E30613"; LFC = "#C8102E"
TOTAL = round(S[-1]["start"] + S[-1]["dur"] + 1.6, 2)

def weight(w):
    w = w.strip(".,!?…:")
    if re.match(r"^\d+–\d+$", w): return 12
    if re.match(r"^\d+(th|st)$", w): return 13
    if w.isdigit(): return 9
    return len(re.sub(r"[^\w]", "", w)) + 2

def word_times(i):
    p = S[i]; words = p["show"].split(); ws = [weight(w) for w in words]; tot = sum(ws); t = p["start"]; out = []
    for w, k in zip(words, ws):
        d = p["dur"] * k / tot; out.append((w, t, t + d)); t += d
    return out

def P(i): return S[i]["start"]
def E(i): return S[i]["start"] + S[i]["dur"]
def WD(i, needle, end=False):
    for w, a, b in word_times(i):
        if needle.lower() in w.lower(): return b if end else a
    raise KeyError((i, needle))

order = ["hook", "match", "twice", "stats", "quote", "close", "brand"]
starts = {"hook": 0.0, "match": P(1) - 0.15, "twice": P(4) - 0.15, "stats": P(6) - 0.2, "quote": P(10) - 0.2, "close": P(11) - 0.2, "brand": P(12) - 0.25}
B = {}
for k, n in enumerate(order):
    a = round(starts[n], 3); b = round(starts[order[k + 1]], 3) if k + 1 < len(order) else TOTAL
    B[n] = (a, round(b - a, 3))
def L(n, t): return round(t - B[n][0], 3)

BASE = f"""
    #root{{position:absolute;inset:0;overflow:hidden;background:{BK};color:{WH};font-family:Inter,sans-serif}}
    #root *{{box-sizing:border-box;margin:0}}
    #root .a{{position:absolute}}
    #root .lg{{font-family:'League Gothic',sans-serif;font-weight:400;line-height:.86;letter-spacing:.005em;text-transform:uppercase;white-space:nowrap}}
    #root .kick{{font-weight:800;font-size:36px;letter-spacing:.14em;text-transform:uppercase}}
    #root .y{{color:{Y}}} #root .r{{color:{R}}} #root .g{{color:rgba(245,245,240,.45)}}
    #root .grain{{position:absolute;inset:0;opacity:.06;background-image:radial-gradient(rgba(255,255,255,.9) 1px,transparent 1.4px);background-size:7px 7px}}
    #root .nc{{position:absolute;left:120px;display:flex;align-items:stretch;height:84px}}
    #root .nc b{{width:12px;background:{Y};display:block}}
    #root .nc span{{background:{WH};color:{BK};font-weight:900;font-size:40px;letter-spacing:.02em;padding:16px 22px 0;text-transform:uppercase;white-space:nowrap}}
    #root .nc i{{background:{BK};color:{WH};font-style:normal;font-weight:700;font-size:28px;letter-spacing:.12em;padding:26px 20px 0;text-transform:uppercase;border:3px solid {WH};border-left:0;white-space:nowrap}}
    #root .chip{{display:inline-block;font-family:'League Gothic';font-size:70px;line-height:1;padding:8px 18px 0;color:{WH}}}
    #root .agg{{font-weight:800;font-size:36px;letter-spacing:.12em;text-transform:uppercase}}
"""
def namecard(id_, name, club, top):
    return f'<div class="nc" id="{id_}" style="top:{top}px"><b></b><span>{html.escape(name)}</span><i>{html.escape(club)}</i></div>'
def nc_in(id_, t):
    return (f'tl.fromTo("#{id_} b", {{ scaleY: 0, transformOrigin: "50% 100%" }}, {{ scaleY: 1, duration: 0.18, ease: "expo.out" }}, {t:.3f});\n'
            f'    tl.fromTo("#{id_} span, #{id_} i", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.3, ease: "expo.out", stagger: 0.08 }}, {t + 0.08:.3f});')
def nc_out(id_, t): return f'tl.to("#{id_}", {{ opacity: 0, x: -30, duration: 0.15, ease: "power2.in" }}, {t:.3f});'
def cut_in(sel, t): return f'tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01 }}, {t:.3f});'
def cut_out(sel, t): return f'tl.set("{sel}", {{ opacity: 0 }}, {t:.3f});'
def blur_in(sel, t, d=0.2): return f'tl.fromTo("{sel}", {{ opacity: 0, filter: "blur(10px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: {d}, ease: "power4.out" }}, {t:.3f});'
def blur_out(sel, t): return f'tl.to("{sel}", {{ opacity: 0, filter: "blur(10px)", duration: 0.15, ease: "power2.in" }}, {t:.3f});'
def stamp(sel, t, rot=-4):
    return (f'tl.fromTo("{sel}", {{ opacity: 0, scale: 1.5, rotation: {rot} }}, {{ opacity: 1, scale: 1, rotation: {rot}, duration: 0.16, ease: "power4.out" }}, {t:.3f});\n'
            f'    tl.fromTo("{sel}", {{ x: 0 }}, {{ x: 7, duration: 0.033, yoyo: true, repeat: 3, ease: "none" }}, {t + 0.16:.3f});')
def textswap(el_id, states, dur):
    """states: [(local_t, text)] — text set by timeline time (seek-safe)"""
    js = json.dumps(states); v = el_id.replace("-", "_")
    return (f'const _s{v} = {js}, _e{v} = document.getElementById("{el_id}"), _o{v} = {{ v: 0 }};\n'
            f'    tl.fromTo(_o{v}, {{ v: 0 }}, {{ v: 1, duration: {dur}, ease: "none", onUpdate: () => {{ const t = _o{v}.v * {dur}; let c = _s{v}[0][1]; for (const x of _s{v}) if (t >= x[0]) c = x[1]; _e{v}.textContent = c; }} }}, 0);')

def scene(cid, css, body, js):
    return f"""<template>
  <style>{BASE}{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}">
    <div class="grain"></div>
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""


# ------------------------------------------------------------------ HOOK: 19th, relegation zone
n = "hook"
hook = scene(n, f"""
    #h-k{{left:120px;top:300px}}
    #h-chip{{left:120px;top:370px}}
    #h-pos{{left:112px;top:450px;font-size:470px;color:{R}}}
    #h-zone{{left:130px;top:880px;font-family:'League Gothic';font-size:96px;line-height:1;color:{WH};background:{R};padding:8px 22px 0;text-transform:uppercase}}
""", f"""
    <div id="h-k" class="a kick y">Premier League · after 12 games</div>
    <div id="h-chip" class="a"><span class="chip" style="background:{MU}">Manchester United</span></div>
    <div id="h-pos" class="a lg">19th</div>
    <div id="h-zone" class="a">Relegation zone</div>
""", f"""
    tl.fromTo("#h-pos", {{ scale: 1.18, transformOrigin: "0 60%" }}, {{ scale: 1, duration: 0.5, ease: "expo.out" }}, 0);
    {stamp("#h-zone", L(n, WD(0, "relegation")), -3)}
    tl.to("#h-k, #h-chip, #h-pos, #h-zone", {{ x: -1150, filter: "blur(18px)", duration: 0.26, ease: "power3.in" }}, {B[n][1] - 0.27});
""")

# ------------------------------------------------------------------ MATCH: 0-4 Brentford
n = "match"
goals = [("Wilson", "19'"), ("Wilson", "32'"), ("Ajer", "82'"), ("Schade", "90+1'")]
match = scene(n, f"""
    #m-k{{left:120px;top:300px}}
    #m-teams{{left:120px;top:360px;display:flex;gap:20px}}
    #m-sc{{left:116px;top:450px;font-size:400px}}
    #m-goals{{left:120px;top:830px;display:flex;flex-wrap:wrap;gap:12px 30px;width:860px}}
    #m-goals span{{font-weight:800;font-size:34px;letter-spacing:.06em;text-transform:uppercase;white-space:nowrap}}
    #m-1937{{left:560px;top:520px;font-family:'League Gothic';font-size:76px;line-height:1;color:{BK};background:{Y};padding:10px 20px 0;text-transform:uppercase;text-align:center}}
""", f"""
    <div id="m-k" class="a kick y">28 Nov 2026 · Old Trafford</div>
    <div id="m-teams" class="a"><span class="chip" style="background:{MU}">Man Utd</span><span class="chip" style="background:{WH};color:{BK}">Brentford</span></div>
    <div id="m-sc" class="a lg"><span id="m-s">0–0</span></div>
    <div id="m-goals" class="a">{"".join(f'<span id="m-g{k}">⚽ {a} {m}</span>' for k, (a, m) in enumerate(goals))}</div>
    <div id="m-1937" class="a">First win here<br>since 1937</div>
    {namecard("m-n", "Pochettino", "First home game", 900)}
""", f"""
    tl.fromTo("#m-k, #m-teams, #m-sc", {{ opacity: 0, x: 900, filter: "blur(18px)" }}, {{ opacity: 1, x: 0, filter: "blur(0px)", duration: 0.4, ease: "expo.out" }}, 0);
    {nc_in("m-n", L(n, WD(1, "Pochettino")))}
    {nc_out("m-n", L(n, P(2)) - 0.1)}
    {textswap("m-s", [[0, "0–0"], [L(n, WD(2, "won")), "0–4"]], B[n][1])}
    tl.fromTo("#m-sc", {{ scale: 1.3, transformOrigin: "0 60%", color: "{R}" }}, {{ scale: 1, color: "{WH}", duration: 0.4, ease: "power4.out", immediateRender: false }}, {L(n, WD(2, "won")):.3f});
    tl.fromTo("#m-goals span", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25, stagger: 0.18, ease: "expo.out" }}, {L(n, WD(3, "scored")):.3f});
    {stamp("#m-1937", L(n, WD(3, "1937")), 4)}
""")

# ------------------------------------------------------------------ TWICE: two 4-0s, 1963
n = "twice"
twice = scene(n, f"""
    #t-k{{left:120px;top:300px}}
    #root .rr{{position:absolute;left:120px;display:flex;align-items:center;gap:22px}}
    #root .rr .d{{width:170px;font-weight:800;font-size:28px;letter-spacing:.1em;color:rgba(245,245,240,.6)}}
    #root .rr .t{{font-family:'League Gothic';font-size:96px;line-height:1;text-transform:uppercase;white-space:nowrap}}
    #t-r1{{top:370px}} #t-r2{{top:500px}}
    #t-yr{{left:112px;top:640px;font-size:300px;color:{Y}}}
    #t-l{{left:120px;top:900px;width:860px;font-weight:800;font-size:32px;letter-spacing:.08em;line-height:1.3;text-transform:uppercase}}
""", f"""
    <div id="t-k" class="a kick y">Back to back</div>
    <div class="rr" id="t-r1"><span class="d">22 NOV</span><span class="t">Liverpool <span class="r">4–0</span> Man Utd</span></div>
    <div class="rr" id="t-r2"><span class="d">28 NOV</span><span class="t">Man Utd <span class="r">0–4</span> Brentford</span></div>
    <div id="t-yr" class="a lg">1963</div>
    <div id="t-l" class="a">Last time United lost back-to-back league games by four or more</div>
""", f"""
    {blur_in("#t-k", 0.05)}
    tl.fromTo("#t-r2", {{ opacity: 0, x: 60 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "expo.out" }}, 0.05);
    tl.fromTo("#t-r1", {{ opacity: 0, x: 60 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "expo.out" }}, {L(n, WD(4, "Liverpool")):.3f});
    {stamp("#t-yr", L(n, WD(5, "1963")), 0)}
    {blur_in("#t-l", L(n, P(5)) + 0.2)}
""")

# ------------------------------------------------------------------ STATS: four cards
n = "stats"
cards = [("19th", "8 points · 1 win in 12", 6, "19th", R), ("10", "League games without a win · longest run since 1990", 7, "Ten", WH),
         ("0", "Clean sheets in 12 league games · first time since 1930–31, when United finished bottom", 8, "No", Y), ("7", "Halves in a row conceding 2+ · a Premier League first", 9, "seven", R)]
stats = scene(n, f"""
    #s-k{{left:120px;top:300px}}
    #root .sc{{position:absolute;left:120px;top:360px;width:860px}}
    #root .sc .lg{{font-size:460px;display:block}}
    #root .sc span.l{{display:block;margin-top:10px;font-weight:800;font-size:38px;letter-spacing:.06em;line-height:1.25;text-transform:uppercase}}
    #s-bar{{left:120px;top:1060px;width:860px;height:8px;background:rgba(245,245,240,.15)}}
    #s-fill{{left:120px;top:1060px;width:860px;height:8px;background:{R};transform-origin:0 50%}}
""", f"""
    <div id="s-k" class="a kick y">The numbers</div>
    {"".join(f'<div class="sc" id="s-c{k}"><span class="lg" style="color:{col}">{big}</span><span class="l">{lab}</span></div>' for k, (big, lab, i, w, col) in enumerate(cards))}
    <div id="s-bar" class="a"></div><div id="s-fill" class="a"></div>
""", f"""
    {blur_in("#s-k", 0.05)}
    tl.set(".sc", {{ opacity: 0 }}, 0);
    {"".join((f'tl.set("#s-c{k-1}", {{ opacity: 0 }}, {L(n, P(i)) - 0.05:.3f});' if k else "") + f'tl.fromTo("#s-c{k}", {{ opacity: 0, scale: 1.15, transformOrigin: "0 30%" }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "power4.out" }}, {L(n, P(i)) + 0.02:.3f});' + chr(10) + "    " for k, (big, lab, i, w, col) in enumerate(cards))}
    tl.fromTo("#s-fill", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {B[n][1] - 0.3:.2f}, ease: "none" }}, 0.1);
""")

# ------------------------------------------------------------------ QUOTE
n = "quote"
quote = scene(n, f"""
    #q-m{{left:120px;top:350px;font-family:'League Gothic';font-size:300px;line-height:.7;color:{Y}}}
    #q-t{{left:120px;top:470px;width:860px;font-family:'League Gothic';font-size:120px;line-height:.95;text-transform:uppercase}}
    #q-a{{left:124px;top:920px;font-weight:800;font-size:30px;letter-spacing:.12em;color:rgba(245,245,240,.75);text-transform:uppercase}}
""", f"""
    <div id="q-m" class="a">“</div>
    <div id="q-t" class="a">You cannot win only with the <span class="y">badge</span> and with the <span class="y">history.</span></div>
    <div id="q-a" class="a">Mauricio Pochettino · 28 Nov 2026</div>
""", f"""
    tl.fromTo("#q-m", {{ opacity: 0, scale: 1.4 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "power4.out" }}, 0.05);
    {blur_in("#q-a", 0.2)}
    tl.fromTo("#q-t", {{ opacity: 0, color: "#2a2a2a" }}, {{ opacity: 1, color: "{WH}", duration: 0.5 }}, {L(n, WD(10, "you")):.3f});
""")

# ------------------------------------------------------------------ CLOSE
n = "close"
close = scene(n, f"""
    #c-a{{left:120px;top:360px;width:860px;font-family:'League Gothic';font-size:130px;line-height:.95;text-transform:uppercase}}
    #c-b{{left:120px;top:760px;width:860px;font-family:'League Gothic';font-size:130px;line-height:.95;text-transform:uppercase;color:{Y}}}
""", f"""
    <div id="c-a" class="a">Never relegated from the Premier League.</div>
    <div id="c-b" class="a">Can he keep it that way?</div>
""", f"""
    {blur_in("#c-a", 0.1)}
    {blur_in("#c-b", L(n, WD(11, "Can")))}
""")

# ------------------------------------------------------------------ BRAND (series sign-off)
brand = scene("brand", f"""
    #o-line{{left:0;top:590px;width:6px;height:250px;background:{Y}}}
    #o-word{{left:0;top:620px;width:1080px;text-align:center;font-size:250px}}
    #o-word span{{display:inline-block}}
    #o-st{{left:0;top:850px;width:1080px;text-align:center;font-weight:900;font-size:62px;letter-spacing:.42em;padding-left:.42em}}
    #o-tag{{left:0;top:990px;width:1080px;text-align:center;font-weight:800;font-size:44px;letter-spacing:.12em;color:{Y}}}
    #o-fol{{left:0;top:1070px;width:1080px;text-align:center;font-weight:700;font-size:32px;letter-spacing:.12em;color:rgba(245,245,240,.75)}}
""", """
    <div id="o-line" class="a"></div>
    <div id="o-word" class="a lg"><span>O</span><span>F</span><span>F</span><span>S</span><span>I</span><span>D</span><span id="o-e">E</span></div>
    <div id="o-st" class="a">STORIES</div>
    <div id="o-tag" class="a">BEYOND THE 90 MINUTES.</div>
    <div id="o-fol" class="a">FOLLOW FOR MORE FOOTBALL STORIES</div>
""", f"""
    const e = document.getElementById("o-e").getBoundingClientRect(), root = document.querySelector('[data-composition-id="brand"]').getBoundingClientRect();
    gsap.set("#o-line", {{ x: e.left - root.left - 8 }});
    tl.fromTo("#o-line", {{ scaleY: 0, transformOrigin: "50% 0" }}, {{ scaleY: 1, duration: 0.4, ease: "expo.out" }}, 0.0);
    tl.fromTo("#o-word span", {{ opacity: 0, filter: "blur(8px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.18, stagger: 0.05, ease: "power4.out" }}, 0.15);
    tl.fromTo("#o-e", {{ x: -30 }}, {{ x: 22, duration: 0.28, ease: "back.out(2.2)" }}, 0.62);
    tl.fromTo("#o-st", {{ opacity: 0, scaleX: 1.35 }}, {{ opacity: 1, scaleX: 1, duration: 0.5, ease: "expo.out" }}, 0.75);
    {blur_in("#o-tag", L("brand", P(13)) - 0.1)}
    tl.fromTo("#o-fol", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {L("brand", P(13)) + 0.15});
""")

# ------------------------------------------------------------------ CAPTIONS
HL = {"relegation", "4–0", "1937", "1963", "19th", "twelve", "ten", "1990", "1930", "bottom", "seven", "now", "badge", "history", "relegated", "offside", "stories", "90"}
groups = []
for i in range(len(S)):
    if S[i]["beat"] == "brand": continue
    cur = []; wt = word_times(i)
    for k, x in enumerate(wt):
        cur.append(x)
        if len(cur) == 3 or re.search(r"[.,!?…:]$", x[0]) or k == len(wt) - 1:
            groups.append(cur); cur = []
cap_html, cap_js = [], []
for gi, g in enumerate(groups):
    spans = "".join(f'<span id="c{gi}w{k}" class="cw{" hl" if w.lower().strip(".,!?:") in HL else ""}">{html.escape(w)}</span> ' for k, (w, a, b) in enumerate(g))
    cap_html.append(f'<div class="cg" id="c{gi}"><span class="bx">{spans.strip()}</span></div>')
    a, b = g[0][1], g[-1][2]
    nxt = groups[gi + 1][0][1] if gi + 1 < len(groups) else TOTAL
    end = min(b + 0.35, nxt)
    cap_js.append(f'tl.fromTo("#c{gi}", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.1, ease: "power3.out" }}, {a - 0.04:.3f});')
    for k, (w, ws_, we) in enumerate(g):
        cap_js.append(f'tl.fromTo("#c{gi}w{k}", {{ color: "rgba(245,245,240,.55)" }}, {{ color: "var(--on)", duration: 0.06 }}, {ws_:.3f});')
    cap_js.append(f'tl.to("#c{gi}", {{ opacity: 0, duration: 0.08 }}, {end - 0.08:.3f}); tl.set("#c{gi}", {{ visibility: "hidden" }}, {end:.3f});')
caps = f"""<template>
  <style>
    #root{{position:absolute;inset:0;pointer-events:none}}
    #root .cg{{position:absolute;left:120px;width:780px;top:1110px;text-align:center;font-family:Inter,sans-serif;font-weight:900;font-size:56px;line-height:1.3;letter-spacing:-.01em;opacity:0}}
    #root .cg .bx{{background:rgba(10,10,10,.86);padding:4px 18px 8px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
    #root .cw{{--on:{WH}}}
    #root .cw.hl{{--on:{Y}}}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}">
    {chr(10).join(cap_html)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join(cap_js)}
    window.__timelines["captions"] = tl;
  </script>
</template>
"""

# ------------------------------------------------------------------ ROOT
files = {"hook": hook, "match": match, "twice": twice, "stats": stats, "quote": quote, "close": close, "brand": brand, "captions": caps}
for k, v in files.items(): open(f"compositions/{k}.html", "w").write(v)
hosts = "\n".join(f'      <div id="{k}" data-composition-id="{k}" data-composition-src="compositions/{k}.html" data-start="{B[k][0]}" data-duration="{B[k][1]}" data-track-index="0" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:1"></div>' for k in order)
DUR = {"impact-bass-1": 2.1, "impact-bass-2": 2.5, "whoosh": 0.57, "whoosh-cinematic": 1.0, "riser": 4.0, "pop": 0.7, "key-press": 0.43, "click-soft": 0.36, "typing": 1.5, "sparkle": 1.5}
def at(t, peak=0.07): return round(t + 0.033 - peak, 3)
SFX = [("x-open", "impact-bass-2", 0.0, 0.3), ("x-zone", "impact-bass-1", at(WD(0, "relegation")), 0.35),
       ("x-cut1", "whoosh", at(B["match"][0], 0.16), 0.5), ("x-04", "impact-bass-2", at(WD(2, "won"), 0.03), 0.35),
       ("x-g", "pop", at(WD(3, "scored"), 0.12), 0.9), ("x-37", "impact-bass-1", at(WD(3, "1937")), 0.3),
       ("x-cut2", "whoosh", at(B["twice"][0], 0.16), 0.5), ("x-63", "impact-bass-1", at(WD(5, "1963")), 0.35),
       ("x-s1", "impact-bass-2", at(P(6), 0.03), 0.25), ("x-s2", "impact-bass-2", at(P(7), 0.03), 0.25), ("x-s3", "impact-bass-2", at(P(8), 0.03), 0.25), ("x-s4", "impact-bass-1", at(P(9)), 0.35),
       ("x-q", "whoosh-cinematic", at(B["quote"][0], 0.2), 0.4), ("x-logo", "impact-bass-1", at(B["brand"][0] + 0.62), 0.4)]
ends, lanes = [], []
for sid, f, a, v in sorted(SFX, key=lambda x: x[2]):
    e = a + DUR[f]
    for li, le in enumerate(ends):
        if le <= a: ends[li] = e; break
    else: ends.append(e); li = len(ends) - 1
    fade = ' data-fade-out="0.4"' if f == "riser" else ""
    lanes.append(f'      <audio id="{sid}" class="clip" src="assets/sfx/{f}.mp3" data-start="{max(0, a)}" data-duration="{DUR[f]}" data-track-index="{20+li}" data-volume="{v}"{fade}></audio>')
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
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:5"></div>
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
print({k: B[k] for k in order}); print("groups", len(groups))
