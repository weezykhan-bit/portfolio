"""ST-01 collage assets (Ronaldo heart at 15). Helpers from cs01/gen_assets.py (board, football, discs, label, ransom),
k01/gen_assets.py (ransom2, paper) and the crest-sticker helper. Props are drawn by code; the only photo is
players/ronaldo_bdo.png (Anish Morarji, CC BY 2.0, Commons, credited on screen). No AI faces."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
exec(_c[_c.index('def paper('):_c.index("paper('cabinet'")])
_s = open('../cs01/gen_assets.py').read(); exec(_s[_s.index('def stamp('):_s.index("stamp('stamp_free'")])
GREEN, HRED, GOLD = '#0a7a3e', '#c8102e', '#d4a72c'
SP = [(PAPER, GREEN, 'knock', ''), (PAPER, None, GREEN, ''), (NEWS, None, INK, 'text'), (PAPER, BLACK, 'knock', ''), (PAPER, None, INK, '')]

# ---------------------------------------------------------------- lettering
ransom2('w_ronaldo', 'RONALDO', 160, 91, SP)
ransom('w_heart', 'HEART', 150, 92)
label('n15', '15', 330, 'poster', INK, YEL, pad=(0.22, 0.1))
label('n12', 'AGE 12', 120, 'poster', INK, YEL, pad=(0.3, 0.16))
label('l_sporting', 'SPORTING CP · MEDICAL', 60, 'poster', 'knock', PAPER, block=GREEN, pad=(0.32, 0.22))
label('l_problem', 'PROBLEM.', 140, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.18))
label('l_tachy', 'TACHYCARDIA', 104, 'poster', INK, YEL, pad=(0.3, 0.2))
label('l_racing', 'RACING HEART', 64, 'typewriter_bold')
label('l_over', 'CAREER OVER?', 130, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.2))
label('l_madeira', 'MADEIRA → LISBON', 72, 'poster', INK, PAPER, pad=(0.32, 0.22))
label('l_laser', 'LASER', 170, 'poster', 'knock', PAPER, block=HRED, pad=(0.3, 0.16))
label('l_morning', 'MORNING: SURGERY', 76, 'poster', INK, PAPER, pad=(0.32, 0.22))
label('l_afternoon', 'AFTERNOON: OUT', 76, 'poster', INK, YEL, pad=(0.32, 0.22))
label('l_days', 'BACK IN DAYS', 120, 'poster', 'knock', PAPER, block=GREEN, pad=(0.3, 0.2))
label('n5', '5', 330, 'poster', INK, YEL, pad=(0.3, 0.08))
label('l_bdo', "BALLON D'ORS", 110, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.2))
label('l_years', '2008 · 2013 · 2014 · 2016 · 2017', 32, 'typewriter_bold')
label('l_tomorrow', 'TOMORROW', 110, 'poster', INK, YEL, pad=(0.32, 0.2))
label('l_napkin', "MESSI'S NAPKIN CONTRACT", 62, 'poster', 'knock', PAPER, block=RED, pad=(0.3, 0.22))
label('l_srcA', "SOURCE: HIS MOTHER DOLORES AVEIRO, DAILY MAIL (2009)", 22, 'typewriter_bold')
label('l_srcB', "AS REPORTED BY REPUBLIC WORLD · SPORTSKEEDA", 22, 'typewriter_bold')
label('l_photo', 'PHOTO: ANISH MORARJI / WIKIMEDIA COMMONS, CC BY 2.0', 22, 'typewriter_bold')
label('l_series', 'OFFSIDE STORIES', 50, 'poster', 'knock', PAPER, block=BLACK, pad=(0.3, 0.22))
stamp('stamp_ok', 'FIXED', 120, 380, 200)
paper('q', 920, 420, [('DID YOU KNOW?', 460, 185, 150, 'poster', 'ms'), ('YES OR NO', 460, 360, 150, 'poster', 'ms')], colour=YEL)
s = nc.newsprint(1000, 520, columns=5, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('rb', depth=14, rim=9); export(s, 'news1')
s = nc.newsprint(760, 900, columns=4, size=10, headline=0, picture=False, ad=False, folio=False)
s.tear('lb', depth=14, rim=9); export(s, 'news2')


# ---------------------------------------------------------------- cut-paper heart
def heart(name='heart', w=520):
    h = int(w * 0.92)
    t = np.linspace(0, 2 * np.pi, 120)
    x = 16 * np.sin(t) ** 3; y = -(13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t))
    x = (x - x.min()) / (x.max() - x.min()) * (w - 40) + 20; y = (y - y.min()) / (y.max() - y.min()) * (h - 40) + 20
    s = Sheet(w, h, HRED, nc._seed(), N.PAPER_CORE)
    s.ink(lines_mask(h, w, [[(w * 0.28, h * 0.22), (w * 0.2, h * 0.34)]], 10), '#f4c1c8', 0.7)
    s.cut(list(zip(x, y)))
    return export(s, name)
heart()


# ---------------------------------------------------------------- ECG strip (racing trace) on graph paper
def ecg(name='ecg', w=940, h=300):
    s = Sheet(w, h, '#f6eee6', nc._seed(), N.PAPER_CORE)
    for gx in range(0, w, 24): s.ink(lines_mask(h, w, [[(gx, 0), (gx, h)]], 1), '#e8a0a8', 0.45)
    for gy in range(0, h, 24): s.ink(lines_mask(h, w, [[(0, gy), (w, gy)]], 1), '#e8a0a8', 0.45)
    pts = []; x = 20; mid = h * 0.58
    while x < w - 20:
        pts += [(x, mid), (x + 12, mid), (x + 18, mid - 18), (x + 24, mid), (x + 30, mid + 22), (x + 36, mid - 120),
                (x + 42, mid + 46), (x + 48, mid), (x + 62, mid - 22), (x + 72, mid)]
        x += 78
    s.ink(lines_mask(h, w, [pts], 5), '#1a1a1a', 0.95)
    s.tear('rb', depth=10, rim=7)
    return export(s, name)
ecg()


# ---------------------------------------------------------------- laser beam (cut paper stripe)
def beam(name='beam', w=900, h=90):
    s = Sheet(w, h, '#ff2a2a', nc._seed(), None)
    s.ink(lines_mask(h, w, [[(10, h / 2), (w - 10, h / 2)]], 10), '#fff3b0', 0.95)
    s.cut([(0, h * 0.3), (w, 0), (w, h), (0, h * 0.7)])
    return export(s, name)
beam()


# ---------------------------------------------------------------- sticker helper (runbook §3o) + player cut-out
from PIL import ImageFilter
def crest(name, src, h, border=16):
    im = Image.open(src).convert('RGBA'); im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    W, H = im.width + 4 * border, im.height + 4 * border
    a = Image.new('L', (W, H), 0); a.paste(im.split()[3], (2 * border, 2 * border))
    a = a.point(lambda v: 255 if v > 20 else 0).filter(ImageFilter.MaxFilter(2 * border + 1)).filter(ImageFilter.GaussianBlur(1.2))
    out = Image.new('RGBA', (W, H), (246, 242, 230, 0)); out.putalpha(a)
    out.alpha_composite(im, (2 * border, 2 * border))
    out.save(f'{OUT}/{name}.png'); M[name] = [W, H]
crest('p_ronaldo', '../players/ronaldo_bdo.png', 1180, border=14)
crest('p_ronaldo_s', '../players/ronaldo_bdo.png', 760, border=10)
json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print(len(M), 'assets')
