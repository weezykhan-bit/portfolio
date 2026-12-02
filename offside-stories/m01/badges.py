"""Historic club badges, redrawn as cut paper (no copied artwork):
- Chelsea's first badge (1905) showed a Chelsea pensioner (source: Chelsea FC Women heritage post).
- Liverpool's first badge (1892) was the city's coat of arms with the liver bird (sources: thisisanfield.com crest
  history; Wikipedia 'Coat of arms of Liverpool'). Simplified: shield + liver bird holding laver + water, motto ribbon.
Run after gen_assets.py; adds badge_cfc / badge_lfc and their labels to assets/manifest.json."""
exec(open('gen_assets.py').read().split("# ---------------------------------------------------------------- the football")[0])
import json
M.update(json.load(open('assets/manifest.json')))
NAVY, SCARLET, GOLD, FLESH, CREAM, GREEN_, BLUEW = '#0B3FA8', '#c8281d', '#d9a531', '#e8b98f', '#f1ece0', '#3f7d3a', '#2f6db5'


def disc_mask(s, cx, cy, r):
    return np.clip(r - np.hypot(s.XX - cx, s.YY - cy) + 0.5, 0, 1)


def ring_text(s, text, cx, cy, R, size, a_mid, span, colour, face='poster', flip=False):
    """characters spaced along an arc centred on angle a_mid (deg, 0 = top, clockwise), covering `span` degrees"""
    n = len(text)
    for i, ch in enumerate(text):
        if ch == ' ':
            continue
        a = a_mid + (i - (n - 1) / 2) * span / max(n - 1, 1) * (-1 if flip else 1)
        t = np.deg2rad(a)
        x, y = cx + R * np.sin(t), cy - R * np.cos(t)
        rot = -a if not flip else 180 - a
        s.paint(s.text_mask(ch, x, y, size, face, 'mm', rot=rot), colour)


# ---------------------------------------------------------------- Chelsea 1905: the pensioner roundel
W = 460
s = Sheet(W, W, CREAM, nc._seed(), N.PAPER_CORE)
cx = cy = W / 2
s.paint(disc_mask(s, cx, cy, 222) * (1 - disc_mask(s, cx, cy, 158)), NAVY)
s.paint(disc_mask(s, cx, cy, 222) * (1 - disc_mask(s, cx, cy, 216)), GOLD)
s.paint(disc_mask(s, cx, cy, 162) * (1 - disc_mask(s, cx, cy, 156)), GOLD)
ring_text(s, 'CHELSEA FOOTBALL CLUB', cx, cy, 188, 40, 0, 150, CREAM)
ring_text(s, '1905', cx, cy, 188, 44, 180, 30, CREAM, flip=True)
inner = disc_mask(s, cx, cy, 155)
P = lambda pts: poly_mask(s.h, s.w, pts) * inner
s.paint(lines_mask(s.h, s.w, [[(170, 262), (150, 400)]], 7) * inner, '#6b4423')            # walking stick
s.paint(P([(184, 252), (276, 252), (304, 400), (156, 400)]), SCARLET)                       # coat
s.paint(P([(196, 248), (264, 248), (258, 266), (202, 266)]), NAVY)                          # collar
for y in (284, 312, 340, 368):
    s.paint(disc_mask(s, 230, y, 6) * inner, GOLD)                                           # buttons
s.paint(disc_mask(s, 258, 292, 9) * inner, GOLD)                                             # medal
s.paint(disc_mask(s, 170, 268, 12) * inner, FLESH)                                           # hand on the stick
s.paint(P([(196, 166), (266, 166), (270, 212), (254, 236), (208, 236), (194, 212)]), FLESH)  # face
s.paint(P([(194, 186), (180, 196), (194, 202)]), FLESH)                                      # nose (facing left)
s.paint(P([(200, 208), (262, 208), (258, 246), (232, 262), (206, 246)]), '#f7f4ec')         # white beard
s.paint(P([(176, 168), (230, 132), (290, 150), (280, 172), (184, 176)]), '#1b1918')         # tricorne
s.ink(lines_mask(s.h, s.w, [[(184, 174), (280, 172)]], 3) * inner, GOLD, 0.9)               # hat braid
s.cut([(cx + 224 * np.cos(t), cy + 224 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 72, endpoint=False)])
export(s, 'badge_cfc')

# ---------------------------------------------------------------- Liverpool 1892: the city arms (simplified)
w, h = 420, 500
s = Sheet(w, h, CREAM, nc._seed(), N.PAPER_CORE)
arc = [(210 + 170 * np.sin(t), 290 + 160 * np.sin(t / 2) * 0 + 150 * (1 - np.cos(t)) ) for t in []]
shield = [(40, 30), (380, 30), (380, 290)] + [(210 + 170 * np.cos(t), 290 + 170 * np.sin(t)) for t in np.linspace(0, np.pi, 24)] + [(40, 290)]
sh = poly_mask(h, w, shield)
waves = [[(x, y + 10 * np.sin(x / 22)) for x in np.linspace(40, 380, 80)] for y in (380, 405, 430)]
s.paint(lines_mask(h, w, waves, 7) * sh, BLUEW)
B = lambda pts: poly_mask(h, w, pts) * sh
s.paint(B([(205, 210), (262, 120), (300, 86), (296, 140), (262, 222)]), '#1b1918')          # raised wing
s.paint(B([(150, 236), (196, 196), (262, 200), (296, 238), (268, 278), (196, 282)]), '#1b1918')  # body
s.paint(B([(286, 240), (346, 270), (336, 290), (276, 264)]), '#1b1918')                     # tail
s.paint(B([(156, 238), (138, 170), (150, 128), (170, 126), (174, 172), (190, 220)]), '#1b1918')  # neck
s.paint(disc_mask(s, 160, 124, 20) * sh, '#1b1918')                                          # head
s.paint(B([(144, 118), (100, 126), (144, 132)]), '#1b1918')                                  # beak
s.paint(disc_mask(s, 162, 118, 3.5) * sh, CREAM)                                             # eye
s.paint(lines_mask(h, w, [[(104, 126), (92, 160), (104, 196)], [(96, 150), (76, 146)], [(98, 176), (78, 182)]], 5) * sh, GREEN_)  # laver
s.paint(lines_mask(h, w, [[(200, 278), (196, 334)], [(232, 280), (238, 334)], [(184, 336), (210, 334)], [(226, 336), (252, 334)]], 6) * sh, '#1b1918')
s.ink(lines_mask(h, w, [shield + [shield[0]]], 9), '#1b1918', 0.95)
s.ink(lines_mask(h, w, [[(52, 44), (368, 44)]], 2.5), GOLD, 0.9)
s.cut([(x, y) for x, y in shield])
export(s, 'badge_lfc')

label('l_b1905', "CHELSEA'S FIRST BADGE, 1905", 30, 'typewriter_bold')
label('l_b1892', "LIVERPOOL'S FIRST BADGE: THE CITY ARMS, 1892", 26, 'typewriter_bold')
json.dump(M, open('assets/manifest.json', 'w'), indent=1)
print('badges', M['badge_cfc'], M['badge_lfc'])
