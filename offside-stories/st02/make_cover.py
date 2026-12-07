"""ST-02 cover (1080x1920, caption-free; all three lines inside the 4:5 grid crop, y 285-1635): NAPKIN · 2000 · MESSI in three bold lines over the collage board, with the
Messi sticker (Saadick Dhansay, CC BY 2.0) and our napkin drawing. Run after gen_assets.py."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
BLAU, GRANA = '#004D98', '#A50044'
SP = [(PAPER, BLAU, 'knock', ''), (PAPER, None, GRANA, ''), (NEWS, None, INK, 'text'), (PAPER, GRANA, 'knock', ''), (PAPER, None, INK, '')]
ransom2('cv_napkin', 'NAPKIN', 230, 93, SP)
ransom2('cv_messi', 'MESSI', 250, 95, [x for x in SP if x[0] != NEWS] + [(YEL, None, INK, '')])
label('cv_2000', '2000', 330, 'poster', INK, YEL, pad=(0.22, 0.08))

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


put('news2', 860, 1180, -4); put('news1', 300, 1500, 2)
put('disc_red', 640, 1050, 0, 0.95)
put('napkin', 290, 1120, 8, 0.46)
put('p_messi', 770, 1110, -3, 0.8)
word_('cv_napkin', 540, 400)
put('cv_2000', 300, 720, 5, 0.75)
word_('cv_messi', 540, 1470)
C.convert('RGB').save('st02-cover.jpg', quality=92)
print('cover', C.size)
