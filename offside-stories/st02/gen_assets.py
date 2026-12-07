"""ST-02 collage assets (Messi napkin contract). Helpers from cs01/gen_assets.py (board, football, discs, label, ransom,
stamp), k01/gen_assets.py (ransom2, paper) and st01's crest-sticker helper. Props are drawn by code (the napkin is a
ballpoint drawing of ours, not a copy of the real document). The only photo is photo/messi_2010.png (Saadick Dhansay,
CC BY 2.0, Commons, checked via the API; credited on screen and in the caption). No AI faces. No Barcelona crest: the
club crest on Wikipedia is non-free and is not on Commons, so a blaugrana paper strip names the club instead."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
exec(_c[_c.index('def paper('):_c.index("paper('cabinet'")])
_s = open('../cs01/gen_assets.py').read(); exec(_s[_s.index('def stamp('):_s.index("stamp('stamp_free'")])
BLAU, GRANA, GREEN, GOLD = '#004D98', '#A50044', '#0a7a3e', '#d4a72c'
SP = [(PAPER, BLAU, 'knock', ''), (PAPER, None, GRANA, ''), (NEWS, None, INK, 'text'), (PAPER, GRANA, 'knock', ''), (PAPER, None, INK, '')]

# ---------------------------------------------------------------- lettering
ransom2('w_napkin', 'NAPKIN', 170, 93, SP)
ransom2('w_messi', 'MESSI', 170, 95, SP)
label('n762', '£762,400', 190, 'poster', INK, YEL, pad=(0.22, 0.12))
label('n762b', '£762,400', 210, 'poster', 'knock', PAPER, block=RED, pad=(0.22, 0.12))
label('n300', '£300,000', 150, 'poster', INK, PAPER, pad=(0.24, 0.14))
label('l_start', 'STARTING PRICE', 60, 'typewriter_bold')
label('l_firstcontract', "FIRST BARCELONA CONTRACT", 64, 'poster', 'knock', PAPER, block=BLAU, pad=(0.3, 0.22))
label('l_sold', 'SOLD · BONHAMS · 2024', 58, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.22))
label('n2000', 'DEC 2000', 190, 'poster', 'knock', PAPER, block=BLAU, pad=(0.24, 0.12))
label('n13', 'AGE 13', 160, 'poster', INK, YEL, pad=(0.26, 0.14))
label('l_rosario', 'ROSARIO → BARCELONA', 66, 'poster', INK, PAPER, pad=(0.32, 0.22))
label('l_hormone', 'GROWTH HORMONE', 110, 'poster', 'knock', PAPER, block=GRANA, pad=(0.3, 0.2))
label('l_whopays', 'WHO PAYS?', 150, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.16))
label('l_tennis', 'LUNCH · TENNIS CLUB', 66, 'typewriter_bold')
label('l_rexach', 'CARLES REXACH', 104, 'poster', 'knock', PAPER, block=GRANA, pad=(0.3, 0.2))
label('l_director', "BARÇA SPORTING DIRECTOR", 40, 'typewriter_bold')
label('l_date', '14 DECEMBER 2000', 60, 'poster', INK, YEL, pad=(0.32, 0.2))
label('l_alsosigned', 'ALSO SIGNED BY', 40, 'typewriter_bold')
label('l_minguella', 'JOSEP MINGUELLA', 66, 'poster', 'knock', PAPER, block=BLAU, pad=(0.3, 0.22))
label('l_gaggioli', 'HORACIO GAGGIOLI (AGENT)', 58, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.22))
label('l_paid', 'TREATMENT: BARÇA PAYS', 76, 'poster', 'knock', PAPER, block=GREEN, pad=(0.3, 0.22))
label('n672', '672', 330, 'poster', INK, YEL, pad=(0.22, 0.08))
label('l_goals', 'GOALS FOR BARÇA', 96, 'poster', 'knock', PAPER, block=BLAU, pad=(0.3, 0.2))
label('l_bonhams', 'BONHAMS · ONLINE AUCTION · 2024', 46, 'typewriter_bold')
label('l_x25', 'MORE THAN 2.5× THE START', 56, 'poster', INK, YEL, pad=(0.3, 0.22))
label('l_tomorrow', 'TOMORROW', 110, 'poster', INK, YEL, pad=(0.32, 0.2))
label('l_next1', "HAALAND'S FATHER & ROY KEANE", 56, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.22))
label('l_next2', 'THE 2001 TACKLE', 72, 'poster', INK, PAPER, pad=(0.32, 0.22))
label('l_photo', 'PHOTO: SAADICK DHANSAY / WIKIMEDIA COMMONS, CC BY 2.0', 22, 'typewriter_bold')
label('l_drawn', 'NAPKIN: OUR DRAWING, NOT THE ORIGINAL', 22, 'typewriter_bold')
label('l_srcA', 'SOURCES: BBC SPORT · REUTERS · NPR · BONHAMS (2024)', 22, 'typewriter_bold')
label('l_srcB', 'TREATMENT: THE GUARDIAN (2010) · BUSINESS INSIDER', 22, 'typewriter_bold')
stamp('stamp_promise', 'PROMISED', 110, 440, 190)
stamp('stamp_sold', 'SOLD', 150, 400, 220)
paper('quote', 940, 330, [('"...regardless of any', 470, 130, 74, 'typewriter_bold', 'ms'),
                          ('dissenting opinions"', 470, 240, 74, 'typewriter_bold', 'ms')], colour=PAPER)
paper('q', 920, 420, [('DID YOU KNOW?', 460, 185, 150, 'poster', 'ms'), ('YES OR NO', 460, 360, 150, 'poster', 'ms')], colour=YEL)
s = nc.newsprint(1000, 520, columns=5, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('rb', depth=14, rim=9); export(s, 'news1')
s = nc.newsprint(760, 900, columns=4, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('lb', depth=14, rim=9); export(s, 'news2')


# ---------------------------------------------------------------- blaugrana strip (names the club; no crest)
def stripes(name='stripes', w=760, h=200):
    s = Sheet(w, h, PAPER, nc._seed(), N.PAPER_CORE)
    m = s.text_mask('FC BARCELONA', w / 2, h / 2 + 34, 96, 'poster', 'ms')
    for k in range(8): s.block(k * w / 8, 0, (k + 1) * w / 8, h, BLAU if k % 2 == 0 else GRANA, minus=m)
    s.cut_rect(1.5, 2.5)
    return export(s, name)
stripes()


# ---------------------------------------------------------------- the napkin: a ballpoint drawing on white paper, wavy cut
import sys as _sys
_sys.path.insert(0, '/home/user/portfolio/.claude/skills/claude-drawing/lib')
from ballpoint import Ballpoint
from PIL import ImageFilter


def napkin(name, S=860, lines=True):
    b = Ballpoint(S, S, seed=11, pen_width=3.2)
    b.paper(tone='#f8f6f0', fibres=120, vignette=0.04)
    # embossed quilting border, like a restaurant napkin
    for i in (34, 52):
        b.emboss([(i, i), (S - i, i), (S - i, S - i), (i, S - i), (i, i)], pressure=0.9)
    for k in range(70, S - 60, 26):
        b.emboss([(k, 34), (k + 8, 52)], pressure=0.6); b.emboss([(k, S - 52), (k + 8, S - 34)], pressure=0.6)
        b.emboss([(34, k), (52, k + 8)], pressure=0.6); b.emboss([(S - 52, k), (S - 34, k + 8)], pressure=0.6)
    if lines:
        b.write('Barcelona, 14 Dec 2000', 95, 170, 54, 'blue')
        b.write('Carles Rexach agrees,', 95, 270, 54, 'blue')
        b.write('regardless of any', 95, 360, 54, 'blue')
        b.write('dissenting opinions,', 95, 450, 54, 'blue')
        b.write('to sign Lionel Messi', 95, 540, 54, 'blue')
        # three signature scribbles
        for (x0, y0) in ((110, 700), (360, 690), (600, 710)):
            pts = [(x0 + t * 2.6 + 18 * np.cos(t / 2.2), y0 - 34 * np.sin(t / 2.2) * (1 - t / 90)) for t in range(0, 70)]
            b.line(pts, 'blue', pressure=0.85)
        b.underline(95, 560, 565, pen='blue')
    b.save(f'{OUT}/_{name}.jpg')
    rgb = Image.open(f'{OUT}/_{name}.jpg').convert('RGB')
    os.remove(f'{OUT}/_{name}.jpg')
    # wavy, slightly ragged outline (paper napkin), soft shadow comes from the CSS drop-shadow
    r = np.random.default_rng(5); n = 64; pts = []
    for side in range(4):
        for k in range(n):
            u = k / n; j = r.normal(0, 1.6) + 2.5 * np.sin(u * 40)
            pts.append([(14 + u * (S - 28), 12 + j), (S - 12 + j, 14 + u * (S - 28)),
                        (S - 14 - u * (S - 28), S - 12 + j), (12 + j, S - 14 - u * (S - 28))][side])
    a = Image.new('L', (S, S), 0)
    from PIL import ImageDraw
    ImageDraw.Draw(a).polygon(pts, fill=255)
    a = a.filter(ImageFilter.GaussianBlur(0.8))
    out = rgb.convert('RGBA'); out.putalpha(a)
    out.save(f'{OUT}/{name}.png'); M[name] = [S, S]
napkin('napkin')
napkin('napkin_blank', lines=False)


# ---------------------------------------------------------------- growth chart (ruler) on paper
def ruler(name='ruler', w=180, h=760):
    s = Sheet(w, h, '#f1e6c8', nc._seed(), N.PAPER_CORE)
    for k, y in enumerate(range(30, h - 20, 18)):
        L = 70 if k % 5 == 0 else 36
        s.ink(lines_mask(h, w, [[(0, y), (L, y)]], 3), INK, 0.9)
    for k, y in enumerate(range(30, h - 20, 90)):
        s.text(f'{150 - k * 10}', 120, y + 14, 34, 'typewriter_bold', INK, 'ms')
    s.cut_rect(1.5, 2.0)
    return export(s, name)
ruler()


# ---------------------------------------------------------------- tennis ball (lunch at a tennis club)
def tennis(name='tennis', r=120):
    s = Sheet(2 * r + 14, 2 * r + 14, '#d7e84a', nc._seed(), N.PAPER_CORE)
    t = np.linspace(-1.2, 1.2, 40)
    c = r + 7
    s.ink(lines_mask(s.h, s.w, [[(c - r * 0.55 + 30 * np.cos(u * 2), c + u * r * 0.85) for u in t]], 9), '#8a9a10', 0.9)
    s.ink(lines_mask(s.h, s.w, [[(c + r * 0.55 - 30 * np.cos(u * 2), c + u * r * 0.85) for u in t]], 9), '#8a9a10', 0.9)
    th = np.linspace(0, 2 * np.pi, 60)
    s.cut(list(zip(c + np.cos(th) * r, c + np.sin(th) * r)))
    return export(s, name)
tennis()


# ---------------------------------------------------------------- gavel (auction), cut paper
def gavel(name='gavel', w=520, h=380):
    s = Sheet(w, h, '#7a4a26', nc._seed(), N.PAPER_CORE)
    s.ink(lines_mask(h, w, [[(60, 70), (280, 70)]], 6), '#a8703f', 0.8)
    s.cut([(40, 40), (300, 40), (300, 100), (500, 330), (470, 360), (262, 160), (40, 160)])
    return export(s, name)
gavel()


# ---------------------------------------------------------------- sticker helper (runbook §3o) + player cut-out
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
