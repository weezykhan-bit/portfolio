"""O-04 collage assets (Man City began as a church team, St Mark's West Gorton, 1880). Helpers from cs01/gen_assets.py + k01.
Every prop is drawn by code; the only outside image is the current Man City crest (identification only). No photos, no faces."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
exec(_c[_c.index('def paper('):_c.index("paper('cabinet'")])
_s = open('../cs01/gen_assets.py').read(); exec(_s[_s.index('def stamp('):_s.index("stamp('stamp_free'")])
SKY, NAVY, STONE = '#6CABDD', '#1C2C5B', '#cfc8b8'
SP = [(PAPER, NAVY, 'knock', ''), (PAPER, None, NAVY, ''), (NEWS, None, INK, 'text'), (PAPER, BLACK, 'knock', ''), (SKY, None, INK, '')]
ransom2('w_mancity', 'MAN CITY', 190, 41, SP)
ransom2('w_manchester', 'MANCHESTER', 140, 43, SP)
ransom2('w_city', 'CITY', 220, 44, SP)
ransom('w_offside', 'OFFSIDE', 190, 31)
ransom('w_stories', 'STORIES', 190, 33)
# S0 hook
label('l_series', 'KNOW YOUR CLUB', 50, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.22))
label('l_why', 'WHY?', 150, 'poster', INK, YEL, pad=(0.3, 0.16))
label('l_claim', 'STARTED BY A CHURCH?', 104, 'poster', 'knock', PAPER, block=RED, pad=(0.28, 0.2))
# S1 1880
label('n1880', '1880', 290, 'poster', INK, YEL, pad=(0.2, 0.13))
label('l_stmarks', "ST MARK'S CHURCH", 104, 'poster', 'knock', PAPER, block=NAVY, pad=(0.3, 0.2))
label('l_wg', 'WEST GORTON · MANCHESTER', 46, 'typewriter_bold')
label('l_team', 'FORMS A FOOTBALL TEAM', 70, 'poster', INK, PAPER, pad=(0.34, 0.24))
label('l_first', 'FIRST KNOWN MATCH: 13 NOV 1880', 36, 'typewriter_bold')
# S2 why
label('l_reported', 'THE REPORTED REASON', 76, 'poster', INK, YEL, pad=(0.32, 0.22))
label('l_gang', 'GANG FIGHTS', 190, 'poster', 'knock', PAPER, block=RED, pad=(0.24, 0.15))
label('l_scut', 'KNOWN AS "SCUTTLING"', 48, 'typewriter_bold')
label('l_500', 'REPORTED: UP TO 500 MEN AT A TIME', 36, 'typewriter_bold')
label('l_instead', 'FOOTBALL INSTEAD', 96, 'poster', 'knock', PAPER, block=NAVY, pad=(0.3, 0.2))
# S3 who
paper('anna', 820, 330, [('OFTEN CREDITED', 410, 70, 36, 'typewriter_bold', 'ms'), ('ANNA CONNELL', 410, 215, 150, 'poster', 'ms'),
                         ("THE RECTOR'S DAUGHTER", 410, 290, 38, 'typewriter_bold', 'ms')])
label('l_founder', 'FOUNDER?', 130, 'poster', INK, YEL, pad=(0.3, 0.18))
stamp('stamp_noev', 'NO EVIDENCE', 120, 760, 180, RED)
label('l_hist', "CLUB HISTORIAN GARY JAMES", 44, 'typewriter_bold')
label('l_disputed', 'DISPUTED', 110, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.18))
# S4 names
label('n1887', '1887', 200, 'poster', INK, YEL, pad=(0.2, 0.13))
label('l_ardwick', 'ARDWICK A.F.C.', 130, 'poster', INK, PAPER, pad=(0.3, 0.2))
label('n1894', '1894', 200, 'poster', INK, YEL, pad=(0.2, 0.13))
label('l_arrow', '↓', 120, 'typewriter_bold', INK, PAPER, pad=(0.3, 0.1))
# S5 cta
paper('q', 920, 420, [('DID YOU KNOW?', 460, 185, 150, 'poster', 'ms'), ('YES OR NO', 460, 360, 150, 'poster', 'ms')], colour=YEL)
# sources (kept above the bottom-15% UI band)
label('l_srcA', 'SOURCES: MANCITY.COM · NBC SPORTS · WIKIPEDIA', 24, 'typewriter_bold')
label('l_srcB', 'SOURCES: NBC SPORTS · SPARTACUS EDUCATIONAL · WIKIPEDIA', 24, 'typewriter_bold')
label('l_srcC', 'SOURCES: GARY JAMES FOOTBALL ARCHIVE · WIKIPEDIA', 24, 'typewriter_bold')
label('l_srcD', 'SOURCES: MANCITY.COM · NBC SPORTS', 24, 'typewriter_bold')
s = nc.newsprint(1000, 520, columns=5, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('rb', depth=14, rim=9); export(s, 'news1')
s = nc.newsprint(760, 900, columns=4, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('lb', depth=14, rim=9); export(s, 'news2')


# ---------------------------------------------------------------- a generic cut-paper church (illustrative, not a likeness of St Mark's)
def church(name='church', w=560, h=760):
    s = Sheet(w, h, STONE, nc._seed(), N.PAPER_CORE)
    tx0, tx1 = 60, 250            # tower
    spire = [(tx0 - 6, 300), ((tx0 + tx1) / 2, 70), (tx1 + 6, 300)]
    nave_roof = [(tx1, 470), (390, 330), (w - 20, 470)]
    outline = [(tx0, h - 20), (tx0, 300), (tx0 - 6, 300), ((tx0 + tx1) / 2, 70), (tx1 + 6, 300), (tx1, 300), (tx1, 430),
               (390, 330), (w - 20, 470), (w - 20, h - 20)]
    s.paint(poly_mask(h, w, spire), '#3a3f4a'); s.paint(poly_mask(h, w, nave_roof), '#3a3f4a')
    # cross on the spire
    s.paint(s.rect((tx0 + tx1) / 2 - 7, 8, (tx0 + tx1) / 2 + 7, 90), '#2b2b2b'); s.paint(s.rect((tx0 + tx1) / 2 - 30, 30, (tx0 + tx1) / 2 + 30, 44), '#2b2b2b')
    def arch(cx, top, bw, bot, col):
        th = np.linspace(np.pi, 0, 18)
        pts = [(cx + bw / 2 * np.cos(t), top + bw / 2 - bw * 0.75 * np.sin(t)) for t in th]
        s.paint(poly_mask(h, w, [(cx - bw / 2, bot)] + pts + [(cx + bw / 2, bot)]), col)
    arch((tx0 + tx1) / 2, 560, 100, h - 20, '#4a2f1d')      # door
    arch((tx0 + tx1) / 2, 360, 60, 480, '#22304f')          # tower window
    for cx in (330, 420, 510 - 20): arch(cx, 520, 54, 690, '#22304f')
    for y in range(320, h - 20, 46):                          # brick courses
        s.ink(lines_mask(h, w, [[(tx0, y), (w - 20, y + 2)]], 2), '#8d8473', 0.35)
    full = np.zeros((h, w), np.float32)
    full = np.clip(poly_mask(h, w, outline) + s.rect((tx0 + tx1) / 2 - 12, 4, (tx0 + tx1) / 2 + 12, 100) + s.rect((tx0 + tx1) / 2 - 36, 24, (tx0 + tx1) / 2 + 36, 50), 0, 1)
    s.mask = np.clip(N.blur(full.astype(np.float32), 0.8), 0, 1)
    return export(s, name)
church()

from PIL import ImageFilter
def crest(name, src, h, border=16):
    im = Image.open(src).convert('RGBA'); im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    W, H = im.width + 4 * border, im.height + 4 * border
    a = Image.new('L', (W, H), 0); a.paste(im.split()[3], (2 * border, 2 * border))
    a = a.point(lambda v: 255 if v > 20 else 0).filter(ImageFilter.MaxFilter(2 * border + 1)).filter(ImageFilter.GaussianBlur(1.2))
    out = Image.new('RGBA', (W, H), (246, 242, 230, 0)); out.putalpha(a)
    out.alpha_composite(im, (2 * border, 2 * border))
    out.save(f'{OUT}/{name}.png'); M[name] = [W, H]
# Man City crest: repo file crests/mancity.png (from luukhopman/football-logos, as used in s02/st03). Trademark, identification only.
crest('c_city', 'crests/mcfc.png', 420, border=18)
crest('c_city_s', 'crests/mcfc.png', 300, border=12)
json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print(len(M), 'assets')
