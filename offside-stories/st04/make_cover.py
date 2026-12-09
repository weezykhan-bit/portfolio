"""ST-04 cover (1080x1920, caption-free; all three lines inside the 4:5 grid crop, y 285-1635): 2007 · MESSI · YAMAL over
the collage board, with the Messi sticker (Saadick Dhansay, CC BY 2.0, a 2010 photo) and our empty cut-paper tub.
The 2007 photograph is not used or redrawn. Run after gen_assets.py (system python3)."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
BLAU, GRANA, ESP = '#004D98', '#A50044', '#C60B1E'
SP = [(PAPER, BLAU, 'knock', ''), (PAPER, None, GRANA, ''), (PAPER, GRANA, 'knock', ''), (PAPER, None, INK, ''), (YEL, None, INK, '')]
SPY = [(PAPER, ESP, 'knock', ''), (YEL, None, INK, ''), (PAPER, None, ESP, ''), (PAPER, BLACK, 'knock', ''), (PAPER, None, INK, '')]
ransom2('cv_messi', 'MESSI', 230, 95, SP)
ransom2('cv_yamal', 'YAMAL', 230, 97, SPY)
label('cv_2007', '2007', 300, 'poster', INK, YEL, pad=(0.22, 0.08))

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


put('news2', 880, 1150, -4); put('news1', 280, 1560, 2)
put('disc_red', 700, 1130, 0, 0.9)
put('p_messi', 770, 1150, -3, 0.54)
put('tub', 300, 1220, -5, 0.68)
put('bub0', 200, 1050, 0, 0.9); put('bub1', 330, 1000, 0, 0.9); put('bub2', 420, 1070, 0, 0.9); put('bub3', 270, 940, 0, 0.9)
put('cv_2007', 540, 412, -3, 0.62)
word_('cv_messi', 540, 690, 960)
word_('cv_yamal', 540, 1435, 960)
C.convert('RGB').save('st04-cover.jpg', quality=92)
print('cover', C.size)
