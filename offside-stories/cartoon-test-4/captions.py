# Round 3 captions, name tags and label: schedule, geometry and drawing in one place, shared by shots.py (--check tests
# these rectangles against the ball, boots, heads, torsos and the point of contact) and compose.py (draws them).
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920
FONT = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FONT_S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
YELLOW, INK, PAPER, WHITE = (244, 197, 67), (27, 23, 20), (232, 219, 191), (255, 255, 255)
LABEL = (196, 246)           # "Illustration · not real footage" label, px from top
CHIP_CY = 0.800              # chip centre as a fraction of frame height; the chip must stay inside 0.70-0.84
CHIP_SIZE, CHIP_MAXW, STROKE = 66, 650, 9
POP = 0.14                   # seconds of scale-pop when a word group lands
POP_MAX = 1.14


def chips(T):
    """Two or three words at a time: (start, end, [(word, time it is spoken, key word?)]).
    Word times are read off the voice files (see NOTES.md)."""
    l1, l2, l3 = T['l']
    c = [
        (l1, l1 + 0.44, [('ROY', 0.46, 0), ('KEANE', 0.75, 0)]),
        (l1, l1 + 1.05, [('WAS', 1.05, 0), ('FINED', 1.25, 0), ('£5,000', 1.62, 1)]),
        (l1, l1 + 2.25, [('FOR', 2.25, 0), ('A', 2.40, 0), ('TACKLE', 2.50, 0)]),
        (l1, l1 + 2.90, [('ON', 2.90, 0), ('ERLING', 3.05, 0)]),
        (l1, l1 + 3.40, [('HAALAND’S', 3.40, 0), ('DAD.', 3.95, 0)]),
        (l1, l1 + 4.55, None),
        (l2, l2 + 0.04, [('THEN', 0.04, 0), ('HE', 0.22, 0), ('WROTE', 0.75, 0)]),
        (l2, l2 + 1.05, [('ABOUT', 1.05, 0), ('IT', 1.30, 0)]),
        (l2, l2 + 1.45, [('IN', 1.45, 0), ('HIS', 1.60, 0), ('BOOK.', 1.80, 0)]),
        (l2, l2 + 2.50, None),
        (l2, l2 + 2.76, [('THAT', 2.76, 0), ('COST', 2.95, 0), ('HIM', 3.20, 0)]),
        (l2, l2 + 3.42, [('£150,000', 3.42, 1)]),
        (l2, l2 + 5.15, None),
        (l3, l3 + 0.02, [('2001', 0.02, 0)]),
        (l3, l3 + 1.20, [('MANCHESTER', 1.20, 0), ('DERBY.', 1.80, 0)]),
        (l3, l3 + 2.60, None),
        (l3, l3 + 2.84, [('KEANE', 2.84, 0), ('GOES', 3.15, 0), ('IN', 3.35, 0)]),
        (l3, l3 + 3.50, [('ON', 3.50, 0), ('HAALAND’S', 3.65, 0), ('KNEE.', 4.40, 0)]),
        (l3, T['contact'] + 0.15, None),
        (l3, l3 + 5.04, [('STRAIGHT', 5.04, 0), ('RED.', 5.35, 1)]),
        (l3, T['END'] + 1, None),
    ]
    out = []
    for i, (base, t0, words) in enumerate(c):
        if words is None:
            continue
        out.append((t0, c[i + 1][1], [(w, base + tw, k) for w, tw, k in words]))
    return out


COUNT = ('£150,000', 5000, 150000, 0.85)      # this chip races up from £5,000 and locks
TAG_POS = [(48, 1010), (500, 1290)]
TAG_H = 58


def tags(T):
    """Lower-third name tags: (start, end, name, club, club colour, left x, top y). Shown when each player first appears."""
    return [
        (0.75, 2.12, 'ROY KEANE', 'MAN UNITED', (200, 35, 43), TAG_POS[0][0], TAG_POS[0][1]),
        (3.10, 4.95, 'ALFIE HAALAND', 'MAN CITY', (108, 171, 221), TAG_POS[1][0], TAG_POS[1][1]),
    ]


_f = {}


def font(path, size):
    if (path, size) not in _f:
        _f[(path, size)] = ImageFont.truetype(path, size)
    return _f[(path, size)]


_d = ImageDraw.Draw(Image.new('RGBA', (8, 8)))


def _chip_layout(words):
    text = ' '.join(w for w, _, _ in words)
    size = CHIP_SIZE
    while size > 46 and _d.textlength(text, font=font(FONT, size)) > CHIP_MAXW:
        size -= 2
    f = font(FONT, size)
    return f, _d.textlength(text, font=f), size


def chip_at(t, T):
    for t0, t1, words in chips(T):
        if t0 <= t < t1:
            return t0, t1, words
    return None


def chip_rect(words, scale=POP_MAX):
    f, tw, size = _chip_layout(words)
    w, h = tw + 2 * STROKE + 8, size * 1.06 + 2 * STROKE
    cx, cy = W / 2, CHIP_CY * H
    return (cx - w / 2 * scale, cy - h / 2 * scale, cx + w / 2 * scale, cy + h / 2 * scale)


def tag_rect(tag):
    t0, t1, name, club, col, x, y = tag
    w = 14 + 18 + _d.textlength(name, font=font(FONT, 31)) + 16 + _d.textlength('·', font=font(FONT, 31)) + 16 + _d.textlength(club, font=font(FONT_S, 29)) + 22
    return (x, y, x + w, y + TAG_H)


def label_rect():
    tw = _d.textlength('Illustration · not real footage', font=font(FONT_S, 27))
    return (W / 2 - tw / 2 - 18, LABEL[0], W / 2 + tw / 2 + 18, LABEL[1])


def rects(t, T):
    """Every text rectangle on screen at time t, at its largest extent: [('chip' | 'tag', (x0, y0, x1, y1))]."""
    out = []
    c = chip_at(t, T)
    if c:
        out.append(('chip', chip_rect(c[2])))
    for tg in tags(T):
        if tg[0] <= t < tg[1]:
            out.append(('tag', tag_rect(tg)))
    return out


def _pop(x):
    """Scale-pop: 0.55 -> overshoot -> 1 over POP seconds."""
    x = max(0.0, min(1.0, x / POP))
    if x < 0.6:
        return 0.55 + (POP_MAX - 0.55) * (x / 0.6) ** 0.7
    return POP_MAX - (POP_MAX - 1.0) * ((x - 0.6) / 0.4)


def _back(x):
    x = max(0.0, min(1.0, x))
    c = 1.9
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def draw(im, t, T):
    """Draw label, name tags and the caption chip for time t onto RGBA image `im` (in place)."""
    d = ImageDraw.Draw(im)
    lab = 'Illustration · not real footage'
    x0, y0, x1, y1 = label_rect()
    d.rounded_rectangle((x0, y0, x1, y1), 8, fill=INK + (225,))
    d.text((W / 2, (y0 + y1) / 2), lab, font=font(FONT_S, 27), fill=PAPER + (255,), anchor='mm')
    # ---- name tags: wipe in from the left with a small overshoot, club-colour block, wipe out
    for tg in tags(T):
        t0, t1, name, club, col, x, y = tg
        if not (t0 <= t < t1):
            continue
        rx0, ry0, rx1, ry1 = tag_rect(tg)
        a_in = _back((t - t0) / 0.28)
        a_out = max(0.0, min(1.0, (t1 - t) / 0.16))
        w = rx1 - rx0
        layer = Image.new('RGBA', (int(w) + 2, TAG_H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.rounded_rectangle((0, 0, w, TAG_H - 1), 10, fill=INK + (228,))
        ld.rounded_rectangle((0, 0, 14, TAG_H - 1), 6, fill=col + (255,))
        xx = 14 + 18
        ld.text((xx, TAG_H / 2), name, font=font(FONT, 31), fill=WHITE + (255,), anchor='lm')
        xx += ld.textlength(name, font=font(FONT, 31)) + 16
        ld.text((xx, TAG_H / 2), '·', font=font(FONT, 31), fill=col + (255,), anchor='lm')
        xx += ld.textlength('·', font=font(FONT, 31)) + 16
        ld.text((xx, TAG_H / 2), club, font=font(FONT_S, 29), fill=PAPER + (255,), anchor='lm')
        vis = int(w * min(1.0, max(0.0, (t - t0 + 0.05) / 0.20)) * a_out)          # wipe reveal / wipe out
        if vis > 2:
            layer = layer.crop((0, 0, vis, TAG_H))
            im.alpha_composite(layer, (max(0, int(rx0 - 40 * (1 - a_in))), int(ry0)))
    # ---- caption chip: bold white, dark outline, the word being spoken in yellow; pops in as a group
    c = chip_at(t, T)
    if not c:
        return
    t0, t1, words = c
    f, tw, size = _chip_layout(words)
    x0, y0, x1, y1 = chip_rect(words, 1.0)
    pad = 26
    layer = Image.new('RGBA', (int(x1 - x0) + 2 * pad, int(y1 - y0) + 2 * pad), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    spoken = [i for i, (w, tw_, k) in enumerate(words) if t >= tw_]
    cur = spoken[-1] if spoken else 0
    x = pad + STROKE + 4
    ym = layer.size[1] / 2
    scale = _pop(t - t0)
    for i, (w, tw_, key) in enumerate(words):
        txt = w
        if w == COUNT[0]:
            k = max(0.0, min(1.0, (t - tw_) / COUNT[3]))
            k = 1 - (1 - k) ** 3
            val = int(round((COUNT[1] + (COUNT[2] - COUNT[1]) * k) / 500.0)) * 500
            txt = f'£{val:,}'
            if k >= 1.0 and t - tw_ - COUNT[3] < POP:
                scale = 0.45 + _pop(t - tw_ - COUNT[3])        # punch again when the number locks
        elif key and 0.0 <= t - tw_ < POP:
            scale = max(scale, 0.45 + _pop(t - tw_))          # key word punches when it is spoken
        on = (i == cur and t >= tw_) or (key and t >= tw_)
        col = YELLOW if on else WHITE
        alpha = 255 if t >= tw_ or i == 0 else 150            # words not yet spoken sit back a little
        ld.text((x, ym), txt, font=f, fill=col + (alpha,), anchor='lm', stroke_width=STROKE, stroke_fill=INK + (255,))
        x += ld.textlength(w + ' ', font=f)
    sh = layer.split()[3].filter(ImageFilter.GaussianBlur(7)).point(lambda v: int(v * 0.55))
    shadow = Image.new('RGBA', layer.size, INK + (0,))
    shadow.putalpha(sh)
    scale = min(scale, POP_MAX)
    for lay, off in ((shadow, 7), (layer, 0)):
        if abs(scale - 1.0) > 0.004:
            lay = lay.resize((max(2, int(lay.size[0] * scale)), max(2, int(lay.size[1] * scale))), Image.LANCZOS)
        im.alpha_composite(lay, (int(W / 2 - lay.size[0] / 2), int(CHIP_CY * H - lay.size[1] / 2 + off)))

# ---- round 3 timing shared with compose.py and build_audio.py (shots.py asserts it uses the same values)
HOOK_END = 28 / 12          # the hook shot (the tackle first) ends; whip-pan into the walk-up
HOOK_FREEZE = 23 / 12       # hit stop on "five grand"
T_C = 181 / 12              # the drawing in which the boot meets the leg
HIT_STOP = 2 / 12           # two drawings held


def shot_of(t, T):
    t_cut = T_C - 1.75 - 0.05
    return 0 if t < HOOK_END - 1e-6 else 1 if t < T['s1b'] else 2 if t < T['s2'] else 3 if t < t_cut else 4 if t < T['s3'] else 5
