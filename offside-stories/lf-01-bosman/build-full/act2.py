from common import *
A = Act(2)
def lo(cid, t): return round(t - A.B[cid][0], 3)

# --- chapter + verdict (courtroom collage)
c = "a2card"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #v-bg{{inset:0;background:url(assets/img/court.jpg) center/cover;filter:grayscale(1) brightness(.32) contrast(1.1)}}
    #v-k{{left:160px;top:200px;color:rgba(245,245,240,.6)}}
    #v-n{{left:150px;top:230px;font-size:330px;color:{Y}}}
    #v-t{{left:150px;top:560px;font-size:150px;color:{WH}}}
    #v-doc{{left:1080px;top:140px;width:700px;height:780px;padding:50px 56px;transform:rotate(2deg)}}
    #v-doc .kick{{font-size:28px;color:{GR}}} #v-doc .lg{{font-size:96px;margin-top:14px}} #v-doc .tw{{font-size:30px;line-height:1.6;margin-top:24px}}
    #v-doc .ln{{height:14px;background:rgba(27,26,23,.18);margin-top:18px}}
    #v-won{{left:1180px;top:700px;font-size:120px}}
    #v-cred{{color:rgba(245,245,240,.75);background:rgba(0,0,0,.5)}}
""", f"""
    <div id="v-bg" class="a"></div>
    <div class="cam" id="v-cam">
    <div id="v-k" class="a kick">Chapter</div>
    <div id="v-n" class="a lg">02</div>
    <div id="v-t" class="a lg">15 December 1995</div>
    <div id="v-doc" class="doc"><div class="kick">Judgment of the Court · Luxembourg</div><div class="lg">Case C-415/93</div>
      <div class="tw">Union royale belge des sociétés de football association ASBL v Jean-Marc Bosman</div>
      <div class="ln"></div><div class="ln" style="width:80%"></div><div class="ln"></div><div class="ln" style="width:60%"></div></div>
    <div id="v-won" class="stamp">Bosman wins</div>
    <div id="v-cred" class="cred">Grand courtroom, CJEU · Cédric Puisney, CC BY 2.0</div>
    </div>
""", f"""
    tl.fromTo("#v-bg", {{ scale: 1.12 }}, {{ scale: 1, duration: {d}, ease: "none" }}, 0);
    {push("#v-cam", d, 1, 1.04)}
    {blur("#v-k", 0.1)}
    tl.fromTo("#v-n", {{ opacity: 0, x: -120 }}, {{ opacity: 1, x: 0, duration: 0.5, ease: "expo.out" }}, 0.15);
    {rise("#v-t", T("On the fifteenth", "December"))}
    tl.fromTo("#v-doc", {{ opacity: 0, y: 700, rotation: 10 }}, {{ opacity: 1, y: 0, rotation: 2, duration: 0.6, ease: "power3.out" }}, {T("On the fifteenth", "verdict"):.3f});
    {stamp("#v-won", T("Bosman won", "won"), -7)}
""", bg="none")
A.fx("whoosh-cinematic", 0.0, 0.4); A.fx("whoosh", A.T("On the fifteenth", "verdict"), 0.35); A.fx("impact-bass-2", A.T("Bosman won", "won") + 0.1, 0.5)

# --- the two rulings
c = "a2two"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #t-k{{left:140px;top:120px;color:{R}}}
    #root .t-b{{top:200px;width:800px;height:640px;background:#F7F2E4;box-shadow:0 18px 40px rgba(0,0,0,.25);padding:40px 46px}}
    #root .t-b .lg{{font-size:180px;color:{Y};-webkit-text-stroke:3px {INK}}}
    #root .t-b .h{{font-family:'League Gothic';font-size:84px;text-transform:uppercase;line-height:.95;margin-top:10px}}
    #root .t-b .tw{{font-size:30px;line-height:1.5;margin-top:24px}}
    #t-s1{{left:300px;top:720px;font-size:90px}}
    #t-s2{{left:1180px;top:720px;font-size:90px}}
    #t-x{{left:1080px;top:560px;width:620px;height:10px;background:{R}}}
""", f"""
    <div class="cam" id="t-cam">
    <div id="t-k" class="a kick">The ruling · two points</div>
    <div id="t1" class="a t-b" style="left:120px;transform:rotate(-1.5deg)"><div class="lg">1</div><div class="h">Contract over?<br>Move for free.</div><div class="tw">Within the EU · no transfer fee ·<br>no permission from the old club</div></div>
    <div id="t2" class="a t-b" style="left:1000px;transform:rotate(1.5deg)"><div class="lg">2</div><div class="h">No quotas on<br>EU players.</div><div class="tw" id="t2t">"3 foreign players max"</div></div>
    <div id="t-x" class="a"></div>
    <div id="t-s1" class="stamp">Free at contract end</div>
    <div id="t-s2" class="stamp">No EU quotas</div>
    </div>
""", f"""
    {push("#t-cam", d, 1, 1.04)}
    {blur("#t-k", 0.1)}
    {slap("#t1", T("First:"), -1.5)} {stamp("#t-s1", T("No transfer fee", "permission"), -6)}
    {slap("#t2", T("Second:"), 1.5)}
    {strike("#t-x", T("The three-foreigner", "dead"))}
    {stamp("#t-s2", T("The three-foreigner", "dead"), 5)}
""")
A.fx("whoosh", A.T("First:"), 0.3); A.fx("impact-bass-1", A.T("No transfer fee", "permission") + 0.1, 0.35); A.fx("whoosh", A.T("Second:"), 0.3); A.fx("impact-bass-1", A.T("The three-foreigner", "dead") + 0.1, 0.35)

# --- padlock breaks
c = "a2lock"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #k-lock{{left:810px;top:220px;width:300px;height:360px;color:{Y};filter:drop-shadow(0 20px 40px rgba(0,0,0,.5))}}
    #k-t1{{left:0;width:{W}px;top:660px;text-align:center;font-size:90px;color:rgba(245,245,240,.8)}}
    #k-t2{{left:0;width:{W}px;top:780px;text-align:center;font-size:150px;color:{WH}}}
""", f"""
    <div class="dark"></div>
    <div class="cam" id="k-cam">
    <div id="k-lock" class="a">{LOCK}</div>
    <div id="k-t1" class="a lg">A few months to understand it.</div>
    <div id="k-t2" class="a lg">Then all at once.</div>
    </div>
""", f"""
    {push("#k-cam", d, 1, 1.1)}
    {pop("#k-lock", 0.2)}
    {blur("#k-t1", T("It took clubs", "few"))}
    tl.fromTo("#k-lock .sh", {{ y: 0, rotation: 0 }}, {{ y: -60, rotation: 25, transformOrigin: "100% 100%", duration: 0.25, ease: "back.out(3)" }}, {T("Then it hit", "once"):.3f});
    tl.fromTo("#k-lock", {{ x: 0 }}, {{ x: 10, duration: 0.04, yoyo: true, repeat: 5 }}, {T("Then it hit", "once"):.3f});
    {rise("#k-t2", T("Then it hit", "hit"), 0.4)}
""", bg="dark")
A.fx("click-soft", A.T("Then it hit", "once"), 0.9); A.fx("impact-bass-2", A.T("Then it hit", "once"), 0.45)

# --- Ajax model
c = "a2ajax"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #j-ph{{left:110px;top:150px;width:860px;height:600px;transform:rotate(-2.5deg)}}
    #j-k{{left:1060px;top:140px;color:{R}}}
    #j-h{{left:1050px;top:190px;font-size:112px;color:{INK}}}
    #j-cup{{left:1060px;top:470px;font-size:62px;padding:12px 26px 4px;background:{BK};color:{Y}}}
    #j-flow{{left:1060px;top:620px;display:flex;flex-direction:column;gap:16px}}
    #root .j-f{{font-family:'League Gothic';font-size:66px;text-transform:uppercase;color:{INK};line-height:1;display:flex;gap:18px;align-items:center}}
    #root .j-f b{{font-weight:400;color:{R}}}
    #j-cas{{left:160px;top:780px;font-size:96px}}
""", f"""
    <div class="cam" id="j-cam">
    <div id="j-ph" class="card bw torn"><img src="assets/img/ajax.jpg" alt=""></div>
    <div class="tape" style="left:460px;top:130px;transform:rotate(4deg)"></div>
    <div id="j-k" class="a kick">Amsterdam · May 1995</div>
    <div id="j-h" class="a lg">Ajax:<br>champions of Europe</div>
    <div id="j-cup" class="chip">Built on their own academy</div>
    <div id="j-flow" class="a"><div class="j-f" id="jf1"><b>1</b> Develop players cheaply</div><div class="j-f" id="jf2"><b>2</b> Sell them for big fees</div></div>
    <div id="j-cas" class="stamp">First casualty</div>
    <div class="cred">Ajax, 1980s (archive) · Anefo / Nationaal Archief, CC0</div>
    </div>
""", f"""
    {push("#j-cam", d, 1, 1.05, 20)}
    {slap("#j-ph", 0.1, -2.5, -10)}
    {stamp("#j-cas", T("Ajax were the first", "casualty"), -6)}
    {blur("#j-k", T("In May 1995"))} {rise("#j-h", T("In May 1995", "champions"))}
    {slap("#j-cup", T("In May 1995", "academy"), -1.5)}
    {slide("#jf1", T("That was the business", "Develop"), 80)} {slide("#jf2", T("That was the business", "cheaply"), 80)}
""")
A.fx("impact-bass-1", A.T("Ajax were the first", "casualty") + 0.1, 0.35); A.fx("pop", A.T("In May 1995", "academy"), 0.4)

def route(c, frm, to, kicker, who, line_cue, fee_cue, extra_css="", extra_body="", extra_js=""):
    d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
    A.add(c, f"""
    #{c}-k{{left:140px;top:130px;color:{R}}}
    #{c}-h{{left:140px;top:180px;font-size:150px;color:{INK}}}
    #{c}-a, #{c}-b{{top:470px;width:560px;height:220px;background:#F7F2E4;box-shadow:0 18px 40px rgba(0,0,0,.25);padding:34px 40px}}
    #{c}-a .lg, #{c}-b .lg{{font-size:96px;color:{INK}}} #{c}-a .kick, #{c}-b .kick{{font-size:28px;color:{GR}}}
    #{c}-ln{{left:720px;top:575px;width:480px;height:12px;background:{INK}}}
    #{c}-ar{{left:1170px;top:548px;width:0;height:0;border-left:56px solid {INK};border-top:33px solid transparent;border-bottom:33px solid transparent}}
    #{c}-fee{{left:790px;top:330px;font-size:100px}}
    {extra_css}
""", f"""
    <div class="cam" id="{c}-cam">
    <div id="{c}-k" class="a kick">{kicker}</div>
    <div id="{c}-h" class="a lg">{who}</div>
    <div id="{c}-a" class="a" style="left:140px;transform:rotate(-1.5deg)"><div class="kick">From</div><div class="lg">{frm}</div></div>
    <div id="{c}-ln" class="a"></div><div id="{c}-ar" class="a"></div>
    <div id="{c}-b" class="a" style="left:1240px;transform:rotate(1.5deg)"><div class="kick">To</div><div class="lg">{to}</div></div>
    <div id="{c}-fee" class="stamp">Fee: 0</div>
    {extra_body}
    </div>
""", f"""
    {push(f"#{c}-cam", d, 1, 1.05)}
    {blur(f"#{c}-k", 0.1)} {rise(f"#{c}-h", T(*line_cue))}
    {slap(f"#{c}-a", T(*line_cue) + 0.3, -1.5)}
    {grow(f"#{c}-ln", T(*line_cue) + 0.7, 0.6)} {fade(f"#{c}-ar", T(*line_cue) + 1.2, 0.2)}
    {slap(f"#{c}-b", T(*line_cue) + 1.2, 1.5)}
    {stamp(f"#{c}-fee", T(*fee_cue), -6)}
    {extra_js}
""")
    A.fx("whoosh", A.T(*line_cue) + 0.7, 0.35); A.fx("impact-bass-1", A.T(*fee_cue) + 0.1, 0.35)

c = "a2davids"; T2 = lambda *a, **k: lo(c, A.T(*a, **k))
route(c, "Ajax", "AC Milan", "1996 · Europe's first high-profile Bosman", "Edgar Davids", ("Bosman broke that model", "Davids"), ("Bosman broke that model", "free"),
      f"#dv-n{{left:140px;top:820px;font-size:90px;color:{R}}}", '<div id="dv-n" class="a lg">Ajax built him. Ajax got nothing.</div>',
      rise("#dv-n", T2("Ajax had built")))

c = "a2kane"; T2 = lambda *a, **k: lo(c, A.T(*a, **k))
route(c, "Aberdeen", "Viking (NOR)", "1996 · The first British Bosman", "Paul Kane", ("The same year", "Kane"), ("The first British", "move"),
      f"#kn-n{{left:1240px;top:780px;font-size:80px;color:{GR}}} #kn-n2{{left:1240px;top:860px;font-size:80px;color:{R}}}",
      '<div id="kn-n" class="a lg">Nobody noticed.</div><div id="kn-n2" class="a lg">3 years later: everybody.</div>',
      blur("#kn-n", T2("The first British", "Nobody")) + "\n    " + rise("#kn-n2", T2("The first British", "Three")))

# --- McManaman buckets
c = "a2macca"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #mc-k{{left:140px;top:120px;color:{R}}}
    #mc-h{{left:140px;top:170px;font-size:130px;color:{INK}}}
    #mc-r{{left:140px;top:300px;font-size:52px;color:{GR}}}
    #root .bk{{top:460px;width:420px;height:420px;border:10px solid {INK};border-top:none;overflow:hidden}}
    #root .bk .fill{{position:absolute;left:0;right:0;bottom:0;height:100%;transform-origin:50% 100%}}
    #root .bl{{top:900px;width:420px;text-align:center;font-family:'League Gothic';font-size:64px;text-transform:uppercase;color:{INK}}}
    #mc-pour{{left:760px;top:560px;font-family:'League Gothic';font-size:160px;color:{Y};-webkit-text-stroke:3px {INK}}}
    #mc-tag{{left:1050px;top:300px;font-size:52px;padding:12px 24px 4px;background:{BK};color:{Y}}}
    #mc-s{{}}
""", f"""
    <div class="cam" id="mc-cam">
    <div id="mc-k" class="a kick">1999 · Liverpool → Real Madrid · free</div>
    <div id="mc-h" class="a lg">Steve McManaman</div>
    <div id="mc-b1" class="a bk" style="left:300px"><div id="mc-f1" class="fill" style="background:{GR}"></div></div><div class="a bl" style="left:300px">Transfer fee</div>
    <div id="mc-pour" class="a">→</div>
    <div id="mc-b2" class="a bk" style="left:1200px"><div id="mc-f2" class="fill" style="background:{Y}"></div></div><div class="a bl" style="left:1200px">His wages</div>
    <div id="mc-tag" class="chip">Highest-paid British player (at the time)</div>
    <div class="src">Wikipedia, citing The Observer (2001) and BBC</div>
    </div>
""", f"""
    {push("#mc-cam", d, 1, 1.04)}
    {blur("#mc-k", 0.1)} {rise("#mc-h", T("In 1999", "McManaman"))}
    {fade("#mc-b1, #mc-b2", T("In 1999", "Real"))}
    tl.set("#mc-f2", {{ scaleY: 0 }}, 0);
    tl.fromTo("#mc-f1", {{ scaleY: 1 }}, {{ scaleY: 0, duration: 1.4, ease: "power2.inOut" }}, {T("Because Madrid", "money"):.3f});
    tl.to("#mc-f2", {{ scaleY: 1, duration: 1.4, ease: "power2.inOut" }}, {T("Because Madrid", "money"):.3f});
    {pop("#mc-pour", T("Because Madrid", "money"))}
    {slap("#mc-tag", T("He became", "highest-paid"), -1.5)}
""")
A.fx("riser", A.T("Because Madrid", "money") - 0.4, 0.15); A.fx("impact-bass-1", A.T("He became", "highest-paid") + 0.1, 0.3)

# --- dictionary card
c = "a2phrase"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #ph-card{{left:300px;top:200px;width:1320px;height:620px;background:#F7F2E4;box-shadow:0 30px 70px rgba(0,0,0,.3);padding:70px 90px}}
    #ph-w{{font-family:'EB Garamond';font-weight:700;font-size:130px;color:{INK}}}
    #ph-p{{font-family:'EB Garamond';font-style:italic;font-size:44px;color:{GR};margin-top:4px}}
    #ph-d{{font-family:'EB Garamond';font-size:56px;line-height:1.35;color:{INK};margin-top:40px}}
    #ph-hl{{background:linear-gradient({Y},{Y}) no-repeat 0 85%/0% 55%}}
""", f"""
    <div class="cam" id="ph-cam">
    <div id="ph-card" class="a"><div id="ph-w">doing a Bosman</div><div id="ph-p">/ˈduːɪŋ ə ˈbɒzmən/ · verb phrase · football</div>
    <div id="ph-d">Running down your contract so you can leave for free, and <span id="ph-hl">the transfer fee becomes your salary.</span></div></div>
    </div>
""", f"""
    {push("#ph-cam", d, 1, 1.06)}
    {rise("#ph-card", 0.1)}
    {typed("ph-w", "doing a Bosman", T("Players learned", "Doing"), d, 18)}
    {fade("#ph-p", T("Players learned", "Bosman"))} {fade("#ph-d", T("Run down your"))}
    tl.to("#ph-hl", {{ backgroundSize: "100% 55%", duration: 0.8, ease: "power2.out" }}, {T("Run down your", "transfer"):.3f});
""")
A.fx("typing", A.T("Players learned", "Doing"), 0.3)

# --- Chelsea team sheet
c = "a2chelsea"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
shirts = "".join(f'<div class="sh" id="sh{k}"><div class="n">{k+1}</div><div class="f">Non-British</div></div>' for k in range(11))
A.add(c, f"""
    #ch-k{{left:140px;top:110px;color:{Y}}}
    #ch-h{{left:140px;top:160px;font-size:120px;color:{WH}}}
    #ch-g{{left:140px;top:340px;width:1640px;display:grid;grid-template-columns:repeat(6,1fr);gap:22px}}
    #root .sh{{height:230px;background:#1d1d1d;border:3px solid #333;padding:20px;display:flex;flex-direction:column;justify-content:space-between}}
    #root .sh .n{{font-family:'League Gothic';font-size:90px;color:{WH}}} #root .sh .f{{font-family:'IBM Plex Mono';font-weight:700;font-size:28px;color:{Y}}}
    #ch-z{{left:1340px;top:90px;width:440px;height:230px;background:{Y};color:{BK};padding:20px 28px}}
    #ch-z .lg{{font-size:150px}} #ch-z .kick{{font-size:28px}}
    #ch-f{{left:140px;top:900px;font-size:70px;color:{WH}}}
""", f"""
    <div class="dark"></div>
    <div class="cam" id="ch-cam">
    <div id="ch-k" class="a kick">26 Dec 1999 · Southampton 1–2 Chelsea</div>
    <div id="ch-h" class="a lg">Chelsea starting XI</div>
    <div id="ch-g" class="a">{shirts}</div>
    <div id="ch-z" class="a"><div class="kick">British players</div><div class="lg">0</div></div>
    <div id="ch-f" class="a lg">A first in English football</div>
    <div class="dsrc">Source: chelseafc.com · Sky Sports line-ups</div>
    </div>
""", f"""
    {push("#ch-cam", d, 1.04, 1)}
    {blur("#ch-k", T("On Boxing Day"))} {rise("#ch-h", T("On Boxing Day", "Chelsea"))}
    tl.fromTo(".sh", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.3, stagger: 0.12, ease: "power2.out" }}, {T("On Boxing Day", "starting"):.3f});
    {slap("#ch-z", T("On Boxing Day", "single"), -2)}
    {rise("#ch-f", T("The first time"))}
""", bg="dark")
A.fx("impact-bass-1", A.T("On Boxing Day", "single") + 0.1, 0.4)

# --- 23% -> 71%
c = "a2chart"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #cc-k{{left:140px;top:120px;color:{R}}}
    #cc-h{{left:140px;top:170px;font-size:110px;color:{INK}}}
    #cc-base{{left:300px;top:900px;width:1320px;height:6px;background:{INK}}}
    #cc-b1{{left:420px;top:320px;width:360px;height:580px;background:{GR};transform-origin:50% 100%}}
    #cc-b2{{left:1140px;top:320px;width:360px;height:580px;background:{R};transform-origin:50% 100%}}
    #root .cc-v{{width:360px;text-align:center;font-family:'League Gothic';font-size:150px;color:{INK}}}
    #root .cc-y{{top:920px;width:360px;text-align:center;font-family:'League Gothic';font-size:70px;color:{INK}}}
""", f"""
    <div class="cam" id="cc-cam">
    <div id="cc-k" class="a kick">Foreign players · Europe's top five leagues</div>
    <div id="cc-h" class="a lg">Talent left home</div>
    <div id="cc-base" class="a"></div>
    <div id="cc-b1" class="a"></div><div id="cc-v1" class="a cc-v" style="left:420px;top:{900-580*0.23-170}px"><span id="cc-n1">0</span>%</div>
    <div id="cc-b2" class="a"></div><div id="cc-v2" class="a cc-v" style="left:1140px;top:{900-580*0.71-170}px"><span id="cc-n2">0</span>%</div>
    <div class="a cc-y" style="left:420px">1990</div><div class="a cc-y" style="left:1140px">2025</div>
    <div class="src">Study cited in Wikipedia, "Bosman ruling" (2026)</div>
    </div>
""", f"""
    {push("#cc-cam", d, 1, 1.04)}
    {blur("#cc-k", 0.1)} {rise("#cc-h", 0.3)}
    tl.fromTo("#cc-b1", {{ scaleY: 0 }}, {{ scaleY: 0.23, duration: 0.8, ease: "power3.out" }}, {T("One study", "twenty-three"):.3f});
    {fade("#cc-v1", T("One study", "twenty-three"))} {count("cc-n1", 0, 23, T("One study", "twenty-three"), 0.8, d, "{}")}
    tl.fromTo("#cc-b2", {{ scaleY: 0 }}, {{ scaleY: 0.71, duration: 1.2, ease: "power3.out" }}, {T("By 2025", "seventy-one") - 0.5:.3f});
    {fade("#cc-v2", T("By 2025", "seventy-one") - 0.5)} {count("cc-n2", 0, 71, T("By 2025", "seventy-one") - 0.5, 1.2, d, "{}")}
""")
A.fx("riser", A.T("By 2025") - 1.2, 0.15); A.fx("impact-bass-1", A.T("By 2025", "seventy-one") + 0.6, 0.35)

# --- contract timeline + agent
c = "a2agent"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #ag-h{{left:140px;top:110px;font-size:130px;color:{INK}}}
    #ag-bar{{left:140px;top:430px;width:1640px;height:90px;background:{INK}}}
    #ag-win{{left:1420px;top:400px;width:360px;height:150px;background:{Y};box-shadow:0 0 50px rgba(255,230,0,.8)}}
    #root .ag-t{{top:560px;font-family:'IBM Plex Mono';font-weight:700;font-size:28px;color:{INK}}}
    #ag-wl{{left:1420px;top:330px;font-family:'League Gothic';font-size:60px;text-transform:uppercase;color:{INK}}}
    #ag-q{{left:140px;top:640px;display:flex;gap:22px}}
    #ag-q .chip{{position:relative;font-size:58px;background:{BK};color:{WH}}}
    #ag-fig{{left:1500px;top:600px;width:160px;height:420px;color:{INK}}}
    #ag-lev{{left:140px;top:850px;font-size:120px;color:{R}}}
""", f"""
    <div class="cam" id="ag-cam">
    <div id="ag-h" class="a lg">Timing = money</div>
    <div id="ag-bar" class="a"></div>
    <div class="a ag-t" style="left:140px">Contract signed</div><div class="a ag-t" style="left:1600px">Expires</div>
    <div id="ag-win" class="a"></div><div id="ag-wl" class="a">Last 6 months</div>
    <div id="ag-q" class="a"><div class="chip" id="aq1">Renew?</div><div class="chip" id="aq2">Let it expire?</div><div class="chip" id="aq3">Which club?</div></div>
    <div id="ag-fig" class="fig">{SUIT}</div>
    <div id="ag-lev" class="a lg">Leverage = the agent's job</div>
    </div>
""", f"""
    {push("#ag-cam", d, 1, 1.05, -40)}
    {rise("#ag-h", T("And here's the part", "timing"))}
    {grow("#ag-bar", T("And here's the part", "valuable"), 1.0)}
    {pop("#aq1", T("When to renew", "renew"))} {pop("#aq2", T("When to renew", "expire"))} {pop("#aq3", T("When to renew", "Which"))}
    {grow("#ag-win", T("With six months", "six"), 0.4, "X", "100% 50%")} {fade("#ag-wl", T("With six months", "six"))}
    {slide("#ag-fig", T("That's leverage"), 160)}
    {rise("#ag-lev", T("That's leverage", "And"))}
""")
for w in ("renew", "expire", "Which"): A.fx("pop", A.T("When to renew", w), 0.35)
A.fx("sparkle", A.T("With six months", "six"), 0.3); A.fx("whoosh", A.T("That's leverage"), 0.3)

# --- money flow
c = "a2money"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #mf-src{{left:140px;top:380px;width:520px;height:300px;background:{INK};color:{WH};padding:36px 40px}}
    #mf-src .lg{{font-size:100px}} #mf-src .kick{{font-size:28px;color:rgba(245,245,240,.65)}}
    #mf-old{{left:180px;top:610px;width:440px;height:10px;background:{R}}}
    #root .mf-d{{left:1100px;width:680px;height:170px;background:#F7F2E4;box-shadow:0 18px 40px rgba(0,0,0,.25);padding:30px 36px;display:flex;align-items:center}}
    #root .mf-d .lg{{font-size:80px;color:{INK}}}
    #mf-lines{{left:0;top:0;width:{W}px;height:{H}px}}
    #mf-lines path{{fill:none;stroke:{Y};stroke-width:14;stroke-linecap:round;stroke-dasharray:2000}}
    #mf-t{{left:140px;top:880px;font-size:100px;color:{INK}}}
""", f"""
    <div class="cam" id="mf-cam">
    <svg id="mf-lines" class="a" viewBox="0 0 {W} {H}"><path pathLength="2000" d="M660 530 C 860 530, 900 290, 1100 290"/><path pathLength="2000" d="M660 530 C 860 530, 900 530, 1100 530"/><path pathLength="2000" d="M660 530 C 860 530, 900 770, 1100 770"/></svg>
    <div id="mf-src" class="a"><div class="kick">Before 1995</div><div class="lg">Transfer fees</div></div>
    <div id="mf-old" class="a"></div>
    <div id="mf1" class="a mf-d" style="top:205px"><div class="lg">Signing-on fees</div></div>
    <div id="mf2" class="a mf-d" style="top:445px"><div class="lg">Loyalty bonuses</div></div>
    <div id="mf3" class="a mf-d" style="top:685px"><div class="lg">Agent commissions</div></div>
    <div id="mf-t" class="a lg">It just changed hands.</div>
    </div>
""", f"""
    {push("#mf-cam", d, 1, 1.05)}
    {rise("#mf-src", 0.1)}
    tl.set("#mf-lines path", {{ strokeDashoffset: 2000 }}, 0);
    {draw("#mf-lines path", T("Signing-on", "Signing-on"), 0.8)}
    {slide("#mf1", T("Signing-on", "Signing-on"), 100)} {slide("#mf2", T("Signing-on", "loyalty"), 100)} {slide("#mf3", T("Signing-on", "agent"), 100)}
    {strike("#mf-old", T("Signing-on", "old"))}
    {rise("#mf-t", T("The money didn't", "changed"))}
""")
for w in ("Signing-on", "loyalty", "agent"): A.fx("whoosh", A.T("Signing-on", w), 0.25)

write_project(A, "act2")
