from common import *
A = Act(1)
def lo(cid, t): return round(t - A.B[cid][0], 3)

chapter(A, "a1card", "01", "The contract that wouldn't end", "Belgium · 1990", 0.9)

# --- how a transfer worked
c = "a1sys"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #s-doc{{left:140px;top:150px;width:640px;height:760px;padding:56px 60px;transform:rotate(-2deg)}}
    #s-doc .h{{font-family:'League Gothic';font-size:60px;text-transform:uppercase;border-bottom:4px solid {INK};padding-bottom:8px;margin-bottom:30px}}
    #s-doc .r{{font-size:30px;line-height:2;display:flex;gap:16px}} #s-doc .r b{{width:190px;color:{GR};font-family:Inter;font-size:28px;letter-spacing:.12em;text-transform:uppercase;padding-top:8px}}
    #s-exp{{left:360px;top:560px;font-size:96px}}
    #s-fig{{left:1240px;top:300px;width:200px;height:480px;color:{INK}}}
    #s-box{{left:1180px;top:270px;width:320px;height:540px;border:10px solid {R}}}
    #s-k{{left:1060px;top:180px;color:{INK}}}
    #s-fee{{left:1560px;top:420px;font-size:74px;background:{BK};color:{Y}}}
    #s-arr{{left:960px;top:840px;width:820px;font-size:64px;color:{INK}}}
    #s-own{{left:1000px;top:880px;font-size:120px;color:{R}}}
""", f"""
    <div class="cam" id="s-cam">
    <div id="s-doc" class="doc tw"><div class="h">Player contract</div>
      <div class="r"><b>Signed</b><span id="s1"></span></div><div class="r"><b>Ends</b><span id="s2"></span></div><div class="r"><b>Status</b><span id="s3"></span></div></div>
    <div id="s-exp" class="stamp">Expired</div>
    <div id="s-k" class="a kick">The player after his contract ends</div>
    <div id="s-fig" class="fig">{STAND}</div><div id="s-box" class="a"></div>
    <div id="s-fee" class="chip">Fee required</div>
    <div id="s-own" class="a lg">Club owns the career</div>
    </div>
""", f"""
    {push("#s-cam", d, 1, 1.05)}
    {rise("#s-doc", 0.2)}
    {typed("s1", "Yes", T("A player signed", "signed"), d)}
    {typed("s2", "End of season", T("When it ended", "ended"), d)}
    {typed("s3", "Free?", T("you'd think", "free"), d)}
    {stamp("#s-exp", T("He wasn't", "wasn't"), -8)}
    {blur("#s-k, #s-fig", T("His old club"))}
    {pop("#s-fee", T("His old club", "fee"))}
    {grow("#s-box", T("If nobody paid", "stuck"), 0.35, "Y", "50% 0%")}
    {rise("#s-own", T("In practice", "owned"))}
""")
A.fx("typing", A.T("A player signed"), 0.25); A.fx("impact-bass-1", A.T("He wasn't", "wasn't") + 0.1, 0.35); A.fx("pop", A.T("His old club", "fee"), 0.45); A.fx("click-soft", A.T("If nobody paid", "stuck"), 0.6)

# --- Eastham 1963
c = "a1east"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #e-k{{left:150px;top:140px;color:{R}}}
    #e-h{{left:140px;top:190px;font-size:150px;color:{INK}}}
    #e-line{{left:160px;top:560px;width:1600px;height:6px;background:{INK}}}
    #root .e-node{{top:520px;width:46px;height:46px;border-radius:50%;background:{INK}}}
    #root .e-lab{{top:600px;font-family:'League Gothic';font-size:64px;text-transform:uppercase;color:{INK};white-space:nowrap}}
    #root .e-sub{{top:672px;font-family:'IBM Plex Mono';font-weight:700;font-size:28px;color:{GR};white-space:nowrap}}
    #e-won{{left:1220px;top:380px;font-size:96px}}
    #e-eu{{left:140px;top:790px;width:1640px;height:200px;background:{BK};color:{WH};padding:30px 44px;display:flex;align-items:center;gap:40px}}
    #e-eu .lg{{font-size:80px;color:{Y}}} #e-eu span{{font-size:38px;line-height:1.3}}
""", f"""
    <div class="cam" id="e-cam">
    <div id="e-k" class="a kick">Precedent · England</div>
    <div id="e-h" class="a lg">Eastham v<br>Newcastle United</div>
    <div id="e-line" class="a"></div>
    <div id="e1" class="a e-node" style="left:300px"></div><div id="e1l" class="a e-lab" style="left:220px">Newcastle</div><div id="e1s" class="a e-sub" style="left:220px">refuse to let him leave</div>
    <div id="e2" class="a e-node" style="left:900px"></div><div id="e2l" class="a e-lab" style="left:820px">High Court</div><div id="e2s" class="a e-sub" style="left:820px">player v club</div>
    <div id="e3" class="a e-node" style="left:1500px;background:{R}"></div><div id="e3l" class="a e-lab" style="left:1420px">1963</div><div id="e3s" class="a e-sub" style="left:1420px">ruling for Eastham</div>
    <div id="e-won" class="stamp">Player wins</div>
    <div id="e-eu" class="a"><div class="lg">Rest of Europe</div><span>The club decides when a player goes,<br>and at what price.</span></div>
    </div>
""", f"""
    {push("#e-cam", d, 1, 1.05, 20)}
    {blur("#e-k", 0.2)} {rise("#e-h", T("In England", "Eastham"))}
    {grow("#e-line", T("In England", "Newcastle"), 1.6)}
    {pop("#e1, #e1l, #e1s", T("In England", "refused"))}
    {pop("#e2, #e2l, #e2s", T("In England", "court"))}
    {pop("#e3, #e3l, #e3s", T("In 1963"))}
    {stamp("#e-won", T("In 1963", "won"), -5)}
    {rise("#e-eu", T("But across most"))}
""")
A.fx("pop", A.T("In 1963"), 0.4); A.fx("impact-bass-1", A.T("In 1963", "won") + 0.1, 0.35); A.fx("whoosh", A.T("But across most"), 0.3)

# --- three foreign slots
c = "a1quota"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
slots = "".join(f'<div class="q-s" id="q{k}"><span>{k+1}</span></div>' for k in range(16))
A.add(c, f"""
    #q-k{{left:150px;top:120px;color:{Y}}}
    #q-h{{left:140px;top:170px;font-size:140px;color:{WH}}}
    #q-board{{left:150px;top:420px;width:1620px;display:grid;grid-template-columns:repeat(8,1fr);gap:22px}}
    #root .q-s{{height:200px;background:#1d1d1d;border:3px solid #333;display:flex;align-items:flex-end;padding:14px 18px;font-family:'League Gothic';font-size:54px;color:#7a7a7a}}
    #q-b{{left:150px;top:900px;font-size:40px;color:{WH};font-weight:600}}
""", f"""
    <div class="dark"></div>
    <div class="cam" id="q-cam">
    <div id="q-k" class="a kick">UEFA competitions · before 1995</div>
    <div id="q-h" class="a lg">Max. 3 foreign players</div>
    <div id="q-board" class="a">{slots}</div>
    <div id="q-b" class="a">Talent stayed largely at home.</div>
    </div>
""", f"""
    {push("#q-cam", d, 1.04, 1)}
    {blur("#q-k", 0.2)} {rise("#q-h", T("In UEFA", "three"))}
    tl.fromTo(".q-s", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, stagger: 0.04, ease: "power2.out" }}, {T("There was a second"):.3f});
    tl.to("#q0, #q1, #q2", {{ backgroundColor: "{Y}", color: "{BK}", borderColor: "{Y}", duration: 0.2, stagger: 0.25 }}, {T("In UEFA", "three"):.3f});
    tl.to("#q3,#q4,#q5,#q6,#q7,#q8,#q9,#q10,#q11,#q12,#q13,#q14,#q15", {{ opacity: 0.25, duration: 0.4 }}, {T("Clubs couldn't"):.3f});
    {rise("#q-b", T("Clubs couldn't", "Talent"))}
""", bg="dark")
for k in range(3): A.fx("pop", A.T("In UEFA", "three") + k * 0.25, 0.4)

# --- meet Bosman (player card, silhouette)
c = "a1meet"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #m-card{{left:200px;top:120px;width:560px;height:840px;background:{BK};border:12px solid {Y};transform:rotate(-3deg);overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.4)}}
    #m-fig{{left:120px;top:120px;width:300px;height:550px;color:#2a2a2a}}
    #m-q{{left:0;top:200px;width:536px;text-align:center;font-family:'League Gothic';font-size:300px;color:{Y};opacity:.9}}
    #m-nm{{left:0;bottom:0;width:536px;background:{Y};color:{BK};padding:18px 24px 6px;font-family:'League Gothic';font-size:76px;text-transform:uppercase;line-height:1}}
    #m-k{{left:880px;top:150px;color:{R}}}
    #m-rows{{left:880px;top:210px;width:900px}}
    #root .m-r{{display:flex;gap:26px;align-items:baseline;border-bottom:3px solid rgba(27,26,23,.2);padding:20px 0 12px}}
    #root .m-r b{{width:250px;font-family:Inter;font-weight:800;font-size:28px;letter-spacing:.14em;text-transform:uppercase;color:{GR}}}
    #root .m-r span{{font-family:'League Gothic';font-size:70px;text-transform:uppercase;color:{INK};line-height:1}}
    #m-tag{{left:880px;top:880px;font-size:56px;padding:12px 26px 4px;background:{BK};color:{WH}}}
""", f"""
    <div class="cam" id="m-cam">
    <div id="m-card" class="a"><div id="m-fig" class="fig">{STAND}</div><div id="m-q" class="a">?</div><div id="m-nm" class="a">J.-M. Bosman</div></div>
    <div id="m-k" class="a kick">Player file</div>
    <div id="m-rows" class="a">
      <div class="m-r" id="m1"><b>Born</b><span>Liège · 30 Oct 1964</span></div>
      <div class="m-r" id="m2"><b>Youth</b><span>Standard Liège</span></div>
      <div class="m-r" id="m3"><b>Belgium U21</b><span>Captain</span></div>
      <div class="m-r" id="m4"><b>1990</b><span>Belgian Cup · RFC Liège</span></div>
    </div>
    <div id="m-tag" class="chip">Good. Not a superstar.</div>
    </div>
""", f"""
    {push("#m-cam", d, 1, 1.05, -20)}
    tl.fromTo("#m-card", {{ opacity: 0, rotation: -14, y: 80 }}, {{ opacity: 1, rotation: -3, y: 0, duration: 0.5, ease: "back.out(1.4)" }}, {T("Now meet", "Jean-Marc"):.3f});
    {blur("#m-k", T("Now meet", "Born"))}
    {slide("#m1", T("Now meet", "Born"), 80)}
    {slide("#m2", T("He came through", "Standard"), 80)}
    {slide("#m3", T("He came through", "captained"), 80)}
    {slide("#m4", T("He came through", "won"), 80)}
    {slap("#m-tag", T("He was good", "Not"), -2)}
""")
A.fx("whoosh", A.T("Now meet", "Jean-Marc"), 0.35)
for w in ("captained", "won"): A.fx("pop", A.T("He came through", w), 0.35)

# --- pay cut
c = "a1cut"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #p-k{{left:150px;top:150px;color:{R}}}
    #p-h{{left:140px;top:200px;font-size:130px;color:{INK}}}
    #p-old{{left:150px;top:520px;height:120px;width:1500px;background:{INK}}}
    #p-new{{left:150px;top:700px;height:120px;width:1500px;background:{R}}}
    #root .p-l{{left:170px;font-family:'League Gothic';font-size:70px;color:{WH};text-transform:uppercase}}
    #p-pc{{left:1150px;top:610px;font-size:260px;color:{R}}}
    #p-src{{}}
""", f"""
    <div class="cam" id="p-cam">
    <div id="p-k" class="a kick">RFC Liège · new offer · 1990</div>
    <div id="p-h" class="a lg">Stay — for less</div>
    <div id="p-old" class="a"></div><div class="a p-l" style="top:540px">Old wage</div>
    <div id="p-new" class="a"></div><div id="p-nl" class="a p-l" style="top:720px">New offer</div>
    <div id="p-pc" class="a lg">−<span id="p-n">0</span>%</div>
    <div class="src">Pay cut of about 70% · Wall Street Journal (2014)</div>
    </div>
""", f"""
    {push("#p-cam", d, 1, 1.04)}
    {blur("#p-k", 0.1)} {rise("#p-h", T("his contract with Liège", "offered"))}
    {grow("#p-old", T("his contract with Liège", "contract"), 0.6)}
    {grow("#p-new", T("his contract with Liège", "offered"), 0.6)} {fade("#p-nl", T("his contract with Liège", "offered"))}
    tl.to("#p-new", {{ scaleX: 0.3, duration: 1.0, ease: "power2.inOut" }}, {T("his contract with Liège", "pay"):.3f});
    {pop("#p-pc", T("his contract with Liège", "pay"))}
    {count("p-n", 0, 70, T("his contract with Liège", "pay"), 1.0, d, "{}")}
""")
A.fx("riser", A.T("his contract with Liège", "pay") - 1.0, 0.18); A.fx("impact-bass-2", A.T("his contract with Liège", "seventy") , 0.35)

# --- Dunkerque blocked
c = "a1dunk"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #d-map{{left:120px;top:110px;width:1680px;height:860px;background:#e3dcc8;box-shadow:inset 0 0 0 3px rgba(27,26,23,.25)}}
    #d-sea{{left:120px;top:110px;width:560px;height:330px;background:#cfd6d2}}
    #d-border{{left:560px;top:110px;width:10px;height:860px;background:repeating-linear-gradient(180deg,{INK} 0 26px,transparent 26px 44px);transform:rotate(14deg);transform-origin:50% 0}}
    #root .d-city{{width:34px;height:34px;border-radius:50%;background:{INK};border:6px solid #e3dcc8;box-shadow:0 0 0 4px {INK}}}
    #root .d-lab{{font-family:'League Gothic';font-size:70px;text-transform:uppercase;color:{INK}}}
    #d-route{{left:0;top:0;width:{W}px;height:{H}px}}
    #d-route path{{fill:none;stroke:{R};stroke-width:12;stroke-linecap:round;stroke-dasharray:2000}}
    #d-tag{{left:780px;top:300px;background:{Y};padding:22px 30px 12px;transform:rotate(-6deg);box-shadow:0 16px 30px rgba(0,0,0,.3)}}
    #d-tag .lg{{font-size:110px;color:{BK};line-height:1}} #d-tag .tw{{font-size:30px;color:{BK};margin-top:14px}}
    #d-x{{left:830px;top:520px;font-family:'League Gothic';font-size:300px;color:{R};line-height:1}}
    #d-sus{{left:1250px;top:800px;font-size:110px}}
    #d-age{{left:180px;top:820px;font-size:64px;padding:12px 26px 4px;background:{BK};color:{WH}}}
    #d-fr{{left:200px;top:620px;font-family:Inter;font-weight:800;letter-spacing:.3em;font-size:28px;color:{GR}}}
    #d-be{{left:860px;top:860px;font-family:Inter;font-weight:800;letter-spacing:.3em;font-size:28px;color:{GR}}}
""", f"""
    <div class="cam" id="d-cam">
    <div id="d-map" class="a"></div><div id="d-sea" class="a"></div><div id="d-border" class="a"></div>
    <div id="d-fr" class="a">FRANCE</div><div id="d-be" class="a">BELGIUM</div>
    <svg id="d-route" class="a" viewBox="0 0 {W} {H}"><path pathLength="2000" d="M1500 640 C 1200 560, 820 520, 420 470"/></svg>
    <div class="a d-city" style="left:1484px;top:624px"></div><div class="a d-lab" style="left:1440px;top:540px">Liège</div>
    <div id="d-dk" class="a d-city" style="left:404px;top:454px"></div><div id="d-dkl" class="a d-lab" style="left:180px;top:510px">Dunkerque</div>
    <div id="d-tag" class="a"><div class="lg">£500,000</div><div class="tw">Up front · for an out-of-contract player</div></div>
    <div id="d-x" class="a">✕</div>
    <div id="d-sus" class="stamp">Suspended</div>
    <div id="d-age" class="chip">25 · Out of contract · Stuck</div>
    </div>
""", f"""
    {push("#d-cam", d, 1.02, 1.08, 40, 10)}
    tl.set("#d-route path", {{ strokeDashoffset: 2000 }}, 0);
    {pop("#d-dk, #d-dkl", T("He had an offer", "Dunkerque"))}
    {draw("#d-route path", T("He had an offer", "Dunkerque"), 1.2)}
    {slap("#d-tag", T("Around half", "half"), -6, -20)}
    tl.fromTo("#d-x", {{ opacity: 0, scale: 2 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "power4.in" }}, {T("Around half", "wouldn't"):.3f});
    {stamp("#d-sus", T("The move collapsed", "suspended"), -8)}
    {slap("#d-age", T("Bosman was twenty-five"), 0)}
""")
A.fx("whoosh", A.T("He had an offer", "Dunkerque"), 0.35); A.fx("key-press", A.T("Around half", "half"), 0.7); A.fx("impact-bass-1", A.T("Around half", "wouldn't") + 0.1, 0.35); A.fx("impact-bass-2", A.T("The move collapsed", "suspended") + 0.1, 0.4)

# --- lawyers + treaty
c = "a1law"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #l-h{{left:140px;top:110px;font-size:140px;color:{INK}}}
    #root .l-nc{{top:330px;width:560px;height:200px;background:#F7F2E4;box-shadow:0 18px 40px rgba(0,0,0,.25);padding:30px 36px}}
    #root .l-nc .kick{{font-size:28px;color:{GR}}} #root .l-nc .lg{{font-size:76px;color:{INK};margin-top:14px}}
    #l-tr{{left:140px;top:590px;width:1640px;padding:40px 50px;background:#F7F2E4;box-shadow:0 18px 40px rgba(0,0,0,.25)}}
    #l-tr .kick{{font-size:28px;color:{GR}}}
    #l-tr p{{font-family:'EB Garamond';font-size:52px;line-height:1.3;margin-top:16px;color:{INK}}}
    #l-hl{{background:linear-gradient({Y},{Y}) no-repeat 0 85%/0% 60%}}
    #l-eq{{left:140px;top:880px;display:flex;gap:28px;align-items:center}}
    #l-eq .chip{{position:relative}}
""", f"""
    <div class="cam" id="l-cam">
    <div id="l-h" class="a lg">Bosman goes to court</div>
    <div id="l1" class="a l-nc" style="left:140px"><div class="kick">Lawyer</div><div class="lg">Jean-Louis Dupont</div></div>
    <div id="l2" class="a l-nc" style="left:760px"><div class="kick">Lawyer</div><div class="lg">Luc Misson</div></div>
    <div id="l-tr" class="a"><div class="kick">European law · free movement</div><p>Workers are <span id="l-hl">free to move between member states</span> for a job.</p></div>
    <div id="l-eq" class="a"><div id="le1" class="chip" style="background:{BK};color:{WH}">Footballer</div><div id="le2" class="chip" style="background:{Y};color:{BK};box-shadow:none">=</div><div id="le3" class="chip" style="background:{BK};color:{WH}">Worker</div></div>
    </div>
""", f"""
    {push("#l-cam", d, 1, 1.04, -20)}
    {rise("#l-h", T("Most players", "Bosman"))}
    {slide("#l1", T("With two young", "Dupont"), -100)}
    {slide("#l2", T("With two young", "Misson"), -100)}
    {rise("#l-tr", T("Under European law"))}
    tl.to("#l-hl", {{ backgroundSize: "100% 60%", duration: 0.8, ease: "power2.out" }}, {T("Under European law", "free"):.3f});
    {pop("#le1", T("A footballer", "footballer"))} {pop("#le2", T("A footballer", "was"))} {pop("#le3", T("A footballer", "worker"))}
""")
A.fx("whoosh", A.T("With two young", "Dupont"), 0.3); A.fx("whoosh", A.T("With two young", "Misson"), 0.3); A.fx("pop", A.T("A footballer", "worker"), 0.45)

# --- court path (collage: ECJ photo)
c = "a1path"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #c-ph{{left:960px;top:120px;width:840px;height:600px;transform:rotate(2.5deg)}}
    #c-k{{left:140px;top:130px;color:{R}}}
    #c-steps{{left:140px;top:190px;display:flex;flex-direction:column;gap:30px}}
    #root .c-st{{position:relative;font-size:64px;border-width:6px;padding:12px 24px 2px}}
    #c-vs{{left:140px;top:800px;width:1660px;display:flex;align-items:center;gap:30px}}
    #c-vs .chip{{position:relative}}
    #c-vs .lg{{font-size:90px;color:{INK}}}
""", f"""
    <div class="cam" id="c-cam">
    <div id="c-ph" class="card torn"><img src="assets/img/ecj.jpg" alt=""></div>
    <div class="tape" style="left:1300px;top:100px;transform:rotate(-5deg)"></div>
    <div id="c-k" class="a kick">The case</div>
    <div id="c-steps" class="a">
      <div id="c1" class="stamp c-st" style="align-self:flex-start">Belgian courts</div>
      <div id="c2" class="stamp c-st" style="align-self:flex-start">1 Oct 1993 · Liège appeal court</div>
      <div id="c3" class="stamp c-st" style="align-self:flex-start;color:{INK};border-color:{INK}">Court of Justice · Luxembourg</div>
    </div>
    <div id="c-vs" class="a"><div class="chip" id="cv1" style="background:{BK};color:{WH}">Bosman</div><div class="lg" id="cv2">v</div><div class="chip" id="cv3" style="background:{R};color:{WH}">RFC Liège</div><div class="chip" id="cv4" style="background:{R};color:{WH}">Belgian FA</div><div class="chip" id="cv5" style="background:{R};color:{WH}">UEFA</div></div>
    <div class="cred" style="top:30px;bottom:auto">Court of Justice of the EU · Cédric Puisney, CC BY 2.0</div>
    </div>
""", f"""
    {push("#c-cam", d, 1, 1.06, -40)}
    {slap("#c-ph", T("On the first of October", "European"), 2.5, 10)}
    {blur("#c-k", 0.1)}
    {stamp("#c1", T("The case went", "Belgian"), -2, 1.4)}
    {stamp("#c2", T("On the first of October", "October"), 1, 1.4)}
    {stamp("#c3", T("On the first of October", "Luxembourg"), -1, 1.4)}
    {pop("#cv1, #cv2", T("Now Bosman", "Bosman"))} {pop("#cv3", T("Now Bosman", "club"))}
    {pop("#cv4", T("Now Bosman", "FA"))} {pop("#cv5", T("Now Bosman", "UEFA"))}
""")
for w in ("Belgian",): A.fx("key-press", A.T("The case went", w) + 0.12, 0.7)
A.fx("key-press", A.T("On the first of October", "October") + 0.12, 0.7); A.fx("impact-bass-1", A.T("On the first of October", "Luxembourg") + 0.12, 0.35)
A.fx("pop", A.T("Now Bosman", "FA"), 0.4); A.fx("pop", A.T("Now Bosman", "UEFA"), 0.4)

# --- career falls apart: map trail
c = "a1fall"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
A.add(c, f"""
    #f-h{{left:140px;top:110px;font-size:130px;color:{INK}}}
    #root .f-c{{top:360px;width:500px;height:420px;background:#F7F2E4;box-shadow:0 18px 40px rgba(0,0,0,.25);padding:30px 34px}}
    #root .f-c .kick{{font-size:28px;color:{GR}}} #root .f-c .lg{{font-size:84px;color:{INK};margin-top:16px;white-space:normal}} #root .f-c .tw{{font-size:28px;margin-top:20px;color:{INK}}}
    #f-liq{{left:150px;top:690px;font-size:74px}}
    #f-arr{{left:0;top:0;width:{W}px;height:{H}px}}
    #f-arr path{{fill:none;stroke:{INK};stroke-width:6;stroke-dasharray:2000}}
    #f-globe{{left:1010px;top:620px;width:120px;height:120px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#cfd6d2,#8aa3a0)}}
    #f-dot{{left:1066px;top:686px;width:16px;height:16px;border-radius:50%;background:{R}}}
    #f-low{{left:1350px;top:720px;font-size:70px;color:{R};border-color:{R}}}
""", f"""
    <div class="cam" id="f-cam">
    <div id="f-h" class="a lg">Meanwhile, his career…</div>
    <div id="f1" class="a f-c" style="left:120px;transform:rotate(-2deg)"><div class="kick">Dec 1990 · France D2</div><div class="lg">Saint-Quentin</div></div>
    <div id="f-liq" class="stamp">Liquidated</div>
    <div id="f2" class="a f-c" style="left:710px;transform:rotate(1.5deg)"><div class="kick">1992 · Indian Ocean</div><div class="lg">Saint-Denis, Réunion</div></div>
    <div id="f-globe" class="a"></div><div id="f-dot" class="a"></div>
    <div id="f3" class="a f-c" style="left:1300px;transform:rotate(-1deg)"><div class="kick">1993 · Belgium</div><div class="lg">Third division</div><div class="tw">Olympic Charleroi</div></div>
    <div id="f-low" class="stamp">↓ Going down</div>
    </div>
""", f"""
    {push("#f-cam", d, 1, 1.05, -30)}
    {rise("#f-h", 0.1)}
    {slap("#f1", T("Meanwhile", "Saint-Quentin"), -2)}
    {stamp("#f-liq", T("Within months", "liquidation"), -10)}
    {slap("#f2", T("He went to Réunion", "Réunion"), 1.5)}
    {pop("#f-globe, #f-dot", T("He went to Réunion", "Indian"))}
    tl.fromTo("#f-dot", {{ scale: 1 }}, {{ scale: 1.8, duration: 0.5, yoyo: true, repeat: 5 }}, {T("He went to Réunion", "Indian") + 0.4:.3f});
    {slap("#f3", T("Then back to Belgium"), -1)}
    {stamp("#f-low", T("Then back to Belgium", "third"), -4)}
""")
A.fx("whoosh", A.T("Meanwhile", "Saint-Quentin"), 0.3); A.fx("impact-bass-1", A.T("Within months", "liquidation") + 0.1, 0.35); A.fx("whoosh", A.T("He went to Réunion", "Réunion"), 0.3); A.fx("whoosh", A.T("Then back to Belgium"), 0.3)

# --- empty stands
c = "a1empty"; d = A.B[c][1]; T = lambda *a, **k: lo(c, A.T(*a, **k))
seats = "".join(f'<div class="e-s{" on" if k in (37, 118, 203) else ""}"></div>' for k in range(240))
A.add(c, f"""
    #x-st{{left:160px;top:120px;width:1600px;display:grid;grid-template-columns:repeat(30,1fr);gap:10px;transform:perspective(900px) rotateX(28deg);transform-origin:50% 0}}
    #root .e-s{{height:38px;background:#1b1b1b;border-radius:6px 6px 2px 2px}}
    #root .e-s.on{{background:{Y}}}
    #x-fig{{left:900px;top:470px;width:110px;height:300px;color:#000;filter:drop-shadow(0 0 24px rgba(245,245,240,.4))}}
    #x-pitch{{left:-100px;top:760px;width:2120px;height:400px;background:linear-gradient(#0b2a17,#06180d)}}
    #x-t1{{left:0;width:{W}px;top:800px;text-align:center;font-size:110px;color:{WH}}}
    #x-t2{{left:0;width:{W}px;top:920px;text-align:center;font-size:110px;color:{Y}}}
    #x-q{{left:0;width:{W}px;top:860px;text-align:center;font-size:40px;color:rgba(245,245,240,.75)}}
""", f"""
    <div class="dark"></div>
    <div class="cam" id="x-cam">
    <div id="x-st" class="a">{seats}</div>
    <div id="x-pitch" class="a"></div>
    <div id="x-fig" class="fig">{FIG}</div>
    <div id="x-q" class="a">Clubs didn't want the player suing the system that paid them.</div>
    <div id="x-t1" class="a lg">Fighting for every footballer in Europe.</div>
    <div id="x-t2" class="a lg">Playing for almost nobody.</div>
    </div>
""", f"""
    {push("#x-cam", d, 1.12, 1.0)}
    {blur("#x-q", 0.3, 0.6)}
    {out("#x-q", T("He was fighting") - 0.3)}
    {blur("#x-t1", T("He was fighting"), 0.6)}
    {blur("#x-t2", T("He was fighting", "playing"), 0.9)}
""", bg="dark")

write_project(A, "act1")
