"""C-01 collage assets (Arsenal v Real Madrid wage-bill gap). Helpers from cs01/gen_assets.py + k01 + nw01. No photos, no faces."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
exec(_c[_c.index('def tag('):_c.index("tag('t_orient'")])
exec(_c[_c.index('def paper('):_c.index("paper('cabinet'")])
_s = open('../cs01/gen_assets.py').read(); exec(_s[_s.index('def stamp('):_s.index("stamp('stamp_free'")])
_n = open('../nw01/gen_assets.py').read(); GREEN = '#cfe0c4'; exec(_n[_n.index('def arrow('):_n.index("SKY = ")])
AFC = '#DB0007'; RMG = '#E8C547'; GREEN = '#cfe0c4'; LFC = AFC
SP = [(PAPER, AFC, 'knock', ''), (PAPER, None, INK, ''), (NEWS, None, INK, 'text'), (PAPER, BLACK, 'knock', '')]
ransom('w_wages', 'WAGES', 230, 91)
ransom('w_offside', 'OFFSIDE', 190, 31)
ransom('w_stories', 'STORIES', 190, 33)
arrow('arrow')
for k in range(3): bundle(f'cash{k}')
# S0 hook
label('l_match', 'ARSENAL v REAL MADRID · WED 9 DEC', 50, 'poster', INK, YEL, pad=(0.3, 0.2))
label('l_ucl', 'CHAMPIONS LEAGUE · MATCHDAY 6', 34, 'typewriter_bold')
label('n_q', '€?', 300, 'poster', 'knock', PAPER, block=AFC, pad=(0.22, 0.12))
label('l_vs', 'VS', 120, 'poster', INK, PAPER, pad=(0.3, 0.14))
# S1 gap
label('n_100', '€100m+', 250, 'poster', 'knock', PAPER, block=AFC, pad=(0.2, 0.13))
label('l_more', 'MORE A YEAR', 110, 'poster', INK, YEL, pad=(0.3, 0.18))
label('l_est', 'REPORTED ESTIMATES · FIXED WAGES 2026-27', 34, 'typewriter_bold')
# S2 Real Madrid
label('n_350', '€350m', 260, 'poster', INK, RMG, pad=(0.2, 0.13))
label('l_rma', 'REAL MADRID', 110, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.18))
label('l_range', 'ESTIMATES: €340m-€354m A YEAR', 40, 'typewriter_bold')
# S3 Arsenal
label('n_200', '£199m', 260, 'poster', 'knock', PAPER, block=AFC, pad=(0.2, 0.13))
label('l_afc', 'ARSENAL', 110, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.18))
label('l_afcsrc', 'CAPOLOGY £199.1m · SPOTRAC £198.9m', 40, 'typewriter_bold')
label('n_350s', '€350m', 120, 'poster', INK, RMG, pad=(0.2, 0.13))
# S4 never beaten + 5-1
stamp('stamp_never', 'NEVER BEATEN', 110, 720, 170, AFC)
paper('h2h', 900, 330, [('REAL MADRID v ARSENAL', 450, 80, 44, 'typewriter_bold', 'ms'), ('4 GAMES · 0 REAL WINS', 450, 210, 96, 'poster', 'ms'), ('2006 · 2025 · UEFA COMPETITION', 450, 290, 34, 'typewriter_bold', 'ms')], colour=PAPER)
label('n_51', '5-1', 300, 'poster', 'knock', PAPER, block=AFC, pad=(0.22, 0.12))
label('l_agg', 'ON AGGREGATE · QUARTER-FINAL 2025', 44, 'poster', INK, YEL, pad=(0.3, 0.2))
# S5 cta
paper('q', 960, 340, [('DOES MONEY WIN?', 480, 230, 170, 'poster', 'ms')], colour=YEL)
label('l_yesno', 'YES OR NO?', 130, 'poster', 'knock', PAPER, block=AFC, pad=(0.3, 0.2))
# sources (kept above the bottom-15% UI band)
label('l_srcA', 'FIXTURE: UEFA · ESPN · DAZN', 24, 'typewriter_bold')
label('l_srcW', 'WAGES (EST.): CAPOLOGY · TRANSFERFEED · SPOTRAC', 24, 'typewriter_bold')
label('l_srcH', 'SOURCES: UEFA · SPORTS ILLUSTRATED · BBC SPORT', 24, 'typewriter_bold')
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
# Arsenal: existing repo crest (h2h02/assets/img/crest_afc.png). Real Madrid: luukhopman/football-logos (same source as m01/nw01 crests). Trademarks, identification only.
crest('c_afc', 'crests/afc.png', 380)
crest('c_rma', 'crests/rma.png', 380)
json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print(len(M), 'assets')
