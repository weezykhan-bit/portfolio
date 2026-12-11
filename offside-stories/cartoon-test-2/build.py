"""Cartoon round 2 (35 s): Gorton, 1880. Draws every shot frame by frame (12 drawings a second, shown on twos at 24 fps)
with the jointed rigs in figures.py. Writes index.html, compositions/s01..s20.html, caps.html, paper.html, shots.json.
Facts: FACTS.md "Used". Times: vo/script.json (gen_vo.py)."""
import json, math
from figures import *

CAPY = '#F4C543'
S = json.load(open('vo/script.json'))
TOTAL = 35.0
FPS_D = 12

# ------------------------------------------------------------------ shot table (start, dur, framing, line)
SHOTS = [
    ('s01', 0.00, 2.00, 'ECU', 'ball flies at the lens over the MAN CITY banner', 'year+claim'),
    ('s02', 2.00, 1.50, 'CU', 'churchman under the bell, eyebrows up', 'claim'),
    ('s03', 3.50, 1.75, 'medium', 'Long Bert punches Brick', 'gangs'),
    ('s04', 5.25, 1.75, 'CU', 'Brick takes it, then winds up', 'gangs'),
    ('s05', 7.00, 1.50, 'medium', 'Brick kicks, Bert jumps', 'scuttle 1'),
    ('s06', 8.50, 1.50, 'wide', 'hundreds brawling in a dust cloud', 'scuttle 2'),
    ('s07', 10.00, 1.75, 'medium-wide', 'churchman on the church steps, tutting', 'church 1'),
    ('s08', 11.75, 1.75, 'CU', 'churchman points: off the streets', 'church 2'),
    ('s09', 13.50, 1.75, 'medium', 'Alfie bats in summer', 'cricket 1'),
    ('s10', 15.25, 1.75, 'medium', 'snow: Alfie shivers, bat dropped', 'cricket 2'),
    ('s11', 17.00, 1.50, 'medium-CU', 'churchman raises a football', 'football 1'),
    ('s12', 18.50, 1.75, 'medium', 'Bert kicks, Brick chases', 'football 2'),
    ('s13', 20.25, 1.75, 'medium', 'Brick and Alfie run after the ball', 'anna 1'),
    ('s14', 22.00, 1.50, 'CU', 'notice: ANNA CONNELL?', 'anna 2'),
    ('s15', 23.50, 1.50, 'CU', 'stamp: NO EVIDENCE', 'myth 1'),
    ('s16', 25.00, 1.50, 'medium', 'churchman shrugs', 'myth 2'),
    ('s17', 26.50, 2.00, 'wide', 'team runs past the ARDWICK 1887 sign', 'ardwick'),
    ('s18', 28.50, 2.00, 'wide', 'MANCHESTER CITY 1894 banner drops, all cheer', 'city'),
    ('s19', 30.50, 2.00, 'CU', 'boot kicks the ball at the lens', 'cta 1'),
    ('s20', 32.50, 2.50, 'medium', 'the four look at us; churchman points', 'cta 2'),
]

# ------------------------------------------------------------------ helpers
def ease(u, kind='io'):
    u = max(0.0, min(1.0, u))
    if kind == 'io': return u * u * (3 - 2 * u)
    if kind == 'out': return 1 - (1 - u) ** 3
    if kind == 'in': return u ** 3
    if kind == 'snap': return 1 - (1 - u) ** 5
    if kind == 'back':
        s = 2.2; u -= 1; return u * u * ((s + 1) * u + s) + 1
    return u

def lerp(a, b, u): return a + (b - a) * u

def keyed(t, keys, base=None):
    """keys: [(t, {..., '_e': ease}), ...]; dicts accumulate; numbers/tuples interpolate; strings switch early in the move."""
    cur = dict(base or {}); st = []
    for tk, d in keys:
        cur = {**cur, **d}; st.append((tk, dict(cur)))
    if t <= st[0][0]: return {k: v for k, v in st[0][1].items() if k != '_e'}
    for i in range(len(st) - 1):
        (t0, s0), (t1, s1) = st[i], st[i + 1]
        if t0 <= t < t1:
            u = ease((t - t0) / (t1 - t0), s1.get('_e', 'io'))
            out = {}
            for k, v1 in s1.items():
                if k == '_e': continue
                v0 = s0.get(k, v1)
                if isinstance(v1, (int, float)) and not isinstance(v1, bool) and isinstance(v0, (int, float)): out[k] = lerp(v0, v1, u)
                elif isinstance(v1, tuple): out[k] = tuple(lerp(a, b, u) for a, b in zip(v0, v1))
                else: out[k] = v1 if (t - t0) / (t1 - t0) > 0.25 else v0
            return out
    return {k: v for k, v in st[-1][1].items() if k != '_e'}

def hipy(who, ground, sc): c = CAST[who]; return ground - (c['thigh'] + c['shin']) * sc * 0.985 - 14 * sc

def shadow(x, y, w, op=0.22): return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(w)}" ry="{f(w * 0.14)}" fill="{INK}" opacity="{op}"/>'

def text(x, y, s, size, fill=PAPER, stroke=INK, sw=10, rot=0, anchor='middle', ls=2):
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="Archivo Black" font-size="{size}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" '
            f'paint-order="stroke fill" stroke-linejoin="round" text-anchor="{anchor}" letter-spacing="{ls}" transform="rotate({f(rot)} {f(x)} {f(y)})">{s}</text>')

def rect(pen, x, y, w, h, fill, wid=7, ink=True): return pen.blob([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill, wid, smooth=False, ink=ink)

def poly(pen, pts, fill, wid=7, ink=True, smooth=False): return pen.blob(pts, fill, wid, smooth=smooth, ink=ink)

def burst(cx, cy, c1, c2, n=16, r0=120, r1=1700, rot=0):
    b = ''
    for k in range(n):
        a0 = math.radians(rot) + k * 2 * math.pi / n; a1 = a0 + math.pi / n
        b += f'<path d="{path([(cx + r0 * math.cos(a0), cy + r0 * math.sin(a0)), (cx + r1 * math.cos(a0), cy + r1 * math.sin(a0)), (cx + r1 * math.cos(a1), cy + r1 * math.sin(a1)), (cx + r0 * math.cos(a1), cy + r0 * math.sin(a1))])}" fill="{c2 if k % 2 else c1}"/>'
    return b

def speedlines(pen, x, y, ang, n=5, L=260, spread=120):
    o = ''
    for k in range(n):
        off = (k - (n - 1) / 2) * spread / n
        nx, ny = -math.sin(ang), math.cos(ang)
        x0, y0 = x + nx * off - math.cos(ang) * 40, y + ny * off - math.sin(ang) * 40
        o += pen.stroke([(x0, y0), (x0 - math.cos(ang) * L * (0.6 + 0.4 * ((k * 7) % 3) / 2), y0 - math.sin(ang) * L * (0.6 + 0.4 * ((k * 7) % 3) / 2))], 9, 1)
    return o

def impact(pen, x, y, r=90, col=PAPER):
    pts = []
    for k in range(16):
        rr = r if k % 2 == 0 else r * 0.45
        a = k * math.pi / 8
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    return pen.blob(pts, col, 6, smooth=False)

def wave_banner(pen, cx, cy, w, h, label, t, size=150, col=SKY, drop=1.0, tilt=-3):
    """Crest-free cloth banner: wavy edges, poles, hand-painted letters riding the wave."""
    ph = t * 7.0
    top, bot = [], []
    for i in range(13):
        u = i / 12; x = cx - w / 2 + w * u
        dy = math.sin(ph + u * 6) * 16 + (x - cx) * math.tan(math.radians(tilt))
        top.append((x, cy - h / 2 * drop + dy)); bot.append((x, cy - h / 2 * drop + h * drop + dy + math.sin(ph * 1.3 + u * 5) * 10))
    o = pen.blob(top + bot[::-1], col, 9, smooth=False)
    o += pen.stroke([(top[0][0] + 20, top[0][1] + 18), (top[-1][0] - 20, top[-1][1] + 18)], 4, 2)
    if drop > 0.55:
        n = len(label); step = (w - 140) / max(1, n - 1)
        for i, ch in enumerate(label):
            u = (i * step + 70) / w; x = cx - w / 2 + w * u
            dy = math.sin(ph + u * 6) * 16 + (x - cx) * math.tan(math.radians(tilt))
            o += text(x, cy + size * 0.36 + dy - h / 2 * (drop - 1), ch, size, PAPER, INK, size * 0.11, rot=math.cos(ph + u * 6) * 6 + tilt)
    return o

# ------------------------------------------------------------------ backgrounds (drawn 3 times each for the line boil)
def bg_street(pen, ground=1420, sky=PAPER, crowd=False):
    b = f'<rect x="-300" y="-300" width="1680" height="2520" fill="{sky}"/>'
    for (x, y, r) in [(160, 330, 130), (460, 220, 170), (800, 340, 150), (1000, 190, 110)]:
        b += poly(pen, [(x - r, y), (x - r * .5, y - r * .7), (x + r * .4, y - r * .8), (x + r, y - r * .1), (x + r * .6, y + r * .5), (x - r * .6, y + r * .5)], ASH, 0, ink=False, smooth=True)
    for i, (x0, w, h) in enumerate([(-160, 380, 1000), (220, 330, 900), (550, 340, 1040), (890, 380, 960)]):
        top = ground - 40 - h
        b += rect(pen, x0, top, w, ground - top, UMBER, 8)
        b += rect(pen, x0 + w * .62, top - 120, w * .18, 125, UMBER, 6)
        b += poly(pen, [(x0 - 8, top + 4), (x0 + w + 8, top + 4), (x0 + w - 24, top - 36), (x0 + 24, top - 36)], SOOT, 6)
        b += f'<path d="{path([(x0 + w * .5, top - 118), (x0 + w * .15, top - 270), (x0 + w * .55, top - 310), (x0 + w * .95, top - 160)])}" fill="{SOOT}" opacity="0.5"/>'
        for r in range(4):
            for cc in range(2):
                wx, wy = x0 + 46 + cc * w * .5, top + 80 + r * 200
                if wy < ground - 260:
                    b += rect(pen, wx, wy, w * .27, 130, INK if (i + r + cc) % 3 else SOOT, 4)
                    b += pen.stroke([(wx + w * .135, wy + 8), (wx + w * .135, wy + 122)], 5, 5, False, col=UMBER)
        for r in range(8):
            yy = top + 70 + r * 110
            if yy < ground - 60: b += pen.stroke([(x0 + 14, yy), (x0 + w - 14, yy + 3)], 3.5, 1.5, False)
        b += rect(pen, x0 + w * .3, ground - 250, w * .3, 250, SOOT, 6)  # door
    b += rect(pen, -300, ground - 40, 1680, 1200, ASH, 8)
    for r in range(11):
        yy = ground + r * r * 5 + r * 42
        for k in range(-2, 15):
            xx = k * 110 + (r % 2) * 55 + ((k * 37 + r * 11) % 17) - 8
            b += pen.stroke([(xx, yy), (xx + 56 + r * 5, yy + ((k + r) % 5) - 2)], 5, 2, False)
    return b

def bg_church(pen, ground=1440):
    b = f'<rect x="-300" y="-300" width="1680" height="2520" fill="{PAPER}"/>'
    b += poly(pen, [(-300, ground), (1380, ground), (1380, 980), (980, 1040), (-300, 940)], ASH, 0, ink=False, smooth=False)
    b += poly(pen, [(120, ground), (120, 560), (520, 170), (920, 560), (920, ground)], ASH, 9)  # gable
    b += poly(pen, [(800, ground), (800, 150), (870, 10), (940, 150), (940, ground)], ASH, 7)  # tower
    b += poly(pen, [(830, 330), (910, 330), (910, 440), (830, 440)], INK, 5)  # belfry
    b += f'<path d="{path([(520, 170), (920, 560), (920, ground), (700, ground)])}" fill="{SOOT}" opacity="0.28"/>'
    b += poly(pen, [(380, 800), (380, 580), (520, 420), (660, 580), (660, 800)], SKY, 8)
    b += pen.stroke([(520, 432), (520, 796)], 7, 7, False) + pen.stroke([(382, 660), (658, 660)], 7, 7, False)
    for k in range(7): b += pen.stroke([(140, 880 + k * 80), (900, 884 + k * 80)], 3.5, 1.5, False)
    b += poly(pen, [(330, ground), (330, 1080), (520, 940), (710, 1080), (710, ground)], UMBER, 9)
    b += pen.stroke([(520, 960), (520, ground - 4)], 6, 6, False) + pen.dot(488, 1220, 10) + pen.dot(552, 1220, 10)
    b += rect(pen, 250, ground - 10, 540, 50, ASH, 6) + rect(pen, 200, ground + 36, 640, 50, ASH, 6)  # steps
    b += rect(pen, -300, ground + 80, 1680, 1200, SKIN, 8)
    for k in range(6): b += pen.stroke([(-80 + k * 230, ground + 200 + k * 26), (60 + k * 230, ground + 200 + k * 26)], 5, 2, False, col=UMBER)
    return b

def bg_field(pen, winter=False, ground=1380):
    skyc = ASH if winter else PAPER
    b = f'<rect x="-300" y="-300" width="1680" height="2520" fill="{skyc}"/>'
    if not winter:
        b += burst(820, 360, PAPER, SKIN, 18, 150, 1500, 4)
        b += pen.blob([(820 + 130 * math.cos(a * math.pi / 8), 360 + 130 * math.sin(a * math.pi / 8)) for a in range(16)], SKIN, 8)
    b += poly(pen, [(-300, ground - 30), (200, ground - 110), (600, ground - 60), (1000, ground - 130), (1380, ground - 70), (1380, ground + 40), (-300, ground + 40)], SOOT if winter else UMBER, 7, smooth=True)
    b += rect(pen, -300, ground, 1680, 1200, PAPER if winter else SKIN, 8)
    for k in range(40):
        x = (k * 173) % 1300 - 100; y = ground + 60 + (k * 97) % 520
        b += pen.stroke([(x, y), (x + 8, y - 34), (x + 18, y)], 4, 2, False, col=ASH if winter else UMBER)
    return b

def bg_board(pen):
    b = f'<rect x="-300" y="-300" width="1680" height="2520" fill="{UMBER}"/>'
    for k in range(14): b += pen.stroke([(-200, 120 + k * 140), (1300, 135 + k * 140)], 6, 3, False, col=INK)
    for k in range(30):
        x, y = (k * 211) % 1080, (k * 157) % 1900
        b += pen.stroke([(x, y), (x + 120, y + 6)], 3, 1, False, col=shade(UMBER, 0.7))
    return b

def bg_plain(pen, c1=ASH, c2=PAPER, cx=540, cy=900, rot=0, n=18):
    return f'<rect x="-300" y="-300" width="1680" height="2520" fill="{c1}"/>' + burst(cx, cy, c1, c2, n, 100, 1800, rot)

# ------------------------------------------------------------------ figure props
def bat(pen, wx, wy, ang, L=210):
    u = (math.sin(math.radians(ang)), math.cos(math.radians(ang)))
    n = (-u[1], u[0])
    p0 = (wx - u[0] * 30, wy - u[1] * 30); p1 = (wx + u[0] * 60, wy + u[1] * 60); p2 = (wx + u[0] * L, wy + u[1] * L)
    o = pen.blob(capsule(p0, p1, 8, 8, 0, 4), INK, 4)
    o += pen.blob([(p1[0] + n[0] * 12, p1[1] + n[1] * 12), (p2[0] + n[0] * 22, p2[1] + n[1] * 22), (p2[0] - n[0] * 22, p2[1] - n[1] * 22), (p1[0] - n[0] * 12, p1[1] - n[1] * 12)], PAPER, 6, smooth=False)
    return o

def wrist(who, P, arm=1):
    """Where a figure's hand is (for props). Replays the rig maths from figures.figure for side view."""
    c = CAST[who]; p = dict(DEF); p.update(P)
    sc, D = p['sc'], p['dir']; lean = p['lean'] + (c.get('stoop', 0) if p['view'] != 'front' else 0)
    up = V(180 - lean, 1.0); fwd = (math.cos(math.radians(lean)), math.sin(math.radians(lean)))
    neck = add((0, 0), up, c['torso'])
    if p['view'] == 'front':
        side = 1 if arm == 1 else -1
        sh = add(add(neck, (c['chest'] * 0.95 * side, 0)), up, -12)
        el = add(sh, V(p['sa%d' % arm] * side, 1), c['uarm']); wr = add(el, V((p['sa%d' % arm] + p['ea%d' % arm]) * side, 1), c['farm'])
        ang = (p['sa%d' % arm] + p['ea%d' % arm]) * side
        return (p['x'] + wr[0] * sc, p['y'] + wr[1] * sc), ang
    sh = add(neck, up, -14); sh = add(sh, fwd, -c['chest'] * 0.15 if arm == 1 else c['chest'] * 0.1)
    el = add(sh, V(p['sa%d' % arm], 1), c['uarm']); wr = add(el, V(p['sa%d' % arm] + p['ea%d' % arm], 1), c['farm'])
    wr = add(wr, V(p['sa%d' % arm] + p['ea%d' % arm], 1), c['handr'] * 0.8)
    ang = p['sa%d' % arm] + p['ea%d' % arm]
    return (p['x'] + D * wr[0] * sc, p['y'] + wr[1] * sc), (ang if D > 0 else -ang)

def headpos(who, P):
    c = CAST[who]; p = dict(DEF); p.update(P)
    lean = p['lean'] + (c.get('stoop', 0) if p['view'] != 'front' else 0)
    up = V(180 - lean, 1.0); neck = add((0, 0), up, c['torso'])
    hu = V(180 - (lean + p['head']), 1); hc = add(add(neck, up, -4), hu, c['neck'] + c['head'] * 0.85)
    D = p['dir'] if p['view'] != 'front' else 1
    return (p['x'] + D * hc[0] * p['sc'], p['y'] + hc[1] * p['sc'])

# ------------------------------------------------------------------ run cycle
def run_pose(ph, base):
    s = math.sin(ph * 2 * math.pi); c2 = math.cos(ph * 2 * math.pi)
    p = dict(base)
    p.update(hip1=10 + 42 * s, kn1=-25 - 45 * max(0, -s) - 20 * (1 + c2) / 2, hip2=10 - 42 * s, kn2=-25 - 45 * max(0, s) - 20 * (1 - c2) / 2,
             sa1=10 - 50 * s, ea1=80, sa2=10 + 50 * s, ea2=80, lean=base.get('lean', 16))
    p['y'] = base['y'] - abs(math.cos(ph * 2 * math.pi)) * 22 * base.get('sc', 1)
    return p

# ================================================================== shots: each returns (bg_fn, draw_fn(t, pen), cam_fn(t))
def cam_push(s0, s1, cx=540, cy=960, dur=1.0, shakes=()):
    def cam(t):
        u = ease(t / dur, 'io'); sc = lerp(s0, s1, u); ox = oy = 0
        for (ts, amp) in shakes:
            if ts <= t < ts + 0.25:
                k = int((t - ts) * 12); ox += amp * (1 if k % 2 == 0 else -1) * (1 - (t - ts) * 4); oy += amp * 0.6 * (1 if k % 2 else -1) * (1 - (t - ts) * 4)
        return sc, cx, cy, ox, oy
    return cam

SH = {}

def shot(fn):
    SH[fn.__name__] = fn; return fn

@shot
def s01(D):
    def bg(pen): return f'<rect x="-300" y="-300" width="1680" height="2520" fill="{ASH}"/>'
    def draw(t, pen):
        o = burst(540, 1000, ASH, PAPER, 18, 90, 1900, t * 30)
        o += wave_banner(pen, 540, 600 + math.sin(t * 2) * 10, 860, 280, 'MAN CITY', t + 0.2, 150, SKY, 1.0, -4)
        # ball: already kicked on frame 0, arcs up, then rushes the lens
        u = t / D
        bx = lerp(250, 600, ease(min(1, u * 1.6), 'out')); by = 1480 - 600 * math.sin(min(1, u * 1.25) * math.pi * 0.55) + 120 * max(0, u - 0.7)
        r = 130 + 120 * u + 420 * max(0, u - 0.62) ** 1.6 * 4
        if u < 0.6: o += speedlines(pen, bx - r * 0.6, by + r * 0.5, math.atan2(-0.9, 0.6), 6, 300, r * 1.4)
        # the kicker's boot leaving frame bottom-left
        if t < 0.5:
            k = t / 0.5; bx0, by0 = lerp(120, -260, k), lerp(1720, 2200, k)  # boot only, leaving frame
            o += pen.blob(capsule((bx0 - 300, by0 + 420), (bx0, by0), 95, 80, 0.05), SOOT, 12)
            o += pen.blob([(bx0 - 70, by0 - 80), (bx0 + 150, by0 - 140), (bx0 + 200, by0 - 40), (bx0 + 60, by0 + 70), (bx0 - 60, by0 + 60)], INK, 10)
            o += impact(pen, 250, 1520, 110 * (1 - k), PAPER) if k < 0.6 else ''
        o += ball(pen, bx, by, r, t * 400)
        return o
    return bg, draw, cam_push(1.02, 1.07, 540, 900, D, [(0, 14)])

@shot
def s02(D):
    who = 'canon'; sc = 2.5
    def bg(pen):
        b = f'<rect x="-300" y="-300" width="1680" height="2520" fill="{ASH}"/>'
        for r in range(12):
            for k in range(6):
                x = k * 220 - 60 + (r % 2) * 110; y = r * 170 - 40
                b += rect(pen, x, y, 210, 160, shade(ASH, 0.92 if (r + k) % 3 else 0.84), 4)
        b += poly(pen, [(640, 980), (640, 560), (820, 360), (1000, 560), (1000, 980)], SKY, 8)
        b += pen.stroke([(820, 372), (820, 976)], 7, 7, False) + pen.stroke([(642, 700), (998, 700)], 7, 7, False)
        b += rect(pen, -100, 120, 900, 44, UMBER, 7)  # bell beam
        return b
    def draw(t, pen):
        sw = math.sin(t * 7.5) * 26 * max(0.3, 1 - t / D)
        a = math.radians(sw); px, py = 300, 160
        def R(x, y): return (px + x * math.cos(a) - y * math.sin(a), py + x * math.sin(a) + y * math.cos(a))
        o = pen.blob([R(-20, 0), R(20, 0), R(40, 60), R(70, 150), R(135, 260), R(-135, 260), R(-70, 150), R(-40, 60)], UMBER, 9)
        o += pen.stroke([R(-120, 240), R(120, 240)], 6, 6, False, col=SKIN)
        o += pen.blob([(R(0, 270)[0] + 26 * math.cos(q * math.pi / 4), R(0, 270)[1] + 26 * math.sin(q * math.pi / 4)) for q in range(8)], INK, 3)
        if t < 0.35: o += ''.join(pen.stroke([R(150 + 30 * k, 200 + 40 * k), R(220 + 40 * k, 210 + 60 * k)], 9, 2, False) for k in range(3))
        P = keyed(t, [(0, dict(x=560, y=1560, sc=sc, dir=1, lean=-6, head=-14, sa1=40, ea1=110, sa2=-10, ea2=30, hand1='point', brow='up', mouth='o', look=(-0.3, 1))),
                      (0.45, dict(head=-4, look=(1, 0.2), mouth='smile', brow='up', sa1=120, ea1=-30, _e='back')),
                      (1.0, dict(head=-8, look=(0.4, 0.1), brow='worried', mouth='grin')), (D, dict(head=-6))])
        o += figure(who, P, pen)
        return o
    return bg, draw, cam_push(1.0, 1.06, 560, 900, D)

def brawl(t, pen, ground, keysB, keysK, scB=1.25, scK=1.3):
    PB = keyed(t, keysB); PK = keyed(t, keysK)
    PB['y'] = hipy('long', ground, scB) + PB.get('dy', 0); PK['y'] = hipy('brick', ground, scK) + PK.get('dy', 0)
    PB.pop('dy', None); PK.pop('dy', None)
    o = shadow(PB['x'], ground + 6, 120 * scB) + shadow(PK['x'], ground + 6, 120 * scK)
    return o, PB, PK

@shot
def s03(D):
    G = 1640
    kB = [(0, dict(x=330, sc=1.25, lean=-8, head=4, sa1=-60, ea1=110, sa2=60, ea2=90, hip1=22, kn1=-14, hip2=-24, kn2=-10, brow='angry', mouth='grit', look=(1, 0))),
          (0.33, dict(x=400, lean=18, head=-4, sa1=88, ea1=4, sa2=30, ea2=100, hip1=34, kn1=-20, _e='snap')),
          (0.75, dict(x=380, lean=6, sa1=40, ea1=90, mouth='grin')),
          (1.2, dict(x=360, lean=30, head=-12, dy=40, kn1=-50, kn2=-40, hip1=40, sa1=60, ea1=110, mouth='o', brow='up', _e='snap')),
          (D, dict(x=350, lean=24, dy=30))]
    kK = [(0, dict(x=730, sc=1.3, dir=-1, lean=4, head=0, sa1=50, ea1=100, sa2=70, ea2=100, hip1=20, kn1=-14, hip2=-16, kn2=-10, brow='angry', mouth='grit', look=(1, 0))),
          (0.33, dict(x=740)), (0.42, dict(x=790, lean=-26, head=-30, sa1=-110, ea1=30, sa2=150, ea2=-20, hand1='open', hand2='open', brow='worried', mouth='o', look=(-0.6, 0.6), _e='snap')),
          (0.9, dict(x=770, lean=-6, head=0, sa1=-40, ea1=100, sa2=40, ea2=100, hand1='fist', hand2='fist', brow='angry', mouth='shout', look=(1, 0))),
          (1.25, dict(x=730, lean=22, sa1=95, ea1=10, hip1=34, kn1=-22, _e='snap')), (D, dict(x=725))]
    def bg(pen): return bg_street(pen, G - 60)
    def draw(t, pen):
        o, PB, PK = brawl(t, pen, G, kB, kK)
        o += figure('brick', PK, pen) + figure('long', PB, pen)
        if 0.33 <= t < 0.6: o += impact(pen, 690, 870, 110)
        if 1.25 <= t < 1.45: o += impact(pen, 560, 960, 80)
        return o
    return bg, draw, cam_push(1.02, 1.1, 560, 1150, D, [(0.33, 16), (1.25, 10)])

@shot
def s04(D):
    def bg(pen): return bg_plain(pen, SOOT, UMBER, 560, 760, 0, 16)
    def draw(t, pen):
        o = burst(560, 760, SOOT, UMBER, 16, 100, 1800, t * 20)
        P = keyed(t, [(0, dict(x=620, y=1640, sc=2.6, dir=-1, lean=4, head=0, sa1=60, ea1=100, sa2=40, ea2=110, brow='angry', mouth='grit', look=(1, 0))),
                      (0.25, dict(x=700, lean=-18, head=-30, brow='worried', mouth='o', look=(-0.5, 0.8), blink=False, _e='snap')),
                      (0.42, dict(blink=True)), (0.6, dict(blink=False, head=-20)),
                      (1.0, dict(x=640, lean=6, head=6, brow='angry', mouth='shout', look=(1, 0), sa1=-50, ea1=120, sa2=60, ea2=100)),
                      (D, dict(x=630, head=8, sa1=-70))])
        o += figure('brick', P, pen)
        # Bert's fist and sleeve come in from the left for the hit
        if t < 0.7:
            k = ease(min(1, t / 0.25), 'snap') if t < 0.25 else 1 - (t - 0.25) / 0.45
            fx = lerp(-200, 360, k)
            o += pen.blob(capsule((fx - 520, 640), (fx, 560), 70, 62, 0.05), UMBER, 12)
            o += pen.blob([(fx - 30, 480), (fx + 90, 490), (fx + 120, 570), (fx + 80, 650), (fx - 30, 640)], SKIN, 10)
            o += ''.join(pen.stroke([(fx + 100, 510 + 40 * q), (fx + 50, 515 + 40 * q)], 8, 3, False) for q in range(3))
        if 0.25 <= t < 0.6:
            o += impact(pen, 480, 560, 140)
            hx, hy = headpos('brick', dict(x=700, y=1640, sc=2.6, dir=-1, lean=-18, head=-30))
            for q in range(5):  # stars
                a = t * 9 + q * 1.25
                sx, sy = hx + math.cos(a) * 230, hy - 260 + math.sin(a) * 60
                o += pen.blob([(sx + (28 if j % 2 == 0 else 12) * math.cos(j * math.pi / 5), sy + (28 if j % 2 == 0 else 12) * math.sin(j * math.pi / 5)) for j in range(10)], CAPY if False else PAPER, 4, smooth=False)
        return o
    return bg, draw, cam_push(1.0, 1.05, 560, 900, D, [(0.25, 20)])

@shot
def s05(D):
    G = 1660
    kK = [(0, dict(x=640, sc=1.3, dir=-1, lean=-6, head=6, sa1=-40, ea1=60, sa2=50, ea2=70, hip1=-30, kn1=-20, hip2=-8, kn2=-10, brow='angry', mouth='shout', look=(1, 0))),
          (0.4, dict(lean=-16, hip1=82, kn1=-6, sa1=-70, sa2=90, foot1=20, _e='snap')), (0.8, dict(hip1=40, kn1=-30)), (D, dict(hip1=10, kn1=-10, lean=0, mouth='grit'))]
    kB = [(0, dict(x=300, sc=1.25, dir=1, lean=4, sa1=50, ea1=90, sa2=40, ea2=100, hip1=8, kn1=-10, hip2=-8, kn2=-8, brow='up', mouth='o', look=(1, -0.2))),
          (0.33, dict(dy=-150, hip1=60, kn1=-100, hip2=30, kn2=-110, sa1=150, ea1=10, sa2=120, ea2=20, hand1='open', hand2='open', lean=-10, _e='out')),
          (0.7, dict(dy=-10, hip1=20, kn1=-40, hip2=-10, kn2=-30, _e='in')), (0.85, dict(dy=24, kn1=-60, kn2=-50, _e='out')), (D, dict(dy=0, kn1=-10, kn2=-10, mouth='grit', brow='angry', hand1='fist', hand2='fist', sa1=60, sa2=40))]
    def bg(pen): return bg_street(pen, G - 60)
    def draw(t, pen):
        PK = keyed(t, kK); PB = keyed(t, kB)
        PK['y'] = hipy('brick', G, 1.3); PB['y'] = hipy('long', G, 1.25) + PB.pop('dy', 0); PK.pop('dy', None)
        o = shadow(PK['x'], G + 6, 150) + shadow(PB['x'], G + 6, 140 * (1 - max(0, hipy('long', G, 1.25) - PB['y']) / 400))
        o += figure('long', PB, pen) + figure('brick', PK, pen)
        if 0.4 <= t < 0.62: o += speedlines(pen, 420, 1420, math.pi, 4, 220, 140)
        return o
    return bg, draw, cam_push(1.04, 1.0, 540, 1200, D, [(0.4, 10)])

@shot
def s06(D):
    crowd = []
    whos = ['long', 'brick', 'kid', 'long', 'brick', 'long', 'brick', 'kid', 'long', 'brick', 'long', 'brick', 'long', 'kid', 'brick']
    rows = [(1180, 0.34), (1400, 0.46), (1660, 0.6)]
    for i, w in enumerate(whos):
        r = i // 5; g, sc = rows[r]; x = 90 + (i % 5) * 225 + (r % 2) * 100 - 50
        crowd.append((w, x, g, sc, 1 if ((i + r) % 2) else -1, i * 0.37))
    def bg(pen): return bg_street(pen, 1100)
    def draw(t, pen):
        o = ''
        for k in range(6):  # dust kicked up behind the scrum
            cx = 100 + k * 180 + math.sin(t * 5 + k) * 20; cy = 1080 + (k % 2) * 50 + math.cos(t * 4 + k) * 14; rr = 70 + (k % 3) * 24
            o += pen.blob([(cx + rr * math.cos(a * math.pi / 5) * (1 + 0.12 * math.sin(a * 2 + t * 6)), cy + rr * 0.6 * math.sin(a * math.pi / 5)) for a in range(10)], shade(PAPER, 0.93), 4)
        for (w, x, g, sc, d, ph) in crowd:
            q = (t * 2.4 + ph) % 1
            if q < 0.5: P = dict(lean=16, sa1=88, ea1=6, sa2=30, ea2=100, hip1=30, kn1=-16, hip2=-24, kn2=-14, brow='angry', mouth='grit')
            else: P = dict(lean=-10, sa1=-50, ea1=110, sa2=60, ea2=90, hip1=10, kn1=-20, hip2=-18, kn2=-8, brow='angry', mouth='shout')
            P.update(x=x + math.sin((t + ph) * 9) * 14, y=hipy(w, g, sc) - abs(math.sin((t + ph) * 8)) * 16, sc=sc, dir=d, look=(1, 0))
            o += shadow(P['x'], g + 4, 110 * sc) + figure(w, P, pen)
            if q < 0.12: o += impact(pen, P['x'] + d * 120 * sc, P['y'] - 120 * sc, 40 * sc / 0.4)
        return o
    return bg, draw, cam_push(1.08, 1.0, 540, 1300, D)

@shot
def s07(D):
    G = 1440
    def bg(pen): return bg_church(pen, G)
    def draw(t, pen):
        sh = math.sin(t * 9) * 10
        P = keyed(t, [(0, dict(x=640, sc=1.05, dir=-1, lean=4, head=0, sa1=40, ea1=100, sa2=-5, ea2=30, hand1='point', brow='worried', mouth='frown', look=(1, -0.2))),
                      (0.6, dict(head=10, sa1=60, ea1=95)), (1.2, dict(head=-6, brow='angry')), (D, dict(head=4))])
        P['head'] += sh
        P['y'] = hipy('canon', G - 20, 1.05)
        o = shadow(P['x'], G - 14, 120) + figure('canon', P, pen)
        # distant scuffle smoke off left
        for k in range(3):
            o += pen.blob([(60 + k * 60 + 50 * math.cos(a * math.pi / 4), 1350 - k * 20 + 30 * math.sin(a * math.pi / 4) + math.sin(t * 6 + k) * 6) for a in range(8)], PAPER, 4)
        return o
    return bg, draw, cam_push(1.0, 1.08, 600, 1050, D)

@shot
def s08(D):
    def bg(pen): return bg_plain(pen, ASH, PAPER, 820, 700, 0, 18)
    def draw(t, pen):
        o = burst(820, 700, ASH, PAPER, 18, 100, 1800, -t * 16)
        P = keyed(t, [(0, dict(x=430, y=1720, sc=2.3, dir=1, lean=-4, head=4, sa1=20, ea1=90, sa2=-10, ea2=40, hand1='fist', brow='worried', mouth='flat', look=(1, 0))),
                      (0.25, dict(sa1=-20, ea1=120, lean=-10, head=-6, _e='in')),
                      (0.5, dict(sa1=100, ea1=-4, hand1='point', lean=6, head=-2, brow='angry', mouth='shout', _e='back')),
                      (D, dict(sa1=104, head=2, mouth='grit'))])
        o += figure('canon', P, pen)
        return o
    return bg, draw, cam_push(1.0, 1.06, 560, 900, D, [(0.5, 8)])

@shot
def s09(D):
    G = 1560
    def bg(pen):
        b = bg_field(pen, False, 1380)
        for k in range(3): b += rect(pen, 840 + k * 34, 1260, 16, 200, PAPER, 4)  # stumps
        return b
    def draw(t, pen):
        P = keyed(t, [(0, dict(x=500, sc=1.6, dir=1, lean=10, head=6, sa1=-140, ea1=-30, sa2=-130, ea2=-20, hip1=20, kn1=-20, hip2=-20, kn2=-14, brow='flat', mouth='flat', look=(1, 0.1))),
                      (0.5, dict(sa1=-160, ea1=-20, lean=-6, mouth='grit', brow='angry', _e='in')),
                      (0.7, dict(sa1=60, ea1=-10, sa2=70, ea2=-20, lean=20, hip1=34, kn1=-30, mouth='grin', brow='up', look=(1, 0.6), _e='snap')),
                      (D, dict(sa1=90, sa2=100, lean=24))])
        P['y'] = hipy('kid', G, 1.6)
        o = shadow(P['x'], G + 6, 120)
        (wx, wy), ang = wrist('kid', P, 1)
        o += figure('kid', P, pen) + bat(pen, wx, wy, ang + 180 - 180, 240)
        if t >= 0.7:
            k = (t - 0.7) / (D - 0.7)
            bx, by = lerp(760, 1200, k), lerp(1300, 300, k)
            o += speedlines(pen, bx, by, math.atan2(-1000, 440), 4, 200, 60) + ball(pen, bx, by, 30, t * 500)
            if t < 0.9: o += impact(pen, 740, 1320, 80)
        return o
    return bg, draw, cam_push(1.0, 1.06, 540, 1100, D, [(0.7, 8)])

@shot
def s10(D):
    G = 1560
    def bg(pen):
        b = bg_field(pen, True, 1380)
        b += bat(pen, 760, 1600, 100, 240)
        return b
    def draw(t, pen):
        shiv = math.sin(t * 40) * 4
        P = dict(x=480 + shiv, sc=1.6, dir=1, lean=8, head=-4 + shiv * 0.6, sa1=40, ea1=118, sa2=46, ea2=112, hip1=4, kn1=-14, hip2=-6, kn2=-12,
                 hand1='open', hand2='open', brow='worried', mouth='grit', look=(0.6, 0.4), blink=(int(t * 12) % 9 == 4))
        P['y'] = hipy('kid', G, 1.6) + 10
        o = shadow(P['x'], G + 6, 110) + figure('kid', P, pen)
        hx, hy = headpos('kid', P)
        for k in range(3):  # breath puffs
            q = (t * 1.6 + k / 3) % 1
            o += pen.blob([(hx + 120 + q * 120 + 24 * (1 + q) * math.cos(a * math.pi / 3), hy + 40 - q * 50 + 18 * (1 + q) * math.sin(a * math.pi / 3)) for a in range(6)], PAPER, 3)
        for k in range(46):  # snow
            x = (k * 97 + t * 60 * (1 + k % 3)) % 1180 - 50; y = (k * 211 + t * 260 * (1 + (k % 4) * 0.3)) % 2000 - 40
            o += pen.dot(x, y, 7 + (k % 3) * 3, PAPER)
        return o
    return bg, draw, cam_push(1.04, 1.0, 540, 1100, D)

@shot
def s11(D):
    def bg(pen): return bg_church(pen, 1440)
    def draw(t, pen):
        P = keyed(t, [(0, dict(x=540, y=1500, sc=1.9, dir=1, lean=-6, head=-6, sa1=30, ea1=100, sa2=-20, ea2=90, hand1='open', hand2='open', brow='flat', mouth='smile', look=(0.4, 0.2))),
                      (0.3, dict(lean=-2, head=-4, sa1=160, ea1=-10, sa2=150, ea2=10, brow='up', mouth='grin', look=(0.2, 1), _e='back')), (D, dict(sa1=168, sa2=158, head=-10))])
        o = ''
        (w1, _), (w2, _) = wrist('canon', P, 1), wrist('canon', P, 2)
        bx, by = (w1[0] + w2[0]) / 2 + 10, min(w1[1], w2[1]) - 70
        if t >= 0.3:
            k = min(1, (t - 0.3) / 0.3)
            o += ''.join(pen.stroke([(bx + math.cos(a) * 120, by + math.sin(a) * 120), (bx + math.cos(a) * (120 + 110 * k), by + math.sin(a) * (120 + 110 * k))], 10, 2, False) for a in [q * math.pi / 5 for q in range(10)])
        o += figure('canon', P, pen) + ball(pen, bx, by, 80, t * 30)
        return o
    return bg, draw, cam_push(1.0, 1.1, 540, 1000, D)

@shot
def s12(D):
    G = 1650
    def bg(pen): return bg_street(pen, G - 60)
    def draw(t, pen):
        PB = keyed(t, [(0, dict(x=330, sc=1.3, dir=1, lean=4, head=6, sa1=-40, ea1=40, sa2=60, ea2=40, hip1=-40, kn1=-60, hip2=-4, kn2=-8, brow='angry', mouth='grit', look=(1, -0.5))),
                       (0.45, dict(lean=-14, hip1=78, kn1=-8, sa1=-60, sa2=80, mouth='grin', brow='up', look=(1, 0.3), foot1=20, _e='snap')), (D, dict(hip1=50, kn1=-30, lean=-4))])
        PB['y'] = hipy('long', G, 1.3)
        o = shadow(PB['x'], G + 6, 150)
        if t < 0.45: bx, by, r = 520, G - 40, 42
        else:
            k = (t - 0.45) / (D - 0.45); bx, by, r = lerp(520, 1200, k), G - 40 - math.sin(k * math.pi * 0.8) * 600, 42
        if t >= 0.45: o += speedlines(pen, bx, by, math.atan2(-600, 700) if t < 1.0 else 0.4, 4, 200, 60)
        o += shadow(bx, G + 4, 46) if t < 0.6 else ''
        # Brick bursting in from the right, chasing
        PK = run_pose(t * 1.8, dict(x=lerp(1180, 860, t / D), sc=1.2, dir=-1, lean=16, brow='up', mouth='shout', look=(1, 0.4), y=hipy('brick', G + 20, 1.2)))
        PK['dir'] = 1 if t > 0.8 else -1
        o += shadow(PK['x'], G + 24, 120) + figure('brick', PK, pen)
        o += figure('long', PB, pen) + ball(pen, bx, by, r, t * 600)
        if 0.45 <= t < 0.65: o += impact(pen, 560, G - 60, 90)
        return o
    return bg, draw, cam_push(1.02, 1.08, 560, 1200, D, [(0.45, 10)])

@shot
def s13(D):
    G = 1600
    def bg(pen): return bg_street(pen, G - 40)
    def draw(t, pen):
        pan = t * 160
        o = f'<g transform="translate({f(-pan)},0)">' + '</g>'
        PK = run_pose(t * 2.2, dict(x=380, sc=1.15, dir=1, lean=18, brow='up', mouth='shout', look=(1, 0), y=hipy('brick', G, 1.15)))
        PA = run_pose(t * 2.6 + 0.4, dict(x=700, sc=1.4, dir=1, lean=14, brow='up', mouth='grin', look=(1, 0.3), y=hipy('kid', G + 40, 1.4)))
        PA['sa2'] = 150; PA['ea2'] = -10; PA['hand2'] = 'open'
        bx = 980 + math.sin(t * 3) * 20; by = G + 10 - abs(math.sin(t * 6)) * 120
        o += shadow(PK['x'], G + 4, 120) + shadow(PA['x'], G + 44, 100) + shadow(bx, G + 50, 40)
        o += figure('brick', PK, pen) + figure('kid', PA, pen) + ball(pen, bx, by, 40, t * 700)
        return o
    return bg, draw, cam_push(1.0, 1.04, 540, 1150, D)

@shot
def s14(D):
    def bg(pen): return bg_board(pen)
    def draw(t, pen):
        sw = math.sin(t * 5) * 2.5
        a = math.radians(sw); cx, cy = 540, 360
        def R(x, y): return (cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a))
        o = pen.blob([R(-380, 0), R(380, -10), R(400, 900), R(-390, 910)], PAPER, 10, smooth=False)
        o += pen.dot(*R(0, 30), 18, RED)
        o += f'<g transform="rotate({f(sw)} {cx} {cy})">'
        o += text(540, 520, "THE RECTOR'S", 70, INK, PAPER, 0) + text(540, 600, 'DAUGHTER', 70, INK, PAPER, 0)
        o += text(540, 790, 'ANNA', 150, UMBER, PAPER, 0) + text(540, 950, 'CONNELL', 130, UMBER, PAPER, 0)
        o += '</g>'
        for k in range(4): o += pen.stroke([R(-320, 680 + k * 300 * 0), R(-300 + k * 10, 690)], 1, 1, False) if False else ''
        q = ease(min(1, t / 0.5), 'back')
        o += f'<g transform="translate(830,1080) scale({f(q)}) rotate(12)">' + text(0, 0, '?', 380, CAPY, INK, 30) + '</g>'
        return o
    return bg, draw, cam_push(1.0, 1.06, 540, 700, D)

@shot
def s15(D):
    def bg(pen): return bg_board(pen)
    def draw(t, pen):
        cx, cy = 540, 360
        o = pen.blob([(160, 360), (920, 350), (940, 1260), (150, 1270)], PAPER, 10, smooth=False) + pen.dot(540, 390, 18, RED)
        o += text(540, 520, "THE RECTOR'S", 70, INK, PAPER, 0) + text(540, 600, 'DAUGHTER', 70, INK, PAPER, 0)
        o += text(540, 790, 'ANNA', 150, UMBER, PAPER, 0) + text(540, 950, 'CONNELL', 130, UMBER, PAPER, 0)
        if t < 0.33:
            k = ease(t / 0.33, 'in'); sy = lerp(-400, 760, k)
            o += pen.blob(capsule((560, sy - 500), (560, sy - 160), 50, 50), UMBER, 8) + rect(pen, 330, sy - 160, 460, 120, SOOT, 8)
        else:
            k = min(1, (t - 0.33) / 0.15)
            o += f'<g transform="translate(540,860) rotate(-12) scale({f(1.25 - 0.25 * k)})">'
            o += f'<rect x="-420" y="-120" width="840" height="230" rx="16" fill="none" stroke="{RED}" stroke-width="22"/>'
            o += text(0, 10, 'NO', 110, RED, 'none', 0) + text(0, 100, 'EVIDENCE', 96, RED, 'none', 0) + '</g>'
            if t < 0.6:
                sy = lerp(760, -400, ease((t - 0.33) / 0.27, 'out'))
                o += pen.blob(capsule((560, sy - 500), (560, sy - 160), 50, 50), UMBER, 8) + rect(pen, 330, sy - 160, 460, 120, SOOT, 8)
        return o
    return bg, draw, cam_push(1.0, 1.04, 540, 860, D, [(0.33, 22)])

@shot
def s16(D):
    G = 1600
    def bg(pen): return bg_church(pen, 1440)
    def draw(t, pen):
        P = keyed(t, [(0, dict(x=520, sc=1.35, dir=1, lean=0, head=0, sa1=10, ea1=20, sa2=-6, ea2=20, hand1='open', hand2='open', brow='flat', mouth='flat', look=(0.3, 0))),
                      (0.4, dict(sa1=70, ea1=-80, sa2=60, ea2=-80, head=-12, brow='worried', mouth='frown', look=(0.8, 0.4), lean=-4, _e='back')),
                      (D, dict(head=-16, sa1=74, sa2=64))])
        P['y'] = hipy('canon', G, 1.35)
        o = shadow(P['x'], G + 6, 140) + figure('canon', P, pen)
        q = ease(min(1, max(0, t - 0.4) / 0.4), 'back')
        o += f'<g transform="translate(860,700) scale({f(q)}) rotate(10)">' + text(0, 0, '?', 300, PAPER, INK, 26) + '</g>'
        return o
    return bg, draw, cam_push(1.0, 1.06, 540, 1050, D)

@shot
def s17(D):
    G = 1580
    def bg(pen):
        b = bg_field(pen, False, 1300).replace(f'fill="{SKIN}"', f'fill="{SKIN}"', 1)
        b += rect(pen, 150, 520, 40, 900, UMBER, 6) + rect(pen, 890, 520, 40, 900, UMBER, 6)
        b += poly(pen, [(80, 520), (1000, 500), (1010, 820), (70, 840)], UMBER, 10)
        b += text(540, 700, 'ARDWICK', 150, PAPER, INK, 14, -1.5) + text(540, 800, '1887', 90, PAPER, INK, 10, -1.5)
        for k in range(20):
            x = (k * 151) % 1180 - 40; y = 1420 + (k * 83) % 400
            b += poly(pen, [(x, y), (x + 70, y - 8), (x + 90, y + 14), (x + 10, y + 22)], UMBER, 0, ink=False, smooth=True)
        return b
    def draw(t, pen):
        o = ''
        xs = [(-120, 'long', 1.0, 0.0), (-340, 'brick', 1.05, 0.3), (-500, 'kid', 1.2, 0.6)]
        bx = -40 + t * 720
        o += shadow(bx, G + 4, 34) + ball(pen, bx, G - 30 - abs(math.sin(t * 7)) * 90, 34, t * 700)
        for (x0, w, sc, ph) in xs:
            P = run_pose(t * 2.4 + ph, dict(x=x0 + t * 700, sc=sc, dir=1, lean=16, brow='up', mouth='grin' if w != 'brick' else 'shout', look=(1, 0.3), y=hipy(w, G, sc)))
            o += shadow(P['x'], G + 4, 100 * sc) + figure(w, P, pen)
        return o
    return bg, draw, cam_push(1.0, 1.05, 540, 1000, D)

@shot
def s18(D):
    G = 1600
    def bg(pen): return f'<rect x="-300" y="-300" width="1680" height="2520" fill="{PAPER}"/>' + burst(540, 650, PAPER, SKY, 20, 100, 1800, 0) + rect(pen, -300, G - 20, 1680, 1000, ASH, 8)
    def draw(t, pen):
        drop = ease(min(1, t / 0.5), 'back')
        o = wave_banner(pen, 540, 330 + 220 * drop, 1000, 400 * max(0.05, drop), '', t, 150, SKY, 1.0, 2)
        if drop > 0.6:
            o += text(540, 520, 'MANCHESTER', 112, PAPER, INK, 13, 1) + text(540, 676, 'CITY · 1894', 106, PAPER, INK, 13, 1)
        cast = [('long', 200, 0.95, 0.0), ('canon', 420, 0.95, 0.2), ('brick', 640, 1.0, 0.4), ('kid', 860, 1.2, 0.6)]
        for (w, x, sc, ph) in cast:
            j = abs(math.sin((t + ph) * 7)) if t > 0.4 else 0
            up = t > 0.35
            P = dict(view='front', x=x, sc=sc, sa1=150 if up else 20, ea1=-20 if up else 0, sa2=140 if up else 20, ea2=-20 if up else 0,
                     hand1='fist', hand2='open', hip1=6, kn1=0, hip2=6, kn2=0, brow='up', mouth='grin' if up else 'o', look=(0, 0.6))
            if w == 'canon': P.update(sa1=100 if up else 20, ea1=40 if up else 0, sa2=10, ea2=10, mouth='smile' if up else 'o')
            P['y'] = hipy(w, G + 60, sc) - j * 40 * sc
            o += shadow(x, G + 64, 100 * sc) + figure(w, P, pen)
        return o
    return bg, draw, cam_push(1.0, 1.05, 540, 1000, D)

@shot
def s19(D):
    G = 1560
    def bg(pen): return bg_street(pen, G - 60)
    def draw(t, pen):
        P = keyed(t, [(0, dict(x=420, sc=1.0, dir=1, lean=4, head=6, sa1=-40, ea1=40, sa2=60, ea2=40, hip1=-40, kn1=-60, hip2=-4, kn2=-8, brow='angry', mouth='grit', look=(1, -0.5))),
                      (0.4, dict(lean=-14, hip1=78, kn1=-8, sa1=-60, sa2=80, mouth='grin', brow='up', look=(0.4, 0), foot1=20, _e='snap')), (D, dict(hip1=50, kn1=-30, lean=-4))])
        P['y'] = hipy('long', G, 1.0)
        o = shadow(P['x'], G + 6, 120) + figure('long', P, pen)
        if t < 0.4: bx, by, r = 560, G - 30, 34
        else:
            u = (t - 0.4) / (D - 0.4); bx, by, r = lerp(560, 600, u), lerp(G - 30, 900, ease(u, 'out')), 34 + 620 * u ** 1.8
            o += speedlines(pen, bx, by + r * 0.7, -math.pi / 2, 6, 160 + r * 0.6, r * 1.6) if u < 0.8 else ''
        if 0.4 <= t < 0.6: o += impact(pen, 560, G - 40, 90)
        o += ball(pen, bx, by, r, t * 300)
        return o
    return bg, draw, cam_push(1.0, 1.04, 560, 1100, D, [(0.4, 10)])

@shot
def s20(D):
    G = 1560
    def bg(pen): return bg_street(pen, G - 40)
    def draw(t, pen):
        o = ''
        cast = [('long', 190, 0.95), ('brick', 440, 1.0), ('kid', 670, 1.25), ('canon', 890, 0.95)]
        for i, (w, x, sc) in enumerate(cast):
            bl = int(t * 12 + i * 5) % 26 == 0
            P = dict(view='front', x=x, sc=sc, sa1=12, ea1=-8, sa2=12, ea2=-8, hip1=5, kn1=0, hip2=5, kn2=0, hand1='open', hand2='open', brow='up', mouth='smile', look=(0, 0), blink=bl)
            if w == 'long': P.update(sa1=40, ea1=-110, hand1='fist', mouth='grin')
            if w == 'brick': P.update(sa1=30, ea1=-125, sa2=30, ea2=-125, hand1='fist', hand2='fist', brow='flat', mouth='flat')
            if w == 'kid': P.update(sa1=20, ea1=-100, hand1='fist', mouth='grin')
            if w == 'canon':
                P = keyed(t, [(0, dict(P)), (0.5, dict(P, sa1=70, ea1=-40, hand1='point', brow='up', mouth='o', _e='back')), (D, dict(sa1=72))])
                P['view'] = 'front'
            P['y'] = hipy(w, G, sc) - (math.sin(t * 3 + i) + 1) * 3
            o += shadow(x, G + 4, 90 * sc) + figure(w, P, pen)
            if w == 'kid':
                (wx, wy), _ = wrist('kid', P, 1)
                o += ball(pen, wx + 10, wy - 30, 46, 0)
        return o
    return bg, draw, cam_push(1.0, 1.08, 540, 1050, D)

# ================================================================== emit compositions
SEED = [0]

def compose(sid, t0, dur):
    bgf, draw, cam = SH[sid](dur)
    n = int(round(dur * FPS_D))
    defs = ''.join(f'<g id="{sid}-bg{v}">{bgf(Pen(1000 + v * 7 + int(t0 * 10)))}</g>' for v in range(3))
    cels, js = [], []
    for k in range(n):
        t = k / FPS_D
        SEED[0] += 1
        pen = Pen(SEED[0] * 3 + 11)
        sc, cx, cy, ox, oy = cam(t)
        tf = f'translate({f(cx * (1 - sc) + ox)},{f(cy * (1 - sc) + oy)}) scale({sc:.4f})'
        cels.append(f'<g id="{sid}-c{k}" visibility="hidden"><g transform="{tf}"><use href="#{sid}-bg{k % 3}"/>{draw(t, pen)}</g></g>')
        js.append(f'tl.set("#{sid}-c{k}",{{visibility:"visible"}},{t:.4f});')
        if k < n - 1: js.append(f'tl.set("#{sid}-c{k}",{{visibility:"hidden"}},{(k + 1) / FPS_D:.4f});')
    html = f'''<template>
  <style>
    #{sid}{{position:absolute;inset:0;overflow:hidden;background:{PAPER}}}
    #{sid} svg{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
  </style>
  <div id="{sid}" data-composition-id="{sid}" data-width="1080" data-height="1920">
    <svg viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"><defs>{defs}</defs>
{chr(10).join(cels)}
    </svg>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join('    ' + j for j in js)}
    window.__timelines["{sid}"] = tl;
  </script>
</template>
'''
    open(f'compositions/{sid}.html', 'w').write(html)
    return len(html)

# ------------------------------------------------------------------ captions: claim word by word, the rest 2-4 words, timed by word share
def chunks_for(i, words_per):
    d = S[i]; ws = d['show'].split(); n = len(ws); out = []; k = 0
    for size in words_per:
        part = ws[k:k + size]; a = d['start'] + d['dur'] * (k / n); out.append((' '.join(part), a)); k += size
    return out

def caption_plan():
    q = lambda x: round(x * 12) / 12
    C = [('1880.', 0.0, 'year')]
    claim = [('A', 15 / 12), ('CHURCH', 16 / 12), ('STARTED', 18 / 12), ('MAN CITY?', 19 / 12)]
    splits = {2: [3, 2, 3], 3: [3, 1, 4], 4: [3, 3, 2, 3], 5: [3, 3, 2, 3], 6: [3, 3, 2], 7: [3, 2, 4], 8: [3, 4], 9: [2], 10: [3], 11: [3, 4]}
    for i in range(2, 12):
        for (s, a) in chunks_for(i, splits[i]): C.append((s.upper(), q(a), S[i]['beat']))
    return claim, C

files_sizes = {}

if __name__ == "__main__":
    import sys
    only = set(sys.argv[1:])
    for (sid, t0, dur, *_r) in SHOTS:
        if only and sid not in only:
            SEED[0] += int(round(dur * 12)); continue
        files_sizes[sid] = compose(sid, t0, dur)
        print(sid, files_sizes[sid] // 1024, 'KB', flush=True)
    claim, C = caption_plan()
    caps, cj = [], []
    # claim: one box, words land one by one, then held until the next caption
    nxt = [a for (_, a, _) in C if a > 2][0]
    caps.append(f'<div id="claim" class="clip cap" data-start="{claim[0][1]:.4f}" data-duration="{nxt - claim[0][1]:.4f}" data-track-index="0"><span>' + ' '.join(f'<b id="w{j}">{w}</b>' for j, (w, a) in enumerate(claim)) + '</span></div>')
    for j, (w, a) in enumerate(claim):
        cj.append(f'tl.fromTo("#w{j}",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:0.0833,ease:"none",immediateRender:false}},{a - claim[0][1] + claim[0][1]:.4f});')
    body = [(s, a) for (s, a, _) in C if a < claim[0][1] or a > 2]
    ends = [b for (_, b) in body[1:]] + [TOTAL]
    for j, ((s, a), e) in enumerate(zip(body, ends)):
        if j == 0: e = claim[0][1]
        caps.append(f'<div id="cap{j}" class="clip cap" data-start="{a:.4f}" data-duration="{e - a:.4f}" data-track-index="0"><span>{s}</span></div>')
        cj.append(f'tl.fromTo("#cap{j} span",{{scale:1.18}},{{scale:1,duration:0.1667,ease:"power2.out",immediateRender:false}},{a:.4f});')
    capsh = f'''<template>
  <style>
    #caps{{position:absolute;inset:0;pointer-events:none}}
    #caps .cap{{position:absolute;left:110px;top:1290px;width:800px;text-align:center}} #caps #claim{{top:1205px}}
    #caps .cap span{{display:inline-block;font-family:'Archivo Black';font-size:82px;line-height:1.04;color:{CAPY};-webkit-text-stroke:14px {INK};paint-order:stroke fill;letter-spacing:1px;max-width:780px}}
    #caps .cap b{{display:inline-block;font-weight:400}}
    #caps #label{{position:absolute;left:110px;top:320px;width:800px;text-align:center}}
    #caps #label span{{display:inline-block;font-family:'Archivo Black';font-size:30px;color:{PAPER};background:{INK};padding:8px 18px 6px;letter-spacing:1px}}
  </style>
  <div id="caps" data-composition-id="caps" data-width="1080" data-height="1920">
    {chr(10).join('    ' + c for c in caps)}
    <div id="label" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="1"><span>Illustration · not real footage</span></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join('    ' + j for j in cj)}
    window.__timelines["caps"] = tl;
  </script>
</template>
'''
    open('compositions/caps.html', 'w').write(capsh)
    paper = open('../cartoon-test/compositions/paper.html').read().replace('k <= 120', f'k <= {int(TOTAL * 12)}')
    open('compositions/paper.html', 'w').write(paper)
    hosts = ''.join(f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{t0:.6f}" data-duration="{d:.6f}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:1"></div>\n' for (sid, t0, d, *_r) in SHOTS)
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
      <audio id="sfx" class="clip" src="assets/audio/sfx.wav" data-start="0" data-duration="{TOTAL}" data-track-index="11" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
''')
    json.dump([dict(id=a, start=b, dur=c, framing=d, what=e, line=g) for (a, b, c, d, e, g) in SHOTS], open('shots.json', 'w'), indent=1)
    print('built', sum(d for (_, _, d, *_r) in SHOTS))
