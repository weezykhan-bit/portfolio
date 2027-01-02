"""RF-00 collage assets (Rivalry File: Tottenham 3-4 Man City, FA Cup replay, 4 Feb 2004). Type, numbers and paper shapes only.
Helpers from cs01/gen_assets.py (board, ball, discs, label, stamp) and k01/gen_assets.py (ransom2, paper).
No photo, no match footage, no crests, no sponsor logos, no AI faces, nobody drawn. Shirts are plain paper shapes
(cream with navy lettering for Spurs, sky blue for City), no crest, no maker's mark, no squad numbers.
Every number and name here is in FACTS.md. Run with system python3 (PIL + the claude-drawing lib)."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
exec(_c[_c.index('def paper('):_c.index("paper('cabinet'")])
_s = open('../cs01/gen_assets.py').read(); exec(_s[_s.index('def stamp('):_s.index("stamp('stamp_free'")])
NAVY, SKY, GREEN, CARDY = '#132257', '#6CABDD', '#0a7a3e', '#FFD400'
T = 'typewriter_bold'
SPN = [(PAPER, NAVY, 'knock', ''), (PAPER, None, NAVY, ''), (NEWS, None, INK, 'text'), (YEL, None, INK, ''), (PAPER, BLACK, 'knock', '')]
SPC = [(PAPER, SKY, 'knock', ''), (PAPER, None, INK, ''), (NEWS, None, INK, 'text'), (YEL, None, INK, ''), (PAPER, BLACK, 'knock', '')]


# ---------------------------------------------------------------- the scoreboard: a black board, two names, digit cards laid on top
def board_(name='sb', w=960, h=560):
    s = Sheet(w, h, PAPER, nc._seed(), N.PAPER_CORE)
    m = np.clip(s.text_mask('TOTTENHAM', 250, 118, 88, 'poster', 'ms') + s.text_mask('MAN CITY', 710, 118, 88, 'poster', 'ms')
                + s.rect(455, 330, 505, 352) + s.rect(70, 150, 430, 156) + s.rect(530, 150, 890, 156), 0, 1)
    s.block(0, 0, w, h, '#141210', minus=m)
    s.cut_rect(1.5, 2.5)
    return export(s, name)


def digit(name, ch, bg, fg=INK, block=None, w=300, h=340):
    s = Sheet(w, h, bg, nc._seed(), N.PAPER_CORE)
    m = s.text_mask(ch, w / 2, h - 42, 330, 'poster', 'ms')
    if block is not None: s.block(0, 0, w, h, block, minus=m)
    else: s.ink(m, fg, 0.95)
    s.cut_rect(1.5, 2.5)
    return export(s, name)


board_()
digit('dg_s3', '3', PAPER)                                   # Spurs' 3 never changes
for ch in '0123': digit(f'dg_c{ch}', ch, YEL)
digit('dg_c4', '4', PAPER, block=RED)                        # the winner

# ---------------------------------------------------------------- S0 hook
label('l_ht', 'HALF-TIME', 150, 'poster', INK, YEL, pad=(0.24, 0.12))
label('l_10men', 'MAN CITY: 10 MEN', 118, 'poster', 'knock', PAPER, block=RED, pad=(0.24, 0.14))
label('l_won', 'CITY WON', 180, 'poster', 'knock', PAPER, block=GREEN, pad=(0.24, 0.12))
label('l_ft0', 'FULL TIME: TOTTENHAM 3-4 MAN CITY', 30, T)
# ---------------------------------------------------------------- S1 when and where
label('l_facup', 'FA CUP', 200, 'poster', 'knock', PAPER, block=BLACK, pad=(0.22, 0.1))
label('l_replay', 'FOURTH-ROUND REPLAY', 84, 'poster', INK, PAPER, pad=(0.28, 0.18))
label('l_date', '4 FEB 2004', 190, 'poster', INK, YEL, pad=(0.22, 0.1))
label('l_whl', 'WHITE HART LANE', 112, 'poster', 'knock', PAPER, block=NAVY, pad=(0.26, 0.16))
label('l_first', 'FIRST GAME, 25 JAN: MAN CITY 1-1 TOTTENHAM', 28, T)
# ---------------------------------------------------------------- S2 three nil
label('g_king', "KING 2'", 150, 'poster', INK, PAPER, pad=(0.24, 0.12))
label('g_keane', "KEANE 19'", 150, 'poster', 'knock', PAPER, block=NAVY, pad=(0.24, 0.12))
label('g_ziege', "ZIEGE 43'", 150, 'poster', INK, PAPER, pad=(0.24, 0.12))
label('n_30', '3-0', 330, 'poster', INK, YEL, pad=(0.2, 0.08))
label('l_spurs', 'SPURS', 130, 'poster', 'knock', PAPER, block=NAVY, pad=(0.26, 0.14))
# ---------------------------------------------------------------- S3 Anelka
ransom2('w_anelka', 'ANELKA', 170, 52, SPC)
label('l_injured', 'OFF INJURED', 170, 'poster', 'knock', PAPER, block=RED, pad=(0.24, 0.12))
label('l_fh', 'FIRST HALF', 100, 'poster', INK, YEL, pad=(0.28, 0.16))
label('l_topsc', "CITY'S TOP SCORER", 80, 'poster', INK, PAPER, pad=(0.28, 0.18))
label('l_sub', 'REPLACED BY JON MACKEN', 40, T)
# ---------------------------------------------------------------- S4 Barton
label('l_whistle', 'HALF-TIME WHISTLE', 104, 'poster', INK, YEL, pad=(0.26, 0.16))
label('l_barton', 'JOEY BARTON', 150, 'poster', 'knock', PAPER, block=BLACK, pad=(0.24, 0.12))
label('l_sentoff', 'SENT OFF', 210, 'poster', 'knock', PAPER, block=RED, pad=(0.22, 0.1))
label('l_reason', 'REPORTED: SECOND YELLOW CARD, FOR DISSENT', 36, T)
label('l_10', '10 MEN', 150, 'poster', INK, PAPER, pad=(0.24, 0.12))
# ---------------------------------------------------------------- S5 Keegan
label('l_keegan', 'KEVIN KEEGAN', 140, 'poster', 'knock', PAPER, block=BLACK, pad=(0.24, 0.14))
label('l_mgr', 'MAN CITY MANAGER · TO HIS COACH', 40, T)
label('l_down', '3-0 DOWN. A MAN DOWN.', 92, 'poster', INK, YEL, pad=(0.28, 0.16))
label('q1', "“WHERE'S THE", 150, 'poster', INK, PAPER, pad=(0.22, 0.14))
label('q2', 'NEAREST', 150, 'poster', INK, PAPER, pad=(0.22, 0.14))
label('q3', 'JOB CENTRE?”', 150, 'poster', 'knock', PAPER, block=RED, pad=(0.22, 0.14))
label('l_qsrc', 'AS REPORTED BY THE GUARDIAN, 5 FEB 2004', 28, T)
# ---------------------------------------------------------------- S6 the second half
label('l_2nd', 'SECOND HALF', 150, 'poster', INK, YEL, pad=(0.24, 0.12))
label('g_distin', "DISTIN 48'", 120, 'poster', 'knock', PAPER, block=SKY, pad=(0.24, 0.14))
label('g_bosvelt', 'BOSVELT', 120, 'poster', 'knock', PAPER, block=SKY, pad=(0.24, 0.14))
label('g_swp', "WRIGHT-PHILLIPS 80'", 92, 'poster', 'knock', PAPER, block=SKY, pad=(0.24, 0.16))
label('l_ten6', 'CITY STILL HAVE 10 MEN', 40, T)
# ---------------------------------------------------------------- S7 Macken
label('l_stop', 'STOPPAGE TIME', 130, 'poster', 'knock', PAPER, block=BLACK, pad=(0.24, 0.14))
label('n_90', '90+', 150, 'poster', INK, YEL, pad=(0.24, 0.12))
ransom2('w_macken', 'MACKEN', 170, 77, SPC)
label('l_header', 'HEADER', 170, 'poster', 'knock', PAPER, block=RED, pad=(0.24, 0.12))
label('l_onfor', 'ON FOR ANELKA', 84, 'poster', INK, PAPER, pad=(0.28, 0.18))
label('l_ft', 'FULL TIME: TOTTENHAM 3-4 MAN CITY', 30, T)
# ---------------------------------------------------------------- S8 Sunday
label('l_again', 'THEY MEET AGAIN', 130, 'poster', 'knock', PAPER, block=BLACK, pad=(0.24, 0.14))
label('l_sun', 'SUNDAY 3 JANUARY 2027', 100, 'poster', INK, YEL, pad=(0.26, 0.16))
label('l_fix', 'MAN CITY v TOTTENHAM', 104, 'poster', INK, PAPER, pad=(0.26, 0.16))
label('l_pl', 'PREMIER LEAGUE', 80, 'poster', 'knock', PAPER, block=RED, pad=(0.28, 0.18))
# ---------------------------------------------------------------- S9 share prompt + credits
label('l_send', 'SEND THIS TO', 150, 'poster', INK, YEL, pad=(0.26, 0.14))
label('l_fan', 'A SPURS FAN', 190, 'poster', 'knock', PAPER, block=NAVY, pad=(0.22, 0.12))
label('l_srcA', 'SOURCES: BBC SPORT · THE GUARDIAN · SKY SPORTS · UEFA.COM · ESPN', 22, T)
label('l_drawn', 'NO MATCH FOOTAGE · NO PHOTOS · EVERY GRAPHIC IS OUR OWN DRAWING', 22, T)
label('l_notaff', 'NOT AFFILIATED WITH TOTTENHAM HOTSPUR, MANCHESTER CITY OR THE FA', 22, T)
s = nc.newsprint(1000, 520, columns=5, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('rb', depth=14, rim=9); export(s, 'news1')
s = nc.newsprint(760, 900, columns=4, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('lb', depth=14, rim=9); export(s, 'news2')

SHIRT = [(170, 8), (210, 44), (310, 44), (350, 8), (512, 78), (466, 214), (398, 180), (398, 522), (122, 522),
         (122, 180), (54, 214), (8, 78)]


def shirt(name, word, colour=None, ink=NAVY):
    """plain paper shirt: no crest, no sponsor, no number. colour=None -> cream shirt with inked word; else colour printed round the word"""
    w, h = 520, 530
    s = Sheet(w, h, '#f7f5ee', nc._seed(), N.PAPER_CORE)
    m = s.text_mask(word, w / 2, 330, 96, 'poster', 'ms')
    if colour: s.block(0, 0, w, h, colour, minus=m)
    else:
        s.ink(m, ink, 0.95)
        s.ink(np.clip(s.rect(122, 500, 398, 522) + s.rect(205, 40, 315, 56), 0, 1), ink, 0.95)   # navy hem and collar trim
    s.cut(SHIRT)
    return export(s, name)
shirt('shirt_spurs', 'SPURS')
shirt('shirt_city', 'CITY', SKY)


def card(name, colour, w=210, h=290):
    s = Sheet(w, h, colour, nc._seed(), N.PAPER_CORE); s.cut_rect(2.0, 2.0); return export(s, name)
card('card_red', RED); card('card_yel', CARDY, 150, 210)


def clock(R=190):
    S = 2 * R + 20; c = R + 10
    s = Sheet(S, S, PAPER, nc._seed(), N.PAPER_CORE)
    ticks = []
    for k in range(60):
        a = k / 60 * 2 * np.pi; r0 = R - (34 if k % 15 == 0 else 22 if k % 5 == 0 else 10)
        ticks.append(([(c + np.sin(a) * r0, c - np.cos(a) * r0), (c + np.sin(a) * (R - 8), c - np.cos(a) * (R - 8))], k))
    s.ink(lines_mask(S, S, [p for p, k in ticks if k % 5 == 0], 7), INK, 0.95)
    s.ink(lines_mask(S, S, [p for p, k in ticks if k % 5], 2.5), INK, 0.8)
    s.text('45', c - R + 78, c + 18, 50, 'poster', INK, 'ms'); s.text('90', c, c - R + 92, 50, 'poster', INK, 'ms')
    ring = poly_mask(S, S, [(c + np.cos(t) * R, c + np.sin(t) * R) for t in np.linspace(0, 2 * np.pi, 90)]) \
        - poly_mask(S, S, [(c + np.cos(t) * (R - 7), c + np.sin(t) * (R - 7)) for t in np.linspace(0, 2 * np.pi, 90)])
    s.ink(np.clip(ring, 0, 1), INK, 0.95)
    s.cut([(c + np.cos(t) * R, c + np.sin(t) * R) for t in np.linspace(0, 2 * np.pi, 72, endpoint=False)])
    export(s, 'clock')
    # the hand: a red strip in the top half of a tall transparent sheet, so it turns about the clock centre
    hw, hh = 40, 2 * (R - 40)
    s = Sheet(hw, hh, RED, nc._seed(), N.PAPER_CORE)
    s.cut([(hw / 2 - 6, 4), (hw / 2 + 6, 4), (hw / 2 + 15, hh / 2 + 16), (hw / 2 - 15, hh / 2 + 16)])
    export(s, 'hand')
clock()
json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print(len(M), 'assets')
for k, v in M.items():
    if isinstance(v, list) and v[0] > 1040: print('WIDE', k, v)
    if isinstance(v, dict) and v['width'] > 1000: print('WIDEWORD', k, v['width'])
