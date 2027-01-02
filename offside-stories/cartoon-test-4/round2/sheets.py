# Round 2 sheets: contact-sheet-v2.png (12 evenly spaced frames of the final video), figure-turnaround-v2.png
# (labelled), round1-vs-round2.png (three matching moments, round 1 left, round 2 right).
import os, subprocess, json
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FONT_S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
INK, PAPER = (27, 23, 20), (232, 219, 191)
END = json.load(open(os.path.join(HERE, 'vo/times.json')))['END']
mp4 = os.path.join(HERE, 'cartoon-test-4-v2.mp4')
old = os.path.join(HERE, 'cartoon-test-4.mp4')


def grab(src, t, w, h, name):
    p = os.path.join(HERE, f'work/{name}.png')
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', src, '-frames:v', '1', '-vf', f'scale={w}:{h}', p])
    return Image.open(p).convert('RGB')


# --- contact sheet
tiles = [(END * (i + 0.5) / 12, grab(mp4, END * (i + 0.5) / 12, 405, 720, f'cs2_{i:02d}')) for i in range(12)]
sheet = Image.new('RGB', (6 * 405 + 7 * 10, 2 * 720 + 3 * 10 + 2 * 34), INK)
d = ImageDraw.Draw(sheet)
f = ImageFont.truetype(FONT_S, 22)
for i, (t, im) in enumerate(tiles):
    x = 10 + (i % 6) * 415
    y = 10 + (i // 6) * (720 + 44)
    sheet.paste(im, (x, y))
    d.text((x + 4, y + 724), f'{t:5.2f} s', font=f, fill=PAPER)
sheet.save(os.path.join(HERE, 'contact-sheet-v2.png'))
# --- turnaround with labels
raw = Image.open(os.path.join(HERE, 'work/turnaround2_raw.png')).convert('RGB')
Wd, Hd = raw.size
out = Image.new('RGB', (Wd, Hd + 40), PAPER)
out.paste(raw, (0, 40))
d = ImageDraw.Draw(out)
d.text((40, 30), 'Offside Stories · cartoon test 4 · figure turnaround, round 2', font=ImageFont.truetype(FONT, 44), fill=INK)
fs = ImageFont.truetype(FONT_S, 22)
d.text((40, 90), 'Quaternius Universal Animation Library mannequin (CC0), one continuous skin. Round 2: footballer build (narrower shoulders, slimmer', font=fs, fill=INK)
d.text((40, 120), 'neck, arms and chest, longer legs), kit cut from a swollen copy of the body so it has no joint grooves. Featureless head by design.', font=fs, fill=INK)
PPM = 1100 / (2.15 * 1800 / 1100)
fl = ImageFont.truetype(FONT, 30)
for i, lab in enumerate(('front', 'side', 'back', 'three-quarter')):
    x = Wd / 2 + (i - 1.5) * 1.05 * PPM
    d.text((x, Hd - 130), lab, font=fl, fill=INK, anchor='mm')
out.save(os.path.join(HERE, 'figure-turnaround-v2.png'))
# --- round 1 vs round 2: the same three story moments
MOM = [(3.65, 'Keane walks at Haaland'), (14.95, 'The challenge'), (16.9, 'Red card')]
tw, th, gap, pad = 405, 720, 12, 28
Wc = pad * 2 + 3 * (2 * tw + gap) + 2 * 44
cmp_ = Image.new('RGB', (Wc, th + 190), PAPER)
d = ImageDraw.Draw(cmp_)
d.text((pad, 22), 'Offside Stories · cartoon test 4 · round 1 (left) vs round 2 (right)', font=ImageFont.truetype(FONT, 38), fill=INK)
for i, (t, lab) in enumerate(MOM):
    x = pad + i * (2 * tw + gap + 44)
    d.text((x, 84), f'{lab} · {t:.2f} s', font=ImageFont.truetype(FONT, 26), fill=INK)
    cmp_.paste(grab(old, t, tw, th, f'cmp1_{i}'), (x, 128))
    cmp_.paste(grab(mp4, t, tw, th, f'cmp2_{i}'), (x + tw + gap, 128))
    d.text((x + 4, 128 + th + 10), 'round 1', font=fs, fill=INK)
    d.text((x + tw + gap + 4, 128 + th + 10), 'round 2', font=fs, fill=INK)
cmp_.save(os.path.join(HERE, 'round1-vs-round2.png'))
print('sheets ok')
