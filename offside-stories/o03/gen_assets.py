"""O-03 collage assets (Tottenham origin). Helpers from cs01/gen_assets.py (board, football, discs, label, ransom) and
k01/gen_assets.py (ransom2, paper). Every prop is drawn by code; the only outside image is the current Spurs crest
(identification only, caption says not affiliated). No photos, no faces."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
exec(_c[_c.index('def paper('):_c.index("paper('cabinet'")])
_s = open('../cs01/gen_assets.py').read(); exec(_s[_s.index('def stamp('):_s.index("stamp('stamp_free'")])
NAVY, GREEN, WILLOW = '#132257', '#2f8f4e', '#d9b77a'
SP = [(PAPER, NAVY, 'knock', ''), (PAPER, None, NAVY, ''), (NEWS, None, INK, 'text'), (PAPER, BLACK, 'knock', ''), (PAPER, None, INK, '')]

# ---------------------------------------------------------------- lettering
ransom2('w_tottenham', 'TOTTENHAM', 150, 81, SP)
ransom('w_schoolboys', 'SCHOOLBOYS', 128, 82)
ransom2('w_hotspur', 'HOTSPUR', 170, 83, SP)
ransom2('w_hotspur2', 'HOTSPUR', 130, 84, SP)
ransom2('w_tottenham2', 'TOTTENHAM', 128, 85, SP)

label('n1882', '1882', 280, 'poster', INK, YEL, pad=(0.2, 0.13))
label('n1884', '1884', 280, 'poster', INK, YEL, pad=(0.2, 0.13))
label('l_cricket', 'FROM A CRICKET CLUB.', 96, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.2))
label('l_hcc', 'HOTSPUR CRICKET CLUB', 64, 'poster', INK, PAPER, pad=(0.34, 0.24))
label('l_winter', 'WINTER?', 150, 'poster', 'knock', PAPER, block=NAVY, pad=(0.3, 0.18))
label('l_samename', 'SAME NAME.', 120, 'poster', INK, YEL, pad=(0.32, 0.2))
label('l_fc', 'HOTSPUR FOOTBALL CLUB', 56, 'typewriter_bold')
label('l_harry', 'HARRY HOTSPUR', 110, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.2))
label('l_percy', 'SIR HENRY PERCY', 64, 'poster', INK, PAPER, pad=(0.34, 0.24))
label('l_knight', 'A MEDIEVAL KNIGHT', 44, 'typewriter_bold')
label('l_cockerel', 'THE COCKEREL', 110, 'poster', INK, YEL, pad=(0.3, 0.2))
label('l_q', '?', 230, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.1))
label('l_mixup', 'MIX-UP!', 150, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.18))
label('l_today', 'TODAY', 120, 'poster', INK, YEL, pad=(0.34, 0.22))
label('l_v', 'V', 150, 'poster', INK, PAPER, pad=(0.4, 0.2))
label('l_arsenal', 'ARSENAL', 130, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.2))
label('n200', '200th', 250, 'poster', INK, YEL, pad=(0.2, 0.13))
label('l_meeting', 'MEETING', 64, 'typewriter_bold')
label('l_srcA', 'SOURCES: TOTTENHAM HOTSPUR FC · BRITANNICA · WIKIPEDIA', 24, 'typewriter_bold')
label('l_srcB', 'SOURCES: ARSENAL.COM · SKY SPORTS', 26, 'typewriter_bold')
label('l_series', 'WHY YOUR CLUB EXISTS', 50, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.22))
stamp('stamp_6d', '6d', 170, 300, 210)
paper('sub', 520, 330, [('SUBSCRIPTION', 30, 56, 32, 'typewriter_bold', 'ls'), ('SIXPENCE', 260, 210, 120, 'poster', 'ms'),
                        ('5 SEPT 1882', 260, 280, 30, 'typewriter_bold', 'ms')])
paper('q', 920, 420, [('DID YOU KNOW?', 460, 185, 150, 'poster', 'ms'), ('YES OR NO', 460, 360, 150, 'poster', 'ms')], colour=YEL)
s = nc.newsprint(1000, 520, columns=5, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('rb', depth=14, rim=9); export(s, 'news1')
s = nc.newsprint(760, 900, columns=4, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('lb', depth=14, rim=9); export(s, 'news2')


# ---------------------------------------------------------------- cricket bat + ball (cut paper)
def bat(w=230, h=900):
    s = Sheet(w, h, WILLOW, nc._seed(), N.PAPER_CORE)
    blade = [(30, 300), (w - 30, 300), (w - 24, h - 40), (w / 2, h - 18), (24, h - 40)]
    handle = [(w / 2 - 26, 20), (w / 2 + 26, 20), (w / 2 + 30, 310), (w / 2 - 30, 310)]
    s.paint(poly_mask(h, w, handle), '#2b2b2b')
    for y in range(40, 300, 22):
        s.ink(lines_mask(h, w, [[(w / 2 - 28, y), (w / 2 + 28, y + 8)]], 3), '#555555', 0.7)
    s.ink(lines_mask(h, w, [[(w / 2, 330), (w / 2, h - 60)]], 4), '#b48c4f', 0.6)
    s.cut([(w / 2 - 26, 20), (w / 2 + 26, 20), (w / 2 + 30, 300), (w - 30, 300), (w - 24, h - 40), (w / 2, h - 18), (24, h - 40), (30, 300), (w / 2 - 30, 300)])
    return export(s, 'bat')
bat()


def cball(name='cball', r=70):
    s = Sheet(2 * r + 14, 2 * r + 14, '#b3121b', nc._seed(), None)
    c = r + 7
    s.ink(lines_mask(s.h, s.w, [[(c - 10 + 6 * np.sin(t), c - r + 2 * r * t / np.pi) for t in np.linspace(0, np.pi, 30)],
                                [(c + 10 + 6 * np.sin(t), c - r + 2 * r * t / np.pi) for t in np.linspace(0, np.pi, 30)]], 3), '#f4f1e6', 0.9)
    th = np.linspace(0, 2 * np.pi, 48)
    s.cut(list(zip(c + np.cos(th) * r, c + np.sin(th) * r)))
    return export(s, name)
cball()


# ---------------------------------------------------------------- a riding spur (why "Hotspur")
def spur(w=640, h=360):
    s = Sheet(w, h, '#c9c6bd', nc._seed(), N.PAPER_CORE)
    th = np.linspace(np.pi * 0.08, np.pi * 0.92, 40)
    arc_o = [(w * 0.42 + 230 * np.cos(t), 60 + 250 * np.sin(t)) for t in th]
    arc_i = [(w * 0.42 + 200 * np.cos(t), 60 + 222 * np.sin(t)) for t in th[::-1]]
    neck = [(w * 0.42 + 200, 200), (w * 0.42 + 330, 180), (w * 0.42 + 330, 205), (w * 0.42 + 200, 232)]
    m = np.clip(poly_mask(h, w, arc_o + arc_i) + poly_mask(h, w, neck), 0, 1)
    cx, cy = w * 0.42 + 345, 192
    st = []
    for k in range(16):
        a = k * np.pi / 8; rr = 62 if k % 2 == 0 else 22
        st.append((cx + rr * np.cos(a), cy + rr * np.sin(a)))
    m = np.clip(m + poly_mask(h, w, st), 0, 1)
    out = Sheet(w, h, '#d8d4c8', nc._seed(), N.PAPER_CORE)
    grown = np.clip(N.blur(m.astype(np.float32), 7) * 5, 0, 1)
    out.rgb = out.rgb * (1 - m[..., None]) + np.array(N._c('#8d8a83'))[None, None] * m[..., None]
    out.ink(lines_mask(h, w, [arc_o[4:-4]], 4), '#f2efe6', 0.6)
    out.mask = np.clip(N.blur((grown > 0.5).astype(np.float32), 0.8), 0, 1)
    return export(out, 'spur')
spur()


# ---------------------------------------------------------------- crest sticker (runbook §3o), helper from s01/gen_assets.py
from PIL import ImageFilter
def crest(name, src, h, border=16):
    im = Image.open(src).convert('RGBA'); im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    W, H = im.width + 4 * border, im.height + 4 * border
    a = Image.new('L', (W, H), 0); a.paste(im.split()[3], (2 * border, 2 * border))
    a = a.point(lambda v: 255 if v > 20 else 0).filter(ImageFilter.MaxFilter(2 * border + 1)).filter(ImageFilter.GaussianBlur(1.2))
    out = Image.new('RGBA', (W, H), (246, 242, 230, 0)); out.putalpha(a)
    out.alpha_composite(im, (2 * border, 2 * border))
    out.save(f'{OUT}/{name}.png'); M[name] = [W, H]
crest('c_spurs', '../h2h02/assets/img/crest_thfc.png', 460, border=18)
crest('c_spurs_s', '../h2h02/assets/img/crest_thfc.png', 300, border=12)
crest('c_ars', '../h2h02/assets/img/crest_afc.png', 300, border=12)
json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print(len(M), 'assets')
