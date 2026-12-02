"""M-01 collage assets. Reuses the helpers, board, football and discs from cs01/gen_assets.py."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
BLUE, GREEN = '#0B3FA8', '#2f8f4e'
LFC = [(PAPER, RED, 'knock', ''), (PAPER, None, RED, ''), (PAPER, RED, 'knock', ''), (NEWS, None, INK, 'text')]
CFC = [(PAPER, BLUE, 'knock', ''), (PAPER, None, BLUE, ''), (PAPER, BLUE, 'knock', ''), (NEWS, None, INK, 'tint')]

def ransom2(name, text, size, seed, styles):
    global CL
    keep = CL; CL = styles
    ransom(name, text, size, seed)
    CL = keep

ransom2('w_chelsea', 'CHELSEA', 150, 41, CFC)
ransom2('w_liverpool', 'LIVERPOOL', 130, 42, LFC)
ransom('w_same', 'SAME REASON', 104, 43)
ransom('w_empty', 'EMPTY', 190, 44)
ransom('w_stadium', 'STADIUM', 150, 45)
ransom2('w_liverpool2', 'LIVERPOOL', 150, 46, LFC)
ransom2('w_chelsea2', 'CHELSEA', 180, 47, CFC)
ransom('w_offside', 'OFFSIDE', 190, 31)
ransom('w_stories', 'STORIES', 190, 33)

def pitch(name, w=620, h=880):
    s = Sheet(w, h, GREEN, nc._seed(), N.PAPER_CORE)
    stripes = sum(s.rect(0, y, w, y + h / 12) for y in np.arange(0, h, h / 6))
    s.ink(stripes, '#1f6f3a', 0.28, spread=0)
    L = []
    m = 34
    L += [[(m, m), (w - m, m), (w - m, h - m), (m, h - m), (m, m)], [(m, h / 2), (w - m, h / 2)]]
    th = np.linspace(0, 2 * np.pi, 60)
    L.append([(w / 2 + 84 * np.cos(t), h / 2 + 84 * np.sin(t)) for t in th])
    for y0, d in ((m, 1), (h - m, -1)):
        L.append([(w / 2 - 170, y0), (w / 2 - 170, y0 + d * 140), (w / 2 + 170, y0 + d * 140), (w / 2 + 170, y0)])
        L.append([(w / 2 - 76, y0), (w / 2 - 76, y0 + d * 50), (w / 2 + 76, y0 + d * 50), (w / 2 + 76, y0)])
        L.append([(w / 2 + 70 * np.cos(t), y0 + d * (104 + 70 * np.sin(t))) for t in np.linspace(0.62, np.pi - 0.62, 20)])
    s.paint(lines_mask(h, w, L, 5.0), '#f4f1e6', 0.95)
    s.paint(s.rect(w / 2 - 5, h / 2 - 5, w / 2 + 5, h / 2 + 5), '#f4f1e6')
    s.cut_rect(2.0, 4.0)
    return export(s, name)
pitch('pitch')

label('to_let', 'TO LET', 150, 'poster', INK, YEL, pad=(0.34, 0.2))
label('n1892', '1892', 300, 'poster', INK, YEL, pad=(0.2, 0.13))
label('n1905', '1905', 300, 'poster', INK, YEL, pad=(0.2, 0.13))
label('l_anfield', 'ANFIELD', 90, 'poster', INK, PAPER, pad=(0.4, 0.26))
label('l_bridge', 'STAMFORD BRIDGE', 80, 'poster', INK, PAPER, pad=(0.4, 0.26))
label('l_everton', 'EVERTON', 96, 'poster', 'knock', PAPER, block=BLUE, pad=(0.36, 0.24))
label('l_fulham', 'FULHAM', 96, 'poster', INK, PAPER, pad=(0.36, 0.24))
label('l_noteam', 'A GROUND. NO TEAM.', 44, 'typewriter_bold')
label('l_f1892', 'FOUNDED 1892', 44, 'typewriter_bold')
label('l_f1905', 'FOUNDED 10 MARCH 1905', 40, 'typewriter_bold')
label('n_no', 'NO.', 230, 'poster', 'knock', PAPER, block=RED, pad=(0.26, 0.14))
label('l_sat', 'SATURDAY', 120, 'poster', INK, YEL, pad=(0.34, 0.22))
label('l_v', 'V', 150, 'poster', INK, PAPER, pad=(0.4, 0.2))
label('l_built', 'TWO CLUBS BUILT TO FILL A GROUND', 36, 'typewriter_bold')
label('l_more', 'MORE ON THE CHANNEL', 84, 'poster', INK, YEL, pad=(0.4, 0.28))
label('l_srcA', 'SOURCE: LIVERPOOL FC CLUB HISTORY', 26, 'typewriter_bold')
label('l_srcB', 'SOURCE: CHELSEA FC CLUB HISTORY', 26, 'typewriter_bold')

def paper(name, w, h, lines, colour=PAPER):
    s = Sheet(w, h, colour, nc._seed(), N.PAPER_CORE)
    for (t, x, y, size, face, anchor) in lines:
        s.text(t, x, y, size, face, INK, anchor)
    s.cut_rect(1.5, 2.5, snip=0.2)
    return export(s, name)
s = paper('rent', 420, 300, [('ANFIELD', 30, 54, 30, 'typewriter_bold', 'ls'), ('RENT', 210, 222, 190, 'poster', 'ms'),
                              ('DISPUTED, 1892', 210, 270, 24, 'typewriter_bold', 'ms')])
s = paper('offer', 470, 300, [('STAMFORD BRIDGE', 30, 54, 28, 'typewriter_bold', 'ls'), ('OFFER', 235, 205, 170, 'poster', 'ms'),
                               ('TO: FULHAM F.C.', 235, 262, 30, 'typewriter_bold', 'ms')])
s = nc.newsprint(1000, 520, columns=5, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('rb', depth=14, rim=9); export(s, 'news1')
s = nc.newsprint(760, 900, columns=4, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('lb', depth=14, rim=9); export(s, 'news2')
label('n_nobig', 'NO.', 330, 'poster', 'knock', PAPER, block=RED, pad=(0.24, 0.12))
label('l_same', 'SAME STORY.', 130, 'poster', INK, YEL, pad=(0.34, 0.2))
paper('q', 900, 380, [('WHICH CLUB HAD', 450, 165, 128, 'poster', 'ms'), ('THE STRANGER START?', 450, 320, 118, 'poster', 'ms')], colour=YEL)
json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print(len(M), 'assets')
