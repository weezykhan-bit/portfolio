"""Template sample (30 s): headline slam, tactics board, decline chart, before/after split, bar-chart race. Napoli facts: Wikipedia 'SSC Napoli'. Bar race uses PLACEHOLDER data (labelled)."""
from common import *
class T: pass
A = T(); D = 6.0
A.order = ["slam", "board", "decline", "split", "race"]
A.B = {k: (i * D, D) for i, k in enumerate(A.order)}; A.TOTAL = D * len(A.order); A.sfx = []; A.scenes = {}
A.add = lambda cid, css, body, js, bg="paper": A.scenes.__setitem__(cid, (css, body, js, bg))
BLUE = "#1d6fd1"

# L — headline slam
A.add("slam", f"""
    #sl-k{{left:0;width:{W}px;top:250px;text-align:center;color:{Y}}}
    #sl-h{{left:0;width:{W}px;top:320px;text-align:center;font-size:420px;color:{WH}}}
    #sl-s{{left:0;width:{W}px;top:760px;text-align:center;font-size:80px;color:rgba(245,245,240,.8)}}
    #sl-tag{{left:60px;top:50px;font-size:40px;background:{Y};color:{BK};padding:8px 20px 2px}}
""", f"""
    <div class="dark"></div>
    <div id="sl-tag" class="chip">L · Headline slam</div>
    <div class="cam" id="sl-cam">
    <div id="sl-k" class="a kick">Napoli · August 2004</div>
    <div id="sl-h" class="a lg">Bankrupt.</div>
    <div id="sl-s" class="a lg">19 years later: champions of Italy</div>
    </div>
""", f"""
    {blur("#sl-k", 0.2)}
    tl.fromTo("#sl-h", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "expo.out" }}, 0.5);
    tl.fromTo("#sl-cam", {{ x: 0 }}, {{ x: 14, duration: 0.04, yoyo: true, repeat: 5 }}, 0.95);
    tl.fromTo("#sl-h", {{ scale: 1 }}, {{ scale: 1.05, duration: 4.5, ease: "none", immediateRender: false }}, 1.2);
    {rise("#sl-s", 2.6)}
""", bg="dark")
A.sfx += [("impact-bass-2", 0.9, 0.5), ("whoosh", 2.5, 0.3)]

# NEW — tactics board
def dots(cls, pts): return "".join(f'<div class="pd {cls}" style="left:{x}px;top:{y}px"></div>' for x, y in pts)
home = [(250,470),(480,250),(470,400),(470,560),(480,710),(720,330),(700,480),(720,640),(930,300),(950,480),(930,660)]
away = [(1650,470),(1420,250),(1430,400),(1430,560),(1420,710),(1190,330),(1210,480),(1190,640),(1040,380),(1060,560),(1010,470)]
A.add("board", f"""
    #bd-pitch{{left:160px;top:170px;width:1600px;height:700px;border:6px solid {INK};background:repeating-linear-gradient(90deg,rgba(27,26,23,.04) 0 160px,transparent 160px 320px)}}
    #bd-mid{{left:957px;top:170px;width:6px;height:700px;background:{INK}}}
    #bd-circ{{left:840px;top:400px;width:240px;height:240px;border:6px solid {INK};border-radius:50%}}
    #bd-b1{{left:160px;top:330px;width:230px;height:380px;border:6px solid {INK};border-left:none}}
    #bd-b2{{left:1530px;top:330px;width:230px;height:380px;border:6px solid {INK};border-right:none}}
    #root .pd{{position:absolute;width:46px;height:46px;border-radius:50%;box-shadow:0 6px 10px rgba(0,0,0,.3)}}
    #root .hm{{background:{BLUE}}} #root .aw{{background:#1f7a3a}}
    #bd-arr{{left:0;top:0;width:{W}px;height:{H}px}} #bd-arr path{{fill:none;stroke:{R};stroke-width:10;stroke-linecap:round;stroke-dasharray:2000}}
    #bd-sc{{left:560px;top:70px;display:flex;gap:0;font-family:'League Gothic';font-size:76px;line-height:1}}
    #bd-sc div{{padding:10px 26px 2px}}
    #bd-st{{left:1120px;top:720px;font-size:90px}}
    #bd-k{{left:160px;top:900px;color:{INK}}}
    #bd-tag{{left:60px;top:50px;font-size:40px;background:{BK};color:{Y};padding:8px 20px 2px}}
""", f"""
    <div id="bd-tag" class="chip">New · Tactics board</div>
    <div class="cam" id="bd-cam">
    <div id="bd-pitch" class="a"></div><div id="bd-mid" class="a"></div><div id="bd-circ" class="a"></div><div id="bd-b1" class="a"></div><div id="bd-b2" class="a"></div>
    {dots("hm", home)}{dots("aw", away)}
    <svg id="bd-arr" class="a" viewBox="0 0 {W} {H}"><path pathLength="2000" d="M1210 500 C 1000 430, 700 560, 420 500"/></svg>
    <div id="bd-sc" class="a"><div style="background:{BLUE};color:{WH}">Napoli Soccer</div><div style="background:{INK};color:{Y}">1 – 2</div><div style="background:#1f7a3a;color:{WH}">Avellino</div></div>
    <div id="bd-st" class="stamp">No promotion</div>
    <div id="bd-k" class="a kick">2004–05 · Serie C1 play-off · the third tier</div>
    </div>
""", f"""
    {push("#bd-cam", D, 1, 1.04)}
    tl.fromTo(".pd", {{ opacity: 0, scale: 0 }}, {{ opacity: 1, scale: 1, duration: 0.3, stagger: 0.03, ease: "back.out(2)" }}, 0.2);
    {rise("#bd-sc", 0.3)}
    tl.set("#bd-arr path", {{ strokeDashoffset: 2000 }}, 0);
    {draw("#bd-arr path", 1.6, 1.0)}
    tl.to(".aw", {{ x: -70, duration: 1.2, ease: "power2.inOut", stagger: 0.02 }}, 1.6);
    tl.to(".hm", {{ x: -40, duration: 1.2, ease: "power2.inOut", stagger: 0.02 }}, 1.6);
    {stamp("#bd-st", 3.4, -6)}
    {blur("#bd-k", 3.8)}
""")
A.sfx += [("whoosh", D + 1.6, 0.35), ("impact-bass-1", D + 3.5, 0.4)]

# K — decline chart (league tier, sourced)
pts = [(1990, 1, "Champions"), (1998, 2, "Relegated"), (2000, 1, "Promoted"), (2001, 2, "Relegated"), (2004, 3, "Bankrupt")]
X = lambda y: 260 + (y - 1990) * 100; Yp = lambda t: 300 + (t - 1) * 250
path = "M" + " L".join(f"{X(y)} {Yp(t)}" for y, t, _ in pts)
OFF = [(-90, 26), (-200, 20), (-90, -100), (30, -30), (-210, -40)]
labs = "".join(f'<div class="dc-p" id="dp{k}" style="left:{X(y)-13}px;top:{Yp(t)-13}px"></div><div class="dc-l" id="dl{k}" style="left:{X(y)+OFF[k][0]}px;top:{Yp(t)+OFF[k][1]}px">{y}<br><b>{n}</b></div>' for k, (y, t, n) in enumerate(pts))
A.add("decline", f"""
    #dc-k{{left:160px;top:120px;color:{Y}}}
    #dc-h{{left:160px;top:160px;font-size:110px;color:{WH}}}
    #root .dc-g{{left:200px;width:1560px;height:2px;background:rgba(245,245,240,.18)}}
    #root .dc-t{{left:1700px;font-family:'League Gothic';font-size:46px;color:rgba(245,245,240,.45)}}
    #dc-svg{{left:0;top:0;width:{W}px;height:{H}px}} #dc-svg path{{fill:none;stroke:{R};stroke-width:12;stroke-linejoin:round;stroke-linecap:round;stroke-dasharray:2000}}
    #root .dc-p{{position:absolute;width:26px;height:26px;border-radius:50%;background:{WH}}}
    #root .dc-l{{position:absolute;width:180px;text-align:center;font-family:'IBM Plex Mono';font-size:28px;color:rgba(245,245,240,.7);line-height:1.2}} #root .dc-l b{{color:{WH}}}
    #dc-n{{left:1380px;top:120px;font-size:260px;color:{R}}}
    #dc-nl{{left:1390px;top:360px;color:rgba(245,245,240,.6)}}
    #dc-tag{{left:60px;top:50px;font-size:40px;background:{Y};color:{BK};padding:8px 20px 2px}}
""", f"""
    <div class="dark"></div>
    <div id="dc-tag" class="chip">K · Decline chart</div>
    <div class="cam" id="dc-cam">
    <div id="dc-k" class="a kick" style="left:560px;top:66px">Napoli · league tier · 1990–2004</div>
    <div class="a dc-g" style="top:300px"></div><div class="a dc-g" style="top:550px"></div><div class="a dc-g" style="top:800px"></div>
    <div class="a dc-t" style="top:240px">Serie A</div><div class="a dc-t" style="top:490px">Serie B</div><div class="a dc-t" style="top:740px">Serie C1</div>
    <svg id="dc-svg" class="a" viewBox="0 0 {W} {H}"><path pathLength="2000" d="{path}"/></svg>
    {labs}
    <div id="dc-n" class="a lg" style="left:260px;top:620px">Tier <span id="dc-v">1</span></div>
    </div>
""", f"""
    {push("#dc-cam", D, 1, 1.03)}
    {blur("#dc-k", 0.1)}
    tl.set("#dc-svg path", {{ strokeDashoffset: 2000 }}, 0);
    tl.to("#dc-svg path", {{ strokeDashoffset: 0, duration: 3.6, ease: "none" }}, 0.5);
    {"".join(pop(f"#dp{k}, #dl{k}", 0.5 + 3.6 * f) + chr(10) + "    " for k, f in enumerate([0, .46, .64, .785, 1.0]))}
    {textswap("dc-v", [[0, "1"], [2.16, "2"], [2.8, "1"], [3.33, "2"], [4.1, "3"]], D)}
    tl.fromTo("#dc-n", {{ scale: 1 }}, {{ scale: 1.15, duration: 0.15, yoyo: true, repeat: 1, transformOrigin: "0% 50%" }}, 4.1);
""", bg="dark")
A.sfx += [("riser", 2 * D + 0.5, 0.2), ("impact-bass-2", 2 * D + 4.1, 0.45)]

# J — before/after split
A.add("split", f"""
    #sp-l{{left:0;top:0;width:960px;height:{H}px;background:#1a1a1a}}
    #sp-r{{left:960px;top:0;width:960px;height:{H}px;background:{BLUE}}}
    #sp-div{{left:954px;top:0;width:12px;height:{H}px;background:{Y}}}
    #root .sp-y{{font-family:'League Gothic';font-size:330px;line-height:.9}}
    #root .sp-w{{font-family:'League Gothic';font-size:110px;text-transform:uppercase;line-height:1}}
    #root .sp-t{{font-family:'IBM Plex Mono';font-weight:700;font-size:34px;line-height:1.6;margin-top:26px}}
    #sp-a{{left:110px;top:200px;color:{WH}}} #sp-b{{left:1070px;top:200px;color:{WH}}}
    #sp-st{{left:110px;top:800px;font-size:76px;mix-blend-mode:normal}}
    #sp-tag{{left:60px;top:50px;font-size:40px;background:{Y};color:{BK};padding:8px 20px 2px}}
""", f"""
    <div id="sp-l" class="a"></div><div id="sp-r" class="a"></div><div id="sp-div" class="a"></div>
    <div id="sp-tag" class="chip">J · Before / after split</div>
    <div id="sp-a" class="a"><div class="sp-y" style="color:rgba(245,245,240,.35)">2004</div><div class="sp-w">Bankrupt</div><div class="sp-t">Refounded as "Napoli Soccer"<br>Placed in Serie C1 (3rd tier)</div></div>
    <div id="sp-st" class="stamp">Declared bankrupt</div>
    <div id="sp-b" class="a"><div class="sp-y" style="color:{Y}">2023</div><div class="sp-w">Champions</div><div class="sp-t">Serie A title · 4 May 2023<br>First since 1990 · third ever</div></div>
""", f"""
    tl.fromTo("#sp-r, #sp-b", {{ clipPath: "inset(0 0 0 100%)" }}, {{ clipPath: "inset(0 0 0 0%)", duration: 0.9, ease: "power3.inOut" }}, 2.4);
    tl.fromTo("#sp-div", {{ x: 960 }}, {{ x: 0, duration: 0.9, ease: "power3.inOut" }}, 2.4);
    {rise("#sp-a", 0.3)}
    {stamp("#sp-st", 1.3, -7)}
    tl.fromTo("#sp-b", {{ x: 60 }}, {{ x: 0, duration: 0.9, ease: "power3.out" }}, 2.4);
    tl.fromTo("#sp-a", {{ opacity: 1 }}, {{ opacity: .55, duration: 0.6 }}, 2.6);
""", bg="none")
A.sfx += [("impact-bass-1", 3 * D + 1.4, 0.4), ("whoosh-cinematic", 3 * D + 2.3, 0.45)]

# A — bar-chart race (PLACEHOLDER data, labelled)
clubs = [("Club A", [90, 96, 100, 104, 106], INK), ("Club B", [84, 90, 93, 97, 99], INK), ("Club C", [70, 74, 80, 86, 90], INK), ("Club D", [52, 60, 68, 75, 82], INK), ("Napoli", [18, 40, 66, 92, 118], BLUE)]
years = ["2004", "2008", "2013", "2018", "2023"]; ROW = 118; T0 = 0.4; STEP = 0.9
rows = "".join(f'<div class="rc-r" id="rr{k}"><div class="rc-n">{n}</div><div class="rc-b" id="rb{k}" style="background:{c}"></div><div class="rc-v" id="rv{k}"></div></div>' for k, (n, v, c) in enumerate(clubs))
js = ""
for s in range(5):
    order = sorted(range(5), key=lambda k: -clubs[k][1][s]); t = T0 + s * STEP
    for rank, k in enumerate(order):
        w = clubs[k][1][s] / 118 * 1100
        js += f'tl.to("#rr{k}", {{ y: {rank * ROW}, duration: {0.01 if s == 0 else 0.7}, ease: "power2.inOut" }}, {t:.2f});\n    tl.to("#rb{k}", {{ width: {w:.0f}, duration: {0.5 if s == 0 else 0.9}, ease: "power2.out" }}, {t:.2f});\n    '
js += textswap("rc-y", [[0, years[0]]] + [[T0 + s * STEP, years[s]] for s in range(1, 5)], D)
A.add("race", f"""
    #rc-k{{left:160px;top:150px;color:{R}}}
    #rc-h{{left:160px;top:190px;font-size:100px;color:{INK}}}
    #rc-y{{left:1420px;top:120px;font-size:220px;color:rgba(27,26,23,.25)}}
    #rc-rows{{left:160px;top:350px;width:1600px;height:600px}}
    #root .rc-r{{position:absolute;left:0;top:0;height:96px;display:flex;align-items:center;gap:20px}}
    #root .rc-n{{width:230px;text-align:right;font-family:'League Gothic';font-size:60px;text-transform:uppercase;color:{INK}}}
    #root .rc-b{{height:84px;width:0}}
    #rc-ph{{left:160px;top:960px;font-family:'IBM Plex Mono';font-weight:700;font-size:28px;color:{R}}}
    #rc-tag{{left:60px;top:50px;font-size:40px;background:{BK};color:{Y};padding:8px 20px 2px}}
""", f"""
    <div id="rc-tag" class="chip">A · Bar-chart race</div>
    <div class="cam" id="rc-cam">
    <div id="rc-k" class="a kick">Serie A · club revenue</div>
    <div id="rc-h" class="a lg">From last to first</div>
    <div id="rc-y" class="a lg">2004</div>
    <div id="rc-rows" class="a">{rows}</div>
    <div id="rc-ph" class="a">PLACEHOLDER NUMBERS · style sample only, not real data</div>
    </div>
""", f"""
    {push("#rc-cam", D, 1, 1.03)}
    {blur("#rc-k", 0.1)} {rise("#rc-h", 0.2)}
    {js}
""")
A.sfx += [("riser", 4 * D + 1.0, 0.2), ("impact-bass-1", 4 * D + 4.6, 0.4)]
write_project(A, "napoli")
