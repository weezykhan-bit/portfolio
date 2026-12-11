"""Jointed, hand-inked cartoon figures drawn as SVG (round 2).

Every figure is a skeleton (hip, knee, ankle, shoulder, elbow, wrist, neck, head) posed by angles.
Each body part is a smooth contour; its ink line is a second contour pushed outward by a width that
swells and thins ALONG the stroke (brush pressure), and every drawing is re-jittered with its own seed,
so a held pose still "boils" like redrawn cels. Interior marks (brows, mouths, creases) are tapered
brush strokes. No image files; flat fills from the locked palette only.
"""
import math

INK, PAPER, SOOT, ASH, UMBER, SKIN = '#1B1714', '#E8DBBF', '#4A4743', '#8F8A80', '#5B3A24', '#D49A6A'
# ST-07 accents (the only per-story palette change): Everton blue + Liverpool red replace City sky / Brick red.
BLUE, RED = '#2A4C9B', '#C42A2A'
SKY = BLUE  # old name kept so untouched helpers still work
PALETTE = [('Ink', INK), ('Paper', PAPER), ('Soot', SOOT), ('Ash', ASH), ('Umber', UMBER), ('Skin', SKIN), ('Everton blue (accent)', BLUE), ('Liverpool red (accent)', RED)]


def shade(c, k):
    """Darken a hex colour by factor k (for far limbs: depth without a new palette entry)."""
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02X%02X%02X' % tuple(max(0, min(255, int(v * k))) for v in (r, g, b))


def f(v):
    return ('%.1f' % v).rstrip('0').rstrip('.')


# ------------------------------------------------------------------ deterministic noise
class Noise:
    """Smooth 1-D noise from a few seeded sines; seed changes per drawing (12 per second)."""
    def __init__(self, seed):
        self.seed = seed

    def __call__(self, u, k=0):
        s = self.seed * 12.9898 + k * 78.233
        a = math.sin(s) * 43758.5453
        p1, p2, p3 = (a % 1) * 6.283, ((a * 1.7) % 1) * 6.283, ((a * 2.3) % 1) * 6.283
        return 0.5 * math.sin(u * 6.283 + p1) + 0.3 * math.sin(u * 12.566 * 1.3 + p2) + 0.2 * math.sin(u * 25.13 * 0.9 + p3)


def catmull(pts, closed=True, k=5):
    n = len(pts)
    out = []
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if closed else pts[max(0, i - 1)]
        p1, p2 = pts[i], pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if closed else pts[min(n - 1, i + 2)]
        for j in range(k):
            t = j / k
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[d]) + (-p0[d] + p2[d]) * t + (2 * p0[d] - 5 * p1[d] + 4 * p2[d] - p3[d]) * t2 + (-p0[d] + 3 * p1[d] - 3 * p2[d] + p3[d]) * t3) for d in (0, 1)))
    if not closed:
        out.append(pts[-1])
    return out


def path(pts):
    return 'M' + 'L'.join(f(x) + ' ' + f(y) for x, y in pts) + 'Z'


class Pen:
    """Draws one drawing (one 1/12 s cel). seed -> boil; sc -> line weight scale."""
    def __init__(self, seed=1, wscale=1.0, jit=1.0):
        self.N = Noise(seed)
        self.seed = seed
        self.ws = wscale
        self.jit = jit
        self.k = 0

    def _wob(self, pts, amp):
        self.k += 1
        n = len(pts)
        out = []
        for i, (x, y) in enumerate(pts):
            u = i / max(1, n)
            out.append((x + amp * self.N(u, self.k), y + amp * self.N(u + 0.37, self.k + 50)))
        return out

    def blob(self, ctrl, fill, w=7.0, smooth=True, ink=True, op=None, split=False):
        """Closed shape: smooth contour, brush outline that swells and thins along its length."""
        pts = catmull(ctrl, True, 6) if smooth else list(ctrl)
        pts = self._wob(pts, 1.6 * self.jit * self.ws)
        o = f' opacity="{op}"' if op else ''
        if not ink:
            return f'<path d="{path(pts)}" fill="{fill}"{o}/>'
        n = len(pts)
        A = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
        sg = 1 if A > 0 else -1
        self.k += 1
        outer = []
        for i in range(n):
            (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[(i + 1) % n]
            dx, dy = x2 - x0, y2 - y0
            L = math.hypot(dx, dy) or 1
            nx, ny = sg * dy / L, -sg * dx / L
            u = i / n
            press = 0.55 + 0.75 * (0.5 + 0.5 * self.N(u * 1.6, self.k))  # brush pressure along the stroke
            ww = w * self.ws * press
            outer.append((x1 + nx * ww, y1 + ny * ww))
        a, b = f'<path d="{path(outer)}" fill="{INK}"{o}/>', f'<path d="{path(pts)}" fill="{fill}"{o}/>'
        return (a, b) if split else a + b

    def stroke(self, pts, w0=6, w1=2, smooth=True, col=INK, wm=None):
        """Open tapered brush stroke (thick at start, thin at end, swelling in the middle)."""
        P = catmull(pts, False, 6) if (smooth and len(pts) > 2) else list(pts)
        P = self._wob(P, 1.0 * self.jit * self.ws)
        n = len(P)
        L, R = [], []
        for i in range(n):
            a, b = P[max(0, i - 1)], P[min(n - 1, i + 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]
            l = math.hypot(dx, dy) or 1
            nx, ny = -dy / l, dx / l
            t = i / max(1, n - 1)
            w = (w0 + (w1 - w0) * t) * (0.75 + 0.5 * math.sin(math.pi * t)) * self.ws * 0.5
            if wm:
                w *= wm
            L.append((P[i][0] + nx * w, P[i][1] + ny * w))
            R.append((P[i][0] - nx * w, P[i][1] - ny * w))
        return f'<path d="{path(L + R[::-1])}" fill="{col}"/>'

    def dot(self, x, y, r, col=INK):
        return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(r)}" ry="{f(r * 1.08)}" fill="{col}"/>'


# ------------------------------------------------------------------ geometry helpers
def V(a, L):  # direction from "down", forward-positive angle in degrees
    r = math.radians(a)
    return (math.sin(r) * L, math.cos(r) * L)


def add(p, q, k=1.0):
    return (p[0] + q[0] * k, p[1] + q[1] * k)


def capsule(a, b, ra, rb, bulge=0.0, n=7):
    """Tapered limb contour from joint a (radius ra) to joint b (radius rb); bulge adds a muscle swell."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    pts = []
    for i in range(n + 1):  # cap at b
        t = -math.pi / 2 + math.pi * i / n
        pts.append((b[0] + (ux * math.cos(t) + nx * math.sin(t)) * rb, b[1] + (uy * math.cos(t) + ny * math.sin(t)) * rb))
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    rm = (ra + rb) / 2 * (1 + bulge)
    pts.insert(0, (m[0] - nx * rm * 1.0, m[1] - ny * rm * 1.0))
    for i in range(n + 1):  # cap at a
        t = math.pi / 2 + math.pi * i / n
        pts.append((a[0] + (ux * math.cos(t) + nx * math.sin(t)) * ra, a[1] + (uy * math.cos(t) + ny * math.sin(t)) * ra))
    pts.append((m[0] + nx * rm, m[1] + ny * rm))
    return pts


# ------------------------------------------------------------------ the cast (invented, generic; no real person)
CAST = {
    'long': dict(name='Long Bert: tall, thin brawler', thigh=150, shin=150, uarm=118, farm=112, torso=215, hipw=30, chest=40, belly=0.0,
                 legr=(17, 12), armr=(13, 10), handr=17, footL=52, head=56, jaw=0.95, neck=26,
                 coat=UMBER, shirt=PAPER, legs=SOOT, boot=INK, hair=SOOT, hat='cap', hatc=SOOT, scarf=RED, nose='long', brows=SOOT),
    'brick': dict(name='Brick: short, stocky brawler', thigh=98, shin=92, uarm=92, farm=88, torso=175, hipw=52, chest=66, belly=0.22,
                  legr=(30, 22), armr=(25, 19), handr=25, footL=58, head=60, jaw=1.15, neck=14,
                  coat=SOOT, shirt=PAPER, legs=UMBER, boot=INK, hair=UMBER, hat='bald', hatc=None, scarf=None, nose='bulb', brows=UMBER, sideburns=True, braces=RED),
    'canon': dict(name='The churchman: old, stooped (generic)', thigh=118, shin=118, uarm=102, farm=98, torso=180, hipw=36, chest=46, belly=0.08,
                  legr=(19, 14), armr=(15, 12), handr=17, footL=56, head=55, jaw=0.92, neck=16,
                  coat=SOOT, shirt=INK, legs=INK, boot=INK, hair=PAPER, hat='bald', hatc=None, scarf=None, nose='hook', brows=PAPER, collar=True,
                  specs=True, whiskers=True, coatskirt=True, stoop=16),
    'kid': dict(name='Alfie: young lad', thigh=84, shin=80, uarm=70, farm=66, torso=125, hipw=24, chest=30, belly=0.0,
                legr=(13, 10), armr=(10, 8), handr=13, footL=40, head=58, jaw=0.85, neck=12,
                coat=ASH, shirt=PAPER, legs=UMBER, boot=INK, hair=UMBER, hat='newsboy', hatc=UMBER, scarf=None, nose='button', brows=UMBER,
                socks=PAPER, freckles=True),
    # ST-07: generic, invented, FACELESS footballers and referee (runbook 3e: recreations use generic faceless figures).
    # Bodies reuse the locked long/brick proportions; only the costume changes. No crest, no name, no number.
    'blue': dict(name='Everton-blue player (generic, faceless)', thigh=140, shin=140, uarm=110, farm=104, torso=200, hipw=32, chest=44, belly=0.0,
                 legr=(19, 13), armr=(14, 11), handr=17, footL=52, head=54, jaw=0.95, neck=22,
                 coat=BLUE, shirt=BLUE, legs=SKIN, boot=INK, hair=SOOT, hat='hair', hatc=None, scarf=None, nose='long', brows=SOOT,
                 faceless=True, kit=dict(shorts=PAPER, socks=BLUE)),
    'red': dict(name='Liverpool-red player (generic, faceless)', thigh=112, shin=106, uarm=96, farm=92, torso=182, hipw=46, chest=58, belly=0.08,
                legr=(26, 19), armr=(22, 17), handr=23, footL=56, head=58, jaw=1.1, neck=14,
                coat=RED, shirt=RED, legs=SKIN, boot=INK, hair=INK, hat='hair', hatc=None, scarf=None, nose='bulb', brows=INK,
                faceless=True, kit=dict(shorts=RED, socks=RED)),
    'ref': dict(name='Referee (generic, faceless)', thigh=128, shin=126, uarm=104, farm=98, torso=190, hipw=34, chest=46, belly=0.05,
                legr=(19, 14), armr=(15, 12), handr=17, footL=52, head=54, jaw=0.95, neck=18,
                coat=INK, shirt=INK, legs=SKIN, boot=INK, hair=ASH, hat='hair', hatc=None, scarf=None, nose='long', brows=SOOT,
                faceless=True, kit=dict(shorts=INK, socks=INK)),
}
# invented fans (may have the round-2 cartoon faces): reuse the locked bodies with club scarves
CAST['fanb'] = dict(CAST['long'], name='Blue fan (invented)', coat=SOOT, scarf=BLUE, hatc=BLUE)
CAST['fanr'] = dict(CAST['brick'], name='Red fan (invented)', coat=UMBER, braces=None, scarf=RED)
CAST['kidb'] = dict(CAST['kid'], name='Young blue fan (invented)', coat=BLUE, hatc=SOOT)

DEF = dict(x=0, y=0, sc=1.0, dir=1, view='side', lean=0, head=0, sa1=10, ea1=15, sa2=-8, ea2=15, hip1=6, kn1=-4, hip2=-6, kn2=-4,
           hand1='fist', hand2='fist', brow='flat', mouth='flat', look=(0.2, 0), blink=False, sq=1.0, foot1=0, foot2=0, hatoff=0)


def figure(who, pose, pen, darkfar=0.72):
    """Return SVG for one figure in one pose. pose angles in degrees.
    Side view (default): sa/ea = shoulder/elbow, hip/kn = hip/knee; forward-positive.
    Front view: sa/hip are outward-positive in the picture plane."""
    c = CAST[who]
    P = dict(DEF)
    P.update(pose)
    S, D, front = P['sc'], P['dir'], P['view'] in ('front', 'back')
    back = P['view'] == 'back'
    sq = P['sq']
    X0, Y0 = P['x'], P['y']

    def M(p):  # local (facing +x, y down, hip at 0,0) -> stage
        return (X0 + D * p[0] * S / math.sqrt(sq) if not front else X0 + p[0] * S / math.sqrt(sq), Y0 + p[1] * S * sq)

    def MM(pts):
        return [M(p) for p in pts]

    lean = P['lean'] + (c.get('stoop', 0) if not front else 0)
    up = V(180 - lean, 1.0)  # spine direction (up, leaning forward)
    fwd = (-up[1], up[0]) if True else None
    fwd = (math.cos(math.radians(lean)), math.sin(math.radians(lean)))  # forward normal to spine
    hip = (0.0, 0.0)
    neck = add(hip, up, c['torso'])
    # joints
    if front:
        sh1, sh2 = add(neck, (c['chest'] * 0.95, 0), 1), add(neck, (-c['chest'] * 0.95, 0), 1)
        sh1 = add(sh1, up, -12); sh2 = add(sh2, up, -12)
        hp1, hp2 = (c['hipw'] * 0.55, 0.0), (-c['hipw'] * 0.55, 0.0)
        A = lambda a, side: V(a * side, 1)  # outward-positive
    else:
        sh = add(neck, up, -14)
        sh1, sh2 = add(sh, fwd, -c['chest'] * 0.15), add(sh, fwd, c['chest'] * 0.1)
        hp1, hp2 = add(hip, fwd, -c['hipw'] * 0.12), add(hip, fwd, c['hipw'] * 0.15)
        A = lambda a, side: V(a, 1)
    s1, s2 = (1, -1)

    def armpts(shp, sa, ea, side):
        u = A(sa, side)
        el = add(shp, u, c['uarm'])
        u2 = A(sa + ea, side) if not front else V((sa + ea) * side, 1)
        wr = add(el, u2, c['farm'])
        return shp, el, wr, sa + ea

    def legpts(hp, ha, ka, side):
        u = A(ha, side)
        kn = add(hp, u, c['thigh'])
        u2 = A(ha + ka, side) if not front else V((ha + ka) * side, 1)
        an = add(kn, u2, c['shin'])
        return hp, kn, an, ha + ka, ha

    out = []
    ws = max(0.55, S ** 0.5)

    def limb_chain(j0, j1, j2, r, col, end_fn, crease=True, coldark=1.0):
        cc = shade(col, coldark) if coldark != 1 else col
        a = MM(capsule(j0, j1, r[0] * 1.05, r[0] * 0.95, 0.12))
        b = MM(capsule(j1, j2, r[0] * 0.95, r[1], 0.06))
        ia, fa = pen.blob(a, cc, 6.5, split=True)
        ib, fb = pen.blob(b, cc, 6.5, split=True)
        o = ia + ib + fa + fb  # ink both segments first, then fill: one continuous bent limb
        if crease:
            d0 = (j0[0] - j1[0], j0[1] - j1[1]); d2 = (j2[0] - j1[0], j2[1] - j1[1])
            bis = (d0[0] + d2[0], d0[1] + d2[1]); L = math.hypot(*bis)
            if L > 25:  # bent enough to show an inner crease
                bis = (bis[0] / L, bis[1] / L)
                p0 = add(j1, bis, r[0] * 0.55); p1 = add(j1, bis, r[0] * 1.05)
                o += pen.stroke(MM([p0, p1]), 5 * ws, 1.5 * ws, False)
        return o + end_fn()

    def hand(wr, ang, kind, side, dark=1.0):
        hr = c['handr']
        u = V(ang, 1) if not front else V(ang * side, 1)
        n = (-u[1], u[0])
        sk = shade(SKIN, dark)
        ctr = add(wr, u, hr * 0.8)
        o = ''
        if kind in ('fist', 'point', 'hold'):
            pts = [add(add(ctr, u, -hr * 0.9), n, -hr * 0.8), add(add(ctr, u, hr * 0.2), n, -hr * 1.05), add(add(ctr, u, hr * 1.0), n, -hr * 0.7),
                   add(add(ctr, u, hr * 1.1), n, hr * 0.2), add(add(ctr, u, hr * 0.7), n, hr * 0.95), add(add(ctr, u, -hr * 0.6), n, hr * 0.85)]
            o += pen.blob(MM(pts), sk, 6)
            for k in (-0.45, 0.05, 0.5):  # finger splits on the knuckles
                o += pen.stroke(MM([add(add(ctr, u, hr * 0.95), n, hr * k), add(add(ctr, u, hr * 0.45), n, hr * (k * 0.8))]), 4 * ws, 1.2 * ws, False)
            o += pen.stroke(MM([add(add(ctr, u, -hr * 0.3), n, hr * 0.75), add(add(ctr, u, hr * 0.55), n, hr * 0.45), add(add(ctr, u, hr * 0.7), n, hr * 0.05)]), 5 * ws, 1.5 * ws)  # thumb
            if kind == 'point':
                tip = add(add(ctr, u, hr * 2.6), n, -hr * 0.35)
                o += pen.blob(MM(capsule(add(add(ctr, u, hr * 0.7), n, -hr * 0.45), tip, hr * 0.38, hr * 0.3, 0)), sk, 5)
        else:  # open hand: palm + spread fingers
            pts = [add(add(ctr, u, -hr * 0.8), n, -hr * 0.7), add(add(ctr, u, hr * 0.5), n, -hr * 0.85), add(add(ctr, u, hr * 0.6), n, hr * 0.8), add(add(ctr, u, -hr * 0.7), n, hr * 0.75)]
            fing = ''
            for k, sp in enumerate((-0.6, -0.2, 0.2, 0.6)):
                base = add(add(ctr, u, hr * 0.4), n, hr * sp * 0.9)
                tip = add(add(base, u, hr * (1.3 if k in (1, 2) else 1.1)), n, hr * sp * 0.7)
                fing += pen.blob(MM(capsule(base, tip, hr * 0.27, hr * 0.22, 0, 4)), sk, 4.5)
            thumb = pen.blob(MM(capsule(add(ctr, n, hr * 0.6), add(add(ctr, n, hr * 1.5), u, hr * 0.3), hr * 0.3, hr * 0.24, 0, 4)), sk, 4.5)
            o += fing + thumb + pen.blob(MM(pts), sk, 6)
        return o

    def foot(an, ang, side, dark=1.0, lift=0):
        fl = c['footL']
        heel = add(an, (0, 6))
        if front:
            toe = add(heel, (side * fl * 0.35, 4))
            pts = [add(heel, (-fl * 0.32, -14)), add(heel, (fl * 0.32, -14)), add(toe, (side * 6 + fl * 0.2, 8)), add(heel, (fl * 0.38, 16)), add(heel, (-fl * 0.38, 16))]
        else:
            a = math.radians(max(-50, min(60, (ang) * 0.55 + lift)))
            dv = (math.cos(a), math.sin(-a) * 0.0 + math.sin(a) * 0.6)
            dv = (math.cos(a), -math.sin(a))
            toe = add(heel, dv, fl)
            nn = (dv[1], -dv[0])
            pts = [add(heel, (-14, -14)), add(add(heel, dv, fl * 0.35), nn, 16), add(add(toe, dv, 4), nn, 8), add(toe, nn, -10), add(heel, nn, -15), add(heel, (-17, 4))]
        return pen.blob(MM(pts), shade(c['boot'], 1), 6)

    # ---------- build in depth order: far arm, far leg, (coat skirt), torso, near leg, head, near arm
    a2 = armpts(sh2, P['sa2'], P['ea2'], s2)
    a1 = armpts(sh1, P['sa1'], P['ea1'], s1)
    l2 = legpts(hp2, P['hip2'], P['kn2'], s2)
    l1 = legpts(hp1, P['hip1'], P['kn1'], s1)
    dk = darkfar if not front else 1.0
    sleeve = c['coat']
    out.append(limb_chain(a2[0], a2[1], a2[2], c['armr'], sleeve, lambda: hand(a2[2], a2[3], P['hand2'], s2, dk), coldark=dk))
    legcol = c['legs']

    def legdraw(l, side, dark, fk):
        kit = c.get('kit')
        def end():
            o = ''
            if kit:  # knee-length football socks over the shin, shorts over the upper thigh
                sv = V(l[3], 1) if not front else V(l[3] * side, 1)
                kn = add(l[1], sv, c['legr'][0] * 0.6)
                o += pen.blob(MM(capsule(kn, add(l[2], sv, 4), c['legr'][0] * 1.02, c['legr'][1] * 1.08, 0.05, 5)), shade(kit['socks'], dark), 5)
                o += pen.stroke(MM([add(kn, (-c['legr'][0], 4)), add(kn, (c['legr'][0], 4))]), 5 * ws, 4 * ws, False, col=shade(PAPER if kit['socks'] != PAPER else INK, dark))
                th = V(l[4], 1) if not front else V(l[4] * side, 1)
                o += pen.blob(MM(capsule(add(l[0], th, -10), add(l[0], th, c['thigh'] * 0.44), c['legr'][0] * 1.3, c['legr'][0] * 1.22, 0.0, 5)), shade(kit['shorts'], dark), 6)
            if c.get('socks'):
                sv = V(l[3], 1) if not front else V(l[3] * side, 1)
                o += pen.blob(MM(capsule(add(l[2], sv, -26), add(l[2], sv, 2), c['legr'][1] * 1.05, c['legr'][1] * 1.0, 0, 5)), shade(c['socks'], dark), 5)
            return o + foot(l[2], l[3], side, dark, P[fk])
        return limb_chain(l[0], l[1], l[2], c['legr'], legcol, end, coldark=dark)
    out.append(legdraw(l2, s2, dk, 'foot2'))
    # torso
    tw, hw, bel = c['chest'], c['hipw'], c['belly']
    if front:
        tpts = [add(hip, (-hw, 8)), add(hip, (hw, 8)), add(add(hip, up, c['torso'] * 0.5), (tw * (0.92 + bel), 0)), add(neck, (tw * 1.05, 6)), add(neck, (tw * 0.5, -8)),
                add(neck, (-tw * 0.5, -8)), add(neck, (-tw * 1.05, 6)), add(add(hip, up, c['torso'] * 0.5), (-tw * (0.92 + bel), 0))]
    else:
        mid = add(hip, up, c['torso'] * 0.45)
        tpts = [add(hip, fwd, -hw * 0.95), add(add(hip, fwd, hw * (0.9 + bel)), up, -6), add(mid, fwd, tw * (0.85 + bel * 1.4)), add(add(neck, fwd, tw * 0.62), up, -10),
                add(add(neck, fwd, tw * 0.15), up, 6), add(add(neck, fwd, -tw * 0.62), up, -8), add(mid, fwd, -tw * 0.78), add(add(hip, fwd, -hw * 1.0), up, 22)]
    if c.get('coatskirt'):
        out.append(legdraw(l1, s1, 1.0, 'foot1'))
    if c.get('coatskirt'):  # long clerical coat flares over the thighs
        kneeY = max(l1[1][1], l2[1][1]) * 0.95
        if front:
            sk = [add(hip, (-hw * 1.15, -20)), add(hip, (hw * 1.15, -20)), (hw * 1.55, kneeY + 18), (0, kneeY + 26), (-hw * 1.55, kneeY + 18)]
        else:
            k1, k2 = l1[1], l2[1]
            front_k = k1 if k1[0] > k2[0] else k2
            back_k = k2 if front_k is k1 else k1
            sk = [add(hip, fwd, -hw * 1.1), add(add(hip, fwd, hw * 1.1), up, 10), add(front_k, (c['legr'][0] * 1.6, 22)), add(back_k, (-c['legr'][0] * 1.4, 26))]
        out.append(pen.blob(MM(sk), c['coat'], 7))
    out.append(pen.blob(MM(tpts), c['coat'], 7.5))
    if not front:  # cel shadow down the back: one flat darker tone, no outline
        sh_pts = [tpts[0], add(hip, fwd, -hw * 0.35), add(add(hip, up, c['torso'] * 0.5), fwd, -tw * 0.25), add(add(neck, fwd, -tw * 0.2), up, -4), tpts[5], tpts[6], tpts[7]]
        out.append(pen.blob(MM(sh_pts), shade(c['coat'], 0.78), 0, ink=False))
        for k in range(3):  # a few hatch strokes in the shadow
            hp0 = add(add(hip, up, c['torso'] * (0.25 + 0.17 * k)), fwd, -tw * 0.62)
            out.append(pen.stroke(MM([hp0, add(add(hp0, fwd, tw * 0.3), up, 14)]), 3.5 * ws, 1 * ws, False))
    else:
        out.append(pen.blob(MM([tpts[0], add(hip, (-hw * 0.4, 6)), add(neck, (-tw * 0.55, 10)), tpts[6], tpts[7]]), shade(c['coat'], 0.8), 0, ink=False))
    # torso details: shirt front / waistcoat / braces / buttons / collar
    if back:
        if P.get('num'):
            nx_, ny_ = M(add(hip, up, c['torso'] * 0.55))
            out.append(f'<text x="{f(nx_)}" y="{f(ny_ + 40 * S)}" font-family="Archivo Black" font-size="{f(110 * S)}" fill="{PAPER}" stroke="{INK}" stroke-width="{f(7 * S)}" paint-order="stroke fill" text-anchor="middle">{P["num"]}</text>')
    elif front:
        out.append(pen.blob(MM([add(neck, (-tw * 0.32, -4)), add(neck, (tw * 0.32, -4)), add(add(hip, up, c['torso'] * 0.55), (0, 0))]), c['shirt'], 4))
        if c.get('braces'):
            for sgn in (-1, 1):
                out.append(pen.stroke(MM([add(hip, (sgn * hw * 0.55, -4)), add(add(hip, up, c['torso'] * 0.5), (sgn * tw * 0.5, 0)), add(neck, (sgn * tw * 0.55, 4))]), 9 * ws, 7 * ws, col=c['braces']))
        for k in range(3):
            out.append(pen.dot(*M(add(hip, up, c['torso'] * (0.15 + 0.12 * k))), 3.5 * ws))
    else:
        v = [add(add(neck, fwd, tw * 0.55), up, -12), add(add(neck, fwd, tw * 0.05), up, 2), add(add(hip, up, c['torso'] * 0.5), fwd, tw * (0.7 + bel))]
        out.append(pen.blob(MM(v), c['shirt'], 4))
        if c.get('braces'):
            out.append(pen.stroke(MM([add(hip, fwd, hw * 0.55), add(add(hip, up, c['torso'] * 0.5), fwd, tw * 0.5), add(add(neck, fwd, tw * 0.25), up, -4)]), 10 * ws, 7 * ws, col=c['braces']))
        out.append(pen.stroke(MM([add(add(hip, up, c['torso'] * 0.35), fwd, tw * (0.55 + bel)), add(add(hip, up, c['torso'] * 0.62), fwd, tw * 0.5)]), 4 * ws, 1.5 * ws))
    if c.get('collar'):
        cpos = add(add(neck, fwd, tw * 0.25 if not front else 0), up, -6)
        out.append(pen.blob(MM([add(cpos, (-14, -6)), add(cpos, (14, -6)), add(cpos, (12, 6)), add(cpos, (-12, 6))]), PAPER, 3.5))
    if c.get('scarf'):
        sp = add(neck, up, -8)
        out.append(pen.blob(MM([add(sp, fwd, -tw * 0.5), add(sp, fwd, tw * 0.55), add(add(sp, fwd, tw * 0.6), up, -26), add(add(sp, fwd, tw * 0.25), up, -34)]), c['scarf'], 5))
    if not c.get('coatskirt'):
        out.append(legdraw(l1, s1, 1.0, 'foot1'))
    # ---------- head
    R = c['head']
    hang = lean + P['head']
    hu = V(180 - hang, 1)
    hf = (math.cos(math.radians(hang)), math.sin(math.radians(hang)))
    nk = add(neck, up, -4)
    out.append(pen.blob(MM(capsule(nk, add(nk, hu, c['neck'] + 18), R * 0.36, R * 0.36, 0, 4)), SKIN, 5))
    hc = add(nk, hu, c['neck'] + R * 0.85)
    out.append(head(c, P, hc, hu, hf, R, front, pen, MM, M, ws))
    out.append(limb_chain(a1[0], a1[1], a1[2], c['armr'], sleeve, lambda: hand(a1[2], a1[3], P['hand1'], s1)))
    return ''.join(out)


def head(c, P, hc, hu, hf, R, front, pen, MM, M, ws):
    o = ''
    L = lambda a, b: add(add(hc, hf, a * R), hu, b * R)  # a: forward, b: up (in head units)
    J = c['jaw']
    if front:
        sk = [L(-0.9, 0.25), L(-0.82, 0.8), L(-0.3, 1.02), L(0.3, 1.02), L(0.82, 0.8), L(0.9, 0.25), L(0.78 * J, -0.5), L(0.42 * J, -0.92), L(-0.42 * J, -0.92), L(-0.78 * J, -0.5)]
        ears = [(-0.95, 0.05), (0.95, 0.05)]
    else:
        sk = [L(-0.85, 0.3), L(-0.7, 0.85), L(-0.1, 1.05), L(0.5, 0.95), L(0.85, 0.55), L(0.98, 0.05), L(0.9 * J, -0.45), L(0.62 * J, -0.86), L(0.05, -0.98), L(-0.55, -0.7)]
        ears = [(-0.28, 0.02)]
    for ex, ey in ears:  # ears behind the skull
        o += pen.blob(MM([L(ex - 0.16, ey + 0.2), L(ex + 0.16, ey + 0.24), L(ex + 0.16, ey - 0.22), L(ex - 0.14, ey - 0.25)]), shade(SKIN, 0.9), 5)
    if c.get('sideburns'):
        for sgn in ((-1, 1) if front else (1,)):
            bx = -0.62 * sgn if front else -0.05
            o += pen.blob(MM([L(bx - 0.18, 0.4), L(bx + 0.18, 0.4), L(bx + 0.2, -0.45), L(bx - 0.15, -0.35)]), c['hair'], 5)
    o += pen.blob(MM(sk), SKIN, 7)
    if not front:  # shadow on the back of the skull/jaw
        o += pen.blob(MM([L(-0.82, 0.2), L(-0.5, 0.5), L(-0.35, -0.1), L(-0.1, -0.85), L(-0.55, -0.65)]), shade(SKIN, 0.84), 0, ink=False)
    if c['hat'] in ('cap', 'newsboy'):
        o += pen.blob(MM([L(-0.9, 0.42), L(0.8, 0.42), L(0.75, 0.28), L(-0.85, 0.22)]), shade(SKIN, 0.78), 0, ink=False)
    # hair / hats
    if c['hat'] == 'bald':
        if c.get('hair') == PAPER:  # old man's white fringe
            pts = [L(-0.95, 0.35), L(-0.75, 0.6), L(-0.4, 0.45), L(-0.35, -0.1), L(-0.75, -0.2)] if not front else None
            if front:
                for sgn in (-1, 1):
                    o += pen.blob(MM([L(sgn * 0.98, 0.4), L(sgn * 0.7, 0.62), L(sgn * 0.62, 0.15), L(sgn * 0.9, -0.15)]), PAPER, 5)
            else:
                o += pen.blob(MM(pts), PAPER, 5)
        else:
            o += pen.stroke(MM([L(-0.6, 0.7), L(-0.2, 0.78), L(0.2, 0.72)]), 3 * ws, 1 * ws)  # shine/forehead line
    if c['hat'] == 'cap':
        o += pen.blob(MM([L(-0.95, 0.35), L(-0.85, 0.95), L(0.1, 1.2), L(0.75, 0.95), L(0.85, 0.5), L(-0.1, 0.48)]), c['hatc'], 6)
        peak = [L(0.55, 0.62), L(1.35 if not front else 0.9, 0.52), L(1.3 if not front else 0.85, 0.38), L(0.5, 0.42)]
        if front:
            peak = [L(-0.8, 0.5), L(0.8, 0.5), L(0.9, 0.32), L(-0.9, 0.32)]
        o += pen.blob(MM(peak), shade(c['hatc'], 0.75), 5)
    if c['hat'] == 'newsboy':
        o += pen.blob(MM([L(-1.05, 0.4), L(-1.0, 1.05), L(-0.2, 1.35), L(0.7, 1.15), L(0.95, 0.6), L(0.0, 0.5)]), c['hatc'], 6)
        if front:
            o += pen.blob(MM([L(-0.85, 0.5), L(0.85, 0.5), L(0.75, 0.28), L(-0.75, 0.28)]), shade(c['hatc'], 0.7), 5)
        else:
            o += pen.blob(MM([L(0.45, 0.6), L(1.25, 0.5), L(1.2, 0.36), L(0.45, 0.4)]), shade(c['hatc'], 0.7), 5)
        o += pen.dot(*M(L(-0.1 if not front else 0, 1.3)), 5 * ws)
        o += pen.blob(MM([L(-0.6, 0.55), L(-0.1, 0.62), L(-0.4, 0.35)]), c['hair'], 3)  # fringe
    if c['hat'] == 'bald' and c.get('hair') not in (PAPER, None) and not front:
        o += pen.blob(MM([L(-0.9, 0.3), L(-0.7, 0.55), L(-0.45, 0.35), L(-0.55, -0.1)]), c['hair'], 4)
    if c['hat'] == 'hair':
        if front and P['view'] == 'back':  # back of the head: hair covers the skull
            o += pen.blob(MM([L(-0.95, 0.3), L(-0.85, 0.9), L(0, 1.1), L(0.85, 0.9), L(0.95, 0.3), L(0.7, -0.55), L(0, -0.7), L(-0.7, -0.55)]), c['hair'], 6)
        elif front:
            o += pen.blob(MM([L(-0.98, 0.2), L(-0.85, 0.95), L(0, 1.12), L(0.85, 0.95), L(0.98, 0.2), L(0.6, 0.62), L(-0.6, 0.62)]), c['hair'], 6)
        else:
            o += pen.blob(MM([L(-0.92, 0.0), L(-0.85, 0.75), L(-0.2, 1.1), L(0.55, 1.0), L(0.82, 0.62), L(0.2, 0.6), L(-0.3, 0.35), L(-0.45, -0.3)]), c['hair'], 6)
    if c.get('faceless') or P['view'] == 'back':
        # Generic faceless figure (runbook 3e): no eyes, nose or mouth; the face side sits in a flat cel shadow.
        if P['view'] != 'back':
            fpts = [L(0.05, 0.55), L(0.75, 0.62), L(0.98, 0.05), L(0.9 * J, -0.45), L(0.62 * J, -0.86), L(0.1, -0.9), L(-0.05, -0.2)] if not front else \
                   [L(-0.62, 0.6), L(0.62, 0.6), L(0.82, 0.0), L(0.6 * J, -0.7), L(0, -0.9), L(-0.6 * J, -0.7), L(-0.82, 0.0)]
            o += pen.blob(MM(fpts), shade(SKIN, 0.6), 0, ink=False)
            # deliberate faceless look: a hard inked cel shadow drops from the hairline over the eyes (brow shadow),
            # leaving only a lit sliver of jaw - a styled anonymous figure, not an unfinished face
            hpts = [L(-0.9, 0.62), L(0.9, 0.62), L(0.92, -0.05), L(0.45, -0.3), L(-0.2, -0.12), L(-0.92, -0.25)] if front else \
                   [L(-0.2, 0.7), L(0.85, 0.66), L(1.0, -0.1), L(0.6, -0.42), L(0.15, -0.25), L(-0.35, -0.3)]
            o += pen.blob(MM(hpts), shade(SKIN, 0.38), 3)
        return o
    # ---------- face
    br, mo, look, blink = P['brow'], P['mouth'], P['look'], P['blink']
    if front:
        eyes = [(-0.34, 0.12, 1.0), (0.34, 0.12, 1.0)]
        nose = (0.0, -0.18); mouth = (0.0, -0.55); mw = 0.42
    else:
        eyes = [(0.12, 0.14, 0.78), (0.6, 0.14, 1.0)]
        nose = (0.98, -0.12); mouth = (0.6, -0.55); mw = 0.34
    if c.get('whiskers'):
        for sgn in ((-1, 1) if front else (1,)):
            bx = 0.72 * sgn if front else -0.02
            o += pen.blob(MM([L(bx - 0.18, -0.08), L(bx + 0.14, -0.12), L(bx + 0.2, -0.62), L(bx, -0.8), L(bx - 0.2, -0.45)]), PAPER, 5)
    er = R * 0.2
    for k, (ex, ey, esz) in enumerate(eyes):
        cx, cy = M(L(ex, ey))
        sdir = 1 if (not front and k == 1) or (front and k == 1) else -1
        if blink or br == 'squint':
            o += pen.stroke(MM([L(ex - 0.18 * esz, ey - 0.02), L(ex, ey - 0.06), L(ex + 0.18 * esz, ey - 0.02)]), 6 * ws, 2 * ws)
        else:
            rx, ry = er * esz * P['sc'] * 0.85, er * esz * P['sc'] * 1.15
            ew = 4.2 * ws
            o += f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx + ew)}" ry="{f(ry + ew)}" fill="{INK}"/><ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{PAPER}"/>'
            px = cx + look[0] * rx * 0.55 * (1 if P['dir'] > 0 or front else -1)
            py = cy - look[1] * ry * 0.5
            o += pen.dot(px, py, rx * 0.5)
        # brows: the acting
        bx0, bx1 = ex - 0.22 * esz, ex + 0.22 * esz
        inner_left = (front and k == 1) or (not front and k == 0)
        y_in, y_out = {'flat': (0.36, 0.36), 'angry': (0.24, 0.44), 'worried': (0.44, 0.3), 'up': (0.52, 0.5), 'squint': (0.26, 0.34)}[br]
        if front:
            yi, yo = (y_in, y_out)
            pa, pb = (L(bx0, ey + (yo if k == 0 else yi)), L(bx1, ey + (yi if k == 0 else yo)))
        else:
            pa, pb = (L(bx0, ey + y_out), L(bx1, ey + y_in))
            if k == 0:
                pa, pb = (L(bx0, ey + y_out - 0.02), L(bx1, ey + y_in))
        mid = add(((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2), hu, R * 0.05)
        o += pen.stroke(MM([pa, mid, pb]), 10 * ws * (1.15 if c['brows'] == PAPER else 1), 5 * ws, col=INK if c['brows'] != PAPER else INK, wm=1.15)
    if c.get('specs'):
        for (ex, ey, esz) in eyes:
            cx, cy = M(L(ex, ey))
            rr = er * esz * P['sc'] * 1.35
            o += f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rr)}" ry="{f(rr * 1.05)}" fill="none" stroke="{INK}" stroke-width="{f(3.2 * ws)}"/>'
        o += pen.stroke(MM([L(eyes[0][0] + 0.2, eyes[0][1] + 0.02), L(eyes[1][0] - 0.2, eyes[1][1] + 0.02)]), 3 * ws, 3 * ws, False)
    # nose
    nx, ny = nose
    if c['nose'] == 'bulb':
        npts = [L(nx - 0.12, ny + 0.2), L(nx + 0.22, ny + 0.05), L(nx + 0.24, ny - 0.18), L(nx - 0.05, ny - 0.24), L(nx - 0.2, ny - 0.1)] if not front else [L(-0.2, ny + 0.05), L(0, ny + 0.2), L(0.2, ny + 0.05), L(0.22, ny - 0.15), L(-0.22, ny - 0.15)]
    elif c['nose'] == 'long':
        npts = [L(nx - 0.15, ny + 0.32), L(nx + 0.34, ny - 0.12), L(nx + 0.28, ny - 0.24), L(nx - 0.1, ny - 0.2)] if not front else [L(-0.08, ny + 0.3), L(0.12, ny + 0.28), L(0.16, ny - 0.18), L(-0.16, ny - 0.2)]
    elif c['nose'] == 'hook':
        npts = [L(nx - 0.12, ny + 0.3), L(nx + 0.22, ny + 0.12), L(nx + 0.28, ny - 0.18), L(nx + 0.05, ny - 0.26), L(nx - 0.12, ny - 0.12)] if not front else [L(-0.1, ny + 0.3), L(0.12, ny + 0.25), L(0.18, ny - 0.18), L(-0.18, ny - 0.2)]
    else:
        npts = [L(nx - 0.1, ny + 0.1), L(nx + 0.12, ny + 0.02), L(nx + 0.08, ny - 0.14), L(nx - 0.12, ny - 0.1)] if not front else [L(-0.12, ny + 0.05), L(0.12, ny + 0.05), L(0.12, ny - 0.12), L(-0.12, ny - 0.12)]
    o += pen.blob(MM(npts), shade(SKIN, 1.04), 5)
    if c.get('freckles'):
        for (a, b) in ((0.25, -0.15), (0.38, -0.2), (0.3, -0.28)) if not front else ((-0.35, -0.2), (-0.45, -0.28), (0.35, -0.2), (0.45, -0.28)):
            o += pen.dot(*M(L(a, b)), 2.5 * ws, UMBER)
    # mouth shapes
    mx, my = mouth
    wv = mw
    if mo == 'shout':
        pts = [L(mx - wv, my + 0.08), L(mx, my + 0.14), L(mx + wv, my + 0.06), L(mx + wv * 0.7, my - 0.3), L(mx, my - 0.4), L(mx - wv * 0.7, my - 0.28)]
        o += pen.blob(MM(pts), INK, 4)
        o += pen.blob(MM([L(mx - wv * 0.45, my - 0.25), L(mx + wv * 0.45, my - 0.26), L(mx, my - 0.36)]), RED, 0, ink=False)
        o += pen.blob(MM([L(mx - wv * 0.7, my + 0.06), L(mx + wv * 0.7, my + 0.05), L(mx + wv * 0.6, my - 0.02), L(mx - wv * 0.6, my - 0.01)]), PAPER, 0, ink=False)
    elif mo == 'grit':
        pts = [L(mx - wv, my + 0.06), L(mx + wv, my + 0.06), L(mx + wv * 0.9, my - 0.16), L(mx - wv * 0.9, my - 0.16)]
        o += pen.blob(MM(pts), PAPER, 4.5)
        o += pen.stroke(MM([L(mx - wv * 0.9, my - 0.05), L(mx + wv * 0.9, my - 0.05)]), 3 * ws, 3 * ws, False)
        for k in (-0.45, 0, 0.45):
            o += pen.stroke(MM([L(mx + wv * k, my + 0.05), L(mx + wv * k, my - 0.15)]), 2.6 * ws, 2.6 * ws, False)
    elif mo == 'o':
        o += pen.blob(MM([L(mx - 0.1, my), L(mx, my + 0.08), L(mx + 0.1, my), L(mx + 0.08, my - 0.18), L(mx - 0.08, my - 0.18)]), INK, 3)
    elif mo == 'smile':
        o += pen.stroke(MM([L(mx - wv, my + 0.06), L(mx - wv * 0.3, my - 0.14), L(mx + wv * 0.3, my - 0.14), L(mx + wv, my + 0.08)]), 7 * ws, 3 * ws)
    elif mo == 'grin':
        pts = [L(mx - wv, my + 0.05), L(mx + wv, my + 0.06), L(mx + wv * 0.5, my - 0.26), L(mx - wv * 0.5, my - 0.25)]
        o += pen.blob(MM(pts), INK, 4)
        o += pen.blob(MM([L(mx - wv * 0.8, my + 0.03), L(mx + wv * 0.8, my + 0.04), L(mx + wv * 0.6, my - 0.07), L(mx - wv * 0.6, my - 0.07)]), PAPER, 0, ink=False)
    elif mo == 'frown':
        o += pen.stroke(MM([L(mx - wv, my - 0.12), L(mx - wv * 0.3, my + 0.02), L(mx + wv * 0.3, my + 0.02), L(mx + wv, my - 0.1)]), 7 * ws, 3 * ws)
    else:
        o += pen.stroke(MM([L(mx - wv * 0.8, my - 0.02), L(mx + wv * 0.8, my - 0.04)]), 6 * ws, 2.5 * ws)
    return o


def ball(pen, x, y, r, rot=0.0, shadow=None):
    """Old laced leather ball: panels, lace, highlight; spins via rot (degrees)."""
    o = ''
    if shadow:
        o += f'<ellipse cx="{f(shadow[0])}" cy="{f(shadow[1])}" rx="{f(r * 1.1)}" ry="{f(r * 0.25)}" fill="{INK}" opacity="0.3"/>'
    pts = [(x + r * math.cos(k * math.pi / 6), y + r * math.sin(k * math.pi / 6)) for k in range(12)]
    o += pen.blob(pts, UMBER, max(5, r * 0.09))
    a = math.radians(rot)
    def R(px, py):
        return (x + (px * math.cos(a) - py * math.sin(a)) * r, y + (px * math.sin(a) + py * math.cos(a)) * r)
    o += pen.blob([R(0.15, -0.75), R(0.6, -0.45), R(0.45, -0.25), R(0.1, -0.5)], SKIN, 0, ink=False, op=0.85)
    o += pen.stroke([R(-0.95, -0.1), R(-0.3, -0.25), R(0.4, -0.05), R(0.95, 0.15)], r * 0.1, r * 0.06)
    o += pen.stroke([R(-0.15, -0.95), R(-0.25, -0.2), R(-0.1, 0.5), R(0.05, 0.95)], r * 0.1, r * 0.06)
    for k in range(4):
        o += pen.stroke([R(-0.15 + k * 0.17, -0.55), R(-0.1 + k * 0.17, -0.3)], r * 0.07, r * 0.05, False, col=PAPER)
    return o
