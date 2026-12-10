"""D2 tackle animation: 2D kit layer over the rev-5 Blender frames (anim/raw/fNNN.png, 540x960).
Writes anim/comp/cNNN.png (1080x1920) for every raw frame present.
Usage: python3 compose_anim.py"""
import os, sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, '..', 'templates', 'work')
sys.path.insert(0, WORK)
import compose as C                       # noqa: E402  (chdirs into templates/work; asset paths below are relative to it)

RAW = os.path.join(HERE, 'anim', 'raw'); OUTD = os.path.join(HERE, 'anim', 'comp')
os.makedirs(OUTD, exist_ok=True)
CW, CH, FX, FY = C.CW, C.CH, C.FX, C.FY
CROP = (30, 178, 510, 791)                # render px -> 900x1150 clip window
SX = CW / (CROP[2] - CROP[0]); SY = CH / (CROP[3] - CROP[1])
def r2c(p): return ((p[0] - CROP[0]) * SX, (p[1] - CROP[1]) * SY)
FC = 32

# --- projected anchors from the rev-5 build (render px)
H_head = [(214.6,359.6),(223,361.5),(229.1,359.9),(233.4,354.7),(235.8,354),(236.7,357.3),(236.8,352.8),(236.1,348.5),(235.1,348.9),(234.5,351.8),
          (235.4,344.2),(236.6,340.2),(237.1,341.2),(235.8,340.8),(231.1,334.1),(220.1,332.9),(200.6,337.6),(172.4,336.9),(137.9,335),(103.3,339.2),
          (77.5,349.1),(69.7,354.1),(80.2,365.5),(99.1,379.9),(113.4,388.2),(120.1,383.8),(123.5,377.3),(127.1,371.6),(132.2,361.9),(140.2,348.7),
          (152,339.3),(168,331),(187.6,321.7),(189.3,316.8),(191.7,310.4),(190.4,307.5),(188.7,311.7),(185.9,326.3),(181.7,353.5),(176.9,379.2),
          (172.1,398.6),(167.4,419.3),(163.7,439.4),(161.7,456.5),(162.3,467.9),(166.4,471),(172,469.8),(176.3,470),(179.8,471.1),(182.8,472.7),
          (185.6,474.6),(188.4,475),(191.1,475),(193.6,475.2),(195.7,475.3),(197.2,475.4)]
K_head = {20:(1156,247.4),21:(849.8,389.3),22:(651.4,474.2),23:(524.2,488.6),24:(453.9,485),25:(423.3,484.3),26:(411.9,485.6),27:(408.2,488),
          28:(407.2,490.5),29:(406.7,492.9),30:(406.1,495),31:(405.8,496.9),32:(406,498.5),33:(405.1,498.2),34:(403.1,496.6),35:(400.5,492.7),
          36:(397.9,486.1),37:(396.1,476.6),38:(395.9,464.7),39:(397.6,451.3),40:(401,437.5),41:(406.1,424.7),42:(412.4,414.2),43:(418.7,406.2),
          44:(423.8,400.8),45:(426.9,397.2),46:(428.1,395),47:(427.7,393.4),48:(426.4,392.2),49:(424.5,391.1),50:(422.4,390.1),51:(420.2,389.4),
          52:(417.9,388.7),53:(415.3,388.3),54:(412.5,387.9),55:(409.1,387.6)}
K_hip = {20:(1089.5,518.6),21:(760.2,587.7),22:(561.5,616.9),23:(449.9,601),24:(393.5,586.3),25:(366.9,584),26:(353.3,588.2),27:(344.9,595.4),
         28:(338.3,604.3),29:(332.3,613.9),30:(326.4,623.1),31:(321,630.5),32:(316.8,635.6),33:(313.7,637.6),34:(309.9,635.7),35:(305.8,629.7),36:(302.1,619.7)}
H_knee = {32:(141.7,551.8),33:(140.7,554.2),34:(138.2,552.6),35:(131.2,549.5),36:(124.1,546.5),37:(117.6,545),38:(113,545.7),39:(111.4,537.8),
          40:(113.1,520.9),41:(117.6,504.7),42:(124.1,491.1),43:(131.6,481),44:(138.6,474.4),45:(144.1,470.8),46:(148,469),47:(151.1,467.9),
          48:(153.5,467.1),49:(155.6,466.4),50:(157.6,465.9),51:(159.6,464.2),52:(161.5,462.5),53:(163.2,461.2),54:(164.6,460.4),55:(165.7,460)}
K_SOLE_FC = (146.5, 552.6)


def smooth(seq, w=2):
    out = []
    for i in range(len(seq)):
        a = seq[max(0, i - w): i + w + 1]
        out.append((sum(p[0] for p in a) / len(a), sum(p[1] for p in a) / len(a)))
    return out


HS = smooth([r2c(p) for p in H_head], 2)
kf = sorted(K_head); KS = dict(zip(kf, smooth([r2c(K_head[f]) for f in kf], 2)))


def clampxy(x, y, half_w, top=70, bottom=CH - 160):
    return (min(max(x, half_w + 12), CW - half_w - 12), min(max(y, top), bottom))


# --- static frame pieces (board + torn mount + mask), built once
W, H = 1080, 1920
board = Image.open(f'{C.ST}/assets/img/board.jpg').convert('RGBA').crop((40, 40, 40 + W, 40 + H))
BASE = board.copy()
m = Image.new('RGBA', (W, H), (0, 0, 0, 0))
ImageDraw.Draw(m).polygon(C.torn_poly(FX - 22, FY - 22, FX + CW + 22, FY + CH + 22, seed=5), fill=(241, 236, 224, 255))
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.putalpha(m.split()[3].point(lambda v: v * 150 // 255))
BASE.alpha_composite(ImageChops.offset(sh, 8, 12).filter(ImageFilter.GaussianBlur(8))); BASE.alpha_composite(m)
CM = Image.new('L', (CW, CH), 0); ImageDraw.Draw(CM).polygon(C.torn_poly(0, 0, CW, CH, step=10, amp=3, seed=9), fill=255)
TOP = Image.new('RGBA', (W, H), (0, 0, 0, 0))            # stickers that sit on every frame
C.sticker(TOP, 'src', 540, 118, 0)
C.sticker(TOP, 'date', 540, FY + CH - 44, -1.5)
C.sticker(TOP, 'rec1', 540, FY + CH + 2, 1)
C.sticker(TOP, 'rec2', 540, FY + CH + 44, -1)
NMW = {k: C.im(f'{C.LAB}/{k}.png').width for k in ('nm_keane', 'nm_haaland')}


def name_sticker(base, nm, crest, X, Y, dx, scale=1.0):
    C.sticker(base, nm, X, Y, 3 * dx, scale)
    cr = C.im(f'{C.ST}/assets/img/{crest}.png'); cr = cr.resize((round(cr.width * 0.55 * scale), round(cr.height * 0.55 * scale)), Image.LANCZOS)
    nw = NMW[nm] * scale
    cx_ = X + nw / 2 + 6 if X + nw / 2 + 6 + cr.width < 1050 else X - nw / 2 - 6 - cr.width
    C.shadow_paste(base, cr.rotate(-8 * dx, Image.BICUBIC, expand=True), (cx_ - 4, Y - cr.height / 2 - 4))


def pop(t):
    """sticker pop-in scale for t frames after appearing"""
    return (0.55, 1.12, 0.97, 1.0)[t] if t < 4 else 1.0


def dust_layer(f):
    """cut-paper dust kicked up where the slide meets the turf; each puff lives 7 frames"""
    lay = Image.new('RGBA', (CW, CH), (0, 0, 0, 0)); any_ = False
    for s in range(23, 36, 2):
        age = f - s
        if not (0 <= age < 7) or s not in K_hip: continue
        hx, hy = r2c(K_hip[s]); rr = random.Random(100 + s)
        for j in range(2):
            px = hx + 40 + j * 45 + rr.uniform(-10, 10) + age * 6
            py = hy + 55 - age * 5 - j * 8
            rad = (14 + 6 * j) * (0.6 + 0.12 * age)
            p = Image.new('RGBA', (CW, CH), (0, 0, 0, 0)); C.puff(p, px, py, rad, 40 + s * 3 + j)
            a = max(0.0, 1 - age / 7) ** 0.8
            p.putalpha(p.split()[3].point(lambda v, a=a: int(v * a)))
            lay.alpha_composite(p); any_ = True
    return lay if any_ else None


def speed_lines(d, f):
    if not (21 <= f <= 36) or f not in K_hip: return
    fade = 1.0 if f <= FC else max(0.0, 1 - (f - FC) / 4)
    if fade <= 0: return
    hx, hy = r2c(K_hip[f])
    prev = r2c(K_hip[f - 1]) if f - 1 in K_hip else (hx + 300, hy)
    spd = math.hypot(hx - prev[0], hy - prev[1])
    L = min(260, 60 + 0.9 * spd) * fade
    rr = random.Random(11 + f)
    for k in range(6):
        y0 = hy - 30 + k * 24 + rr.uniform(-5, 5); x0 = hx + 70 + rr.uniform(0, 40) + k * 8
        if x0 > CW - 10: continue
        Lk = L * rr.uniform(0.6, 1.0)
        for w, col in ((9, (31, 28, 26, int(255 * fade))), (5, (241, 236, 224, int(255 * fade)))):
            d.line((x0, y0, min(CW - 6, x0 + Lk), y0 + Lk * 0.07), fill=col, width=w)


def comp(f, t=None):
    """f: raw frame; t: overlay clock in sequence frames since the first contact frame (None = f - FC)"""
    if t is None: t = f - FC
    r = Image.open(os.path.join(RAW, f'f{f:03d}.png')).convert('RGB').crop(CROP).resize((CW, CH), Image.LANCZOS)
    r = C.halftone(r, cell=6, mix=0.28)
    c = C.grain(r, 4, seed=f).convert('RGBA')
    speed_lines(ImageDraw.Draw(c, 'RGBA'), f)
    dl = dust_layer(f)
    if dl: c.alpha_composite(dl)
    # impact star: pops on the contact frame, holds, fades
    if 0 <= t < 13:
        kx, ky = r2c(K_SOLE_FC)
        s = (0.75, 1.18, 1.0)[t] if t < 3 else 1.0
        a = 1.0 if t < 9 else (13 - t) / 5
        st = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
        C.burst(st, kx - 58, ky - 40, r=int(64 * s), n=11, fill='#FFE600', seed=6)
        C.burst(st, kx - 58, ky - 40, r=int(34 * s), n=9, fill='#FFFFFF', outline=None, seed=7)
        st.putalpha(st.split()[3].point(lambda v: int(v * a)))
        c.alpha_composite(st)
    base = BASE.copy(); base.paste(c, (FX, FY), CM)
    # name stickers anchored above the heads
    hx, hy = HS[f]; hw = NMW['nm_haaland'] / 2
    lift = 120 + 70 * min(1.0, max(0.0, (f - 36) / 8))       # rise clear of the body as he goes down
    x, y = clampxy(hx + 30, hy - lift, hw + 40)
    name_sticker(base, 'nm_haaland', 'c_city_s', FX + x, FY + y, 1)
    if f >= 23 and f in KS:
        kx_, ky_ = KS[f]; kw = NMW['nm_keane'] / 2
        x, y = clampxy(kx_ + 20, ky_ - 135, kw + 40)
        name_sticker(base, 'nm_keane', 'c_utd_s', FX + x, FY + y, -1, pop(f - 23))
    # RIGHT KNEE callout from the contact frame, pointer tracks the knee
    if t >= 0 and f in H_knee:
        nx, ny = r2c(H_knee[f]); lx, ly = 300, 1005
        dd = ImageDraw.Draw(base)
        dd.line((FX + lx, FY + ly, FX + nx, FY + ny), fill=(255, 230, 0), width=6)
        dd.ellipse((FX + nx - 9, FY + ny - 9, FX + nx + 9, FY + ny + 9), fill=(255, 230, 0))
        C.sticker(base, 'knee', FX + lx, FY + ly, -4, pop(min(max(t - 1, 0), 3)) if t >= 1 else 0.55)
    base.alpha_composite(TOP)
    return base.convert('RGB')


# playback order at 12 fps: hold the opening frame, run-in + slide, hold the contact, then the fall up to f50
SEQ = [0] * 5 + list(range(1, FC)) + [FC] * 5 + list(range(FC + 1, 51))
I_FC = SEQ.index(FC)

if __name__ == '__main__':
    SEQD = os.path.join(HERE, 'anim', 'seq'); os.makedirs(SEQD, exist_ok=True)
    only = set(int(a) for a in sys.argv[1:])
    for i, f in enumerate(SEQ):
        if only and i not in only: continue
        comp(f, i - I_FC).save(os.path.join(SEQD, f's{i:03d}.png'))
    print('sequence frames', len(SEQ), 'contact at index', I_FC)
