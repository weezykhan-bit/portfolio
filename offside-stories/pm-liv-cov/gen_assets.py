"""PM-LIV-COV assets (9:16 paper-collage, the C-00 look): colour-field backgrounds with paper fibre, print dots and a baked light shaft,
a mown-grass board texture for the top-down pitch diagrams, and the Liverpool crest as a die-cut sticker.
Crest: the file already in the project (../m01/crests/lfc_r.png, 139x181 px), shown for identification only.
Coventry City crest: ../crests/coventry.png (617x800), put there by the main session on the owner's instruction; identification only.
Run with system python3 (PIL + numpy)."""
import numpy as np
from PIL import Image, ImageFilter
rng = np.random.default_rng(1902)
W, H = 1280, 2120
RED, SKY, DARK, CREAM, GRN = (200, 16, 46), (104, 178, 227), (16, 18, 24), (236, 229, 212), (22, 92, 58)


def field(name, left, right=None, split=0.5, slant=0.13):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    a = np.array(left, np.float32); b = np.array(right or left, np.float32)
    edge = W * split + (H / 2 - yy) * slant * 2
    m = np.clip((xx - edge) / 3 + 0.5, 0, 1)[..., None]
    img = a * (1 - m) + b * m
    n1 = rng.normal(0, 1, (H, W)).astype(np.float32)
    n2 = np.array(Image.fromarray((rng.normal(0, 1, (H // 6, W // 6)) * 40 + 128).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) - 128
    dots = (np.sin(xx / 5.5 + yy / 5.5) * np.sin(xx / 5.5 - yy / 5.5) > 0.55).astype(np.float32)
    img = img + n1[..., None] * 5 + n2[..., None] * 0.22 - dots[..., None] * 7
    shaft = np.clip(1 - np.abs((xx - yy * 0.42) / (W * 0.5)), 0, 1) ** 2 * np.clip(1 - yy / H, 0, 1)
    img = img * (0.84 + 0.13 * (1 - yy[..., None] / H)) + shaft[..., None] * 30
    if right:
        band = np.clip(1 - np.abs(xx - edge + n2 * 0.5) / 9, 0, 1)[..., None]
        img = img * (1 - band) + np.array(CREAM, np.float32) * band
    Image.fromarray(img.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)).save(f'assets/img/bg_{name}.jpg', quality=88)


field('red', RED); field('sky', SKY); field('dark', DARK); field('green', (14, 58, 40)); field('cream', (214, 205, 184))
field('split', SKY, RED); field('tils', RED, SKY); field('deep', (96, 10, 26))

# pitch board: mown stripes + blade noise + soft light from the top-left (the same side as the scene's light shaft)
PW, PH = 920, 1000
yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
stripe = ((yy // 100) % 2)[..., None]
g = np.array(GRN, np.float32) * (1 + 0.10 * stripe)
g = g + rng.normal(0, 1, (PH, PW, 1)).astype(np.float32) * 4
blade = np.array(Image.fromarray((rng.normal(0, 1, (PH // 3, PW)) * 30 + 128).clip(0, 255).astype(np.uint8)).resize((PW, PH), Image.BICUBIC), np.float32) - 128
g = g + blade[..., None] * 0.10
g = g * (1.08 - 0.22 * (xx[..., None] / PW * 0.5 + yy[..., None] / PH * 0.5))
Image.fromarray(g.clip(0, 255).astype(np.uint8)).save('assets/img/pitch.jpg', quality=90)

for n, sc in (('lfc', 3.0), ('cov', 0.72)):
    im = Image.open({'lfc': 'dl/lfc.png', 'cov': 'dl/coventry.png'}[n]).convert('RGBA'); im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    pad = 26; c = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0)); c.alpha_composite(im, (pad, pad))
    a = c.split()[3].filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(2)).point(lambda v: 255 if v > 96 else 0).filter(ImageFilter.GaussianBlur(1))
    out = Image.new('RGBA', c.size, (246, 242, 230, 0)); out.putalpha(a); out.alpha_composite(c)
    out.save(f'assets/img/cr_{n}.png'); print(n, out.size)
