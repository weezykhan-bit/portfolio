# Round 3 sheets: contact-sheet-v3.png (12 evenly spaced frames of the final video), figure-turnaround-v3.png (labelled),
# round2-vs-round3.png (three matching moments, round 2 left, round 3 right), grade-before-after-v3.png (one
# ungraded/graded pair per beat, no overlays). Round 1 and round 2 sheets are not touched (their scripts: round1/, round2/).
import os, subprocess, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FONT_S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
INK, PAPER = (27, 23, 20), (232, 219, 191)
END = json.load(open(os.path.join(HERE, 'vo/times.json')))['END']
mp4 = os.path.join(HERE, 'cartoon-test-4-v3.mp4')
old = os.path.join(HERE, 'cartoon-test-4-v2.mp4')


def grab(src, t, w, h, name):
    p = os.path.join(HERE, f'work/{name}.png')
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', src, '-frames:v', '1', '-vf', f'scale={w}:{h}', p])
    return Image.open(p).convert('RGB')


fs = ImageFont.truetype(FONT_S, 22)
# --- contact sheet
tiles = [(END * (i + 0.5) / 12, grab(mp4, END * (i + 0.5) / 12, 405, 720, f'cs3_{i:02d}')) for i in range(12)]
sheet = Image.new('RGB', (6 * 405 + 7 * 10, 2 * 720 + 3 * 10 + 2 * 34), INK)
d = ImageDraw.Draw(sheet)
for i, (t, im) in enumerate(tiles):
    x = 10 + (i % 6) * 415
    y = 10 + (i // 6) * (720 + 44)
    sheet.paste(im, (x, y))
    d.text((x + 4, y + 724), f'{t:5.2f} s', font=fs, fill=PAPER)
sheet.save(os.path.join(HERE, 'contact-sheet-v3.png'))
# --- turnaround with labels
raw = Image.open(os.path.join(HERE, 'work/turnaround3_raw.png')).convert('RGB')
Wd, Hd = raw.size
out = Image.new('RGB', (Wd, Hd + 40), PAPER)
out.paste(raw, (0, 40))
d = ImageDraw.Draw(out)
d.text((40, 30), 'Offside Stories · cartoon test 4 · figure turnaround, round 3', font=ImageFont.truetype(FONT, 44), fill=INK)
d.text((40, 90), 'Quaternius Universal Animation Library mannequin (CC0), one continuous skin. Round 3: lean footballer build (shoulders about 9 % narrower', font=fs, fill=INK)
d.text((40, 120), 'again, thinner arms, smaller neck and trapezius, flatter chest, slimmer thighs), smoothed hem and armpits, plain chest shield = crest slot.', font=fs, fill=INK)
PPM = 1100 / (2.15 * 1800 / 1100)
fl = ImageFont.truetype(FONT, 30)
for i, lab in enumerate(('front', 'side', 'back', 'three-quarter')):
    x = Wd / 2 + (i - 1.5) * 1.05 * PPM
    d.text((x, Hd - 130), lab, font=fl, fill=INK, anchor='mm')
out.save(os.path.join(HERE, 'figure-turnaround-v3.png'))
# --- round 2 vs round 3: the same three story moments
MOM = [(3.65, 'Keane walks at Haaland'), (14.95, 'The challenge'), (16.9, 'Red card')]
tw, th, gap, pad = 405, 720, 12, 28
Wc = pad * 2 + 3 * (2 * tw + gap) + 2 * 44
cmp_ = Image.new('RGB', (Wc, th + 190), PAPER)
d = ImageDraw.Draw(cmp_)
d.text((pad, 22), 'Offside Stories · cartoon test 4 · round 2 (left) vs round 3 (right)', font=ImageFont.truetype(FONT, 38), fill=INK)
for i, (t, lab) in enumerate(MOM):
    x = pad + i * (2 * tw + gap + 44)
    d.text((x, 84), f'{lab} · {t:.2f} s', font=ImageFont.truetype(FONT, 26), fill=INK)
    cmp_.paste(grab(old, t, tw, th, f'cmp3a_{i}'), (x, 128))
    cmp_.paste(grab(mp4, t, tw, th, f'cmp3b_{i}'), (x + tw + gap, 128))
    d.text((x + 4, 128 + th + 10), 'round 2', font=fs, fill=INK)
    d.text((x + tw + gap + 4, 128 + th + 10), 'round 3', font=fs, fill=INK)
cmp_.save(os.path.join(HERE, 'round2-vs-round3.png'))
# --- grade before/after: one pair per beat (the slide shares the hook's grade: same beat)
import compose, grade
PAIRS = [(20, 'hook: the tackle'), (45, 'walk-up'), (100, 'run'), (140, 'over the shoulder'), (178, 'slide (same beat as the hook)'), (205, 'red card')]
tw, th = 300, 533
g = Image.new('RGB', (pad * 2 + len(PAIRS) * (2 * tw + 6) + (len(PAIRS) - 1) * 26, th + 200), PAPER)
d = ImageDraw.Draw(g)
d.text((pad, 22), 'Offside Stories · cartoon test 4 · round 3 colour grade: ungraded (left) / graded (right), one pair per beat', font=ImageFont.truetype(FONT, 34), fill=INK)
fb = ImageFont.truetype(FONT, 22)
for i, (src, lab) in enumerate(PAIRS):
    x = pad + i * (2 * tw + 6 + 26)
    beat = grade.BEAT_OF_SHOT[compose.captions.shot_of(src / 12, compose.T)]
    a0 = compose.picture(src, graded=False)
    a1 = compose.picture(src)
    for k, a in enumerate((a0, a1)):
        g.paste(Image.fromarray(np.clip(a * 255 + 0.5, 0, 255).astype(np.uint8)).resize((tw, th), Image.LANCZOS), (x + k * (tw + 6), 120))
    d.text((x, 84), f'{lab} · {src / 12:.2f} s', font=fb, fill=INK)
    gr = grade.GRADES[beat]
    d.text((x, 120 + th + 8), f'grade "{beat}" ({gr[0]}): exposure {gr[2]:.2f}, S-curve {gr[3]:.2f}, saturation {gr[6]:.2f}', font=ImageFont.truetype(FONT_S, 17), fill=INK)
    d.text((x, 120 + th + 32), f'white balance {gr[1]}  shadows {gr[4]}  highlights {gr[5]}', font=ImageFont.truetype(FONT_S, 13), fill=INK)
g.save(os.path.join(HERE, 'grade-before-after-v3.png'))
print('sheets ok')
