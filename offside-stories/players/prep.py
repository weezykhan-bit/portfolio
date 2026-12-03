"""Clean a rembg cutout and give it the collage photo treatment.
usage: python prep.py in.png out.png"""
import sys, numpy as np
from PIL import Image, ImageEnhance, ImageFilter
from collections import deque
im = Image.open(sys.argv[1]).convert('RGBA'); a = np.array(im)
m = a[:, :, 3] > 40; H, W = m.shape
lab = np.zeros((H, W), np.int32); best = (0, 0); n = 0
for y in range(0, H, 2):
    for x in range(0, W, 2):
        if m[y, x] and not lab[y, x]:
            n += 1; q = deque([(y, x)]); lab[y, x] = n; c = 0
            while q:
                cy, cx = q.popleft(); c += 1
                for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
                    ny, nx = cy+dy, cx+dx
                    if 0 <= ny < H and 0 <= nx < W and m[ny, nx] and not lab[ny, nx]:
                        lab[ny, nx] = n; q.append((ny, nx))
            if c > best[1]: best = (n, c)
a[:, :, 3] = np.where(lab == best[0], a[:, :, 3], 0)
out = Image.fromarray(a); out = out.crop(out.getbbox())
rgb = out.convert('RGB')
rgb = ImageEnhance.Contrast(rgb).enhance(1.25); rgb = ImageEnhance.Color(rgb).enhance(1.15)
rgb = rgb.filter(ImageFilter.UnsharpMask(3, 120, 2))
# print-style halftone dots in the shadows, so the soft upscale reads as newsprint
g = np.array(rgb.convert('L')).astype(float) / 255; yy, xx = np.mgrid[0:g.shape[0], 0:g.shape[1]]
P = 9; cx = (xx % P) - P/2 + .5; cy = (yy % P) - P/2 + .5; d = np.sqrt(cx**2 + cy**2) / (P/2)
dots = (d < (1 - g) * 0.95).astype(float)
r = np.array(rgb).astype(float) * (1 - 0.22 * dots[:, :, None])
o = Image.fromarray(r.clip(0, 255).astype('uint8')).convert('RGBA'); o.putalpha(out.split()[3])
o.save(sys.argv[2]); print(o.size)
