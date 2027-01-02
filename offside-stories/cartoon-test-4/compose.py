# Round 3 composite: 12 fps renders held on twos -> 1080x1920 @ 24 fps.
# Picture order: upscale -> motion smear on fast shots -> whip-pan blur -> emissive bloom -> colour grade per beat
# (grade.py) -> hit-stop flash, punch-in and camera shake -> THEN the ungraded overlays: caption chips, name tags and
# the "Illustration" label (captions.py; the same rectangles shots.py --check tests against ball, boots and heads).
# Sound: work/mix3.wav from build_audio.py (already ducked and levelled). Writes cartoon-test-4-v3.mp4.
# (Round 2's version of this file is in round2/, round 1's in round1/.)
import os, json, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter
import captions, grade
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, 'vo/times.json')))
W, H, FPS, SRC_FPS = 1080, 1920, 24, 12
END = T['END']
NF = int(round(END * FPS))
NSRC = int(round(END * SRC_FPS))
FRAMES = os.path.join(HERE, 'work/frames3')
HOOK_END, HOOK_FREEZE, T_C, HIT_STOP = captions.HOOK_END, captions.HOOK_FREEZE, captions.T_C, captions.HIT_STOP
WHIP = {26: 34, 27: 150, 28: 130, 29: 30}          # drawing -> horizontal blur length in px (whip-pan out of the hook)
SMEAR_SHOTS = (2, 4)                               # run and slide: fast limbs, ball and passing background get a smear
BLOOM_T, BLOOM_GAIN = 0.935, 0.60                  # only emitters (floodlight strips, glows, the lit card) pass the threshold
HITS = [(HOOK_FREEZE, HOOK_END - 2.5 / 12, (255, 244, 230)), (T_C, T_C + HIT_STOP, (255, 236, 226))]   # (start, end of hold, flash colour)


def load(src):
    im = Image.open(os.path.join(FRAMES, f'f_{src:04d}.png')).convert('RGB').resize((W, H), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=55, threshold=2))
    return np.asarray(im).astype(np.float32) / 255.0


def hblur(a, length):
    """Horizontal box blur of `length` px (cumulative sum; edges clamp)."""
    n = int(length) | 1
    if n < 3:
        return a
    pad = n // 2
    p = np.concatenate([np.repeat(a[:, :1], pad + 1, 1), a, np.repeat(a[:, -1:], pad, 1)], 1)
    c = np.cumsum(p, 1)
    return (c[:, n:] - c[:, :-n]) / n


def small(a, k=4):
    return a[:H // k * k, :W // k * k].reshape(H // k, k, W // k, k, 3).mean((1, 3))


def smear(cur, prev):
    """Cheap motion blur: where this drawing differs from the previous one (limbs, ball, passing background), mix in a
    horizontally blurred copy. The tracked figure stays mostly sharp."""
    d = np.abs(small(cur) - small(prev)).max(-1)
    m = Image.fromarray(np.clip(d * 255 * 3.2, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BILINEAR)
    m = (np.asarray(m).astype(np.float32) / 255.0)[..., None] * 0.62
    return cur * (1 - m) + hblur(cur, 26) * m


def bloom(a):
    lum = a.min(-1)                                                       # min channel: coloured kits and skin never pass
    m = np.clip((lum - BLOOM_T) / (1 - BLOOM_T), 0, 1)[..., None]
    s = Image.fromarray((small(a * m, 4) * 255).astype(np.uint8))
    g = np.asarray(s.filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255.0
    g2 = np.asarray(s.filter(ImageFilter.GaussianBlur(26)).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255.0
    return a + (g * 0.6 + g2 * 0.9) * BLOOM_GAIN


def punch(a, zoom, dx, dy, cy=0.70):
    """Zoom about (0.5, cy) and shift by (dx, dy) px: the push-in on a held pose and the shake at contact."""
    if abs(zoom - 1) < 1e-4 and abs(dx) < 0.3 and abs(dy) < 0.3:
        return a
    im = Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8))
    cx_, cy_ = W / 2, H * cy
    im = im.transform((W, H), Image.AFFINE, (1 / zoom, 0, cx_ - cx_ / zoom - dx, 0, 1 / zoom, cy_ - cy_ / zoom - dy), resample=Image.BICUBIC)
    return np.asarray(im).astype(np.float32) / 255.0


def picture(src, graded=True):
    """One drawing, through smear / whip blur / bloom / grade (no overlays, no per-video-frame effects)."""
    shot = captions.shot_of(src / SRC_FPS, T)
    a = load(src)
    if shot in SMEAR_SHOTS and src > 0 and captions.shot_of((src - 1) / SRC_FPS, T) == shot and not (T_C <= src / SRC_FPS < T_C + HIT_STOP):
        a = smear(a, load(src - 1))
    if src in WHIP:
        a = hblur(a, WHIP[src])
    a = bloom(a)
    if not graded:
        return np.clip(a, 0, 1)
    return grade.grade(np.clip(a, 0, 1), grade.BEAT_OF_SHOT[shot], seed=src)


def main():
    out_v = os.path.join(HERE, 'work/video_only3.mp4')
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', out_v], stdin=subprocess.PIPE)
    rng = np.random.default_rng(3)
    shake = rng.uniform(-1, 1, (64, 2))
    cache = {}
    clip_lo = clip_hi = 0.0
    for f in range(NF):
        t = f / FPS
        src = min(int(t * SRC_FPS + 1e-6), NSRC - 1)
        if src not in cache:
            cache.clear()
            cache[src] = picture(src)
        a = cache[src]
        for t0, t1, col in HITS:
            dt = t - t0
            if -1e-6 <= dt < 0.50:
                k = int(round(dt * FPS))
                hold = min(1.0, max(0.0, dt / max(1e-6, t1 - t0)))
                amp = 13.0 * np.exp(-dt * 9.0)                                   # short camera shake, dies in a third of a second
                a = punch(a, 1.0 + (0.035 * hold if dt < t1 - t0 + 1e-6 else 0.0) + 0.012 * min(1.0, amp / 6), shake[k % 64, 0] * amp, shake[k % 64, 1] * amp * 0.55)
                fl = (0.80, 0.42, 0.16)[k] if k < 3 else 0.0                     # white/warm flash: three video frames
                if fl:
                    a = a * (1 - fl) + np.array(col, dtype=np.float32) / 255.0 * fl
        if T['s3'] - 1 / 24 - 1e-6 <= t < T['s3'] + 1 / 24 - 1e-6:                # soft flash through the cut to the referee
            a = a * 0.72 + 0.28 * np.array([1.0, 0.95, 0.92], dtype=np.float32)
        u8 = np.clip(a * 255 + 0.5, 0, 255).astype(np.uint8)
        clip_lo += float((u8 == 0).mean())
        clip_hi += float((u8 == 255).mean())
        base = Image.fromarray(u8).convert('RGBA')
        captions.draw(base, t, T)                                                # overlays stay ungraded
        ff.stdin.write(base.convert('RGB').tobytes())
    ff.stdin.close()
    ff.wait()
    print(f'graded picture: {100 * clip_lo / NF:.3f} % of pixels at 0, {100 * clip_hi / NF:.3f} % at 255 (before overlays)')
    final = os.path.join(HERE, 'cartoon-test-4-v3.mp4')
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', out_v, '-i', os.path.join(HERE, 'work/mix3.wav'),
                           '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-shortest', final])
    print('wrote', final, round(os.path.getsize(final) / 1e6, 2), 'MB')


if __name__ == '__main__':
    main()
