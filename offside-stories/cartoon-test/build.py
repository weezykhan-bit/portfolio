"""Cartoon TEST scene (10 s): Gorton, Manchester, 1880. Everything drawn here as SVG; no image files.
Writes index.html, compositions/s1..s6.html, compositions/caps.html, compositions/paper.html and sheet.html (design sheet).
Facts: ../o04/FACTS.md "Used" claims 1, 3 and 8 only. Times: vo/times.json (build_audio.py)."""
import json, math, random

# ---------------------------------------------------------------- locked palette (8)
INK, PAPER, SOOT, ASH, UMBER, TAN, SKY, RED = '#1B1714', '#E8DBBF', '#4A4743', '#8F8A80', '#5B3A24', '#B08A5C', '#6CABDD', '#B8432C'
PALETTE = [('Ink', INK), ('Paper', PAPER), ('Soot', SOOT), ('Ash', ASH), ('Umber', UMBER), ('Tan', TAN), ('City sky (accent)', SKY), ('Brick red (accent)', RED)]
CAPY = '#F4C543'  # caption yellow: brand caption rule, not part of the drawing palette

T = json.load(open('vo/times.json')); TOTAL = T['END']; CUTS = T['cuts'] + [TOTAL]; s = T['s']; e = T['e']
SHOT = [(CUTS[i], CUTS[i + 1] - CUTS[i]) for i in range(6)]

# ---------------------------------------------------------------- ink drawing helpers
_rng = random.Random(1880)
def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')

def ink(pts, fill, w=(5, 12), op=None):
    """Flat fill with a hand-inked outline: the polygon pushed out by a different width at each corner."""
    n = len(pts); A = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    sg = 1 if A > 0 else -1; out = []
    for i in range(n):
        (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[(i + 1) % n]
        def nrm(ax, ay, bx, by):
            dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy) or 1; return (sg * dy / L, -sg * dx / L)
        n1, n2 = nrm(x0, y0, x1, y1), nrm(x1, y1, x2, y2)
        mx, my = n1[0] + n2[0], n1[1] + n2[1]; L = math.hypot(mx, my) or 1; mx, my = mx / L, my / L
        ww = _rng.uniform(*w); d = ww / max(0.45, mx * n1[0] + my * n1[1])
        out.append((x1 + mx * d, y1 + my * d))
    P = lambda q: 'M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in q) + 'Z'
    o = f' opacity="{op}"' if op else ''
    return f'<path d="{P(out)}" fill="{INK}"{o}/><path d="{P(pts)}" fill="{fill}"{o}/>'

def line(a, b, w0=5, w1=3):
    """Tapered brush stroke."""
    (x0, y0), (x1, y1) = a, b; dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
    q = [(x0 + nx * w0 / 2, y0 + ny * w0 / 2), (x1 + nx * w1 / 2, y1 + ny * w1 / 2), (x1 - nx * w1 / 2, y1 - ny * w1 / 2), (x0 - nx * w0 / 2, y0 - ny * w0 / 2)]
    return '<path d="M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in q) + f'Z" fill="{INK}"/>'

def dot(x, y, r=6, c=INK): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{c}"/>'
def flat(pts, c, op=None):
    o = f' opacity="{op}"' if op else ''
    return '<path d="M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in pts) + f'Z" fill="{c}"{o}/>'
def tf(x=0, y=0, a=0, sc=1): return f'translate({f(x)},{f(y)}) rotate({f(a)}) scale({sc:.3f})'
def g(id_, body, st=(0, 0, 0, 1)):
    return f'<g id="{id_}" transform="{tf(*st)}">{body}</g>'

# ---------------------------------------------------------------- the cast (all invented, generic)
CAST = {
    'tom':   dict(cap=UMBER, coat=SOOT, legs=UMBER, scarf=RED, sleeve=SOOT, hair=None, name='Lad 1 (cap, red neckerchief)'),
    'alf':   dict(cap=None, coat=PAPER, legs=SOOT, scarf=None, sleeve=PAPER, hair=UMBER, braces=RED, name='Lad 2 (shirt, braces)'),
    'bert':  dict(cap=SOOT, coat=UMBER, legs=ASH, scarf=PAPER, sleeve=UMBER, hair=None, name='Lad 3 (background brawler)'),
    'vicar': dict(cap=None, coat=SOOT, legs=SOOT, scarf=None, sleeve=SOOT, hair=None, hat=True, name='The vicar-ish churchman'),
}

def leg(c, side):
    b = ink([(-26, -10), (26, -10), (21, 196), (-21, 196)], c['legs'])
    b += ink([(-23, 192), (22, 192), (54, 212), (56, 232), (-24, 232)] if side else [(-27, 192), (27, 192), (31, 232), (-31, 232)], SOOT, (4, 9))
    return b

def arm(c, ball=False):
    if c.get('braces'):  # rolled sleeves
        b = ink([(-19, -8), (20, -8), (18, 80), (-17, 80)], c['sleeve']) + ink([(-15, 78), (16, 78), (15, 150), (-13, 150)], TAN, (4, 9))
    else:
        b = ink([(-19, -8), (20, -8), (17, 150), (-16, 150)], c['sleeve'])
    b += ink([(-22, 146), (21, 146), (25, 182), (16, 196), (-18, 194), (-25, 176)], TAN, (4, 9))
    b += line((-14, 172), (12, 170), 4, 3)
    return b

def head(c, side, eye_dx=0):
    if side:
        b = ink([(-36, 4), (30, 4), (44, -30), (60, -56), (46, -62), (48, -104), (-40, -110), (-52, -60)], TAN)
        b += g('', dot(24 + eye_dx, -72, 6), (0, 0, 0, 1)).replace('id="" ', 'class="eye" ')
        b += line((30, -36), (45, -38), 5, 3) + ink([(-12, -70), (0, -74), (2, -52), (-10, -50)], TAN, (3, 6))
        if c.get('hair'): b += ink([(-44, -86), (-48, -112), (-20, -126), (12, -130), (40, -118), (52, -100), (30, -104), (10, -96), (-20, -100)], c['hair'], (4, 9))
        if c.get('cap'): b += ink([(-50, -92), (-40, -134), (34, -138), (50, -100)], c['cap']) + ink([(30, -104), (86, -98), (86, -88), (28, -92)], c['cap'], (4, 8))
        if c.get('hat'): b += ink([(-46, -96), (-40, -138), (40, -138), (46, -96)], SOOT) + ink([(-84, -98), (100, -100), (104, -86), (-88, -84)], SOOT, (4, 8))
    else:
        b = ink([(-46, 4), (46, 4), (54, -50), (46, -108), (-46, -108), (-54, -50)], TAN)
        b += f'<g class="eye">{dot(-18 + eye_dx, -66, 6)}{dot(18 + eye_dx, -66, 6)}</g>' + line((-14, -32), (15, -30), 5, 3)
        if c.get('hair'): b += ink([(-50, -80), (-54, -112), (-20, -130), (24, -130), (56, -110), (50, -84), (30, -104), (0, -98), (-26, -106)], c['hair'], (4, 9))
        if c.get('cap'): b += ink([(-58, -92), (-46, -138), (48, -140), (60, -94)], c['cap']) + ink([(-62, -102), (64, -102), (72, -86), (-68, -86)], c['cap'], (4, 8))
        if c.get('hat'): b += ink([(-48, -96), (-42, -140), (42, -140), (48, -96)], SOOT) + ink([(-100, -100), (100, -100), (108, -86), (-108, -86)], SOOT, (4, 8))
    return b

def torso(c, side):
    if c.get('hat'):  # long clerical coat + collar
        if side: b = ink([(-58, -120), (60, -120), (56, -300), (50, -410), (26, -446), (-34, -446), (-58, -400), (-62, -300)], c['coat'])
        else: b = ink([(-74, -120), (74, -120), (66, -300), (60, -410), (34, -446), (-34, -446), (-60, -410), (-66, -300)], c['coat']) + line((0, -420), (0, -130), 4, 3)
        b += ink([(-14, -448), (16, -448), (14, -426), (-12, -426)] if not side else [(4, -448), (30, -446), (28, -426), (6, -426)], PAPER, (3, 6))
        return b
    if side:
        b = ink([(-50, -222), (48, -222), (56, -300), (50, -410), (26, -446), (-34, -446), (-58, -400)], c['coat'])
        if c.get('braces'): b += flat([(14, -222), (30, -222), (36, -440), (22, -440)], RED)
        if c.get('scarf'): b += ink([(-10, -450), (38, -446), (22, -404)], c['scarf'], (3, 7))
    else:
        b = ink([(-66, -222), (66, -222), (72, -400), (52, -446), (-52, -446), (-72, -400)], c['coat'])
        if c.get('braces'): b += flat([(-40, -222), (-26, -222), (-30, -444), (-44, -440)], RED) + flat([(26, -222), (40, -222), (44, -440), (30, -444)], RED)
        else: b += dot(0, -330, 5) + dot(0, -280, 5) + line((0, -440), (0, -226), 4, 2)
        if c.get('scarf'): b += ink([(-30, -450), (30, -450), (0, -396)], c['scarf'], (3, 7))
    return b

def shadow(L=330):
    return flat([(-50, -2), (50, -2), (-L + 40, 46), (-L - 60, 46)], INK, 0.32)

def person(pid, who, side=True, pose=None, st=(0, 0, 0, 1), flip=False, shade=True, eye_dx=0):
    """Cut-out rig. pose: part -> rotation. Parts: leg1 leg2 arm1 arm2 head, plus body (bob)."""
    c = CAST[who]; p = dict(leg1=0, leg2=0, arm1=0, arm2=0, head=0); p.update(pose or {})
    if side: hp, sh = [(8, -230), (-8, -230)], [(6, -415), (-10, -415)]
    else: hp, sh = [(-30, -230), (30, -230)], [(-64, -415), (64, -415)]
    parts = []
    parts.append(g(f'{pid}-arm2', arm(c), (*sh[1], p['arm2'], 1)))
    parts.append(g(f'{pid}-leg2', leg(c, side), (*hp[1], p['leg2'], 1)))
    parts.append(g(f'{pid}-leg1', leg(c, side), (*hp[0], p['leg1'], 1)))
    parts.append(torso(c, side))
    parts.append(g(f'{pid}-head', head(c, side, eye_dx), (0, -440, p['head'], 1)))
    parts.append(g(f'{pid}-arm1', arm(c), (*sh[0], p['arm1'], 1)))
    body = ''.join(parts)
    if flip: body = f'<g transform="scale(-1,1)">{body}</g>'
    return g(pid, (shadow() if shade else '') + g(f'{pid}-body', body), st)

def ball(bid, r=60, st=(0, 0, 0, 1), shade=False):
    pts = [(r * math.cos(k * math.pi / 5 + 0.2) * (1 + 0.04 * ((k * 7) % 3 - 1)), r * math.sin(k * math.pi / 5 + 0.2)) for k in range(10)]
    b = ink(pts, TAN, (5, 11))
    b += line((-r * 0.9, -r * 0.15), (r * 0.9, r * 0.1), 5, 4) + line((-r * 0.2, -r * 0.95), (-r * 0.05, r * 0.95), 5, 4)
    b += flat([(r * 0.15, -r * 0.7), (r * 0.6, -r * 0.45), (r * 0.5, -r * 0.3), (r * 0.12, -r * 0.55)], PAPER, 0.8)
    for k in range(4): b += line((-r * 0.35 + k * r * 0.16, -r * 0.5), (-r * 0.29 + k * r * 0.16, -r * 0.2), 4, 3)  # lace
    sh = flat([(-r, r + 6), (r, r + 6), (-r * 4.2, r + 46), (-r * 5.4, r + 46)], INK, 0.3) if shade else ''
    return g(bid, sh + g(f'{bid}-spin', b), st)

# ---------------------------------------------------------------- backgrounds
def bg_street(pfx, sky=PAPER):
    b = f'<rect x="-200" y="-200" width="1480" height="2320" fill="{sky}"/>'
    for k, (x, y, rr) in enumerate([(160, 300, 120), (420, 210, 160), (780, 320, 140), (980, 180, 110)]):  # soot smoke
        b += flat([(x - rr, y), (x - rr * 0.5, y - rr * 0.7), (x + rr * 0.4, y - rr * 0.8), (x + rr, y - rr * 0.1), (x + rr * 0.6, y + rr * 0.5), (x - rr * 0.6, y + rr * 0.5)], ASH, 0.75)
    for i, (x0, w, h) in enumerate([(-120, 360, 980), (230, 320, 900), (540, 340, 1020), (870, 380, 940)]):
        top = 1360 - h
        b += ink([(x0, 1360), (x0, top), (x0 + w, top), (x0 + w, 1360)], UMBER, (6, 12))
        b += ink([(x0 + w * 0.62, top), (x0 + w * 0.62, top - 120), (x0 + w * 0.8, top - 120), (x0 + w * 0.8, top)], UMBER, (5, 9))  # chimney
        b += flat([(x0 + w * 0.55, top - 120), (x0 + w * 0.2, top - 260), (x0 + w * 0.5, top - 300), (x0 + w * 0.9, top - 150)], SOOT, 0.55)
        b += flat([(x0, top), (x0 + w, top), (x0 + w - 30, top - 40), (x0 + 30, top - 40)], SOOT)
        for r in range(3):
            for cc in range(2):
                wx, wy = x0 + 50 + cc * (w * 0.5), top + 90 + r * 210
                if wy < 1180: b += ink([(wx, wy), (wx + w * 0.26, wy), (wx + w * 0.26, wy + 130), (wx, wy + 130)], INK if (i + r + cc) % 3 else SOOT, (3, 7)) + line((wx + w * 0.13, wy + 6), (wx + w * 0.13, wy + 124), 4, 4)
        for r in range(9):  # brick courses
            yy = top + 60 + r * 100
            if yy < 1340: b += line((x0 + 10, yy), (x0 + w - 10, yy + 3), 3, 2)
    b += ink([(-200, 1340), (1280, 1340), (1280, 2120), (-200, 2120)], ASH, (6, 10))
    rr = random.Random(7)
    for r in range(12):  # cobbles, perspective rows
        yy = 1380 + r * r * 4.2 + r * 40
        for k in range(-2, 14):
            xx = k * 110 + (r % 2) * 55 + rr.uniform(-10, 10)
            b += line((xx, yy), (xx + 60 + r * 4, yy + rr.uniform(-4, 4)), 4, 3)
    return b

def bg_church(pfx):
    b = f'<rect x="-200" y="-200" width="1480" height="2320" fill="{PAPER}"/>'
    b += flat([(-200, 1320), (1280, 1320), (1280, 900), (900, 960), (-200, 880)], ASH, 0.45)
    b += ink([(170, 1400), (170, 520), (540, 140), (910, 520), (910, 1400)], ASH, (7, 14))  # gable
    b += ink([(820, 1400), (820, 120), (860, 40), (900, 120), (900, 1400)], ASH, (5, 10))  # bell tower edge
    b += flat([(540, 140), (910, 520), (910, 1400), (700, 1400)], SOOT, 0.35)  # long shade
    b += ink([(400, 780), (400, 560), (540, 390), (680, 560), (680, 780)], SKY, (6, 11))  # window
    b += line((540, 400), (540, 780), 6, 6) + line((400, 640), (680, 640), 6, 6)
    for k in range(6): b += line((200, 860 + k * 90), (880, 862 + k * 90), 3, 2)
    b += ink([(-200, 1380), (1280, 1380), (1280, 2120), (-200, 2120)], TAN, (6, 10))
    b += ink([(330, 1400), (330, 1010), (540, 860), (750, 1010), (750, 1400)], UMBER, (7, 12))  # door
    b += line((540, 880), (540, 1398), 5, 5) + dot(500, 1160, 9) + dot(580, 1160, 9)
    for k in range(5): b += line((-100 + k * 300, 1500 + k * 20), (40 + k * 300, 1500 + k * 20), 4, 3)
    return b

def burst(cx, cy, c1, c2, n=14, r0=160, r1=1500, rot=0):
    b = ''
    for k in range(n):
        a0 = rot + k * 2 * math.pi / n; a1 = a0 + math.pi / n * 0.85
        b += flat([(cx + r0 * math.cos(a0), cy + r0 * math.sin(a0)), (cx + r1 * math.cos(a0), cy + r1 * math.sin(a0)), (cx + r1 * math.cos(a1), cy + r1 * math.sin(a1)), (cx + r0 * math.cos(a1), cy + r0 * math.sin(a1))], c2 if k % 2 else c1)
    return b

def big_fist(fid, st, sleeve=SOOT, cuff=None):
    """Extreme close-up fist, knuckles to camera."""
    b = ink([(-170, 260), (170, 260), (210, 900), (-210, 900)], sleeve, (10, 20))
    if cuff: b += ink([(-178, 250), (178, 250), (186, 330), (-186, 330)], cuff, (8, 14))
    b += ink([(-230, -150), (-120, -230), (120, -236), (232, -150), (250, 40), (200, 250), (-200, 256), (-250, 60)], TAN, (12, 22))
    for k in range(4):  # knuckle ridges and finger splits
        x = -170 + k * 113
        b += line((x, -150), (x + 10, 40), 9, 6)
    b += line((-226, 30), (240, 36), 10, 6) + line((-120, 120), (150, 128), 8, 4)
    b += ink([(-250, 60), (-160, 30), (-60, 70), (-120, 170), (-230, 170)], TAN, (8, 14))  # thumb
    b += flat([(-180, -200), (-60, -222), (-80, -180), (-170, -168)], PAPER, 0.55)
    return g(fid, b, st)

# ---------------------------------------------------------------- animation bookkeeping (Python tracks every part's transform)
class Anim:
    def __init__(self, pfx, dur):
        self.pfx, self.dur, self.state, self.js = pfx, dur, {}, []
    def init(self, sel, st): self.state[sel] = list(st)
    def to(self, sel, t, d, x=None, y=None, a=None, sc=None, ease='power2.out', dx=0, dy=0, da=0):
        t = round(t * 12) / 12; d = max(1, round(d * 12)) / 12  # snap to the 12 fps grid: every pose holds 2 frames at 24 fps
        cur = self.state[sel]; new = list(cur)
        for i, v in enumerate((x, y, a, sc)):
            if v is not None: new[i] = v
        new[0] += dx; new[1] += dy; new[2] += da
        self.js.append(f'tl.fromTo("#{sel}",{{attr:{{transform:"{tf(*cur)}"}}}},{{attr:{{transform:"{tf(*new)}"}},duration:{d:.4f},ease:Q("{ease}",{d:.4f}),immediateRender:false}},{t:.4f});')
        self.state[sel] = new
    def css(self, sel, t, d, frm, to, ease='power2.out'):
        self.js.append(f'tl.fromTo("#{sel}",{frm},Object.assign({to},{{duration:{d:.4f},ease:Q("{ease}",{d:.4f}),immediateRender:false}}),{t:.4f});')
    def boil(self):  # redraw the ink 12 times a second: new noise seed every 1/12 s
        for k in range(int(round(self.dur * 12)) + 1):
            self.js.append(f'tl.set("#{self.pfx}-turb",{{attr:{{seed:{(k * 7) % 97 + 1}}}}},{k / 12:.4f});')

Q_JS = 'function Q(n,d){const e=gsap.parseEase(n),k=Math.max(1,Math.round(d*12));return p=>e(Math.min(1,Math.floor(p*k+0.02)/k));}'

def scene(pfx, dur, art, A, extra_style=''):
    A.boil()
    return f'''<template>
  <style>
    #{pfx}{{position:absolute;inset:0;overflow:hidden;background:{PAPER}}}
    #{pfx} svg{{position:absolute;left:0;top:0;width:1080px;height:1920px}}{extra_style}
  </style>
  <div id="{pfx}" data-composition-id="{pfx}" data-width="1080" data-height="1920">
    <svg viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">
      <defs><filter id="{pfx}-boil" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence id="{pfx}-turb" type="fractalNoise" baseFrequency="0.018" numOctaves="2" seed="1" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter></defs>
      <g filter="url(#{pfx}-boil)">{art}</g>
    </svg>
  </div>
  <script>
    {Q_JS}
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join('    ' + j for j in A.js)}
    window.__timelines["{pfx}"] = tl;
  </script>
</template>
'''

def cam_tf(scale, cx=540, cy=960, ox=0, oy=0): return (cx * (1 - scale) + ox, cy * (1 - scale) + oy, 0, scale)

files = {}
# ================================================================ S1 ECU fists (0.00-1.83) "Manchester, 1880."
p, (t0, D) = 's1', SHOT[0]; A = Anim(p, D)
A.init('s1-cam', cam_tf(1.04)); A.init('s1-shk', (0, 0, 0, 1)); A.init('s1-burst', (540, 900, 0, 1))
A.init('s1-f1', (650, 1180, -8, 1.25)); A.init('s1-f2', (300, 820, 14, 0.8))
art = g('s1-cam', g('s1-shk', g('s1-burst', burst(0, 0, SOOT, UMBER, 16, 120, 1700)) + flat([(-200, 1500), (1280, 1400), (1280, 2120), (-200, 2120)], INK, 0.35)
        + big_fist('s1-f2', (300, 820, 14, 0.8), sleeve=PAPER, cuff=TAN) + big_fist('s1-f1', (650, 1180, -8, 1.25), cuff=RED)), cam_tf(1.04))
# frame 0 already mid-punch: fist 1 drives at the lens, fist 2 answers
A.to('s1-f1', 0, 0.25, 560, 1020, -2, 1.55, 'power3.out'); A.to('s1-f2', 0, 0.25, 330, 760, 20, 0.7, 'power2.in')
A.to('s1-f1', 0.25, 0.33, 720, 1300, -12, 1.15, 'power2.inOut'); A.to('s1-f2', 0.25, 0.33, 420, 900, 6, 1.05, 'power3.out')
A.to('s1-f1', 0.58, 0.25, 560, 1040, 0, 1.6, 'power3.out'); A.to('s1-f2', 0.58, 0.25, 280, 780, 22, 0.72, 'power2.inOut')
A.to('s1-f1', 0.83, 0.42, 700, 1260, -10, 1.2, 'power2.inOut'); A.to('s1-f2', 0.83, 0.33, 440, 920, 4, 1.1, 'power3.out')
A.to('s1-f1', 1.25, 0.33, 580, 1060, -3, 1.55, 'power3.out'); A.to('s1-f2', 1.25, 0.5, 300, 800, 18, 0.75, 'power2.inOut')
A.to('s1-burst', 0, D, da=40, ease='none'); A.to('s1-cam', 0, D, *cam_tf(1.12, 600, 1000)[:2], 0, 1.12, ease='sine.inOut')
for k, tt in enumerate([0.25, 0.58, 0.83, 1.25]):  # impact shake
    A.to('s1-shk', tt, 0.0834, dx=(14 if k % 2 else -14), dy=10, ease='none'); A.to('s1-shk', tt + 0.0834, 0.0834, dx=(-14 if k % 2 else 14), dy=-10, ease='none')
files[p] = scene(p, D, art, A)

# ================================================================ S2 medium street brawl (1.83-3.67) "Young men fight in the streets."
p, (t0, D) = 's2', SHOT[1]; A = Anim(p, D)
A.init('s2-cam', cam_tf(1.0))
tom_st, alf_st, bert_st = (390, 1620, 0, 1.3), (720, 1620, 0, 1.3), (850, 1380, 0, 0.75)
art = g('s2-cam', bg_street(p)
        + person('s2b', 'bert', side=False, pose=dict(arm1=150, arm2=-20), st=bert_st, shade=True)
        + person('s2a', 'tom', side=True, pose=dict(arm1=-85, arm2=-60, leg1=-18, leg2=16, head=6), st=tom_st)
        + person('s2c', 'alf', side=True, flip=True, pose=dict(arm1=-70, arm2=-95, leg1=-14, leg2=18, head=-4), st=alf_st), cam_tf(1.0))
for k in ('s2a', 's2c', 's2b'):
    A.init(k, {'s2a': tom_st, 's2c': alf_st, 's2b': bert_st}[k])
for sel, st in [('s2a-arm1', (6, -415, -85, 1)), ('s2a-arm2', (-10, -415, -60, 1)), ('s2a-head', (0, -440, 6, 1)), ('s2a-body', (0, 0, 0, 1)),
                ('s2c-arm1', (6, -415, -70, 1)), ('s2c-arm2', (-10, -415, -95, 1)), ('s2c-head', (0, -440, -4, 1)), ('s2c-body', (0, 0, 0, 1)),
                ('s2b-arm1', (-64, -415, 150, 1)), ('s2b-arm2', (64, -415, -20, 1)), ('s2b-body', (0, 0, 0, 1))]:
    A.init(sel, st)
# exchange of swings: Tom jabs, Alf rocks back and swings, Tom ducks; Bert in the back waves a fist
A.to('s2a-arm1', 0, 0.17, a=-100, ease='power3.out'); A.to('s2a-body', 0, 0.17, 24, 0, 8, ease='power3.out')
A.to('s2c-head', 0.08, 0.17, a=-22, ease='power2.out'); A.to('s2c-body', 0.08, 0.25, -18, 0, -6, ease='power2.out')
A.to('s2a-arm1', 0.33, 0.25, a=-40, ease='power2.inOut'); A.to('s2a-body', 0.33, 0.25, 0, 10, -4, ease='power2.inOut')
A.to('s2c-arm2', 0.42, 0.25, a=-130, ease='power3.out'); A.to('s2c-body', 0.42, 0.25, 20, 0, 10, ease='power3.out'); A.to('s2c-head', 0.42, 0.25, a=6)
A.to('s2a-head', 0.58, 0.17, a=-10); A.to('s2a-body', 0.58, 0.25, -14, 18, -10, ease='power2.out')
A.to('s2a-arm2', 0.83, 0.25, a=-110, ease='power3.out'); A.to('s2a-body', 0.83, 0.25, 20, 0, 10, ease='power3.out')
A.to('s2c-arm2', 0.83, 0.33, a=-80); A.to('s2c-body', 0.92, 0.25, -20, 0, -8)
A.to('s2a-arm2', 1.17, 0.33, a=-55); A.to('s2a-arm1', 1.17, 0.25, a=-105, ease='power3.out'); A.to('s2a-body', 1.17, 0.33, 10, 0, 4)
A.to('s2c-arm1', 1.25, 0.25, a=-115, ease='power3.out'); A.to('s2c-body', 1.25, 0.33, 10, 0, 6); A.to('s2c-head', 1.42, 0.25, a=-14)
for k in range(4):
    A.to('s2b-arm1', k * 0.42, 0.21, a=170 if k % 2 == 0 else 140, ease='power2.inOut'); A.to('s2b-body', k * 0.42, 0.21, 0, -18 if k % 2 == 0 else 0, ease='power2.out')
A.to('s2-cam', 0, D, *cam_tf(1.1, 560, 1250)[:2], 0, 1.1, ease='sine.inOut')
files[p] = scene(p, D, art, A)

# ================================================================ S3 the church answer (3.67-5.42) "The reported fix? / A church starts"
p, (t0, D) = 's3', SHOT[2]; A = Anim(p, D)
A.init('s3-cam', cam_tf(1.0)); v_st = (540, 1700, 0, 1.45); A.init('s3v', v_st)
for sel, st in [('s3v-arm1', (-64, -415, 20, 1)), ('s3v-arm2', (64, -415, -15, 1)), ('s3v-head', (0, -440, 0, 1)), ('s3v-body', (0, 0, 0, 1)), ('s3-ball', (470, 1040, 0, 0.0))]:
    A.init(sel, st)
art = g('s3-cam', bg_church(p) + person('s3v', 'vicar', side=False, pose=dict(arm1=20, arm2=-15), st=v_st)
        + ball('s3-ball', 70, (470, 1040, 0, 0.0))
        + g('s3-shine', ''.join(line((0, 0), (math.cos(a) * 60, math.sin(a) * 60), 9, 3).replace('M', 'M', 1) for a in [i * math.pi / 4 for i in range(8)]), (430, 1000, 0, 0.0)), cam_tf(1.0))
# anticipation: dip, then the arm swings the ball up over the hat
A.to('s3v-body', 0, 0.25, 0, 14, 0, ease='power2.in'); A.to('s3v-arm1', 0, 0.25, a=40, ease='power2.in')
A.to('s3v-body', 0.25, 0.25, 0, -10, 0, ease='back.out(2)'); A.to('s3v-arm1', 0.25, 0.25, a=168, ease='power3.out')
A.init('s3-shine', (430, 1000, 0, 0.0))
A.to('s3-ball', 0.25, 0.25, 392, 772, 30, 1.0, 'back.out(2)'); A.to('s3-shine', 0.5, 0.17, 392, 772, 0, 1.6, 'power2.out')
A.to('s3-shine', 0.67, 0.17, sc=0.0, ease='power2.in'); A.to('s3-ball', 0.5, D - 0.5, da=40, ease='none')
A.to('s3v-head', 0.42, 0.25, a=-8); A.to('s3v-arm2', 0.6, 0.3, a=-40)
A.to('s3-cam', 0, D, *cam_tf(1.2, 480, 1000)[:2], 0, 1.2, ease='sine.inOut')
files[p] = scene(p, D, art, A)

# ================================================================ S4 the ball lands among them (5.42-7.00) "a football team."
p, (t0, D) = 's4', SHOT[3]; A = Anim(p, D)
A.init('s4-cam', cam_tf(1.0))
L_st, R_st = (250, 2050, 0, 2.2), (830, 2050, 0, 2.2)
for sel, st in [('s4l', L_st), ('s4r', R_st), ('s4l-arm1', (-64, -415, 160, 1)), ('s4l-arm2', (64, -415, -165, 1)), ('s4r-arm1', (-64, -415, 165, 1)), ('s4r-arm2', (64, -415, -160, 1)),
                ('s4l-head', (0, -440, 4, 1)), ('s4r-head', (0, -440, -4, 1)), ('s4-ball', (540, -200, 0, 1.6)), ('s4l-body', (0, 0, 0, 1)), ('s4r-body', (0, 0, 0, 1))]:
    A.init(sel, st)
art = g('s4-cam', f'<rect x="-200" y="-200" width="1480" height="2320" fill="{ASH}"/>' + burst(540, 1150, ASH, PAPER, 18, 90, 1600, 0.1)
        + flat([(-200, 1500), (1280, 1460), (1280, 2120), (-200, 2120)], SOOT)
        + person('s4l', 'tom', side=False, pose=dict(arm1=160, arm2=-165, head=4), st=L_st, shade=False)
        + person('s4r', 'alf', side=False, pose=dict(arm1=165, arm2=-160, head=-4), st=R_st, shade=False)
        + ball('s4-ball', 80, (540, -200, 0, 1.6), shade=False)
        + g('s4-thud', ''.join(line((math.cos(a) * 140, math.sin(a) * 60), (math.cos(a) * 230, math.sin(a) * 110), 10, 3) for a in [math.pi + i * math.pi / 5 for i in range(6)]), (540, 1500, 0, 0.0)), cam_tf(1.0))
A.init('s4-thud', (540, 1500, 0, 0.0))
# fists up and squaring off at frame 0 of the shot, ball plummets, bounce, both freeze and look down
A.to('s4l-body', 0, 0.17, 10, 0, 3); A.to('s4r-body', 0, 0.17, -10, 0, -3)
A.to('s4-ball', 0, 0.42, 540, 1440, 200, 1.6, 'power2.in')
A.to('s4-thud', 0.42, 0.08, sc=1.0, ease='none'); A.to('s4-thud', 0.67, 0.17, sc=0.0, ease='power1.in')
A.to('s4-ball', 0.42, 0.25, 540, 1100, 260, 1.6, 'power2.out'); A.to('s4-ball', 0.67, 0.25, 540, 1440, 300, 1.6, 'power2.in'); A.to('s4-ball', 0.92, 0.17, 540, 1320, 320, 1.6, 'power2.out'); A.to('s4-ball', 1.09, 0.17, 540, 1440, 330, 1.6, 'power2.in')
for side, sgn in (('s4l', 1), ('s4r', -1)):
    A.to(f'{side}-body', 0.42, 0.17, 0, 30, 0, ease='power3.out')  # flinch
    A.to(f'{side}-head', 0.42, 0.25, a=sgn * 14); A.to(f'{side}-arm1', 0.58, 0.42, a=20 if sgn > 0 else 25, ease='power2.inOut'); A.to(f'{side}-arm2', 0.67, 0.42, a=-25 if sgn > 0 else -20, ease='power2.inOut')
    A.to(f'{side}-body', 0.75, 0.33, 0, 0, sgn * 6, ease='power2.out')
A.to('s4-cam', 0, D, *cam_tf(1.1, 540, 1300)[:2], 0, 1.1, ease='sine.inOut')
files[p] = scene(p, D, art, A)
# eyes look down at the ball (whole eye group nudges down)
files[p] = files[p].replace('window.__timelines["s4"] = tl;', 'tl.fromTo("#s4 .eye",{attr:{transform:"translate(0,0)"}},{attr:{transform:"translate(6,12)"},duration:0.17,ease:Q("none",0.17),immediateRender:false},0.5);\n    window.__timelines["s4"] = tl;')

# ================================================================ S5 they play; MAN CITY (7.00-8.50) "It becomes Man City."
p, (t0, D) = 's5', SHOT[4]; A = Anim(p, D)
A.init('s5-cam', cam_tf(1.0)); A.init('s5-shk', (0, 0, 0, 1))
k_st, r1_st, r2_st = (300, 1640, 0, 1.15), (760, 1500, 0, 0.8), (960, 1560, 0, 0.9)
for sel, st in [('s5a', k_st), ('s5b', r1_st), ('s5c', r2_st), ('s5a-leg1', (8, -230, 25, 1)), ('s5a-leg2', (-8, -230, -10, 1)), ('s5a-arm1', (6, -415, 40, 1)), ('s5a-arm2', (-10, -415, -40, 1)), ('s5a-body', (0, 0, 0, 1)),
                ('s5b-body', (0, 0, 0, 1)), ('s5b-leg1', (8, -230, -30, 1)), ('s5b-leg2', (-8, -230, 30, 1)), ('s5b-arm1', (6, -415, 30, 1)), ('s5b-arm2', (-10, -415, -30, 1)),
                ('s5c-body', (0, 0, 0, 1)), ('s5c-leg1', (8, -230, 30, 1)), ('s5c-leg2', (-8, -230, -30, 1)), ('s5c-arm1', (6, -415, -30, 1)), ('s5c-arm2', (-10, -415, 30, 1)),
                ('s5-ball', (430, 1585, 0, 1)), ('s5-title', (504, 560, -4, 0.0))]:
    A.init(sel, st)
title = (f'<text x="0" y="0" text-anchor="middle" font-family="Archivo Black" font-size="118" fill="{SKY}" stroke="{INK}" stroke-width="16" stroke-linejoin="round" paint-order="stroke">MAN CITY</text>')
art = g('s5-cam', g('s5-shk', bg_street(p) + person('s5c', 'bert', side=True, flip=True, st=r2_st) + person('s5b', 'alf', side=True, flip=True, st=r1_st)
        + person('s5a', 'tom', side=True, st=k_st) + ball('s5-ball', 48, (430, 1585, 0, 1), shade=True)
        + g('s5-title', flat([(-400, -140), (400, -152), (388, 44), (-392, 56)], PAPER) + line((-400, -140), (400, -152), 12, 8) + line((-392, 56), (388, 44), 12, 8) + title, (504, 560, -4, 0.0))), cam_tf(1.0))
# wind-up and kick; the ball flies right; the other two run in; MAN CITY stamps down
A.to('s5a-leg1', 0, 0.17, a=45, ease='power2.in'); A.to('s5a-body', 0, 0.17, -10, 0, -4)
A.to('s5a-leg1', 0.17, 0.17, a=-75, ease='power4.out'); A.to('s5a-body', 0.17, 0.17, 10, 0, -8, ease='power3.out'); A.to('s5a-arm2', 0.17, 0.17, a=-100); A.to('s5a-arm1', 0.17, 0.17, a=60)
A.to('s5-ball', 0.25, 0.6, 1250, 900, 400, 0.8, 'power2.out')
A.to('s5a-leg1', 0.5, 0.33, a=-20); A.to('s5a-body', 0.5, 0.33, 0, 0, 0)
for k in range(4):
    sg = 1 if k % 2 == 0 else -1
    A.to('s5b-leg1', k * 0.33, 0.17, a=30 * sg, ease='none'); A.to('s5b-leg2', k * 0.33, 0.17, a=-30 * sg, ease='none'); A.to('s5b-arm1', k * 0.33, 0.17, a=-35 * sg, ease='none'); A.to('s5b-arm2', k * 0.33, 0.17, a=35 * sg, ease='none')
    A.to('s5c-leg1', k * 0.33 + 0.08, 0.17, a=-30 * sg, ease='none'); A.to('s5c-leg2', k * 0.33 + 0.08, 0.17, a=30 * sg, ease='none'); A.to('s5c-arm1', k * 0.33 + 0.08, 0.17, a=35 * sg, ease='none'); A.to('s5c-arm2', k * 0.33 + 0.08, 0.17, a=-35 * sg, ease='none')
    A.to('s5b-body', k * 0.33, 0.17, dy=-14 * sg, ease='power1.out'); A.to('s5c-body', k * 0.33 + 0.08, 0.17, dy=-14 * sg, ease='power1.out')
A.to('s5b', 0, D, dx=-200, ease='none'); A.to('s5c', 0, D, dx=-160, ease='none')
tt = s[4] + 0.6 - t0
A.to('s5-title', tt, 0.17, 504, 560, -4, 1.25, 'power3.out'); A.to('s5-title', tt + 0.17, 0.17, sc=1.0, ease='power2.out')
A.to('s5-cam', 0, D, *cam_tf(1.08, 540, 1100)[:2], 0, 1.08, ease='sine.inOut')
for k in range(2): A.to('s5-shk', tt + k * 0.0834, 0.0834, dx=12 * (1 if k == 0 else -1), dy=8 * (1 if k == 0 else -1), ease='none')
files[p] = scene(p, D, art, A)

# ================================================================ S6 ball rolls at the lens (8.50-10.0) "Did you know?"
p, (t0, D) = 's6', SHOT[5]; A = Anim(p, D)
A.init('s6-cam', cam_tf(1.0)); A.init('s6-ball', (540, 1240, 0, 1.2))
art = g('s6-cam', bg_street(p) + flat([(-200, 1340), (1280, 1340), (1280, 2120), (-200, 2120)], ASH)
        + ''.join(line((-120 + k * 150, 1420 + (k % 3) * 120), (-40 + k * 150, 1424 + (k % 3) * 120), 5, 3) for k in range(10))
        + ball('s6-ball', 120, (540, 1240, 0, 1.2), shade=False), cam_tf(1.0))
# bounces toward camera, growing, then settles big in frame for the question
A.to('s6-ball', 0, 0.25, 520, 1000, -60, 1.6, 'power2.out'); A.to('s6-ball', 0.25, 0.25, 520, 1240, -130, 2.0, 'power2.in')
A.to('s6-ball', 0.5, 0.25, 540, 1080, -180, 2.3, 'power2.out'); A.to('s6-ball', 0.75, 0.25, 540, 1250, -220, 2.6, 'power2.in')
A.to('s6-ball', 1.0, 0.5, 540, 1200, -235, 2.65, 'power2.out')
A.to('s6-cam', 0, D, *cam_tf(1.06, 540, 1100)[:2], 0, 1.06, ease='sine.inOut')
files[p] = scene(p, D, art, A)

# ================================================================ captions (2-4 words, timed to VO) + AI-honesty label
def at(i, fr): return s[i] + (e[i] - s[i]) * fr
C = [(at(0, 0), 'MANCHESTER, 1880.'), (at(1, 0), 'YOUNG MEN FIGHT'), (at(1, 0.5), 'IN THE STREETS.'), (at(2, 0), 'THE REPORTED FIX?'),
     (at(3, 0), 'A CHURCH STARTS'), (at(3, 0.47), 'A FOOTBALL TEAM.'), (at(4, 0), 'IT BECOMES'), (at(4, 0.45), 'MAN CITY.'), (at(5, 0), 'DID YOU KNOW?')]
C[0] = (0.0, C[0][1])
caps, cjs = [], []
for k, (t, txt) in enumerate(C):
    t = round(t * 12) / 12; t1 = (round(C[k + 1][0] * 12) / 12) if k + 1 < len(C) else TOTAL
    caps.append(f'<div id="cap{k}" class="clip cap" data-start="{t:.4f}" data-duration="{t1 - t:.4f}" data-track-index="0"><span>{txt}</span></div>')
    cjs.append(f'tl.fromTo("#cap{k} span",{{scale:1.18}},{{scale:1,duration:0.1667,ease:Q("power2.out",0.1667),immediateRender:false}},{t:.4f});')
LT = CUTS[5]
files['caps'] = f'''<template>
  <style>
    #caps{{position:absolute;inset:0;pointer-events:none}}
    #caps .cap{{position:absolute;left:120px;top:1076px;width:768px;text-align:center}}
    #caps .cap span{{display:inline-block;font-family:'Archivo Black';font-size:66px;line-height:1.04;color:{CAPY};-webkit-text-stroke:12px {INK};paint-order:stroke fill;letter-spacing:1px;max-width:640px}}
    #caps #label{{position:absolute;left:120px;top:300px;width:768px;text-align:center}}
    #caps #label span{{display:inline-block;font-family:'Archivo Black';font-size:30px;color:{PAPER};background:{INK};padding:8px 18px 6px;letter-spacing:1px}}
  </style>
  <div id="caps" data-composition-id="caps" data-width="1080" data-height="1920">
    {chr(10).join('    ' + c for c in caps)}
    <div id="label" class="clip" data-start="{LT:.4f}" data-duration="{TOTAL - LT:.4f}" data-track-index="1"><span>Illustration · not real footage</span></div>
  </div>
  <script>
    {Q_JS}
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join('    ' + j for j in cjs)}
    window.__timelines["caps"] = tl;
  </script>
</template>
'''
# ================================================================ paper grain over everything
files['paper'] = f'''<template>
  <style>
    #paper{{position:absolute;inset:0;pointer-events:none;mix-blend-mode:multiply}}
    #paper svg{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
  </style>
  <div id="paper" data-composition-id="paper" data-width="1080" data-height="1920">
    <svg viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">
      <defs><filter id="paper-f" x="0" y="0" width="100%" height="100%"><feTurbulence id="paper-turb" type="fractalNoise" baseFrequency="0.85" numOctaves="3" seed="4" stitchTiles="stitch"/><feColorMatrix type="matrix" values="0 0 0 0 0.36  0 0 0 0 0.24  0 0 0 0 0.14  0 0 0 -2.1 1.25"/></filter>
      <radialGradient id="paper-v" cx="50%" cy="48%" r="70%"><stop offset="60%" stop-color="#fff" stop-opacity="0"/><stop offset="100%" stop-color="{UMBER}" stop-opacity="0.45"/></radialGradient></defs>
      <rect width="1080" height="1920" filter="url(#paper-f)" opacity="0.5"/>
      <rect width="1080" height="1920" fill="url(#paper-v)"/>
    </svg>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    for (let k = 0; k <= {int(TOTAL * 12)}; k++) tl.set("#paper-turb", {{attr:{{seed:(k*13)%89+2}}}}, k/12);
    window.__timelines["paper"] = tl;
  </script>
</template>
'''
for k, v in files.items(): open(f'compositions/{k}.html', 'w').write(v)

hosts = ''.join(f'      <div id="s{i+1}" data-composition-id="s{i+1}" data-composition-src="compositions/s{i+1}.html" data-start="{st:.6f}" data-duration="{d:.6f}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:1"></div>\n' for i, (st, d) in enumerate(SHOT))
open('index.html', 'w').write(f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: {PAPER}; }}
      #root {{ position: relative; width: 1080px; height: 1920px; background: {PAPER}; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-fps="24" data-width="1080" data-height="1920">
{hosts}      <div id="paper" data-composition-id="paper" data-composition-src="compositions/paper.html" data-start="0" data-duration="{TOTAL}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:5"></div>
      <div id="caps" data-composition-id="caps" data-composition-src="compositions/caps.html" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:9"></div>
      <audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="{TOTAL}" data-track-index="10" data-volume="1"></audio>
      <audio id="drums" class="clip" src="assets/audio/drums.wav" data-start="0" data-duration="{TOTAL}" data-track-index="11" data-volume="0.55"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
''')

# ================================================================ design sheet (static page, screenshotted by Chrome)
def card(title, svg_body, vb, w, h):
    return f'<div class="card"><svg viewBox="{vb}" width="{w}" height="{h}">{svg_body}</svg><p>{title}</p></div>'
chars = ''
for who in ('tom', 'alf', 'bert', 'vicar'):
    chars += f'<div class="who"><h3>{CAST[who]["name"]}</h3><div class="row">'
    chars += card('front', person(f'd{who}f', who, side=False, shade=True, st=(260, 640, 0, 1)), '0 0 520 700', 260, 350)
    chars += card('side', person(f'd{who}s', who, side=True, shade=True, st=(260, 640, 0, 1)), '0 0 520 700', 260, 350)
    chars += '</div></div>'
bgs = card('street, Gorton (shots 2, 5, 6)', bg_street('d'), '0 0 1080 1920', 270, 480) + card('church (shot 3)', bg_church('d'), '0 0 1080 1920', 270, 480)
bgs += card('close-up burst (shots 1, 4)', f'<rect width="1080" height="1920" fill="{ASH}"/>' + burst(540, 1150, ASH, PAPER, 18, 90, 1600, 0.1) + burst(540, 900, SOOT, UMBER, 16, 120, 700) + big_fist('x', (540, 1000, -6, 1.0), cuff=RED), '0 0 1080 1920', 270, 480)
bgs += card('props: leather ball, MAN CITY type', ball('pb', 120, (540, 700, 0, 1.6)) + g('pt', title, (540, 1400, -4, 1.0)), '0 0 1080 1920', 270, 480)
sw = ''.join(f'<div class="sw"><div style="background:{c}"></div><b>{n}</b><code>{c}</code></div>' for n, c in PALETTE)
open('sheet.html', 'w').write(f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;background:{PAPER};font-family:'Archivo Black',Arial,sans-serif;color:{INK};width:2400px}}
.wrap{{padding:40px 50px}} h1{{font-size:56px;margin:0 0 6px}} .sub{{font-family:Arial;font-size:22px;margin:0 0 24px}}
.chars{{display:flex;gap:28px}} .who h3{{font-size:24px;margin:0 0 6px}} .row{{display:flex;gap:6px}}
.card{{background:#fff3;border:4px solid {INK};padding:6px}} .card p{{font-family:Arial;font-weight:700;font-size:18px;margin:4px 0 0}}
.bgs{{display:flex;gap:28px;margin-top:30px;align-items:flex-start}} .pal{{display:grid;grid-template-columns:1fr 1fr;gap:16px 30px;margin-left:20px}}
.sw{{display:flex;align-items:center;gap:14px;font-size:22px}} .sw div{{width:90px;height:90px;border:5px solid {INK}}} .sw code{{font-family:monospace;font-size:24px}}
</style></head><body><div class="wrap"><h1>Offside Stories · cartoon test · design sheet</h1>
<p class="sub">Gorton, Manchester, 1880. All shapes drawn as SVG in build.py; invented generic figures; no crest, no logo, no real likeness. Caption yellow {CAPY} is the brand caption colour, outside the drawing palette.</p>
<div class="chars">{chars}</div><div class="bgs">{bgs}<div><h3 style="font-size:28px;margin:0 0 14px 20px">Locked palette (8)</h3><div class="pal">{sw}</div></div></div></div></body></html>''')
print('built', TOTAL, [(round(a, 3), round(b, 3)) for a, b in SHOT])
