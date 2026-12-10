"""ST-05 collage assets (Kylian Mbappé: turned down Real Madrid in 2022, joined for free in 2024, the unpaid-wages ruling).
Helpers from cs01/gen_assets.py (board, discs, label, ransom, stamp), k01/gen_assets.py (ransom2, paper).
GRAPHIC ONLY: no photo of anyone (no CC BY / CC0 licence could be verified on 10 Dec 2026: Wikimedia Commons is not
reachable from this machine), no AI faces, nobody is drawn. The hero is a plain paper shirt with the name only (no squad
number, no crest, no sponsor). No PSG / Real Madrid / UEFA crest (non-free): paper strips in club colours name the clubs,
as ST-02 and ST-04 did for Barcelona. Payslip, contract and star are our own drawings with no real layout copied."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
exec(_c[_c.index('def paper('):_c.index("paper('cabinet'")])
_s = open('../cs01/gen_assets.py').read(); exec(_s[_s.index('def stamp('):_s.index("stamp('stamp_free'")])
NAVY, PRED, GREEN, GOLD, RNAVY = '#004170', '#DA291C', '#0a7a3e', '#C9A227', '#1C2C5B'
SP = [(PAPER, NAVY, 'knock', ''), (PAPER, None, PRED, ''), (NEWS, None, INK, 'text'), (PAPER, PRED, 'knock', ''), (PAPER, None, INK, ''), (YEL, None, INK, '')]

# ---------------------------------------------------------------- lettering
ransom2('w_mbappe', 'MBAPPÉ', 190, 95, SP)
label('n2022', '2022', 230, 'poster', INK, YEL, pad=(0.22, 0.1))
label('l_claim', 'TURNED DOWN REAL MADRID', 104, 'poster', 'knock', PAPER, block=RED, pad=(0.26, 0.18))
label('n2024', '2024', 230, 'poster', INK, YEL, pad=(0.22, 0.1))
label('l_joined', 'JOINED REAL MADRID', 84, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
label('l_nophoto', 'NO PHOTOS · OUR DRAWINGS', 22, 'typewriter_bold')
label('l_may22', 'MAY 2022', 170, 'poster', INK, YEL, pad=(0.24, 0.12))
label('l_until', 'ANNOUNCED BY PSG: STAYS UNTIL 2025', 38, 'typewriter_bold')
label('l_ranout', 'CONTRACT RAN OUT', 100, 'poster', 'knock', PAPER, block=BLACK, pad=(0.28, 0.18))
label('n256', '256 GOALS', 150, 'poster', INK, YEL, pad=(0.24, 0.12))
label('l_record', "PSG'S ALL-TIME TOP SCORER", 76, 'poster', 'knock', PAPER, block=PRED, pad=(0.3, 0.2))
label('l_nofee', 'NO TRANSFER FEE', 96, 'poster', INK, PAPER, pad=(0.3, 0.2))
label('l_psgsays', "PSG'S POSITION:", 90, 'poster', INK, YEL, pad=(0.3, 0.2))
label('l_disputed', 'MBAPPÉ DISPUTED THIS', 38, 'typewriter_bold')
label('l_dec25', '16 DECEMBER 2025', 120, 'poster', INK, YEL, pad=(0.26, 0.14))
label('l_court', 'PARIS LABOUR COURT', 116, 'poster', 'knock', PAPER, block=BLACK, pad=(0.26, 0.16))
label('n61', '€61M', 330, 'poster', INK, YEL, pad=(0.2, 0.08))
label('l_rep', 'REPORTED', 70, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.2))
label('l_wages', 'UNPAID WAGES AND BONUSES · REPORTED AS €60-61M', 30, 'typewriter_bold')
label('l_feb26', 'FEBRUARY 2026', 84, 'poster', INK, YEL, pad=(0.28, 0.18))
label('l_2425', '2024-25', 190, 'poster', INK, YEL, pad=(0.22, 0.1))
label('l_after', 'THE SEASON AFTER HE LEFT', 84, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
label('l_ucl', 'WON THE CHAMPIONS LEAGUE', 92, 'poster', 'knock', PAPER, block=PRED, pad=(0.28, 0.18))
label('l_tomorrow', 'TOMORROW', 110, 'poster', INK, YEL, pad=(0.32, 0.2))
label('l_next1', 'MESSI QUIT ARGENTINA IN 2016', 74, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.22))
label('l_next2', 'AFTER MISSING A FINAL PENALTY', 62, 'poster', INK, PAPER, pad=(0.32, 0.22))
label('l_srcA', 'SOURCES: REUTERS · AFP / LE MONDE · PA · CNN · MARCA', 22, 'typewriter_bold')
label('l_drawn', 'NO PHOTOS: ALL GRAPHICS ARE OUR OWN DRAWINGS · AMOUNT AS REPORTED', 22, 'typewriter_bold')
label('l_notaff', 'NOT AFFILIATED WITH PSG, REAL MADRID OR UEFA', 22, 'typewriter_bold')
stamp('stamp_free', 'FREE', 150, 400, 190)
stamp('stamp_signed', 'SIGNED', 120, 420, 190, GREEN)
stamp('stamp_unpaid', 'UNPAID', 130, 460, 200)
stamp('stamp_ordered', 'ORDERED TO PAY', 96, 640, 180)
stamp('stamp_noappeal', 'NO APPEAL', 104, 500, 180, GREEN)
paper('deal', 700, 440, [('CONTRACT', 350, 130, 120, 'poster', 'ms'), ('KYLIAN MBAPPÉ', 350, 225, 46, 'typewriter_bold', 'ms'),
                         ('PARIS SAINT-GERMAIN', 350, 290, 46, 'typewriter_bold', 'ms'), ('x ______________', 350, 380, 46, 'typewriter_bold', 'ms')], colour=PAPER)
paper('payslip', 720, 470, [('PAYSLIP', 360, 120, 110, 'poster', 'ms'), ('FINAL WAGES ........', 360, 225, 46, 'typewriter_bold', 'ms'),
                            ('BONUSES ............', 360, 300, 46, 'typewriter_bold', 'ms'), ('PAID: ______', 360, 400, 46, 'typewriter_bold', 'ms')], colour=NEWS)
paper('waive', 900, 320, [('HE HAD AGREED', 450, 135, 64, 'typewriter_bold', 'ms'),
                          ('TO GIVE THEM UP', 450, 230, 64, 'typewriter_bold', 'ms')], colour=PAPER)
paper('q', 960, 420, [('WHO WON THE SPLIT:', 480, 175, 132, 'poster', 'ms'), ('MBAPPÉ OR PSG?', 480, 350, 156, 'poster', 'ms')], colour=YEL)
s = nc.newsprint(1000, 520, columns=5, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('rb', depth=14, rim=9); export(s, 'news1')
s = nc.newsprint(760, 900, columns=4, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('lb', depth=14, rim=9); export(s, 'news2')


# ---------------------------------------------------------------- club strips (name the club; no crest)
def strip_psg(name='strip_psg', w=800, h=200):
    s = Sheet(w, h, PAPER, nc._seed(), N.PAPER_CORE)
    m = s.text_mask('PARIS SAINT-GERMAIN', w / 2, h / 2 + 32, 92, 'poster', 'ms')
    s.block(0, 30, w, h - 30, NAVY, minus=m); s.block(0, h - 30, w, h, PRED)
    s.block(0, 0, w, 30, PRED); s.cut_rect(1.5, 2.5)
    return export(s, name)


def strip_real(name='strip_real', w=760, h=200):
    s = Sheet(w, h, '#ffffff', nc._seed(), N.PAPER_CORE)
    s.block(0, 0, w, 26, GOLD); s.block(0, h - 26, w, h, GOLD)
    s.text('REAL MADRID', w / 2, h / 2 + 38, 112, 'poster', RNAVY, 'ms')
    s.cut_rect(1.5, 2.5)
    return export(s, name)
strip_psg(); strip_real()


# ---------------------------------------------------------------- paper shirts (name only: no number, crest or sponsor)
SHIRT = [(170, 8), (210, 44), (310, 44), (350, 8), (512, 78), (466, 214), (398, 180), (398, 522), (122, 522),
         (122, 180), (54, 214), (8, 78)]


def shirt_psg(name='sh_psg'):
    w, h = 520, 530
    s = Sheet(w, h, PAPER, nc._seed(), N.PAPER_CORE)
    m = s.text_mask('MBAPPÉ', w / 2, 300, 104, 'poster', 'ms')
    s.block(0, 0, 222, h, NAVY, minus=m); s.block(298, 0, w, h, NAVY, minus=m); s.block(222, 0, 298, 330, NAVY, minus=m)
    s.block(222, 330, 298, h, PRED)
    s.cut(SHIRT); return export(s, name)


def shirt_real(name='sh_real'):
    w, h = 520, 530
    s = Sheet(w, h, '#ffffff', nc._seed(), N.PAPER_CORE)
    s.text('MBAPPÉ', w / 2, 300, 104, 'poster', RNAVY, 'ms')
    s.block(122, 500, 398, 522, GOLD)
    s.cut(SHIRT); return export(s, name)
shirt_psg(); shirt_real()


# ---------------------------------------------------------------- a plain cut-paper star (ours; not a trophy or a logo)
def star(name='star', R=230):
    s = Sheet(2 * R + 20, 2 * R + 20, YEL, nc._seed(), N.PAPER_CORE)
    c = R + 10
    s.cut([(c + np.sin(a) * (R if k % 2 == 0 else R * 0.42), c - np.cos(a) * (R if k % 2 == 0 else R * 0.42))
           for k, a in enumerate(np.linspace(0, 2 * np.pi, 10, endpoint=False))])
    return export(s, name)
star()
json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print(len(M), 'assets')
