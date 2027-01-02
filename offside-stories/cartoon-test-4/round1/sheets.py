# contact-sheet.png (12 evenly spaced frames of the final video), figure-turnaround.png (labelled), before-after.png
import os, subprocess, json
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FONT_S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
INK, PAPER = (27, 23, 20), (232, 219, 191)
END = json.load(open(os.path.join(HERE, 'vo/times.json')))['END']
mp4 = os.path.join(HERE, 'cartoon-test-4.mp4')
# --- contact sheet
tiles = []
for i in range(12):
    t = END * (i + 0.5) / 12
    p = os.path.join(HERE, f'work/cs_{i:02d}.png')
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', '-vf', 'scale=405:720', p])
    tiles.append((t, Image.open(p).convert('RGB')))
sheet = Image.new('RGB', (6 * 405 + 7 * 10, 2 * 720 + 3 * 10 + 2 * 34), INK)
d = ImageDraw.Draw(sheet)
f = ImageFont.truetype(FONT_S, 22)
for i, (t, im) in enumerate(tiles):
    x = 10 + (i % 6) * 415
    y = 10 + (i // 6) * (720 + 44)
    sheet.paste(im, (x, y))
    d.text((x + 4, y + 724), f'{t:5.2f} s', font=f, fill=PAPER)
sheet.save(os.path.join(HERE, 'contact-sheet.png'))
# --- turnaround with labels
raw = Image.open(os.path.join(HERE, 'work/turnaround_raw.png')).convert('RGB')
Wd, Hd = raw.size
out = Image.new('RGB', (Wd, Hd + 40), PAPER)
out.paste(raw, (0, 40))
d = ImageDraw.Draw(out)
d.text((40, 30), 'Offside Stories · cartoon test 4 · 3D figure turnaround', font=ImageFont.truetype(FONT, 44), fill=INK)
fs = ImageFont.truetype(FONT_S, 22)
d.text((40, 90), 'Quaternius Universal Animation Library mannequin (CC0), fused into one continuous skin, re-weighted and dressed in a generic kit.', font=fs, fill=INK)
d.text((40, 120), 'Featureless head by design (stands for a real person). 1.83 m tall, about 8 heads.', font=fs, fill=INK)
PPM = Hd / 2.15 / (Wd / 1100) * (Wd / 1100)      # ortho scale is set on the frame height: pixels per metre
PPM = 1100 / (2.15 * 1800 / 1100)
fl = ImageFont.truetype(FONT, 30)
for i, lab in enumerate(('front', 'side', 'back', 'three-quarter')):
    x = Wd / 2 + (i - 1.5) * 1.05 * PPM
    d.text((x, Hd - 130), lab, font=fl, fill=INK, anchor='mm')
out.save(os.path.join(HERE, 'figure-turnaround.png'))
# --- before / after
old = Image.open(os.path.join(HERE, '../cartoon-test-2/design-sheet.png')).convert('RGB').crop((46, 181, 326, 581))
cx = int(Wd / 2 - 1.5 * 1.05 * PPM)
new = raw.crop((cx - 200, 235, cx + 200, 875))
Hh = 900
old = old.resize((int(old.width * Hh / old.height), Hh), Image.LANCZOS)
new = new.resize((int(new.width * Hh / new.height), Hh), Image.LANCZOS)
ba = Image.new('RGB', (old.width + new.width + 90, Hh + 150), PAPER)
d = ImageDraw.Draw(ba)
ba.paste(old, (30, 110))
ba.paste(new, (60 + old.width, 110))
ft = ImageFont.truetype(FONT, 34)
d.text((30, 28), 'Before: 2D jointed SVG puppet', font=ft, fill=INK)
d.text((30, 70), 'cartoon-test-2 figure sheet', font=ImageFont.truetype(FONT_S, 22), fill=INK)
d.text((60 + old.width, 28), 'After: 3D rigged figure', font=ft, fill=INK)
d.text((60 + old.width, 70), 'cartoon-test-4, Cycles toon render', font=ImageFont.truetype(FONT_S, 22), fill=INK)
ba.save(os.path.join(HERE, 'before-after.png'))
print('sheets ok')
