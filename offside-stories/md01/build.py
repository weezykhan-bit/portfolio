"""Offside Stories MD01: Merseyside derby preview Reel. Facts: FACTS.md.
Old: MU01: Manchester United relegation-zone stats Reel. Facts: see FACTS.md.
Old header: Ep 003: Barcelona 6-1 PSG (La Remontada). Graphics only.
Cues derive from vo/script.json. Facts checked against ESPN match report and the match record:
1st leg 14 Feb 2017 PSG 4-0 (Di Maria 18', 55'; Draxler 40'; Cavani 72').
2nd leg 8 Mar 2017 Camp Nou: Suarez 3', Kurzawa og 40', Messi pen 50', Cavani 62', Neymar 88' and 90+1' pen, Sergi Roberto 90+5'. Agg 6-5."""
import json, re, html

S = json.load(open("vo/script.json"))
W, H = 1080, 1920
Y, R, WH, BK = "#FFE600", "#E10600", "#F5F5F0", "#0A0A0A"
EVE, LFC = "#1B45B4", "#C8102E"; GRN = "#2E7D32"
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

order = ["hook", "origin", "h2h", "today", "close", "brand"]
starts = {"hook": 0.0, "origin": P(1) - 0.15, "h2h": P(4) - 0.15, "today": P(6) - 0.15, "close": P(10) - 0.15, "brand": P(13) - 0.25}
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
def pop(sel, t, s=1.18, origin="50% 50%"): return f'tl.fromTo("{sel}", {{ scale: {s}, transformOrigin: "{origin}" }}, {{ scale: 1, duration: 0.22, ease: "power4.out", immediateRender: false }}, {t:.3f});'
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



# ------------------------------------------------------------------ HOOK
n = "hook"
hook = scene(n, f"""
    #h-b{{left:0;top:0;width:540px;height:{H}px;background:{EVE}}}
    #h-r{{left:540px;top:0;width:540px;height:{H}px;background:{LFC}}}
    #h-shade{{left:0;top:0;width:{W}px;height:{H}px;background:linear-gradient(180deg,rgba(10,10,10,.75),rgba(10,10,10,.2) 40%,rgba(10,10,10,.85))}}
    #h-k{{left:0;width:{W}px;top:330px;text-align:center}}
    #h-t1{{left:0;width:{W}px;top:400px;text-align:center;font-size:150px}}
    #h-t2{{left:0;width:{W}px;top:560px;text-align:center;font-size:150px}}
    #h-t3{{left:0;width:{W}px;top:720px;text-align:center;font-size:150px;color:{Y}}}
""", f"""
    <div id="h-b" class="a"></div><div id="h-r" class="a"></div><div id="h-shade" class="a"></div>
    <div id="h-k" class="a kick">Merseyside derby · today</div>
    <div id="h-t1" class="a lg">Liverpool FC</div>
    <div id="h-t2" class="a lg">only exists</div>
    <div id="h-t3" class="a lg">because of Everton</div>
""", f"""
    tl.fromTo("#h-b", {{ x: -540 }}, {{ x: 0, duration: 0.45, ease: "expo.out" }}, 0);
    tl.fromTo("#h-r", {{ x: 540 }}, {{ x: 0, duration: 0.45, ease: "expo.out" }}, 0);
    tl.fromTo("#h-k, #h-t1, #h-t2", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.35, stagger: 0.08, ease: "expo.out" }}, 0.15);
    {stamp("#h-t3", L(n, WD(0, "because")), -2)}
    tl.to("#h-b", {{ x: -540, duration: 0.3, ease: "power3.in" }}, {B[n][1] - 0.3:.3f});
    tl.to("#h-r", {{ x: 540, duration: 0.3, ease: "power3.in" }}, {B[n][1] - 0.3:.3f});
    tl.to("#h-k, #h-t1, #h-t2, #h-t3", {{ opacity: 0, duration: 0.25 }}, {B[n][1] - 0.28:.3f});
""")

# ------------------------------------------------------------------ ORIGIN: map
n = "origin"
origin = scene(n, f"""
    #o-yr{{left:120px;top:340px;font-size:170px;color:{Y}}}
    #o-park{{left:330px;top:560px;width:420px;height:300px;border-radius:50%;background:{GRN};opacity:.85}}
    #o-pl{{left:330px;top:690px;width:420px;text-align:center;font-weight:800;font-size:26px;letter-spacing:.16em;color:rgba(245,245,240,.85)}}
    #root .pin{{position:absolute;width:54px;height:54px;border-radius:50%;border:5px solid {WH};background:#333}}
    #root .pl{{position:absolute;font-family:'League Gothic';font-size:58px;line-height:1;text-transform:uppercase;white-space:nowrap}}
    #o-a{{left:180px;top:560px}} #o-al{{left:120px;top:490px}}
    #o-g{{left:830px;top:830px}} #o-gl{{left:700px;top:900px}}
    #o-blue{{left:184px;top:564px;width:46px;height:46px;border-radius:50%;background:{EVE};border:4px solid {WH}}}
    #o-red{{left:184px;top:564px;width:46px;height:46px;border-radius:50%;background:{LFC};border:4px solid {WH}}}
    #o-lfc{{left:120px;top:630px;font-weight:900;font-size:30px;letter-spacing:.1em;color:{WH};background:{LFC};padding:6px 14px}}
    #o-efc{{left:760px;top:760px;font-weight:900;font-size:30px;letter-spacing:.1em;color:{WH};background:{EVE};padding:6px 14px}}
    #o-arrow{{left:240px;top:600px;width:640px;height:5px;background:{Y};transform-origin:0 50%;transform:rotate(25deg)}}
""", f"""
    <div id="o-yr" class="a lg"><span id="o-y">1884</span></div>
    <div id="o-park" class="a"></div><div id="o-pl" class="a">STANLEY PARK</div>
    <div class="pin" id="o-a"></div><div class="pl" id="o-al">Anfield</div>
    <div class="pin" id="o-g"></div><div class="pl" id="o-gl">Goodison Park</div>
    <div id="o-arrow" class="a"></div>
    <div id="o-blue" class="a"></div><div id="o-red" class="a"></div>
    <div id="o-efc" class="a">EVERTON</div><div id="o-lfc" class="a">LIVERPOOL FC · 1892</div>
    {namecard("o-n", "John Houlding", "Anfield's landlord", 990)}
""", f"""
    {textswap("o-y", [[0, "1884"], [L(n, WD(2, "1892")), "1892"]], B[n][1])}
    tl.fromTo("#o-yr", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "expo.out" }}, 0.05);
    tl.fromTo("#o-park, #o-pl", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.6)" }}, 0.15);
    tl.fromTo("#o-a, #o-al", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out" }}, {L(n, WD(1, "Anfield")) - 0.2:.3f});
    tl.fromTo("#o-blue", {{ scale: 0 }}, {{ scale: 1, duration: 0.25, ease: "back.out(3)" }}, {L(n, WD(1, "Everton")):.3f});
    {pop("#o-yr", L(n, WD(2, "1892")), 1.2, "0 50%")}
    {nc_in("o-n", L(n, WD(2, "John")))}
    tl.fromTo("#o-g, #o-gl", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out" }}, {L(n, WD(2, "walked")) - 0.1:.3f});
    tl.fromTo("#o-arrow", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.6, ease: "power2.inOut" }}, {L(n, WD(2, "walked")):.3f});
    tl.fromTo("#o-blue", {{ x: 0, y: 0 }}, {{ x: 650, y: 270, duration: 0.9, ease: "power2.inOut", immediateRender: false }}, {L(n, WD(2, "walked")):.3f});
    tl.fromTo("#o-efc", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {L(n, WD(2, "Goodison")):.3f});
    {nc_out("o-n", L(n, P(3)) - 0.1)}
    tl.fromTo("#o-red", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, {L(n, WD(3, "new")):.3f});
    {stamp("#o-lfc", L(n, WD(3, "Liverpool")), -2)}
""")

# ------------------------------------------------------------------ H2H
n = "h2h"
rows = [("Liverpool wins", 102, LFC, "102"), ("Draws", 78, "#6b6b6b", "And"), ("Everton wins", 68, EVE, "68")]
h2h = scene(n, f"""
    #x-k{{left:120px;top:300px}}
    #x-n{{left:112px;top:350px;font-size:330px}}
    #x-l{{left:120px;top:640px;font-weight:800;font-size:32px;letter-spacing:.12em;text-transform:uppercase}}
    #root .hb{{position:absolute;left:120px;height:96px;display:flex;align-items:center}}
    #root .hb .bar{{position:absolute;left:0;top:0;height:100%;transform-origin:0 50%}}
    #root .hb span{{position:relative;padding-left:22px;font-family:'League Gothic';font-size:64px;text-transform:uppercase;white-space:nowrap}}
    #root .hb b{{position:absolute;right:18px;top:12px;font-family:'League Gothic';font-weight:400;font-size:72px}}
""", f"""
    <div id="x-k" class="a kick y">All-time head to head</div>
    <div id="x-n" class="a lg"><span id="x-c">0</span></div>
    <div id="x-l" class="a">Merseyside derbies played</div>
    {"".join(f'<div class="hb" id="x-r{k}" style="top:{720 + k*112}px;width:{int(840*v/102)}px"><div class="bar" style="width:100%;background:{c}"></div><span>{lab}</span><b id="x-v{k}">0</b></div>' for k, (lab, v, c, w) in enumerate(rows))}
""", f"""
    {blur_in("#x-k, #x-l", 0.05)}
    {textswap("x-c", [[0, "0"]] + [[round(0.1 + k * 0.05, 3), str(int(248 * (k + 1) / 16))] for k in range(16)], B[n][1])}
    tl.fromTo(".hb .bar", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.7, stagger: 0.25, ease: "expo.out" }}, {L(n, WD(5, "Liverpool")):.3f});
    tl.fromTo(".hb span, .hb b", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, stagger: 0.12 }}, {L(n, WD(5, "Liverpool")):.3f});
    {"".join(textswap(f"x-v{k}", [[0, "0"]] + [[round(L(n, WD(5, w)) + j * 0.05, 3), str(int(v * (j + 1) / 10))] for j in range(10)], B[n][1]) + chr(10) + "    " for k, (lab, v, c, w) in enumerate(rows))}
""")

# ------------------------------------------------------------------ TODAY
n = "today"
today = scene(n, f"""
    #t-k{{left:120px;top:300px}}
    #t-n{{left:116px;top:368px;font-size:130px;color:{Y}}}
    #root .tc{{position:absolute;top:500px;width:410px;height:400px;padding:24px}}
    #t-l{{left:120px;background:{LFC}}} #t-e{{left:550px;background:{EVE}}}
    #root .tc .nm{{font-family:'League Gothic';font-size:70px;line-height:1;text-transform:uppercase}}
    #root .tc .ps{{font-family:'League Gothic';font-size:170px;line-height:1;margin-top:6px}}
    #root .tc .pt{{font-weight:800;font-size:26px;letter-spacing:.1em;text-transform:uppercase}}
    #root .tc .lw{{margin-top:20px;font-weight:800;font-size:24px;letter-spacing:.06em;text-transform:uppercase;line-height:1.35;background:rgba(10,10,10,.35);padding:8px 10px}}
    #t-last{{left:120px;top:930px;display:flex;gap:14px;align-items:center}}
    #t-last .lab{{font-weight:800;font-size:26px;letter-spacing:.12em;text-transform:uppercase;margin-right:10px}}
    #t-last i{{font-style:normal;font-family:'League Gothic';font-size:54px;line-height:1;background:{LFC};padding:8px 16px 2px}}
    #t-100{{left:120px;top:1010px;font-family:'League Gothic';font-size:120px;line-height:1;color:{BK};background:{Y};padding:8px 20px 0}}
    #t-100s{{left:330px;top:1040px;font-weight:800;font-size:22px;letter-spacing:.1em;text-transform:uppercase;color:rgba(245,245,240,.8)}}
""", f"""
    <div id="t-k" class="a kick y">Today · 12:00 GMT · Hill Dickinson</div>
    <div id="t-n" class="a lg">Derby No. 249</div>
    <div class="tc" id="t-l"><div class="nm">Liverpool</div><div class="ps">4th</div><div class="pt">21 points</div><div class="lw">Last week: 4–0 v Man Utd</div></div>
    <div class="tc" id="t-e"><div class="nm">Everton</div><div class="ps">9th</div><div class="pt">16 points</div><div class="lw">Last week: 0–4 at Brentford</div></div>
    <div id="t-last" class="a"><span class="lab">Last 3 derbies</span><i>LIV</i><i>LIV</i><i>LIV</i></div>
    <div id="t-100" class="a">100'</div><div id="t-100s" class="a">Van Dijk's winner here, April 2026</div>
""", f"""
    {blur_in("#t-k", 0.05)}
    {stamp("#t-n", L(n, WD(6, "249")), 0)}
    tl.fromTo("#t-l", {{ opacity: 0, x: -80 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "expo.out" }}, {L(n, WD(7, "Liverpool")):.3f});
    tl.fromTo("#t-l .lw", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {L(n, WD(7, "beat")):.3f});
    tl.fromTo("#t-e", {{ opacity: 0, x: 80 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "expo.out" }}, {L(n, WD(8, "Everton")):.3f});
    tl.fromTo("#t-e .lw", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {L(n, WD(8, "lost")):.3f});
    tl.fromTo("#t-last .lab", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {L(n, P(9)):.3f});
    tl.fromTo("#t-last i", {{ opacity: 0, scale: 1.5 }}, {{ opacity: 1, scale: 1, duration: 0.2, stagger: 0.15, ease: "power4.out" }}, {L(n, WD(9, "three")):.3f});
    {stamp("#t-100", L(n, WD(9, "100th")), -3)}
    {blur_in("#t-100s", L(n, WD(9, "100th")) + 0.3)}
""")

# ------------------------------------------------------------------ CLOSE
n = "close"
close = scene(n, f"""
    #c-f1{{left:120px;top:560px;font-family:'League Gothic';font-size:120px;line-height:1;text-transform:uppercase;white-space:nowrap}}
    #c-f2{{left:120px;top:690px;font-family:'League Gothic';font-size:120px;line-height:1;text-transform:uppercase;color:{Y};white-space:nowrap}}
    #c-b{{left:0;top:0;width:540px;height:{H}px;background:{EVE}}}
    #c-r{{left:540px;top:0;width:540px;height:{H}px;background:{LFC}}}
    #c-q{{left:0;width:{W}px;top:560px;text-align:center;font-size:230px}}
    #c-s{{left:0;width:{W}px;top:780px;text-align:center;font-weight:900;font-size:34px;letter-spacing:.16em;text-transform:uppercase}}
""", f"""
    {namecard("c-n1", "Iraola", "Liverpool · first derby", 330)}
    {namecard("c-n2", "Moyes", "Everton · home crowd", 430)}
    <div id="c-f1" class="a">Form says Liverpool.</div>
    <div id="c-f2" class="a">Derbies don't read the form.</div>
    <div id="c-b" class="a"></div><div id="c-r" class="a"></div>
    <div id="c-q" class="a lg">Blue or red?</div>
    <div id="c-s" class="a">Comment who wins 👇</div>
""", f"""
    {nc_in("c-n1", L(n, WD(10, "Iraola")))}
    {nc_in("c-n2", L(n, WD(10, "Moyes")))}
    {blur_in("#c-f1", L(n, WD(11, "Form")))}
    {blur_in("#c-f2", L(n, WD(11, "Derbies")))}
    tl.to("#c-f1, #c-f2, #c-n1, #c-n2", {{ opacity: 0, duration: 0.15 }}, {L(n, P(12)) - 0.15:.3f});
    tl.fromTo("#c-b", {{ x: -540 }}, {{ x: 0, duration: 0.4, ease: "expo.out" }}, {L(n, P(12)) - 0.1:.3f});
    tl.fromTo("#c-r", {{ x: 540 }}, {{ x: 0, duration: 0.4, ease: "expo.out" }}, {L(n, P(12)) - 0.1:.3f});
    {stamp("#c-q", L(n, P(12)) + 0.2, 0)}
    {blur_in("#c-s", L(n, WD(12, "Tell")))}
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
    {blur_in("#o-tag", L("brand", P(14)) - 0.1)}
    tl.fromTo("#o-fol", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {L("brand", P(14)) + 0.15});
""")

# ------------------------------------------------------------------ CAPTIONS
HL = {"exists", "everton.", "1884,", "1892,", "liverpool.", "248", "102.", "68.", "78", "249.", "fourth,", "ninth,", "three", "100th", "first", "form.", "blue", "red?", "offside", "stories", "90"}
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
files = {"hook": hook, "origin": origin, "h2h": h2h, "today": today, "close": close, "brand": brand, "captions": caps}
for k, v in files.items(): open(f"compositions/{k}.html", "w").write(v)
hosts = "\n".join(f'      <div id="{k}" data-composition-id="{k}" data-composition-src="compositions/{k}.html" data-start="{B[k][0]}" data-duration="{B[k][1]}" data-track-index="0" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:1"></div>' for k in order)
DUR = {"impact-bass-1": 2.1, "impact-bass-2": 2.5, "whoosh": 0.57, "whoosh-cinematic": 1.0, "riser": 4.0, "pop": 0.7, "key-press": 0.43, "click-soft": 0.36, "typing": 1.5, "sparkle": 1.5}
def at(t, peak=0.07): return round(t + 0.033 - peak, 3)
SFX = [("x-open", "impact-bass-2", 0.0, 0.3), ("x-hook", "impact-bass-1", at(WD(0, "because")), 0.35),
       ("x-c1", "whoosh", at(B["origin"][0], 0.16), 0.45), ("x-92", "impact-bass-2", at(WD(2, "1892"), 0.03), 0.3), ("x-walk", "whoosh-cinematic", at(WD(2, "walked"), 0.2), 0.35),
       ("x-lfc", "impact-bass-1", at(WD(3, "Liverpool")), 0.35), ("x-c2", "whoosh", at(B["h2h"][0], 0.16), 0.45), ("x-bars", "riser", round(WD(5, "Liverpool") - 1.0, 3), 0.25),
       ("x-c3", "whoosh", at(B["today"][0], 0.16), 0.45), ("x-249", "impact-bass-2", at(WD(6, "249"), 0.03), 0.3), ("x-100", "impact-bass-1", at(WD(9, "100th")), 0.35),
       ("x-c4", "whoosh-cinematic", at(P(12) - 0.1, 0.2), 0.45), ("x-q", "impact-bass-1", at(P(12) + 0.2), 0.4), ("x-logo", "impact-bass-1", at(B["brand"][0] + 0.62), 0.4)]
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
