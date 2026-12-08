"""WN-01 collage assets (After the Whistle #1: Pique, then and now). Helpers from cs01/gen_assets.py + k01 + st02.
No photos, no faces, no crests: no Barcelona crest exists in the repo and Commons rate-limited this machine (licence could not be
checked), so a blaugrana paper strip names the club (st02 precedent). Kings League and FC Andorra are text only (no logos in repo)."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
exec(_c[_c.index('def tag('):_c.index("tag('t_orient'")])
exec(_c[_c.index('def paper('):_c.index("paper('cabinet'")])
_s = open('../cs01/gen_assets.py').read(); exec(_s[_s.index('def stamp('):_s.index("stamp('stamp_free'")])
BLAU, GRANA, GOLD, GREEN = '#004D98', '#A50044', '#d4a72c', '#cfe0c4'
SPB = [(PAPER, BLAU, 'knock', ''), (PAPER, None, GRANA, ''), (NEWS, None, INK, 'text'), (PAPER, GRANA, 'knock', ''), (PAPER, None, INK, '')]
SPK = [(PAPER, BLACK, 'knock', ''), (YEL, None, INK, ''), (NEWS, None, INK, 'text'), (PAPER, RED, 'knock', ''), (PAPER, None, INK, '')]

# lettering
ransom2('w_pique', 'PIQUE', 230, 101, SPB)          # no accent glyph in the clipping fonts; the accent is in captions/caption text
ransom2('w_kings', 'KINGS', 200, 102, SPK)
ransom2('w_league', 'LEAGUE', 170, 103, SPK)
ransom('w_offside', 'OFFSIDE', 190, 31)
ransom('w_stories', 'STORIES', 190, 33)


def stripes(name='stripes', w=760, h=200):
    s = Sheet(w, h, PAPER, nc._seed(), N.PAPER_CORE)
    m = s.text_mask('FC BARCELONA', w / 2, h / 2 + 34, 96, 'poster', 'ms')
    for k in range(8): s.block(k * w / 8, 0, (k + 1) * w / 8, h, BLAU if k % 2 == 0 else GRANA, minus=m)
    s.cut_rect(1.5, 2.5)
    return export(s, name)
stripes()


def cup(name, w=150, h=200, colour=GOLD):
    """a plain cut-paper trophy silhouette (generic, not any real trophy)"""
    s = Sheet(w, h, colour, nc._seed(), N.PAPER_CORE)
    c = w / 2
    pts = [(c - 62, 8), (c + 62, 8), (c + 58, 40), (c + 72, 44), (c + 70, 78), (c + 48, 92), (c + 32, 104), (c + 12, 118),
           (c + 12, 148), (c + 40, 160), (c + 40, 192), (c - 40, 192), (c - 40, 160), (c - 12, 148), (c - 12, 118),
           (c - 32, 104), (c - 48, 92), (c - 70, 78), (c - 72, 44), (c - 58, 40)]
    s.cut(pts)
    s.ink(s.rect(c - 36, 166, c + 36, 184), INK, 0.55)
    return export(s, name)
for k in range(6): cup(f'cup{k}')


def arrow(name, w=300, h=170, colour=YEL):
    s = Sheet(w, h, colour, nc._seed(), N.PAPER_CORE)
    s.cut([(6, h * 0.33), (w * 0.58, h * 0.33), (w * 0.58, 6), (w - 6, h / 2), (w * 0.58, h - 6), (w * 0.58, h * 0.67), (6, h * 0.67)])
    return export(s, name)
arrow('arrow')


def bundle(name, w=440, h=220):
    s = Sheet(w, h, GREEN, nc._seed(), N.PAPER_CORE)
    xs = np.linspace(16, w - 16, 140)
    waves = [[(x, 30 + k * 22 + 7 * np.sin(x / 19 + k)) for x in xs] for k in range(9)]
    s.ink(lines_mask(h, w, waves, 1.2), '#2f7d4f', 0.35)
    for i, t in ((7, 4), (17, 1.4)):
        s.ink(s.rect(i, i, w - i, h - i) * (1 - s.rect(i + t, i + t, w - i - t, h - i - t)), '#1f5d3a', 0.85)
    s.text('$', 70, h / 2 + 40, 110, 'poster', '#17402a', 'ms')
    s.text('$', w - 70, h / 2 + 40, 110, 'poster', '#17402a', 'ms')
    m = s.rect(w / 2 - 70, 0, w / 2 + 70, h); s.ink(m, '#f1e6c8', 0.97)
    s.text('$', w / 2, h / 2 + 46, 130, 'poster', INK, 'ms')
    s.cut_rect(1.2, 2.0)
    return export(s, name)
for k in range(3): bundle(f'cash{k}')


def screen(name, w=520, h=330):
    """a stream window: dark screen with a play triangle, LIVE tag, chat lines (generic; no real platform UI or logo)"""
    s = Sheet(w, h, PAPER, nc._seed(), N.PAPER_CORE)
    cx, cy = (14 + w - 150) / 2, h / 2 + 12
    tri = poly_mask(h, w, [(cx - 34, cy - 44), (cx + 46, cy), (cx - 34, cy + 44)])
    s.block(14, 14, w - 150, h - 14, BLACK, minus=np.maximum(tri, s.rect(30, 30, 116, 74)))
    lv = s.text_mask('LIVE', 73, 62, 34, 'poster', 'ms')
    s.block(30, 30, 116, 74, RED, minus=lv)
    for k in range(7):
        y = 34 + k * 38; x1 = w - 134; x2 = w - 24 - (k * 23) % 60
        s.block(x1, y, x2, y + 14, [GRANA, INK, BLAU, '#8a8a8a'][k % 4], alpha=0.9)
    s.cut_rect(1.2, 2.0)
    return export(s, name)
screen('screen')

# S0 then -> now
label('n_2009', '2009', 200, 'poster', INK, YEL, pad=(0.22, 0.12))
label('n_6', '6', 380, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.1))
label('l_trophies', 'TROPHIES', 120, 'poster', INK, PAPER, pad=(0.3, 0.2))
label('l_oneyear', 'IN ONE YEAR', 46, 'typewriter_bold')
label('l_then', 'THEN', 64, 'poster', 'knock', PAPER, block=BLACK, pad=(0.34, 0.2))
stamp('stamp_now', 'NOW', 130, 360, 190, RED)
label('l_founder', 'KINGS LEAGUE FOUNDER', 78, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
label('l_ownleague', 'HIS OWN LEAGUE', 64, 'poster', INK, YEL, pad=(0.3, 0.2))
# S1 Kings League
stamp('stamp_founder', 'FOUNDER', 100, 500, 170, RED)
label('l_7aside', '7-A-SIDE', 120, 'poster', INK, YEL, pad=(0.3, 0.16))
label('l_streamers', 'TEAMS RUN BY STREAMERS', 64, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
label('l_created', 'FIRST MATCHES: 2023', 40, 'typewriter_bold')
# S2 money
label('l_round', 'FUNDING ROUND · 2026', 52, 'typewriter_bold')
label('n_63m', '$63m', 280, 'poster', 'knock', PAPER, block=RED, pad=(0.22, 0.14))
label('l_rep', 'REPORTED', 44, 'typewriter_bold')
label('l_total', 'TOTAL RAISED', 70, 'poster', INK, PAPER, pad=(0.3, 0.2))
label('n_160m', '$160m+', 230, 'poster', INK, YEL, pad=(0.22, 0.14))
label('l_notpay', 'INVESTMENT IN THE LEAGUE, NOT HIS PAY', 30, 'typewriter_bold')
# S3 club
label('l_andorra', 'FC ANDORRA', 150, 'poster', 'knock', PAPER, block=BLAU, pad=(0.3, 0.16))
tag('t_owner', 'OWNER', 'SINCE 2018', YEL, 'PIQUE')
label('l_division', "SPAIN'S 2ND DIVISION", 76, 'poster', INK, PAPER, pad=(0.3, 0.2))
label('l_proclub', 'A PRO CLUB TOO', 70, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.2))
# S4 question
paper('q', 980, 420, [('BETTER CAREER:', 490, 150, 120, 'poster', 'ms'), ('ON THE PITCH', 490, 290, 110, 'poster', 'ms'), ('OR AFTER?', 490, 395, 90, 'poster', 'ms')], colour=YEL)
label('l_series', 'AFTER THE WHISTLE #1', 56, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
# sources (kept above the IG UI band)
label('l_srcA', 'SOURCES: FC BARCELONA · BBC SPORT', 24, 'typewriter_bold')
label('l_srcB', 'SOURCES: KINGS LEAGUE · SPORTSPRO · CINCO DIAS', 24, 'typewriter_bold')
label('l_srcC', 'SOURCES: CINCO DIAS · SPORTSPRO · BLOOMBERG', 24, 'typewriter_bold')
label('l_srcD', 'SOURCES: MUNDO DEPORTIVO · SPORT · WIKIPEDIA', 24, 'typewriter_bold')
s = nc.newsprint(1000, 520, columns=5, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('rb', depth=14, rim=9); export(s, 'news1')
s = nc.newsprint(760, 900, columns=4, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('lb', depth=14, rim=9); export(s, 'news2')
json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print(len(M), 'assets')
