from common import *
A = Act(3)
def lo(cid, t): return round(t - A.B[cid][0], 3)

chapter(A, "a3card", "03", "Who won, who lost", "Football after Bosman", 0.5)

# --- scoreboard (win + lose share one design, two scenes)
def board(c, title, color, rows, cues, kicker):
    d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
    items = "".join(f'<div class="sb-r" id="{c}{k}"><b>{k+1:02d}</b><span>{r}</span></div>' for k, r in enumerate(rows))
    A.add(c, f"""
    #{c}-k{{left:140px;top:110px;color:rgba(245,245,240,.6)}}
    #{c}-h{{left:140px;top:150px;font-size:200px;color:{color}}}
    #{c}-l{{left:140px;top:420px;width:1640px;display:flex;flex-direction:column;gap:20px}}
    #root .sb-r{{display:flex;align-items:center;gap:30px;background:#151515;border-left:12px solid {color};padding:18px 30px 10px}}
    #root .sb-r b{{font-family:'League Gothic';font-weight:400;font-size:80px;color:{color};line-height:1}}
    #root .sb-r span{{font-family:'League Gothic';font-size:80px;color:{WH};text-transform:uppercase;line-height:1}}
""", f"""
    <div class="dark"></div>
    <div class="cam" id="{c}-cam">
    <div id="{c}-k" class="a kick">{kicker}</div>
    <div id="{c}-h" class="a lg">{title}</div>
    <div id="{c}-l" class="a">{items}</div>
    </div>
""", f"""
    {push(f"#{c}-cam", d, 1, 1.04)}
    {blur(f"#{c}-k", 0.1)} {rise(f"#{c}-h", 0.2)}
    {"".join(slide(f"#{c}{k}", T(*cue), -120) + chr(10) + "    " for k, cue in enumerate(cues))}
""", bg="dark")
    for cue in cues: A.fx("pop", A.T(*cue), 0.4)

board("a3win", "Winners", Y, ["Star players", "Agents", "The richest clubs"],
      [("The star players", "star"), ("The agents", "agents"), ("And the richest", "richest")], "After 1995")
board("a3lose", "Losers", R, ["Clubs that develop talent", "Ajax · the Belgian sides", "Scandinavia · Eastern Europe"],
      [("And who lost", "develop"), ("And who lost", "Ajax"), ("The Scandinavian", "Scandinavian")], "After 1995")

# --- 2021 study
c = "a3study"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #st-k{{left:140px;top:120px;color:{R}}}
    #st-h{{left:140px;top:170px;font-size:130px;color:{INK}}}
    #root .st-c{{top:380px;width:780px;height:520px;background:#F7F2E4;box-shadow:0 18px 40px rgba(0,0,0,.25);padding:40px 46px}}
    #root .st-c .kick{{font-size:28px;color:{GR}}} #root .st-c .lg{{font-size:90px;margin-top:16px}}
    #root .st-c .ar{{font-family:'League Gothic';font-size:260px;line-height:1;margin-top:10px}}
    #root .st-c .tw{{font-size:28px;line-height:1.45}}
""", f"""
    <div class="cam" id="st-cam">
    <div id="st-k" class="a kick">2021 study</div>
    <div id="st-h" class="a lg">The ruling's two faces</div>
    <div id="st1" class="a st-c" style="left:140px;transform:rotate(-1deg)"><div class="kick">National teams</div><div class="lg">More competitive</div><div class="ar" style="color:#1f7a3a">↑</div><div class="tw">Talent spread and developed.</div></div>
    <div id="st2" class="a st-c" style="left:1000px;transform:rotate(1deg)"><div class="kick">Champions League</div><div class="lg">Less competitive</div><div class="ar" style="color:{R}">↓</div><div class="tw">Smaller clubs sold their best players.</div></div>
    <div class="src">As summarised in Wikipedia, "Bosman ruling"</div>
    </div>
""", f"""
    {push("#st-cam", d, 1, 1.04)}
    {blur("#st-k", 0.1)} {rise("#st-h", T("Economists"))}
    {slap("#st1", T("A 2021 study", "national"), -1)}
    {slap("#st2", T("But it made", "Champions"), 1)}
""")
A.fx("pop", A.T("A 2021 study", "national"), 0.4); A.fx("pop", A.T("But it made", "Champions"), 0.4)

# --- UEFA patch
c = "a3uefa"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #u-k{{left:140px;top:120px;color:{INK}}}
    #u-h{{left:140px;top:170px;font-size:120px;color:{INK}}}
    #u-svg{{left:140px;top:360px;width:1640px;height:520px}}
    #u-svg path{{fill:none;stroke-width:12;stroke-linecap:round;stroke-dasharray:2000}}
    #root .u-l{{font-family:'League Gothic';font-size:56px;text-transform:uppercase}}
    #u-p{{left:1000px;top:520px;width:360px;height:120px;background:#e8cfa6;border:4px dashed #b69564;transform:rotate(-12deg);display:flex;align-items:center;justify-content:center;font-family:'League Gothic';font-size:44px;color:{INK};text-transform:uppercase;box-shadow:0 10px 20px rgba(0,0,0,.25)}}
    #u-n{{left:140px;top:900px;font-size:110px;color:{R}}}
""", f"""
    <div class="cam" id="u-cam">
    <div id="u-k" class="a kick">UEFA · 2005</div>
    <div id="u-h" class="a lg">The gap keeps growing</div>
    <svg id="u-svg" class="a" viewBox="0 0 1640 520"><path id="u-rich" pathLength="2000" stroke="{INK}" d="M20 300 C 500 280, 1000 160, 1620 30"/><path id="u-poor" pathLength="2000" stroke="{GR}" d="M20 330 C 500 340, 1000 390, 1620 470"/></svg>
    <div id="u-l1" class="a u-l" style="left:1560px;top:340px;color:{INK}">Rich</div><div id="u-l2" class="a u-l" style="left:1560px;top:840px;color:{GR}">Poor</div>
    <div id="u-p" class="a">2006 · Home-grown rule</div>
    <div id="u-n" class="a lg">A patch. Not a reversal.</div>
    <div class="src">BBC, 15 Dec 2005 · UEFA home-grown player rule (2006/07)</div>
    </div>
""", f"""
    {push("#u-cam", d, 1, 1.04)}
    {blur("#u-k", 0.1)} {rise("#u-h", T("UEFA saw it", "gap"))}
    tl.set("#u-svg path", {{ strokeDashoffset: 2000 }}, 0);
    {draw("#u-svg path", T("UEFA saw it", "repair"), 1.6)} {fade("#u-l1, #u-l2", T("UEFA saw it", "rich"))}
    {slap("#u-p", T("From 2006", "home-grown"), -12, -30)}
    {rise("#u-n", T("A patch"))}
""")
A.fx("pop", A.T("From 2006", "home-grown"), 0.45); A.fx("impact-bass-1", A.T("A patch", "Not") + 0.1, 0.3)

# --- last name on the list
c = "a3last"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #ln-list{{left:140px;top:140px;display:flex;flex-direction:column;gap:12px}}
    #root .ln-i{{font-family:'League Gothic';font-size:70px;text-transform:uppercase;color:rgba(245,245,240,.35);line-height:1}}
    #ln-me{{color:{WH} !important;font-size:120px !important}}
    #ln-card{{left:1060px;top:260px;width:720px;height:560px;background:#F7F2E4;padding:44px 50px;transform:rotate(1.5deg);box-shadow:0 30px 70px rgba(0,0,0,.5)}}
    #ln-card .kick{{font-size:28px;color:{GR}}} #ln-card .lg{{font-size:110px;color:{INK};margin-top:12px}}
    #ln-card .tw{{font-size:30px;line-height:1.7;margin-top:20px;color:{INK}}}
    #ln-ret{{left:1240px;top:720px;font-size:100px}}
""", f"""
    <div class="dark"></div>
    <div class="cam" id="ln-cam">
    <div id="ln-list" class="a"><div class="ln-i" id="li1">Star players</div><div class="ln-i" id="li2">Agents</div><div class="ln-i" id="li3">Rich clubs</div><div class="ln-i" id="li4">Academies</div><div class="ln-i" id="ln-me">Jean-Marc Bosman</div></div>
    <div id="ln-card" class="a"><div class="kick">C.S. Visé · 4th division</div><div class="lg">7 matches</div><div class="tw">Season 1995–96<br>Retired: 1996</div></div>
    <div id="ln-ret" class="stamp">Retired</div>
    </div>
""", f"""
    {push("#ln-cam", d, 1.04, 1)}
    tl.fromTo(".ln-i", {{ opacity: 0, x: -60 }}, {{ opacity: 1, x: 0, duration: 0.3, stagger: 0.15 }}, 0.2);
    tl.fromTo("#ln-me", {{ scale: 0.9 }}, {{ scale: 1, duration: 0.5, transformOrigin: "0% 50%" }}, {T("And then", "last"):.3f});
    {slap("#ln-card", T("He played seven"), 1.5, 8)}
    {stamp("#ln-ret", T("He played seven", "retired"), -6)}
""", bg="dark")
A.fx("impact-bass-1", A.T("He played seven", "retired") + 0.1, 0.3)

# --- €400k drain
c = "a3cash"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #cs-k{{left:140px;top:120px;color:{R}}}
    #cs-n{{left:140px;top:170px;font-size:260px;color:{INK}}}
    #cs-tank{{left:140px;top:470px;width:900px;height:120px;background:#d8d0bc}}
    #cs-fill{{left:140px;top:470px;width:900px;height:120px;background:{Y};transform-origin:0% 50%}}
    #root .cs-o{{top:680px;width:500px;height:150px;background:{BK};color:{WH};padding:24px 30px;display:flex;align-items:center}}
    #root .cs-o .lg{{font-size:80px}}
    #cs-src{{}}
""", f"""
    <div class="cam" id="cs-cam">
    <div id="cs-k" class="a kick">What Bosman got from the case</div>
    <div id="cs-n" class="a lg">€<span id="cs-v">0</span></div>
    <div id="cs-tank" class="a"></div><div id="cs-fill" class="a"></div>
    <div id="cs1" class="a cs-o" style="left:140px"><div class="lg">Lawyers' fees</div></div>
    <div id="cs2" class="a cs-o" style="left:700px"><div class="lg">Tax</div></div>
    <div id="cs3" class="a cs-o" style="left:1260px"><div class="lg">Bad investments</div></div>
    <div class="src">AFP, 16 Dec 2015 (via Taipei Times)</div>
    </div>
""", f"""
    {push("#cs-cam", d, 1, 1.05)}
    {blur("#cs-k", 0.1)}
    {count("cs-v", 0, 400000, T("He did get", "Around"), 1.2, d)}
    {grow("#cs-fill", T("He did get", "Around"), 1.2)}
    tl.to("#cs-fill", {{ scaleX: 0.66, duration: 0.5 }}, {T("It didn't last", "lawyers'"):.3f});
    tl.to("#cs-fill", {{ scaleX: 0.33, duration: 0.5 }}, {T("It didn't last", "tax"):.3f});
    tl.to("#cs-fill", {{ scaleX: 0.02, duration: 0.6 }}, {T("It didn't last", "bad"):.3f});
    {pop("#cs1", T("It didn't last", "lawyers'"))} {pop("#cs2", T("It didn't last", "tax"))} {pop("#cs3", T("It didn't last", "bad"))}
""")
for w in ("lawyers'", "tax", "bad"): A.fx("pop", A.T("It didn't last", w), 0.35)

# --- T-shirts
c = "a3shirt"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
TEE = f'<svg viewBox="0 0 400 400" width="100%" height="100%"><path d="M120 40 L60 70 L20 150 L80 175 L95 140 L95 370 L305 370 L305 140 L320 175 L380 150 L340 70 L280 40 Q200 90 120 40 Z" fill="{WH}" stroke="{INK}" stroke-width="6"/><text x="200" y="230" text-anchor="middle" font-family="League Gothic" font-size="44" fill="{INK}">WHO\'S THE BOZ</text></svg>'
A.add(c, f"""
    #ts-tee{{left:180px;top:170px;width:700px;height:700px}}
    #ts-tag{{left:960px;top:240px;width:820px;background:#F7F2E4;padding:40px 50px;box-shadow:0 18px 40px rgba(0,0,0,.25)}}
    #ts-tag .kick{{font-size:28px;color:{GR}}} #ts-tag .lg{{font-size:110px;margin-top:10px}}
    #ts-sold{{left:1000px;top:560px;font-size:150px}}
    #ts-who{{left:1000px;top:800px;font-size:80px;color:{INK}}}
""", f"""
    <div class="cam" id="ts-cam">
    <div id="ts-tee" class="a">{TEE}</div>
    <div id="ts-tag" class="a"><div class="kick">Sales report</div><div class="lg">Units sold: <span id="ts-n">0</span></div></div>
    <div id="ts-sold" class="stamp">1 sold</div>
    <div id="ts-who" class="a lg">Buyer: his lawyer's son</div>
    <div class="src">Wikipedia, "Jean-Marc Bosman"</div>
    </div>
""", f"""
    {push("#ts-cam", d, 1, 1.05)}
    tl.fromTo("#ts-tee", {{ opacity: 0, rotation: -10, y: 80 }}, {{ opacity: 1, rotation: -3, y: 0, duration: 0.5, ease: "back.out(1.4)" }}, 0.2);
    {rise("#ts-tag", T("He printed", "hoping"))}
    {textswap("ts-n", [[0, "0"], [T("He sold one", "one"), "1"]], d)}
    {stamp("#ts-sold", T("He sold one", "one"), -8)}
    {rise("#ts-who", T("He sold one", "To"))}
""")
A.fx("impact-bass-1", A.T("He sold one", "one") + 0.1, 0.35)

# --- Lille dots + house/Porsche
c = "a3lille"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
dots = "".join(f'<i class="{"on" if (k * 7919) % 15 == 0 else ""}"></i>' for k in range(600))
A.add(c, f"""
    #li-k{{left:140px;top:110px;color:{Y}}}
    #li-h{{left:140px;top:150px;font-size:110px;color:{WH}}}
    #li-d{{left:140px;top:320px;width:1000px;display:grid;grid-template-columns:repeat(40,1fr);gap:8px}}
    #root #li-d i{{display:block;height:17px;border-radius:50%;background:#262626}}
    #root #li-d i.on{{background:{Y}}}
    #li-cap{{left:140px;top:712px;font-size:44px;color:rgba(245,245,240,.75);font-family:'IBM Plex Mono';font-weight:700}}
    #root .li-s{{top:790px;width:420px;height:200px;background:#1d1d1d;padding:24px 30px}}
    #root .li-s .lg{{font-size:80px;color:{WH}}} #root .li-s .kick{{font-size:28px;color:rgba(245,245,240,.5)}}
    #root .li-x{{top:860px;width:420px;height:10px;background:{R}}}
    #li-tax{{left:1240px;top:780px;font-size:96px;color:{R};border-color:{R};mix-blend-mode:normal}}
""", f"""
    <div class="dark"></div>
    <div class="cam" id="li-cam">
    <div id="li-k" class="a kick">The testimonial</div>
    <div id="li-h" class="a lg">Bosman v Lille</div>
    <div id="li-d" class="a">{dots}</div>
    <div id="li-cap" class="a">Each lit dot ≈ 50 fans · about 2,000 came</div>
    <div id="ls1" class="a li-s" style="left:140px"><div class="kick">Sold</div><div class="lg">Second house</div></div><div id="lx1" class="a li-x" style="left:140px"></div>
    <div id="ls2" class="a li-s" style="left:620px"><div class="kick">Sold</div><div class="lg">Porsche</div></div><div id="lx2" class="a li-x" style="left:620px"></div>
    <div id="li-tax" class="stamp">To pay his taxes</div>
    </div>
""", f"""
    {push("#li-cam", d, 1, 1.04)}
    {blur("#li-k", 0.1)} {rise("#li-h", T("A testimonial", "Lille"))}
    tl.fromTo("#li-d i", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.02, stagger: 0.003 }}, {T("A testimonial", "planned"):.3f});
    {fade("#li-cap", T("A testimonial", "two"))}
    {pop("#ls1", T("He sold his", "house"))} {pop("#ls2", T("He sold his", "Porsche"))}
    {strike("#lx1", T("He sold his", "house") + 0.4)} {strike("#lx2", T("He sold his", "Porsche") + 0.4)}
    {stamp("#li-tax", T("He sold his", "pay"), -5)}
""", bg="dark")
A.fx("pop", A.T("He sold his", "house"), 0.35); A.fx("pop", A.T("He sold his", "Porsche"), 0.35)

# --- the dark years (quiet; no hits)
c = "a3dark"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #dk-fig{{left:880px;top:280px;width:160px;height:440px;color:#000;filter:drop-shadow(0 0 30px rgba(245,245,240,.25))}}
    #dk-spot{{inset:0;background:radial-gradient(ellipse 18% 55% at 50% 40%,rgba(245,245,240,.16),rgba(0,0,0,0) 70%)}}
    #root .dk-t{{left:0;width:{W}px;text-align:center;font-family:'IBM Plex Mono';font-weight:700;font-size:44px;color:rgba(245,245,240,.85)}}
    #dk-s{{}}
""", f"""
    <div class="dark"></div>
    <div id="dk-spot" class="a"></div>
    <div class="cam" id="dk-cam">
    <div id="dk-fig" class="fig">{STAND}</div>
    <div id="dk1" class="a dk-t" style="top:780px">Depression. Alcohol.</div>
    <div id="dk2" class="a dk-t" style="top:850px">2013 · Convicted of assault</div>
    <div id="dk3" class="a dk-t" style="top:920px">2015 · No job. No social aid.</div>
    <div class="dsrc">AFP 2015 · Wall Street Journal 2014</div>
    </div>
""", f"""
    {push("#dk-cam", d, 1, 1.08)}
    {blur("#dk1", T("What followed"), 0.8)}
    {blur("#dk2", T("In 2013"), 0.8)}
    {blur("#dk3", T("By 2015"), 0.8)}
""", bg="dark")

def quote(c, kicker, text, cue, attrib, color=WH, size=92):
    d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
    A.add(c, f"""
    #{c}-k{{left:200px;top:180px;color:{Y}}}
    #{c}-m{{left:110px;top:170px;font-family:'EB Garamond';font-size:300px;color:rgba(255,230,0,.25);line-height:1}}
    #{c}-q{{left:200px;top:260px;width:1520px;font-family:'EB Garamond';font-size:{size}px;line-height:1.22;color:{color};white-space:pre-wrap}}
    #{c}-a{{left:200px;top:880px;color:rgba(245,245,240,.6);font-size:30px}}
""", f"""
    <div class="dark"></div>
    <div class="cam" id="{c}-cam">
    <div id="{c}-m" class="a">“</div>
    <div id="{c}-k" class="a kick">{kicker}</div>
    <div id="{c}-q" class="a"></div>
    <div id="{c}-a" class="a kick">{attrib}</div>
    </div>
""", f"""
    {push(f"#{c}-cam", d, 1, 1.04)}
    {blur(f"#{c}-k, #{c}-m", 0.2)}
    {typed(f"{c}-q", text, T(*cue), d, 30)}
    {fade(f"#{c}-a", T(*cue) + 1.0)}
""", bg="dark")
    A.fx("typing", A.T(*cue), 0.2)

quote("a3quote1", "Le Soir · December 2015", "“I got nothing in return, except for a few thank-yous. Everyone made money. Except me.”", ("I got nothing",), "Jean-Marc Bosman · via AFP, 16 Dec 2015")
quote("a3quote2", "And yet", "“Footballers, who had until then been commodities, became workers. Free, and in charge of their own destiny.”", ("That day",), "Jean-Marc Bosman · via AFP, 16 Dec 2015", Y)

# --- FIFPro complaint
c = "a3fifpro"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #fp-doc{{left:220px;top:110px;width:860px;height:860px;padding:60px 64px;transform:rotate(-1.5deg)}}
    #fp-doc .kick{{font-size:28px;color:{GR}}} #fp-doc .lg{{font-size:96px;margin-top:14px}} #fp-doc .tw{{font-size:30px;line-height:1.6;margin-top:22px}}
    #fp-doc .ln{{height:14px;background:rgba(27,26,23,.16);margin-top:18px}}
    #fp-s{{left:330px;top:640px;font-size:90px}}
    #root .fp-w{{left:1180px;font-family:'League Gothic';font-size:110px;text-transform:uppercase;color:{R};line-height:1}}
    #fp-n{{left:1180px;top:820px;font-size:70px;color:{INK}}}
""", f"""
    <div class="cam" id="fp-cam">
    <div id="fp-doc" class="doc"><div class="kick">European Commission · Sep 2015</div><div class="lg">FIFPro v FIFA</div><div class="tw">Re: the FIFA transfer system</div>
    <div class="ln"></div><div class="ln" style="width:85%"></div><div class="ln"></div><div class="ln" style="width:70%"></div><div class="ln"></div></div>
    <div id="fp-s" class="stamp">20 years on</div>
    <div id="fw1" class="a fp-w" style="top:220px">Anti-competitive</div>
    <div id="fw2" class="a fp-w" style="top:360px">Unjustified</div>
    <div id="fw3" class="a fp-w" style="top:500px">Illegal</div>
    <div id="fp-n" class="a lg">Same argument. More money.</div>
    <div class="src">France 24 / AFP, 2017 · football-legal.com</div>
    </div>
""", f"""
    {push("#fp-cam", d, 1, 1.05, -30)}
    {rise("#fp-doc", T("In 2015", "FIFPro"))}
    {stamp("#fp-s", T("In 2015", "twenty"), -6)}
    {slide("#fw1", T("In 2015", "anti-competitive"), 120)} {slide("#fw2", T("In 2015", "unjustified"), 120)} {slide("#fw3", T("In 2015", "illegal"), 120)}
    {rise("#fp-n", T("The argument hadn't"))}
""")
for w in ("anti-competitive", "unjustified", "illegal"): A.fx("pop", A.T("In 2015", w), 0.35)

quote("a3misson", "His lawyer · Luc Misson", "Players are free, “but they are no less merchandise that agents trade to the highest bidder.”", ("Players might finally",), "Luc Misson · via AFP, 16 Dec 2015")

# --- paradox
c = "a3para"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #pa-k{{left:140px;top:150px;color:{R}}}
    #pa-l{{left:140px;top:230px;width:780px}} #pa-r{{left:1000px;top:230px;width:780px}}
    #root .pa-h{{font-family:'League Gothic';font-size:120px;text-transform:uppercase;line-height:.9}}
    #root .pa-t{{font-family:'IBM Plex Mono';font-weight:700;font-size:46px;line-height:1.45;margin-top:26px;color:{INK}}}
    #pa-div{{left:955px;top:230px;width:6px;height:620px;background:{INK}}}
""", f"""
    <div class="cam" id="pa-cam">
    <div id="pa-k" class="a kick">The paradox</div>
    <div id="pa-l" class="a"><div class="pa-h" style="color:#1f7a3a">Bosman was right</div><div class="pa-t" id="pa-lt">Legally. Morally.<br>Players should own their careers.</div></div>
    <div id="pa-div" class="a"></div>
    <div id="pa-r" class="a"><div class="pa-h" style="color:{R}">Who it rewarded</div><div class="pa-t" id="pa-rt">Players who were already valuable.<br>And the people who knew how to sell them.</div></div>
    </div>
""", f"""
    {push("#pa-cam", d, 1, 1.04)}
    {blur("#pa-k", 0.1)}
    {rise("#pa-l", T("That's the paradox", "Bosman"))}
    {grow("#pa-div", T("But a system"), 0.5, "Y", "50% 0%")}
    {rise("#pa-r", T("But a system", "rewarded"))}
""")

# --- FREER ≠ FAIRER
c = "a3end"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #en-row{{left:0;width:{W}px;top:360px;display:flex;justify-content:center;align-items:center;gap:60px}}
    #root .en-w{{font-family:'League Gothic';font-size:300px;line-height:1;text-transform:uppercase}}
    #en-k{{left:0;width:{W}px;top:270px;text-align:center;color:rgba(245,245,240,.55)}}
    #en-s{{left:0;width:{W}px;top:760px;text-align:center;font-size:90px;color:{WH}}}
""", f"""
    <div class="dark"></div>
    <div class="cam" id="en-cam">
    <div id="en-k" class="a kick">Football after 1995</div>
    <div id="en-row" class="a"><div class="en-w" id="en1" style="color:{Y}">Freer</div><div class="en-w" id="en2" style="color:{R}">≠</div><div class="en-w" id="en3" style="color:{WH}">Fairer</div></div>
    <div id="en-s" class="a lg">And that isn't the same thing.</div>
    </div>
""", f"""
    {push("#en-cam", d, 1.08, 1)}
    {blur("#en-k", 0.1)}
    {rise("#en3", T("Football didn't", "fairer"))}
    {rise("#en1", T("Football didn't", "freer"))}
    tl.fromTo("#en2", {{ opacity: 0, scale: 2 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "power4.in" }}, {T("And that isn't", "same"):.3f});
    {blur("#en-s", T("And that isn't"), 0.6)}
""", bg="dark")
A.fx("impact-bass-2", A.T("And that isn't", "same") + 0.25, 0.4)

# --- Napoli teaser
c = "o_nap"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #np-k{{left:140px;top:130px;color:{Y}}}
    #np-h{{left:140px;top:180px;font-size:130px;color:{WH}}}
    #root .np-c{{top:400px;width:760px;height:380px;padding:40px 46px}}
    #root .np-c .kick{{font-size:28px}} #root .np-c .lg{{font-size:150px;margin-top:20px}}
    #np-ar{{left:925px;top:530px;font-family:'League Gothic';font-size:140px;color:{WH}}}
    #np-d{{left:140px;top:860px;font-size:64px;padding:12px 26px 4px;background:{Y};color:{BK}}}
""", f"""
    <div class="dark"></div>
    <div class="cam" id="np-cam">
    <div id="np-k" class="a kick">Next on Offside Stories</div>
    <div id="np-h" class="a lg">A club that broke itself</div>
    <div id="np1" class="a np-c" style="left:140px;background:{R};color:{WH}"><div class="kick">2004 · Napoli</div><div class="lg">Bankrupt</div></div>
    <div id="np-ar" class="a">→</div>
    <div id="np2" class="a np-c" style="left:1020px;background:#1d6fd1;color:{WH}"><div class="kick">2023 · Napoli</div><div class="lg">Champions</div></div>
    <div id="np-d" class="chip">Out 27 December</div>
    </div>
""", f"""
    {push("#np-cam", d, 1, 1.05)}
    {blur("#np-k", 0.1)} {rise("#np-h", T("Bosman broke one", "club"))}
    {slap("#np1", T("In 2004", "bankrupt"), -1)} {fade("#np-ar", T("In 2004", "Nineteen"))}
    {slap("#np2", T("In 2004", "champions"), 1)}
    {slap("#np-d", T("That's the next", "twenty-seventh"), -2)}
""", bg="dark")
A.fx("impact-bass-1", A.T("In 2004", "bankrupt") + 0.1, 0.35); A.fx("impact-bass-2", A.T("In 2004", "champions") + 0.1, 0.4)

# --- CTA
c = "o_cta"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #ct-q{{left:0;width:{W}px;top:300px;text-align:center;font-size:140px;color:{INK}}}
    #ct-c{{left:0;width:{W}px;top:500px;text-align:center;font-size:44px;color:{GR};font-family:'IBM Plex Mono';font-weight:700}}
    #ct-s{{left:760px;top:680px;font-size:80px;padding:16px 40px 6px;background:{R};color:{WH}}}
""", f"""
    <div class="cam" id="ct-cam">
    <div id="ct-q" class="a lg">Which other ruling changed football?</div>
    <div id="ct-c" class="a">Tell me in the comments 👇</div>
    <div id="ct-s" class="chip">Subscribe</div>
    </div>
""", f"""
    {push("#ct-cam", d, 1, 1.04)}
    {rise("#ct-q", 0.1)} {fade("#ct-c", T("Which other", "Tell"))}
    {slap("#ct-s", T("Which other", "Subscribe"), 0)}
""")
A.fx("pop", A.T("Which other", "Subscribe"), 0.45)

write_project(A, "act3")
