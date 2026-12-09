"""ST-04 collage assets (Messi / Lamine Yamal, the 2007 charity-calendar shoot). Helpers from cs01/gen_assets.py (board,
football, discs, label, ransom, stamp), k01/gen_assets.py (ransom2, paper) and the sticker helper (runbook §3o/§3p).
The 2007 photograph (Joan Monfort / AP) is NOT used, copied or redrawn: no people are drawn at all. Props are our own
cut-paper drawings (an empty tub with bubbles, a calendar page, a raffle ticket, plain flags, name shirts).
The only photo is photo/messi_2010.png, reused from ST-02 (Saadick Dhansay, "Lionel Messi 2010.jpg", Wikimedia Commons,
CC BY 2.0; licence checked through the Commons API on 7 Dec 2026 for ST-02; the API returned HTTP 429 on 9 Dec so it could
not be re-checked today). It is labelled "Messi in 2010" on screen so it is not mistaken for the 2007 shoot.
No AI faces. No Barcelona crest (non-free, not on Commons): the blaugrana paper strip names the club, as in ST-02."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
exec(_c[_c.index('def paper('):_c.index("paper('cabinet'")])
_s = open('../cs01/gen_assets.py').read(); exec(_s[_s.index('def stamp('):_s.index("stamp('stamp_free'")])
from PIL import ImageFilter
BLAU, GRANA, GREEN, CYAN = '#004D98', '#A50044', '#0a7a3e', '#1CABE2'
SKY, NAVY, ESP = '#75AADB', '#1C2C5B', '#C60B1E'
SP = [(PAPER, BLAU, 'knock', ''), (PAPER, None, GRANA, ''), (NEWS, None, INK, 'text'), (PAPER, GRANA, 'knock', ''), (PAPER, None, INK, '')]
SPY = [(PAPER, ESP, 'knock', ''), (YEL, None, INK, ''), (PAPER, None, ESP, ''), (PAPER, BLACK, 'knock', ''), (PAPER, None, INK, '')]

# ---------------------------------------------------------------- lettering
ransom2('w_messi', 'MESSI', 190, 95, SP)
ransom2('w_yamal', 'YAMAL', 180, 97, SPY)
label('n2007', '2007', 230, 'poster', INK, YEL, pad=(0.22, 0.1))
label('l_claim', 'BATHED BABY YAMAL', 104, 'poster', 'knock', PAPER, block=RED, pad=(0.26, 0.18))
label('l_calendar', 'FOR A CHARITY CALENDAR', 60, 'poster', INK, PAPER, pad=(0.32, 0.22))
label('l_p2010', 'PHOTO: MESSI IN 2010 · CC BY 2.0', 22, 'typewriter_bold')
label('n20', 'AGE 20', 170, 'poster', INK, YEL, pad=(0.24, 0.12))
label('l_months', 'A FEW MONTHS OLD', 92, 'poster', 'knock', PAPER, block=GRANA, pad=(0.28, 0.2))
label('l_shoot', 'PHOTO SHOOT: 2007', 70, 'poster', INK, YEL, pad=(0.3, 0.2))
label('l_edition', 'CALENDAR: 2008 EDITION', 70, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
label('l_sport', 'SPORT · NEWSPAPER', 80, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.2))
label('l_unicef', 'UNICEF', 120, 'poster', 'knock', PAPER, block=CYAN, pad=(0.3, 0.16))
label('l_funds', 'RAISING FUNDS FOR UNICEF', 40, 'typewriter_bold')
label('l_mataro', 'MATARÓ · ROCAFONDA', 76, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
label('l_prize', 'PRIZE: A PHOTO WITH A BARÇA PLAYER', 40, 'typewriter_bold')
label('l_chance', 'BY CHANCE:', 84, 'poster', INK, YEL, pad=(0.3, 0.2))
label('l_campnou', "CAMP NOU · VISITORS' DRESSING ROOM", 38, 'typewriter_bold')
label('l_monfort', 'PHOTOGRAPHER: JOAN MONFORT', 62, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.22))
label('l_tubnote', 'OUR DRAWING · THE REAL PHOTO IS NOT SHOWN', 24, 'typewriter_bold')
label('n2024', 'JULY 2024', 190, 'poster', INK, YEL, pad=(0.22, 0.1))
label('l_euro', 'DURING EURO 2024', 70, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
label('l_father', "POSTED BY YAMAL'S FATHER", 44, 'typewriter_bold')
label('n2026', '19 JULY 2026', 140, 'poster', INK, YEL, pad=(0.24, 0.12))
label('l_wcf', 'WORLD CUP FINAL', 124, 'poster', 'knock', PAPER, block=BLACK, pad=(0.26, 0.16))
label('l_score', 'SPAIN 1-0 ARGENTINA', 80, 'poster', INK, PAPER, pad=(0.3, 0.2))
label('l_aet', 'AFTER EXTRA TIME', 36, 'typewriter_bold')
label('n39', 'AGE 39', 96, 'poster', INK, YEL, pad=(0.26, 0.14))
label('n19', 'AGE 19', 96, 'poster', INK, YEL, pad=(0.26, 0.14))
label('l_tomorrow', 'TOMORROW', 110, 'poster', INK, YEL, pad=(0.32, 0.2))
label('l_next1', 'KYLIAN MBAPPÉ TURNED DOWN REAL MADRID IN 2022,', 46, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.22))
label('l_next2', 'THEN JOINED THEM FOR FREE IN 2024', 58, 'poster', INK, PAPER, pad=(0.32, 0.22))
label('l_photo', 'PHOTO (MESSI, 2010): SAADICK DHANSAY / WIKIMEDIA COMMONS, CC BY 2.0', 22, 'typewriter_bold')
label('l_srcA', 'SOURCES: AP · FIFA · UNICEF USA · FC BARCELONA · ESPN · FOX SPORTS', 22, 'typewriter_bold')
label('l_drawn', 'THE 2007 PHOTO IS NOT SHOWN · TUB, CALENDAR, TICKET: OUR DRAWINGS', 22, 'typewriter_bold')
label('l_notaff', 'NOT AFFILIATED WITH FC BARCELONA, UNICEF OR SPORT', 22, 'typewriter_bold')
stamp('stamp_won', 'WON', 150, 360, 210, GREEN)
stamp('stamp_forgot', 'FORGOTTEN', 96, 500, 180)
paper('hold', 900, 330, [('MONFORT: AT FIRST, MESSI', 450, 135, 52, 'typewriter_bold', 'ms'),
                         ("DIDN'T KNOW HOW TO HOLD HIM", 450, 225, 52, 'typewriter_bold', 'ms')], colour=NEWS)
paper('quote', 900, 350, [('"The beginning', 450, 140, 76, 'typewriter_bold', 'ms'),
                          ('of two legends."', 450, 255, 76, 'typewriter_bold', 'ms')], colour=PAPER)
paper('q', 940, 420, [('COINCIDENCE', 470, 185, 150, 'poster', 'ms'), ('OR DESTINY?', 470, 360, 150, 'poster', 'ms')], colour=YEL)
s = nc.newsprint(1000, 520, columns=5, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('rb', depth=14, rim=9); export(s, 'news1')
s = nc.newsprint(760, 900, columns=4, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('lb', depth=14, rim=9); export(s, 'news2')


# ---------------------------------------------------------------- blaugrana strip (names the club; no crest, as ST-02)
def stripes(name='stripes', w=760, h=200):
    s = Sheet(w, h, PAPER, nc._seed(), N.PAPER_CORE)
    m = s.text_mask('FC BARCELONA', w / 2, h / 2 + 34, 96, 'poster', 'ms')
    for k in range(8): s.block(k * w / 8, 0, (k + 1) * w / 8, h, BLAU if k % 2 == 0 else GRANA, minus=m)
    s.cut_rect(1.5, 2.5)
    return export(s, name)
stripes()


# ---------------------------------------------------------------- an EMPTY plastic tub (cut paper; nobody in it) + bubbles
def tub(name='tub', w=660, h=430):
    s = Sheet(w, h, '#8fd0ee', nc._seed(), N.PAPER_CORE)
    s.block(0, 0, w, 112, '#58b2de')                                   # the rim
    s.ink(lines_mask(h, w, [[(60, 150), (600, 150)]], 5), '#bfe6f7', 0.9)  # a highlight under the rim
    s.ink(lines_mask(h, w, [[(120, 200), (150, 370)], [(540, 200), (510, 370)]], 4), '#6fbfe4', 0.8)
    s.cut([(12, 62), (34, 40), (626, 40), (648, 62), (648, 92), (618, 112), (556, 398), (534, 416), (126, 416),
           (104, 398), (42, 112), (12, 92)])
    return export(s, name)
tub()
for k, r in enumerate((58, 44, 34, 26)):
    rr = np.random.default_rng(40 + k)
    s = Sheet(2 * r + 14, 2 * r + 14, '#ffffff', nc._seed(), None, 'colour')
    th = np.linspace(0, 2 * np.pi, 40, endpoint=False)
    s.ink(lines_mask(s.h, s.w, [[(r + 7 + np.cos(a) * r * 0.62, r + 7 + np.sin(a) * r * 0.62) for a in np.linspace(3.6, 4.6, 8)]], 4), '#bfe6f7', 0.9)
    s.cut(list(zip(r + 7 + np.cos(th) * (r + rr.normal(0, 0.8, 40)), r + 7 + np.sin(th) * (r + rr.normal(0, 0.8, 40)))))
    export(s, f'bub{k}')


# ---------------------------------------------------------------- calendar page (ours: no month, no picture)
def calendar(name='calendar', w=560, h=700):
    s = Sheet(w, h, PAPER, nc._seed(), N.PAPER_CORE)
    m = s.text_mask('CHARITY CALENDAR', w / 2, 122, 76, 'poster', 'ms')
    s.block(0, 0, w, 160, GRANA, minus=m)
    for x in range(50, w - 20, 66):                                   # binding holes
        s.ink(poly_mask(h, w, [(x + 11 * np.cos(a), 30 + 11 * np.sin(a)) for a in np.linspace(0, 6.283, 16)]), '#151312', 1.0)
    s.text('2008', w / 2, 420, 250, 'poster', INK, 'ms')
    for r in range(4):                                                # a blank grid of days
        for c in range(7):
            x0, y0 = 45 + c * 68, 470 + r * 50
            s.rule(x0, y0, x0 + 56, y0, 2.0, INK, 0.5); s.rule(x0, y0 + 40, x0 + 56, y0 + 40, 2.0, INK, 0.5)
            s.rule(x0, y0, x0, y0 + 40, 2.0, INK, 0.5); s.rule(x0 + 56, y0, x0 + 56, y0 + 40, 2.0, INK, 0.5)
    s.cut_rect(1.5, 2.5)
    return export(s, name)
calendar()


# ---------------------------------------------------------------- raffle ticket (ours; no invented numbers)
def ticket(name='ticket', w=640, h=290):
    s = Sheet(w, h, YEL, nc._seed(), N.PAPER_CORE)
    s.text('RAFFLE', w / 2 + 30, 185, 170, 'poster', INK, 'ms')
    s.text('ORGANISED BY UNICEF', w / 2 + 30, 250, 34, 'typewriter_bold', INK, 'ms')
    for y in range(20, h - 10, 26): s.rule(96, y, 96, y + 13, 3.0, INK, 0.7)   # the stub perforation
    pts = [(8, 8), (w - 8, 8)]
    pts += [(w - 8 - 26 * np.sin(a), h / 2 - 26 * np.cos(a)) for a in np.linspace(0, np.pi, 10)]
    pts += [(w - 8, h - 8), (8, h - 8)]
    pts += [(8 + 26 * np.sin(a), h / 2 + 26 * np.cos(a)) for a in np.linspace(0, np.pi, 10)]
    s.cut(pts)
    return export(s, name)
ticket()


# ---------------------------------------------------------------- plain paper flags (bands only, no arms / no sun)
def flag(name, bands, w=320, h=210):
    s = Sheet(w, h, PAPER, nc._seed(), N.PAPER_CORE)
    y = 0
    for colour, share in bands:
        s.block(0, y, w, y + h * share, colour); y += h * share
    s.cut_rect(1.5, 2.5)
    return export(s, name)
flag('flag_esp', [(ESP, 0.25), ('#FFC400', 0.5), (ESP, 0.25)])
flag('flag_arg', [(SKY, 1 / 3), ('#ffffff', 1 / 3), (SKY, 1 / 3)])


# ---------------------------------------------------------------- paper shirts (name only, no numbers: not sourced)
def shirt2(name, colour, nm, ink, size=96):
    w, h = 520, 530
    if ink == PAPER:
        s = Sheet(w, h, PAPER, nc._seed(), N.PAPER_CORE)
        s.block(0, 0, w, h, colour, minus=s.text_mask(nm, w / 2, 300, size, 'poster', 'ms'))
    else:
        s = Sheet(w, h, colour, nc._seed(), N.PAPER_CORE)
        s.text(nm, w / 2, 300, size, 'poster', ink, 'ms')
    s.cut([(170, 8), (210, 44), (310, 44), (350, 8), (512, 78), (466, 214), (398, 180), (398, 522), (122, 522),
           (122, 180), (54, 214), (8, 78)])
    return export(s, name)
shirt2('sh_messi', SKY, 'MESSI', NAVY, 120)
shirt2('sh_yamal', ESP, 'YAMAL', PAPER, 120)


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
