"""ST-32 cover (1080x1920, caption-free; every line inside the 4:5 grid crop, y 285-1635): £116m · FLOP? · WIRTZ: WHAT CHANGED
over the collage board. Type and paper shapes only: no photo, no crest, no AI face. Run after gen_assets.py (system python3)."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
_s = open('../cs01/gen_assets.py').read(); exec(_s[_s.index('def stamp('):_s.index("stamp('stamp_free'")])
M.update(json.load(open('assets/manifest.json')))
LRED = '#C8102E'
SP = [(PAPER, LRED, 'knock', ''), (PAPER, None, LRED, ''), (YEL, None, INK, ''), (PAPER, BLACK, 'knock', ''), (PAPER, None, INK, '')]
ransom2('cv_wirtz', 'WIRTZ', 230, 32, SP)
label('cv_flop', 'FLOP?', 330, 'poster', 'knock', PAPER, block=LRED, pad=(0.2, 0.08))
label('cv_what', 'WHAT CHANGED', 150, 'poster', 'knock', PAPER, block=BLACK, pad=(0.24, 0.14))

C = Image.open(f'{OUT}/board.jpg').convert('RGB').crop((0, 0, 1080, 1920)).convert('RGBA')


def put(name, cx, cy, rot=0, sc=1.0):
    im = Image.open(f'{OUT}/{name}.png').convert('RGBA')
    if sc != 1.0: im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].point(lambda v: int(v * 0.55)))
    from PIL import ImageFilter
    sh = sh.filter(ImageFilter.GaussianBlur(7))
    x, y = round(cx - im.width / 2), round(cy - im.height / 2)
    C.alpha_composite(sh, (x + 7, y + 10)); C.alpha_composite(im, (x, y))


def word_(name, cx, cy, maxw=1000):
    wd = M[name]; k = min(1.0, maxw / wd['width'])
    for l in wd['letters']:
        put(l['img'], cx + (l['x'] + l['w'] / 2 - wd['width'] / 2) * k, cy + (l['y'] + l['h'] / 2) * k, -l['rot'], k)


put('news2', 900, 1250, -4); put('news1', 260, 1560, 2)
Image.open(f'{OUT}/n116.png').crop((0, 0, 1030, 722)).save(f'{OUT}/cv_116.png')   # without the small "initial fee" line
put('cv_116', 540, 680, -2, 0.92)
put('cv_flop', 690, 1090, 5, 0.9)
put('shirt', 190, 1130, -8, 0.62)
word_('cv_wirtz', 540, 1340, 900)
put('cv_what', 540, 1535, -2, 0.95)
C.convert('RGB').save('st32-cover.jpg', quality=92)
print('cover', C.size)
