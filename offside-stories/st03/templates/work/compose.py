"""ST-03 style templates: one contact-frame still per look, framed as it would sit in the 1080x1920 Reel
(torn-paper frame, KEANE / HAALAND name stickers + crests, recreation disclaimer, caption strip).
3D looks come from the hosted Blender renders in ../../3d/raw; 2D looks are drawn here with PIL.
Usage: python3 compose.py  (writes ../A-paper.png ... and the contact sheets)"""
import math, os, json, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
ST = '../..'; RAW = f'{ST}/3d/raw'; LAB = 'assets/img'; OUT = '..'
FONT_TW = f'{ST}/fonts/courier-700-normal.ttf'; FONT_POSTER = f'{ST}/fonts/league-400-normal.ttf'
CW, CH = 900, 1150                      # clip window inside the frame
FX, FY = 90, 170                        # clip window position in the 1080x1920 frame
RED, SKY, NAVY, YEL, PAPER, INK = '#DA291C', '#6CABDD', '#1C2C5B', '#FFE600', '#EFE8D8', '#1f1c1a'


def im(p): return Image.open(p).convert('RGBA')


def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


# ------------------------------------------------------------------ texture helpers
def grain(img, amt=10, seed=1):
    a = np.asarray(img.convert('RGB')).astype(np.int16)
    n = np.random.default_rng(seed).normal(0, amt, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))


def halftone(img, cell=7, mix=0.35, ang=45):
    """multiply an ink dot screen (dot size from darkness) over the image"""
    g = np.asarray(img.convert('L')).astype(np.float32) / 255
    h, w = g.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = math.radians(ang)
    u = (xx * math.cos(t) + yy * math.sin(t)) / cell; v = (-xx * math.sin(t) + yy * math.cos(t)) / cell
    d = np.sqrt((u - np.round(u)) ** 2 + (v - np.round(v)) ** 2)
    r = np.sqrt(np.clip(1 - g, 0, 1)) * 0.62
    dot = (d < r).astype(np.float32)
    a = np.asarray(img.convert('RGB')).astype(np.float32)
    out = a * (1 - mix * dot[..., None] * 0.85)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def desat(img, s=0.8):
    a = np.asarray(img.convert('RGB')).astype(np.float32); g = a.mean(2, keepdims=True)
    return Image.fromarray(np.clip(g + (a - g) * s, 0, 255).astype(np.uint8))


def torn_poly(x0, y0, x1, y1, step=14, amp=6, seed=3):
    r = random.Random(seed); pts = []
    for x in np.arange(x0, x1, step): pts.append((x, y0 + r.uniform(-amp, amp)))
    for y in np.arange(y0, y1, step): pts.append((x1 + r.uniform(-amp, amp), y))
    for x in np.arange(x1, x0, -step): pts.append((x, y1 + r.uniform(-amp, amp)))
    for y in np.arange(y1, y0, -step): pts.append((x0 + r.uniform(-amp, amp), y))
    return pts


def shadow_paste(base, piece, xy, off=(7, 10), blur=7, alpha=140):
    a = piece.split()[3]
    sh = Image.new('RGBA', piece.size, (0, 0, 0, 0)); sh.putalpha(a.point(lambda v: v * alpha // 255))
    pad = blur * 3
    big = Image.new('RGBA', (piece.width + 2 * pad, piece.height + 2 * pad), (0, 0, 0, 0)); big.paste(sh, (pad, pad))
    big = big.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(big, (int(xy[0] + off[0] - pad), int(xy[1] + off[1] - pad)))
    base.alpha_composite(piece, (int(xy[0]), int(xy[1])))


def sticker(base, name, cx, cy, rot=0, scale=1.0, folder=LAB):
    p = im(f'{folder}/{name}.png')
    if scale != 1: p = p.resize((round(p.width * scale), round(p.height * scale)), Image.LANCZOS)
    if rot: p = p.rotate(rot, Image.BICUBIC, expand=True)
    shadow_paste(base, p, (cx - p.width / 2, cy - p.height / 2))


# ------------------------------------------------------------------ the Reel frame around a clip
def frame(clip, out, names, knee=None, extra=None, frame_col=(241, 236, 224)):
    """clip: 900x1150 RGB(A). names: dict with clip-space anchor points for 'keane'/'haaland' stickers.
    knee: clip-space point for the RIGHT KNEE callout, or None if the look draws its own."""
    W, H = 1080, 1920
    board = Image.open(f'{ST}/assets/img/board.jpg').convert('RGBA').crop((40, 40, 40 + W, 40 + H))
    base = board.copy()
    # torn paper mount
    m = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    d.polygon(torn_poly(FX - 22, FY - 22, FX + CW + 22, FY + CH + 22, seed=5), fill=(*frame_col, 255))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.putalpha(m.split()[3].point(lambda v: v * 150 // 255))
    base.alpha_composite(ImageChops.offset(sh, 8, 12).filter(ImageFilter.GaussianBlur(8)))
    base.alpha_composite(m)
    c = clip.convert('RGBA').resize((CW, CH))
    cm = Image.new('L', (CW, CH), 0); ImageDraw.Draw(cm).polygon(torn_poly(0, 0, CW, CH, step=10, amp=3, seed=9), fill=255)
    base.paste(c, (FX, FY), cm)
    # labels: date on top edge, sources above it, disclaimer on bottom edge
    sticker(base, 'src', 540, 118, 0)
    for nm, key, crest, dx in (('nm_keane', 'keane', 'c_utd_s', -1), ('nm_haaland', 'haaland', 'c_city_s', 1)):
        if key not in names: continue
        x, y = names[key]; X, Y = FX + x, FY + y
        sticker(base, nm, X, Y, 3 * dx)
        cr = im(f'{ST}/assets/img/{crest}.png'); cr = cr.resize((round(cr.width * 0.55), round(cr.height * 0.55)), Image.LANCZOS)
        nw = im(f'{LAB}/{nm}.png').width
        cx_ = X + nw / 2 + 6 if X + nw / 2 + 6 + cr.width < 1050 else X - nw / 2 - 6 - cr.width
        shadow_paste(base, cr.rotate(-8 * dx, Image.BICUBIC, expand=True), (cx_ - 4, Y - cr.height / 2 - 4))
    if knee:
        if len(knee) == 4:                                          # label point + the knee it points at
            ImageDraw.Draw(base).line((FX + knee[0], FY + knee[1], FX + knee[2], FY + knee[3]), fill=(255, 230, 0), width=6)
            ImageDraw.Draw(base).ellipse((FX + knee[2] - 9, FY + knee[3] - 9, FX + knee[2] + 9, FY + knee[3] + 9), fill=(255, 230, 0))
        sticker(base, 'knee', FX + knee[0], FY + knee[1], -4)
    if extra: extra(base)
    sticker(base, 'date', 540, FY + CH - 44, -1.5)
    sticker(base, 'rec1', 540, FY + CH + 2, 1)
    sticker(base, 'rec2', 540, FY + CH + 44, -1)
    # caption strip exactly as the Reel draws it (Courier Prime 64 on cream, -1.2 deg, hard shadow)
    f = ImageFont.truetype(FONT_TW, 64); txt = "Keane caught Haaland's"
    tw = f.getlength(txt); bw, bh = int(tw + 60), 102
    cap = Image.new('RGBA', (bw + 12, bh + 12), (0, 0, 0, 0)); cd = ImageDraw.Draw(cap)
    cd.rectangle((6, 9, bw + 6, bh + 9), fill=(0, 0, 0, 115)); cd.rectangle((0, 0, bw, bh), fill=(241, 236, 224, 255))
    cd.text((30, 18), txt, font=f, fill=rgb(INK))
    cap = cap.rotate(1.2, Image.BICUBIC, expand=True)
    base.alpha_composite(cap, (int(540 - cap.width / 2), 1420))
    base = base.convert('RGB')
    assert True
    base.save(out); return base


# ------------------------------------------------------------------ 2D skeleton (side-on), shared by A / F / G / H2 / I
L = dict(torso=190, thigh=150, shin=150, ua=98, fa=98, head=40)
POSES = {
    # angles in degrees: limbs measured from straight-down, + = forward (toward the way the figure faces)
    'contact': dict(
        K=dict(lean=-20, head=10, thN=-6, knN=63, thF=74, knF=0, uaN=-50, elN=35, uaF=105, elF=20),
        H=dict(lean=-22, head=-5, thN=16, knN=10, thF=-14, knF=22, uaN=150, elN=25, uaF=-75, elF=25)),
    'run': dict(
        K=dict(lean=14, head=0, thN=38, knN=60, thF=-30, knF=55, uaN=-40, elN=70, uaF=45, elF=70),
        H=dict(lean=4, head=0, thN=12, knN=18, thF=-8, knF=25, uaN=-20, elN=30, uaF=20, elF=30)),
}


def vec(a, l, d, up=False):
    r = math.radians(a)
    return (d * math.sin(r) * l, (-1 if up else 1) * math.cos(r) * l)


def add(p, v): return (p[0] + v[0], p[1] + v[1])


def skeleton(hip, d, P, s=1.0):
    """returns joint positions for a figure facing d (+1 right, -1 left) at hip"""
    l = {k: v * s for k, v in L.items()}
    J = dict(hip=hip)
    J['neck'] = add(hip, vec(P['lean'], l['torso'], d, up=True))
    J['headc'] = add(J['neck'], vec(P['lean'] + P['head'], l['head'] * 1.25, d, up=True))
    sh = add(hip, vec(P['lean'], l['torso'] * 0.9, d, up=True)); J['sh'] = sh
    for side in 'NF':
        th = P['th' + side]; kn = add(hip, vec(th, l['thigh'], d)); J['kn' + side] = kn
        sa = th - P['kn' + side]; an = add(kn, vec(sa, l['shin'], d)); J['an' + side] = an
        J['toe' + side] = add(an, vec(sa + 90, 46 * s, d)); J['sa' + side] = sa
        ua = P['ua' + side]; el = add(sh, vec(ua, l['ua'], d)); J['el' + side] = el
        J['wr' + side] = add(el, vec(ua + P['el' + side], l['fa'], d))
    return J


def place(d, P, ref_joint, at, s=1.0):
    J = skeleton((0, 0), d, P, s); o = J[ref_joint]
    return skeleton((at[0] - o[0], at[1] - o[1]), d, P, s)


def contact_layout(s=1.0, hx=600, hy=560):
    H = skeleton((hx, hy), -1, POSES['contact']['H'], s)
    # red's far boot lands just in front of blue's near knee
    K = place(1, POSES['contact']['K'], 'toeF', (H['knN'][0] - 26 * s, H['knN'][1] + 6 * s), s)
    return K, H


def capsule(draw_poly, a, b, w):
    """polygon of a rounded limb from a to b with width w"""
    ax, ay = a; bx, by = b; dx, dy = bx - ax, by - ay; n = math.hypot(dx, dy) or 1
    nx, ny = -dy / n * w / 2, dx / n * w / 2; pts = []
    ang0 = math.atan2(ny, nx)
    for k in range(9): t = ang0 + math.pi * k / 8; pts.append((bx + math.cos(t) * w / 2, by + math.sin(t) * w / 2))
    for k in range(9): t = ang0 + math.pi + math.pi * k / 8; pts.append((ax + math.cos(t) * w / 2, ay + math.sin(t) * w / 2))
    return pts


def parts(J, s=1.0, shirt=RED):
    """list of (layer, kind, polygon or ellipse, colour key) far->near"""
    S = lambda v: v * s
    out = []
    out.append(('far', capsule(None, J['sh'], J['elF'], S(26)), 'shirt'))
    out.append(('far', capsule(None, J['elF'], J['wrF'], S(22)), 'skin'))
    out.append(('far', capsule(None, J['hip'], J['knF'], S(36)), 'skin'))
    out.append(('far', capsule(None, J['knF'], J['anF'], S(28)), 'sock'))
    out.append(('far', capsule(None, J['anF'], J['toeF'], S(22)), 'boot'))
    # torso: tapered quad hip -> shoulders
    hx, hy = J['hip']; nx, ny = J['sh']; dx, dy = nx - hx, ny - hy; n = math.hypot(dx, dy)
    px, py = -dy / n, dx / n
    tor = [(hx + px * S(34), hy + py * S(34)), (nx + px * S(44), ny + py * S(44)), (nx - px * S(44), ny - py * S(44)), (hx - px * S(34), hy - py * S(34))]
    out.append(('body', capsule(None, J['hip'], (hx + dx * 0.05, hy + dy * 0.05), S(78)), 'shorts'))
    out.append(('body', tor, 'shirt'))
    out.append(('body', capsule(None, J['sh'], J['neck'], S(22)), 'skin'))
    hcx, hcy = J['headc']
    out.append(('body', [(hcx + math.cos(t) * S(34), hcy + math.sin(t) * S(40)) for t in np.linspace(0, 2 * math.pi, 28)], 'skin'))
    out.append(('near', capsule(None, J['hip'], J['knN'], S(38)), 'skin'))
    out.append(('near', capsule(None, J['hip'], add(J['hip'], ((J['knN'][0] - hx) * .38, (J['knN'][1] - hy) * .38)), S(46)), 'shorts'))
    out.append(('near', capsule(None, J['knN'], J['anN'], S(30)), 'sock'))
    out.append(('near', capsule(None, J['anN'], J['toeN'], S(23)), 'boot'))
    out.append(('near', capsule(None, J['sh'], J['elN'], S(28)), 'shirt'))
    out.append(('near', capsule(None, J['elN'], J['wrN'], S(23)), 'skin'))
    return out


# ------------------------------------------------------------------ A: jointed paper cut-outs (collage)
def paper_piece(poly, colour, seed, tex=True):
    xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
    x0, y0 = int(min(xs)) - 4, int(min(ys)) - 4; w, h = int(max(xs)) - x0 + 8, int(max(ys)) - y0 + 8
    r = random.Random(seed)
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).polygon([(x - x0 + r.uniform(-1.4, 1.4), y - y0 + r.uniform(-1.4, 1.4)) for x, y in poly], fill=255)
    c = np.zeros((h, w, 3), np.float32) + np.array(rgb(colour), np.float32)
    if tex:
        n = np.random.default_rng(seed).normal(0, 1, (h // 3 + 2, w // 3 + 2))
        n = np.asarray(Image.fromarray(((n - n.min()) / (np.ptp(n) + 1e-6) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255
        c = c * (0.92 + 0.12 * n[..., None])
    p = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).convert('RGBA'); p.putalpha(m)
    return p, (x0, y0)


def draw_paper_fig(canvas, J, team, s=1.0, seed=0):
    col = dict(shirt=RED if team == 'K' else SKY, sock=RED if team == 'K' else SKY, skin='#E9E1CF', shorts='#F6F2E8', boot='#262321')
    for k, (layer, poly, key) in enumerate(parts(J, s)):
        c = col[key]
        if layer == 'far': c = '#%02x%02x%02x' % tuple(int(v * 0.78) for v in rgb(c))
        p, xy = paper_piece(poly, c, seed * 100 + k)
        shadow_paste(canvas, p, xy, off=(4, 6), blur=4, alpha=120)
    for j in ('hip', 'sh', 'knN', 'elN'):                      # brass split-pin at each near joint (paper puppet)
        x, y = J[j]; d = ImageDraw.Draw(canvas); d.ellipse((x - 6 * s, y - 6 * s, x + 6 * s, y + 6 * s), fill=(176, 141, 62), outline=(110, 85, 30))


def burst(canvas, cx, cy, r=70, n=12, fill='#FFFFFF', outline=INK, seed=2):
    rr = random.Random(seed); pts = []
    for k in range(2 * n):
        t = math.pi * k / n; R = r if k % 2 == 0 else r * 0.45
        R *= rr.uniform(0.85, 1.1); pts.append((cx + math.cos(t) * R, cy + math.sin(t) * R))
    p, xy = paper_piece(pts, fill, seed)
    shadow_paste(canvas, p, xy, off=(5, 7), blur=5)
    if outline: ImageDraw.Draw(canvas).line(pts + [pts[0]], fill=outline, width=3)


def look_A():
    c = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
    bg = Image.open(f'{ST}/assets/img/board.jpg').convert('RGBA').crop((1200, 300, 1200 + CW, 300 + CH)); c.alpha_composite(bg)
    news = im(f'{ST}/assets/img/news1.png'); c.alpha_composite(news.rotate(-3, expand=True).crop((0, 0, CW, min(CH, 600))), (0, 40))
    pitch, xy = paper_piece(torn_poly(-20, 0, CW + 20, 330, step=16, amp=7, seed=4), '#5E8F48', 7)
    shadow_paste(c, pitch, (xy[0], 760 + xy[1]))
    ImageDraw.Draw(c).line((0, 905, CW, 892), fill=(236, 232, 220), width=7)
    K, H = contact_layout(1.0, 590, 520)
    ball = im(f'{ST}/assets/img/ball.png').resize((70, 70), Image.LANCZOS); shadow_paste(c, ball, (770, 815))
    draw_paper_fig(c, H, 'H', seed=2); draw_paper_fig(c, K, 'K', seed=1)
    burst(c, H['knN'][0] - 8, H['knN'][1], r=62, seed=5)
    out = halftone(grain(c, 6), cell=6, mix=0.15)
    return out, dict(keane=(K['headc'][0] - 10, K['headc'][1] - 150), haaland=(H['headc'][0] + 20, H['headc'][1] - 150)), (H['knN'][0] + 130, H['knN'][1] + 150, H['knN'][0], H['knN'][1])


# ------------------------------------------------------------------ 3D looks: crop the 540x960 render to the clip window
CROP = (30, 128, 30 + 480, 128 + 613)
def r2c(x, y): return ((x - CROP[0]) * CW / (CROP[2] - CROP[0]), (y - CROP[1]) * CH / (CROP[3] - CROP[1]))


def from_render(path, look):
    r = Image.open(path).convert('RGB')
    r = r.crop(CROP).resize((CW, CH), Image.LANCZOS)    # same crop for every 3D look
    if look == 'B': r = grain(desat(r, 0.9), 5)
    if look == 'C': r = halftone(grain(desat(r, 0.85), 9), cell=6, mix=0.32)
    if look == 'D': r = grain(r, 3)
    if look == 'E': r = grain(r, 4)
    if look == 'H': r = grain(r, 3)
    return r


# ------------------------------------------------------------------ F: tactics board (chalk + magnets)
def chalk_line(d, a, b, col, w=7, seed=0, n=5):
    r = random.Random(seed)
    for k in range(n):
        j = lambda: r.uniform(-w * 0.35, w * 0.35)
        d.line((a[0] + j(), a[1] + j(), b[0] + j(), b[1] + j()), fill=(*rgb(col), r.randint(90, 170)), width=max(2, int(w * r.uniform(0.35, 0.6))))


def chalk_fig(c, J, col, seed=0):
    d = ImageDraw.Draw(c, 'RGBA')
    for a, b in (('hip', 'sh'), ('sh', 'neck'), ('hip', 'knN'), ('knN', 'anN'), ('anN', 'toeN'), ('hip', 'knF'), ('knF', 'anF'), ('anF', 'toeF'),
                 ('sh', 'elN'), ('elN', 'wrN'), ('sh', 'elF'), ('elF', 'wrF')):
        chalk_line(d, J[a], J[b], col, 11, seed + hash(a + b) % 997)
    x, y = J['headc']
    for k in range(5):
        rr = random.Random(seed + k); e = rr.uniform(-3, 3)
        d.ellipse((x - 33 + e, y - 38 + e, x + 33 + e, y + 38 - e), outline=(*rgb(col), 150), width=4)


def arrow(d, pts, col, seed=0, dash=False):
    for k in range(len(pts) - 1):
        a, b = pts[k], pts[k + 1]
        if dash and k % 2: continue
        chalk_line(d, a, b, col, 8, seed + k, 4)
    a, b = pts[-2], pts[-1]; ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (-1, 1): chalk_line(d, b, (b[0] - 34 * math.cos(ang + s * 0.5), b[1] - 34 * math.sin(ang + s * 0.5)), col, 8, seed + 50 + s, 4)


def look_F():
    g = np.random.default_rng(3).normal(0, 1, (CH, CW))
    base = np.zeros((CH, CW, 3)) + np.array([34, 64, 46]); base += g[..., None] * 5
    smudge = np.asarray(Image.fromarray(((np.random.default_rng(4).random((CH // 40, CW // 40))) * 255).astype(np.uint8)).resize((CW, CH), Image.BICUBIC)) / 255
    base += smudge[..., None] * 22
    c = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(c, 'RGBA')
    # chalk pitch markings
    chalk_line(d, (0, 930), (CW, 930), '#F2F2EA', 6, 1); chalk_line(d, (60, 930), (60, 1150), '#F2F2EA', 6, 2)
    d.arc((260, 860, 640, 1000), 180, 360, fill=(240, 240, 232, 120), width=4)
    K, H = contact_layout(0.92, 600, 540)
    # magnets at the start positions, chalk arrows for the run and the lunge
    for (x, y), col in (((90, 640), RED), ((830, 690), SKY)):
        d.ellipse((x - 44 + 5, y - 44 + 7, x + 44 + 5, y + 44 + 7), fill=(0, 0, 0, 90))
        d.ellipse((x - 44, y - 44, x + 44, y + 44), fill=rgb(col), outline=(250, 250, 245), width=5)
        d.ellipse((x - 26, y - 30, x - 6, y - 14), fill=(255, 255, 255, 110))
    arrow(d, [(130, 660), (190, 668), (250, 672), (300, 672)], '#F2F2EA', 3, dash=True)
    arrow(d, [(K['hip'][0] - 10, K['hip'][1] + 40), (K['toeF'][0] - 60, K['toeF'][1] + 10), (K['toeF'][0] - 10, K['toeF'][1] - 6)], '#FFE600', 7)
    chalk_fig(c, H, '#8CC4EE', 11); chalk_fig(c, K, '#F04A3E', 22)
    x, y = H['knN']; rr = random.Random(9); pts = []
    for k in range(20):
        t = math.pi * k / 10; R = (66 if k % 2 == 0 else 30) * rr.uniform(0.85, 1.1); pts.append((x - 6 + math.cos(t) * R, y + math.sin(t) * R))
    for k in range(3): d.line(pts + [pts[0]], fill=(255, 230, 0, 170), width=5)
    d.polygon(pts, fill=(255, 230, 0, 70))
    f = ImageFont.truetype(FONT_TW, 34)
    d.text((120, 590), 'RUN', font=f, fill=(240, 240, 232, 200)); d.text((K['toeF'][0] - 180, K['toeF'][1] + 40), 'LUNGE', font=f, fill=(255, 230, 0, 210))
    out = grain(c, 4)
    return out, dict(keane=(K['headc'][0] - 20, K['headc'][1] - 150), haaland=(H['headc'][0] + 20, H['headc'][1] - 150)), (H['knN'][0] + 130, H['knN'][1] + 150, H['knN'][0], H['knN'][1])


# ------------------------------------------------------------------ G: 3-panel newspaper strip (halftone ink, red/blue spot)
def ink_fig(c, J, spot, s=1.0):
    col = dict(shirt=spot, sock=spot, skin='#FFFFFF', shorts='#FFFFFF', boot='#111111')
    d = ImageDraw.Draw(c)
    for layer, poly, key in parts(J, s):
        cc = col[key]
        if layer == 'far' and key in ('skin', 'shorts'): cc = '#BDBDBD'
        d.polygon(poly, fill=rgb(cc), outline=(17, 17, 17), width=max(2, int(4 * s)))


def look_G():
    news = (236, 230, 214); c = Image.new('RGBA', (CW, CH), (*news, 255)); d = ImageDraw.Draw(c)
    ph = (CH - 4 * 22) // 3; panels = [(22, 22 + k * (ph + 22), CW - 22, 22 + k * (ph + 22) + ph) for k in range(3)]
    for k, (x0, y0, x1, y1) in enumerate(panels):
        p = Image.new('RGBA', (x1 - x0, y1 - y0), (*news, 255)); pd = ImageDraw.Draw(p)
        pd.rectangle((0, p.height * 0.72, p.width, p.height), fill=(200, 205, 190))       # pitch band (gets halftoned)
        if k == 0:
            Hh = skeleton((640, 150), -1, POSES['run']['H'], 0.5); Kk = skeleton((230, 150), 1, POSES['run']['K'], 0.5)
            ink_fig(p, Hh, SKY, 0.5); ink_fig(p, Kk, RED, 0.5)
            for k2 in range(4): pd.line((120 - k2 * 22, 110 + k2 * 18, 175 - k2 * 22, 110 + k2 * 18), fill=(17, 17, 17), width=4)  # speed lines
        if k == 1:
            K, H = contact_layout(0.5, 520, 150); ink_fig(p, H, SKY, 0.5); ink_fig(p, K, RED, 0.5)
            x, y = H['knN']; pts = [(x - 4 + math.cos(math.pi * i / 8) * (40 if i % 2 == 0 else 18), y + math.sin(math.pi * i / 8) * (40 if i % 2 == 0 else 18)) for i in range(16)]
            pd.polygon(pts, fill=(255, 230, 0), outline=(17, 17, 17), width=3)
            c2 = (K, H)
        if k == 2:
            rc = im(f'{ST}/assets/img/redcard.png'); rc = rc.resize((round(rc.width * 0.62), round(rc.height * 0.62)), Image.LANCZOS).rotate(-8, expand=True)
            x, y = p.width // 2, p.height // 2
            pts = [(x + math.cos(math.pi * i / 12) * (190 if i % 2 == 0 else 120), y + math.sin(math.pi * i / 12) * (150 if i % 2 == 0 else 95)) for i in range(24)]
            pd.polygon(pts, fill=(255, 230, 0), outline=(17, 17, 17), width=4)
        p = halftone(p, cell=5, mix=0.55).convert('RGBA')
        if k == 2: p.alpha_composite(rc, (int(p.width / 2 - rc.width / 2), int(p.height / 2 - rc.height / 2)))
        c.alpha_composite(p, (x0, y0)); d.rectangle((x0, y0, x1, y1), outline=(17, 17, 17), width=6)
        tag = im(f'{LAB}/p{k + 1}.png'); c.alpha_composite(tag, (x0 + 14, y0 + 12))
    K, H = c2
    oy = panels[1][1]
    return grain(c, 5), dict(keane=(150, oy + panels[1][3] - panels[1][1] - 52), haaland=(CW - 200, oy + panels[1][3] - panels[1][1] - 52)), None


# ------------------------------------------------------------------ I: 16-bit-style pixel art (original sprites, side-on)
def look_I():
    S = 6; w, h = CW // S, CH // S
    c = Image.new('RGBA', (w, h), (24, 26, 48, 255)); d = ImageDraw.Draw(c)
    for k in range(6): d.rectangle((0, 40 + k * 3, w, 41 + k * 3), fill=(38 + k * 4, 40 + k * 4, 70 + k * 3))     # stand rows
    for k in range(0, w, 6): d.rectangle((k, 52, k + 2, 54), fill=(180, 160, 90))                                  # crowd specks
    for k in range(9): d.rectangle((0, 120 + k * 9, w, 124 + k * 9), fill=(56, 132, 60) if k % 2 else (66, 148, 68))
    d.rectangle((0, 120, w, 192), outline=None); d.rectangle((0, 150, w, 151), fill=(240, 240, 232))
    K, H = contact_layout(0.165, 100, 93)
    pal = dict(shirt=None, sock=None, skin=(222, 214, 196), shorts=(245, 245, 240), boot=(20, 20, 20))
    for J, col in ((H, rgb(SKY)), (K, rgb(RED))):
        for layer, poly, key in parts(J, 0.165):
            cc = col if key in ('shirt', 'sock') else pal[key]
            if layer == 'far': cc = tuple(int(v * 0.72) for v in cc)
            d.polygon(poly, fill=cc)
    x, y = H['knN']; d.rectangle((x - 3, y - 3, x + 2, y + 2), fill=(255, 230, 0)); d.point([(x - 5, y), (x + 4, y), (x, y - 5), (x, y + 4)], fill=(255, 255, 255))
    d.ellipse((128, 145, 134, 151), fill=(250, 250, 250), outline=(20, 20, 20))
    c = c.convert('P', palette=Image.ADAPTIVE, colors=24).convert('RGBA').resize((CW, CH), Image.NEAREST)
    return c, dict(keane=(K['headc'][0] * S - 10, K['headc'][1] * S - 150), haaland=(H['headc'][0] * S + 20, H['headc'][1] * S - 150)), (H['knN'][0] * S + 130, H['knN'][1] * S + 150, H['knN'][0] * S, H['knN'][1] * S)


# ------------------------------------------------------------------ H 2D fallback: blueprint diagram
def look_H2():
    c = Image.new('RGBA', (CW, CH), (13, 27, 61, 255)); d = ImageDraw.Draw(c, 'RGBA')
    for x in range(0, CW, 45): d.line((x, 0, x, CH), fill=(120, 160, 220, 40), width=1)
    for y in range(0, CH, 45): d.line((0, y, CW, y), fill=(120, 160, 220, 40), width=1)
    d.line((0, 900, CW, 900), fill=(230, 238, 255, 200), width=3)
    K, H = contact_layout(1.0, 590, 520)
    for J in (H, K):
        for layer, poly, key in parts(J, 1.0):
            d.polygon(poly, outline=(235, 242, 255, 230 if layer != 'far' else 120), width=3)
    x, y = H['knN']
    for r_, a in ((56, 255), (64, 120)): d.ellipse((x - r_, y - r_, x + r_, y + r_), outline=(225, 30, 30, a), width=6)
    d.line((x + 50, y + 40, x + 160, y + 150), fill=(225, 30, 30, 255), width=4)
    return c, dict(keane=(K['headc'][0] - 10, K['headc'][1] - 150), haaland=(H['headc'][0] + 20, H['headc'][1] - 150)), (x + 200, y + 190, x + 140, y + 130)



# ------------------------------------------------------------------ D2: improved 3D toon (rebuilt scene, rev 3) + 2D kit layer
CROP2 = (30, 70, 30 + 480, 70 + 613)
def r2c2(x, y): return ((x - CROP2[0]) * CW / (CROP2[2] - CROP2[0]), (y - CROP2[1]) * CH / (CROP2[3] - CROP2[1]))


def puff(canvas, cx, cy, r, seed, col='#E6DCC6'):
    rr = random.Random(seed)
    pts = [(cx + math.cos(t) * r * rr.uniform(0.8, 1.1), cy + math.sin(t) * r * 0.72 * rr.uniform(0.8, 1.1)) for t in np.linspace(0, 2 * math.pi, 18)[:-1]]
    p, xy = paper_piece(pts, col, seed); shadow_paste(canvas, p, xy, off=(3, 5), blur=3, alpha=90)
    ImageDraw.Draw(canvas).line(pts + [pts[0]], fill=INK, width=2)


def look_D2():
    r = Image.open(f'{RAW}/D2.png').convert('RGB').crop(CROP2).resize((CW, CH), Image.LANCZOS)
    r = halftone(r, cell=6, mix=0.28)                       # dot screen lands in the toon shadow bands + dark stand
    c = grain(r, 4).convert('RGBA')
    # floodlight glows (screen-blended radial bloom)
    g = Image.new('RGB', (CW, CH), (0, 0, 0)); gd = ImageDraw.Draw(g)
    for x, y in (r2c2(95, 97), r2c2(255, 120)):
        for rad, a in ((150, 40), (95, 70), (55, 120)): gd.ellipse((x - rad, y - rad * 0.8, x + rad, y + rad * 0.8), fill=(a, a - 6, a - 24))
    c = ImageChops.screen(c.convert('RGB'), g.filter(ImageFilter.GaussianBlur(30))).convert('RGBA')
    d = ImageDraw.Draw(c, 'RGBA')
    # speed lines behind the red player's slide (2D, tilted with the dutch angle)
    rr = random.Random(11)
    for k in range(6):
        y0 = 735 + k * 24 + rr.uniform(-5, 5); x0 = 735 + rr.uniform(0, 40) + k * 6; L = rr.uniform(80, 140)
        for w, col in ((9, (31, 28, 26, 255)), (5, (241, 236, 224, 255))):
            d.line((x0, y0, x0 + L, y0 + L * 0.07), fill=col, width=w)
    # cut-paper dust burst where the slide meets the turf (not at the knee)
    for k, (x, y, rad) in enumerate(((655, 985, 20), (700, 972, 26), (748, 978, 22), (735, 945, 16), (790, 962, 18), (690, 940, 13))):
        puff(c, x, y, rad, 40 + k)
    # cut-paper star burst on the contact (offset up-left so the boot-to-knee touch stays visible)
    kx, ky = r2c2(200, 509)
    burst(c, kx - 58, ky - 40, r=64, n=11, fill='#FFE600', seed=6)
    burst(c, kx - 58, ky - 40, r=34, n=9, fill='#FFFFFF', outline=None, seed=7)
    names = dict(keane=(690, 455), haaland=(225, 245))
    return c, names, (kx - 165, ky + 175, kx, ky)


def d_vs_d2():
    f = ImageFont.truetype(FONT_POSTER, 58); f2 = ImageFont.truetype(FONT_TW, 28)
    tiles = [('D', f'{OUT}/D-3d-toon.png', 'BEFORE: old 3D toon'), ('D2', f'{OUT}/D2-3d-toon.png', 'AFTER: improved 3D toon'),
             ('raw', f'{RAW}/D2.png', 'D2 render, no overlays')]
    W = 40 + len(tiles) * 580; sh = Image.new('RGB', (W, 1120), (21, 19, 18)); d = ImageDraw.Draw(sh)
    for k, (L_, fn, t) in enumerate(tiles):
        x = 40 + k * 580
        sh.paste(Image.open(fn).convert('RGB').resize((540, 960), Image.LANCZOS), (x, 130))
        bw = 84 if len(L_) < 2 else 130
        d.rectangle((x, 30, x + bw, 114), fill=rgb(YEL) if L_ != 'raw' else (241, 236, 224)); d.text((x + bw / 2, 74), L_, font=f, fill=rgb(INK), anchor='mm')
        d.text((x + bw + 18, 74), t, font=f2, fill=(241, 236, 224), anchor='lm')
    sh.save(f'{OUT}/D-vs-D2.png')

def sheets():
    """two contact sheets, every tile 540x960, labelled"""
    looks = [('A', 'A-paper', '2D paper cut-out'), ('B', 'B-3d-clean', '3D clean'), ('C', 'C-3d-papercraft', '3D papercraft'),
             ('D', 'D-3d-toon', '3D toon'), ('E', 'E-3d-tabletop', '3D tabletop'), ('F', 'F-tactics-board', '2D tactics board'),
             ('G', 'G-newsprint-strip', '2D newsprint strip'), ('H', 'H-3d-xray-blueprint', '3D blueprint'), ('I', 'I-pixel', '2D pixel')]
    f = ImageFont.truetype(FONT_POSTER, 64); f2 = ImageFont.truetype(FONT_TW, 30)
    for n, grp in ((1, looks[:5]), (2, looks[5:])):
        W = 40 + len(grp) * 580; sh = Image.new('RGB', (W, 1120), (21, 19, 18)); d = ImageDraw.Draw(sh)
        for k, (L_, fn, t) in enumerate(grp):
            x = 40 + k * 580
            if not os.path.exists(f'{OUT}/{fn}.png'): continue
            sh.paste(Image.open(f'{OUT}/{fn}.png').convert('RGB').resize((540, 960), Image.LANCZOS), (x, 130))
            d.rectangle((x, 30, x + 84, 114), fill=rgb(YEL)); d.text((x + 42, 74), L_, font=f, fill=rgb(INK), anchor='mm')
            d.text((x + 104, 74), t, font=f2, fill=(241, 236, 224), anchor='lm')
        sh.save(f'{OUT}/contact-sheet{"" if n == 1 else "-2"}.png')


# ------------------------------------------------------------------ build
if __name__ == '__main__':
    import sys
    want = sys.argv[1:] or ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']
    R3 = dict(B='B-3d-clean', C='C-3d-papercraft', D='D-3d-toon', E='E-3d-tabletop', H='H-3d-xray-blueprint')
    # name-sticker anchors for the shared 3D camera (clip space, from the render crop)
    N3 = dict(keane=r2c(440, 170), haaland=r2c(100, 160))
    kx, ky = r2c(192, 540); K3 = (kx + 60, ky + 250, kx, ky)
    for k in want:
        if k == 'A': clip, nm, kn = look_A(); frame(clip, f'{OUT}/A-paper.png', nm, kn)
        elif k == 'F': clip, nm, kn = look_F(); frame(clip, f'{OUT}/F-tactics-board.png', nm, kn)
        elif k == 'G': clip, nm, kn = look_G(); frame(clip, f'{OUT}/G-newsprint-strip.png', nm, kn)
        elif k == 'I': clip, nm, kn = look_I(); frame(clip, f'{OUT}/I-pixel.png', nm, kn)
        elif k == 'D2': clip, nm, kn = look_D2(); frame(clip, f'{OUT}/D2-3d-toon.png', nm, kn); d_vs_d2()
        elif k in R3:
            p = f'{RAW}/{k}.png'
            if not os.path.exists(p):
                if k == 'H': clip, nm, kn = look_H2(); frame(clip, f'{OUT}/H-3d-xray-blueprint.png', nm, kn); print('H from 2D fallback')
                continue
            cfg = json.load(open('anchors.json')).get(k, {}) if os.path.exists('anchors.json') else {}
            clip = from_render(p, k)
            if k == 'H':                                             # bolder red ring on the right knee (diagram, not anatomy)
                dd = ImageDraw.Draw(clip); rx, ry = r2c(192, 540)
                for rr_ in (62, 70): dd.ellipse((rx - rr_, ry - rr_, rx + rr_, ry + rr_), outline=(235, 35, 35), width=7)
            frame(clip, f'{OUT}/{R3[k]}.png', {kk: tuple(v) for kk, v in cfg.get('names', N3).items()}, tuple(cfg.get('knee', K3)) if cfg.get('knee', 1) else None)
        print('done', k)
    if any(k != 'D2' for k in want): sheets()

