"""LF-15 visuals: LF-07 v2 Shorts-template look (navy board, mono kicker, word-by-word Inter headline,
yellow number pills, die-cut crest stickers, bars, stamps, camera punch) + the owner's avatar presenting
(avatar.svg v4 + t03 rig, bottom-right, mouth flap on VO peaks, pose change on every new visual).
Usage (from the work dir /home/user/offside-stories/lf15): python3 scenes.py <act>   (VERT=1 for the 9:16 part cuts)
Writes act<N>/index.html + act<N>/timing.json (total, beats, sfx for audio.py)."""
import json, os, re, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "lines.py")).read())
act = int(sys.argv[1]); VERT = os.environ.get("VERT") == "1"
D = f"act{act}v" if VERT else f"act{act}"; VO = "vov" if VERT else "vo"
S = json.load(open(f"{VO}/act{act}.json"))
s = [p["start"] for p in S]; e = [p["start"] + p["dur"] for p in S]
TOTAL = round(e[-1] + S[-1]["gap"] + 0.5, 2)
# rows come from the VO timing file, so a part cut (vov/) can swap the first line and add a tail line
def row_for(p):
    if p["i"] < len(L): return L[p["i"]]
    return (act, p["beat"], p["hot"], None, p["gap"], tuple(p["vis"]) if p.get("vis") else None)
W, H = (1080, 1920) if VERT else (1920, 1080)
# Instagram part cuts: parts 2-4 open on a triple-hook line instead of the chapter card
rows = []
for p in S:
    r = row_for(p)
    if 900 <= p["i"] < 950:   # part-cut hook line (vert_vo.py): crests on frame 0
        r = (act, p["beat"], p["hot"], None, p["gap"], ("vs", f"PART {act + 1} OF 4"))
    rows.append(r)
assert len(rows) == len(S)
Y, RED = "#F2C200", "#D7261E"

# ---------- project scaffold
os.makedirs(f"{D}/assets/img", exist_ok=True)
for f in ("hyperframes.json", "package.json"):
    shutil.copy(f"/home/user/offside-stories/lf01col/{f}", f"{D}/{f}")
json.dump({"id": f"lf15-act{act}{'v' if VERT else ''}", "name": f"lf15-act{act}", "createdAt": "2026-12-04T00:00:00Z"}, open(f"{D}/meta.json", "w"))
if os.path.isdir(f"{D}/compositions"): shutil.rmtree(f"{D}/compositions")
for f in os.listdir("crests"):
    if f.startswith("s_"): shutil.copy(f"crests/{f}", f"{D}/assets/img/{f[2:]}")
if os.path.exists("dl/p_deane.png"): shutil.copy("dl/p_deane.png", f"{D}/assets/img/p_deane.png")
HAVE_PHOTO = os.path.exists(f"{D}/assets/img/p_deane.png")

js, html, sfx = [], [], []
def J(x): js.append(x)
def X(name, t, v=0.4): sfx.append([name, round(t, 3), v])
def ST(sel, t, **kw):  # hide until t
    J(f'tl.set("{sel}",{{opacity:0}},0);')
def sticker(key, h, extra="", cls="stk"):
    return f'<img class="{cls}" src="assets/img/{key}.png" style="height:{h}px;{extra}"/>'

# word timings (weighted by length) for a line
def wt(w): w = w.strip(".,!?…:*\"'"); return 9 if w.isdigit() else len(re.sub(r"[^\w]", "", w)) + 2
def words(n):
    ws = S[n]["show"].split(); k = [wt(w) for w in ws]; t = s[n]; out = []
    for w, x in zip(ws, k):
        d = S[n]["dur"] * x / sum(k); out.append((w, t)); t += d
    return out
def word_t(n, needle, span=4):
    for m in range(n, min(n + span, len(S))):
        for w, t in words(m):
            if needle.lower() in w.lower(): return t
    return None

# ---------- headline: word-by-word with yellow pills
def headline(n):
    txt = S[n]["hot"]; ws = re.findall(r"\*[^*]+\*\S*|\S+", txt)
    L_ = len(S[n]["show"])
    fs = 66 if L_ < 95 else 58 if L_ < 135 else 52
    if VERT: fs = 74 if L_ < 95 else 64 if L_ < 135 else 56
    spans = []
    for k, w in enumerate(ws):
        w2 = re.sub(r"^\*([^*]+)\*", r'<b class="hot">\1</b>', w) if w.startswith("*") else w
        spans.append(f'<span class="w" id="l{n}w{k}">{w2}</span>')
        span_ = (e[n] - s[n]) * 0.85
        if n == 0 and s[n] < 0.6: span_ = min(span_, 1.0)
        tk = s[n] + span_ * k / len(ws)
        J(f'tl.fromTo("#l{n}w{k}",{{opacity:0,y:22,scale:1.25}},{{opacity:1,y:0,scale:1,duration:0.12,ease:"power2.out",immediateRender:false}},{tk:.3f});tl.set("#l{n}w{k}",{{opacity:0}},0);')
    html.append(f'<div class="ln" id="ln{n}" style="font-size:{fs}px">{" ".join(spans)}</div>')
    nxt = s[n + 1] - 0.12 if n + 1 < len(S) else TOTAL - 0.3
    J(f'tl.to("#ln{n}",{{opacity:0,duration:0.12}},{nxt:.3f});')

def punch(t, k=1.045, shake=0):
    J(f'tl.fromTo("#cam",{{scale:{k}}},{{scale:1,duration:0.55,ease:"power2.out",immediateRender:false}},{t:.3f});')
    if shake: J(f'tl.fromTo("#cam",{{x:-{shake}}},{{x:0,duration:0.32,ease:"elastic.out(1,0.3)",immediateRender:false}},{t:.3f});')

def slam(sel, t, rot=-6, s0=2.4):
    J(f'tl.fromTo("{sel}",{{opacity:0,scale:{s0},rotation:{rot*2}}},{{opacity:1,scale:1,rotation:{rot},duration:0.16,ease:"power4.in",immediateRender:false}},{t:.3f});tl.set("{sel}",{{opacity:0}},0);')
def popin(sel, t, d=0.4, y=40):
    J(f'tl.fromTo("{sel}",{{opacity:0,y:{y},scale:0.85}},{{opacity:1,y:0,scale:1,duration:{d},ease:"back.out(1.8)",immediateRender:false}},{t:.3f});tl.set("{sel}",{{opacity:0}},0);')
def float_(sel, t, dur):
    if dur > 1: J(f'tl.fromTo("{sel}",{{y:0}},{{y:-10,duration:1.1,ease:"sine.inOut",yoyo:true,repeat:{max(1, int(dur / 1.1))}}},{t:.3f});')

def jsfmt(fmt):
    pre, spec, post = re.match(r"(.*)\{([^}]*)\}(.*)", fmt).groups()
    if ".1f" in spec: core = "v.toFixed(1)"
    else: core = 'Math.round(v).toLocaleString("en-GB")'
    return f'"{pre}"+{core}+"{post}"'

TIERS4 = ["DIVISION ONE", "DIVISION TWO", "DIVISION THREE", "DIVISION FOUR"]
TIERS5 = ["PREMIER LEAGUE", "CHAMPIONSHIP", "LEAGUE ONE", "LEAGUE TWO", "NATIONAL LEAGUE"]
NAMEW = {"arsenal": "Arsenal", "spurs": "Tottenham"}
CRCOL = {"arsenal": "#D7261E", "spurs": "#E8EAF0"}

# ---------- groups (stage visuals)
groups = []  # (n, vis)
for n, r in enumerate(rows):
    if r[5] is not None: groups.append((n, r[5]))
for gi, (n, v) in enumerate(groups):
    t0 = s[n] - 0.05 if n else 0.0
    t1 = (s[groups[gi + 1][0]] - 0.05) if gi + 1 < len(groups) else TOTAL
    g = f"g{gi}"; kind = v[0]; body = []
    if kind == "vote":
        v = ("bars", [(c, k_, CRCOL.get(cr or "", "#8a8f99"), cr, str(k_)) for c, k_, cr in v[1]], "VOTES · FOOTBALL LEAGUE · MARCH 1919"); kind = "bars"
    full = kind in ("chapter", "next")
    if kind == "logo":
        body.append(f'<div class="c" id="{g}a">{sticker(v[1], 400 if v[1] != "pl" else 300)}</div>')
        slam(f"#{g}a", t0 + 0.15, -4); float_(f"#{g}a img", t0 + 0.4, t1 - t0 - 0.5)
        punch(t0 + 0.31, 1.05, 14); X("impact-bass-1", t0 + 0.15, 0.4); X("pop", t0 + 0.2, 0.35)
    elif kind == "count":
        a, b, fmt, sub = v[1:]
        body.append(f'<div class="c col"><div class="cnt" id="{g}n">{fmt.format(a)}</div><div class="sub" id="{g}s">{sub}</div></div>')
        popin(f"#{g}n", t0 + 0.1, 0.3); popin(f"#{g}s", t0 + 0.4, 0.3, 20)
        cd = min(1.6, max(0.8, (t1 - t0) * 0.4))
        J(f'(function(){{const o={{v:{a}}},el=document.getElementById("{g}n");tl.fromTo(o,{{v:{a}}},{{v:{b},duration:{cd:.2f},ease:"power3.out",immediateRender:false,onUpdate:function(){{const v=o.v;el.textContent={jsfmt(fmt)};}}}},{t0+0.35:.3f});}})();')
        J(f'tl.fromTo("#{g}n",{{scale:1}},{{scale:1.12,duration:0.12,yoyo:true,repeat:1,immediateRender:false}},{t0+0.35+cd:.3f});')
        X("riser", t0 + 0.05, 0.25); X("typing", t0 + 0.35, 0.25); X("impact-bass-2", t0 + 0.35 + cd, 0.35); punch(t0 + 0.35 + cd, 1.03, 10)
    elif kind == "bars":
        bars, note = v[1], v[2]; mx = max(x[1] for x in bars); nb = len(bars); bw = 230; gap = 120
        HM = 400 if any(x[3] for x in bars) else 520
        x0 = (860 - nb * bw - (nb - 1) * gap) / 2
        for k, (lab, val, col, cr, vt) in enumerate(bars):
            h = max(22, round(HM * val / mx)); x = x0 + k * (bw + gap)
            body.append(f'<div class="bar" id="{g}b{k}" style="left:{x:.0f}px;top:{720-h}px;height:{h}px;width:{bw}px;background:{col}"></div>')
            body.append(f'<div class="bv" id="{g}v{k}" style="left:{x-60:.0f}px;top:{720-h-84}px;width:{bw+120}px;white-space:nowrap;{'font-size:44px;' if len(vt)>7 else ''}">{vt}</div>')
            if cr: body.append(f'<img class="stk bc" id="{g}c{k}" src="assets/img/{cr}.png" style="left:{x+bw/2-(70 if cr!="pl" else 105):.0f}px;top:{720-h-84-(150 if cr!="pl" else 105)}px;height:{140 if cr!="pl" else 90}px"/>')
            body.append(f'<div class="bl" id="{g}l{k}" style="left:{x-60:.0f}px;width:{bw+120}px">{lab}</div>')
            tb = t0 + 0.25 + k * 0.55
            J(f'tl.fromTo("#{g}b{k}",{{scaleY:0}},{{scaleY:1,duration:0.7,ease:"power3.out",immediateRender:false}},{tb:.3f});tl.set("#{g}b{k}",{{scaleY:0}},0);')
            popin(f"#{g}v{k}", tb + 0.6, 0.3, 20); popin(f"#{g}l{k}", tb, 0.3, 10)
            if cr: slam(f"#{g}c{k}", tb + 0.55, -5, 1.8)
            X("whoosh", tb, 0.3); X("pop", tb + 0.6, 0.35)
        body.append(f'<div class="base"></div><div class="note" id="{g}t">{note}</div>')
        popin(f"#{g}t", t0 + 0.2, 0.3, 10)
    elif kind == "stamp":
        txt, col, cr = v[1:]; fs = min(170, int(1160 / max(4, len(txt))))
        fg = "#111" if col == Y else "#fff"
        crh = f'<div id="{g}c" style="position:relative;z-index:1">{sticker(cr, 280 if cr!="pl" else 170)}</div>' if cr else ""
        body.append(f'<div class="c col">{crh}<div class="stamp" id="{g}s" style="position:relative;z-index:2;font-size:{fs}px;background:{col};color:{fg};margin-top:{-8 if cr else 0}px">{txt}</div></div>')
        if cr: slam(f"#{g}c", t0 + 0.1, 4, 1.8); float_(f"#{g}c img", t0 + 0.4, t1 - t0 - 0.5)
        tt = t0 + (0.55 if cr else 0.25); slam(f"#{g}s", tt, -7)
        punch(tt + 0.16, 1.05, 18); X("impact-bass-2", tt, 0.45)
        if cr: X("pop", t0 + 0.12, 0.35)
    elif kind == "crests":
        keys = v[1]; nk = len(keys)
        for k, key in enumerate(keys):
            row, ci = (0, k) if k < 3 else (1, k - 3); ncol = 3 if row == 0 else nk - 3
            x = 430 + (ci - (ncol - 1) / 2) * 280; y = 230 + row * 300
            body.append(f'<div class="ab" id="{g}k{k}" style="left:{x-130:.0f}px;top:{y-125:.0f}px;width:260px;height:250px;display:flex;align-items:center;justify-content:center"><img class="stk" src="assets/img/{key}.png" style="max-height:250px;max-width:250px"/></div>')
            tk = word_t(n, NAMEW.get(key, key)) or (t0 + 0.4 + k * 0.4)
            slam(f"#{g}k{k}", tk, [-8, 5, -3, 7, -6][k % 5], 2.0); X("pop", tk, 0.4); punch(tk + 0.16, 1.025, 8)
    elif kind == "photo":
        key, cr, cap = v[1:]
        if HAVE_PHOTO:
            body.append(f'<div class="c col"><div class="ph" id="{g}p"><img src="assets/img/p_{key}.png"/></div><div class="chip" id="{g}t" style="margin-top:-20px;position:relative">{cap}</div></div>')
            body.append(f'<img class="stk ab" id="{g}c" src="assets/img/{cr}.png" style="height:190px;left:620px;top:430px"/>')
        else:
            body.append(f'<div class="c col"><div id="{g}p">{sticker(cr, 400)}</div><div class="chip" id="{g}t" style="margin-top:30px">{cap}</div></div><i id="{g}c"></i>')
        slam(f"#{g}p", t0 + 0.12, 0, 1.6); slam(f"#{g}c", t0 + 0.45, 8, 2.0); popin(f"#{g}t", t0 + 0.7, 0.3, 20)
        float_(f"#{g}p", t0 + 0.5, t1 - t0 - 0.6)
        X("whoosh-cinematic", t0, 0.35); X("pop", t0 + 0.45, 0.4); punch(t0 + 0.28, 1.05, 12)
        mu = word_t(n, "Manchester", 2)
        if mu:
            body.append(f'<img class="stk ab" id="{g}m" src="assets/img/manutd.png" style="height:150px;left:{40 if HAVE_PHOTO else 110}px;top:{560 if HAVE_PHOTO else 110}px"/>')
            slam(f"#{g}m", mu, -8, 2.0); X("pop", mu, 0.35)
    elif kind in ("pyramid", "split"):
        nt, hi, note = (4, [], "THE OLD WAY · MONEY SHARED") if kind == "split" else v[1:]
        names = TIERS4 if act == 1 else TIERS5
        for k in range(nt):
            w = 380 + k * 120; x = 430 - w / 2; y = 140 + k * 112
            lit = k in hi and kind == "pyramid"
            body.append(f'<div class="tier{" lit" if lit else ""}" id="{g}r{k}" style="left:{x:.0f}px;top:{y}px;width:{w}px">{names[k]}</div>')
            tk = t0 + 0.2 + (nt - 1 - k) * 0.22
            J(f'tl.fromTo("#{g}r{k}",{{opacity:0,y:30,scaleX:0.6}},{{opacity:1,y:0,scaleX:1,duration:0.35,ease:"back.out(1.6)",immediateRender:false}},{tk:.3f});tl.set("#{g}r{k}",{{opacity:0}},0);')
            X("click-soft", tk, 0.35)
        body.append(f'<div class="note" id="{g}t">{note}</div>'); popin(f"#{g}t", t0 + 0.3, 0.3, 10)
        if kind == "pyramid" and note == "STRETCHED":
            for k in range(1, nt):
                J(f'tl.to("#{g}r{k}",{{scaleX:1.22,scaleY:0.8,duration:0.9,ease:"sine.inOut",yoyo:true,repeat:1}},{t0+1.6+k*0.1:.3f});')
            X("riser", t0 + 1.4, 0.3)
        if kind == "pyramid" and act == 1:  # money trickling down every tier
            for k in range(6):
                body.append(f'<div class="coin" id="{g}m{k}" style="left:{400+(k%3-1)*90}px;top:150px">£</div>')
                J(f'tl.fromTo("#{g}m{k}",{{opacity:0,y:0}},{{opacity:1,y:{120+(k%4)*110},duration:1.2,ease:"power1.in",immediateRender:false}},{t0+1.2+k*0.35:.3f});tl.set("#{g}m{k}",{{opacity:0}},0);tl.to("#{g}m{k}",{{opacity:0,duration:0.2}},{t0+2.3+k*0.35:.3f});')
        if kind == "split":
            ts = word_t(n, "break") or t0 + 1.0
            J(f'tl.to("#{g}r0",{{y:-150,rotation:-5,background:"{Y}",color:"#111",duration:0.5,ease:"back.out(1.4)"}},{ts:.3f});')
            J(f'tl.to("#{g}t",{{opacity:0,duration:0.2}},{ts:.3f});')
            body.append(f'<div class="cut" id="{g}x"></div>')
            J(f'tl.fromTo("#{g}x",{{scaleX:0,opacity:1}},{{scaleX:1,duration:0.25,ease:"power2.out",immediateRender:false}},{ts-0.1:.3f});tl.set("#{g}x",{{opacity:0}},0);')
            tm = word_t(n, "only") or ts + 1
            body.append(f'<div class="bv" id="{g}o" style="left:520px;top:-40px;width:340px;font-size:64px">£ £ £</div>'); popin(f"#{g}o", tm, 0.3, 20)
            X("whoosh-cinematic", ts - 0.1, 0.4); X("impact-bass-1", ts + 0.2, 0.4); punch(ts + 0.2, 1.04, 16)
    elif kind == "vs":
        sub = v[1]
        body.append(f'<div class="ab" id="{g}a" style="left:0px;top:150px;width:360px;height:420px;display:flex;align-items:center;justify-content:center"><img class="stk" src="assets/img/arsenal.png" style="max-height:400px;max-width:340px"/></div>')
        body.append(f'<div class="ab" id="{g}b" style="left:500px;top:150px;width:360px;height:420px;display:flex;align-items:center;justify-content:center"><img class="stk" src="assets/img/spurs.png" style="max-height:400px;max-width:300px"/></div>')
        body.append(f'<div class="vsx" id="{g}x">VS</div><div class="chip vsub" id="{g}s">{sub}</div>')
        if t0 < 0.05:  # frame 0: already on screen and moving
            J(f'tl.fromTo("#{g}a",{{scale:1.22,rotation:-14,x:-60}},{{scale:1,rotation:-5,x:0,duration:0.7,ease:"back.out(1.6)"}},0);')
            J(f'tl.fromTo("#{g}b",{{scale:1.22,rotation:14,x:60}},{{scale:1,rotation:5,x:0,duration:0.7,ease:"back.out(1.6)"}},0.04);')
            J(f'tl.fromTo("#{g}x",{{scale:2.2,rotation:-10}},{{scale:1,rotation:-6,duration:0.3,ease:"power4.in"}},0);')
            X("impact-bass-2", 0.0, 0.45); X("pop", 0.06, 0.4); punch(0.3, 1.05, 14)
        else:
            slam(f"#{g}a", t0 + 0.1, -5, 1.8); slam(f"#{g}b", t0 + 0.3, 5, 1.8); slam(f"#{g}x", t0 + 0.45, -6, 2.2)
            X("pop", t0 + 0.1, 0.4); X("pop", t0 + 0.3, 0.4); X("impact-bass-1", t0 + 0.45, 0.35); punch(t0 + 0.6, 1.04, 10)
        popin(f"#{g}s", t0 + (0.5 if t0 < 0.05 else 0.7), 0.3, 20)
        float_(f"#{g}a img", t0 + 0.6, t1 - t0 - 0.7); float_(f"#{g}b img", t0 + 0.9, t1 - t0 - 1.0)
    elif kind == "map":
        step = v[1]
        notes = {"woolwich": "SOUTH-EAST LONDON · SOUTH OF THE THAMES", "move": "1913 · WOOLWICH → HIGHBURY", "dist": "HIGHBURY ↔ WHITE HART LANE · ABOUT 4 MILES"}
        body.append('<svg class="ab" style="left:0;top:0" width="860" height="780" viewBox="0 0 860 780">'
                    '<path d="M0 470 C140 430 220 560 360 520 C470 490 520 420 640 470 C720 505 780 560 860 540" fill="none" stroke="#3d7cc9" stroke-width="46" stroke-linecap="round" opacity=".9"/>'
                    '<text x="60" y="420" fill="#9cc3f0" font-family="JetBrains Mono" font-weight="700" font-size="26" letter-spacing="3">RIVER THAMES</text>'
                    f'<path id="{g}ar" d="M690 640 C700 520 560 420 380 300" fill="none" stroke="#F2C200" stroke-width="10" stroke-dasharray="600" stroke-linecap="round" opacity="0"/>'
                    f'<line id="{g}ru" x1="380" y1="300" x2="470" y2="105" stroke="#fff" stroke-width="8" stroke-dasharray="300" stroke-linecap="round" opacity="0"/></svg>')
        body.append(f'<div class="pin" id="{g}pw" style="left:690px;top:640px"><i></i><span>WOOLWICH</span></div>')
        body.append(f'<div class="pin" id="{g}ph" style="left:380px;top:300px"><i></i><span>HIGHBURY</span></div>')
        body.append(f'<div class="pin" id="{g}pt" style="left:470px;top:105px"><i></i><span>WHITE HART LANE</span></div>')
        body.append(f'<div class="note" id="{g}t" style="top:auto;bottom:-6px">{notes[step]}</div>')
        body.append(f'<div class="ab dist" id="{g}d" style="left:470px;top:190px">≈ 4 MILES</div>')
        body.append(f'<img class="stk ab" id="{g}ca" src="assets/img/arsenal.png" style="height:150px;left:190px;top:240px"/>')
        body.append(f'<img class="stk ab" id="{g}cs" src="assets/img/spurs.png" style="height:150px;left:620px;top:20px"/>')
        body.append('<div class="ab small" style="right:10px;bottom:60px">MAP NOT TO SCALE</div>')
        hide = {"woolwich": ["pt", "ph", "d", "cs", "ca"], "move": ["pt", "d", "cs", "ca", "ph"], "dist": ["pw", "d"]}[step]
        for k in hide: J(f'tl.set("#{g}{k}",{{opacity:0}},0);')
        popin(f"#{g}t", t0 + 0.15, 0.3, 10)
        if step == "woolwich":
            slam(f"#{g}pw", t0 + 0.2, 0, 1.8); X("pop", t0 + 0.2, 0.4)
            J(f'tl.fromTo("#{g}pw i",{{scale:1}},{{scale:1.35,duration:0.5,yoyo:true,repeat:{max(1,int((t1-t0)/0.5))},ease:"sine.inOut"}},{t0+0.5:.3f});')
        elif step == "move":
            J(f'tl.set("#{g}ar",{{opacity:1}},{t0+0.3:.3f});tl.fromTo("#{g}ar",{{strokeDashoffset:600}},{{strokeDashoffset:0,duration:1.2,ease:"power2.inOut",immediateRender:false}},{t0+0.3:.3f});')
            J(f'tl.set("#{g}ph",{{opacity:1}},{t0+1.4:.3f});tl.set("#{g}ca",{{opacity:1}},{t0+1.6:.3f});')
            J(f'tl.fromTo("#{g}ph",{{scale:1.8}},{{scale:1,duration:0.16,ease:"power4.in",immediateRender:false}},{t0+1.4:.3f});tl.fromTo("#{g}ca",{{scale:1.8,rotation:-12}},{{scale:1,rotation:-6,duration:0.16,ease:"power4.in",immediateRender:false}},{t0+1.6:.3f});')
            X("whoosh", t0 + 0.3, 0.35); X("pop", t0 + 1.4, 0.4); X("pop", t0 + 1.6, 0.4)
            J(f'tl.to("#{g}pw",{{opacity:0.35,duration:0.4}},{t0+1.5:.3f});')
        else:
            slam(f"#{g}ph", t0 + 0.1, 0, 1.6); slam(f"#{g}ca", t0 + 0.25, -6, 1.8)
            slam(f"#{g}pt", t0 + 0.55, 0, 1.6); slam(f"#{g}cs", t0 + 0.7, 6, 1.8)
            J(f'tl.set("#{g}ru",{{opacity:1}},{t0+0.9:.3f});tl.fromTo("#{g}ru",{{strokeDashoffset:300}},{{strokeDashoffset:0,duration:0.6,immediateRender:false}},{t0+0.9:.3f});')
            tm = max(t0 + 1.3, word_t(n, "miles", 1) or 0); J(f'tl.set("#{g}d",{{opacity:1}},{tm:.3f});'); J(f'tl.fromTo("#{g}d",{{scale:2}},{{scale:1,duration:0.2,ease:"power4.in",immediateRender:false}},{tm:.3f});')
            X("pop", t0 + 0.1, 0.35); X("pop", t0 + 0.55, 0.35); X("impact-bass-1", tm, 0.35); punch(tm + 0.1, 1.04, 10)
        float_(f"#{g}ca", t0 + 1.8, t1 - t0 - 2); float_(f"#{g}cs", t0 + 1.9, t1 - t0 - 2.1)
    elif kind == "table":
        title, trs = v[1], v[2]
        body.append(f'<div class="note" id="{g}t">{title}</div>')
        for k, (pos, name, hi) in enumerate(trs):
            cls = " lit" if hi == 1 else " red" if hi == 2 else ""
            y = 90 + k * 130
            body.append(f'<div class="trow{cls}" id="{g}r{k}" style="top:{y}px"><b>{pos}</b>{name}</div>')
            tk = t0 + 0.2 + k * 0.25
            J(f'tl.fromTo("#{g}r{k}",{{opacity:0,x:120}},{{opacity:1,x:0,duration:0.35,ease:"back.out(1.6)",immediateRender:false}},{tk:.3f});tl.set("#{g}r{k}",{{opacity:0}},0);')
            X("click-soft", tk, 0.35)
            if hi:
                th = tk + 0.6
                J(f'tl.fromTo("#{g}r{k}",{{scale:1}},{{scale:1.08,duration:0.18,yoyo:true,repeat:1,immediateRender:false}},{th:.3f});'); X("impact-bass-1", th, 0.3)
        popin(f"#{g}t", t0 + 0.1, 0.3, 10)
    elif kind == "score":
        hn, hs, an, as_, date, note = v[1:]
        ck = lambda nm: "spurs" if nm == "TOTTENHAM" else "arsenal"
        body.append(f'<div class="note" id="{g}t">{date}</div>')
        body.append(f'<div class="scard" id="{g}c"><div class="sc"><img class="stk" src="assets/img/{ck(hn)}.png"/><span>{hn}</span></div>'
                    f'<div class="sn"><b id="{g}h">{hs}</b><i>–</i><b id="{g}w">{as_}</b></div>'
                    f'<div class="sc"><img class="stk" src="assets/img/{ck(an)}.png"/><span>{an}</span></div></div>')
        body.append(f'<div class="chip snote" id="{g}n">{note}</div>')
        popin(f"#{g}t", t0 + 0.1, 0.3, 10); slam(f"#{g}c", t0 + 0.2, -2, 1.5)
        J(f'tl.fromTo("#{g}h,#{g}w",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:"power4.in",stagger:0.25,immediateRender:false}},{t0+0.6:.3f});tl.set("#{g}h,#{g}w",{{opacity:0}},0);')
        popin(f"#{g}n", t0 + 1.2, 0.3, 20)
        X("whoosh", t0 + 0.15, 0.35); X("impact-bass-2", t0 + 0.6, 0.4); X("pop", t0 + 1.2, 0.35); punch(t0 + 0.8, 1.05, 14)
        float_(f"#{g}c", t0 + 1.4, t1 - t0 - 1.5)
    elif kind == "quote":
        q, who = v[1:]
        body.append(f'<div class="c"><div class="quote" id="{g}q"><i>“</i>{q}<div class="who">{who}</div></div></div>')
        J(f'tl.fromTo("#{g}q",{{opacity:0,rotation:-6,y:60}},{{opacity:1,rotation:-2,y:0,duration:0.45,ease:"back.out(1.5)",immediateRender:false}},{t0+0.15:.3f});tl.set("#{g}q",{{opacity:0}},0);')
        X("whoosh", t0 + 0.1, 0.3); X("key-press", t0 + 0.5, 0.3)
    elif kind == "chips":
        for k, c in enumerate(v[1]):
            body.append(f'<div class="chip big" id="{g}h{k}" style="top:{180+k*150}px">{c}</div>')
            tk = t0 + 0.3 + k * min(1.1, (t1 - t0 - 1) / max(1, len(v[1])))
            J(f'tl.fromTo("#{g}h{k}",{{opacity:0,x:160,rotation:4}},{{opacity:1,x:0,rotation:[-2,1.5,-1][{k%3}],duration:0.35,ease:"back.out(1.7)",immediateRender:false}},{tk:.3f});tl.set("#{g}h{k}",{{opacity:0}},0);')
            X("pop", tk, 0.4)
    elif kind == "big":
        txt, sub, col = v[1:]; fs = min(260, int(1700 / max(2, len(txt))))
        body.append(f'<div class="c col"><div class="cnt" id="{g}n" style="font-size:{fs}px;color:{col}">{txt}</div><div class="sub" id="{g}s">{sub}</div></div>')
        slam(f"#{g}n", t0 + 0.2, -3, 2.2); popin(f"#{g}s", t0 + 0.5, 0.3, 20)
        X("impact-bass-1", t0 + 0.2, 0.45); punch(t0 + 0.36, 1.05, 14)
    elif kind in ("mystery", "reveal"):
        key = v[1]
        body.append(f'<div class="c" id="{g}a"><img class="stk sil" id="{g}i" src="assets/img/{key}.png" style="height:440px"/><div class="q" id="{g}q">?</div></div>')
        slam(f"#{g}a", t0 + 0.15, -3, 1.6)
        if kind == "mystery":
            J(f'tl.fromTo("#{g}q",{{rotation:-8}},{{rotation:8,duration:0.5,ease:"sine.inOut",yoyo:true,repeat:{max(1,int((t1-t0)/0.5))}}},{t0+0.4:.3f});')
            X("riser", t0, 0.3); X("impact-bass-2", t0 + 0.15, 0.35)
        else:
            tr = t0 + min(1.6, (t1 - t0) * 0.45)
            body.append(f'<div class="flash" id="{g}f"></div>')
            J(f'tl.to("#{g}i",{{filter:"brightness(1) drop-shadow(0 12px 0 rgba(0,0,0,.35))",duration:0.05}},{tr:.3f});tl.to("#{g}q",{{opacity:0,scale:2,duration:0.2}},{tr:.3f});')
            J(f'tl.fromTo("#{g}f",{{opacity:0.9}},{{opacity:0,duration:0.5,immediateRender:false}},{tr:.3f});tl.set("#{g}f",{{opacity:0}},0);')
            X("riser", t0, 0.3); X("sparkle", tr, 0.45); X("impact-bass-1", tr, 0.5); punch(tr, 1.06, 18)
    elif kind == "verdict":
        yn, col, lab = v[1:]
        body.append(f'<div class="c col"><div class="chip" id="{g}l">{lab}</div><div class="stamp" id="{g}s" style="font-size:{240 if VERT else 165}px;background:{col};color:#fff;margin-top:30px">{yn}</div></div>')
        popin(f"#{g}l", t0 + 0.15, 0.3, 20); tt = word_t(n, yn.lower()) or t0 + 0.6; slam(f"#{g}s", tt, -6)
        punch(tt + 0.16, 1.06, 20); X("impact-bass-2", tt, 0.5)
        body.append(f'<img class="stk ab" id="{g}b" src="assets/img/arsenal.png" style="height:150px;left:90px;top:560px"/><img class="stk ab" id="{g}c" src="assets/img/spurs.png" style="height:150px;left:680px;top:560px"/>')
        slam(f"#{g}b", tt + 0.4, -6, 2); slam(f"#{g}c", tt + 0.55, 6, 2); X("pop", tt + 0.4, 0.35); X("pop", tt + 0.55, 0.35)
    elif kind == "chapter":
        num, title = v[1:]
        ws = title.split()
        spans = " ".join(f'<span class="w" id="{g}w{k}">{w}</span>' for k, w in enumerate(ws))
        body.append(f'<div class="chap"><div class="cnum" id="{g}n">{num}</div><div class="ckick" id="{g}k">{(f"PART {num} OF 4" if VERT else "CHAPTER " + num) if num else "OFFSIDE STORIES"}</div><div class="ctit">{spans}<div class="cbar" id="{g}u"></div></div></div>')
        J(f'tl.fromTo("#{g}n",{{opacity:0,x:200}},{{opacity:1,x:0,duration:0.6,ease:"expo.out",immediateRender:false}},{t0+0.1:.3f});tl.set("#{g}n",{{opacity:0}},0);')
        popin(f"#{g}k", t0 + 0.15, 0.3, 10)
        span = max(0.6, min(1.6, e[n] - s[n] - 0.3))
        for k in range(len(ws)):
            tk = max(s[n], t0 + 0.25) + span * k / len(ws)
            J(f'tl.fromTo("#{g}w{k}",{{opacity:0,y:40,scale:1.3}},{{opacity:1,y:0,scale:1,duration:0.14,ease:"power2.out",immediateRender:false}},{tk:.3f});tl.set("#{g}w{k}",{{opacity:0}},0);')
        J(f'tl.fromTo("#{g}u",{{scaleX:0}},{{scaleX:1,duration:0.5,ease:"power3.out",immediateRender:false}},{t0+0.3+span:.3f});tl.set("#{g}u",{{scaleX:0}},0);')
        X("whoosh-cinematic", t0, 0.45); X("impact-bass-1", t0 + 0.3 + span, 0.45); punch(t0 + 0.3 + span, 1.04, 10)
    elif kind == "next":
        body.append(f'<div class="chap"><div class="ckick" id="{g}k">WATCH NEXT</div><div class="nextc" id="{g}c"><div class="nk">LONG-FORM · THE RULE BEHIND FREE TRANSFERS</div><div class="nt">{v[1]}</div><div class="np">▶</div></div></div>')
        popin(f"#{g}k", t0 + 0.1, 0.3, 10); slam(f"#{g}c", t0 + 0.3, -2, 1.4); X("whoosh", t0, 0.35); X("pop", t0 + 0.3, 0.4)
    cls = "stage full" if full else "stage"
    html.append(f'<div class="{cls}" id="{g}">{"".join(body)}</div>')
    J(f'tl.set("#{g}",{{opacity:0}},0);tl.set("#{g}",{{opacity:1}},{t0:.3f});' + (f'tl.to("#{g}",{{opacity:0,duration:0.15}},{t1-0.1:.3f});' if t1 < TOTAL else ""))
    if full:
        J(f'tl.to("#hl,.strip",{{opacity:0,duration:0.15}},{t0:.3f});tl.to("#hl,.strip",{{opacity:1,duration:0.15}},{t1-0.05:.3f});' if t1 < TOTAL else f'tl.to("#hl,.strip",{{opacity:0,duration:0.15}},{t0:.3f});')

# headlines (chapter/next lines show their own title instead)
hl = []
for n, r in enumerate(rows):
    if r[5] is not None and r[5][0] == "chapter": continue
    before = len(html); headline(n); hl.append(html.pop())
# slow drifting light so no two frames match
J(f'tl.fromTo("#glow",{{x:-260,y:40}},{{x:260,y:-40,duration:{TOTAL},ease:"none"}},0);')

SRC = {0: "Sources: Wikipedia · arsenal.com · Sky Sports · ESPN · full list in the description",
       1: "Sources: Wikipedia · arsenal.com · AISA · Sky Sports · woolwicharsenal.co.uk",
       2: "Sources: arsenal.com · Sky Sports · Wikipedia · rsssf.org",
       3: "Sources: Wikipedia · arsenal.com · FourFourTwo · ESPN · Sky Sports · goal.com"}
CRED = ""
if False:
    CRED = '<div class="cred" id="cred">Photo: vesselinho, "Brian Deane Jarmo Kekäläinen", Wikimedia Commons, CC BY 3.0, cut out</div>'
    gi = [i for i, (n, v) in enumerate(groups) if v[0] == "photo"][0]
    J(f'tl.set("#cred",{{opacity:0}},0);tl.set("#cred",{{opacity:1}},{s[groups[gi][0]]:.3f});tl.set("#cred",{{opacity:0}},{s[groups[gi+1][0]]-0.05:.3f});')

exec(open(os.path.join(HERE, "rig.py")).read())
import numpy as _np, soundfile as _sf
_sr = 24000; _vo = _np.zeros(int((TOTAL + 1) * _sr))
for p_ in S:
    a_, _ = _sf.read(f"{VO}/p{p_['i']:03d}.wav"); a_ = a_ if a_.ndim == 1 else a_.mean(1); k_ = int(p_["start"] * _sr); _vo[k_:k_ + len(a_)] += a_[:len(_vo) - k_]
_hop = _sr // 15; _rms = [float(_np.sqrt(_np.mean(_vo[k:k + _hop] ** 2) + 1e-12)) for k in range(0, len(_vo), _hop)]
_thr = max(_rms) * 0.12; _prev = None
for k, r_ in enumerate(_rms):
    st_ = r_ > _thr
    if st_ != _prev:
        J(f'tl.set("#mouth",{{opacity:{int(st_)}}},{k/15:.3f});tl.set("#mClosed",{{opacity:{int(not st_)}}},{k/15:.3f});'); _prev = st_
POSEK = {"vs": "count", "map": "point", "table": "point", "score": "up", "bars": "point", "count": "count", "big": "count", "stamp": "point",
         "chips": "shrug", "quote": "rest", "verdict": "both", "chapter": "up", "next": "point", "logo": "up"}
J(pose("wave", 0.0, 0.01))
J(f'tl.fromTo("#foreR",{{rotation:-30}},{{rotation:10,duration:0.28,yoyo:true,repeat:5,ease:"sine.inOut"}},0);')
J(f'tl.fromTo("#avbody,#armL,#armR",{{y:0}},{{y:-6,duration:0.5,ease:"sine.inOut",repeat:{int(TOTAL/0.5)-1},yoyo:true}},0);')
J(f'tl.fromTo("#av",{{rotation:-1.2}},{{rotation:1.2,duration:1.9,ease:"sine.inOut",repeat:{int(TOTAL/1.9)},yoyo:true}},0);')
for gi_, (n_, v_) in enumerate(groups):
    tp = max(1.8, s[n_] - 0.05) if n_ else None
    if tp is None: continue
    kk = v_[0]
    pn = POSEK.get("bars" if kk == "vote" else kk, "point")
    if gi_ % 4 == 3 and pn == "point": pn = "count"
    J(pose(pn, tp))
    if pn in ("point", "count"): J(f'tl.to("#foreL",{{rotation:6,duration:0.22,yoyo:true,repeat:3,ease:"sine.inOut"}},{tp+0.45:.3f});')
    if kk in ("stamp", "verdict", "big"): J(f'tl.to("#brows",{{y:-14,duration:0.12,yoyo:true,repeat:1,repeatDelay:0.45}},{tp+0.2:.3f});')
for n_ in range(len(S)):
    J(f'tl.to("#head",{{rotation:{[-5, 4, -3, 6, -2, 3][n_ % 6]},duration:0.35,ease:"sine.inOut"}},{s[n_]:.3f});')
J('tl.set("#head",{rotation:0},0);tl.set("#mouth",{opacity:0},0);tl.set("#mClosed",{opacity:1},0);')
AV = avatar_html(open("/home/user/portfolio/offside-stories/avatar/avatar.svg").read())
SENDV = {0: "SEND THIS TO A SPURS FAN 👀", 1: "SEND THIS TO AN ARSENAL FAN 👀", 2: "SEND THIS TO A SPURS FAN 👀", 3: "SEND THIS TO AN ARSENAL FAN 👀"}
SEND = ""
if VERT:
    SEND = f'<div class="send" id="send">{SENDV[act]}</div>'
    ts_ = s[-1] - 0.05
    J(f'tl.fromTo("#send",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.25,ease:"back.out(2)",immediateRender:false}},{ts_:.3f});tl.set("#send",{{opacity:0}},0);')
    X("pop", ts_, 0.35)
PITCH = '<svg id="pitch" viewBox="0 0 1920 1080"><g fill="none" stroke="#fff" stroke-width="4"><rect x="60" y="40" width="1800" height="1000"/><line x1="960" y1="40" x2="960" y2="1040"/><circle cx="960" cy="540" r="150"/><rect x="60" y="290" width="240" height="500"/><rect x="1620" y="290" width="240" height="500"/></g></svg>'
PILL = ENDB = VCSS = ""
if VERT:
    PITCH = '<svg id="pitch" viewBox="0 0 1080 1920"><g fill="none" stroke="#fff" stroke-width="4"><rect x="40" y="40" width="1000" height="1840"/><line x1="40" y1="960" x2="1040" y2="960"/><circle cx="540" cy="960" r="150"/><rect x="290" y="40" width="500" height="240"/><rect x="290" y="1640" width="500" height="240"/></g></svg>'
    PILL = f'<div class="ppill">PART {act + 1}/4</div>'
    if act < 3:
        ENDB = f'<div class="endb" id="endb">PART {act + 2} NEXT &rarr; ON OUR PAGE</div>'
        tb_ = min(TOTAL - 3.2, s[-1] + 0.6)
        J(f'tl.fromTo("#endb",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.4,ease:"back.out(1.8)",immediateRender:false}},{tb_:.3f});tl.set("#endb",{{opacity:0}},0);')
        X("pop", tb_, 0.35)
    VCSS = """
#glow{left:-60px;top:560px;width:1200px;height:1100px}
.strip{top:70px;left:80px;right:80px;font-size:24px}
.ppill{position:absolute;left:80px;top:140px;background:#F2C200;color:#111;font:900 34px 'Inter',sans-serif;padding:8px 22px;border-radius:12px;z-index:6;box-shadow:0 6px 0 rgba(0,0,0,.35)}
.ln{left:80px;top:250px;width:920px}
.stage{left:110px;top:560px;transform:scale(.95);transform-origin:50% 0}
.stage.full{transform:none}
.cnum{right:60px;top:820px;font-size:420px;letter-spacing:-14px}
#avw{left:540px;top:1250px;transform:scale(.88)}
.send{position:absolute;left:40px;width:520px;top:1330px;background:#fff;color:#111;font:900 40px/1.15 'Inter',sans-serif;padding:18px 20px;border-radius:14px;z-index:20;box-shadow:0 8px 0 rgba(0,0,0,.4);transform:rotate(-2deg)}
.ckick{left:80px;top:400px}
.ctit{left:80px;top:470px;width:920px;font-size:90px;letter-spacing:-3px}
.nextc{left:90px;top:640px;width:900px}
.src{left:40px;right:560px;bottom:36px;font-size:16px}
.endb{position:absolute;left:40px;width:520px;top:1560px;text-align:center;background:#F2C200;color:#111;font:900 40px 'Inter',sans-serif;padding:14px 0;border-radius:14px;z-index:20;box-shadow:0 8px 0 rgba(0,0,0,.4);opacity:0}
"""
page = f'''<!doctype html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width={W}, height={H}"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#08142a}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(ellipse at 62% 48%,#1d3f66 0%,#0f2440 58%,#08142a 100%);font-family:'Inter',sans-serif}}
#glow{{position:absolute;left:700px;top:120px;width:1100px;height:800px;border-radius:50%;background:radial-gradient(closest-side,rgba(80,140,210,.22),rgba(80,140,210,0));}}
#pitch{{position:absolute;inset:0;opacity:.07}}
#cam{{position:absolute;inset:0;transform-origin:60% 50%}}
.strip{{position:absolute;top:56px;left:110px;right:110px;display:flex;justify-content:space-between;font:600 26px 'JetBrains Mono',monospace;color:rgba(255,255,255,.75);letter-spacing:1px;z-index:5}}
.strip b{{color:{Y};font-weight:800}}
#hl{{position:absolute;inset:0;z-index:6}}
.ln{{position:absolute;left:110px;top:240px;width:800px;font-weight:800;line-height:1.12;color:#fff;letter-spacing:-1.2px}}
.w{{display:inline-block}}
.hot{{background:{Y};color:#111;padding:0 10px;border-radius:6px}}
.stage{{position:absolute;left:960px;top:170px;width:860px;height:780px;z-index:4}}
.stage.full{{left:0;top:0;width:{W}px;height:{H}px;z-index:9;background:radial-gradient(ellipse at 70% 50%,#173a63 0%,#0b1d36 60%,#060f20 100%)}}
.c{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}
.col{{flex-direction:column}}
.stk{{filter:drop-shadow(0 12px 0 rgba(0,0,0,.35))}}
.ab{{position:absolute}}
.sil{{filter:brightness(0) drop-shadow(0 12px 0 rgba(0,0,0,.35))}}
.q{{position:absolute;font:900 300px 'Inter',sans-serif;color:{Y};text-shadow:0 10px 0 rgba(0,0,0,.5)}}
.flash{{position:absolute;inset:-200px;background:#fff;opacity:0}}
.cnt{{font:900 200px/1 'Inter',sans-serif;color:{Y};letter-spacing:-6px;text-shadow:0 10px 0 rgba(0,0,0,.4);white-space:nowrap}}
.sub{{margin-top:26px;font:700 32px 'JetBrains Mono',monospace;color:#fff;background:rgba(255,255,255,.12);padding:8px 18px;border-radius:8px}}
.bar{{position:absolute;transform-origin:50% 100%;border:6px solid #fff;border-bottom:none;border-radius:14px 14px 0 0;box-shadow:0 8px 0 rgba(0,0,0,.3)}}
.bv{{position:absolute;text-align:center;font:900 64px 'Inter',sans-serif;color:#fff;letter-spacing:-2px;text-shadow:0 6px 0 rgba(0,0,0,.4)}}
.bl{{position:absolute;top:740px;text-align:center;font:700 28px 'JetBrains Mono',monospace;color:rgba(255,255,255,.85)}}
.base{{position:absolute;left:40px;top:716px;width:780px;height:8px;background:#fff;border-radius:4px}}
.note{{position:absolute;left:0;right:0;top:-10px;text-align:center;font:700 26px 'JetBrains Mono',monospace;color:{Y};letter-spacing:1px}}
.stamp{{font:900 160px/1 'Inter',sans-serif;letter-spacing:-5px;border:12px solid #fff;border-radius:26px;padding:16px 34px 12px;box-shadow:0 14px 0 rgba(0,0,0,.35);white-space:nowrap}}
.chip{{font:900 40px/1.1 'Inter',sans-serif;color:#111;background:#fff;border-radius:14px;padding:12px 24px;box-shadow:0 10px 0 rgba(0,0,0,.35);white-space:nowrap}}
.chip.big{{position:absolute;left:60px;font-size:58px;padding:16px 30px}}
.ph{{width:500px;height:500px;border-radius:50%;border:16px solid #fff;overflow:hidden;background:#0f2440;box-shadow:0 14px 0 rgba(0,0,0,.35)}}
.ph img{{width:100%;height:100%;object-fit:cover;object-position:50% 20%}}
.ini{{width:100%;height:100%;display:flex;align-items:center;justify-content:center;font:900 200px 'Inter';color:{Y}}}
.tier{{position:absolute;height:96px;border:5px solid #fff;border-radius:12px;background:#1f4f82;color:#fff;font:800 34px/86px 'JetBrains Mono',monospace;text-align:center;box-shadow:0 8px 0 rgba(0,0,0,.3);white-space:nowrap;transform-origin:50% 50%}}
.tier.lit{{background:{Y};color:#111}}
.cut{{position:absolute;left:150px;top:245px;width:560px;height:8px;background:{RED};transform-origin:0 50%;opacity:0}}
.coin{{position:absolute;width:60px;height:60px;border-radius:50%;background:{Y};border:5px solid #fff;font:900 36px/50px 'Inter';text-align:center;color:#111;z-index:3}}
.quote{{position:relative;width:780px;background:#fbf8f1;color:#111;border-radius:18px;padding:60px 54px 40px;font:800 48px/1.2 'Inter',sans-serif;letter-spacing:-1px;box-shadow:0 16px 0 rgba(0,0,0,.35)}}
.quote i{{position:absolute;left:30px;top:-70px;font:900 220px/1 'Inter';color:{Y};font-style:normal}}
.who{{margin-top:26px;font:700 26px 'JetBrains Mono',monospace;color:#555}}
.chap{{position:absolute;inset:0}}
.cnum{{position:absolute;right:120px;top:40px;font:900 820px/1 'Inter',sans-serif;color:{Y};opacity:.95;letter-spacing:-30px;text-shadow:0 20px 0 rgba(0,0,0,.4)}}
.ckick{{position:absolute;left:130px;top:300px;font:700 34px 'JetBrains Mono',monospace;color:rgba(255,255,255,.7);letter-spacing:3px}}
.ctit{{position:absolute;left:130px;top:370px;width:1150px;font:900 118px/1.02 'Inter',sans-serif;color:#fff;letter-spacing:-4px}}
.cbar{{margin-top:34px;width:520px;height:14px;background:{Y};transform-origin:0 50%;border-radius:7px}}
.nextc{{position:absolute;left:130px;top:380px;width:900px;height:420px;border:10px solid #fff;border-radius:22px;background:#0a0a0a;padding:50px;box-shadow:0 16px 0 rgba(0,0,0,.4)}}
.nk{{font:700 30px 'JetBrains Mono',monospace;color:{Y}}}
.nt{{margin-top:20px;font:900 96px/1 'Inter';color:#fff;letter-spacing:-3px}}
.np{{position:absolute;right:50px;bottom:40px;font:900 110px 'Inter';color:{Y}}}
.src{{position:absolute;left:110px;bottom:40px;font:600 20px 'JetBrains Mono',monospace;color:rgba(255,255,255,.45);z-index:5}}
.cred{{position:absolute;right:110px;bottom:40px;font:600 18px 'JetBrains Mono',monospace;color:rgba(255,255,255,.6);z-index:7}}
.stage{{left:850px;top:140px;transform:scale(.9);transform-origin:0 0}}
.bc{{position:absolute}}
.stage.full{{transform:none}}
.ln{{width:740px}}
.cnum{{right:470px;top:60px;font-size:560px;letter-spacing:-20px}}
.chip.big{{font-size:48px}}
#avw{{position:absolute;left:1560px;top:668px;width:600px;height:760px;transform:scale(.54);transform-origin:0 0;z-index:12}}
#av{{position:relative;width:600px;height:760px;transform-origin:50% 100%}}
#av svg{{overflow:visible}}
.vsx{{position:absolute;left:372px;top:310px;font:900 100px/1 'Inter';color:{Y};text-shadow:0 10px 0 rgba(0,0,0,.5);z-index:3}}
.vsub{{position:absolute;left:0;right:0;margin:auto;width:max-content;top:620px;font-size:44px}}
.pin{{position:absolute;width:0;height:0;z-index:2}}
.pin i{{position:absolute;left:-22px;top:-22px;width:44px;height:44px;border-radius:50%;background:{Y};border:7px solid #fff;box-shadow:0 6px 0 rgba(0,0,0,.4)}}
.pin span{{position:absolute;left:34px;top:-24px;font:800 34px 'JetBrains Mono',monospace;color:#fff;white-space:nowrap;text-shadow:0 4px 0 rgba(0,0,0,.6)}}
.dist{{font:900 64px 'Inter';color:#111;background:{Y};padding:6px 18px;border-radius:12px;border:6px solid #fff;box-shadow:0 8px 0 rgba(0,0,0,.35);white-space:nowrap;z-index:3}}
.small{{font:600 18px 'JetBrains Mono',monospace;color:rgba(255,255,255,.45)}}
.trow{{position:absolute;left:60px;width:740px;height:104px;border:5px solid #fff;border-radius:14px;background:#1f4f82;color:#fff;font:800 50px/94px 'Inter',sans-serif;padding-left:30px;box-shadow:0 8px 0 rgba(0,0,0,.3);white-space:nowrap}}
.trow b{{display:inline-block;width:110px;font-family:'JetBrains Mono',monospace;color:{Y}}}
.trow.lit{{background:{Y};color:#111}} .trow.lit b{{color:#111}}
.trow.red{{background:{RED}}} .trow.red b{{color:#fff}}
.scard{{position:absolute;left:20px;top:110px;width:820px;height:430px;background:#0a0a0a;border:10px solid #fff;border-radius:26px;box-shadow:0 16px 0 rgba(0,0,0,.4);display:flex;align-items:center;justify-content:space-around}}
.sc{{display:flex;flex-direction:column;align-items:center;width:230px}}
.sc img{{height:200px;max-width:200px;object-fit:contain}}
.sc span{{margin-top:16px;font:800 30px 'JetBrains Mono',monospace;color:#fff}}
.sn{{font:900 170px/1 'Inter';color:{Y};letter-spacing:-6px;white-space:nowrap}}
.sn b{{display:inline-block}} .sn i{{font-style:normal;margin:0 14px;color:#fff}}
.snote{{position:absolute;left:0;right:0;margin:auto;width:max-content;top:590px;font-size:40px}}{VCSS}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
<div id="glow"></div>
{PITCH}
<div id="cam">{PILL}
<div class="strip"><span>// {KICK[act]}</span><span>ARSENAL v TOTTENHAM · <b>RIVALRY</b></span></div>
{"".join(html)}
<div id="hl">{"".join(hl)}</div>
<div class="src">{SRC[act]}</div>
{CRED}
</div>
{ENDB}
{SEND}
<div id="avw">{AV}</div>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
tl.to({{}},{{duration:{TOTAL}}},0);
{chr(10).join(js)}
window.__timelines["main"]=tl;
</script>
</div></body></html>'''
open(f"{D}/index.html", "w").write(page)
B = {}
for n, p in enumerate(S):
    B.setdefault(p["beat"], [round(s[n] - (0.3 if n else 0), 3), 0])
ks = list(B)
for i, k in enumerate(ks):
    B[k][1] = round((B[ks[i + 1]][0] if i + 1 < len(ks) else TOTAL) - B[k][0], 3)
json.dump({"total": TOTAL, "B": B, "sfx": sorted(sfx, key=lambda x: x[1])}, open(f"{D}/timing.json", "w"), indent=1)
print("act", act, "TOTAL", TOTAL, "groups", len(groups), "sfx", len(sfx), "photo", HAVE_PHOTO)
