"""PM-LIV-COV cover (1080x1920). Every word and both crests sit inside the 4:5 centre crop (y 285-1635) that the Instagram grid shows.
Type and paper shapes plus the two crests (identification only). Run after gen_assets.py (system python3)."""
from PIL import Image, ImageDraw, ImageFont
F = lambda s: ImageFont.truetype('assets/fonts/league-400-normal.ttf', s)
B = Image.new('RGBA', (1080, 1920)); B.paste(Image.open('assets/img/bg_split.jpg').convert('RGBA').resize((1174, 1944)).crop((47, 12, 1127, 1932))); C = B


def put(im, cx, cy, rot, sh=(10, 14)):
    im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    s = Image.new('RGBA', im.size, (0, 0, 0, 0)); s.putalpha(im.split()[3].point(lambda v: int(v * 0.45)))
    x, y = round(cx - im.width / 2), round(cy - im.height / 2)
    C.alpha_composite(s, (max(0, x + sh[0]), max(0, y + sh[1]))); C.alpha_composite(im, (max(0, x), max(0, y)))


FB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'   # League Gothic has no pound sign: it is drawn in Inter ExtraBold, squeezed to match


def glyph(ch, size, fg):
    f = F(size)
    if ch != '£':
        l, t, r, b = f.getbbox(ch); return None, f.getlength(ch)
    cap = f.getbbox('H'); h = cap[3] - cap[1]; g = ImageFont.truetype(FB, 400); l, t, r, b = g.getbbox('£')
    im = Image.new('RGBA', (r - l, b - t), (0, 0, 0, 0)); ImageDraw.Draw(im).text((-l, -t), '£', font=g, fill=fg)
    im = im.resize((round(im.width * h / im.height * 0.62), h), Image.LANCZOS); return im, im.width + size * 0.03


def chip(text, size, bg, fg, cx, cy, rot, pad=(34, 12)):
    f = F(size); cap = f.getbbox('H'); top, h = cap[1], cap[3] - cap[1]
    parts = [(ch,) + glyph(ch, size, fg) for ch in text]; w = round(sum(p[2] for p in parts)) + 2 * pad[0]
    im = Image.new('RGBA', (w, h + 2 * pad[1]), bg); d = ImageDraw.Draw(im); x = pad[0]
    for ch, g, adv in parts:
        if g is None: d.text((x, pad[1] - top), ch, font=f, fill=fg)
        else: im.alpha_composite(g, (round(x), pad[1]))
        x += adv
    put(im, cx, cy, rot)


for n, cx, rot in (('lfc', 290, -6), ('cov', 790, 6)):
    im = Image.open(f'assets/img/cr_{n}.png'); im = im.resize((round(im.width * 0.56), round(im.height * 0.56)), Image.LANCZOS); put(im, cx, 500, rot)
chip('LIVERPOOL 2-1 COVENTRY', 130, '#141210', '#F1ECE0', 540, 760, -2, (30, 14))
chip('COVENTRY LED AT ANFIELD', 118, '#6CABDD', '#0d1b3a', 540, 945, 1.5, (26, 10))
chip("WON IN 90+1'", 250, '#F2C200', '#1f1c1a', 540, 1180, -3, (36, 14))
chip('HOW IT HAPPENED', 170, '#C8102E', '#ffffff', 540, 1420, 2, (30, 12))
chip('PREMIER LEAGUE · 2 JAN 2027', 58, '#141210', '#F1ECE0', 540, 1570, 0, (20, 8))
C.convert('RGB').save('pmlc-cover.jpg', quality=90); print(C.size)
