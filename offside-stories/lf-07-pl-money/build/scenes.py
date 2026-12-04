"""LF-07 'Is the Premier League's money breaking football?' scenes. Usage (from work dir): python3 scenes.py <act 0-3>
All graphics are original type and shapes: no photos, no logos, no real faces."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

act = int(sys.argv[1])
A = Act(act)
def S(c):
    return A.B[c][1], (lambda *a, **k: round(A.T(*a, **k) - A.B[c][0], 3))

def src(text, dark=False): return f'<div class="{"dsrc" if dark else "src"}">Source: {text}</div>'
def bar(id_, left, w, h, color, base=900): return f'<div id="{id_}" class="a" style="left:{left}px;top:{base - h}px;width:{w}px;height:{h}px;background:{color}"></div>'
def tiers(prefix, n, top, step=118, w0=520, dw=230, color=INK, labels=None):
    out = []
    for k in range(n):
        w = w0 + dw * k; lab = labels[k] if labels else ""
        out.append(f'<div id="{prefix}{k}" class="a tier" style="left:{960 - w // 2}px;top:{top + step * k}px;width:{w}px;background:{color}">{lab}</div>')
    return "\n    ".join(out)
TIERCSS = f"#root .tier{{height:100px;display:flex;align-items:center;justify-content:center;font-family:'League Gothic';font-size:58px;text-transform:uppercase;color:{WH};letter-spacing:.02em}}"

# ============================================================ COLD OPEN
if act == 0:
    c = "c_hook"; d, T = S(c)
    A.add(c, f"""
    #h-k{{left:150px;top:170px;color:rgba(245,245,240,.7)}}
    #h-n{{left:140px;top:250px;font-size:440px;color:{Y}}}
    #h-s{{left:150px;top:720px;font-size:44px;color:{WH};font-family:'IBM Plex Mono';font-weight:700}}
    #h-c{{left:1280px;top:330px;background:{R};color:{WH};transform:rotate(-4deg)}}
""", f"""
    <div class="dark"></div><div class="cam" id="h-cam">
    <div id="h-k" class="a kick">1992 · The first Premier League TV deal</div>
    <div id="h-n" class="a lg">£0m</div>
    <div id="h-s" class="a">Sky live rights + BBC highlights</div>
    <div id="h-c" class="chip">5 seasons</div>
    {src("Wikipedia, Foundation of the Premier League; SportsPro", True)}
    </div>
""", f"""
    {push("#h-cam", d, 1.0, 1.08, -20, 0)}
    {count("h-n", 0, 304, 0.05, 1.5, d, "£{:,}m")}
    {blur("#h-k", 0.0, 0.3)}
    {rise("#h-s", T("In 1992", "Premier"))}
    {slap("#h-c", T("In 1992", "five", n=1), -4)}
""", bg="dark")
    A.fx("riser", 0.0, 0.25); A.fx("impact-bass-1", 1.55, 0.4); A.fx("pop", A.T("In 1992", "five"), 0.4)

    c = "c_now"; d, T = S(c)
    A.add(c, f"""
    #n-y1{{left:330px;top:930px;font-size:64px;color:rgba(245,245,240,.7)}}
    #n-y2{{left:1010px;top:930px;font-size:64px;color:rgba(245,245,240,.7)}}
    #n-v1{{left:330px;top:760px;font-size:110px;color:{WH}}}
    #n-v2{{left:1010px;top:110px;font-size:170px;color:{Y}}}
    #n-uk{{left:1440px;top:150px;color:{WH};font-size:30px}}
    #n-ov{{left:330px;top:430px;background:{Y};color:{BK};transform:rotate(-3deg)}}
""", f"""
    <div class="dark"></div><div class="cam" id="n-cam">
    {bar("n-b1", 330, 360, 32, "rgba(245,245,240,.55)")}
    {bar("n-b2", 1010, 360, 600, Y)}
    <div id="n-v1" class="a lg">£304m</div><div id="n-y1" class="a lg">1992–97</div>
    <div id="n-v2" class="a lg">£0bn</div><div id="n-y2" class="a lg">2025–29</div>
    <div id="n-uk" class="a kick">UK rights only</div>
    <div id="n-ov" class="chip">+ Overseas: even more</div>
    {src("Premier League; BBC Sport", True)}
    </div>
""", f"""
    {push("#n-cam", d, 1.0, 1.05)}
    {fade("#n-b1, #n-v1, #n-y1", 0.0, 0.25)}
    {grow("#n-b2", T("Today", "UK"), 1.0, "Y", "50% 100%")}
    {fade("#n-y2, #n-v2", T("Today", "UK"), 0.3)}
    {count("n-v2", 0, 6.7, T("Today", "UK"), 1.0, d, "£{:.1f}bn", 30)}
    {blur("#n-uk", T("Today", "alone"))}
    {slap("#n-ov", T("rest of the world"), -3)}
""", bg="dark")
    A.fx("riser", A.T("Today") - 0.4, 0.3); A.fx("impact-bass-2", A.T("Today", "six") + 0.2, 0.4); A.fx("whoosh", A.T("rest of the world"), 0.35)

    c = "c_book"; d, T = S(c)
    A.add(c, f"""
    #b-doc{{left:360px;top:120px;width:1200px;height:800px;padding:60px 80px;transform:rotate(-1.2deg)}}
    #b-doc .h{{font-family:'League Gothic';font-size:70px;text-transform:uppercase;border-bottom:5px solid {INK};padding-bottom:10px;margin-bottom:40px}}
    #b-doc .r{{display:flex;justify-content:space-between;font-family:'IBM Plex Mono';font-weight:700;font-size:60px;line-height:1.9}}
    #b-doc .r b{{font-family:Inter;font-size:40px;letter-spacing:.14em;text-transform:uppercase;color:{GR};padding-top:20px}}
    #b-rule{{height:5px;background:{INK};margin:18px 0}}
    #b-loss{{color:{R}}}
    #b-st{{left:1180px;top:720px;font-size:120px}}
""", f"""
    <div class="cam" id="b-cam">
    <div id="b-doc" class="doc"><div class="h">Premier League clubs · 2024/25</div>
      <div class="r"><b>Revenue</b><span id="b1"></span></div>
      <div class="r"><b>Wages</b><span id="b2"></span></div>
      <div id="b-rule"></div>
      <div class="r"><b>Pre-tax result</b><span id="b3" style="color:{R}"></span></div></div>
    <div id="b-st" class="stamp">Loss</div>
    {src("Deloitte Annual Review of Football Finance 2026; Minshall Group")}
    </div>
""", f"""
    {push("#b-cam", d, 1.0, 1.06, 0, -10)}
    {rise("#b-doc", 0.0, 0.4, 80)}
    {typed("b1", "£6.8bn", T("Last season", "six"), d, 14)}
    {typed("b2", "£4.4bn (65%)", T("They spent", "four"), d, 18)}
    {typed("b3", "–£948m", T("still lost", "nine"), d, 12)}
    {stamp("#b-st", T("still lost", "forty"), -9)}
""")
    A.fx("typing", A.T("Last season", "six"), 0.25); A.fx("typing", A.T("They spent", "four"), 0.25); A.fx("impact-bass-1", A.T("still lost", "forty") + 0.1, 0.45)

    c = "c_down"; d, T = S(c)
    A.add(c, f"""
    #d-k{{left:150px;top:120px;color:rgba(245,245,240,.7)}}
    #d-n{{left:140px;top:180px;font-size:330px;color:{R}}}
    #d-s{{left:150px;top:500px;font-size:40px;color:{WH};font-family:'IBM Plex Mono';font-weight:700}}
    #d-p{{left:0;top:640px;width:1920px;height:440px;background:{Y};padding:70px 150px;color:{BK}}}
    #d-p .kick{{color:{BK}}} #d-p .lg{{font-size:140px;margin-top:20px}}
    #d-st{{left:1340px;top:740px;font-size:100px;color:{BK};border-color:{BK};mix-blend-mode:normal}}
""", f"""
    <div class="dark"></div><div class="cam" id="d-cam">
    <div id="d-k" class="a kick">One division down · Championship 2024/25</div>
    <div id="d-n" class="a lg">–£355m</div>
    <div id="d-s" class="a">combined pre-tax loss</div>
    <div id="d-p" class="a"><div class="kick">21 July 2025</div><div class="lg">Football Governance Act</div></div>
    <div id="d-st" class="stamp">Regulator</div>
    <div class="src" style="z-index:3">Source: Deloitte ARFF 2026; legislation.gov.uk; footballregulator.org.uk</div>
    </div>
""", f"""
    {push("#d-cam", d, 1.0, 1.05)}
    {blur("#d-k", 0.05)}
    {slap("#d-n", T("Championship clubs lost", "three"), 0, -6)}
    {fade("#d-s", T("Championship clubs lost", "chasing"))}
    {slide("#d-p", T("in July 2025"), 0, 0.01)}
    tl.fromTo("#d-p", {{ yPercent: 100 }}, {{ yPercent: 0, duration: 0.5, ease: "expo.out" }}, {T("in July 2025"):.3f});
    {stamp("#d-st", T("in July 2025", "regulator"), -7)}
""", bg="dark")
    A.fx("impact-bass-2", A.T("Championship clubs lost", "three"), 0.4); A.fx("whoosh-cinematic", A.T("in July 2025"), 0.35); A.fx("impact-bass-1", A.T("in July 2025", "regulator") + 0.1, 0.4)

    c = "c_title"; d, T = S(c)
    words = [("Is", WH), ("the", WH), ("Premier", WH), ("League's", WH), ("money", Y), ("breaking", R), ("football?", WH)]
    spans = "".join(f'<span id="tw{k}" style="color:{col};display:inline-block;margin-right:34px">{w}</span>' + ("<br>" if k in (3, 4) else "") for k, (w, col) in enumerate(words))
    A.add(c, f"""
    #t-q{{left:150px;top:170px;font-size:200px;white-space:normal;width:1700px}}
    #t-u{{left:150px;top:900px;width:1300px;height:12px;background:{R}}}
    #t-f{{left:150px;top:950px;color:rgba(245,245,240,.75)}}
""", f"""
    <div class="dark"></div><div class="cam" id="t-cam">
    <div id="t-q" class="a lg">{spans}</div>
    <div id="t-u" class="a"></div>
    <div id="t-f" class="a kick">Let's follow it</div>
    </div>
""", f"""
    {push("#t-cam", d, 1.0, 1.04)}
    {"".join(pop(f"#tw{k}", T("So is the", w.strip("?'s"), n=1), 0.3) + chr(10) + "    " for k, (w, col) in enumerate(words))}
    {grow("#t-u", T("So is the", "football"), 0.5)}
    {blur("#t-f", T("follow"))}
""", bg="dark")
    A.fx("impact-bass-1", A.T("So is the", "breaking"), 0.4); A.fx("whoosh", A.T("follow"), 0.3)

# ============================================================ ACT 1
if act == 1:
    chapter(A, "a1card", "01", "The breakaway", "England · 1992", 0.9)

    c = "a1split"; d, T = S(c)
    A.add(c, f"""
    {TIERCSS}
    #p-k{{left:150px;top:110px;color:{R}}}
    #p-h{{left:150px;top:160px;font-size:110px;color:{INK}}}
    #p-tv{{left:760px;top:330px;width:400px;font-size:60px;text-align:center;background:{Y};color:{BK}}}
    #p-pl{{left:700px;top:290px;width:520px;height:100px;background:{BK};color:{Y};display:flex;align-items:center;justify-content:center;font-family:'League Gothic';font-size:64px;text-transform:uppercase}}
    #p-st{{left:1350px;top:250px;font-size:96px}}
""", f"""
    <div class="cam" id="p-cam">
    <div id="p-k" class="a kick">Before 1992</div>
    <div id="p-h" class="a lg">One league. 92 clubs.</div>
    {tiers("pt", 4, 450, labels=["Division One", "Division Two", "Division Three", "Division Four"])}
    <div id="p-tv" class="chip">TV money ↓</div>
    <div id="p-pl" class="a">Premier League</div>
    <div id="p-st" class="stamp">Breakaway</div>
    {src("Wikipedia, Foundation of the Premier League; Premier League history")}
    </div>
""", f"""
    {push("#p-cam", d, 1.0, 1.05)}
    {blur("#p-k, #p-h", 0.1)}
    {"".join(slide(f"#pt{k}", T("Until then", "Ninety") + 0.12 * k, -120, 0.4) + chr(10) + "    " for k in range(4))}
    {pop("#p-tv", T("Until then", "TV"))}
    tl.to("#p-tv", {{ y: 470, duration: 1.6, ease: "power1.inOut" }}, {T("Until then", "shared"):.3f});
    {out("#p-tv", T("biggest clubs", "wanted"))}
    tl.to("#pt0", {{ y: -170, backgroundColor: "{R}", duration: 0.6, ease: "expo.out" }}, {T("biggest clubs", "resigned"):.3f});
    {fade("#p-pl", T("biggest clubs", "Premier"), 0.3)}
    {stamp("#p-st", T("biggest clubs", "Premier"), -7)}
""")
    A.fx("whoosh", A.T("biggest clubs", "resigned"), 0.35); A.fx("impact-bass-1", A.T("biggest clubs", "Premier") + 0.1, 0.4)

    c = "a1sky"; d, T = S(c)
    A.add(c, f"""
    #k-k{{left:150px;top:150px;color:rgba(245,245,240,.7)}}
    #k-n{{left:140px;top:220px;font-size:360px;color:{Y}}}
    #k-s{{left:150px;top:600px;font-size:40px;color:{WH};font-family:'IBM Plex Mono';font-weight:700;line-height:1.5}}
    #k-dish{{left:1320px;top:180px;width:420px;height:420px;color:{WH}}}
    #k-c1{{left:150px;top:820px;background:{WH};color:{BK}}}
    #k-x{{left:640px;top:820px;font-size:90px;color:{Y}}}
    #k-c2{{left:740px;top:820px;background:{Y};color:{BK}}}
""", f"""
    <div class="dark"></div><div class="cam" id="k-cam">
    <div id="k-k" class="a kick">First live deal · 1992–97</div>
    <div id="k-n" class="a lg">£0m</div>
    <div id="k-s" class="a">Sky live games<br>+ BBC highlights · 5 seasons</div>
    <div id="k-dish" class="a"><svg viewBox="0 0 200 200" width="100%" height="100%"><g fill="none" stroke="currentColor" stroke-width="9" stroke-linecap="round">
      <path class="dl" pathLength="2000" stroke-dasharray="2000" d="M40 60 Q60 150 150 160 Z"/><path class="dl" pathLength="2000" stroke-dasharray="2000" d="M95 110 L140 70"/><path class="dl" pathLength="2000" stroke-dasharray="2000" d="M110 150 L100 190 M70 190 L130 190"/></g>
      <g fill="none" stroke="{Y}" stroke-width="7" stroke-linecap="round"><path id="k-w1" d="M150 50 Q165 65 150 80"/><path id="k-w2" d="M162 36 Q187 65 162 94"/></g></svg></div>
    <div id="k-c1" class="chip">Subscriptions ↑</div><div id="k-x" class="a lg">+</div><div id="k-c2" class="chip">Club money ↑</div>
    {src("Wikipedia, Foundation of the Premier League; SportsPro", True)}
    </div>
""", f"""
    {push("#k-cam", d, 1.0, 1.05)}
    {blur("#k-k", 0.05)}
    {draw("#k-dish .dl", T("first live", "satellite"), 0.8)}
    tl.fromTo("#k-w1, #k-w2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, stagger: 0.15, repeat: 5, yoyo: true }}, {T("first live", "Sky") :.3f});
    {fade("#k-n", T("BBC highlights", "worth"), 0.2)}
    {count("k-n", 0, 304, T("BBC highlights", "worth"), 1.2, d, "£{:,}m")}
    {rise("#k-s", T("BBC highlights", "five"))}
    {slap("#k-c1", T("Sky built", "subscriptions"), -2)}
    {pop("#k-x", T("Sky built", "clubs"))}
    {slap("#k-c2", T("Sky built", "rich"), 2)}
""", bg="dark")
    A.fx("sparkle", A.T("first live", "Sky"), 0.3); A.fx("impact-bass-2", A.T("BBC highlights", "worth") + 1.2, 0.35); A.fx("pop", A.T("Sky built", "subscriptions"), 0.4); A.fx("pop", A.T("Sky built", "rich"), 0.4)

    c = "a1grow"; d, T = S(c)
    A.add(c, f"""
    #g-k{{left:150px;top:110px;color:{R}}}
    #g-h{{left:150px;top:160px;font-size:110px;color:{INK}}}
    #g-v1{{left:230px;top:770px;font-size:80px;color:{INK}}} #g-y1{{left:230px;top:920px;font-size:50px;color:{GR}}}
    #g-v2{{left:640px;top:260px;font-size:120px;color:{INK}}} #g-y2{{left:640px;top:920px;font-size:50px;color:{GR}}}
    #g-arr{{left:420px;top:330px;width:240px;height:540px}}
    #g-b{{left:1120px;top:330px;display:flex;flex-direction:column;gap:22px}}
    #g-b .chip{{position:relative;background:{BK};color:{WH};font-size:62px}}
    #g-q{{left:1060px;top:700px;width:760px;font-size:40px;line-height:1.3}}
""", f"""
    <div class="cam" id="g-cam">
    <div id="g-k" class="a kick">UK live rights</div>
    <div id="g-h" class="a lg">Every few years, up.</div>
    {bar("g-b1", 230, 160, 14, INK, 900)}{bar("g-b2", 640, 340, 500, R, 900)}
    <div id="g-v1" class="a lg">£304m</div><div id="g-y1" class="a lg">1992–97</div>
    <div id="g-v2" class="a lg">£6.7bn</div><div id="g-y2" class="a lg">2025–29</div>
    <svg id="g-arr" class="a marker" viewBox="0 0 240 540"><path pathLength="2000" stroke-dasharray="2000" d="M10 520 C 60 420, 150 200, 220 30" style="stroke-dasharray:24 18"/></svg>
    <div id="g-b" class="a"><div id="g-c1" class="chip">Sky · live</div><div id="g-c2" class="chip">TNT Sports · live</div><div id="g-c3" class="chip">BBC · highlights</div></div>
    <div id="g-q" class="note">“The largest sports media rights deal ever concluded in the UK.” — Premier League</div>
    {src("premierleague.com (Dec 2023); BBC Sport")}
    </div>
""", f"""
    {push("#g-cam", d, 1.0, 1.05)}
    {blur("#g-k, #g-h", 0.1)}
    {fade("#g-b1, #g-v1, #g-y1", 0.2)}
    tl.fromTo("#g-arr path", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6 }}, {T("Every few years", "up"):.3f});
    {grow("#g-b2", T("current UK deal", "2025"), 0.9, "Y", "50% 100%")}
    {fade("#g-v2, #g-y2", T("current UK deal", "six"), 0.3)}
    {pop("#g-c1", T("current UK deal", "Sky"))} {pop("#g-c2", T("current UK deal", "TNT"))} {pop("#g-c3", T("current UK deal", "BBC", n=1))}
    {out("#g-b", T("league called it") - 0.2)}
    {rise("#g-q", T("league called it", "largest"))}
""")
    A.fx("riser", A.T("current UK deal") - 0.3, 0.3); A.fx("impact-bass-2", A.T("current UK deal", "six"), 0.35); A.fx("pop", A.T("current UK deal", "Sky"), 0.3); A.fx("pop", A.T("current UK deal", "TNT"), 0.3)

    c = "a1world"; d, T = S(c)
    A.add(c, f"""
    #w-k{{left:150px;top:110px;color:rgba(245,245,240,.7)}}
    #w-h{{left:150px;top:160px;font-size:110px;color:{WH}}}
    #w-l1{{left:440px;top:920px;font-size:60px;color:{WH}}} #w-l2{{left:1060px;top:920px;font-size:60px;color:{Y}}}
    #w-v1{{left:440px;top:360px;font-size:110px;color:{WH}}} #w-v2{{left:1060px;top:330px;font-size:110px;color:{Y}}}
    #w-st{{left:1400px;top:180px;font-size:90px;color:{Y};border-color:{Y};mix-blend-mode:normal}}
    #w-g{{left:0;top:0;width:1920px;height:1080px;background:{BK};display:flex;align-items:center;justify-content:center}}
    #w-g .lg{{font-size:260px;color:{WH}}} #w-g .lg span{{color:{Y}}}
""", f"""
    <div class="dark"></div><div class="cam" id="w-cam">
    <div id="w-k" class="a kick">Premier League rights · 2022–25 cycle</div>
    <div id="w-h" class="a lg">Home v abroad</div>
    {bar("w-b1", 440, 400, 430, "rgba(245,245,240,.5)", 900)}{bar("w-b2", 1060, 400, 460, Y, 900)}
    <div id="w-v1" class="a lg">£5.1bn</div><div id="w-v2" class="a lg">£5.3bn</div>
    <div id="w-l1" class="a lg">UK</div><div id="w-l2" class="a lg">Overseas</div>
    <div id="w-st" class="stamp">Abroad &gt; Home</div>
    <div id="w-g" class="a"><div class="lg">A <span>global</span> product</div></div>
    {src("AP via Seattle Times; Front Office Sports; The Guardian (Feb 2026)", True)}
    </div>
""", f"""
    {push("#w-cam", d, 1.0, 1.05)}
    {blur("#w-k, #w-h", 0.1)}
    {grow("#w-b1", T("overseas rights", "UK"), 0.6, "Y", "50% 100%")} {fade("#w-v1, #w-l1", T("overseas rights", "UK"))}
    {grow("#w-b2", T("overseas rights", "five"), 0.6, "Y", "50% 100%")} {fade("#w-v2, #w-l2", T("overseas rights", "five"))}
    {stamp("#w-st", T("For the first time", "abroad"), -6)}
    {fade("#w-g", T("global"), 0.25)}
    tl.fromTo("#w-g .lg", {{ scale: 1.2 }}, {{ scale: 1, duration: 0.6, ease: "expo.out" }}, {T("global"):.3f});
""", bg="dark")
    A.fx("impact-bass-1", A.T("For the first time", "abroad") + 0.1, 0.4); A.fx("whoosh-cinematic", A.T("global"), 0.35)

    c = "a1spend"; d, T = S(c)
    A.add(c, f"""
    #s-k{{left:150px;top:120px;color:{R}}}
    #s-h{{left:150px;top:170px;font-size:110px;color:{INK}}}
    #s-bar{{left:150px;top:400px;width:1620px;height:150px;border:6px solid {INK}}}
    #s-fill{{left:156px;top:406px;width:1053px;height:138px;background:{R}}}
    #s-p{{left:190px;top:420px;font-size:110px;color:{WH}}}
    #s-r{{left:1260px;top:430px;font-size:46px;color:{INK};font-family:'IBM Plex Mono';font-weight:700;line-height:1.3}}
    #s-eq{{left:150px;top:660px;font-size:120px;color:{INK}}} #s-eq span{{color:{R}}}
    #s-st{{left:1280px;top:820px;font-size:100px}}
""", f"""
    <div class="cam" id="s-cam">
    <div id="s-k" class="a kick">Premier League clubs · 2024/25</div>
    <div id="s-h" class="a lg">Where each £1 goes</div>
    <div id="s-bar" class="a"></div><div id="s-fill" class="a"></div><div id="s-p" class="a lg">65p wages</div>
    <div id="s-r" class="a">everything<br>else: 35p</div>
    <div id="s-eq" class="a lg">£6.8bn in → <span>–£948m</span></div>
    <div id="s-st" class="stamp">After transfers</div>
    {src("Deloitte ARFF 2026; Minshall Group")}
    </div>
""", f"""
    {push("#s-cam", d, 1.0, 1.05)}
    {blur("#s-k, #s-h", 0.1)} {fade("#s-bar", 0.2)}
    {grow("#s-fill", T("clubs spend it", "wages"), 1.2)}
    {fade("#s-p", T("clubs spend it", "four"))}
    {fade("#s-r", T("clubs spend it", "Sixty"))}
    {rise("#s-eq", T("Add transfers", "earned"))}
    {stamp("#s-st", T("Add transfers", "loss"), -6)}
""")
    A.fx("riser", A.T("clubs spend it", "wages") - 0.2, 0.25); A.fx("impact-bass-1", A.T("Add transfers", "loss") + 0.1, 0.4)

# ============================================================ ACT 2
if act == 2:
    chapter(A, "a2card", "02", "The cliff", "The Championship", 0.7)

    c = "a2rev"; d, T = S(c)
    A.add(c, f"""
    #r-k{{left:150px;top:110px;color:rgba(245,245,240,.7)}}
    #r-v1{{left:300px;top:150px;font-size:120px;color:{Y}}} #r-l1{{left:300px;top:920px;font-size:56px;color:{Y}}}
    #r-v2{{left:880px;top:690px;font-size:110px;color:{WH}}} #r-l2{{left:880px;top:920px;font-size:56px;color:{WH}}}
    #r-x{{left:1380px;top:300px;background:{Y};color:{BK};font-size:140px}}
    #r-loss{{left:1360px;top:560px;font-size:150px;color:{R}}}
    #r-ls{{left:1366px;top:720px;font-size:36px;color:{WH};font-family:'IBM Plex Mono';font-weight:700}}
""", f"""
    <div class="dark"></div><div class="cam" id="r-cam">
    <div id="r-k" class="a kick">Revenue · 2024/25</div>
    {bar("r-b1", 300, 440, 620, Y, 900)}{bar("r-b2", 880, 440, 86, WH, 900)}
    <div id="r-v1" class="a lg">£6.8bn</div><div id="r-l1" class="a lg">Premier League · 20 clubs</div>
    <div id="r-v2" class="a lg">£0m</div><div id="r-l2" class="a lg">Championship · 24</div>
    <div id="r-x" class="chip">×7</div>
    <div id="r-loss" class="a lg">–£355m</div><div id="r-ls" class="a">Championship pre-tax loss</div>
    {src("Deloitte ARFF 2026; Minshall Group", True)}
    </div>
""", f"""
    {push("#r-cam", d, 1.0, 1.05)}
    {blur("#r-k", 0.05)}
    {grow("#r-b2", T("entire Championship", "twenty"), 0.5, "Y", "50% 100%")} {fade("#r-v2, #r-l2", T("entire Championship", "twenty"))}
    {count("r-v2", 0, 942, T("entire Championship", "nine"), 1.0, d, "£{:,}m")}
    {grow("#r-b1", T("Premier League earned"), 0.8, "Y", "50% 100%")} {fade("#r-v1, #r-l1", T("Premier League earned"))}
    {slap("#r-x", T("Premier League earned", "seven"), -4)}
    {slap("#r-loss", T("Championship clubs lost", "three"), 0, -6)} {fade("#r-ls", T("Championship clubs lost", "before"))}
""", bg="dark")
    A.fx("impact-bass-2", A.T("Premier League earned", "seven"), 0.4); A.fx("impact-bass-1", A.T("Championship clubs lost", "three"), 0.4)

    c = "a2why"; d, T = S(c)
    A.add(c, f"""
    #y-h{{left:150px;top:130px;font-size:130px;color:{INK}}}
    #y-q{{left:150px;top:420px;width:1300px;padding:50px 60px;font-family:'EB Garamond',serif;font-size:62px;line-height:1.25;transform:rotate(-1deg)}}
    #y-q small{{display:block;margin-top:24px;font-family:'IBM Plex Mono';font-size:28px;color:{GR}}}
    #y-l{{left:150px;top:860px;background:{Y};color:{BK};font-size:96px}}
""", f"""
    <div class="cam" id="y-cam">
    <div id="y-h" class="a lg">Why spend money<br>they don't have?</div>
    <div id="y-q" class="doc">Sanctions, or even collapse, aren't enough to stop clubs spending beyond their means.<small>Deloitte, Annual Review of Football Finance 2026 (paraphrased)</small></div>
    <div id="y-l" class="chip">The lure of the Premier League</div>
    {src("Deloitte ARFF 2026, Football League clubs")}
    </div>
""", f"""
    {push("#y-cam", d, 1.0, 1.05)}
    {rise("#y-h", 0.1)}
    {rise("#y-q", T("Deloitte", "bluntly"), 0.5, 80)}
    {slap("#y-l", T("lure"), -2)}
""")
    A.fx("whoosh", A.T("Deloitte", "bluntly"), 0.3); A.fx("impact-bass-1", A.T("lure"), 0.35)

    c = "a2para"; d, T = S(c)
    A.add(c, f"""
    #q-k{{left:150px;top:110px;color:rgba(245,245,240,.7)}}
    #q-h{{left:150px;top:160px;font-size:120px;color:{WH}}}
    #q-chute{{left:330px;top:300px;width:420px;height:300px;color:{Y}}}
    #q-a{{left:250px;top:640px;font-size:120px;color:{Y}}} #q-as{{left:256px;top:770px;font-size:34px;color:{WH};font-family:'IBM Plex Mono';font-weight:700;line-height:1.4}}
    #q-b{{left:1150px;top:640px;font-size:120px;color:rgba(245,245,240,.6)}} #q-bs{{left:1156px;top:770px;font-size:34px;color:{WH};font-family:'IBM Plex Mono';font-weight:700;line-height:1.4}}
    #q-split{{left:955px;top:300px;width:10px;height:640px;background:{R}}}
    #q-l1{{left:250px;top:900px;background:{Y};color:{BK}}} #q-l2{{left:1150px;top:900px;background:{R};color:{WH}}}
""", f"""
    <div class="dark"></div><div class="cam" id="q-cam">
    <div id="q-k" class="a kick">Relegated from the Premier League</div>
    <div id="q-h" class="a lg">The parachute</div>
    <div id="q-chute" class="a"><svg viewBox="0 0 420 300" width="100%" height="100%"><path d="M10 140 Q210 -60 410 140 Q360 115 310 140 Q260 115 210 140 Q160 115 110 140 Q60 115 10 140Z" fill="currentColor"/><g stroke="currentColor" stroke-width="5"><path d="M10 140 L210 270 M110 140 L210 270 M210 140 L210 270 M310 140 L210 270 M410 140 L210 270"/></g><rect x="190" y="262" width="40" height="34" fill="currentColor"/></svg></div>
    <div id="q-a" class="a lg">£40m+</div><div id="q-as" class="a">year one: 55% of a<br>full equal share</div>
    <div id="q-b" class="a lg">A fraction</div><div id="q-bs" class="a">solidarity payment,<br>no parachute</div>
    <div id="q-split" class="a"></div>
    <div id="q-l1" class="chip">With parachutes</div><div id="q-l2" class="chip">Everyone chasing</div>
    {src("Wikipedia, PL parachute and solidarity payments; SCR Guide; The Esk analysis", True)}
    </div>
""", f"""
    {push("#q-cam", d, 1.0, 1.05)}
    {blur("#q-k, #q-h", 0.05)}
    tl.fromTo("#q-chute", {{ opacity: 0, y: -300 }}, {{ opacity: 1, y: 0, duration: 1.4, ease: "power2.out" }}, {T("Then there are"):.3f});
    {pop("#q-as", T("club relegated", "fifty"))}
    {slap("#q-a", T("club relegated", "forty"), -3)}
    {rise("#q-b, #q-bs", T("without a parachute", "fraction"))}
    {grow("#q-split", T("split in two"), 0.5, "Y", "50% 0%")}
    {slap("#q-l1", T("split in two", "parachutes"), -2)} {slap("#q-l2", T("split in two", "chasing"), 2)}
""", bg="dark")
    A.fx("whoosh-cinematic", A.T("Then there are"), 0.35); A.fx("impact-bass-2", A.T("club relegated", "forty"), 0.35); A.fx("click-soft", A.T("split in two"), 0.6)

    c = "a2bury"; d, T = S(c)
    A.add(c, f"""
    #u-doc{{left:220px;top:110px;width:1100px;height:760px;padding:50px 64px;transform:rotate(-1.5deg)}}
    #u-doc .dt{{font-family:'IBM Plex Mono';font-weight:700;font-size:34px;color:{GR};border-bottom:4px solid {INK};padding-bottom:12px}}
    #u-doc .hd{{font-family:'League Gothic';font-size:150px;line-height:.9;text-transform:uppercase;margin-top:30px}}
    #u-doc .bd{{font-family:'EB Garamond',serif;font-size:46px;line-height:1.3;margin-top:30px}}
    #u-st{{left:840px;top:620px;font-size:130px}}
    #u-c{{left:1320px;top:250px;background:{BK};color:{Y};font-size:70px;transform:rotate(3deg)}}
    #u-l{{left:0;top:880px;width:1920px;height:200px;background:{BK};color:{WH};display:flex;align-items:center;padding-left:150px}}
    #u-l .lg{{font-size:110px}} #u-l .lg span{{color:{Y}}}
""", f"""
    <div class="cam" id="u-cam">
    <div id="u-doc" class="doc"><div class="dt">27 AUGUST 2019</div><div class="hd">Bury expelled from the Football League</div><div class="bd">A member for more than a century.</div></div>
    <div id="u-st" class="stamp">Expelled</div>
    <div id="u-c" class="chip">First in 27 years</div>
    <div id="u-l" class="a"><div class="lg">Same system. <span>Same chase.</span></div></div>
    {src("BBC Sport; Farrer &amp; Co; Wikipedia, Bury F.C. financial crisis")}
    </div>
""", f"""
    {push("#u-cam", d, 1.0, 1.05)}
    {rise("#u-doc", T("On the 27th"), 0.5, 100)}
    {stamp("#u-st", T("On the 27th", "expelled"), -8)}
    {slap("#u-c", T("first club", "twenty"), 3)}
    tl.fromTo("#u-l", {{ yPercent: 100 }}, {{ yPercent: 0, duration: 0.5, ease: "expo.out" }}, {T("never a Premier", "same"):.3f});
""")
    A.fx("whoosh", A.T("On the 27th"), 0.3); A.fx("impact-bass-2", A.T("On the 27th", "expelled") + 0.1, 0.45); A.fx("pop", A.T("first club", "twenty"), 0.4)
    # the opening "disappear" line sits over a slow dark beat
    A.scenes[c] = (A.scenes[c][0] + f"#u-dis{{left:150px;top:420px;font-size:200px;color:{INK}}}",
                   A.scenes[c][1].replace('<div class="cam" id="u-cam">', f'<div class="cam" id="u-cam"><div id="u-dis" class="a lg">They disappear.</div>'),
                   A.scenes[c][2] + f'\n    {rise("#u-dis", T("chase goes wrong", "disappear"))}\n    {out("#u-dis", T("On the 27th") - 0.1, 0.2)}', "paper")

# ============================================================ ACT 3
if act == 3:
    chapter(A, "a3card", "03", "The verdict", "Rules, regulators, and us", 0.9)

    c = "a3rules"; d, T = S(c)
    A.add(c, f"""
    #x-k{{left:150px;top:120px;color:{R}}}
    #x-h{{left:150px;top:170px;font-size:110px;color:{INK}}}
    #root .row{{left:150px;width:1620px;height:180px;background:#F7F2E4;box-shadow:0 14px 30px rgba(0,0,0,.2);display:flex;align-items:center;justify-content:space-between;padding:0 60px}}
    #root .row .lg{{font-size:110px;color:{INK}}} #root .row .n{{font-family:'League Gothic';font-size:150px;color:{R}}}
    #root .row small{{font-family:'IBM Plex Mono';font-weight:700;font-size:30px;color:{GR};display:block}}
    #x-st{{left:1150px;top:800px;font-size:110px}}
""", f"""
    <div class="cam" id="x-cam">
    <div id="x-k" class="a kick">Premier League spending rules · 2023/24</div>
    <div id="x-h" class="a lg">Points deducted</div>
    <div id="x-r1" class="a row" style="top:360px"><div><div class="lg">Everton</div><small>two deductions</small></div><div id="x-n1" class="n">0</div></div>
    <div id="x-r2" class="a row" style="top:580px"><div><div class="lg">Nottingham Forest</div><small>one deduction</small></div><div id="x-n2" class="n">0</div></div>
    <div id="x-st" class="stamp">Self-policed</div>
    {src("premierleague.com; The Athletic; Sports Illustrated")}
    </div>
""", f"""
    {push("#x-cam", d, 1.0, 1.05)}
    {blur("#x-k, #x-h", 0.1)}
    {slide("#x-r1", T("Everton", "Everton"))} {count("x-n1", 0, -8, T("Everton", "eight"), 0.6, d, "{:d}", 8)}
    {slide("#x-r2", T("Everton", "Nottingham"))} {count("x-n2", 0, -4, T("Everton", "four"), 0.5, d, "{:d}", 4)}
    {stamp("#x-st", T("only go so far", "far"), -6)}
""")
    A.fx("click-soft", A.T("Everton", "eight"), 0.5); A.fx("click-soft", A.T("Everton", "four"), 0.5); A.fx("impact-bass-1", A.T("only go so far", "far"), 0.35)

    c = "a3law"; d, T = S(c)
    A.add(c, f"""
    {TIERCSS}
    #l-doc{{left:150px;top:150px;width:760px;height:640px;padding:50px 56px}}
    #l-doc .h{{font-family:'League Gothic';font-size:96px;line-height:.92;text-transform:uppercase;border-bottom:5px solid {INK};padding-bottom:14px}}
    #l-doc .r{{font-family:'IBM Plex Mono';font-weight:700;font-size:34px;line-height:1.8;margin-top:24px;color:{INK}}}
    #l-c1{{left:150px;top:850px;background:{Y};color:{BK}}} #l-c2{{left:720px;top:850px;background:{Y};color:{BK}}}
""", f"""
    <div class="dark"></div><div class="cam" id="l-cam">
    <div id="l-doc" class="doc"><div class="h">Football Governance Act 2025</div>
      <div class="r">Royal Assent: <span id="l1"></span></div><div class="r">Creates: <span id="l2"></span></div></div>
    <div style="position:absolute;left:520px;top:0;width:1920px;height:1080px">{tiers("lt", 5, 230, 120, 380, 95, "#333", ["Premier League", "Championship", "League One", "League Two", "National League"])}</div>
    <div id="l-c1" class="chip">Financial health</div><div id="l-c2" class="chip">Heritage</div>
    {src("legislation.gov.uk (2025 c. 21); footballregulator.org.uk", True)}
    </div>
""", f"""
    {push("#l-cam", d, 1.0, 1.04)}
    {rise("#l-doc", T("government stepped in"), 0.5, 80)}
    {typed("l1", "21 July 2025", T("Governance Act", "21st"), d, 16)}
    {typed("l2", "Independent Football Regulator", T("It created", "Independent"), d, 30)}
    {"".join(slide(f"#lt{k}", T("It created", "covering") + 0.1 * k, 120, 0.35) + chr(10) + "    " for k in range(5))}
    tl.to("#lt0, #lt1, #lt2, #lt3, #lt4", {{ backgroundColor: "{R}", duration: 0.3, stagger: 0.12 }}, {T("It created", "five"):.3f});
    {slap("#l-c1", T("Its job", "financial"), -2)} {slap("#l-c2", T("Its job", "heritage"), 2)}
""", bg="dark")
    A.fx("typing", A.T("Governance Act", "21st"), 0.25); A.fx("whoosh", A.T("It created", "covering"), 0.3); A.fx("pop", A.T("Its job", "financial"), 0.35); A.fx("pop", A.T("Its job", "heritage"), 0.35)

    c = "a3verdict"; d, T = S(c)
    A.add(c, f"""
    {TIERCSS}
    #v-q{{left:150px;top:140px;font-size:110px;color:{WH}}}
    #v-top{{left:1260px;top:300px;background:{Y};color:{BK};font-size:96px}}
    #v-bot{{left:1260px;top:620px;background:{R};color:{WH};font-size:96px}}
    #v-end{{left:0;top:0;width:1920px;height:1080px;background:{BK};padding:300px 150px}}
    #v-end .lg{{font-size:150px;color:{WH};line-height:1}} #v-end .lg span{{color:{Y}}}
""", f"""
    <div class="dark"></div><div class="cam" id="v-cam">
    <div id="v-q" class="a lg">Our verdict</div>
    <div style="position:absolute;left:-330px;top:0;width:1920px;height:1080px">{tiers("vt", 5, 320, 120, 300, 150, "#2a2a2a", ["Premier League", "Championship", "League One", "League Two", "National League"])}</div>
    <div id="v-top" class="chip">Top: not breaking</div>
    <div id="v-bot" class="chip">Underneath: yes</div>
    <div id="v-end" class="a"><div class="lg">The money isn't breaking<br>the top of the pyramid.<br><span>It's stretching everything<br>underneath.</span></div></div>
    </div>
""", f"""
    {push("#v-cam", d, 1.0, 1.04)}
    {rise("#v-q", T("Here's our verdict"))}
    {"".join(fade(f"#vt{k}", 0.1 + 0.08 * k, 0.3) + chr(10) + "    " for k in range(5))}
    tl.to("#vt0", {{ backgroundColor: "{Y}", color: "{BK}", duration: 0.3 }}, {T("Here's our verdict", "top"):.3f});
    {slap("#v-top", T("Here's our verdict", "no"), -2)}
    tl.to("#vt1, #vt2, #vt3, #vt4", {{ backgroundColor: "{R}", scaleX: 1.12, duration: 0.6, stagger: 0.1, ease: "power2.inOut" }}, {T("underneath, yes", "gap"):.3f});
    {slap("#v-bot", T("underneath, yes", "yes"), 2)}
    tl.to("#vt4", {{ opacity: 0.25, y: 30, duration: 0.6 }}, {T("underneath, yes", "survive"):.3f});
    {fade("#v-end", T("money isn't breaking"), 0.4)}
""", bg="dark")
    A.fx("impact-bass-1", A.T("Here's our verdict", "no"), 0.4); A.fx("riser", A.T("underneath, yes", "gap") - 0.3, 0.3); A.fx("impact-bass-2", A.T("underneath, yes", "yes"), 0.4); A.fx("whoosh-cinematic", A.T("money isn't breaking"), 0.35)

    c = "a3cta"; d, T = S(c)
    A.add(c, f"""
    #z-q{{left:150px;top:150px;font-size:140px;color:{WH};line-height:.95}} #z-q span{{color:{Y}}}
    #z-y{{left:150px;top:620px;background:{Y};color:{BK};font-size:110px}} #z-n{{left:560px;top:620px;background:{WH};color:{BK};font-size:110px}}
    #z-c{{left:960px;top:650px;color:rgba(245,245,240,.75);font-size:34px}}
    #z-s{{left:150px;top:860px;background:{R};color:{WH};font-size:90px}}
""", f"""
    <div class="dark"></div><div class="cam" id="z-cam">
    <div id="z-q" class="a lg">Should the Premier League<br><span>share more</span> with<br>the clubs below?</div>
    <div id="z-y" class="chip">Yes</div><div id="z-n" class="chip">No</div><div id="z-c" class="a kick">Tell us in the comments</div>
    <div id="z-s" class="chip">Subscribe · Every Sunday</div>
    </div>
""", f"""
    {push("#z-cam", d, 1.0, 1.04)}
    {rise("#z-q", T("Should the", "Should"))}
    {slap("#z-y", T("Tell us", "comments") - 0.6, -3)} {slap("#z-n", T("Tell us", "comments") - 0.4, 3)} {blur("#z-c", T("Tell us", "comments"))}
    {slap("#z-s", T("subscribe"), -2)}
""", bg="dark")
    A.fx("pop", A.T("Tell us", "comments") - 0.6, 0.35); A.fx("pop", A.T("Tell us", "comments") - 0.4, 0.35); A.fx("sparkle", A.T("subscribe"), 0.35)

write_project(A, f"act{act}")
