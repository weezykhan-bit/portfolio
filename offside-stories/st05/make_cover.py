"""ST-05 cover (1080x1920, caption-free; all three lines inside the 4:5 grid crop, y 285-1635): FREE · 2024 · MBAPPÉ over
the collage board, with our two paper name shirts (PSG colours behind, white in front). Graphic only: no photo, nobody
drawn, no crests. Run after gen_assets.py (system python3)."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
M.update(json.load(open('assets/manifest.json')))
NAVY, PRED = '#004170', '#DA291C'
SP = [(PAPER, NAVY, 'knock', ''), (PAPER, None, PRED, ''), (PAPER, PRED, 'knock', ''), (PAPER, None, INK, ''), (YEL, None, INK, ''), (PAPER, BLACK, 'knock', '')]
ransom2('cv_mbappe', 'MBAPPÉ', 230, 95, SP)
label('cv_free', 'FREE', 380, 'poster', 'knock', PAPER, block=RED, pad=(0.2, 0.08))
label('cv_2024', '2024', 260, 'poster', INK, YEL, pad=(0.22, 0.08))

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
put('disc_red', 620, 1010, 0, 0.92)
put('sh_psg', 800, 1010, -10, 1.05)
put('sh_real', 420, 1030, 5, 1.25)
put('cv_free', 400, 470, 4, 1.0)
put('cv_2024', 800, 640, -5, 0.8)
word_('cv_mbappe', 540, 1470, 980)
C.convert('RGB').save('st05-cover.jpg', quality=92)
print('cover', C.size)
