# Contact sheets from the latest snapshot run: styleframes/A.png B.png C.png all.png (+ the nine full-size stills).
import glob, os, shutil
from PIL import Image, ImageDraw, ImageFont
run = max(glob.glob('.hyperframes/artifacts/snapshots/*/'), key=os.path.getmtime)
fr = sorted(glob.glob(run + 'frame-*.png'))[:9]
names = ['A1-hook', 'A2-result', 'A3-table', 'B1-hook', 'B2-result', 'B3-table', 'C1-hook', 'C2-result', 'C3-table']
titles = {'A': 'A · COLLAGE SCOREBOARD', 'B': 'B · TACTICS BOARD + AVATAR', 'C': 'C · DATA BROADCAST'}
os.makedirs('styleframes/stills', exist_ok=True)
for f, n in zip(fr, names): shutil.copy(f, f'styleframes/stills/{n}.png')
F = lambda s: ImageFont.truetype('assets/fonts/league-400-normal.ttf', s)
def sheet(keys, out, w=540):
    h = w * 16 // 9; pad = 24; head = 84; lab = 52
    W = pad + 3 * (w + pad); H = len(keys) * (head + h + lab + pad) + pad
    im = Image.new('RGB', (W, H), '#151312'); d = ImageDraw.Draw(im)
    for r, k in enumerate(keys):
        y = pad + r * (head + h + lab + pad)
        d.text((pad, y + 6), titles[k], font=F(64), fill='#F2C200')
        for c, m in enumerate(['1 · FRAME-0 HOOK', '2 · RESULT CARD', '3 · TABLE / WHAT IT MEANS']):
            n = names['ABC'.index(k) * 3 + c]; x = pad + c * (w + pad)
            im.paste(Image.open(f'styleframes/stills/{n}.png').convert('RGB').resize((w, h), Image.LANCZOS), (x, y + head))
            d.text((x, y + head + h + 6), f'{k}{m}', font=F(36), fill='#F1ECE0')
    im.save(out); print(out, im.size)
for k in 'ABC': sheet([k], f'styleframes/{k}.png')
sheet(['A', 'B', 'C'], 'styleframes/all.png', w=432)
