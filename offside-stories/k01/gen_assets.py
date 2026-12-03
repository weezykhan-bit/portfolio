"""K-01 collage assets (Kane). Reuses helpers, board, football and discs from cs01/gen_assets.py. No photos, no faces."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
NAVY, GOLD = '#132257', '#D4A017'
SP = [(PAPER, NAVY, 'knock', ''), (PAPER, None, NAVY, ''), (NEWS, None, INK, 'text'), (PAPER, NAVY, 'knock', '')]
def ransom2(name, text, size, seed, styles):
    global CL
    keep = CL; CL = styles; ransom(name, text, size, seed); CL = keep
ransom('w_kane', 'KANE', 230, 61)
ransom2('w_tottenham', 'TOTTENHAM', 118, 62, SP)
ransom('w_offside', 'OFFSIDE', 190, 31)
ransom('w_stories', 'STORIES', 190, 33)
disc('disc_gold', 330, GOLD)

def shirt(name, colour, num, nm, ink):
    w, h = 520, 530
    s = Sheet(w, h, colour, nc._seed(), N.PAPER_CORE)
    s.text(nm, w / 2, 150, 70, 'poster', ink, 'ms')
    s.text(num, w / 2, 400, 260, 'poster', ink, 'ms')
    s.cut([(170, 8), (210, 44), (310, 44), (350, 8), (512, 78), (466, 214), (398, 180), (398, 522), (122, 522),
           (122, 180), (54, 214), (8, 78)])
    return export(s, name)
shirt('shirt_spurs', '#f7f5ee', '10', 'KANE', NAVY)

def tag(name, club, year, colour, kind='LOAN'):
    w, h = 470, 230
    s = Sheet(w, h, colour, nc._seed(), N.PAPER_CORE)
    s.text(kind, 70, 62, 30, 'typewriter_bold', INK, 'ls', alpha=0.85)
    s.text(year, w - 30, 62, 30, 'typewriter_bold', INK, 'rs', alpha=0.85)
    s.rule(60, 78, w - 26, 78, 2.0)
    s.text(club, (w + 40) / 2, 175, 82 if len(club) < 10 else 64, 'poster', INK, 'ms')
    s.cut([(0, 50), (44, 0), (w, 0), (w, h), (44, h), (0, h - 50)])
    s.mask *= 1 - s.rect(14, h / 2 - 13, 40, h / 2 + 13)
    return export(s, name)
tag('t_orient', 'LEYTON ORIENT', '2011', PAPER)
tag('t_millwall', 'MILLWALL', '2012', YEL)
tag('t_norwich', 'NORWICH', '2012', NEWS)
tag('t_leicester', 'LEICESTER', '2013', PAPER)

_c=open('../cs01/gen_assets.py').read(); exec(_c[_c.index('def stamp('):_c.index("stamp('stamp_free'")])
stamp('stamp_loan', 'ON LOAN', 120, 470, 190)
label('n_x4', '4 TIMES', 200, 'poster', INK, YEL, pad=(0.26, 0.16))
label('l_loaned', 'LOANED OUT', 120, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.2))
label('n_no1', 'No.1', 280, 'poster', INK, YEL, pad=(0.24, 0.14))
label('l_topscorer', 'ALL-TIME TOP SCORER', 52, 'typewriter_bold')
label('l_chance', 'FINALLY, A CHANCE', 64, 'typewriter_bold')

def paper(name, w, h, lines, colour=PAPER):
    s = Sheet(w, h, colour, nc._seed(), N.PAPER_CORE)
    for (t, x, y, size, face, anchor) in lines: s.text(t, x, y, size, face, INK, anchor)
    s.cut_rect(1.5, 2.5, snip=0.2)
    return export(s, name)
paper('cabinet', 520, 420, [('TROPHY CABINET', 30, 60, 34, 'typewriter_bold', 'ls'), ('0', 260, 360, 300, 'poster', 'ms')])
label('n_nothing', 'NOTHING.', 170, 'poster', 'knock', PAPER, block=RED, pad=(0.28, 0.16))
label('n2023', '2023', 300, 'poster', INK, YEL, pad=(0.2, 0.13))
label('l_bayern', 'BAYERN MUNICH', 110, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.2))
tag('t_munich', 'MUNICH', '2023', PAPER, 'TRANSFER')
label('l_ballon', "BALLON D'OR 2026", 96, 'poster', INK, PAPER, pad=(0.34, 0.22))
label('l_winner', 'WINNER: HARRY KANE', 52, 'typewriter_bold')
label('l_first', 'FIRST ENGLISHMAN SINCE', 70, 'poster', INK, PAPER, pad=(0.36, 0.24))
label('n2001', '2001', 280, 'poster', INK, YEL, pad=(0.2, 0.13))
label('l_owen', 'MICHAEL OWEN', 90, 'poster', 'knock', PAPER, block=NAVY, pad=(0.32, 0.2))
label('l_srcA', 'SOURCES: SKY SPORTS · LONDON MUSEUM', 26, 'typewriter_bold')
label('l_srcB', "SOURCE: BALLON D'OR, 26 OCT 2026", 26, 'typewriter_bold')
paper('q', 920, 400, [('WOULD HE HAVE WON IT', 460, 160, 104, 'poster', 'ms'), ('AT TOTTENHAM?', 460, 300, 120, 'poster', 'ms')], colour=YEL)
label('l_yesno', 'YES OR NO?', 130, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.2))
s = nc.newsprint(1000, 520, columns=5, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('rb', depth=14, rim=9); export(s, 'news1')
s = nc.newsprint(760, 900, columns=4, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('lb', depth=14, rim=9); export(s, 'news2')
json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print(len(M), 'assets')
