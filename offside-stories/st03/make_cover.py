"""ST-03 cover (1080x1920, caption-free; all three lines inside the 4:5 grid crop, y 285-1635): 2001 · KEANE · HAALAND,
with the two drawn shirts and both crests (identification only). Run after gen_assets.py."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
_c = open('../k01/gen_assets.py').read()
exec(_c[_c.index('def ransom2('):_c.index("ransom('w_kane'")])
UTD, SKY, NAVY = '#DA291C', '#6CABDD', '#1C2C5B'
SP = [(PAPER, UTD, 'knock', ''), (PAPER, None, UTD, ''), (PAPER, BLACK, 'knock', ''), (PAPER, None, INK, '')]
SPC = [(PAPER, SKY, 'knock', ''), (PAPER, None, NAVY, ''), (PAPER, NAVY, 'knock', ''), (PAPER, None, INK, '')]
ransom2('cv_keane', 'KEANE', 250, 91, SP)
ransom2('cv_haaland', 'HAALAND', 200, 92, SPC)
label('cv_2001', '2001', 300, 'poster', INK, YEL, pad=(0.22, 0.08))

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


put('news2', 860, 1080, -4); put('news1', 300, 1420, 2)
put('disc_red', 540, 1000, 0, 0.9)
put('sh_keane', 360, 980, -8, 0.75)
put('sh_haaland_city', 730, 1010, 7, 0.75)
put('c_utd', 170, 760, -10, 0.5); put('c_city', 920, 760, 10, 0.5)
put('cv_2001', 540, 470, -3, 0.75)
word_('cv_keane', 540, 1265)
word_('cv_haaland', 540, 1505, 960)
C.convert('RGB').save('st03-cover.jpg', quality=92)
print('cover', C.size)
