"""ST-06 collage assets (Messi quit Argentina in 2016 after missing a final penalty; six years later he won the World Cup).
Helpers from cs01/gen_assets.py (board, ball, discs, label), k01/gen_assets.py (ransom2, paper), cs01 stamp, and the
sticker helper from st04 (runbook §3o/§3p).
The only photo is photo/messi_2010.png (cut-out + halftone, reused from ST-02/ST-04): Saadick Dhansay, "Lionel Messi
2010.jpg", Wikimedia Commons, CC BY 2.0. Licence re-checked through the Commons API on 11 Dec 2026 (LicenseShortName
"CC BY 2.0"). It is labelled "MESSI IN 2010" on screen so it is not mistaken for 2016 or 2022.
No match footage, no broadcast stills, no AI faces, nobody else drawn. No AFA / CONMEBOL / FIFA logos or trophies:
plain paper flags (Argentina without the sun), a plain paper goal frame, our own ball and star."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
exec(_c[_c.index('def paper('):_c.index("paper('cabinet'")])
_s = open('../cs01/gen_assets.py').read(); exec(_s[_s.index('def stamp('):_s.index("stamp('stamp_free'")])
from PIL import ImageFilter
SKY, NAVY, GREEN, CHR, CHB = '#75AADB', '#1C2C5B', '#0a7a3e', '#D52B1E', '#0039A6'
SP = [(PAPER, SKY, 'knock', ''), (PAPER, None, NAVY, ''), (NEWS, None, INK, 'text'), (PAPER, NAVY, 'knock', ''), (YEL, None, INK, '')]

# ---------------------------------------------------------------- lettering
ransom2('w_messi', 'MESSI', 200, 95, SP)
label('n2016', '2016', 230, 'poster', INK, YEL, pad=(0.22, 0.1))
label('l_claim', 'QUIT ARGENTINA', 120, 'poster', 'knock', PAPER, block=RED, pad=(0.26, 0.18))
label('l_p2010', 'PHOTO: MESSI IN 2010 · CC BY 2.0', 22, 'typewriter_bold')
label('l_6yrs', '6 YEARS LATER', 96, 'poster', INK, YEL, pad=(0.28, 0.16))
label('l_wcwon', 'WORLD CHAMPION', 104, 'poster', 'knock', PAPER, block=BLACK, pad=(0.28, 0.18))
# S1 the final
label('l_jun16', '26 JUNE 2016', 150, 'poster', INK, YEL, pad=(0.24, 0.12))
label('l_copa', 'COPA AMÉRICA CENTENARIO FINAL', 64, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
label('l_vs', 'ARGENTINA v CHILE', 96, 'poster', INK, PAPER, pad=(0.3, 0.2))
label('l_00', '0-0 AFTER 120 MINUTES', 40, 'typewriter_bold')
label('l_pens', 'PENALTIES', 150, 'poster', 'knock', PAPER, block=RED, pad=(0.26, 0.14))
# S2 the miss
label('l_first', "ARGENTINA'S FIRST PENALTY", 70, 'poster', INK, PAPER, pad=(0.3, 0.2))
stamp('stamp_over', 'OVER THE BAR', 104, 620, 190)
label('l_chile', 'CHILE WON 4-2', 120, 'poster', 'knock', PAPER, block=CHR, pad=(0.26, 0.16))
label('l_fourth', '4TH LOST FINAL', 120, 'poster', INK, YEL, pad=(0.26, 0.14))
label('l_finals', 'LOST FINALS: 2007 · 2014 · 2015 · 2016', 32, 'typewriter_bold')
# S3 quit
label('l_night', 'THAT NIGHT', 120, 'poster', INK, YEL, pad=(0.26, 0.14))
label('n29', 'AGE 29', 150, 'poster', 'knock', PAPER, block=BLACK, pad=(0.26, 0.14))
stamp('stamp_quit', 'QUIT', 170, 420, 230)
label('l_over', 'HE SAID HIS TIME WITH ARGENTINA WAS OVER', 30, 'typewriter_bold')
# S4 back
label('l_lt2m', 'LESS THAN 2 MONTHS LATER', 74, 'poster', INK, PAPER, pad=(0.3, 0.2))
label('l_aug16', '12 AUGUST 2016', 140, 'poster', INK, YEL, pad=(0.24, 0.12))
stamp('stamp_back', 'BACK', 170, 440, 230, GREEN)
label('l_love', 'HIS REASON: HE LOVED HIS COUNTRY AND THE SHIRT TOO MUCH', 26, 'typewriter_bold')
# S5 2021
label('n2021', 'JULY 2021', 170, 'poster', INK, YEL, pad=(0.24, 0.12))
label('l_copawin', 'COPA AMÉRICA WINNERS', 92, 'poster', 'knock', PAPER, block=NAVY, pad=(0.28, 0.18))
label('l_bra', 'FINAL: ARGENTINA 1-0 BRAZIL', 44, 'poster', INK, PAPER, pad=(0.3, 0.2))
label('l_firstmaj', 'FIRST MAJOR TITLE WITH ARGENTINA', 66, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
# S6 2022
label('n2022', '18 DEC 2022', 170, 'poster', INK, YEL, pad=(0.24, 0.12))
label('l_wcf', 'WORLD CUP FINAL', 124, 'poster', 'knock', PAPER, block=BLACK, pad=(0.26, 0.16))
label('l_333', '3-3 · ARGENTINA WON 4-2 ON PENALTIES', 46, 'poster', INK, PAPER, pad=(0.3, 0.2))
label('l_twice', 'MESSI: 2 GOALS', 110, 'poster', 'knock', PAPER, block=RED, pad=(0.26, 0.16))
stamp('stamp_champ', 'WORLD CHAMPION', 96, 680, 180, GREEN)
# S7 question + follow-hook + credits
label('l_tomorrow', 'TOMORROW', 110, 'poster', INK, YEL, pad=(0.32, 0.2))
label('l_next1', 'DERBY 249 FINISHED 1-1', 84, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.22))
label('l_photo', 'PHOTO (MESSI, 2010): SAADICK DHANSAY / WIKIMEDIA COMMONS, CC BY 2.0', 22, 'typewriter_bold')
label('l_srcA', 'SOURCES: BBC SPORT · ESPN · THE GUARDIAN · REUTERS · METRO', 22, 'typewriter_bold')
label('l_drawn', 'NO MATCH FOOTAGE · FLAGS, GOAL, BALL, STAR: OUR DRAWINGS', 22, 'typewriter_bold')
label('l_notaff', 'NOT AFFILIATED WITH THE AFA, CONMEBOL OR FIFA', 22, 'typewriter_bold')
paper('q', 960, 420, [('WOULD YOU', 480, 190, 170, 'poster', 'ms'), ('HAVE QUIT?', 480, 360, 170, 'poster', 'ms')], colour=YEL)
s = nc.newsprint(1000, 520, columns=5, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('rb', depth=14, rim=9); export(s, 'news1')
s = nc.newsprint(760, 900, columns=4, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('lb', depth=14, rim=9); export(s, 'news2')


# ---------------------------------------------------------------- plain paper flags (Argentina: bands only, no sun)
def flag_arg(name='flag_arg', w=360, h=230):
    s = Sheet(w, h, PAPER, nc._seed(), N.PAPER_CORE)
    s.block(0, 0, w, h / 3, SKY); s.block(0, h / 3, w, 2 * h / 3, '#ffffff'); s.block(0, 2 * h / 3, w, h, SKY)
    s.cut_rect(1.5, 2.5)
    return export(s, name)


def flag_chi(name='flag_chi', w=360, h=240):
    c, R = h / 4, h / 4 * 0.62
    pts = [(c + np.sin(a) * (R if k % 2 == 0 else R * 0.4), c - np.cos(a) * (R if k % 2 == 0 else R * 0.4))
           for k, a in enumerate(np.linspace(0, 2 * np.pi, 10, endpoint=False))]
    s = Sheet(w, h, PAPER, nc._seed(), N.PAPER_CORE)
    s.block(0, h / 2, w, h, CHR); s.block(0, 0, h / 2, h / 2, CHB, minus=poly_mask(h, w, pts))   # star = the paper showing through
    s.cut_rect(1.5, 2.5)
    return export(s, name)


flag_arg(); flag_chi()


# ---------------------------------------------------------------- a plain paper goal frame (ours; no stadium, no players)
def goal(name='goal', w=760, h=400, t=30):
    s = Sheet(w, h, '#8fa3b3', nc._seed(), N.PAPER_CORE)                 # the net: grey paper with ruled mesh
    for x in range(t + 28, w - t, 44): s.rule(x, t, x, h, 2.5, '#f4f4f4', 0.8)
    for y in range(t + 28, h, 44): s.rule(t, y, w - t, y, 2.5, '#f4f4f4', 0.8)
    s.block(0, 0, w, t, '#ffffff'); s.block(0, 0, t, h, '#ffffff'); s.block(w - t, 0, w, h, '#ffffff')   # posts + bar
    s.rule(t, t, w - t, t, 3, INK, 0.6); s.rule(t, t, t, h, 3, INK, 0.6); s.rule(w - t, t, w - t, h, 3, INK, 0.6)
    s.cut_rect(1.5, 2.5)
    return export(s, name)
goal()


def star(name='star', R=200):
    s = Sheet(2 * R + 20, 2 * R + 20, YEL, nc._seed(), N.PAPER_CORE)
    c = R + 10
    s.cut([(c + np.sin(a) * (R if k % 2 == 0 else R * 0.42), c - np.cos(a) * (R if k % 2 == 0 else R * 0.42))
           for k, a in enumerate(np.linspace(0, 2 * np.pi, 10, endpoint=False))])
    return export(s, name)
star()


# ---------------------------------------------------------------- sticker helper (runbook §3o) + player cut-out (§3p)
def crest(name, src, h, border=16):
    im = Image.open(src).convert('RGBA'); im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    W, H = im.width + 4 * border, im.height + 4 * border
    a = Image.new('L', (W, H), 0); a.paste(im.split()[3], (2 * border, 2 * border))
    a = a.point(lambda v: 255 if v > 20 else 0).filter(ImageFilter.MaxFilter(2 * border + 1)).filter(ImageFilter.GaussianBlur(1.2))
    out = Image.new('RGBA', (W, H), (246, 242, 230, 0)); out.putalpha(a)
    out.alpha_composite(im, (2 * border, 2 * border))
    out.save(f'{OUT}/{name}.png'); M[name] = [W, H]
crest('p_messi', 'photo/messi_2010.png', 1100, border=14)
crest('p_messi_s', 'photo/messi_2010.png', 700, border=10)
json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print(len(M), 'assets')
