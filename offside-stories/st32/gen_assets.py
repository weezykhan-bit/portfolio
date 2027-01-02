"""ST-32 collage assets (Florian Wirtz: from "flop" to hit, what changed?). Typography, numbers and paper shapes only.
Helpers from cs01/gen_assets.py (board, ball, discs, label, stamp) and k01/gen_assets.py (ransom2, paper).
No photo (no CC BY / CC0 picture of Wirtz was confirmed on the day), no match footage, no crests, no sponsor logos,
no AI faces, nobody drawn. The shirt is a plain red paper shirt-back (WIRTZ 7), no crest, no maker's mark.
Every number here is in FACTS.md. Run with system python3 (PIL + the claude-drawing lib)."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
exec(_c[_c.index('def paper('):_c.index("paper('cabinet'")])
_s = open('../cs01/gen_assets.py').read(); exec(_s[_s.index('def stamp('):_s.index("stamp('stamp_free'")])
LRED, GREEN = '#C8102E', '#0a7a3e'
SP = [(PAPER, LRED, 'knock', ''), (PAPER, None, LRED, ''), (NEWS, None, INK, 'text'), (YEL, None, INK, ''), (PAPER, BLACK, 'knock', '')]
T = 'typewriter_bold'


def fit(text, width, face='poster'):
    return width / text_width(text, 100, face) * 100


# ---------------------------------------------------------------- S0 hook: the fee owns the frame
def fee(name='n116', w=1030, h=830):
    s = Sheet(w, h, YEL, nc._seed(), N.PAPER_CORE)
    s.text('UP TO A REPORTED', w / 2, 92, 62, T, INK, 'ms')
    s.rule(50, 122, w - 50, 122, 4, INK)
    sz = fit('£116m', w - 110)
    capH = -font('poster', sz).getbbox('H', anchor='ls')[1]
    K = 1.5                                                      # the number is stretched tall so it owns the frame
    m0 = s.text_mask('£116m', w / 2, 20 + capH, sz, 'poster', 'ms')
    rows = int(capH + 40); tall = int(rows * K)
    band = Image.fromarray((np.clip(m0[:rows], 0, 1) * 255).astype(np.uint8)).resize((s.w, tall), Image.LANCZOS)
    m = np.zeros_like(m0); m[140:140 + tall] = np.asarray(band, float)[:, :m.shape[1]] / 255
    s.ink(m, INK, 0.95)
    s.rule(50, 140 + tall + 6, w - 50, 140 + tall + 6, 4, INK)
    s.text('INITIAL FEE: A REPORTED £100m', w / 2, h - 40, 44, T, INK, 'ms')
    s.cut_rect(1.5, 2.5)
    print('fee: number height', round(capH * K), 'sheet needs', 140 + tall + 100)
    return export(s, name)
fee()
ransom2('w_wirtz', 'WIRTZ', 190, 32, SP)
label('l_claim', '15 GAMES · 0 GOALS · 0 ASSISTS', 82, 'poster', 'knock', PAPER, block=BLACK, pad=(0.28, 0.2))
label('l_from', 'LIVERPOOL SIGNED HIM FROM BAYER LEVERKUSEN · SUMMER 2025', 26, T)
# ---------------------------------------------------------------- S1 fifteen games, nothing
label('l_15', 'FIRST 15 PREMIER LEAGUE GAMES', 84, 'poster', INK, YEL, pad=(0.28, 0.16))
label('n_0g', '0 GOALS', 230, 'poster', 'knock', PAPER, block=LRED, pad=(0.22, 0.1))
label('n_0a', '0 ASSISTS', 200, 'poster', 'knock', PAPER, block=BLACK, pad=(0.22, 0.1))
label('l_called', 'PEOPLE CALLED HIM A', 66, 'poster', INK, PAPER, pad=(0.3, 0.2))
stamp('stamp_flop', 'FLOP', 190, 500, 250)
label('l_firstgoal', 'FIRST LIVERPOOL GOAL: 27 DEC 2025 · 2-1 v WOLVES', 28, T)
# ---------------------------------------------------------------- S2 the quote (Carragher, word for word)
label('l_carra', 'JAMIE CARRAGHER', 124, 'poster', 'knock', PAPER, block=BLACK, pad=(0.26, 0.16))
label('l_autumn', 'AUTUMN 2026', 76, 'poster', INK, YEL, pad=(0.3, 0.18))
label('q1', '“WIRTZ WOULD NOT', 138, 'poster', INK, PAPER, pad=(0.22, 0.14))
label('q2', 'BE IN MY', 138, 'poster', INK, PAPER, pad=(0.22, 0.14))
label('q3', 'LIVERPOOL TEAM.”', 138, 'poster', 'knock', PAPER, block=LRED, pad=(0.22, 0.14))
# ---------------------------------------------------------------- S3 November, Palace
ransom2('w_nov', 'NOVEMBER', 138, 41, SP)
label('n2026', '2026', 170, 'poster', INK, YEL, pad=(0.24, 0.12))
label('l_palace', '8 NOV · CRYSTAL PALACE 1-3 LIVERPOOL', 62, 'poster', INK, PAPER, pad=(0.3, 0.2))
label('n_1g', '1 GOAL', 170, 'poster', 'knock', PAPER, block=LRED, pad=(0.24, 0.12))
label('n_1a', '1 ASSIST', 170, 'poster', 'knock', PAPER, block=BLACK, pad=(0.24, 0.12))
# ---------------------------------------------------------------- S4 Man United
label('l_22nov', '22 NOV 2026', 130, 'poster', INK, YEL, pad=(0.24, 0.12))
label('l_utd', 'LIVERPOOL v MAN UNITED', 100, 'poster', 'knock', PAPER, block=BLACK, pad=(0.28, 0.18))
label('n_40', '4-0', 420, 'poster', 'knock', PAPER, block=LRED, pad=(0.2, 0.08))
label('l_again', 'WIRTZ: 1 GOAL · 1 ASSIST', 92, 'poster', INK, PAPER, pad=(0.3, 0.2))
# ---------------------------------------------------------------- S5 ten chances
label('n_10', '10', 560, 'poster', INK, YEL, pad=(0.2, 0.07))
label('l_chances', 'CHANCES CREATED', 130, 'poster', 'knock', PAPER, block=BLACK, pad=(0.26, 0.16))
label('l_open', 'FROM OPEN PLAY · IN ONE MATCH', 56, 'poster', INK, PAPER, pad=(0.3, 0.2))
label('l_most', 'MOST IN A PREMIER LEAGUE MATCH SINCE 2015', 58, 'poster', 'knock', PAPER, block=LRED, pad=(0.3, 0.22))
# ---------------------------------------------------------------- S6 Player of the Month
label('l_pl', 'PREMIER LEAGUE', 60, 'poster', INK, PAPER, pad=(0.32, 0.2))
label('l_potm', 'PLAYER OF THE MONTH', 118, 'poster', 'knock', PAPER, block=BLACK, pad=(0.26, 0.16))
label('l_nov26', 'NOVEMBER 2026', 110, 'poster', INK, YEL, pad=(0.26, 0.14))
stamp('stamp_first', 'HIS FIRST', 120, 540, 190, GREEN)
# ---------------------------------------------------------------- S7 Villa away
label('l_30dec', '30 DEC 2026', 130, 'poster', INK, YEL, pad=(0.24, 0.12))
label('l_villa', 'ASTON VILLA v LIVERPOOL', 96, 'poster', 'knock', PAPER, block=BLACK, pad=(0.28, 0.18))
label('l_20down', '2-0 DOWN', 170, 'poster', 'knock', PAPER, block=LRED, pad=(0.24, 0.12))
label('n_v1g', '1 GOAL', 140, 'poster', INK, PAPER, pad=(0.26, 0.14))
label('n_v2a', '2 ASSISTS', 140, 'poster', 'knock', PAPER, block=BLACK, pad=(0.26, 0.14))
label('n_52', '5-2', 300, 'poster', INK, YEL, pad=(0.22, 0.09))
label('l_ft', 'FULL TIME: ASTON VILLA 2-5 LIVERPOOL', 30, T)
# ---------------------------------------------------------------- S8 what changed
paper('q', 960, 420, [('SO WHAT', 480, 190, 180, 'poster', 'ms'), ('CHANGED?', 480, 370, 180, 'poster', 'ms')], colour=YEL)
label('l_numbers', 'WHAT THE NUMBERS SAY', 40, T)
label('l_along', 'CREATING CHANCES ALL ALONG', 88, 'poster', 'knock', PAPER, block=BLACK, pad=(0.28, 0.18))
label('l_poor', 'EVEN DURING THE POOR RUN', 60, 'poster', INK, PAPER, pad=(0.3, 0.2))
label('l_caught', 'THE END PRODUCT CAUGHT UP', 92, 'poster', 'knock', PAPER, block=LRED, pad=(0.28, 0.18))
label('l_srcB', 'ANALYSIS: BBC SPORT · OPTA ANALYST', 26, T)
# ---------------------------------------------------------------- S9 share prompt + credits
label('l_send', 'SEND THIS TO', 120, 'poster', INK, YEL, pad=(0.28, 0.16))
label('l_fan', 'THE LIVERPOOL FAN', 138, 'poster', 'knock', PAPER, block=LRED, pad=(0.24, 0.14))
label('l_sold', 'WHO WANTED HIM SOLD', 112, 'poster', 'knock', PAPER, block=BLACK, pad=(0.26, 0.16))
label('l_srcA', 'SOURCES: PREMIER LEAGUE · BBC SPORT · OPTA ANALYST · THE ATHLETIC', 22, T)
label('l_drawn', 'NO MATCH FOOTAGE · NO PHOTOS · EVERY GRAPHIC IS OUR OWN DRAWING', 22, T)
label('l_notaff', 'NOT AFFILIATED WITH LIVERPOOL FC OR THE PREMIER LEAGUE', 22, T)
s = nc.newsprint(1000, 520, columns=5, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('rb', depth=14, rim=9); export(s, 'news1')
s = nc.newsprint(760, 900, columns=4, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('lb', depth=14, rim=9); export(s, 'news2')


# ---------------------------------------------------------------- plain paper shirt-back (generic: no crest, no sponsor)
def shirt(name='shirt', nm='WIRTZ', num='7'):
    w, h = 520, 530
    s = Sheet(w, h, '#f7f5ee', nc._seed(), N.PAPER_CORE)            # cream paper; the red is printed round the letters
    m = np.clip(s.text_mask(nm, w / 2, 160, 78, 'poster', 'ms') + s.text_mask(num, w / 2, 420, 290, 'poster', 'ms'), 0, 1)
    s.block(0, 0, w, h, LRED, minus=m)
    s.cut([(170, 8), (210, 44), (310, 44), (350, 8), (512, 78), (466, 214), (398, 180), (398, 522), (122, 522),
           (122, 180), (54, 214), (8, 78)])
    return export(s, name)
shirt()


def star(name='star', R=200):
    s = Sheet(2 * R + 20, 2 * R + 20, YEL, nc._seed(), N.PAPER_CORE)
    c = R + 10
    s.cut([(c + np.sin(a) * (R if k % 2 == 0 else R * 0.42), c - np.cos(a) * (R if k % 2 == 0 else R * 0.42))
           for k, a in enumerate(np.linspace(0, 2 * np.pi, 10, endpoint=False))])
    return export(s, name)
star()
json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print(len(M), 'assets')
for k, v in M.items():
    if isinstance(v, list) and v[0] > 1040: print('WIDE', k, v)
