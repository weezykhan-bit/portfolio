# Round 2 composite: 12 fps renders held on twos -> 1080x1920 @ 24 fps, captions overlaid on the lower part of the
# picture (band centred at 75 % of the height, never below 84 %), "Illustration" label, light grain, impact flash,
# then voice + code-made sound. Writes cartoon-test-4-v2.mp4. (Round 1's version of this file is in round1/.)
import os, json, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, 'vo/times.json')))
W, H, FPS, SRC_FPS = 1080, 1920, 24, 12
END = T['END']
NF = int(round(END * FPS))
FONT = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FONT_S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
YELLOW, INK, PAPER = (244, 197, 67), (27, 23, 20), (232, 219, 191)
import captions

CAPS = captions.caps(T)      # text and timing are fixed; each word pops in at its time (spread over the spoken line)
f_cap = ImageFont.truetype(FONT, 60)
f_lab = ImageFont.truetype(FONT_S, 27)


def caption_layer(t):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # label
    lab = 'Illustration · not real footage'
    tw = d.textlength(lab, font=f_lab)
    d.rounded_rectangle((W / 2 - tw / 2 - 18, captions.LABEL[0], W / 2 + tw / 2 + 18, captions.LABEL[1]), 8, fill=INK + (225,))
    d.text((W / 2, sum(captions.LABEL) / 2), lab, font=f_lab, fill=PAPER + (255,), anchor='mm')
    for t0, t1, lines, times in CAPS:
        if not (t0 <= t < t1):
            continue
        top, bot = captions.band_px(lines)
        bw = max(d.textlength(ln, font=f_cap) for ln in lines) / 2 + 40      # box hugs the text, so it hides less picture
        d.rounded_rectangle((max(captions.SIDE, W / 2 - bw), top, min(W - captions.SIDE, W / 2 + bw), bot), 22, fill=INK + (205,))
        lh = captions.LINE_H
        y = (top + bot) / 2 - lh * (len(lines) - 1) / 2
        wi = 0
        for line in lines:
            words = line.split(' ')
            x = W / 2 - d.textlength(line, font=f_cap) / 2
            for w in words:
                tt = times[min(wi, len(times) - 1)]
                if t >= tt:
                    pop = min(1.0, (t - tt) / 0.09)
                    dy = (1 - pop) * 10
                    d.text((x, y + dy), w, font=f_cap, fill=YELLOW + (int(255 * (0.4 + 0.6 * pop)),), anchor='lm',
                           stroke_width=3, stroke_fill=INK + (255,))
                x += d.textlength(w + ' ', font=f_cap)
                wi += 1
            y += lh
    return im


# vignette
yy, xx = np.mgrid[0:H, 0:W]
r = np.hypot((xx - W / 2) / (W * 0.75), (yy - H * 0.45) / (H * 0.75))
VIG = np.clip(1.08 - 0.55 * r ** 2.2, 0.55, 1.0)[..., None]

out_v = os.path.join(HERE, 'work/video_only2.mp4')
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', out_v], stdin=subprocess.PIPE)
cache = {}
for f in range(NF):
    t = f / FPS
    src = min(int(t * SRC_FPS + 1e-6), int(round(END * SRC_FPS)) - 1)
    if src not in cache:
        cache.clear()
        im = Image.open(os.path.join(HERE, f'work/frames2/f_{src:04d}.png')).convert('RGB').resize((W, H), Image.LANCZOS)
        im = im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=55, threshold=2))
        a = np.asarray(im).astype(np.float32) * VIG
        a = a + np.random.default_rng(src).normal(0.0, 1.5, (H, W, 1)).astype(np.float32)     # light grain, new on every drawing
        cache[src] = a
    a = cache[src]
    k = 0.0
    if T['contact'] + 0.02 <= t < T['s3']:            # impact flash into the cut
        k = min(0.85, 0.25 + (t - T['contact']) / (T['s3'] - T['contact']) * 0.75)
    elif T['s3'] <= t < T['s3'] + 0.09:
        k = 0.35
    if k:
        a = a * (1 - k) + np.array(PAPER, dtype=np.float32) * k
    base = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    base.alpha_composite(caption_layer(t))
    ff.stdin.write(base.convert('RGB').tobytes())
ff.stdin.close()
ff.wait()

final = os.path.join(HERE, 'cartoon-test-4-v2.mp4')
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', out_v, '-i', os.path.join(HERE, 'work/mix_pre.wav'), '-i', os.path.join(HERE, 'work/bed.wav'),
                       '-filter_complex',
                       '[1:a]aformat=channel_layouts=stereo,asplit[v][sc];[2:a]volume=0.55[m0];'
                       '[m0][sc]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=300[m];'
                       '[v][m]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5,aresample=48000[a]',
                       '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-shortest', final])
print('wrote', final, round(os.path.getsize(final) / 1e6, 2), 'MB')
