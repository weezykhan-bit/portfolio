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

