"""RF-00 cover (1080x1920, caption-free; every line inside the 4:5 grid crop, y 285-1635): 3-0 UP AT HALF-TIME · the scoreboard
TOTTENHAM 3-4 MAN CITY · 10 MEN · CITY WON, over the collage board. Type and paper shapes only: no photo, no crest, no AI face.
Run after gen_assets.py (system python3)."""
exec(open('../cs01/gen_assets.py').read().split("# ---------------------------------------------------------------- lettering")[0])
M.update(json.load(open('assets/manifest.json')))
GREEN = '#0a7a3e'
label('cv_up', '3-0 UP AT HALF-TIME', 112, 'poster', INK, YEL, pad=(0.24, 0.14))
label('cv_10', 'WITH 10 MEN', 170, 'poster', 'knock', PAPER, block=RED, pad=(0.22, 0.12))
label('cv_year', 'FA CUP · 2004', 84, 'poster', INK, PAPER, pad=(0.28, 0.18))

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


put('news2', 900, 1250, -4); put('news1', 260, 1560, 2)
put('cv_up', 540, 400, -3, 1.0)
put('sb', 540, 770, 2, 1.04)
put('dg_s3', 540 - 239, 770 + 56, 0, 0.94); put('dg_c4', 540 + 239, 770 + 72, 4, 0.94)
put('shirt_spurs', 170, 1250, -9, 0.5); put('shirt_city', 920, 1240, 8, 0.5)
put('cv_10', 540, 1190, -3, 1.0)
put('l_won', 560, 1400, 3, 1.1)
put('cv_year', 540, 1560, -1, 0.9)
C.convert('RGB').save('rf00-cover.jpg', quality=92)
print('cover', C.size, {k: M[k] for k in ('cv_up', 'cv_10', 'cv_year', 'l_won')})
