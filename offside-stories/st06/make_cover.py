"""ST-06 cover (1080x1920, caption-free; all three lines inside the 4:5 grid crop, y 285-1635): 2016 · QUIT · MESSI over
the collage board, with the Messi photo sticker (Saadick Dhansay, CC BY 2.0, 2010; credited in the caption and the video).
No crests, no trophies, no AI faces. Run after gen_assets.py (system python3)."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
M.update(json.load(open('assets/manifest.json')))
SKY, NAVY = '#75AADB', '#1C2C5B'
SP = [(PAPER, SKY, 'knock', ''), (PAPER, None, NAVY, ''), (PAPER, RED, 'knock', ''), (PAPER, None, INK, ''), (YEL, None, INK, ''), (PAPER, BLACK, 'knock', '')]
ransom2('cv_messi', 'MESSI', 250, 95, SP)
label('cv_quit', 'QUIT', 380, 'poster', 'knock', PAPER, block=RED, pad=(0.2, 0.08))
label('cv_2016', '2016', 260, 'poster', INK, YEL, pad=(0.22, 0.08))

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
put('disc_red', 700, 980, 0, 0.92)
put('p_messi', 760, 960, 3, 0.76)
put('cv_2016', 300, 420, -5, 0.85)
put('cv_quit', 360, 800, 4, 0.95)
put('l_p2010', 290, 1120, 0, 1.0)
word_('cv_messi', 540, 1450, 980)
C.convert('RGB').save('st06-cover.jpg', quality=92)
print('cover', C.size)
