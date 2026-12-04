"""Long-form shared scene kit (copied from LF-01 Bosman) (mix style: court-file paper + black chapter cards + collage photo cards)."""
import json, re, os, shutil
W, H = 1920, 1080
Y, R, WH, BK, PAPER, INK, GR = "#FFE600", "#D7261E", "#F5F5F0", "#0A0A0A", "#ECE5D3", "#1B1A17", "#6b6456"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lines.py")).read())

class Act:
    def __init__(self, act):
        self.act = act
        self.S = json.load(open(f"vo/act{act}.json"))
        self.TOTAL = round(self.S[-1]["start"] + self.S[-1]["dur"] + self.S[-1]["gap"] + 0.4, 2)
        self.order = []
        for p in self.S:
            if p["beat"] not in self.order: self.order.append(p["beat"])
        st = {}
        for b in self.order:
            k = min(j for j, p in enumerate(self.S) if p["beat"] == b)
            st[b] = 0.0 if k == 0 else self.S[k]["start"] - 0.3
        self.B = {}
        for k, b in enumerate(self.order):
            a = round(st[b], 3); e = round(st[self.order[k + 1]], 3) if k + 1 < len(self.order) else self.TOTAL
            self.B[b] = (a, round(e - a, 3))
        self.scenes = {}; self.sfx = []
    def line(self, needle):
        for p in self.S:
            if needle.lower() in p["show"].lower(): return p
        raise KeyError(needle)
    def words(self, p):
        ws = p["show"].split(); k = [weight(w) for w in ws]; t = p["start"]; out = []
        for w, x in zip(ws, k):
            d = p["dur"] * x / sum(k); out.append((w, t, t + d)); t += d
        return out
    def T(self, needle, word=None, end=False, n=1):
        """absolute time: start of line containing needle, or of the nth word containing `word` in it"""
        p = self.line(needle)
        if word is None: return p["start"] + (p["dur"] if end else 0)
        c = 0
        for w, a, b in self.words(p):
            if word.lower() in w.lower():
                c += 1
                if c == n: return b if end else a
        raise KeyError((needle, word))
    def add(self, cid, css, body, js, bg="paper"):
        self.scenes[cid] = (css, body, js, bg)
    def fx(self, name, t, vol=0.4): self.sfx.append((name, round(t, 3), vol))

def weight(w):
    w = w.strip(".,!?…:\"“”"); return 9 if w.isdigit() else len(re.sub(r"[^\w]", "", w)) + 2

PAPERBG = """background:#ECE5D3;background-image:radial-gradient(ellipse 120% 90% at 50% 40%,rgba(255,255,255,.35),rgba(120,100,60,.25)),url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3'/%3E%3CfeColorMatrix values='0 0 0 0 .35 0 0 0 0 .3 0 0 0 0 .2 0 0 0 .18 0'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)'/%3E%3C/svg%3E")"""
TORN = "polygon(0% 2%,6% 0%,14% 1.5%,23% 0%,31% 2%,40% .5%,52% 2%,61% 0%,72% 1.5%,83% 0%,92% 2%,100% .5%,99% 12%,100% 25%,98.5% 38%,100% 52%,99% 66%,100% 80%,98.5% 92%,100% 99%,91% 98%,80% 100%,69% 98.5%,57% 100%,45% 98%,33% 100%,21% 98.5%,10% 100%,0% 98%,1% 85%,0% 71%,1.5% 57%,0% 43%,1% 29%,0% 15%)"
BASE = f"""
    #root{{position:absolute;inset:0;overflow:hidden;background:{BK};color:{INK};font-family:Inter,sans-serif}}
    #root *{{box-sizing:border-box;margin:0}}
    #root .a{{position:absolute}}
    #root .cam{{position:absolute;inset:0}}
    #root .paper{{position:absolute;inset:0;{PAPERBG}}}
    #root .dark{{position:absolute;inset:0;background:radial-gradient(ellipse 80% 70% at 50% 40%,#1a1a1a,#050505)}}
    #root .vig{{position:absolute;inset:0;background:radial-gradient(ellipse 75% 70% at 50% 50%,rgba(0,0,0,0) 55%,rgba(0,0,0,.5) 100%);pointer-events:none}}
    #root .lg{{font-family:'League Gothic',sans-serif;font-weight:400;line-height:.88;text-transform:uppercase;white-space:nowrap}}
    #root .tw{{font-family:'IBM Plex Mono',monospace;font-weight:700}}
    #root .serif{{font-family:'EB Garamond',serif}}
    #root .kick{{font-weight:800;font-size:30px;letter-spacing:.16em;text-transform:uppercase;white-space:nowrap}}
    #root .stamp{{position:absolute;font-family:'League Gothic';text-transform:uppercase;color:{R};border:8px solid {R};padding:14px 30px 4px;line-height:1;white-space:nowrap;mix-blend-mode:multiply}}
    #root .doc{{position:absolute;background:#F7F2E4;box-shadow:0 30px 80px rgba(0,0,0,.35);color:{INK}}}
    #root .card{{position:absolute;background:#fff;padding:14px;box-shadow:0 18px 40px rgba(0,0,0,.35),0 2px 4px rgba(0,0,0,.2)}}
    #root .card img{{display:block;width:100%;height:100%;object-fit:cover}}
    #root .bw img{{filter:grayscale(1) contrast(1.2) brightness(1.05)}}
    #root .torn{{clip-path:{TORN}}}
    #root .tape{{position:absolute;width:150px;height:44px;background:rgba(255,236,150,.72);box-shadow:0 1px 3px rgba(0,0,0,.15)}}
    #root .lbl{{position:absolute;background:#fbf8f0;padding:10px 20px 8px;font-family:'IBM Plex Mono',monospace;font-weight:700;font-size:32px;box-shadow:0 6px 14px rgba(0,0,0,.25);white-space:nowrap}}
    #root .chip{{position:absolute;font-family:'League Gothic';font-size:78px;line-height:1;padding:10px 26px 2px;text-transform:uppercase;box-shadow:0 8px 18px rgba(0,0,0,.3);white-space:nowrap}}
    #root .cred{{position:absolute;right:36px;bottom:30px;font-family:'IBM Plex Mono',monospace;font-size:28px;color:rgba(27,26,23,.8);background:rgba(251,248,240,.88);padding:4px 12px}}
    #root .src{{position:absolute;left:110px;bottom:34px;font-family:'IBM Plex Mono',monospace;font-size:28px;color:rgba(27,26,23,.7)}}
    #root .dsrc{{position:absolute;left:110px;bottom:34px;font-family:'IBM Plex Mono',monospace;font-size:28px;color:rgba(245,245,240,.6)}}
    #root .note{{position:absolute;background:{Y};color:{BK};padding:22px 28px;font-family:'IBM Plex Mono';font-weight:700;font-size:34px;line-height:1.25;box-shadow:0 14px 30px rgba(0,0,0,.25)}}
    #root .marker path{{fill:none;stroke:{R};stroke-width:9;stroke-linecap:round}}
    #root .fig{{position:absolute}}
"""
FIG = '''<svg viewBox="0 0 240 440" width="100%" height="100%"><g fill="currentColor">
<circle cx="128" cy="40" r="27"/><path d="M100 76 Q128 66 156 78 L164 150 L150 214 Q124 222 98 212 L92 150 Z"/>
<path d="M102 84 L64 150 L54 196 L70 200 L84 158 L116 104 Z"/><path d="M154 86 L186 132 L204 176 L188 182 L168 142 L140 110 Z"/>
<path d="M100 206 L80 290 L52 352 L40 414 L64 418 L80 360 L112 292 L126 220 Z"/><path d="M150 206 L170 286 L196 330 L224 380 L204 392 L172 342 L140 290 L122 222 Z"/></g></svg>'''
STAND = '''<svg viewBox="0 0 160 440" width="100%" height="100%"><g fill="currentColor"><circle cx="80" cy="40" r="28"/><path d="M48 80 Q80 70 112 80 L120 210 L104 214 L100 430 L84 430 L80 260 L76 430 L60 430 L56 214 L40 210 Z"/></g></svg>'''
SUIT = '''<svg viewBox="0 0 160 440" width="100%" height="100%"><g fill="currentColor"><circle cx="80" cy="40" r="28"/><path d="M44 80 Q80 68 116 80 L126 230 L106 236 L102 430 L84 430 L80 270 L76 430 L58 430 L54 236 L34 230 Z"/><path d="M72 80 L80 120 L88 80 Z" fill="#F5F5F0"/><rect x="104" y="200" width="44" height="34" rx="4"/></g></svg>'''
LOCK = '''<svg viewBox="0 0 200 240" width="100%" height="100%"><path class="sh" d="M50 110 V70 a50 50 0 0 1 100 0 V110" fill="none" stroke="currentColor" stroke-width="22" stroke-linecap="round"/>
<rect x="20" y="104" width="160" height="126" rx="18" fill="currentColor"/><circle cx="100" cy="156" r="16" fill="#0A0A0A"/><rect x="93" y="160" width="14" height="38" rx="5" fill="#0A0A0A"/></svg>'''
CIRCLE = '<svg class="marker" viewBox="0 0 400 200" width="100%" height="100%" preserveAspectRatio="none"><path pathLength="2000" stroke-dasharray="2000" d="M210 14 C 340 14, 392 60, 386 104 C 380 160, 290 190, 190 188 C 80 186, 12 150, 16 98 C 20 44, 110 12, 240 20"/></svg>'

# ---- JS helpers (t = local seconds)
def stamp(sel, t, rot=-6, s=1.6):
    return (f'tl.fromTo("{sel}", {{ opacity: 0, scale: {s}, rotation: {rot} }}, {{ opacity: 1, scale: 1, rotation: {rot}, duration: 0.14, ease: "power4.in" }}, {t:.3f});\n'
            f'    tl.fromTo("{sel}", {{ x: 0 }}, {{ x: 6, duration: 0.03, yoyo: true, repeat: 3, ease: "none" }}, {t + 0.14:.3f});')
def slap(sel, t, rot=0, fr=-14, d=0.32):
    return f'tl.fromTo("{sel}", {{ opacity: 0, scale: 1.18, rotation: {fr} }}, {{ opacity: 1, scale: 1, rotation: {rot}, duration: {d}, ease: "back.out(1.6)" }}, {t:.3f});'
def fade(sel, t, d=0.35): return f'tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: {d} }}, {t:.3f});'
def out(sel, t, d=0.3): return f'tl.to("{sel}", {{ opacity: 0, duration: {d} }}, {t:.3f});'
def blur(sel, t, d=0.4): return f'tl.fromTo("{sel}", {{ opacity: 0, filter: "blur(12px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: {d}, ease: "power3.out" }}, {t:.3f});'
def pop(sel, t, d=0.38): return f'tl.fromTo("{sel}", {{ opacity: 0, y: 30, scale: .9 }}, {{ opacity: 1, y: 0, scale: 1, duration: {d}, ease: "back.out(1.8)" }}, {t:.3f});'
def rise(sel, t, d=0.5, y=60): return f'tl.fromTo("{sel}", {{ opacity: 0, y: {y} }}, {{ opacity: 1, y: 0, duration: {d}, ease: "power3.out" }}, {t:.3f});'
def slide(sel, t, x=-200, d=0.5): return f'tl.fromTo("{sel}", {{ opacity: 0, x: {x} }}, {{ opacity: 1, x: 0, duration: {d}, ease: "power3.out" }}, {t:.3f});'
def draw(sel, t, d=0.6): return f'tl.fromTo("{sel}", {{ strokeDashoffset: 2000 }}, {{ strokeDashoffset: 0, duration: {d}, ease: "power2.out" }}, {t:.3f});'
def grow(sel, t, d=0.6, axis="X", origin="0% 50%"): return f'tl.fromTo("{sel}", {{ scale{axis}: 0, transformOrigin: "{origin}" }}, {{ scale{axis}: 1, duration: {d}, ease: "power3.out" }}, {t:.3f});'
def strike(sel, t, d=0.3): return f'tl.fromTo("{sel}", {{ scaleX: 0, transformOrigin: "0% 50%" }}, {{ scaleX: 1, duration: {d}, ease: "power2.out" }}, {t:.3f});'
def push(sel, dur, a=1.0, b=1.07, x=0, y=0): return f'tl.fromTo("{sel}", {{ scale: {a}, x: 0, y: 0 }}, {{ scale: {b}, x: {x}, y: {y}, duration: {dur}, ease: "none" }}, 0);'
def textswap(el_id, states, dur):
    js = json.dumps(states); v = el_id.replace("-", "_")
    return (f'const _s{v} = {js}, _e{v} = document.getElementById("{el_id}"), _o{v} = {{ v: 0 }};\n'
            f'    tl.fromTo(_o{v}, {{ v: 0 }}, {{ v: 1, duration: {dur}, ease: "none", onUpdate: () => {{ const t = _o{v}.v * {dur}; let c = _s{v}[0][1]; for (const x of _s{v}) if (t >= x[0]) c = x[1]; _e{v}.textContent = c; }} }}, 0);')
def typed(el_id, text, t0, dur, cps=26):
    return textswap(el_id, [[0, ""]] + [[round(t0 + k / cps, 3), text[:k]] for k in range(1, len(text) + 1)], dur)
def count(el_id, a, b, t0, d, dur, fmt="{:,}", steps=40):
    st = [[0, fmt.format(a)]] + [[round(t0 + d * k / steps, 3), fmt.format((lambda v: v if "f}" in fmt else round(v))(a + (b - a) * (1 - (1 - k / steps) ** 3)))] for k in range(1, steps + 1)]
    return textswap(el_id, st, dur)

def chapter(act, cid, num, title, sub, tw):
    """black chapter card; tw = local time of title reveal"""
    d = act.B[cid][1]
    act.add(cid, f"""
    #{cid}-n{{left:150px;top:230px;font-size:330px;color:{Y}}}
    #{cid}-k{{left:160px;top:200px;color:rgba(245,245,240,.55)}}
    #{cid}-t{{left:150px;top:560px;font-size:150px;color:{WH}}}
    #{cid}-u{{left:156px;top:735px;width:900px;height:10px;background:{R}}}
    #{cid}-s{{left:160px;top:790px;color:rgba(245,245,240,.7);font-size:34px;letter-spacing:.12em}}
""", f"""
    <div class="dark"></div>
    <div class="cam" id="{cid}-cam">
    <div id="{cid}-k" class="a kick">Chapter</div>
    <div id="{cid}-n" class="a lg">{num}</div>
    <div id="{cid}-t" class="a lg">{title}</div>
    <div id="{cid}-u" class="a"></div>
    <div id="{cid}-s" class="a kick">{sub}</div>
    </div>
""", f"""
    {push(f"#{cid}-cam", d, 1.0, 1.06, -30, 0)}
    {blur(f"#{cid}-k", 0.1)}
    tl.fromTo("#{cid}-n", {{ opacity: 0, x: -120 }}, {{ opacity: 1, x: 0, duration: 0.5, ease: "expo.out" }}, 0.15);
    {rise(f"#{cid}-t", tw)}
    {grow(f"#{cid}-u", tw + 0.3, 0.5)}
    {blur(f"#{cid}-s", tw + 0.6)}
""", bg="dark")
    act.fx("whoosh-cinematic", act.B[cid][0], 0.4); act.fx("impact-bass-1", act.B[cid][0] + tw + 0.05, 0.3)

def scene_html(act, cid):
    css, body, js, bg = act.scenes[cid]
    bgdiv = '<div class="paper"></div>' if bg == "paper" else ""
    vig = '<div class="vig"></div>'
    return f"""<template>
  <style>{BASE}{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}">
    {bgdiv}
{body}
    {vig}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.to({{}}, {{ duration: {act.B[cid][1]} }}, 0);
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""

def write_project(act, d):
    os.makedirs(f"{d}/compositions/components", exist_ok=True)
    src = "/home/user/offside-stories/lf01col"
    for f in ("hyperframes.json", "package.json"): shutil.copy(f"{src}/{f}", f"{d}/{f}")
    shutil.copy(f"{src}/compositions/components/grain-overlay.html", f"{d}/compositions/components/")
    json.dump({"id": os.path.basename(d), "name": os.path.basename(d), "createdAt": "2026-12-01T00:00:00Z"}, open(f"{d}/meta.json", "w"))
    if not os.path.exists(f"{d}/assets"):
        os.makedirs(f"{d}/assets"); os.symlink(f"{src}/assets/img", f"{d}/assets/img")
    missing = [b for b in act.order if b not in act.scenes]
    if missing: raise SystemExit(f"missing scenes: {missing}")
    for cid in act.order: open(f"{d}/compositions/{cid}.html", "w").write(scene_html(act, cid))
    hosts = "\n".join(f'      <div id="{k}" data-composition-id="{k}" data-composition-src="compositions/{k}.html" data-start="{act.B[k][0]}" data-duration="{act.B[k][1]}" data-track-index="0" data-width="{W}" data-height="{H}" style="z-index:1"></div>' for k in act.order)
    GRN = open(f'{src}/compositions/components/grain-overlay.html').read().split('-->', 1)[1].replace('opacity: 0.15;', 'opacity: 0.07;').replace('z-index: 100;', 'z-index: 8;')
    open(f"{d}/index.html", "w").write(f"""<!doctype html>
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
    <div id="root" data-composition-id="main" data-start="0" data-duration="{act.TOTAL}" data-width="{W}" data-height="{H}">
{hosts}
{GRN}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
    json.dump(dict(total=act.TOTAL, B=act.B, sfx=act.sfx), open(f"{d}/timing.json", "w"), indent=1)
    print(d, act.TOTAL, len(act.order), "scenes", len(act.sfx), "sfx")
