"""LF-21 thumbnail (1280x720): both crests, a Carlos Tevez photo as a paper print, "WHO OWNED TEVEZ?" in big type, on the
video's claret | red paper field. The photo is Wikimedia Commons "Carlos Tévez.jpg" by Gordon Flood (2008), CC BY 2.0, cropped and
resized only; its credit is printed on the border. Crests for identification only. Run after gen_assets.py (system python3 -I)."""
import os
from PIL import Image, ImageDraw, ImageFont
F = lambda s: ImageFont.truetype('assets/fonts/league-400-normal.ttf', s)
K = lambda s: ImageFont.truetype('assets/fonts/courier-700-normal.ttf', s)
C = Image.open('assets/img/bg_duel.jpg').convert('RGBA').resize((1414, 800)).crop((67, 40, 1347, 760))


def put(im, cx, cy, rot, sh=(10, 14)):
    im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    s = Image.new('RGBA', im.size, (0, 0, 0, 0)); s.putalpha(im.split()[3].point(lambda v: int(v * 0.45)))
    x, y = round(cx - im.width / 2), round(cy - im.height / 2)
    C.alpha_composite(s, (max(0, x + sh[0]), max(0, y + sh[1]))); C.alpha_composite(im, (max(0, x), max(0, y)))


def chip(text, size, bg, fg, cx, cy, rot, pad=(34, 10)):
    f = F(size); l, t, r, b = f.getbbox(text); w, h = r - l + 2 * pad[0], b - t + 2 * pad[1]
    im = Image.new('RGBA', (w, h), bg); ImageDraw.Draw(im).text((pad[0] - l, pad[1] - t), text, font=f, fill=fg)
    put(im, cx, cy, rot)


face = os.path.exists('assets/img/ph_tevez2.jpg')
for n, cx, cy, rot in (('westham', 1010, 120, -6), ('sheffutd', 1180, 130, 6)):
    im = Image.open(f'assets/img/cr_{n}.png'); k = 190 / im.height; im = im.resize((round(im.width * k), 190), Image.LANCZOS); put(im, cx, cy, rot)
if face:
    ph = Image.open('assets/img/ph_tevez2.jpg').convert('RGB'); ph = ph.crop((0, 0, ph.width, round(ph.height * 0.86))); k = 500 / ph.height; ph = ph.resize((round(ph.width * k), 500), Image.LANCZOS)
    card = Image.new('RGBA', (ph.width + 32, ph.height + 62), '#F1ECE0'); card.paste(ph, (16, 16))
    ImageDraw.Draw(card).text((16, ph.height + 26), 'PHOTO: GORDON FLOOD · CC BY 2.0 · 2008', font=K(17), fill='#1f1c1a')
    put(card, 250, 350, -4)
x0 = 800 if face else 640
chip('WHO OWNED', 215, '#F2C200', '#1f1c1a', x0 - 40, 300, -3)
chip('TEVEZ?', 285, '#F1ECE0', '#1f1c1a', x0 + 40, 520, 2)
chip('RECORD FINE · RELEGATED BY 1 GOAL', 62, '#141210', '#F1ECE0', x0 + 20, 672, -1, (22, 8))
C.convert('RGB').save('lf21-thumb.jpg', quality=90); print(C.size, 'face' if face else 'no face')
