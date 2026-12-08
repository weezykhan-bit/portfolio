"""ST-03 collage assets (Keane / Haaland, 2001). Helpers from cs01/gen_assets.py (board, football, discs, label, ransom,
stamp), k01/gen_assets.py (ransom2, paper) and the crest-sticker helper (runbook §3o). Everything is drawn by code:
paper shirts with names (no player photos: Wikimedia Commons rate-limited this machine on 8 Dec, so per runbook §2/§3p
we fall back to drawn shirts; no AI faces), our own book, red card and speech bubble. Crests: the repo's existing
crests/manutd.png and crests/mancity.png, for identification only (caption says "Not affiliated")."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
exec(_c[_c.index('def paper('):_c.index("paper('cabinet'")])
_s = open('../cs01/gen_assets.py').read(); exec(_s[_s.index('def stamp('):_s.index("stamp('stamp_free'")])
UTD, SKY, NAVY, LEEDSW = '#DA291C', '#6CABDD', '#1C2C5B', '#F4F2EA'
SP = [(PAPER, UTD, 'knock', ''), (PAPER, None, UTD, ''), (NEWS, None, INK, 'text'), (PAPER, BLACK, 'knock', ''), (PAPER, None, INK, '')]
SPC = [(PAPER, SKY, 'knock', ''), (PAPER, None, NAVY, ''), (NEWS, None, INK, 'text'), (PAPER, NAVY, 'knock', ''), (PAPER, None, INK, '')]

# ---------------------------------------------------------------- lettering
ransom2('w_keane', 'KEANE', 190, 91, SP)
ransom2('w_haaland', 'HAALAND', 150, 92, SPC)
label('n5k', '£5,000', 190, 'poster', INK, YEL, pad=(0.22, 0.12))
label('l_tackle', 'FOR THE TACKLE', 62, 'poster', INK, PAPER, pad=(0.32, 0.22))
label('n150k', '£150,000', 200, 'poster', 'knock', PAPER, block=RED, pad=(0.22, 0.12))
label('l_forbook', 'AFTER THE BOOK', 62, 'poster', 'knock', PAPER, block=BLACK, pad=(0.32, 0.22))
label('l_dad', "ERLING HAALAND'S DAD", 58, 'poster', 'knock', PAPER, block=SKY, pad=(0.32, 0.22))
label('n1997', '1997', 230, 'poster', INK, YEL, pad=(0.22, 0.1))
label('l_leeds', 'LEEDS v MAN UNITED', 64, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.22))
label('l_cruciate', 'CRUCIATE: TORN', 96, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.2))
label('l_whose', "KEANE'S OWN KNEE", 52, 'typewriter_bold')
label('n2001', '2001', 230, 'poster', INK, YEL, pad=(0.22, 0.1))
label('l_derby', 'MANCHESTER DERBY', 84, 'poster', 'knock', PAPER, block=UTD, pad=(0.3, 0.2))
label('l_date', '21 APRIL 2001 · OLD TRAFFORD', 44, 'typewriter_bold')
label('l_atcity', 'HAALAND: NOW AT CITY', 56, 'poster', 'knock', PAPER, block=SKY, pad=(0.3, 0.22))
label('l_knee', 'RIGHT KNEE', 110, 'poster', INK, YEL, pad=(0.3, 0.18))
label('l_red', 'RED CARD', 120, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.18))
label('l_book2002', 'AUTOBIOGRAPHY · 2002', 60, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.22))
label('l_wrote', 'KEANE LATER WROTE:', 52, 'typewriter_bold')
label('l_fa', 'THE FA', 150, 'poster', 'knock', PAPER, block=NAVY, pad=(0.3, 0.16))
label('l_disrepute', 'CHARGE: BRINGING THE GAME INTO DISREPUTE', 34, 'typewriter_bold')
label('n5g', '5 GAMES', 180, 'poster', INK, YEL, pad=(0.24, 0.12))
label('l_record', 'RECORD FINE', 84, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
label('n2003', 'RETIRED · 2003', 110, 'poster', INK, PAPER, pad=(0.28, 0.18))
label('l_son', 'HIS SON: ERLING', 100, 'poster', 'knock', PAPER, block=SKY, pad=(0.3, 0.2))
label('l_city', 'MANCHESTER CITY', 70, 'poster', INK, PAPER, pad=(0.32, 0.22))
label('l_tomorrow', 'TOMORROW', 110, 'poster', INK, YEL, pad=(0.32, 0.2))
label('l_next1', 'MESSI BATHED BABY LAMINE YAMAL', 52, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.22))
label('l_next2', 'FOR A 2007 CHARITY CALENDAR', 56, 'poster', INK, PAPER, pad=(0.32, 0.22))
label('l_srcA', 'SOURCES: BBC SPORT · THE GUARDIAN · ESPN · GOAL · TALKSPORT', 22, 'typewriter_bold')
label('l_srcB', 'CRESTS FOR IDENTIFICATION ONLY · NOT AFFILIATED WITH EITHER CLUB', 22, 'typewriter_bold')
label('l_drawn', 'NO MATCH FOOTAGE · ALL GRAPHICS ARE OUR OWN DRAWINGS', 22, 'typewriter_bold')
stamp('stamp_charged', 'CHARGED', 110, 470, 190)
stamp('stamp_banned', 'BANNED', 120, 440, 200)
stamp('stamp_disputed', 'DISPUTED', 100, 470, 180)
paper('quote', 1000, 360, [('"I\'d waited long enough.', 500, 140, 60, 'typewriter_bold', 'ms'),
                          ('I hit him hard."', 500, 260, 60, 'typewriter_bold', 'ms')], colour=PAPER)
paper('denial', 900, 300, [('KEANE: HE NEVER SET OUT', 450, 125, 52, 'typewriter_bold', 'ms'),
                           ('TO INJURE ANY PLAYER', 450, 210, 52, 'typewriter_bold', 'ms')], colour=NEWS)
label('bubble', 'ACCUSED OF FAKING', 92, 'poster', INK, PAPER, pad=(0.3, 0.2))
paper('q', 920, 420, [('WAS THE BAN FAIR?', 460, 185, 120, 'poster', 'ms'), ('YES OR NO', 460, 360, 150, 'poster', 'ms')], colour=YEL)
s = nc.newsprint(1000, 520, columns=5, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('rb', depth=14, rim=9); export(s, 'news1')
s = nc.newsprint(760, 900, columns=4, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('lb', depth=14, rim=9); export(s, 'news2')


# ---------------------------------------------------------------- paper shirts (name only, no numbers: not sourced)
def shirt2(name, colour, nm, ink, size=96, trim=None):
    w, h = 520, 530
    if ink == PAPER:  # light lettering on a dark shirt: knock the name out of the colour block
        s = Sheet(w, h, PAPER, nc._seed(), N.PAPER_CORE)
        s.block(0, 0, w, h, colour, minus=s.text_mask(nm, w / 2, 300, size, 'poster', 'ms'))
    else:
        s = Sheet(w, h, colour, nc._seed(), N.PAPER_CORE)
        s.text(nm, w / 2, 300, size, 'poster', ink, 'ms')
    s.cut([(170, 8), (210, 44), (310, 44), (350, 8), (512, 78), (466, 214), (398, 180), (398, 522), (122, 522),
           (122, 180), (54, 214), (8, 78)])
    return export(s, name)
shirt2('sh_keane', UTD, 'KEANE', PAPER, 120)
shirt2('sh_haaland_city', SKY, 'HAALAND', NAVY, 96)
shirt2('sh_haaland_leeds', LEEDSW, 'HAALAND', NAVY, 96)
shirt2('sh_erling', SKY, 'ERLING', NAVY, 110)


# ---------------------------------------------------------------- red card (a referee's card, cut paper)
def card(name='redcard', w=300, h=420):
    s = Sheet(w, h, RED, nc._seed(), N.PAPER_CORE)
    s.cut_rect(1.5, 2.0)
    return export(s, name)
card()


# ---------------------------------------------------------------- the book (ours: a plain red hardback, not the real cover)
def book(name='book', w=520, h=700):
    s = Sheet(w, h, PAPER, nc._seed(), N.PAPER_CORE)
    m = s.text_mask('THE', w / 2 + 20, 210, 80, 'poster', 'ms')
    for t, y, z in (('AUTO-', 330, 120), ('BIOGRAPHY', 450, 96), ('2002', 600, 90)):
        m = np.maximum(m, s.text_mask(t, w / 2 + 20, y, z, 'poster', 'ms'))
    s.block(0, 0, w, h, '#b3121b', minus=m)
    s.block(0, 0, 46, h, '#7d0c12')
    s.cut_rect(1.2, 2.0)
    return export(s, name)
book()


# ---------------------------------------------------------------- sticker helper (runbook §3o)
from PIL import ImageFilter


def crest(name, src, h, border=16):
    im = Image.open(src).convert('RGBA'); im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    W, H = im.width + 4 * border, im.height + 4 * border
    a = Image.new('L', (W, H), 0); a.paste(im.split()[3], (2 * border, 2 * border))
    a = a.point(lambda v: 255 if v > 20 else 0).filter(ImageFilter.MaxFilter(2 * border + 1)).filter(ImageFilter.GaussianBlur(1.2))
    out = Image.new('RGBA', (W, H), (246, 242, 230, 0)); out.putalpha(a)
    out.alpha_composite(im, (2 * border, 2 * border))
    out.save(f'{OUT}/{name}.png'); M[name] = [W, H]
crest('c_utd', '../crests/manutd.png', 380)
crest('c_city', '../crests/mancity.png', 360)
crest('c_utd_s', '../crests/manutd.png', 240, border=12)
crest('c_city_s', '../crests/mancity.png', 240, border=12)
json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print(len(M), 'assets')
