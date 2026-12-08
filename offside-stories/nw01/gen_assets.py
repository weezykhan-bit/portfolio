"""NW-01 collage assets (Liverpool 38% stake sale). Helpers from cs01/gen_assets.py + k01. No photos, no faces."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
exec(_c[_c.index('def tag('):_c.index("tag('t_orient'")])
exec(_c[_c.index('def paper('):_c.index("paper('cabinet'")])
_s = open('../cs01/gen_assets.py').read(); exec(_s[_s.index('def stamp('):_s.index("stamp('stamp_free'")])
LFC = '#C8102E'; GREEN = '#cfe0c4'
SP = [(PAPER, LFC, 'knock', ''), (PAPER, None, LFC, ''), (NEWS, None, INK, 'text'), (PAPER, BLACK, 'knock', '')]
ransom2('w_liverpool', 'LIVERPOOL', 150, 81, SP)
ransom('w_holdings', 'HOLDINGS', 140, 83)
ransom('w_offside', 'OFFSIDE', 190, 31)
ransom('w_stories', 'STORIES', 190, 33)

# --- hook: 2010 £300m -> now £2bn for 38%
label('n2010', '2010', 200, 'poster', INK, YEL, pad=(0.2, 0.13))
label('n_300m', '£300m', 210, 'poster', INK, PAPER, pad=(0.22, 0.14))
label('n_2bn', '£2bn', 300, 'poster', 'knock', PAPER, block=LFC, pad=(0.22, 0.14))
label('l_now38', 'NOW: 38% OF THE CLUB', 64, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
label('l_rep', 'REPORTED', 44, 'typewriter_bold')
label('l_whole', 'THE WHOLE CLUB', 44, 'typewriter_bold')
tag('t_fsg', 'FSG', '2010', PAPER, 'TAKEOVER')
stamp('stamp_sold', 'SOLD', 150, 400, 190, LFC)

def arrow(name, w=300, h=170, colour=YEL):
    s = Sheet(w, h, colour, nc._seed(), N.PAPER_CORE)
    s.cut([(6, h * 0.33), (w * 0.58, h * 0.33), (w * 0.58, 6), (w - 6, h / 2), (w * 0.58, h - 6), (w * 0.58, h * 0.67), (6, h * 0.67)])
    return export(s, name)
arrow('arrow')

def wedge(name, a0, a1, colour, txt, tcol, D=640, tsize=150):
    """pie slice on a DxD canvas (same canvas for every slice, so they share a centre). angles: deg clockwise from 12 o'clock"""
    knock = tcol == 'knock'
    s = Sheet(D, D, PAPER if knock else colour, nc._seed(), N.PAPER_CORE)
    c, R = D / 2, D / 2 - 10
    pts = [(c, c)] + [(c + R * np.sin(np.radians(a)), c - R * np.cos(np.radians(a))) for a in np.linspace(a0, a1, 90)]
    am = np.radians((a0 + a1) / 2); r = R * 0.56
    m = s.text_mask(txt, c + r * np.sin(am), c - r * np.cos(am) + tsize * 0.36, tsize, 'poster', 'ms')
    if knock: s.block(0, 0, D, D, colour, minus=m)
    else: s.ink(m, tcol, 0.95)
    s.cut(pts)
    return export(s, name)
A38 = 0.38 * 360
wedge('pie38', 0, A38, LFC, '38%', 'knock')
wedge('pie62', A38, 360, PAPER, '62%', INK)
wedge('pie62y', A38, 360, YEL, '62%', INK)
label('l_fsgkeeps', 'FSG KEEPS 62%', 52, 'typewriter_bold')
label('l_to1892', '38% TO 1892 HOLDINGS', 52, 'typewriter_bold')

# --- money bundles
def bundle(name, w=440, h=220):
    s = Sheet(w, h, GREEN, nc._seed(), N.PAPER_CORE)
    xs = np.linspace(16, w - 16, 140)
    waves = [[(x, 30 + k * 22 + 7 * np.sin(x / 19 + k)) for x in xs] for k in range(9)]
    s.ink(lines_mask(h, w, waves, 1.2), '#2f7d4f', 0.35)
    for i, t in ((7, 4), (17, 1.4)):
        s.ink(s.rect(i, i, w - i, h - i) * (1 - s.rect(i + t, i + t, w - i - t, h - i - t)), '#1f5d3a', 0.85)
    s.text('£', 70, h / 2 + 40, 110, 'poster', '#17402a', 'ms')
    s.text('£', w - 70, h / 2 + 40, 110, 'poster', '#17402a', 'ms')
    m = s.rect(w / 2 - 70, 0, w / 2 + 70, h); s.ink(m, '#f1e6c8', 0.97)
    s.text('£', w / 2, h / 2 + 46, 130, 'poster', INK, 'ms')
    s.cut_rect(1.2, 2.0)
    return export(s, name)
for k in range(3): bundle(f'cash{k}')

# --- buyer
label('n1892', '1892', 300, 'poster', INK, YEL, pad=(0.2, 0.13))
label('l_founded', 'THE YEAR LIVERPOOL WERE FOUNDED', 40, 'typewriter_bold')
label('l_buyer', 'THE BUYER', 84, 'poster', 'knock', PAPER, block=LFC, pad=(0.4, 0.26))

# --- who (name cards: typography only, no faces)
paper('card_bhatia', 640, 300, [('LEADS THE CONSORTIUM', 32, 62, 32, 'typewriter_bold', 'ls'), ('AMIT BHATIA', 320, 190, 104, 'poster', 'ms'), ('FORMER QPR CO-OWNER', 320, 256, 32, 'typewriter_bold', 'ms')], colour=PAPER)
paper('card_bezos', 560, 270, [('INVESTOR', 30, 58, 30, 'typewriter_bold', 'ls'), ('JEFF BEZOS', 280, 170, 96, 'poster', 'ms'), ('VIA HIS K5 FUND', 280, 232, 30, 'typewriter_bold', 'ms')], colour=YEL)
paper('card_saverin', 640, 270, [('INVESTOR', 30, 58, 30, 'typewriter_bold', 'ls'), ('EDUARDO SAVERIN', 320, 170, 90, 'poster', 'ms'), ('FACEBOOK CO-FOUNDER · FAMILY OFFICE', 320, 232, 26, 'typewriter_bold', 'ms')], colour=NEWS)

# --- approved
label('l_ifr', 'INDEPENDENT FOOTBALL REGULATOR', 58, 'poster', INK, PAPER, pad=(0.3, 0.22))
label('l_pl', 'PREMIER LEAGUE', 80, 'poster', INK, PAPER, pad=(0.3, 0.22))
label('l_wsl', 'WSL FOOTBALL', 80, 'poster', INK, PAPER, pad=(0.3, 0.22))
stamp('stamp_ok', 'APPROVED', 120, 560, 190, LFC)
label('l_date', 'CONFIRMED 7 DEC 2026', 46, 'typewriter_bold')

# --- option + valuation
label('l_option', 'OPTION ON THE OTHER 62%', 64, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
label('l_12m', 'IN 12 MONTHS · REPORTEDLY', 44, 'typewriter_bold')
label('n_53bn', '£5.3bn', 260, 'poster', 'knock', PAPER, block=LFC, pad=(0.22, 0.14))
label('n_300s', '£300m', 130, 'poster', INK, PAPER, pad=(0.22, 0.14))
label('l_v2010', '2010', 44, 'typewriter_bold')
label('l_vnow', 'WHOLE-CLUB VALUE, REPORTED', 40, 'typewriter_bold')

# --- cta
paper('q', 960, 340, [('FSG OUT', 480, 160, 140, 'poster', 'ms'), ('WITHIN A YEAR?', 480, 290, 110, 'poster', 'ms')], colour=YEL)
label('l_yesno', 'YES OR NO?', 130, 'poster', 'knock', PAPER, block=LFC, pad=(0.3, 0.2))
label('l_fsg', 'FENWAY SPORTS GROUP (FSG)', 44, 'typewriter_bold')

# --- sources (kept above the IG UI band)
label('l_srcA', 'SOURCES: LIVERPOOL ECHO · CITY AM · ESPN · THE TIMES', 22, 'typewriter_bold')
label('l_srcB', 'SOURCES: ESPN · YAHOO / ROUNDTABLE', 24, 'typewriter_bold')
label('l_srcC', 'SOURCES: ESPN · SPORTS BUSINESS JOURNAL', 24, 'typewriter_bold')
label('l_srcD', 'SOURCES: THE TIMES · YAHOO / ROUNDTABLE', 24, 'typewriter_bold')
s = nc.newsprint(1000, 520, columns=5, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('rb', depth=14, rim=9); export(s, 'news1')
s = nc.newsprint(760, 900, columns=4, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('lb', depth=14, rim=9); export(s, 'news2')

from PIL import ImageFilter
def crest(name, src, h, border=16):
    im = Image.open(src).convert('RGBA'); im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    W, H = im.width + 4 * border, im.height + 4 * border
    a = Image.new('L', (W, H), 0); a.paste(im.split()[3], (2 * border, 2 * border))
    a = a.point(lambda v: 255 if v > 20 else 0).filter(ImageFilter.MaxFilter(2 * border + 1)).filter(ImageFilter.GaussianBlur(1.2))
    out = Image.new('RGBA', (W, H), (246, 242, 230, 0)); out.putalpha(a)
    out.alpha_composite(im, (2 * border, 2 * border))
    out.save(f'{OUT}/{name}.png'); M[name] = [W, H]
# Liverpool crest: same file already used in m01/h2h01 (m01/crests/lfc_r.png, from luukhopman/football-logos; trademark, identification only)
crest('c_lfc', '../m01/crests/lfc_r.png', 300)
json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print(len(M), 'assets')
