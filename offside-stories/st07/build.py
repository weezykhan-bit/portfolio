"""ST-07 (locked cartoon house style, from cartoon-test-2): Merseyside derby 249 and the red-card record.
Draws every shot frame by frame (12 drawings a second, shown on twos at 24 fps) with the jointed rigs in figures.py.
Writes index.html, compositions/s01..s21.html, caps.html, paper.html, shots.json.
Players, referee and coaches are generic FACELESS figures (runbook 3e); fans are invented. Facts: FACTS.md. Times: vo/script.json."""
import json, math
from figures import *

CAPY = '#F4C543'
S = json.load(open('vo/script.json'))
S[6]['show'] = "But the real record? Red cards."  # caption reword (coordinator review); VO unchanged
FPS_D = 12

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

# ------------------------------------------------------------------ ST-07 shot table: times follow the VO beats (vo/script.json)
B = {d['beat']: d for d in S}
END_SPEECH = S[-1]['start'] + S[-1]['dur']
TOTAL = round(END_SPEECH + 0.3, 3)
SHOTS = [
    ('s01', 0.00, 2.30, 'ECU', 'red card flies at the lens over the 249 scoreboard', 'hook+claim'),
    ('s02', 2.30, 2.46, 'CU', 'faceless referee holds the red card up, low angle', 'claim'),
    ('s03', 4.76, 1.54, 'wide', 'both ends of the stand wave blue and red scarves', 'match 1'),
    ('s04', 6.30, 1.50, 'medium', 'blue and red players square up at kick-off (from behind)', 'match 2'),
    ('s05', 7.80, 1.50, 'medium', 'red player strikes the ball', 'goal 1'),
    ('s06', 9.30, 1.51, 'CU', 'net bulges, clock 5, red arms go up', 'goal 2'),
    ('s07', 10.81, 1.69, 'medium', 'red defender stretches, ball deflects into his own net', 'og'),
    ('s08', 12.50, 1.80, 'wide', 'blue fans jump and cheer the equaliser', 'level 1'),
    ('s09', 14.30, 1.82, 'CU', 'scoreboard flips to 1-1', 'level 2'),
    ('s10', 16.12, 2.18, 'medium', 'referee reaches for his pocket and pulls a red card', 'record'),
    ('s11', 18.30, 2.00, 'CU', 'red cards rain onto a pile, counter climbs', 'count 1'),
    ('s12', 20.30, 1.73, 'CU', '25 lands on the pile', 'count 2'),
    ('s13', 22.03, 2.57, 'medium-CU', 'the biggest pile on a plinth, MOST IN THE PL plaque', 'most'),
    ('s14', 24.60, 1.40, 'wide', 'old ground at night, GOODISON PARK · FEB 2025 sign', 'goodison'),
    ('s15', 26.00, 1.27, 'CU', 'referee blows the final whistle', 'four 1'),
    ('s16', 27.27, 1.33, 'medium', 'players push and shove after the whistle', 'four 2'),
    ('s17', 28.60, 1.27, 'CU', 'red card shown four times: 1 2 3 4', 'four 3'),
    ('s18', 29.87, 2.52, 'medium', 'two players and two coaches walk off, a card above each', 'who'),
    ('s19', 32.39, 2.60, 'medium', 'blue fan and red fan nose to nose, shouting', 'q'),
    ('s20', 34.99, 1.81, 'CU', 'the two fans turn to us: one word?', 'q / next'),
]
SHOTS.append(('s21', 36.80, round(TOTAL - 36.80, 3), 'CU', 'TOMORROW card: hotel sign, suitcase', 'next'))

# ------------------------------------------------------------------ ST-07 props and backgrounds
def redcard(pen, x, y, sc=1.0, rot=0.0, flip=1.0, col=None):
    """A referee's red card: rounded rectangle, brush ink, paper glint. flip in -1..1 squeezes it (spin)."""
    w, h = 150 * sc * max(0.06, abs(flip)), 210 * sc
    a = math.radians(rot)
    def R(px, py): return (x + px * math.cos(a) - py * math.sin(a), y + px * math.sin(a) + py * math.cos(a))
    o = pen.blob([R(-w, -h), R(w, -h), R(w, h), R(-w, h)], col or RED, max(4, 9 * sc), smooth=False)
    if abs(flip) > 0.3:
        o += pen.blob([R(-w * 0.7, -h * 0.85), R(-w * 0.35, -h * 0.85), R(-w * 0.6, -h * 0.2), R(-w * 0.8, -h * 0.25)], PAPER, 0, ink=False, op=0.55)
    return o

def mball(pen, x, y, r, rot=0.0):
    """A plain modern ball: paper with soot patches (no brand)."""
    o = pen.blob([(x + r * math.cos(k * math.pi / 8), y + r * math.sin(k * math.pi / 8)) for k in range(16)], PAPER, max(4, r * 0.09))
    for k in range(5):
        a = math.radians(rot + k * 72)
        cx, cy = x + math.cos(a) * r * 0.62, y + math.sin(a) * r * 0.62
        o += pen.blob([(cx + r * 0.2 * math.cos(j * 1.2566 + a), cy + r * 0.2 * math.sin(j * 1.2566 + a)) for j in range(5)], SOOT, 0, ink=False)
    o += pen.blob([(x + r * 0.22 * math.cos(j * 1.2566 + math.radians(rot)), y + r * 0.22 * math.sin(j * 1.2566 + math.radians(rot))) for j in range(5)], SOOT, 0, ink=False)
    return o

def scoreboard(pen, cx, cy, sc=1.0, big='249', l='0', r='0', top='DERBY'):
    """Old stadium scoreboard: soot frame on legs, '249' in paper, score row underneath. Text never covered by props."""
    W, H = 470 * sc, 290 * sc
    o = rect(pen, cx - W * 0.7, cy + H, W * 0.1, H * 0.9, UMBER, 6) + rect(pen, cx + W * 0.6, cy + H, W * 0.1, H * 0.9, UMBER, 6)
    o += rect(pen, cx - W, cy - H, 2 * W, 2 * H, INK, 10) + rect(pen, cx - W * 0.92, cy - H * 0.9, 1.84 * W, 1.8 * H, SOOT, 0, ink=False)
    o += text(cx, cy - H * 0.55, top, 64 * sc, ASH, INK, 0, ls=8)
    o += text(cx, cy + H * 0.25, big, 250 * sc, PAPER, INK, 0, ls=6)
    o += rect(pen, cx - W * 0.92, cy + H * 0.42, 0.9 * W, H * 0.45, BLUE, 5) + rect(pen, cx + W * 0.02, cy + H * 0.42, 0.9 * W, H * 0.45, RED, 5)
    o += text(cx - W * 0.6, cy + H * 0.8, 'EVE', 70 * sc, PAPER, INK, 0) + text(cx - W * 0.2, cy + H * 0.8, l, 80 * sc, CAPY, INK, 0)
    o += text(cx + W * 0.3, cy + H * 0.8, 'LIV', 70 * sc, PAPER, INK, 0) + text(cx + W * 0.72, cy + H * 0.8, r, 80 * sc, CAPY, INK, 0)
    return o

def pitch(pen, top=1250):
    """Grass in the locked palette: ash with mown stripes, paper lines."""
    b = rect(pen, -300, top, 1680, 1400, ASH, 8)
    for k in range(7):
        y0 = top + (k * k * 14 + k * 70)
        if k % 2 == 0: b += f'<rect x="-300" y="{f(y0)}" width="1680" height="{f(40 + k * 26)}" fill="{shade(ASH, 0.9)}"/>'
    return b

def stand(pen, top=420, bottom=1250, split=540, rows=7, seed=0, ccl=BLUE, ccr=RED):
    """A stand of supporters: roof, tiers, heads in two colours (blue end / red end)."""
    b = poly(pen, [(-300, top - 120), (1380, top - 160), (1380, top - 60), (-300, top - 20)], UMBER, 8)
    b += rect(pen, -300, top - 40, 1680, bottom - top + 40, SOOT, 8)
    for r in range(rows):
        y = top + 20 + r * (bottom - top - 40) / rows
        b += pen.stroke([(-300, y + 52), (1380, y + 50)], 4, 2, False, col=INK)
        for k in range(-1, 16):
            x = k * 76 + (r % 2) * 38 + ((k * 31 + r * 17 + seed) % 13) - 6
            col = ccl if x < split else ccr
            b += pen.dot(x, y + 20, 20 + (r % 3), shade(SKIN, 0.85 if (k + r) % 3 else 1.0)) + pen.blob([(x - 26, y + 52), (x + 26, y + 52), (x + 20, y + 34), (x - 20, y + 34)], col, 3, smooth=False)
    return b

def pitchlow(pen, top=1000):
    """Pitch-level view: paper sky, two floodlight pylons, a plain (unbranded) advertising-board strip, grass from `top`."""
    b = f'<rect x="-300" y="-300" width="1680" height="2520" fill="{shade(PAPER, 0.94)}"/>'
    for x in (120, 960):
        b += poly(pen, [(x - 16, top - 80), (x + 16, top - 80), (x + 8, 60), (x - 8, 60)], ASH, 5)
        b += rect(pen, x - 90, -20, 180, 100, PAPER, 6)
        for k in range(3): b += pen.dot(x - 55 + k * 55, 30, 16, CAPY)
    b += rect(pen, -300, top - 90, 1680, 90, SOOT, 7)
    for k in range(-1, 9): b += rect(pen, k * 150 + 20, top - 70, 110, 50, BLUE if k % 2 else RED, 4)
    return b + pitch(pen, top)

def tunnel(pen):
    """Players' tunnel: nested soot arches receding to a pale opening."""
    b = f'<rect x="-300" y="-300" width="1680" height="2520" fill="{INK}"/>'
    for k in range(6):
        s = 1 - k * 0.15; w, h = 980 * s, 1500 * s; cx, base = 540, 1560 - k * 70
        pts = [(cx - w / 2, base)] + [(cx - w / 2 * math.cos(a * math.pi / 10), base - h + w / 2 - w / 2 * math.sin(a * math.pi / 10)) for a in range(11)] + [(cx + w / 2, base)]
        b += poly(pen, pts, shade(SOOT, 1.0 + k * 0.09) if k < 5 else PAPER, 6, smooth=True)
    return b + rect(pen, -300, 1500, 1680, 1000, shade(SOOT, 0.8), 7)

def dugout(pen):
    """Touchline dugout: ash wall, curved shelter roof, a row of empty seats, grass strip."""
    b = f'<rect x="-300" y="-300" width="1680" height="2520" fill="{ASH}"/>'
    b += poly(pen, [(-300, 520), (200, 440), (880, 440), (1380, 520), (1380, 600), (-300, 600)], SOOT, 8)
    b += rect(pen, -300, 600, 1680, 700, shade(ASH, 0.8), 7)
    for k in range(-1, 9):
        x = k * 140 + 20
        b += rect(pen, x, 1000, 110, 110, BLUE if k < 4 else RED, 5) + rect(pen, x, 1110, 110, 40, SOOT, 4)
    return b + pitch(pen, 1300)

def net(pen, x0, y0, w, h, bulge=0.0, bx=None):
    """Goal frame + net; bulge pushes the net back around bx."""
    o = ''
    for k in range(9):
        x = x0 + w * k / 8; d = bulge * math.exp(-((x - (bx or x0 + w / 2)) / 160) ** 2)
        o += pen.stroke([(x, y0), (x + d * 0.3, y0 + h * 0.5 - d * 0.4), (x, y0 + h)], 3, 2, col=ASH)
    for k in range(7):
        y = y0 + h * k / 6
        pts = [(x0 + w * j / 10, y - bulge * 0.35 * math.exp(-(((x0 + w * j / 10) - (bx or x0 + w / 2)) / 160) ** 2)) for j in range(11)]
        o += pen.stroke(pts, 3, 2, col=ASH)
    o += rect(pen, x0 - 22, y0 - 22, w + 44, 26, PAPER, 6) + rect(pen, x0 - 22, y0, 26, h, PAPER, 6) + rect(pen, x0 + w - 4, y0, 26, h, PAPER, 6)
    return o

def fans(t, pen, who, xs, ground, sc, action='cheer', ph0=0.0, d=1):
    """Supporters doing the action the line names: 'cheer' = arms up and jumping, 'wave' = scarf over head, 'shout'."""
    o = ''
    for i, x in enumerate(xs):
        ph = ph0 + i * 0.37
        j = abs(math.sin((t + ph) * 8)) if action == 'cheer' else 0
        if action in ('cheer', 'wave'):
            sw = math.sin((t + ph) * 9) * 18
            P = dict(view='front', sa1=150 + sw, ea1=-20, sa2=150 - sw, ea2=-20, hand1='fist', hand2='open', hip1=6, kn1=0, hip2=6, kn2=0,
                     brow='up', mouth='grin' if (i % 2) else 'shout', look=(0, 0.6))
        else:
            P = dict(lean=10, sa1=60, ea1=60, sa2=20, ea2=90, brow='angry', mouth='shout', look=(1, 0), dir=d)
        P.update(x=x + math.sin((t + ph) * 5) * 6, sc=sc)
        P['y'] = hipy(who, ground, sc) - j * 46 * sc
        o += shadow(x, ground + 4, 90 * sc) + figure(who, P, pen)
        if action == 'wave':
            (wx, wy), _ = wrist(who, P, 1); (vx, vy), _ = wrist(who, P, 2)
            col = CAST[who].get('scarf') or BLUE
            o += pen.stroke([(wx, wy - 10), ((wx + vx) / 2, min(wy, vy) - 50 - math.sin((t + ph) * 12) * 20), (vx, vy - 10)], 26 * sc / 0.5, 20 * sc / 0.5, col=col)
    return o

def coach(pen, x, ground, sc, back=True, ph=0.0):
    """Generic faceless touchline figure in a long coat (a coach). Reuses the churchman's coat-skirt body, faceless."""
    P = dict(view='back' if back else 'side', x=x, sc=sc, sa1=8, ea1=10, sa2=8, ea2=10, hip1=6 + 14 * math.sin(ph), kn1=-6, hip2=6 - 14 * math.sin(ph), kn2=-6, dir=1)
    P['y'] = hipy('coach', ground, sc)
    return shadow(x, ground + 4, 100 * sc) + figure('coach', P, pen)

CAST['coach'] = dict(CAST['canon'], name='Coach (generic, faceless)', coat=SOOT, shirt=PAPER, legs=INK, hair=SOOT, hat='hair', collar=False, specs=False,
                     whiskers=False, stoop=0, faceless=True)

def plain_card(pen, x, y, w, h, fill=PAPER, rot=0):
    a = math.radians(rot)
    def R(px, py): return (x + px * math.cos(a) - py * math.sin(a), y + px * math.sin(a) + py * math.cos(a))
    return pen.blob([R(-w / 2, -h / 2), R(w / 2, -h / 2), R(w / 2, h / 2), R(-w / 2, h / 2)], fill, 10, smooth=False)

# ================================================================== shots
@shot
def s01(D):
    def bg(pen): return f'<rect x="-300" y="-300" width="1680" height="2520" fill="{ASH}"/>'
    def draw(t, pen):
        o = burst(540, 760, ASH, PAPER, 18, 90, 1900, t * 30)
        o += scoreboard(pen, 540, 720 + math.sin(t * 3) * 6, 1.0, '249', '1', '1')
        # card already flicked on frame 0: spins up from bottom left, then rushes the lens (lands right of the claim box)
        u = t / D
        cx = lerp(300, 600, ease(min(1, u * 1.4), 'out')); cy = lerp(1820, 1700, ease(min(1, u * 1.2), 'out'))
        sc = 0.85 + 0.35 * u + 1.0 * max(0, u - 0.6) ** 1.5
        if u < 0.6: o += speedlines(pen, cx - 160, cy + 120, math.atan2(-0.5, 0.9), 6, 320, 220)
        o += redcard(pen, cx, cy, sc, -18 + 40 * u, math.cos(t * 14))
        return o
    return bg, draw, cam_push(1.02, 1.08, 540, 800, D, [(0, 14)])

@shot
def s02(D):
    def bg(pen): return bg_plain(pen, RED, shade(RED, 0.82), 540, 520, 0, 18) + stand(pen, 1360, 1960, 540, 4, 3)
    def draw(t, pen):
        o = burst(540, 520, RED, shade(RED, 0.82), 18, 100, 1800, -t * 18)
        o += stand(pen, 1360, 1960, 540, 4, 3)
        P = keyed(t, [(0, dict(x=470, y=1520, sc=2.0, dir=1, lean=-4, head=-8, sa1=40, ea1=60, sa2=-10, ea2=30, hand1='hold', hip1=6, kn1=-4, hip2=-6, kn2=-4)),
                      (0.35, dict(sa1=172, ea1=-6, lean=-8, head=-14, _e='back')), (D, dict(sa1=176, head=-16))])
        o += figure('ref', P, pen)
        (wx, wy), _ = wrist('ref', P, 1)
        o += redcard(pen, wx + 10, wy - 150, 0.9, 6 + math.sin(t * 9) * 2)
        if t > 0.35: o += impact(pen, wx + 10, wy - 150, 40) if t < 0.5 else ''
        return o
    return bg, draw, cam_push(1.0, 1.06, 540, 800, D, [(0.35, 10)])

@shot
def s03(D):
    def bg(pen): return f'<rect x="-300" y="-300" width="1680" height="2520" fill="{PAPER}"/>' + stand(pen, 300, 1180, 540, 8, 5) + pitch(pen, 1180)
    def draw(t, pen):
        o = fans(t, pen, 'fanb', [60, 250, 440], 1920, 0.5, 'wave') + fans(t, pen, 'fanr', [660, 850, 1040], 1920, 0.5, 'wave', 0.2)
        o += plain_card(pen, 540, 200, 560, 150, PAPER, -2) + text(540, 230, '29 NOV 2026', 84, INK, PAPER, 0, -2)
        return o
    return bg, draw, cam_push(1.04, 1.0, 540, 1000, D)

@shot
def s04(D):
    G = 1700
    def bg(pen): return f'<rect x="-300" y="-300" width="1680" height="2520" fill="{PAPER}"/>' + stand(pen, 200, 900, 540, 5, 7) + pitch(pen, 900)
    def draw(t, pen):
        o = pen.stroke([(-300, 1320), (1380, 1300)], 8, 8, False, col=PAPER) + mball(pen, 540, G - 30, 34, 0)
        for (w, x, sc, ph) in [('blue', 250, 1.0, 0.0), ('red', 830, 1.05, 0.5)]:
            P = dict(view='back', x=x, sc=sc, sa1=16 + math.sin(t * 6 + ph) * 6, ea1=-12, sa2=16, ea2=-12, hip1=8, kn1=-4, hip2=8, kn2=-4, hand1='fist', hand2='fist')
            P['y'] = hipy(w, G, sc) - abs(math.sin(t * 5 + ph)) * 8
            o += shadow(x, G + 4, 110 * sc) + figure(w, P, pen)
        return o
    return bg, draw, cam_push(1.0, 1.06, 540, 1100, D)

@shot
def s05(D):
    G = 1640
    def bg(pen): return pitchlow(pen, 1060)
    def draw(t, pen):
        P = keyed(t, [(0, dict(x=360, sc=1.35, dir=1, lean=4, head=6, sa1=-40, ea1=40, sa2=60, ea2=40, hip1=-40, kn1=-60, hip2=-4, kn2=-8)),
                      (0.45, dict(lean=-14, hip1=80, kn1=-8, sa1=-60, sa2=80, foot1=20, _e='snap')), (D, dict(hip1=50, kn1=-30, lean=-4))])
        P['y'] = hipy('red', G, 1.35)
        o = shadow(P['x'], G + 6, 150)
        if t < 0.45: bx, by = 590, G - 40
        else:
            k = (t - 0.45) / (D - 0.45); bx, by = lerp(590, 1250, k), G - 40 - math.sin(k * math.pi * 0.7) * 520
            o += speedlines(pen, bx, by, math.atan2(-520, 660), 5, 240, 80)
        o += figure('red', P, pen) + mball(pen, bx, by, 40, t * 600)
        if 0.45 <= t < 0.65: o += impact(pen, 600, G - 60, 100)
        return o
    return bg, draw, cam_push(1.02, 1.08, 560, 1200, D, [(0.45, 12)])

@shot
def s06(D):
    def bg(pen): return f'<rect x="-300" y="-300" width="1680" height="2520" fill="{PAPER}"/>' + stand(pen, 120, 760, 1400, 4, 11, RED, RED)
    def draw(t, pen):
        hit = min(1, t / 0.25)
        bul = 140 * ease(hit, 'snap') * (1 - max(0, t - 0.6) / 1.5)
        o = net(pen, 120, 520, 840, 700, bul, 560)
        if t < 0.25: o += mball(pen, lerp(980, 560, t / 0.25), lerp(1500, 900, t / 0.25), lerp(80, 46, t / 0.25), t * 900)
        else: o += mball(pen, 560 + bul * 0.1, 900 - bul * 0.2, 46, 0)
        # red fans' arms shoot up along the bottom (the action: Liverpool score)
        o += fans(max(0, t - 0.2), pen, 'fanr', [120, 360, 600, 840, 1060], 2050, 0.62, 'cheer') if t > 0.2 else fans(0, pen, 'fanr', [120, 360, 600, 840, 1060], 2050, 0.62, 'shout')
        o += plain_card(pen, 830, 500, 300, 160, INK, 3) + text(830, 550, "5'", 140, CAPY, INK, 0, 3)
        return o
    return bg, draw, cam_push(1.0, 1.06, 540, 900, D, [(0.25, 14)])

@shot
def s07(D):
    G = 1640
    def bg(pen): return pitchlow(pen, 820)
    def draw(t, pen):
        o = net(pen, 700, 900, 560, 560, 120 * ease(max(0, min(1, (t - 0.75) / 0.2)), 'snap'), 960)
        P = keyed(t, [(0, dict(x=470, sc=1.25, dir=1, lean=10, head=0, sa1=-30, ea1=40, sa2=40, ea2=40, hip1=10, kn1=-30, hip2=-20, kn2=-20)),
                      (0.45, dict(lean=-20, hip1=88, kn1=-4, sa1=-70, sa2=120, ea2=10, hand2='open', foot1=30, _e='snap')),
                      (D, dict(lean=-34, head=-20, hip1=70, kn1=-10, sa1=-90, sa2=150, dy=40))])
        P['y'] = hipy('red', G, 1.25) + P.pop('dy', 0)
        o += shadow(P['x'], G + 6, 140) + figure('red', P, pen)
        if t < 0.5: bx, by = lerp(-80, 700, t / 0.5), lerp(1200, 1520, t / 0.5)
        else:
            k = min(1, (t - 0.5) / 0.3); bx, by = lerp(700, 980, k), lerp(1520, 1200, k)
        if t >= 0.5: o += speedlines(pen, bx, by, math.atan2(-320, 280), 4, 180, 60)
        o += mball(pen, bx, by, 38, t * 800)
        if 0.48 <= t < 0.64: o += impact(pen, 720, 1500, 80)
        return o
    return bg, draw, cam_push(1.0, 1.05, 600, 1200, D, [(0.5, 10), (0.78, 8)])

@shot
def s08(D):
    def bg(pen): return f'<rect x="-300" y="-300" width="1680" height="2520" fill="{PAPER}"/>' + burst(540, 500, PAPER, BLUE, 20, 100, 1800, 0)
    def draw(t, pen):
        o = burst(540, 500, PAPER, BLUE, 20, 100, 1800, t * 14)
        o += fans(t, pen, 'fanb', [130, 400, 680, 950], 1240, 0.62, 'cheer') + fans(t, pen, 'kidb', [270, 545, 820], 1890, 0.85, 'cheer', 0.3)
        return o
    return bg, draw, cam_push(1.05, 1.0, 540, 1000, D)

@shot
def s09(D):
    def bg(pen): return bg_plain(pen, ASH, PAPER, 540, 760, 0, 18)
    def draw(t, pen):
        o = burst(540, 760, ASH, PAPER, 18, 100, 1800, -t * 12)
        flip = t < 0.4
        o += scoreboard(pen, 540, 760, 1.25, '249', '0' if flip and t < 0.2 else '1', '1')
        if 0.15 <= t < 0.45: o += impact(pen, 315, 1120, 70, CAPY)
        return o
    return bg, draw, cam_push(1.0, 1.06, 540, 800, D, [(0.2, 12)])

@shot
def s10(D):
    G = 1660
    def bg(pen): return dugout(pen)
    def draw(t, pen):
        P = keyed(t, [(0, dict(x=500, sc=1.4, dir=1, lean=6, head=4, sa1=-20, ea1=-40, sa2=20, ea2=30, hand1='hold', hip1=6, kn1=-6, hip2=-6, kn2=-4)),
                      (0.6, dict(sa1=-10, ea1=-70, lean=10, head=10)),
                      (1.1, dict(sa1=170, ea1=-6, lean=-6, head=-12, _e='back')), (D, dict(sa1=174))])
        P['y'] = hipy('ref', G, 1.4)
        o = shadow(P['x'], G + 6, 140) + figure('ref', P, pen)
        if t >= 0.6:
            (wx, wy), _ = wrist('ref', P, 1)
            o += redcard(pen, wx + 6, wy - (110 if t > 1.1 else 30), 0.7, 4)
        return o
    return bg, draw, cam_push(1.0, 1.08, 540, 1000, D, [(1.1, 10)])

def card_pile(pen, n, cx=540, base=1260, t=0.0):
    o = ''
    for k in range(n):
        o += redcard(pen, cx + ((k * 53) % 140) - 70, base - k * 22, 0.62, ((k * 37) % 50) - 25 + 90 * (k % 2), 1.0)
    return o

@shot
def s11(D):
    def bg(pen): return bg_plain(pen, SOOT, INK, 540, 1000, 0, 16)
    def draw(t, pen):
        o = burst(540, 1000, SOOT, INK, 16, 100, 1800, t * 16)
        n = min(25, int(1 + 24 * ease(t / D, 'in')))
        o += card_pile(pen, n, 540, 1500)
        for k in range(3):  # cards still falling
            q = (t * 2.2 + k / 3) % 1
            o += redcard(pen, 200 + k * 330, lerp(-200, 1300, q), 0.55, q * 400 + k * 60, math.cos((t + k) * 11))
        o += plain_card(pen, 540, 560, 460, 260, PAPER, -2) + text(540, 630, str(n), 200, RED, INK, 8, -2)
        return o
    return bg, draw, cam_push(1.0, 1.05, 540, 900, D)

@shot
def s12(D):
    def bg(pen): return bg_plain(pen, RED, shade(RED, 0.8), 540, 760, 0, 18)
    def draw(t, pen):
        o = burst(540, 760, RED, shade(RED, 0.8), 18, 100, 1800, -t * 20)
        q = ease(min(1, t / 0.3), 'back')
        o += f'<g transform="translate(540,640) scale({f(q)}) rotate(-3)">' + plain_card(pen, 0, 0, 640, 400, PAPER) + text(0, 120, '25', 330, RED, INK, 14) + '</g>'
        o += card_pile(pen, 12, 540, 1820)
        return o
    return bg, draw, cam_push(1.0, 1.06, 540, 800, D, [(0.25, 14)])

@shot
def s13(D):
    def bg(pen): return bg_plain(pen, PAPER, shade(PAPER, 0.9), 540, 700, 0, 20)
    def draw(t, pen):
        o = burst(540, 700, PAPER, shade(PAPER, 0.9), 20, 100, 1800, t * 10)
        o += rect(pen, 300, 960, 480, 300, UMBER, 9) + rect(pen, 250, 930, 580, 50, SOOT, 7)
        o += card_pile(pen, 10, 540, 930)
        o += plain_card(pen, 540, 1110, 420, 200, PAPER, 0) + text(540, 1090, 'MOST IN', 62, INK, PAPER, 0) + text(540, 1170, 'THE PL', 62, INK, PAPER, 0)
        o += plain_card(pen, 540, 500, 760, 230, INK, -2) + text(540, 485, 'EVERTON', 92, BLUE, PAPER, 6, -2) + text(540, 580, 'v LIVERPOOL', 72, RED, PAPER, 5, -2)
        return o
    return bg, draw, cam_push(1.0, 1.06, 540, 800, D)

@shot
def s14(D):
    def bg(pen):
        b = f'<rect x="-300" y="-300" width="1680" height="2520" fill="{SOOT}"/>'
        for (x, y) in [(150, 180), (930, 210)]:
            b += rect(pen, x - 14, y, 28, 520, ASH, 5) + rect(pen, x - 80, y - 60, 160, 80, PAPER, 6)
        b += stand(pen, 640, 1300, 540, 6, 19) + pitch(pen, 1300)
        return b
    def draw(t, pen):
        o = ''
        for (x, y) in [(150, 120), (930, 150)]:
            o += f'<path d="{path([(x - 70, y + 40), (x + 70, y + 40), (x + 240, y + 900), (x - 240, y + 900)])}" fill="{PAPER}" opacity="{0.10 + 0.04 * math.sin(t * 20)}"/>'
        o += plain_card(pen, 540, 560, 820, 230, UMBER, 1) + text(540, 555, 'GOODISON PARK', 86, PAPER, INK, 8, 1) + text(540, 635, 'FEB 2025', 64, CAPY, INK, 6, 1)
        return o
    return bg, draw, cam_push(1.06, 1.0, 540, 900, D)

@shot
def s15(D):
    def bg(pen): return bg_plain(pen, ASH, PAPER, 700, 700, 0, 18)
    def draw(t, pen):
        o = burst(700, 700, ASH, PAPER, 18, 100, 1800, t * 20)
        P = dict(x=430, y=1700, sc=2.4, dir=1, lean=-8, head=-10, sa1=150, ea1=-150, sa2=-10, ea2=40, hand1='hold')
        o += figure('ref', P, pen)
        hx, hy = headpos('ref', P)
        o += pen.blob(capsule((hx + 110, hy + 40), (hx + 200, hy + 30), 16, 22), ASH, 5)  # whistle
        if t > 0.15:
            for k in range(4):
                a = -0.6 + k * 0.4; L0 = 80 + ((t * 12 + k) % 3) * 20
                o += pen.stroke([(hx + 240 + math.cos(a) * 30, hy + 30 + math.sin(a) * 30), (hx + 240 + math.cos(a) * (30 + L0), hy + 30 + math.sin(a) * (30 + L0))], 12, 3, False)
        return o
    return bg, draw, cam_push(1.0, 1.06, 540, 900, D, [(0.15, 8)])

@shot
def s16(D):
    G = 1640
    def bg(pen): return f'<rect x="-300" y="-300" width="1680" height="2520" fill="{SOOT}"/>' + stand(pen, 300, 960, 540, 5, 23) + pitch(pen, 960)
    def draw(t, pen):
        o = ''
        crew = [('blue', 230, 1, 0.0), ('red', 470, -1, 0.3), ('blue', 690, 1, 0.6), ('red', 900, -1, 0.9)]
        for (w, x, d, ph) in crew:
            q = (t * 2.6 + ph) % 1
            if q < 0.5: P = dict(lean=16, sa1=88, ea1=8, sa2=70, ea2=20, hand1='open', hand2='open', hip1=30, kn1=-16, hip2=-24, kn2=-14)
            else: P = dict(lean=-12, sa1=40, ea1=60, sa2=-30, ea2=60, hip1=10, kn1=-20, hip2=-18, kn2=-8)
            P.update(x=x + d * math.sin((t + ph) * 9) * 18, sc=0.95, dir=d)
            P['y'] = hipy(w, G, 0.95)
            o += shadow(P['x'], G + 4, 100) + figure(w, P, pen)
            if q < 0.1: o += impact(pen, x + d * 110, P['y'] - 150, 50)
        return o
    return bg, draw, cam_push(1.04, 1.0, 540, 1200, D, [(0.3, 8)])

@shot
def s17(D):
    def bg(pen): return bg_plain(pen, RED, shade(RED, 0.8), 540, 900, 0, 18)
    def draw(t, pen):
        o = burst(540, 900, RED, shade(RED, 0.8), 18, 100, 1800, t * 24)
        n = min(4, 1 + int(t / (D / 4)))
        P = dict(x=380, y=2080, sc=2.0, dir=1, lean=-6, head=-12, sa1=165, ea1=-4, sa2=-10, ea2=30, hand1='hold')
        o += figure('ref', P, pen)
        (wx, wy), _ = wrist('ref', P, 1)
        o += redcard(pen, wx + 10, wy - 140, 0.8, 4 + (n % 2) * 4)
        for k in range(n):
            o += f'<g transform="translate({760 + (k % 2) * 160},{520 + (k // 2) * 220})">' + plain_card(pen, 0, 0, 130, 170, PAPER, 0) + text(0, 50, str(k + 1), 130, RED, INK, 0) + '</g>'
        o += plain_card(pen, 840, 950, 360, 96, INK, -2) + text(840, 972, 'FEB 2025', 60, CAPY, INK, 0, -2)  # not derby 249
        return o
    return bg, draw, cam_push(1.0, 1.05, 540, 900, D)

@shot
def s18(D):
    G = 1520
    def bg(pen): return tunnel(pen)
    def draw(t, pen):
        o = ''
        walk = t * 30
        for k, (w, x) in enumerate([('blue', 150), ('red', 400), ('coach', 650), ('coach', 900)]):
            if w == 'coach': o += coach(pen, x - walk * 0.4, G, 0.82, True, t * 7 + k)
            else:
                P = dict(view='back', x=x - walk * 0.4, sc=0.9, sa1=10, ea1=-8, sa2=10, ea2=-8, hip1=6 + 12 * math.sin(t * 7 + k), kn1=-4, hip2=6 - 12 * math.sin(t * 7 + k), kn2=-4)
                P['y'] = hipy(w, G, 0.9)
                o += shadow(P['x'], G + 4, 90) + figure(w, P, pen)
            q = ease(min(1, max(0, t - 0.15 - k * 0.25) / 0.2), 'back')
            if q > 0: o += f'<g transform="translate({f(x - walk * 0.4)},{870}) scale({f(q)})">' + redcard(pen, 0, 0, 0.42, 6) + '</g>'
        o += plain_card(pen, 330, 590, 430, 120, PAPER, -2) + text(330, 615, '2 PLAYERS', 60, BLUE, PAPER, 0, -2)
        o += plain_card(pen, 790, 590, 440, 120, PAPER, 2) + text(790, 615, '2 COACHES', 60, RED, PAPER, 0, 2)
        return o
    return bg, draw, cam_push(1.0, 1.05, 540, 1100, D)

@shot
def s19(D):
    G = 1560
    def bg(pen): return bg_plain(pen, BLUE, RED, 540, 700, 0, 2)
    def draw(t, pen):
        o = f'<rect x="-300" y="-300" width="840" height="2520" fill="{BLUE}"/><rect x="540" y="-300" width="840" height="2520" fill="{RED}"/>'
        o += pen.stroke([(540, -300), (540, 2300)], 14, 14, False)
        sh = math.sin(t * 16) * 8
        PB = dict(x=290 + sh, sc=1.2, dir=1, lean=14, head=-4, sa1=40, ea1=70, sa2=-20, ea2=60, hand1='point', brow='angry', mouth='shout', look=(1, 0))
        PR = dict(x=790 - sh, sc=1.3, dir=-1, lean=14, head=-4, sa1=30, ea1=80, sa2=-10, ea2=60, brow='angry', mouth='shout' if int(t * 6) % 2 else 'grit', look=(1, 0))
        PB['y'] = hipy('fanb', G, 1.2); PR['y'] = hipy('fanr', G, 1.3)
        o += shadow(PB['x'], G + 4, 120) + shadow(PR['x'], G + 4, 130) + figure('fanb', PB, pen) + figure('fanr', PR, pen)
        q = ease(min(1, max(0, t - 0.5) / 0.4), 'back')
        o += f'<g transform="translate(540,330) scale({f(q)})">' + text(0, 0, '?', 280, CAPY, INK, 26) + '</g>'
        return o
    return bg, draw, cam_push(1.0, 1.08, 540, 1000, D)

@shot
def s20(D):
    G = 1700
    def bg(pen): return f'<rect x="-300" y="-300" width="840" height="2520" fill="{BLUE}"/><rect x="540" y="-300" width="840" height="2520" fill="{RED}"/>'
    def draw(t, pen):
        o = pen.stroke([(540, -300), (540, 2300)], 14, 14, False)
        for (w, x, sc) in [('fanb', 300, 1.15), ('fanr', 790, 1.25)]:
            turn = t > 0.3
            P = dict(view='front' if turn else 'side', dir=1 if w == 'fanb' else -1, x=x, sc=sc, sa1=12, ea1=-8, sa2=12, ea2=-8, hip1=5, kn1=0, hip2=5, kn2=0,
                     hand1='open', hand2='open', brow='up', mouth='o', look=(0, 0), blink=int(t * 12) % 17 == 0)
            if turn and w == 'fanb': P.update(sa1=60, ea1=-80, hand1='point')
            P['y'] = hipy(w, G, sc)
            o += shadow(x, G + 4, 110 * sc) + figure(w, P, pen)
        return o
    return bg, draw, cam_push(1.0, 1.06, 540, 1000, D)

@shot
def s21(D):
    def bg(pen): return bg_plain(pen, PAPER, shade(PAPER, 0.9), 540, 900, 0, 20)
    def draw(t, pen):
        o = burst(540, 900, PAPER, shade(PAPER, 0.9), 20, 100, 1800, t * 10)
        q = ease(min(1, t / 0.35), 'back')
        o += f'<g transform="translate(540,620) scale({f(q)}) rotate(-2)">' + plain_card(pen, 0, 0, 900, 240, INK) + text(0, 44, 'TOMORROW', 118, CAPY, INK, 0) + '</g>'
        # a plain hotel sign + suitcase (no person is drawn)
        o += rect(pen, 250, 820, 580, 150, UMBER, 8) + text(540, 920, 'HOTEL', 104, PAPER, INK, 8)
        q2 = ease(min(1, max(0, t - 0.3) / 0.3), 'back')
        o += f'<g transform="translate(540,1080) scale({f(q2)}) rotate(1)">' + plain_card(pen, 0, 0, 760, 150, PAPER) + text(0, 34, 'LUKA MODRIĆ', 92, RED, PAPER, 0) + '</g>'
        o += rect(pen, 400, 1600, 280, 200, UMBER, 8) + rect(pen, 500, 1560, 80, 50, SOOT, 6)
        return o
    return bg, draw, cam_push(1.0, 1.05, 540, 900, D)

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
    C = [('DERBY 249.', 0.0, 'hook')]
    claim = [('MOST', 15 / 12), ('RED', 16 / 12), ('CARDS', 18 / 12)]
    for (s, a) in chunks_for(1, [3, 3, 2])[1:]: C.append((s.upper(), q(a), 'claim'))
    splits = {2: [2, 3], 3: [2, 1, 3], 4: [2, 2, 4], 5: [1, 2, 2], 6: [4, 2], 7: [3, 4], 8: [2, 3, 2], 9: [2, 2], 10: [3, 4], 11: [2, 3], 12: [4, 2], 13: [1, 2, 3, 3, 3]}
    for i in range(2, len(S)):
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
    nxt = [a for (_, a, _) in C if a > 1.5][0]
    caps.append(f'<div id="claim" class="clip cap" data-start="{claim[0][1]:.4f}" data-duration="{nxt - claim[0][1]:.4f}" data-track-index="0"><span>' + ' '.join(f'<b id="w{j}">{w}</b>' for j, (w, a) in enumerate(claim)) + '</span></div>')
    for j, (w, a) in enumerate(claim):
        cj.append(f'tl.fromTo("#w{j}",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:0.0833,ease:"none",immediateRender:false}},{a - claim[0][1] + claim[0][1]:.4f});')
    body = [(s, a) for (s, a, _) in C if a < claim[0][1] or a > 1.5]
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
    #caps #label{{position:absolute;left:0;top:320px;width:1080px;text-align:center}}
    #caps #label span{{display:inline-block;white-space:nowrap;font-family:'Archivo Black';font-size:25px;color:{PAPER};background:{INK};padding:8px 18px 6px;letter-spacing:1px}}
  </style>
  <div id="caps" data-composition-id="caps" data-width="1080" data-height="1920">
    {chr(10).join('    ' + c for c in caps)}
    <div id="label" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="1"><span>Illustration · generic figures · not real footage</span></div>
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
