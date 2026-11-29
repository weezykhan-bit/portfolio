"""Offside Stories Ep005: Greece 2004 Short. Facts: FACTS.md.
Old: MU01: Manchester United relegation-zone stats Reel. Facts: see FACTS.md.
Old header: Ep 003: Barcelona 6-1 PSG (La Remontada). Graphics only.
Cues derive from vo/script.json. Facts checked against ESPN match report and the match record:
1st leg 14 Feb 2017 PSG 4-0 (Di Maria 18', 55'; Draxler 40'; Cavani 72').
2nd leg 8 Mar 2017 Camp Nou: Suarez 3', Kurzawa og 40', Messi pen 50', Cavani 62', Neymar 88' and 90+1' pen, Sergi Roberto 90+5'. Agg 6-5."""
import json, re, html
GRAIN = '\n\n<div\n  id="grain-overlay"\n  style="\n    position: absolute;\n    top: 0;\n    left: 0;\n    width: 100%;\n    height: 100%;\n    pointer-events: none;\n    z-index: 8;\n  "\n>\n  <div class="grain-texture"></div>\n</div>\n\n<style>\n  @keyframes hf-grain-noise {\n    0%,\n    100% {\n      transform: translate(0, 0);\n    }\n    10% {\n      transform: translate(-5%, -5%);\n    }\n    20% {\n      transform: translate(-10%, 5%);\n    }\n    30% {\n      transform: translate(5%, -10%);\n    }\n    40% {\n      transform: translate(-5%, 15%);\n    }\n    50% {\n      transform: translate(-10%, 5%);\n    }\n    60% {\n      transform: translate(15%, 0);\n    }\n    70% {\n      transform: translate(0, 10%);\n    }\n    80% {\n      transform: translate(-15%, 0);\n    }\n    90% {\n      transform: translate(10%, 5%);\n    }\n  }\n\n  #grain-overlay .grain-texture {\n    position: absolute;\n    top: -50%;\n    left: -50%;\n    width: 200%;\n    height: 200%;\n    background: url("data:image/svg+xml,%3Csvg viewBox=\'0 0 256 256\' xmlns=\'http://www.w3.org/2000/svg\'%3E%3Cfilter id=\'noise\'%3E%3CfeTurbulence type=\'fractalNoise\' baseFrequency=\'0.65\' numOctaves=\'3\' stitchTiles=\'stitch\'/%3E%3C/filter%3E%3Crect width=\'100%25\' height=\'100%25\' filter=\'url(%23noise)\'/%3E%3C/svg%3E");\n    opacity: 0.07;\n    animation: hf-grain-noise 0.5s steps(1) infinite;\n  }\n</style>\n'
NW_CSS_RAW = '\n  .hf-number-wheel {\n    display: inline-flex;\n    align-items: baseline;\n    gap: var(--hf-wheel-gap, 0.02em);\n    color: var(--hf-wheel-color, inherit);\n    font-variant-numeric: tabular-nums;\n  }\n  .hf-number-wheel-digit {\n    display: inline-block;\n    height: 1em;\n    overflow: hidden;\n  }\n  .hf-number-wheel-strip {\n    display: grid;\n    transform: translateY(0em);\n    will-change: transform;\n  }\n  .hf-number-wheel-strip span {\n    height: 1em;\n    line-height: 1em;\n  }\n'
NW_CSS = NW_CSS_RAW.replace('transform: translateY(0em);','')
NW_JS = '\n  (function () {\n    const vars =\n      window.__hyperframes && window.__hyperframes.getVariables\n        ? window.__hyperframes.getVariables()\n        : {};\n\n    // Unrecognised overrides return to their declared defaults.\n    const spins = { single: 0, double: 1, triple: 2 };\n    const gaps = { tight: "0em", standard: "0.02em", wide: "0.14em" };\n    const tones = {\n      inherit: "inherit",\n      ink: "#18181b",\n      paper: "#fafafa",\n      accent: "var(--brand, #34d399)",\n    };\n    const pick = (table, value, fallback) =>\n      Object.prototype.hasOwnProperty.call(table, value) ? table[value] : table[fallback];\n\n    const cycles = pick(spins, vars.spin, "single");\n    const gap = pick(gaps, vars.spacing, "standard");\n    const tone = pick(tones, vars.tone, "inherit");\n\n    document.querySelectorAll(".hf-number-wheel").forEach((el) => {\n      if (el.dataset.hfNumberWheelReady === "1") return;\n      el.style.setProperty("--hf-wheel-gap", gap);\n      el.style.setProperty("--hf-wheel-color", tone);\n      const value = el.dataset.value || "0";\n      el.textContent = "";\n      for (const char of value) {\n        if (!/\\d/.test(char)) {\n          el.append(document.createTextNode(char));\n          continue;\n        }\n        const stops = cycles * 10 + Number(char);\n        const frame = document.createElement("span");\n        frame.className = "hf-number-wheel-digit";\n        const strip = document.createElement("span");\n        strip.className = "hf-number-wheel-strip";\n        strip.style.setProperty("--hf-number-target-y", `${-stops}em`);\n        for (let i = 0; i <= stops; i++) {\n          const step = document.createElement("span");\n          step.textContent = String(i % 10);\n          strip.appendChild(step);\n        }\n        frame.appendChild(strip);\n        el.appendChild(frame);\n      }\n      el.dataset.hfNumberWheelReady = "1";\n    });\n  })();\n'

S = json.load(open("vo/script.json"))
W, H = 1080, 1920
Y, R, WH, BK = "#FFE600", "#E10600", "#F5F5F0", "#0A0A0A"
GRE, POR = "#0D5EAF", "#C8102E"; FRA = "#1F3A93"; CZE = "#D7141A"
TOTAL = round(S[-1]["start"] + S[-1]["dur"] + 1.7, 2)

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

order = ["hook", "odds", "path", "final", "payoff", "close"]
starts = {"hook": 0.0, "odds": P(1) - 0.12, "path": P(2) - 0.12, "final": P(5) - 0.12, "payoff": P(6) - 0.12, "close": P(7) - 0.12}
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


# --- moving pitch backdrop for the dark scenes (seek-safe: driven by the scene timeline)
PITCH_SVG = {
 "circle": '<svg viewBox="0 0 1400 2400" width="1400" height="2400"><g fill="none" stroke="#F5F5F0" stroke-width="6"><line x1="0" y1="1200" x2="1400" y2="1200"/><circle cx="700" cy="1200" r="300"/><circle cx="700" cy="1200" r="10" fill="#F5F5F0"/><rect x="250" y="0" width="900" height="360"/><rect x="450" y="0" width="500" height="130"/><rect x="250" y="2040" width="900" height="360"/><rect x="450" y="2270" width="500" height="130"/></g></svg>',
 "box": '<svg viewBox="0 0 1400 2400" width="1400" height="2400"><g fill="none" stroke="#F5F5F0" stroke-width="6"><rect x="100" y="1300" width="1200" height="900"/><rect x="400" y="1900" width="600" height="300"/><path d="M500 1300 A240 240 0 0 1 900 1300"/><circle cx="700" cy="1650" r="10" fill="#F5F5F0"/><line x1="0" y1="2200" x2="1400" y2="2200"/><rect x="560" y="2200" width="280" height="80"/><line x1="0" y1="300" x2="1400" y2="300"/><circle cx="700" cy="300" r="300"/></g></svg>',
 "lanes": '<svg viewBox="0 0 1400 2400" width="1400" height="2400"><g fill="none" stroke="#F5F5F0" stroke-width="6"><line x1="80" y1="0" x2="80" y2="2400"/><line x1="1320" y1="0" x2="1320" y2="2400"/><line x1="80" y1="1200" x2="1320" y2="1200"/><circle cx="700" cy="1200" r="300"/><path d="M80 120 A120 120 0 0 0 200 0"/><path d="M1320 2280 A120 120 0 0 0 1200 2400"/></g></svg>',
}
def backdrop(variant, dur, tint=GRE):
    css = f"""
    #root .bd{{position:absolute;inset:0;overflow:hidden}}
    #root .bd .pt{{position:absolute;left:-160px;top:-240px;opacity:.13;transform-origin:50% 50%}}
    #root .bd .gl{{position:absolute;width:1400px;height:1400px;border-radius:50%;filter:blur(40px)}}
    #root .bd .g1{{left:-700px;top:-760px;background:radial-gradient(circle,rgba(245,245,240,.34) 0%,rgba(245,245,240,0) 62%)}}
    #root .bd .g2{{right:-700px;top:-760px;background:radial-gradient(circle,rgba(245,245,240,.28) 0%,rgba(245,245,240,0) 62%)}}
    #root .bd .tn{{position:absolute;inset:0;background:radial-gradient(ellipse 90% 60% at 50% 105%,{tint}99 0%,rgba(10,10,10,0) 70%)}}
    #root .bd .vg{{position:absolute;inset:0;background:radial-gradient(ellipse 85% 70% at 50% 45%,rgba(10,10,10,0) 45%,rgba(10,10,10,.75) 100%)}}
"""
    body = f'<div class="bd" data-layout-ignore><div class="pt">{PITCH_SVG[variant]}</div><div class="tn"></div><div class="gl g1"></div><div class="gl g2"></div><div class="vg"></div></div>'
    js = (f'tl.fromTo("#root .bd .pt", {{ scale: 1.14, y: 40, rotation: -2 }}, {{ scale: 1, y: -40, rotation: 0, duration: {dur}, ease: "none" }}, 0);\n'
          f'    tl.fromTo("#root .bd .g1", {{ opacity: .55 }}, {{ opacity: 1, duration: {dur/2:.3f}, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 0);\n'
          f'    tl.fromTo("#root .bd .g2", {{ opacity: 1 }}, {{ opacity: .5, duration: {dur/2:.3f}, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 0);')
    return css, body, js

def scene(cid, css, body, js, pre_js="", extra_css="", bg=None, tint=GRE):
    bcss, bbody, bjs = backdrop(bg, B[cid][1], tint) if bg else ("", "", "")
    return f"""<template>
  <style>{BASE}{bcss}{extra_css}{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}">
{bbody}
{body}
  </div>
  <script>
{pre_js}
    const tl = gsap.timeline({{ paused: true }});
    {bjs}
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""




# ------------------------------------------------------------------ HOOK
n = "hook"
hook = scene(n, f"""
    #h-k{{left:120px;top:320px}}
    #h-z{{left:110px;top:370px;font-size:420px}}
    #h-l{{left:120px;top:740px;width:840px;font-weight:800;font-size:36px;letter-spacing:.08em;line-height:1.25;text-transform:uppercase}}
    #h-c{{left:96px;top:520px;font-family:'League Gothic';font-size:150px;line-height:.95;color:{BK};background:{Y};padding:14px 30px 4px;text-transform:uppercase;text-align:center}}
""", f"""
    <div id="h-k" class="a kick y">Greece · Euro 2004</div>
    <div id="h-z" class="a lg">0</div>
    <div id="h-l" class="a">Wins at a major tournament before 2004</div>
    <div id="h-c" class="a">Champions<br>of Europe</div>
""", f"""
    tl.fromTo("#h-z", {{ scale: 1.25, transformOrigin: "0 60%" }}, {{ scale: 1, duration: 0.4, ease: "expo.out" }}, 0);
    {blur_in("#h-l", 0.3)}
    {stamp("#h-c", L(n, WD(0, "Then")), -4)}
    tl.to("#h-z, #h-l", {{ opacity: 0, duration: 0.15 }}, {L(n, WD(0, "Then")):.3f});
""", bg="circle")

# ------------------------------------------------------------------ ODDS
n = "odds"
odds = scene(n, f"""
    #o-k{{left:0;width:{W}px;top:380px;text-align:center}}
    #o-n{{left:0;width:{W}px;top:440px;text-align:center;font-size:400px;color:{Y}}}
    #o-n .hf-number-wheel{{line-height:1em}} #o-n{{line-height:1}}
    #o-l{{left:0;width:{W}px;top:820px;text-align:center;font-weight:800;font-size:34px;letter-spacing:.1em;text-transform:uppercase}}
""", f"""
    <div id="o-k" class="a kick g">June 2004 · some bookmakers</div>
    <div id="o-n" class="a lg"><span class="hf-number-wheel" data-value="150"></span>–1</div>
    <div id="o-l" class="a">Greece to win Euro 2004</div>
""", f"""
    {blur_in("#o-k, #o-l", 0.05)}
    tl.to("#o-n .hf-number-wheel-strip", {{ y: (_, el) => el.style.getPropertyValue("--hf-number-target-y"), duration: 0.9, ease: "power3.out", stagger: 0.08 }}, {L(n, WD(1, "150")) - 0.75:.3f});
    tl.fromTo("#o-n", {{ opacity: 0, scale: 1.3 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "expo.out" }}, {L(n, WD(1, "150")) - 0.8:.3f});
    {pop("#o-n", L(n, WD(1, "150")) + 0.15, 1.15)}
""", pre_js=NW_JS, extra_css=NW_CSS, bg="box", tint="#3a3000")

# ------------------------------------------------------------------ PATH
n = "path"
rows = [("Group · 12 June", "Greece 2–1 Portugal", "The hosts", 2, "beat"), ("Quarter-final", "Greece 1–0 France", "The holders", 3, "holders"), ("Semi-final", "Greece 1–0 Czech Rep.", "Silver goal · 105+1'", 4, "Czech")]
path = scene(n, f"""
    #p-k{{left:120px;top:320px}}
    #root .pr{{position:absolute;left:120px;width:840px;height:200px;background:rgba(21,21,21,.88);border-left:12px solid {GRE};padding:22px 28px}}
    #root .pr .s{{font-weight:800;font-size:26px;letter-spacing:.14em;color:rgba(245,245,240,.6);text-transform:uppercase}}
    #root .pr .rs{{font-family:'League Gothic';font-size:92px;line-height:1;text-transform:uppercase;margin-top:6px;white-space:nowrap}}
    #root .pr .t{{position:absolute;right:26px;top:24px;font-weight:900;font-size:24px;letter-spacing:.1em;color:{BK};background:{Y};padding:6px 12px;text-transform:uppercase}}
""", f"""
    <div id="p-k" class="a kick y">The road to the final</div>
    {"".join(f'<div class="pr" id="p-{k}" style="top:{380 + k*225}px"><div class="s">{s}</div><div class="rs">{r}</div><div class="t">{t}</div></div>' for k, (s, r, t, i, w) in enumerate(rows))}
""", f"""
    {blur_in("#p-k", 0.02)}
    {"".join(f'tl.fromTo("#p-{k}", {{ opacity: 0, x: 120 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "expo.out" }}, {L(n, WD(i, w)) - 0.1:.3f});' + chr(10) + "    " + f'tl.fromTo("#p-{k} .t", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: "power4.out" }}, {L(n, WD(i, w)) + 0.25:.3f});' + chr(10) + "    " for k, (s, r, t, i, w) in enumerate(rows))}
""", bg="lanes")

# ------------------------------------------------------------------ FINAL
n = "final"
final = scene(n, f"""
    #f-bg, #f-bg0{{left:0;top:0;width:{W}px;height:{H}px;object-fit:cover}}
    #f-shade{{left:0;top:0;width:{W}px;height:{H}px;background:linear-gradient(180deg,rgba(10,10,10,.92) 0%,rgba(10,10,10,.55) 30%,rgba(10,10,10,0) 46%,rgba(10,10,10,0) 70%,rgba(10,10,10,.6) 100%)}}
    #f-k{{left:90px;top:300px}}
    #f-board{{left:90px;top:360px;display:flex;align-items:stretch;height:150px;box-shadow:0 10px 30px rgba(0,0,0,.45)}}
    #f-board .tm{{font-family:'League Gothic';font-size:96px;line-height:1;padding:26px 26px 0;color:{WH};text-transform:uppercase}}
    #f-board .sc{{font-family:'League Gothic';font-size:130px;line-height:150px;padding:0 26px;background:{WH};color:{BK};display:flex}}
    #f-board .sc .dg{{display:inline-block;height:150px;overflow:hidden}}
    #f-board .sc .st{{display:grid}} #f-board .sc .st span{{height:150px;line-height:160px}}
    #f-board .ck{{font-family:'League Gothic';font-size:96px;line-height:1;padding:26px 24px 0;background:{Y};color:{BK};opacity:0}}
    #f-lt{{left:90px;top:570px;display:flex;flex-direction:column;align-items:flex-start;gap:12px}}
    #f-lt .kw{{overflow:hidden}}
    #f-lt .kk{{display:inline-block;font-weight:900;font-size:30px;letter-spacing:.12em;color:{BK};background:{Y};padding:8px 16px;text-transform:uppercase}}
    #f-lt .nm{{font-family:'League Gothic';font-size:150px;line-height:.9;color:{WH};text-transform:uppercase;text-shadow:0 4px 24px rgba(0,0,0,.6)}}
    #f-lt .bl{{height:8px;width:100%;background:{Y};transform-origin:0 50%;opacity:0}}
    #f-note{{left:90px;top:250px;font-weight:700;font-size:28px;letter-spacing:.04em;color:rgba(245,245,240,.7);text-transform:uppercase}}
""", f"""
    <video id="f-bg" class="a clip" src="assets/3d/header.mp4" muted playsinline data-start="0.15" data-duration="{round(B[n][1]-0.15,3)}" data-track-index="1"></video>
    <img id="f-bg0" class="a" src="assets/3d/header-first.jpg" alt="">
    <div id="f-shade" class="a"></div>
    <div id="f-k" class="a kick y">Final · 4 July 2004 · Lisbon</div>
    <div id="f-board" class="a"><span class="tm" style="background:{POR}">POR</span><span class="sc"><span>0–</span><span class="dg"><span class="st" id="f-st" data-layout-ignore><span>0</span><span>1</span></span></span></span><span class="tm" style="background:{GRE}">GRE</span><span class="ck" id="f-ck">57'</span></div>
    <div id="f-lt" class="a"><div class="kw"><span class="kk" id="f-kk">Header from a corner</span></div><div class="nm" id="f-nm">Charisteas</div><div class="bl" id="f-bl"></div></div>
    <div id="f-note" class="a">Recreation · generic figures · positions approximate</div>
""", f"""
    tl.set("#f-bg0", {{ opacity: 0 }}, 0.2);
    tl.set("#f-bl", {{ scaleX: 0, opacity: 0 }}, 0);
    tl.set("#f-nm", {{ opacity: 0 }}, 0);
    tl.fromTo("#f-k, #f-board", {{ opacity: 0, y: -40 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "expo.out", stagger: 0.06 }}, 0);
    tl.fromTo("#f-ck", {{ opacity: 1, clipPath: "inset(0 100% 0 0)" }}, {{ opacity: 1, clipPath: "inset(0 0% 0 0)", duration: 0.25, ease: "expo.out" }}, {L(n, WD(5, "57th")):.3f});
    tl.fromTo("#f-kk", {{ yPercent: -120 }}, {{ yPercent: 0, duration: 0.42, ease: "back.out(2)" }}, {L(n, WD(5, "corner")) - 0.1:.3f});
    tl.fromTo("#f-nm", {{ y: 40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: "back.out(1.5)", immediateRender: false }}, {L(n, WD(5, "Charisteas")) - 0.15:.3f});
    tl.fromTo("#f-bl", {{ scaleX: 0, opacity: 1 }}, {{ scaleX: 1, opacity: 1, immediateRender: false, duration: 0.5, ease: "power4.out" }}, {L(n, WD(5, "Charisteas")):.3f});
    tl.fromTo("#f-st", {{ y: 0 }}, {{ y: -150, duration: 0.5, ease: "power3.out" }}, {L(n, WD(5, "Charisteas")) + 0.2:.3f});
    tl.fromTo("#f-board", {{ scale: 1.12, transformOrigin: "0 50%" }}, {{ scale: 1, duration: 0.35, ease: "power4.out", immediateRender: false }}, {L(n, WD(5, "Charisteas")) + 0.2:.3f});
    {blur_in("#f-note", 0.4)}
""")

# ------------------------------------------------------------------ PAYOFF
n = "payoff"
payoff = scene(n, f"""
    #root{{background:{Y};color:{BK}}}
    #y-k{{left:0;width:{W}px;top:360px;text-align:center;font-weight:900;font-size:38px;letter-spacing:.16em;color:{BK}}}
    #y-s{{left:0;width:{W}px;top:420px;text-align:center;font-size:400px;color:{BK}}}
    #y-c{{left:0;width:{W}px;top:790px;text-align:center;font-family:'League Gothic';font-size:120px;line-height:1;color:{BK};text-transform:uppercase}}
    #y-o{{left:0;width:{W}px;top:930px;text-align:center;font-weight:900;font-size:36px;letter-spacing:.12em;color:{BK}}}
""", f"""
    <div id="y-k" class="a">GREECE · EURO 2004</div>
    <div id="y-s" class="a lg">1–0</div>
    <div id="y-c" class="a">Champions of Europe</div>
    <div id="y-o" class="a">FROM 150–1</div>
""", f"""
    tl.fromTo("#y-s", {{ opacity: 0, scale: 1.4, filter: "blur(14px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.3, ease: "expo.out" }}, 0.05);
    {blur_in("#y-k", 0.2)}
    {stamp("#y-c", L(n, WD(6, "Champions")), -2)}
    {blur_in("#y-o", L(n, WD(6, "Europe")) + 0.1)}
""")

# ------------------------------------------------------------------ CLOSE
n = "close"
close = scene(n, f"""
    #c-q{{left:0;width:{W}px;top:400px;text-align:center;font-size:170px;line-height:.95;white-space:normal}}
    #c-yn{{left:0;width:{W}px;top:780px;display:flex;justify-content:center;gap:40px}}
    #c-yn span{{font-family:'League Gothic';font-size:110px;line-height:1;padding:12px 50px 2px;text-transform:uppercase}}
""", f"""
    <div id="c-q" class="a lg">Greatest shock<br>in football?</div>
    <div id="c-yn" class="a"><span style="background:{Y};color:{BK}">Yes</span><span style="background:{WH};color:{BK}">No</span></div>
""", f"""
    {blur_in("#c-q", 0.05, 0.35)}
    tl.fromTo("#c-yn span", {{ opacity: 0, scale: 1.5 }}, {{ opacity: 1, scale: 1, duration: 0.2, stagger: 0.15, ease: "power4.out" }}, {L(n, WD(7, "Yes")):.3f});
""", bg="circle", tint="#3a3000")

# ------------------------------------------------------------------ CAPTIONS
HL = {"never", "won", "2004.", "150–1.", "hosts,", "holders,", "silver", "57th", "charisteas.", "1–0.", "champions", "europe.", "shock", "yes", "no?"}
groups = []
for i in range(len(S)):
    cur = []; wt = word_times(i)
    for k, x in enumerate(wt):
        cur.append(x)
        if len(cur) == 3 or re.search(r"[.,!?…:]$", x[0]) or k == len(wt) - 1:
            groups.append(cur); cur = []
cap_html, cap_js = [], []
for gi, g in enumerate(groups):
    spans = "".join(f'<span id="c{gi}w{k}" class="cw"><i class="pb"></i><span class="tx">{html.escape(w)}</span></span>' for k, (w, a, b) in enumerate(g))
    inv = B["payoff"][0] <= g[0][1] < B["close"][0]
    cap_html.append(f'<div class="cg{" inv" if inv else ""}" id="c{gi}">{spans}</div>')
    a, b = g[0][1], g[-1][2]
    nxt = groups[gi + 1][0][1] if gi + 1 < len(groups) else TOTAL
    end = min(b + 0.35, nxt)
    cap_js.append(f'tl.fromTo("#c{gi}", {{ opacity: 0, y: 24, scale: .92 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.14, ease: "back.out(2)" }}, {a - 0.04:.3f});')
    for k, (w, ws_, we) in enumerate(g):
        hl = w.lower().strip(".,!?:") in HL
        cap_js.append(f'tl.fromTo("#c{gi}w{k} .pb", {{ opacity: 0, scaleX: 0 }}, {{ opacity: 1, scaleX: 1, duration: 0.1, ease: "power3.out" }}, {ws_:.3f});')
        inv = B["payoff"][0] <= g[0][1] < B["close"][0]
        on, off = (Y, BK) if inv else (BK, WH)
        cap_js.append(f'tl.fromTo("#c{gi}w{k} .tx", {{ color: "{off}" }}, {{ color: "{on}", duration: 0.05 }}, {ws_:.3f});')
        cap_js.append(f'tl.fromTo("#c{gi}w{k}", {{ scale: 1 }}, {{ scale: 1.08, duration: 0.08, yoyo: true, repeat: 1, ease: "power2.out" }}, {ws_:.3f});')
        if k < len(g) - 1:
            nx = g[k + 1][1]
            cap_js.append(f'tl.to("#c{gi}w{k} .pb", {{ opacity: 0, duration: 0.06 }}, {nx:.3f});')
            cap_js.append(f'tl.to("#c{gi}w{k} .tx", {{ color: "{BK if inv else (Y if hl else WH)}", duration: 0.06 }}, {nx:.3f});')
    cap_js.append(f'tl.to("#c{gi}", {{ opacity: 0, duration: 0.08 }}, {end - 0.08:.3f}); tl.set("#c{gi}", {{ visibility: "hidden" }}, {end:.3f});')
caps = f"""<template>
  <style>
    #root{{position:absolute;inset:0;pointer-events:none}}
    #root .cg{{position:absolute;left:90px;width:900px;top:1180px;display:flex;flex-wrap:wrap;justify-content:center;gap:6px 4px;opacity:0}}
    #root .cw{{position:relative;display:inline-block;padding:6px 14px 8px;font-family:Inter,sans-serif;font-weight:900;font-size:64px;line-height:1;letter-spacing:-.01em;text-transform:uppercase;transform-origin:50% 60%}}
    #root .cw .pb{{position:absolute;inset:0;background:{Y};border-radius:10px;box-shadow:0 10px 28px rgba(0,0,0,.35);transform-origin:0 50%;opacity:0}}
    #root .cw .tx{{position:relative;color:{WH};text-shadow:0 4px 16px rgba(0,0,0,.7)}}
    #root .cg.inv .pb{{background:{BK};box-shadow:none}} #root .cg.inv .tx{{color:{BK};text-shadow:none}}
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
files = {"hook": hook, "odds": odds, "path": path, "final": final, "payoff": payoff, "close": close, "captions": caps}
for k, v in files.items(): open(f"compositions/{k}.html", "w").write(v)
hosts = "\n".join(f'      <div id="{k}" data-composition-id="{k}" data-composition-src="compositions/{k}.html" data-start="{B[k][0]}" data-duration="{B[k][1]}" data-track-index="0" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:1"></div>' for k in order)
DUR = {"impact-bass-1": 2.1, "impact-bass-2": 2.5, "whoosh": 0.57, "whoosh-cinematic": 1.0, "riser": 4.0, "pop": 0.7, "key-press": 0.43, "click-soft": 0.36, "typing": 1.5, "sparkle": 1.5}
def at(t, peak=0.07): return round(t + 0.033 - peak, 3)
SFX = [("x-open", "impact-bass-2", 0.0, 0.3), ("x-champ", "impact-bass-1", at(WD(0, "Then")), 0.4),
       ("x-c1", "whoosh", at(B["odds"][0], 0.16), 0.45), ("x-150", "impact-bass-2", at(WD(1, "150"), 0.03), 0.35),
       ("x-c2", "whoosh", at(B["path"][0], 0.16), 0.45), ("x-p1", "pop", at(WD(2, "beat"), 0.12), 0.9), ("x-p2", "pop", at(WD(3, "holders"), 0.12), 0.9), ("x-p3", "pop", at(WD(4, "Czech"), 0.12), 0.9),
       ("x-c3", "whoosh-cinematic", at(B["final"][0], 0.2), 0.4), ("x-goal", "impact-bass-1", at(WD(5, "Charisteas") + 0.2), 0.45),
       ("x-pay", "sparkle", at(B["payoff"][0] + 0.05), 0.4), ("x-q", "impact-bass-2", at(WD(7, "Yes"), 0.03), 0.3)]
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
      <div id="editorial-flash-overlay" data-composition-id="editorial-flash-overlay" data-composition-src="compositions/editorial-flash-overlay.html" data-start="{round(WD(5, "Charisteas") + 0.2 - 0.464, 3)}" data-duration="0.8" data-track-index="3" data-width="{W}" data-height="{H}" style="z-index:6"></div>
{GRAIN}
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
