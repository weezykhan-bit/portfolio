# Caption schedule and geometry shared by shots.py (--check) and compose.py. No third-party imports.
W, H = 1080, 1920
CAP_CENTRE = 0.75            # caption band centre as a fraction of frame height (brief: 0.72 to 0.78)
CAP_MAX_BOTTOM = 0.84        # Instagram UI covers what is below this
LINE_H, PAD_Y, SIDE = 82, 24, 54
LABEL = (196, 246)           # "Illustration · not real footage" label, px from top


def caps(T):
    l1, l2, l3 = T['l']
    END = T['END']
    return [
        (l1, l2 - 0.12, ["Roy Keane was fined £5,000", "for a tackle on", "Erling Haaland's dad."],
         [l1 + 0.25 + i * 0.33 for i in range(12)]),
        (l2, l3 - 0.12, ["Then he wrote about it:", "£150,000."],
         [l2 + 0.0, l2 + 0.3, l2 + 0.6, l2 + 0.95, l2 + 1.2, l2 + 3.45]),
        (l3, END, ["2001, Manchester derby.", "Red card."],
         [l3 + 0.0, l3 + 1.15, l3 + 1.75, T['card'] + 0.0, T['card'] + 0.25]),
    ]


def band_px(lines):
    """(top, bottom) of the caption box in pixels for a caption with this many lines."""
    h = LINE_H * len(lines) + 2 * PAD_Y
    top = round(CAP_CENTRE * H - h / 2)
    return top, top + h


def band_at(t, T):
    """(top, bottom) as fractions of frame height for the caption on screen at time t, or None."""
    for t0, t1, lines, _ in caps(T):
        if t0 <= t < t1:
            a, b = band_px(lines)
            return a / H, b / H
    return None
