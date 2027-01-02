"""LF-21 assets (16:9 paper-collage, same kit as LF-20): colour-field backgrounds with paper fibre, print dots and a soft light shaft
(baked, so the render has no live filters), a paper-grain tile for the labels, three club crests as die-cut stickers, and the
licence-checked photos (FACTS.md) cropped and resized only: no recolouring, no retouching.
Crests: crests/westham.svg and crests/sheffutd.svg (Wikipedia file pages, rendered to PNG with scripts disabled) and crests/manutd.png,
shown for identification only. Run with system python3 -I (PIL + numpy)."""
import os, numpy as np
from PIL import Image, ImageFilter
rng = np.random.default_rng(21)
W, H = 2120, 1200   # larger than the frame: room for the parallax drift
CLARET, SKY, DARK, RED, CREAM = (116, 34, 54), (92, 178, 222), (16, 18, 24), (200, 28, 40), (236, 229, 212)
COURT, GREEN, MUR, BLK = (24, 32, 56), (20, 72, 50), (168, 22, 26), (22, 20, 20)


def field(name, left, right=None, split=0.5, slant=0.16):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    a = np.array(left, np.float32); b = np.array(right or left, np.float32)
    edge = W * split + (H / 2 - yy) * slant * 2
    m = np.clip((xx - edge) / 3 + 0.5, 0, 1)[..., None]
    img = a * (1 - m) + b * m
    n1 = rng.normal(0, 1, (H, W)).astype(np.float32)
    n2 = np.array(Image.fromarray((rng.normal(0, 1, (H // 6, W // 6)) * 40 + 128).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) - 128
    dots = (np.sin(xx / 5.5 + yy / 5.5) * np.sin(xx / 5.5 - yy / 5.5) > 0.55).astype(np.float32)
    img = img + n1[..., None] * 5 + n2[..., None] * 0.22 - dots[..., None] * 7
    shaft = np.clip(1 - np.abs((yy - xx * 0.55) / (H * 0.55)), 0, 1) ** 2 * np.clip(1 - yy / H, 0, 1)
    img = img * (0.86 + 0.1 * (1 - yy[..., None] / H)) + shaft[..., None] * 34
    if right:
        band = np.clip(1 - np.abs(xx - edge + n2 * 0.5) / 9, 0, 1)[..., None]
        img = img * (1 - band) + np.array(CREAM, np.float32) * band
    Image.fromarray(img.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)).save(f'assets/img/bg_{name}.jpg', quality=88)


field('claret', CLARET); field('sky', SKY); field('dark', DARK); field('red', RED); field('court', COURT); field('green', GREEN)
field('whu', CLARET, SKY); field('shu', RED, (58, 14, 18)); field('mu', MUR, BLK); field('duel', CLARET, RED)

g = rng.normal(0, 1, (256, 256))
al = (np.abs(g) * 14).clip(0, 40).astype(np.uint8)
Image.fromarray(np.dstack([np.zeros((256, 256, 3), np.uint8) + 40, al])).save('assets/img/grain.png')

# crests as die-cut stickers: cream outline (the light edge / rim), no other change to the artwork
for n in ('westham', 'sheffutd', 'manutd'):
    im = Image.open(f'../crests/{n}.png').convert('RGBA'); im = im.crop(im.split()[3].getbbox()); s = 560 / im.height; im = im.resize((round(im.width * s), 560), Image.LANCZOS)
    pad = 26; c = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0)); c.alpha_composite(im, (pad, pad))
    a = c.split()[3].filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(2)).point(lambda v: 255 if v > 96 else 0).filter(ImageFilter.GaussianBlur(1))
    out = Image.new('RGBA', c.size, (246, 242, 230, 0)); out.putalpha(a); out.alpha_composite(c)
    out.save(f'assets/img/cr_{n}.png'); print(n, out.size)

# photos: crop box as fractions (left, top, right, bottom) of the download, then resize. Nothing else is done to them.
PH = {'tevez2': ('jpg', (0.0, 0.0, 1.0, 0.72), 560), 'tevez3': ('jpg', None, 560), 'masch1': ('jpg', None, 560), 'masch2': ('JPG', None, 560),
      'warnock': ('png', None, 560), 'curbishley': ('JPG', None, 560), 'bramall': ('jpg', None, 520), 'boleyn2': ('JPG', None, 520), 'boleyn1': ('JPG', None, 300)}
CROP = {}
if os.path.exists('photo_crops.py'): exec(open('photo_crops.py').read())
for n, (ext, box, h) in PH.items():
    p = f'dl/ph-{n}/{n}.{ext}'
    if not os.path.exists(p): print('missing', n); continue
    im = Image.open(p).convert('RGB'); box = CROP.get(n, box)
    if box: im = im.crop((round(box[0] * im.width), round(box[1] * im.height), round(box[2] * im.width), round(box[3] * im.height)))
    s = h / im.height; im = im.resize((round(im.width * s), h), Image.LANCZOS)
    im.save(f'assets/img/ph_{n}.jpg', quality=92); print('photo', n, im.size)
import shutil
for n in ('news1', 'news2'): shutil.copy(f'../rf00/assets/img/{n}.png', f'assets/img/{n}.png')
