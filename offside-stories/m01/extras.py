"""Current club crests as die-cut stickers, a drawn Stamford Bridge stand, and the v3 ending card.
Crests: current Chelsea and Liverpool crests (trademarks of the clubs), from the public luukhopman/football-logos repo.
Used small, for identification, in editorial content; caption carries 'Not affiliated with either club'.
Run after gen_assets.py; adds to assets/manifest.json."""
exec(open('gen_assets.py').read().split("# ---------------------------------------------------------------- the football")[0])
import json
from PIL import ImageFilter
M.update(json.load(open('assets/manifest.json')))


def sticker(name, src, scale=2.0, margin=12):
    im = Image.open(src).convert('RGBA')
    im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=80, threshold=2))
    pad = margin + 8
    W, H = im.width + 2 * pad, im.height + 2 * pad
    s = Sheet(W, H, '#fbf8f1', nc._seed(), N.PAPER_CORE)
    a = np.zeros((H, W), np.float32)
    a[pad:pad + im.height, pad:pad + im.width] = np.asarray(im, np.float32)[..., 3] / 255
    rgb = np.ones((H, W, 3), np.float32)
    rgb[pad:pad + im.height, pad:pad + im.width] = np.asarray(im, np.float32)[..., :3] / 255
    s.rgb = s.rgb * (1 - a[..., None]) + rgb * a[..., None]
    grown = np.clip(N.blur((a > 0.08).astype(np.float32), margin / 2.2) * 6, 0, 1)
    s.mask = np.clip(N.blur((grown > 0.5).astype(np.float32), 0.8), 0, 1)
    return export(s, name)


sticker('crest_cfc', 'crests/cfc_r.png')
sticker('crest_lfc', 'crests/lfc_r.png')

# ---------------------------------------------------------------- Stamford Bridge, drawn as a cut-paper stand
w, h = 960, 430
s = Sheet(w, h, '#1d2a52', nc._seed(), N.PAPER_CORE)
X, Y = s.XX, s.YY
for y in range(204, 318, 16):                                                      # seat rows
    s.ink(lines_mask(h, w, [[(30, y), (930, y)]], 3), '#3d5aa8', 0.9)
for x in range(30, 940, 75):                                                       # aisles
    s.ink(lines_mask(h, w, [[(x, 190), (x, 318)]], 4), '#111a33', 0.9)
s.paint(s.rect(0, 90, w, 112), '#e9e6dc')                                          # roof edge
for x in range(20, 950, 60):                                                       # roof truss
    s.ink(lines_mask(h, w, [[(x, 112), (x + 30, 150)], [(x + 30, 150), (x + 60, 112)]], 3), '#e9e6dc', 0.85)
s.paint(s.rect(0, 150, w, 158), '#e9e6dc')
s.paint(s.rect(0, 158, w, 192), '#e9e6dc')
s.paint(s.text_mask('STAMFORD BRIDGE', w / 2, 187, 34, 'poster', 'ms', spacing=6), '#1d2a52')
s.paint(s.rect(0, 318, w, 340), '#111a33')                                         # pitch-side wall
s.paint(s.rect(0, 340, w, h), '#2f8f4e')                                           # pitch
s.ink(lines_mask(h, w, [[(0, 352), (w, 352)], [(w / 2, 352), (w / 2, h)]], 4), '#f4f1e6', 0.95)
s.cut([(0, 160), (40, 88), (920, 88), (960, 160), (960, h), (0, h)])
export(s, 'stadium_sb')

label('l_venue', 'STAMFORD BRIDGE  ·  SATURDAY 12:30 UK', 34, 'typewriter_bold')
paper('q2', 900, 380, [('CHELSEA OR LIVERPOOL?', 450, 165, 112, 'poster', 'ms'), ('COMMENT YOUR SCORE', 450, 318, 118, 'poster', 'ms')], colour=YEL)
json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print('extras', M['crest_cfc'], M['crest_lfc'], M['stadium_sb'], M['q2'])
