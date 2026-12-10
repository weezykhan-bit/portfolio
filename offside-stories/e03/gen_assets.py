"""E-03 collage assets (what finishing bottom of the Premier League is worth). Helpers from cs01/gen_assets.py + k01 + nw01 (as c01). No photos, no faces."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def paper('):_c.index("paper('cabinet'")])
_n = open('../nw01/gen_assets.py').read(); GREEN = '#cfe0c4'; exec(_n[_n.index('def arrow('):_n.index("SKY = ")])
AFC = '#DB0007'; WOL = '#FDB913'; GREEN = '#cfe0c4'; LFC = AFC
ransom('w_offside', 'OFFSIDE', 190, 31)
ransom('w_stories', 'STORIES', 190, 33)
for k in range(3): bundle(f'cash{k}')
# S0 hook (claim): everything sits inside the 4:5 cover crop (y 285-1635)
label('l_bottom', 'BOTTOM OF THE PREMIER LEAGUE', 76, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
label('l_season', 'SEASON 2025/26 · FINISHED 20TH OF 20', 36, 'typewriter_bold')
label('n_20', '20TH', 170, 'poster', INK, PAPER, pad=(0.24, 0.14))
label('n_117', '£117m', 290, 'poster', INK, WOL, pad=(0.2, 0.13))
label('l_paid', 'PAID TO WOLVES: £117.2m', 50, 'poster', INK, YEL, pad=(0.3, 0.2))
# S1 what the money is
label('l_cp', 'CENTRAL PAYMENT', 120, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.18))
label('l_pub', 'FROM THE PREMIER LEAGUE · SEASON 2025/26', 34, 'typewriter_bold')
label('l_tv', 'TV MONEY', 150, 'poster', INK, YEL, pad=(0.26, 0.16))
label('l_com', '+ COMMERCIAL', 110, 'poster', INK, PAPER, pad=(0.28, 0.18))
label('n_117s', '£117.2m', 120, 'poster', INK, WOL, pad=(0.2, 0.13))
# S2 equal share
label('l_equal', 'EQUAL SHARE', 120, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.18))
label('n_996', '£99.6m', 250, 'poster', INK, YEL, pad=(0.2, 0.13))
label('l_all20', 'THE SAME FOR ALL 20 CLUBS', 66, 'poster', INK, PAPER, pad=(0.3, 0.2))
label('l_split', 'UK TV £31.9m + OVERSEAS TV £56.5m + COMMERCIAL £11.2m', 27, 'typewriter_bold')
def bar(name):
    w, h = 940, 300; x0, x1 = 34, w - 34; xm = x0 + (x1 - x0) * 99.6 / 117.2
    s = Sheet(w, h, PAPER, nc._seed(), N.PAPER_CORE)
    s.text("WOLVES' £117.2m", w / 2, 62, 50, 'poster', INK, 'ms')
    s.block(x0, 86, xm, 206, YEL); s.block(xm, 86, x1, 206, AFC)
    s.text('EQUAL SHARE £99.6m', (x0 + xm) / 2, 166, 62, 'poster', INK, 'ms')
    s.text('MERIT + LIVE-TV FEES: £17.6m', x1, 262, 30, 'typewriter_bold', INK, 'rs')
    s.cut_rect(1.5, 2.5, snip=0.2); return export(s, name)
bar('bar')
# S3 guess + reveal
label('l_champs', 'CHAMPIONS: ARSENAL', 100, 'poster', INK, YEL, pad=(0.3, 0.18))
label('l_guess', 'GUESS FIRST', 80, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
label('n_q', '£?', 300, 'poster', 'knock', PAPER, block=AFC, pad=(0.22, 0.12))
label('n_198', '£198m', 280, 'poster', 'knock', PAPER, block=AFC, pad=(0.2, 0.13))
label('l_afcx', 'ARSENAL, 1ST: £198.1m', 50, 'poster', INK, PAPER, pad=(0.3, 0.2))
# S4 the gap
label('n_198s', '£198.1m', 130, 'poster', 'knock', PAPER, block=AFC, pad=(0.2, 0.13))
label('n_117m', '£117.2m', 130, 'poster', INK, WOL, pad=(0.2, 0.13))
label('t_1st', '1ST', 70, 'poster', INK, PAPER, pad=(0.3, 0.18))
label('t_20th', '20TH', 70, 'poster', INK, PAPER, pad=(0.3, 0.18))
label('n_81', '£81m', 300, 'poster', INK, YEL, pad=(0.2, 0.13))
label('l_gap', 'THE GAP, FIRST TO LAST', 70, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
label('l_calc', '£198.1m - £117.2m = £80.9m', 40, 'typewriter_bold')
# S5 cta
paper('q', 760, 340, [('FAIR?', 380, 240, 200, 'poster', 'ms')], colour=YEL)
label('l_yesno', 'YES OR NO?', 130, 'poster', 'knock', PAPER, block=AFC, pad=(0.3, 0.2))
# source line (kept above the caption band and the bottom-15% UI band)
label('l_src', 'SOURCE: PREMIER LEAGUE CENTRAL PAYMENTS 2025/26, AS REPORTED', 24, 'typewriter_bold')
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
# Arsenal: c01/crests/afc.png (repo file). Wolves: luukhopman/football-logos, history/2025-26 (139x181, upscaled). Trademarks, identification only.
crest('c_afc', 'crests/afc.png', 380)
crest('c_wol', 'crests/wol.png', 380)
json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print(len(M), 'assets')
