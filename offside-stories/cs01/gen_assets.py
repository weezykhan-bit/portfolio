"""Collage-style sample assets: every piece is drawn by code (claude-drawing newscollage lib) and exported
as its own transparent PNG so HyperFrames can animate the pieces separately."""
import os, sys, json
F = '/tmp/claude-0/-home-user-portfolio/985a9209-4182-5f1c-b421-d15f474577d6/scratchpad/fonts'
if os.path.isdir('fonts'): F = 'fonts'
os.environ['INKPAINT_FONT_POSTER'] = F + '/league-400-normal.ttf'
os.environ['INKPAINT_FONT_TYPEWRITER'] = F + '/courier-700-normal.ttf'
os.environ['INKPAINT_FONT_TYPEWRITER_BOLD'] = F + '/courier-700-normal.ttf'
os.environ['INKPAINT_FONT_DIDONE'] = F + '/garamond-800-normal.ttf'
sys.path.insert(0, '/home/user/portfolio/.claude/skills/claude-drawing/lib')
import numpy as np
from PIL import Image
import newscollage as N
from newscollage import NewsCollage, Photo, Sheet, INK, PAPER, NEWS, BLACK, poly_mask, lines_mask, text_width, font

OUT = 'assets/img'
os.makedirs(OUT, exist_ok=True)
RED, YEL, CREAM = '#E10600', '#FFE600', '#F5F5F0'
nc = NewsCollage(3240, 1920, seed=7)
M = {}


def export(s, name):
    a = np.clip(s.mask, 0, 1)
    rgba = np.dstack([np.clip(s.rgb, 0, 1), a])
    Image.fromarray((rgba * 255).astype(np.uint8), 'RGBA').save(f'{OUT}/{name}.png')
    M[name] = [s.w, s.h]
    return s


def label(name, text, size, face='typewriter_bold', fg=INK, bg=PAPER, block=None, pad=(0.5, 0.36), tear=''):
    tw = text_width(text, size, face)
    capH = -font(face, size).getbbox('H', anchor='ls')[1]
    w, h = tw + 2 * size * pad[0], capH + 2 * size * pad[1] + size * 0.15
    s = Sheet(w, h, bg, nc._seed(), N.PAPER_CORE, 'label')
    m = s.text_mask(text, s.w / 2, s.h / 2 + capH / 2 - size * 0.02, size, face, 'ms')
    if block is not None: s.block(0, 0, s.w, s.h, block, minus=m if fg == 'knock' else None)
    if fg != 'knock': s.ink(m, fg, 0.95)
    if tear: s.tear(tear, depth=size * 0.12, rim=size * 0.1)
    s.cut_rect(1.0, 2.2)
    return export(s, name)


CL = [(PAPER, None, INK, ''), (PAPER, RED, 'knock', ''), (PAPER, BLACK, 'knock', ''), (NEWS, None, INK, 'text'),
      (YEL, None, INK, ''), (PAPER, None, RED, ''), (NEWS, None, INK, 'tint')]
FACES = ['poster', 'didone', 'typewriter_bold', 'poster', 'slab', 'poster', 'grotesk']


def ransom(name, text, size, seed):
    r = np.random.default_rng(seed)
    pos, out, last = 0.0, [], -1
    for ch in text:
        if ch == ' ': pos += size * 0.34; continue
        k = int(r.integers(len(CL)))
        while k == last: k = int(r.integers(len(CL)))
        last = k
        face = FACES[int(r.integers(len(FACES)))]
        sz = size * r.uniform(0.9, 1.12) * (1.18 if face == 'poster' else 0.92 if face == 'typewriter_bold' else 1.0)
        s = nc.clipping(ch, sz, face, *CL[k])
        nm = f'{name}_{len(out)}'
        export(s, nm)
        out.append(dict(img=nm, x=round(pos), y=round(r.uniform(-0.06, 0.06) * size - s.h / 2), w=s.w, h=s.h,
                        rot=round(float(r.uniform(-6, 6)), 1)))
        pos += s.w * 0.97 + 0.03 * size
    M[name] = dict(letters=out, width=round(pos))


# ---------------------------------------------------------------- board (dark, so the channel still looks like itself)
nc.board(colour='#1d1b19', fibres=0.55)
nc.composite(vignette=0.0, grain=0.025).save(f'{OUT}/board.jpg', quality=90)


# ---------------------------------------------------------------- the football, photographed and printed as a halftone
def football(S=620, R=262):
    P = Photo(S, S, seed=3, backdrop=(0.97, 0.86), lift=30)
    c = S / 2
    P.dome(c, c, R, R, height=R * 0.9, albedo=0.97, metal=0.0, gloss=0.35)
    phi = (1 + 5 ** 0.5) / 2
    V = []
    for a in (-1, 1):
        for b in (-1, 1):
            V += [(0, a, b * phi), (a, b * phi, 0), (a * phi, 0, b)]
    V = np.array(V, float); V /= np.linalg.norm(V, axis=1)[:, None]
    ax, ay = np.deg2rad(24), np.deg2rad(-17)
    Rx = np.array([[1, 0, 0], [0, np.cos(ax), -np.sin(ax)], [0, np.sin(ax), np.cos(ax)]])
    Ry = np.array([[np.cos(ay), 0, np.sin(ay)], [0, 1, 0], [-np.sin(ay), 0, np.cos(ay)]])
    V = V @ (Rx @ Ry).T
    ang = 0.3505

    def corner(i, j):
        t = V[j] - V[i] * (V[i] @ V[j]); t /= np.linalg.norm(t)
        return V[i] * np.cos(ang) + t * np.sin(ang)

    nb = {i: [j for j in range(12) if j != i and V[i] @ V[j] > 0.4] for i in range(12)}
    proj = lambda p: (c + p[0] * R * 0.985, c + p[1] * R * 0.985)
    seams = []
    for i in range(12):
        e1 = np.cross(V[i], [0.3, 0.5, 0.8]); e1 /= np.linalg.norm(e1); e2 = np.cross(V[i], e1)
        js = sorted(nb[i], key=lambda j: np.arctan2(V[j] @ e2, V[j] @ e1))
        cs = [corner(i, j) for j in js]
        if V[i][2] > -0.15:
            pts = []
            for k in range(5):
                a, b = cs[k], cs[(k + 1) % 5]
                for u in np.linspace(0, 1, 5, endpoint=False):
                    p = a * (1 - u) + b * u; p /= np.linalg.norm(p)
                    if p[2] > -0.02: pts.append(proj(p))
            if len(pts) >= 3: P.mark(poly_mask(S, S, pts), 0.07)
        for j in js:
            if j > i:
                a, b = corner(i, j), corner(j, i)
                path = []
                for u in np.linspace(0, 1, 7):
                    p = a * (1 - u) + b * u; p /= np.linalg.norm(p)
                    if p[2] > 0.0: path.append(proj(p))
                if len(path) >= 2: seams.append(path)
    P.lines(seams, 4.5, 0.2)
    return P


s = nc.print_photo(football(), cell=7.0, contrast=1.2)
s.cutout(margin=13)
export(s, 'ball')


# ---------------------------------------------------------------- coloured paper discs
def disc(name, r, colour):
    rr = np.random.default_rng(nc._seed())
    s = Sheet(2 * r + 14, 2 * r + 14, colour, nc._seed(), None, 'colour')
    n = max(16, int(2 * np.pi * r / 34))
    th = np.sort((np.arange(n) + rr.uniform(-0.3, 0.3, n)) / n * 2 * np.pi)
    rad = r + rr.normal(0, 1.4, n)
    s.cut(list(zip(r + 7 + np.cos(th) * rad, r + 7 + np.sin(th) * rad)))
    export(s, name)


disc('disc_red', 350, RED)
disc('disc_yel', 150, YEL)

# ---------------------------------------------------------------- lettering
ransom('w_most', 'MOST', 150, 11)
ransom('w_transfers', 'TRANSFERS', 124, 12)
ransom('w_cost', 'COST', 170, 13)
ransom('w_nothing', 'NOTHING', 150, 15)
ransom('w_hadafee', 'HAD A FEE', 120, 16)

# price tag + rubber stamp
s = Sheet(330, 250, PAPER, nc._seed(), N.PAPER_CORE)
s.text('TRANSFER FEE', 165, 52, 30, 'typewriter_bold', INK, 'ms')
s.rule(26, 68, 304, 68, 2.0)
s.text('0', 165, 222, 200, 'poster', INK, 'ms')
s.cut([(4, 40), (44, 4), (326, 4), (326, 246), (4, 246)])
export(s, 'tag')


def stamp(name, text, size, w, h, colour=RED):
    s = Sheet(w, h, '#ffffff', nc._seed())
    m = s.text_mask(text, w / 2, h / 2 + size * 0.36, size, 'poster', 'ms')

    def frame(i, t): return s.rect(i, i, w - i, h - i) * (1 - s.rect(i + t, i + t, w - i - t, h - i - t))
    m = np.clip(m + frame(6, 7) + frame(19, 3), 0, 1)
    worn = np.clip(0.55 + 0.9 * N.noise2d(h, w, 26, 3, nc._seed()), 0, 1)
    a = np.clip(m * worn, 0, 1) * 0.92
    rgba = np.dstack([np.ones((h, w, 3)) * N._c(colour), a])
    Image.fromarray((rgba * 255).astype(np.uint8), 'RGBA').save(f'{OUT}/{name}.png'); M[name] = [w, h]


stamp('stamp_free', 'FREE', 150, 400, 190)

# ---------------------------------------------------------------- station 2: fifty moves, nine with a fee
for i in range(6):
    s = Sheet(86, 112, PAPER if i % 2 else NEWS, nc._seed(), N.PAPER_CORE)
    s.text('MOVE', 43, 30, 19, 'typewriter_bold', INK, 'ms', alpha=0.8)
    s.rule(12, 40, 74, 40, 1.4)
    s.text('0', 43, 96, 62, 'poster', INK, 'ms', alpha=0.85)
    s.cut_rect(1.5, 3.0, snip=0.3); export(s, f'tk{i}')
for i in range(3):
    s = Sheet(86, 112, YEL, nc._seed(), N.PAPER_CORE)
    s.text('FEE', 43, 76, 62, 'poster', INK, 'ms')
    s.rule(12, 88, 74, 88, 2.2)
    s.cut_rect(1.5, 3.0, snip=0.3); export(s, f'tf{i}')
label('n18', '18%', 330, 'poster', INK, YEL, pad=(0.22, 0.14))
label('l_2025', 'INTERNATIONAL TRANSFERS, 2025', 38, 'typewriter_bold')
label('l_src', 'SOURCE: FIFA GLOBAL TRANSFER REPORT 2025', 26, 'typewriter_bold')
s = nc.newsprint(1000, 520, columns=5, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('rb', depth=14, rim=9); export(s, 'news1')
s = nc.newsprint(760, 900, columns=4, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('lb', depth=14, rim=9); export(s, 'news2')


# ---------------------------------------------------------------- station 3: the cheque
def cheque():
    w, h = 700, 330
    s = Sheet(w, h, '#dfe9d3', nc._seed(), N.PAPER_CORE)
    xs = np.linspace(20, w - 20, 160)
    waves = [[(x, 60 + k * 26 + 9 * np.sin(x / 23 + k)) for x in xs] for k in range(9)]
    s.ink(lines_mask(h, w, waves, 1.3), '#2f7d4f', 0.32)
    for i, t in ((8, 5), (20, 1.6)):
        s.ink(s.rect(i, i, w - i, h - i) * (1 - s.rect(i + t, i + t, w - i - t, h - i - t)), '#1f5d3a', 0.85)
    s.text('TRANSFER FEE', w / 2, 178, 150, 'poster', '#17402a', 'ms')
    s.text('PAY TO:', 44, 262, 30, 'typewriter_bold', INK, 'ls')
    s.rule(190, 266, w - 44, 266, 2.0)
    s.text('No. 0018', w - 44, 56, 24, 'typewriter_bold', INK, 'rs', alpha=0.8)
    s.cut_rect(1.5, 2.5)
    return s


export(cheque(), 'cheque')
label('l_buying', 'BUYING CLUB', 70, 'poster', INK, PAPER, pad=(0.45, 0.3))
label('l_sellingclub', 'SELLING CLUB', 84, 'poster', INK, YEL, pad=(0.4, 0.26))
label('l_training', 'CLUBS THAT TRAINED HIM', 40, 'typewriter_bold')
label('n5', 'UP TO 5%', 120, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.2))
label('l_src2', 'SOURCE: FIFA SOLIDARITY MECHANISM', 26, 'typewriter_bold')

# ---------------------------------------------------------------- station 4: the player
def shirt():
    w, h = 460, 470
    s = Sheet(w, h, YEL, nc._seed(), N.PAPER_CORE)
    s.text('10', w / 2, 330, 250, 'poster', INK, 'ms')
    s.text('PLAYER', w / 2, 130, 44, 'typewriter_bold', INK, 'ms')
    s.cut([(150, 8), (185, 40), (275, 40), (310, 8), (452, 70), (410, 190), (350, 160), (350, 462), (110, 462),
           (110, 160), (50, 190), (8, 70)])
    return s
export(shirt(), 'shirt')
s = Sheet(430, 250, PAPER, nc._seed(), N.PAPER_CORE)
s.text('PAYSLIP', 30, 50, 28, 'typewriter_bold', INK, 'ls'); s.rule(24, 64, 406, 64, 2.0)
s.text('WAGES', 215, 190, 150, 'poster', INK, 'ms')
s.rule(24, 212, 406, 212, 1.4); s.text('PAID BY THE NEW CLUB', 215, 238, 20, 'typewriter_bold', INK, 'ms', alpha=0.85)
s.cut_rect(1.5, 2.5, snip=0.2); export(s, 'payslip')
label('n_not', 'NOT THE FEE', 104, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.2))

# ---------------------------------------------------------------- station 5: agents
def coins():
    P = Photo(620, 500, seed=9, backdrop=(0.96, 0.85), lift=30)
    spots = [(170, 300, 96), (330, 330, 104), (480, 290, 92), (250, 200, 98), (410, 190, 100), (320, 110, 90),
             (130, 180, 84), (500, 160, 80), (330, 250, 106)]
    for k, (x, y, r) in enumerate(spots):
        z = k * 9
        P.disc(x, y, r, z=z, height=9, bevel=4, albedo=0.95, metal=0.35, gloss=0.6)
        P.ring(x, y, r - 16, r - 9, z=z + 6, height=4, albedo=0.98, metal=0.3, gloss=0.6)
        P.text('$', x, y + 4, r * 1.15, 'poster', 0.12, 'mm', rot=(k * 37) % 50 - 25)
    return P
s = nc.print_photo(coins(), cell=6.5, contrast=1.2); s.cutout(margin=12); export(s, 'coins')
ransom('w_agents', 'AGENTS?', 170, 21)
label('n137', '$1.37 BILLION', 190, 'poster', INK, YEL, pad=(0.24, 0.16))
label('l_paid', 'PAID BY CLUBS TO AGENTS, 2025', 38, 'typewriter_bold')
label('l_src3', 'SOURCE: FIFA FOOTBALL AGENTS REPORT 2025', 26, 'typewriter_bold')
label('l_player', 'THE PLAYER', 84, 'poster', 'knock', PAPER, block=RED, pad=(0.4, 0.26))

# ---------------------------------------------------------------- station 6: sign-off
ransom('w_offside', 'OFFSIDE', 190, 31)
ransom('w_stories', 'STORIES', 190, 33)
label('l_more', 'MORE ON THE CHANNEL', 84, 'poster', INK, YEL, pad=(0.4, 0.28))

json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print(len(M), 'assets')
