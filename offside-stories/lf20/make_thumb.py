"""LF-20 thumbnail (1280x720): both crests, "3-0 UP. LOST.", big type, on the video's Spurs-navy | City-sky paper field.
Type and paper shapes plus the two crests (identification only). Run after gen_assets.py (system python3)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = lambda s: ImageFont.truetype('assets/fonts/league-400-normal.ttf', s)
C = Image.open('assets/img/bg_split.jpg').convert('RGBA').resize((1414, 800)).crop((67, 40, 1347, 760))


def chip(text, size, bg, fg, cx, cy, rot, pad=(34, 10)):
    f = F(size); l, t, r, b = f.getbbox(text); w, h = r - l + 2 * pad[0], b - t + 2 * pad[1]
    im = Image.new('RGBA', (w, h), bg); ImageDraw.Draw(im).text((pad[0] - l, pad[1] - t), text, font=f, fill=fg)
    put(im, cx, cy, rot)


def put(im, cx, cy, rot, sh=(10, 14)):
    im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    s = Image.new('RGBA', im.size, (0, 0, 0, 0)); s.putalpha(im.split()[3].point(lambda v: int(v * 0.45)))
    x, y = round(cx - im.width / 2), round(cy - im.height / 2)
    C.alpha_composite(s, (max(0, x + sh[0]), max(0, y + sh[1]))); C.alpha_composite(im, (max(0, x), max(0, y)))


for n, cx, rot in (('spurs', 985, -6), ('city', 1205, 6)):
    im = Image.open(f'assets/img/cr_{n}.png'); im = im.resize((round(im.width * 0.52), round(im.height * 0.52)), Image.LANCZOS); put(im, cx - 50, 185, rot)
chip('3-0 UP.', 300, '#F2C200', '#1f1c1a', 400, 190, 3)
chip('LOST.', 300, '#D42A2A', '#F1ECE0', 470, 470, -3)
chip('TO 10 MEN', 120, '#F1ECE0', '#1f1c1a', 1060, 440, 3, (24, 8))
chip('MAN CITY v TOTTENHAM · 4 STORIES', 70, '#141210', '#F1ECE0', 820, 668, -1, (22, 8))
C.convert('RGB').save('lf20-thumb.jpg', quality=90); print(C.size)
