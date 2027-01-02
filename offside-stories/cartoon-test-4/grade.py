# Round 3 colour grade: the last picture step, applied to the 3D frames BEFORE captions, name tags and the label are
# drawn (text is never graded). One grade per beat, following the colour script; the hook and the slide are the same
# beat (the tackle) and share one grade so the two do not jump.
# Order: balance (white point, exposure) -> gentle S-curve -> split tone -> saturation with club colours protected
# -> vignette and fine grain. Works on float RGB 0..1 (display-referred, Standard view transform).
import numpy as np

#        name                 wb (r, g, b)          exp   S     shadows tint            highlights tint        sat
GRADES = {
    'tackle':  ('warm, hot',   (1.015, 1.000, 0.975), 1.00, 0.20, (-0.012, 0.000, 0.022), (0.030, 0.012, -0.020), 1.04),
    'walk':    ('cool, calm',  (0.985, 1.000, 1.020), 0.97, 0.12, (-0.016, 0.000, 0.030), (0.000, 0.006, 0.016), 0.92),
    'run':     ('warm tension', (1.010, 1.000, 0.985), 0.99, 0.17, (-0.012, -0.004, 0.022), (0.026, 0.010, -0.016), 0.98),
    'shoulder': ('cool blue',  (0.990, 1.000, 1.012), 0.98, 0.15, (-0.016, 0.000, 0.030), (0.008, 0.008, 0.004), 0.95),
    'card':    ('cold, drained', (0.985, 1.000, 1.015), 0.95, 0.19, (-0.012, 0.002, 0.030), (-0.004, 0.002, 0.014), 0.80),
}
BEAT_OF_SHOT = {0: 'tackle', 1: 'walk', 2: 'run', 3: 'shoulder', 4: 'tackle', 5: 'card'}
VIG_STRENGTH, VIG_FLOOR, GRAIN, SKY_BURN = 0.34, 0.74, 1.3 / 255, 0.80
_vig = {}


def vignette(h, w):
    if (h, w) not in _vig:
        yy, xx = np.mgrid[0:h, 0:w]
        r = np.hypot((xx - w / 2) / (w * 0.75), (yy - h * 0.46) / (h * 0.75))
        v = np.clip(1.05 - VIG_STRENGTH * r ** 2.2, VIG_FLOOR, 1.0)
        v = v * np.clip(SKY_BURN + (1 - SKY_BURN) * (yy / (h * 0.45)), SKY_BURN, 1.0)      # graduated burn: the sky and upper stand sit back
        _vig[(h, w)] = v[..., None].astype(np.float32)
    return _vig[(h, w)]


def club_mask(a):
    """1 where the pixel is club red or sky blue (kits, card, crowd in home colours): those keep their saturation."""
    mx, mn = a.max(-1), a.min(-1)
    c = mx - mn
    sat = c / np.maximum(mx, 1e-4)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    hue = np.where(mx == r, ((g - b) / np.maximum(c, 1e-4)) % 6, np.where(mx == g, (b - r) / np.maximum(c, 1e-4) + 2, (r - g) / np.maximum(c, 1e-4) + 4)) * 60
    red = (np.minimum(hue, 360 - hue) < 16) & (sat > 0.55)
    blue = (np.abs(hue - 203) < 20) & (sat > 0.30) & (mx > 0.45)
    return (red | blue).astype(np.float32)


def grade(a, beat, seed=0, finish=True):
    """a: float32 HxWx3 in 0..1. Returns the graded frame, 0..1."""
    name, wb, exp, s, sh, hi, sat = GRADES[beat]
    a = a * (np.array(wb, dtype=np.float32) * exp)                       # balance + exposure
    a = np.clip(a, 0.0, 1.0)
    a = a - s * np.sin(2 * np.pi * a) / (2 * np.pi)                      # gentle S: steeper mids, softer toe and shoulder
    a = 0.012 + a * (0.988 - 0.012)                                      # keep the toe and shoulder off 0 and 255
    lum = (a * np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)).sum(-1, keepdims=True)
    a = a + np.array(sh, dtype=np.float32) * (1 - lum) ** 2 + np.array(hi, dtype=np.float32) * lum ** 2     # split tone
    keep = club_mask(np.clip(a, 0, 1))[..., None]
    k = sat + (max(sat, 1.0) - sat) * keep                               # club red and sky blue are not muted
    lum = (a * np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)).sum(-1, keepdims=True)
    a = lum + (a - lum) * k
    if finish:
        a = a * vignette(*a.shape[:2])
        a = a + np.random.default_rng(seed).normal(0.0, GRAIN, a.shape[:2] + (1,)).astype(np.float32)
    return np.clip(a, 0.0, 1.0)
