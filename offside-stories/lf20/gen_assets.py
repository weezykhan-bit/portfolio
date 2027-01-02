"""LF-20 assets (16:9 paper-collage): colour-field backgrounds with paper fibre, print dots and a soft light shaft (baked, so the
render has no live filters), a paper-grain tile for the labels, and the two club crests as die-cut stickers.
Crests: public repo luukhopman/football-logos (139x181 px), shown for identification only. Run with system python3 (PIL + numpy)."""
import numpy as np
from PIL import Image, ImageFilter
rng = np.random.default_rng(20)
W, H = 2120, 1200   # larger than the frame: room for the parallax drift
NAVY, SKY, DARK, RED, CREAM = (19, 34, 87), (108, 171, 221), (16, 18, 24), (196, 22, 44), (236, 229, 212)


def field(name, left, right=None, split=0.5, slant=0.16):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    a = np.array(left, np.float32); b = np.array(right or left, np.float32)
    edge = W * split + (H / 2 - yy) * slant * 2
    m = np.clip((xx - edge) / 3 + 0.5, 0, 1)[..., None]
    img = a * (1 - m) + b * m
    # paper fibre (two scales of seeded noise) and a print-dot screen
    n1 = rng.normal(0, 1, (H, W)).astype(np.float32)
    n2 = np.array(Image.fromarray((rng.normal(0, 1, (H // 6, W // 6)) * 40 + 128).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) - 128
    dots = (np.sin(xx / 5.5 + yy / 5.5) * np.sin(xx / 5.5 - yy / 5.5) > 0.55).astype(np.float32)
    img = img + n1[..., None] * 5 + n2[..., None] * 0.22 - dots[..., None] * 7
    # atmospheric perspective: lift and cool the field a little; light shaft from the top-left corner; darker floor
    shaft = np.clip(1 - np.abs((yy - xx * 0.55) / (H * 0.55)), 0, 1) ** 2 * np.clip(1 - yy / H, 0, 1)
    img = img * (0.86 + 0.1 * (1 - yy[..., None] / H)) + shaft[..., None] * 34
    # torn white paper band along the split, for two-colour fields
    if right:
        band = np.clip(1 - np.abs(xx - edge + n2 * 0.5) / 9, 0, 1)[..., None]
        img = img * (1 - band) + np.array(CREAM, np.float32) * band
    Image.fromarray(img.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)).save(f'assets/img/bg_{name}.jpg', quality=88)


field('navy', NAVY); field('sky', SKY); field('dark', DARK); field('red', RED)
field('split', NAVY, SKY); field('tils', SKY, NAVY)          # Spurs | City and City | Spurs
field('cream', (214, 205, 184))

# paper grain tile for labels (transparent PNG, multiply-like dark specks)
g = rng.normal(0, 1, (256, 256))
al = (np.abs(g) * 14).clip(0, 40).astype(np.uint8)
Image.fromarray(np.dstack([np.zeros((256, 256, 3), np.uint8) + 40, al])).save('assets/img/grain.png')

# crests as die-cut stickers: 3x upscale, cream outline (the light edge / rim), no other change to the artwork
for n in ('city', 'spurs'):
    im = Image.open(f'dl/{n}.png').convert('RGBA'); im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS)
    pad = 26; c = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0)); c.alpha_composite(im, (pad, pad))
    a = c.split()[3].filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(2)).point(lambda v: 255 if v > 96 else 0).filter(ImageFilter.GaussianBlur(1))
    out = Image.new('RGBA', c.size, (246, 242, 230, 0)); out.putalpha(a); out.alpha_composite(c)
    out.save(f'assets/img/cr_{n}.png'); print(n, out.size)
import shutil
for n in ('news1', 'news2'): shutil.copy(f'../rf00/assets/img/{n}.png', f'assets/img/{n}.png')
