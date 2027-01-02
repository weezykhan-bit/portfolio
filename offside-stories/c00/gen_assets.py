"""C-00 assets (9:16 paper-collage, the LF-20 look): colour-field backgrounds with paper fibre, print dots and a soft light shaft
(baked, so the render has no live filters), a paper-grain tile for the labels, the two club crests as die-cut stickers, and, when
dl/kane_orig.jpg is present, the Kane photo as a paper-edged card (crop only: no retouching, no recolouring).
Crests: public repo luukhopman/football-logos (139x181 px), shown for identification only.
Photo: "Harry Kane" by Brad Tutterow, CC BY 2.0, https://commons.wikimedia.org/wiki/File:Harry_Kane_(35805453874).jpg
Run with system python3 (PIL + numpy)."""
import os, numpy as np
from PIL import Image, ImageFilter
rng = np.random.default_rng(100)
W, H = 1280, 2120   # larger than the 1080x1920 frame: room for the parallax drift
NAVY, SKY, DARK, RED, CREAM = (19, 34, 87), (108, 171, 221), (16, 18, 24), (196, 22, 44), (236, 229, 212)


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
    # atmospheric perspective: lift the top of the field a little; light shaft from the top-left corner; darker floor
    shaft = np.clip(1 - np.abs((xx - yy * 0.42) / (W * 0.5)), 0, 1) ** 2 * np.clip(1 - yy / H, 0, 1)
    img = img * (0.84 + 0.13 * (1 - yy[..., None] / H)) + shaft[..., None] * 30
    if right:   # torn white paper band along the split
        band = np.clip(1 - np.abs(xx - edge + n2 * 0.5) / 9, 0, 1)[..., None]
        img = img * (1 - band) + np.array(CREAM, np.float32) * band
    Image.fromarray(img.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)).save(f'assets/img/bg_{name}.jpg', quality=88)


field('navy', NAVY); field('sky', SKY); field('dark', DARK); field('red', RED)
field('split', NAVY, SKY); field('tils', SKY, NAVY)          # Spurs | City and City | Spurs
field('cream', (214, 205, 184))

g = rng.normal(0, 1, (256, 256)); al = (np.abs(g) * 14).clip(0, 40).astype(np.uint8)
Image.fromarray(np.dstack([np.zeros((256, 256, 3), np.uint8) + 40, al])).save('assets/img/grain.png')

# crests as die-cut stickers: 3x upscale, cream outline (the light edge / rim), no other change to the artwork
for n in ('city', 'spurs'):
    im = Image.open(f'dl/{n}.png').convert('RGBA'); im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS)
    pad = 26; c = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0)); c.alpha_composite(im, (pad, pad))
    a = c.split()[3].filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(2)).point(lambda v: 255 if v > 96 else 0).filter(ImageFilter.GaussianBlur(1))
    out = Image.new('RGBA', c.size, (246, 242, 230, 0)); out.putalpha(a); out.alpha_composite(c)
    out.save(f'assets/img/cr_{n}.png'); print(n, out.size)

# Kane photo card (only if the licensed file was downloaded): crop box is set in PHOTO_CROP, cream paper border, nothing else
if os.path.exists('dl/kane_orig.jpg'):
    PHOTO_CROP = tuple(int(v) for v in open('dl/kane_crop.txt').read().split()) if os.path.exists('dl/kane_crop.txt') else None
    im = Image.open('dl/kane_orig.jpg').convert('RGB')
    if PHOTO_CROP: im = im.crop(PHOTO_CROP)
    im = im.resize((860, round(860 * im.height / im.width)), Image.LANCZOS)
    b = 22; card = Image.new('RGB', (im.width + 2 * b, im.height + 2 * b), (246, 242, 230)); card.paste(im, (b, b))
    card.save('assets/img/kane.jpg', quality=90); print('kane card', card.size)
