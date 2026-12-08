"""NW-01 collage assets (Liverpool 38% stake sale). Helpers from cs01/gen_assets.py + k01. No photos, no faces."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
exec(_c[_c.index('def tag('):_c.index("tag('t_orient'")])
exec(_c[_c.index('def paper('):_c.index("paper('cabinet'")])
_s = open('../cs01/gen_assets.py').read(); exec(_s[_s.index('def stamp('):_s.index("stamp('stamp_free'")])
LFC = '#C8102E'; GREEN = '#cfe0c4'
SP = [(PAPER, LFC, 'knock', ''), (PAPER, None, LFC, ''), (NEWS, None, INK, 'text'), (PAPER, BLACK, 'knock', '')]
def arrow(name, w=300, h=170, colour=YEL):
    s = Sheet(w, h, colour, nc._seed(), N.PAPER_CORE)
    s.cut([(6, h * 0.33), (w * 0.58, h * 0.33), (w * 0.58, 6), (w - 6, h / 2), (w * 0.58, h - 6), (w * 0.58, h * 0.67), (6, h * 0.67)])
    return export(s, name)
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

SKY = '#8FC3EA'
ransom2('w_liverpool', 'LIVERPOOL', 150, 81, SP)
ransom('w_bezos', 'BEZOS', 230, 85)
ransom('w_offside', 'OFFSIDE', 190, 31)
ransom('w_stories', 'STORIES', 190, 33)
arrow('arrow')
def cross(name, w=260, colour=LFC, t=0.2):
    s = Sheet(w, w, colour, nc._seed(), N.PAPER_CORE); a, b = w * t, w * (1 - t); c = w / 2; k = w * 0.5 - w * t
    s.cut([(8, a), (a, 8), (c, c - k + a - 8), (b, 8), (w - 8, a), (c + k - a + 8, c), (w - 8, b), (b, w - 8), (c, c + k - a + 8), (a, w - 8), (8, b), (c - k + a - 8, c)])
    return export(s, name)
cross('cross')
for k in range(3): bundle(f'cash{k}')
A38 = 0.38 * 360
wedge('pie38', 0, A38, LFC, '38%', 'knock')
wedge('pie62', A38, 360, PAPER, '62%', INK)

# S0 hook
label('n_2bn', '£2bn', 280, 'poster', 'knock', PAPER, block=LFC, pad=(0.22, 0.14))
label('n_q', '?', 360, 'poster', INK, YEL, pad=(0.3, 0.1))
label('l_mancity', 'MAN CITY MONEY?', 100, 'poster', INK, SKY, pad=(0.3, 0.2))
label('l_rep', 'REPORTED', 44, 'typewriter_bold')
label('l_k5', "VIA HIS K5 FUND, IN A 38% STAKE", 36, 'typewriter_bold')
# S1 where the money went
label('l_notquite', 'NOT QUITE.', 120, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
label('l_fsg', 'FSG', 200, 'poster', INK, PAPER, pad=(0.3, 0.14))
label('l_fsgfull', 'FENWAY SPORTS GROUP', 34, 'typewriter_bold')
label('l_budget', 'TRANSFER BUDGET', 92, 'poster', INK, PAPER, pad=(0.3, 0.2))
label('l_shares', "FOR 38% OF FSG'S SHARES", 48, 'typewriter_bold')
# S2 none announced
paper('memo', 900, 470, [('NEW TRANSFER MONEY:', 450, 110, 64, 'poster', 'ms'), ('NONE', 450, 300, 190, 'poster', 'ms'), ('ANNOUNCED', 450, 410, 80, 'poster', 'ms')], colour=PAPER)
label('l_asof', 'AS OF 8 DEC 2026', 52, 'typewriter_bold')
# S3 who owns it
label('l_pfsg', 'FSG: 62% · MAJORITY', 60, 'poster', INK, PAPER, pad=(0.3, 0.2))
label('l_p1892', '1892 HOLDINGS: 38%', 60, 'poster', 'knock', PAPER, block=LFC, pad=(0.3, 0.2))
label('l_run', 'FSG STILL RUN THE CLUB', 70, 'poster', INK, YEL, pad=(0.3, 0.2))
label('l_who', 'LED BY AMIT BHATIA · BEZOS K5 FUND · SAVERIN FAMILY OFFICE', 22, 'typewriter_bold')
# S4 the twist
label('l_twist', 'THE TWIST', 110, 'poster', 'knock', PAPER, block=LFC, pad=(0.34, 0.22))
paper('optcard', 860, 430, [('1892 HOLDINGS HAS AN', 430, 80, 40, 'typewriter_bold', 'ms'), ('OPTION', 430, 250, 190, 'poster', 'ms'), ('TO TAKE CONTROL WITHIN 12 MONTHS', 430, 360, 38, 'typewriter_bold', 'ms')], colour=YEL)
stamp('stamp_if', 'ONLY IF FSG SELL', 100, 760, 170, LFC)
label('l_notcommit', 'AN OPTION, NOT A COMMITMENT', 64, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
# S5 value
label('l_v2010', 'FSG PAID, 2010', 44, 'typewriter_bold')
label('n_300s', '£300m', 150, 'poster', INK, PAPER, pad=(0.22, 0.14))
label('n_5bn', '£5bn+', 280, 'poster', 'knock', PAPER, block=LFC, pad=(0.22, 0.14))
label('l_vnow', 'CLUB VALUE NOW, REPORTED', 44, 'typewriter_bold')
# S6 cta
paper('q', 980, 360, [('WILL BEZOS MONEY', 490, 150, 120, 'poster', 'ms'), ('EVER REACH THE PITCH?', 490, 300, 100, 'poster', 'ms')], colour=YEL)
label('l_yesno', 'YES OR NO?', 130, 'poster', 'knock', PAPER, block=LFC, pad=(0.3, 0.2))
# sources (kept above the IG UI band)
label('l_srcA', 'SOURCES: THE TIMES · ESPN · SPORTS ILLUSTRATED', 24, 'typewriter_bold')
label('l_srcB', 'SOURCES: LIVERPOOL FC · BBC SPORT · THE GUARDIAN', 24, 'typewriter_bold')
label('l_srcC', 'SOURCES: BBC SPORT · THE GUARDIAN · SKY SPORTS', 24, 'typewriter_bold')
label('l_srcD', 'SOURCES: LIVERPOOL ECHO · CITY AM · BBC SPORT · THE TIMES', 22, 'typewriter_bold')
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
