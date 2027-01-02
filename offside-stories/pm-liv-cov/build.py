"""PM-LIV-COV "Liverpool 2-1 Coventry City: how it happened" (vertical Reel, 1080x1920, 30 fps). The c00 paper-collage kit
(club-colour fields, big captions, real crests, drawn shirts, flip boards, hit stops, grade layer) plus top-down pitch diagrams:
markers in club colours with surnames, line-draw arrows, a ball, highlighted zones. Every diagram carries an ILLUSTRATION tag.
Cue times come from vo/script.json (gen_vo.py). Facts: FACTS.md only. Photos: only the CC0 files listed in FACTS.md (crop only).
Writes index.html (picture only), compositions/film.html, assets/audio/vo.wav and events.json (sound events for mix.py)."""
import json, os, re, random, difflib
import numpy as np, soundfile as sf
from PIL import ImageFont, Image

S = json.load(open('vo/script.json'))
K = {d['key']: i for i, d in enumerate(S)}
HOLD = 1.0
END = round(S[-1]['start'] + S[-1]['dur'] + HOLD, 2)
sr = 24000; vo = np.zeros(int(END * sr))
for i, x in enumerate(S):
    a, _ = sf.read(f'vo/p{i:03d}.wav'); k = int(x['start'] * sr); vo[k:k + len(a)] = a
os.makedirs('assets/audio', exist_ok=True); sf.write('assets/audio/vo.wav', vo, sr)
random.seed(2127)
W, H = 1080, 1920
PHOTOS = [k for k in ('macallister', 'nyoni', 'szoboszlai') if os.path.exists(f'assets/img/ph_{k}.jpg')]
PHOTO_CRED = 'PHOTOS: TIMMY96 · CC0 · WIKIMEDIA COMMONS · JAN 2026' if PHOTOS else ''
_F = {}


def tw(text, size):
    f = _F.setdefault(size, ImageFont.truetype('assets/fonts/league-400-normal.ttf', size))
    return f.getlength(text) + 0.02 * size * len(text) + 0.6 * size


def fit(text, size, maxw=1000):
    while tw(text, size) > maxw: size -= 4
    return size


# ------------------------------------------------------------------ timing: align the caption text with the spoken text
def norm(t): return re.sub(r"[^a-z0-9£€']", '', t.lower())


for d in S:
    a = d['show'].split(); b = d['say'].split()
    w = [0.0] * len(a)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [norm(x) for x in a], [norm(x) for x in b]).get_opcodes():
        tot = sum(len(x) + 1 for x in b[j1:j2])
        if op == 'equal':
            for k in range(i2 - i1): w[i1 + k] = len(b[j1 + k]) + 1
        elif i2 > i1:
            for k in range(i1, i2): w[k] = max(tot, 2) / (i2 - i1)
        elif i1 > 0: w[i1 - 1] += tot
    d['tok'] = a; d['cum'] = [0.0]
    for x in w: d['cum'].append(d['cum'][-1] + x)


def st(key): return S[K[key]]['start']
def en(key): return S[K[key]]['start'] + S[K[key]]['dur']


def on(key, sub, off=0.0):
    """time at which line `key` reaches the words `sub` (in the caption text)"""
    d = S[K[key]]; i = d['show'].index(sub); k = len(d['show'][:i].split())
    return d['start'] + d['dur'] * 0.97 * d['cum'][k] / d['cum'][-1] + off


# ------------------------------------------------------------------ kit
html, js, ev, scenes = [], [], [], []
uid = [0]; cur = {}
INK, CREAM, YEL, RED, NAVY, SKY, GRN, BLK, BAY = '#1f1c1a', '#F1ECE0', '#F2C200', '#D42A2A', '#132257', '#6CABDD', '#0a7a3e', '#141210', '#DC052D'
STY = {'ink': (CREAM, INK), 'yel': (YEL, INK), 'red': (RED, CREAM), 'blk': (BLK, CREAM), 'navy': (NAVY, CREAM), 'sky': (SKY, '#0d1b3a'), 'grn': (GRN, CREAM), 'bay': (BAY, CREAM), 'lfc': ('#C8102E', '#ffffff')}
TINT = {'none': 'rgba(0,0,0,0)', 'cool': 'rgba(30,70,160,.13)', 'warm': 'rgba(255,170,40,.10)', 'red': 'rgba(200,20,20,.13)', 'cold': 'rgba(0,170,200,.10)',
        'money': 'rgba(40,120,70,.10)', 'bright': 'rgba(255,255,255,.05)'}


def nid(p='e'):
    uid[0] += 1; return f'{p}{uid[0]}'


def sfx(name, t, vol): ev.append((name, round(max(0, t), 3), vol))


def scene(k0, bg, tint='none', ghost='', cam='in', lead=0.12, foot=('lfc',)):
    """a scene that starts `lead` seconds before the first word of line k0 and runs to the next scene"""
    t0 = 0.0 if K[k0] == 0 else st(k0) - lead
    if scenes: scenes[-1]['t1'] = t0
    c = dict(id=f's{len(scenes)}', t0=t0, t1=END, bg=bg, tint=tint, ghost=ghost, fg=[], mid=[], cam=cam, k0=k0, foot=foot)
    scenes.append(c); cur.clear(); cur.update(c=c)
    if t0 > 0: sfx('whoosh', t0 - 0.06, 0.3)
    return c


def el(inner, cx, cy, rot=0, layer='fg', w=None, cls=''):
    i = nid(); c = cur['c']
    c[layer].append(f'<div class="e {cls}" id="{i}" data-layout-allow-overlap data-layout-allow-overflow data-layout-allow-occlusion style="left:{cx:.0f}px;top:{cy:.0f}px;{f"width:{w}px;" if w else ""}opacity:0">{inner}</div>')
    js.append(f'gsap.set("#{i}",{{xPercent:-50,yPercent:-50,rotation:{rot}}});')
    return dict(id=i, rot=rot, cx=cx, cy=cy)


def land(p, t, snd='pop', vol=0.42, big=False, dr=None):
    """stretch on the way in, squash on impact, settle; rotation overshoots and rocks (secondary motion)"""
    i, rot = p['id'], p['rot']; dr = dr if dr is not None else random.choice([-9, 8, -6, 7])
    if t < 0.05:   # frame 0: already on screen and moving
        js.append(f'tl.set("#{i}",{{opacity:1}},0);')
        js.append(f'tl.fromTo("#{i}",{{scale:1.16,rotation:{rot + dr * 0.5}}},{{scale:1,rotation:{rot},duration:0.55,ease:"back.out(2.4)"}},0);')
    else:
        js.append(f'tl.set("#{i}",{{opacity:1}},{t:.3f});')
        a = 1.9 if big else 1.45
        js.append(f'tl.fromTo("#{i}",{{scaleX:{a * 0.86:.2f},scaleY:{a * 1.14:.2f},y:-46}},{{scaleX:1.08,scaleY:0.9,y:0,duration:0.11,ease:"power2.in",immediateRender:false}},{t:.3f});')
        js.append(f'tl.to("#{i}",{{scaleX:1,scaleY:1,duration:0.42,ease:"elastic.out(1.1,0.45)"}},{t + 0.11:.3f});')
        js.append(f'tl.fromTo("#{i}",{{rotation:{rot + dr}}},{{rotation:{rot},duration:0.7,ease:"elastic.out(1,0.38)",immediateRender:false}},{t:.3f});')
    if snd: sfx(snd, t + (0 if t < 0.05 else 0.09), vol)
    if big and t >= 0.05: sfx('impact-bass-1', t + 0.09, 0.5); shake(t + 0.11)
    return p


def shake(t, amp=12):
    js.append(f'tl.fromTo("#{cur["c"]["id"]} .shk",{{x:0}},{{x:{amp},duration:0.04,yoyo:true,repeat:5,ease:"none",immediateRender:false,overwrite:"auto"}},{t:.3f});')


def hitstop(t, col='#fff'):
    """flash, shake, a camera punch and a deep hit on the same frame"""
    js.append(f'tl.set("#flash",{{backgroundColor:"{col}"}},{t:.3f});')
    js.append(f'tl.fromTo("#flash",{{opacity:0.85}},{{opacity:0,duration:0.32,ease:"power2.out",immediateRender:false}},{t:.3f});')
    shake(t + 0.1, 20); sfx('impact-bass-2', t, 0.75); sfx('sparkle', t + 0.12, 0.22)
    c = cur['c']['id']
    js.append(f'tl.fromTo("#{c} .pun",{{scale:1.09}},{{scale:1.0,duration:0.5,ease:"power3.out",immediateRender:false}},{t + 0.1:.3f});')


def scraps(cx, cy, t, cols, n=22):
    """seeded paper scraps (one component, n instances): burst, then fall"""
    for k in range(n):
        i = nid('f'); ang = random.uniform(-3.0, -0.14); dist = random.uniform(200, 560); col = cols[k % len(cols)]
        cur['c']['fg'].append(f'<div class="cf" id="{i}" style="left:{cx}px;top:{cy}px;background:{col};width:{random.choice([14, 18, 24])}px;height:{random.choice([10, 14, 26])}px"></div>')
        x, y = dist * np.cos(ang), dist * np.sin(ang)
        js.append(f'tl.set("#{i}",{{opacity:1}},{t:.3f});')
        js.append(f'tl.fromTo("#{i}",{{x:0,y:0,rotation:0}},{{x:{x:.0f},y:{y:.0f},rotation:{random.randint(-400, 400)},duration:0.7,ease:"power3.out",immediateRender:false}},{t:.3f});')
        js.append(f'tl.to("#{i}",{{y:{y + random.uniform(260, 520):.0f},x:{x + random.uniform(-60, 60):.0f},rotation:{random.randint(-600, 600)},opacity:0,duration:{random.uniform(0.9, 1.4):.2f},ease:"power1.in"}},{t + 0.7:.3f});')


def chip(text, size, sty='ink', glow=False, maxw=1000):
    bg, fg = STY[sty]; size = fit(text, size, maxw)
    g = f'text-shadow:0 0 {size // 4}px {fg}88;' if glow else ''
    return f'<div class="chip" style="font-size:{size}px;background-color:{bg};color:{fg};{g}">{text}</div>'


def note(text): return f'<div class="note">{text}</div>'
def crest(club, h): return f'<img class="cr" src="assets/img/cr_{club}.png" style="height:{h}px">'
def stamp(text, size, col): return f'<div class="stamp" style="font-size:{fit(text, size, 960)}px;color:{col};border-color:{col}">{text}</div>'


SHIRT = '170,8 210,44 310,44 350,8 512,78 466,214 398,180 398,522 122,522 122,180 54,214 8,78'


def shirt(club, name, sc=0.8):
    fill, ink, trim = {'lfc': ('#C8102E', '#ffffff', '#F1ECE0'), 'cov': (SKY, '#0d1b3a', '#f7f5ee'), 'gk': ('#23262d', '#F2C200', '#F2C200')}[club]
    fs = min(104, 262 / (0.40 * len(name)))
    w, h = round(520 * sc), round(530 * sc)
    return (f'<svg class="sh" width="{w}" height="{h}" viewBox="-14 -14 548 558"><defs><pattern id="wv{uid[0]}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(38)">'
            f'<rect width="7" height="2" fill="#000" opacity=".06"/></pattern></defs>'
            f'<polygon points="{SHIRT}" fill="{CREAM}" stroke="{CREAM}" stroke-width="26" stroke-linejoin="round"/>'
            f'<polygon points="{SHIRT}" fill="{fill}"/><polygon points="{SHIRT}" fill="url(#wv{uid[0]})"/>'
            f'<polygon points="350,8 512,78 466,214 398,180" fill="#000" opacity=".07"/>'
            f'<rect x="122" y="498" width="276" height="24" fill="{trim}"/><polygon points="205,40 315,40 300,62 220,62" fill="{trim}"/>'
            f'<text x="260" y="{300 + fs * 0.32:.0f}" text-anchor="middle" font-family="League Gothic" font-size="{fs:.0f}" fill="{ink}" letter-spacing="2">{name}</text></svg>')


def photo(key, w): return f'<div class="ph" style="width:{w}px;height:{w * 1.25:.0f}px"><img src="assets/img/ph_{key}.jpg" style="width:{w - 20}px;height:{w * 1.25 - 20:.0f}px"><div class="tape" style="left:{w * 0.5 - 70:.0f}px"></div></div>'
def PHC(key, w, cx, cy, t, rot=-3, big=False): return land(el(photo(key, w), cx, cy, rot), t, 'pop', 0.45, big)


def feeboard(cx, cy, sc, label, before, after, t, tflip, sty='yel', big=True):
    """fee board: a label on a black board and one wide card that flips from `before` to `after`"""
    i = nid('b'); bg, fg = STY[sty]
    inner = (f'<div class="fb" style="width:{760 * sc:.0f}px;height:{400 * sc:.0f}px"><div class="fbi" style="transform:scale({sc});transform-origin:0 0">'
             f'<div class="fbl">{label}</div>'
             f'<div class="fslot" id="{i}S"><div class="fg0" style="opacity:1">{before}</div>'
             f'<div class="fg0" data-layout-allow-overlap id="{i}N" style="background-color:{bg};color:{fg};text-shadow:0 0 44px rgba(255,255,255,.75),0 0 90px {bg}">{after}</div></div>'
             f'</div></div>')
    p = el(inner, cx, cy, random.choice([-1.5, 1.2])); land(p, t, 'impact-bass-1', 0.45)
    js.append(f'tl.to("#{i}S .fg0",{{scaleY:0.02,duration:0.08,ease:"power2.in",overwrite:"auto"}},{tflip:.3f});')
    js.append(f'tl.set("#{i}N",{{opacity:1}},{tflip + 0.08:.3f});')
    js.append(f'tl.fromTo("#{i}N",{{scaleY:0.02,scaleX:1.3}},{{scaleY:1,scaleX:1,duration:0.34,ease:"elastic.out(1.1,0.5)",immediateRender:false}},{tflip + 0.08:.3f});')
    sfx('impact-bass-2' if big else 'impact-bass-1', tflip + 0.08, 0.7 if big else 0.5); sfx('key-press', tflip, 0.5); shake(tflip + 0.12)
    return p


def C(text, size, sty, cx, cy, t, rot=None, big=False, glow=False, snd='pop', maxw=1000):
    return land(el(chip(text, size, sty, glow, maxw), cx, cy, rot if rot is not None else random.choice([-2.5, -1.5, 1.5, 2.5])), t, snd, 0.42, big)


def N(text, cx, cy, t): return land(el(note(text), cx, cy, random.choice([-0.8, 0.8])), t, 'click-soft', 0.5, dr=2)
def CR(club, h, cx, cy, t, rot=0, big=False): return land(el(crest(club, h), cx, cy, rot), t, 'pop', 0.4, big)
def SH(club, name, cx, cy, t, sc=0.8, rot=-4, big=False): return land(el(shirt(club, name, sc), cx, cy, rot), t, 'pop', 0.45, big)
def fade(p, t, d=0.2): js.append(f'tl.to("#{p["id"]}",{{opacity:0,duration:{d}}},{t:.3f});')
def tilt(p, t, r=-24, y=46): js.append(f'tl.to("#{p["id"]}",{{rotation:{r},y:{y},duration:0.5,ease:"bounce.out",overwrite:"auto"}},{t:.3f});')


def strike(cx, cy, w, t, rot=-5):
    p = el('<div class="strike"></div>', cx, cy, rot, w=w)
    js.append(f'tl.set("#{p["id"]}",{{opacity:1}},{t:.3f});tl.fromTo("#{p["id"]}",{{scaleX:0}},{{scaleX:1,duration:0.18,ease:"power2.out",immediateRender:false}},{t:.3f});'); sfx('whoosh', t - 0.05, 0.4)



# ================================================================== pitch-diagram kit (top-down boards; every board carries an ILLUSTRATION tag)
BX, BW = 80, 920
LFCR, COVB, GKC = '#C8102E', '#6CABDD', '#23262d'
MKC = {'lfc': (LFCR, '#fff'), 'cov': (COVB, '#0d1b3a'), 'gk': (GKC, '#F2C200')}
LN = 'fill="none" stroke="#F1ECE0" stroke-width="5" stroke-opacity=".82"'


def board(kind, t, by=330, bh=760):
    """top-down pitch board. kind 'box': attacking goal at the top; 'half': own goal at the bottom; 'patch': plain grass"""
    cur['by'] = by
    if kind == 'box':
        g = (f'<path d="M30,{bh + 10} V90 H890 V{bh + 10}" {LN}/><rect x="170" y="90" width="580" height="240" {LN}/><rect x="340" y="90" width="240" height="60" {LN}/>'
             f'<rect x="400" y="50" width="120" height="40" fill="rgba(241,236,224,.28)" stroke="#F1ECE0" stroke-width="6"/>'
             f'<circle cx="460" cy="250" r="6" fill="#F1ECE0"/><path d="M385,330 A95 95 0 0 0 535,330" {LN}/>'
             f'<path d="M30,112 A22 22 0 0 0 52,90" {LN}/><path d="M890,112 A22 22 0 0 1 868,90" {LN}/>')
    elif kind == 'half':
        gl = bh - 70
        g = (f'<path d="M30,-10 V{gl} H890 V-10" {LN}/><path d="M30,40 H890" {LN}/><path d="M365,40 A95 95 0 0 0 555,40" {LN}/>'
             f'<rect x="170" y="{gl - 240}" width="580" height="240" {LN}/><rect x="340" y="{gl - 60}" width="240" height="60" {LN}/>'
             f'<rect x="400" y="{gl}" width="120" height="40" fill="rgba(241,236,224,.28)" stroke="#F1ECE0" stroke-width="6"/>'
             f'<circle cx="460" cy="{gl - 160}" r="6" fill="#F1ECE0"/><path d="M385,{gl - 240} A95 95 0 0 1 535,{gl - 240}" {LN}/>')
    else:
        g = f'<path d="M-10,{bh * 0.5:.0f} H930" {LN} stroke-dasharray="4 26"/>'
    p = el(f'<div class="pb" style="width:{BW}px;height:{bh}px"><svg width="{BW}" height="{bh}" viewBox="0 0 {BW} {bh}">{g}</svg>'
           f'<div class="ill">ILLUSTRATION</div></div>', BX + BW / 2, by + bh / 2, 0)
    i = p['id']
    if t < 0.05: js.append(f'tl.set("#{i}",{{opacity:1}},0);')
    else:
        js.append(f'tl.set("#{i}",{{opacity:1}},{t:.3f});')
        js.append(f'tl.fromTo("#{i}",{{scaleX:1.06,scaleY:0.94,y:30}},{{scaleX:1,scaleY:1,y:0,duration:0.5,ease:"back.out(1.8)",immediateRender:false}},{t:.3f});')
        sfx('impact-bass-1', t + 0.05, 0.3)
    return p


def P(x, y): return BX + x, cur['by'] + y


def mk(x, y, club, name=None, t=0.0, lab='b', snd=True):
    """player marker in club colour; named markers are bigger and carry a surname tag (above 'a' or below 'b')"""
    bg, fg = MKC[club]; s = 72 if name else 44; X, Y = P(x, y)
    tag = f'<div class="ml ml{lab}">{name}</div>' if name else ''
    ring = '#F1ECE0' if name else 'rgba(241,236,224,.7)'
    p = el(f'<div class="mkw" style="width:{s}px;height:{s}px"><div class="mk" style="width:{s}px;height:{s}px;background:{bg};border:{6 if name else 4}px solid {ring};opacity:{1 if name else .78}"></div>{tag}</div>', X, Y, 0, cls='mke')
    i = p['id']; p['x'], p['y'] = x, y; p['ox'] = p['oy'] = 0.0
    js.append(f'tl.set("#{i}",{{opacity:1}},{t:.3f});')
    js.append(f'tl.fromTo("#{i} .mkw",{{scaleX:0.5,scaleY:1.7,y:-40}},{{scaleX:1.2,scaleY:0.8,y:0,duration:0.1,ease:"power2.in",immediateRender:false}},{t:.3f});')
    js.append(f'tl.to("#{i} .mkw",{{scaleX:1,scaleY:1,duration:0.4,ease:"elastic.out(1.1,0.45)"}},{t + 0.1:.3f});')
    if name and snd: sfx('pop', t + 0.09, 0.4)
    return p


def crowd(pts, club, t, step=0.03):
    """procedural instancing: one marker component, n instances with a per-index delay"""
    return [mk(x, y, club, None, t + k * step) for k, (x, y) in enumerate(pts)]


def move(p, x, y, t, d=0.6):
    i = p['id']; dx, dy = x - p['x'], y - p['y']; p['ox'] += dx; p['oy'] += dy
    js.append(f'tl.to("#{i}",{{x:{p["ox"]:.1f},y:{p["oy"]:.1f},duration:{d},ease:"power2.inOut"}},{t:.3f});')
    ang = np.degrees(np.arctan2(dy, dx))
    js.append(f'tl.fromTo("#{i} .mk",{{scaleX:1,scaleY:1}},{{scaleX:1.22,scaleY:0.82,rotation:{ang:.0f},duration:{d * 0.4:.2f},ease:"power2.out",immediateRender:false}},{t:.3f});')
    js.append(f'tl.to("#{i} .mk",{{scaleX:1,scaleY:1,duration:0.45,ease:"elastic.out(1.2,0.4)"}},{t + d * 0.75:.3f});')
    p['x'], p['y'] = x, y; sfx('whoosh', t, 0.22)


def leave(p, t, dx=0, dy=0):
    js.append(f'tl.to("#{p["id"]}",{{x:{p["ox"] + dx:.1f},y:{p["oy"] + dy:.1f},opacity:0,duration:0.45,ease:"power2.in"}},{t:.3f});'); sfx('whoosh', t, 0.25)


def qpts(a, c, b, n=24):
    return [((1 - u) ** 2 * a[0] + 2 * u * (1 - u) * c[0] + u * u * b[0], (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * c[1] + u * u * b[1]) for u in np.linspace(0, 1, n)]


def arrow(a, b, t, d=0.45, col='#F2C200', c=None, wdt=10, head=True, hit=False, alpha=1.0):
    """line-draw arrow on the board (stroke-dashoffset from the path length to 0), the head pops in late (secondary motion), chalk dust at the tip"""
    i = nid('a'); bh = 1200
    pts = qpts(a, c, b) if c else [a, b]
    L = sum(np.hypot(q[0] - p_[0], q[1] - p_[1]) for p_, q in zip(pts, pts[1:])) + 4
    dpath = f'M{a[0]},{a[1]} Q{c[0]},{c[1]} {b[0]},{b[1]}' if c else f'M{a[0]},{a[1]} L{b[0]},{b[1]}'
    X, Y = P(0, 0)
    cur['c']['fg'].append(f'<svg class="arw" data-layout-ignore style="left:{X}px;top:{Y}px;opacity:{alpha}" width="{BW}" height="{bh}" viewBox="0 0 {BW} {bh}">'
                          f'<path id="{i}" d="{dpath}" fill="none" stroke="{col}" stroke-width="{wdt}" stroke-linecap="round" stroke-dasharray="{L:.0f}" stroke-dashoffset="{L:.0f}"/></svg>')
    js.append(f'tl.to("#{i}",{{strokeDashoffset:0,duration:{d},ease:"power2.inOut"}},{t:.3f});')
    sfx('whoosh', t, 0.3)
    if head:
        e0 = pts[-2]; ang = np.degrees(np.arctan2(b[1] - e0[1], b[0] - e0[0]))
        hx, hy = P(*b)
        h = el(f'<svg width="44" height="44" viewBox="-22 -22 44 44"><polygon points="20,0 -12,-16 -12,16" fill="{col}"/></svg>', hx, hy, ang)
        js.append(f'tl.set("#{h["id"]}",{{opacity:{alpha}}},{t + d * 0.85:.3f});')
        js.append(f'tl.fromTo("#{h["id"]}",{{scale:2.2}},{{scale:1,duration:0.3,ease:"back.out(3)",immediateRender:false}},{t + d * 0.85:.3f});')
        dust(hx, hy, t + d * 0.9); sfx('click-soft', t + d * 0.9, 0.5)
    return pts


def dust(cx, cy, t, n=7):
    """chalk dust: seeded, a few sprites, short life"""
    for k in range(n):
        i = nid('d'); ang = random.uniform(0, 6.28); dist = random.uniform(30, 90); s = random.choice([8, 10, 14])
        cur['c']['fg'].append(f'<div class="cf" id="{i}" style="left:{cx:.0f}px;top:{cy:.0f}px;background:#F1ECE0;width:{s}px;height:{s}px;border-radius:50%"></div>')
        js.append(f'tl.set("#{i}",{{opacity:0.9}},{t:.3f});')
        js.append(f'tl.fromTo("#{i}",{{x:0,y:0}},{{x:{dist * np.cos(ang):.0f},y:{dist * np.sin(ang):.0f},opacity:0,duration:{random.uniform(0.45, 0.8):.2f},ease:"power2.out",immediateRender:false}},{t:.3f});')


def ball(pts, t, d, hide=None):
    X, Y = P(*pts[0])
    p = el('<div class="ball"></div>', X, Y, 0)
    i = p['id']; js.append(f'tl.set("#{i}",{{opacity:1}},{t:.3f});')
    seg = d / (len(pts) - 1)
    for k, (a, b) in enumerate(zip(pts, pts[1:])):
        js.append(f'tl.to("#{i}",{{x:{b[0] - pts[0][0]:.1f},y:{b[1] - pts[0][1]:.1f},duration:{seg:.4f},ease:"none"}},{t + k * seg:.3f});')
    js.append(f'tl.fromTo("#{i} .ball",{{scaleX:1.5,scaleY:0.7}},{{scaleX:1,scaleY:1,duration:0.25,ease:"elastic.out(1.2,0.4)",immediateRender:false}},{t + d:.3f});')
    if hide: js.append(f'tl.set("#{i}",{{opacity:0}},{hide:.3f});')
    return p


def zone(x, y, w, h, t, col='242,194,0'):
    X, Y = P(x + w / 2, y + h / 2)
    p = el(f'<div class="zone" style="width:{w}px;height:{h}px;background:rgba({col},.38);border:5px solid rgba({col},.95);box-shadow:0 0 34px rgba({col},.8)"></div>', X, Y, 0)
    js.append(f'tl.fromTo("#{p["id"]}",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(2)",immediateRender:false}},{t:.3f});')
    js.append(f'tl.to("#{p["id"]}",{{opacity:0.45,duration:0.4,yoyo:true,repeat:5,ease:"sine.inOut"}},{t + 0.3:.3f});'); sfx('pop', t, 0.35)
    return p


def SB(cx, cy, sc, a, b, t, flips=(), rot=-1.2):
    """score board: LIVERPOOL / COVENTRY rows, each digit card can flip once. flips: (row 0|1, new value, time, big)"""
    i = nid('s'); rows = ''
    for r, (nm, v, col) in enumerate((('LIVERPOOL', a, LFCR), ('COVENTRY', b, COVB))):
        nv = next((f[1] for f in flips if f[0] == r), None)
        new = f'<div class="sd sdn" data-layout-allow-overlap id="{i}N{r}" style="opacity:0">{nv}</div>' if nv is not None else ''
        rows += (f'<div class="sr" style="top:{14 + r * 158}px"><div class="sn" style="border-left:18px solid {col}">{nm}</div>'
                 f'<div class="ss"><div class="sd" data-layout-allow-occlusion id="{i}O{r}">{v}</div>{new}</div></div>')
    p = el(f'<div class="sb" style="width:{760 * sc:.0f}px;height:{346 * sc:.0f}px"><div class="sbi" style="transform:scale({sc});transform-origin:0 0">{rows}</div></div>', cx, cy, rot)
    land(p, t, 'impact-bass-1', 0.45)
    for r, nv, tf, big in flips:
        js.append(f'tl.to("#{i}O{r}",{{scaleY:0.02,duration:0.08,ease:"power2.in",overwrite:"auto"}},{tf:.3f});')
        js.append(f'tl.set("#{i}N{r}",{{opacity:1}},{tf + 0.08:.3f});')
        js.append(f'tl.fromTo("#{i}N{r}",{{scaleY:0.02,scaleX:1.3}},{{scaleY:1,scaleX:1,duration:0.34,ease:"elastic.out(1.1,0.5)",immediateRender:false}},{tf + 0.08:.3f});')
        sfx('key-press', tf, 0.5); sfx('impact-bass-2' if big else 'impact-bass-1', tf + 0.08, 0.7 if big else 0.5); shake(tf + 0.12)
    return p


def HERO(key, club, name, cx, cy, t, w=420, sc=0.8, rot=-3, big=False):
    """a licence-clean photo card when assets/img/ph_<key>.jpg exists, otherwise the drawn shirt with the name"""
    if key in PHOTOS: return PHC(key, w, cx, cy, t, rot, big)
    return SH(club, name, cx, cy, t, sc, rot, big)


# Layout: every word sits inside the shared 9:16 safe area (y 288-1248, x 90-990); captions are the bottom of that band (y 1118-1250).
# ================================================================== 1 HOOK: "17th-placed Coventry led Liverpool at Anfield." / "Liverpool won it in stoppage time."
scene('h1', 'split', 'none', ghost='2-1', cam='hook', foot=('lfc', 'cov'))
twon = on('h2', 'won') + 0.02
CR('cov', 250, 250, 410, 0.0, -7); CR('lfc', 250, 830, 410, 0.0, 7)
SB(540, 735, 1.05, 0, 1, 0.0, flips=((0, 2, twon, True),))
c17 = C('17TH', 130, 'yel', 540, 440, 0.0, 6, glow=True)
led = C('COVENTRY LED AT ANFIELD', 130, 'sky', 540, 1010, 0.0, -1.5, maxw=940)
hitstop(twon + 0.1, '#ff3b3b'); scraps(540, 700, twon + 0.12, [CREAM, YEL, LFCR], 22)
fade(led, twon, 0.12)
C('LIVERPOOL WON IT', 150, 'lfc', 540, 1010, twon + 0.16, 1.5, big=True, maxw=940)
ts_ = on('h2', 'stoppage')
if 'macallister' in PHOTOS:
    fade(c17, ts_ - 0.1, 0.1); PHC('macallister', 225, 540, 405, ts_, -4, big=True); C("MAC ALLISTER 90+1'", 60, 'yel', 540, 528, ts_ + 0.2, -3, maxw=420)
else: land(el(stamp("90+1'", 130, '#F2C200'), 215, 566, -8), ts_, 'pop', 0.4, big=True)

# ================================================================== 2 BRIDGE: "How? Here's how it happened."
scene('br', 'dark', 'cool', ghost='?', cam='out', foot=('lfc', 'cov'))
C('HOW?', 360, 'yel', 540, 560, st('br') + 0.02, -3, big=True, glow=True)
C("HERE'S HOW IT HAPPENED", 120, 'ink', 540, 880, on('br', "Here's"), 1.5, maxw=920)
N('PREMIER LEAGUE · SAT 2 JAN 2027 · ANFIELD', 540, 1010, on('br', "Here's", 0.3))

# ================================================================== 3 TORP: "Minute 42. Jay Dasilva slips a pass down the left of the box." / "Victor Torp shoots from a tight angle." / "It goes under Alisson at the near post. 1-0 Coventry."
scene('f2', 'green', 'cold', ghost='42', cam='in', foot=('cov',))
t0 = st('f2')
board('box', t0 + 0.02)
crowd([(330, 260), (470, 300), (610, 250), (300, 380), (560, 400)], 'lfc', t0 + 0.2)
crowd([(520, 330), (700, 470)], 'cov', t0 + 0.35)
mk(460, 118, 'gk', 'ALISSON', t0 + 0.3, 'b')
das = mk(105, 560, 'cov', 'DASILVA', on('f2', 'Jay'), 'b')
torp = mk(215, 470, 'cov', 'TORP', on('f2', 'Jay', 0.25), 'b')
C("42'", 130, 'yel', 180, 318, t0 + 0.05, -4)
tp = on('f2', 'slips')
arrow((120, 530), (210, 262), tp, 0.55, '#F1ECE0'); ball([(120, 530), (210, 262)], tp, 0.55, hide=on('f3', 'shoots'))
move(torp, 215, 232, tp + 0.1, 0.55)
N('DOWN THE LEFT OF THE BOX', 690, 640, on('f2', 'down'))
tsh = on('f3', 'shoots')
N('TIGHT ANGLE', 250, 520, on('f3', 'tight'))
arrow((232, 214), (408, 100), tsh, 0.4, '#F2C200', wdt=12); ball([(232, 214), (408, 100)], tsh, 0.4)
tg = on('f4', 'under')
zone(372, 46, 76, 96, tg)
N('UNDER ALISSON · NEAR POST', 690, 520, on('f4', 'near'))
tgo = on('f4', '1-0')
SB(470, 960, 0.62, 0, 0, tgo - 0.25, flips=((1, 1, tgo, True),)); hitstop(tgo + 0.1, '#8fd0ff')
scraps(540, 960, tgo + 0.12, [CREAM, COVB, '#fff'], 18)

# ================================================================== 4 STAKE: "Half-time: 5th is losing at home to 17th."
scene('sk', 'sky', 'cold', ghost='HT', cam='out', foot=('lfc', 'cov'))
C('HALF-TIME', 190, 'yel', 540, 410, st('sk') + 0.02, -2, big=True)
ta = on('sk', '5th')
C('5TH', 120, 'ink', 185, 650, ta, -2); CR('lfc', 170, 375, 650, ta + 0.05, -4); C('LIVERPOOL', 110, 'lfc', 640, 650, ta + 0.1, 1, maxw=400); C('0', 150, 'blk', 930, 650, ta + 0.15, 3)
tb_ = on('sk', '17th')
C('17TH', 120, 'ink', 185, 870, tb_, 2); CR('cov', 170, 375, 870, tb_ + 0.05, 4); C('COVENTRY', 110, 'sky', 640, 870, tb_ + 0.1, -1, maxw=400); C('1', 150, 'yel', 930, 870, tb_ + 0.15, -3, big=True, glow=True)
N('TABLE POSITIONS AT KICK-OFF', 540, 1030, tb_ + 0.4)

# ================================================================== 5 TURN: "Here's the turn: Andoni Iraola's changes."
scene('tn', 'red', 'warm', ghost='46', cam='in', lead=0.1, foot=('lfc',))
sfx('riser', st('tn') - 2.5, 0.24)
C("HERE'S", 200, 'ink', 540, 420, st('tn') + 0.02, -3)
C('THE TURN', 300, 'yel', 540, 680, on('tn', 'the'), 2, big=True, glow=True, maxw=900)
C("ANDONI IRAOLA'S CHANGES", 118, 'ink', 540, 930, on('tn', 'Andoni'), -1.5, maxw=920)
N('LIVERPOOL HEAD COACH', 540, 1040, on('tn', 'Andoni', 0.3))

# ================================================================== 6 SHAPE + STEP 1: "Liverpool start 4-2-3-1. At half-time, Frimpong off, Trey Nyoni on." / "Nyoni goes into midfield. Dominik Szoboszlai moves to right-back."
scene('t1', 'green', 'warm', ghost='46', cam='out', foot=('lfc',))
t0 = st('t1')
board('half', t0 + 0.02)
mk(460, 652, 'gk', None, t0 + 0.2)
crowd([(150, 520), (360, 545), (560, 545)], 'lfc', t0 + 0.22)           # left-back and the two centre-backs
crowd([(360, 370)], 'lfc', t0 + 0.32)                                  # the other midfielder
crowd([(190, 210), (460, 190), (730, 210), (460, 90)], 'lfc', t0 + 0.38)   # the three and the one
fri = mk(770, 520, 'lfc', 'FRIMPONG', t0 + 0.3, 'b')
szo = mk(560, 370, 'lfc', 'SZOBOSZLAI', t0 + 0.36, 'a')
sh1 = C('4-2-3-1', 130, 'yel', 215, 318, on('t1', '4-2-3-1'), -4)
sh2 = N('STARTING SHAPE · FROM THE LINE-UPS', 660, 318, on('t1', '4-2-3-1', 0.2))
fade(sh1, on('t1', 'At') - 0.1, 0.1); fade(sh2, on('t1', 'At') - 0.1, 0.1)
tf = on('t1', 'Frimpong')
C("46' · HALF-TIME", 96, 'ink', 300, 318, on('t1', 'At'), -3)
leave(fri, tf + 0.25, dx=190)
land(el(stamp('OFF', 90, '#ff3030'), 880, 950, 8), tf + 0.3, 'pop', 0.4)
nyo = mk(840, 390, 'lfc', 'NYONI', on('t1', 'Trey'), 'b')
land(el(stamp('ON', 90, '#F2C200'), 900, 610, -8), on('t1', 'Trey', 0.25), 'pop', 0.4)
tn1 = on('p1', 'goes')
move(nyo, 470, 330, tn1, 0.6)
zone(250, 270, 420, 170, tn1 + 0.5)
ts1 = on('p1', 'moves')
arrow((590, 392), (752, 505), ts1, 0.5, '#F2C200'); move(szo, 770, 520, ts1 + 0.05, 0.6)
N('SZOBOSZLAI: MIDFIELD TO RIGHT-BACK', 560, 1040, ts1 + 0.3)

# ================================================================== 7 STEP 2: "Minute 67: left-back Kerkez off, forward Chiesa on."
scene('p2', 'green', 'warm', ghost='67', cam='in', foot=('lfc',))
t0 = st('p2')
board('half', t0 + 0.02)
mk(460, 652, 'gk', None, t0 + 0.12)
crowd([(360, 545), (560, 545), (360, 370), (190, 210), (460, 190), (730, 210), (460, 90)], 'lfc', t0 + 0.14, 0.02)
mk(770, 520, 'lfc', 'SZOBOSZLAI', t0 + 0.2, 'b', snd=False); mk(470, 330, 'lfc', 'NYONI', t0 + 0.24, 'b', snd=False)
ker = mk(150, 520, 'lfc', 'KERKEZ', t0 + 0.28, 'b')
C("67'", 130, 'yel', 180, 318, t0 + 0.05, -4)
tk = on('p2', 'off')
leave(ker, tk, dx=-170); land(el(stamp('OFF', 90, '#ff3030'), 215, 770, -8), tk + 0.05, 'pop', 0.4)
N('LEFT-BACK', 235, 940, on('p2', 'left-back'))
tc = on('p2', 'Chiesa')
C('ON: CHIESA', 120, 'yel', 720, 318, tc, 3, big=True)
N('A FORWARD', 800, 452, tc + 0.25)
N("ALSO 67': MUÑOZ ON FOR ISAK", 620, 1040, tc + 0.5)

# ================================================================== 8 EQUALISER: "Two minutes later, Nyoni plays it into Florian Wirtz." / "Wirtz lays it back. Nyoni hits it first time." / "Bottom corner. 1-1."
scene('e1', 'green', 'warm', ghost='69', cam='in', foot=('lfc',))
t0 = st('e1')
board('box', t0 + 0.02)
mk(460, 118, 'gk', None, t0 + 0.2)
crowd([(215, 235), (330, 215), (600, 215), (705, 240), (520, 170), (330, 420), (640, 430)], 'cov', t0 + 0.2)
crowd([(160, 330), (760, 340), (600, 560)], 'lfc', t0 + 0.35)
nyo = mk(410, 600, 'lfc', 'NYONI', t0 + 0.3, 'b')
wir = mk(520, 372, 'lfc', 'WIRTZ', on('e1', 'Florian'), 'b')
C("69'", 130, 'yel', 180, 318, t0 + 0.05, -4)
tp1 = on('e1', 'plays')
arrow((422, 566), (505, 410), tp1, 0.45, '#F1ECE0'); ball([(422, 566), (505, 410)], tp1, 0.45, hide=on('e2', 'lays'))
tp2 = on('e2', 'lays')
move(nyo, 410, 318, tp2 - 0.15, 0.6)
arrow((488, 360), (436, 322), tp2, 0.3, '#F1ECE0'); ball([(488, 360), (436, 322)], tp2, 0.3, hide=on('e2', 'hits'))
tsh = on('e2', 'hits')
arrow((408, 284), (412, 100), tsh, 0.3, '#F2C200', wdt=12); ball([(408, 284), (412, 100)], tsh, 0.3)
N('FIRST TIME', 690, 640, on('e2', 'first'))
tg = on('e3', '1-1')
zone(396, 50, 56, 44, on('e3', 'Bottom'))
SB(470, 960, 0.62, 0, 1, tg - 0.3, flips=((0, 1, tg, True),)); hitstop(tg + 0.1, '#ff3b3b')
scraps(540, 960, tg + 0.12, [CREAM, YEL, LFCR], 20)
if 'nyoni' in PHOTOS:
    PHC('nyoni', 240, 862, 860, tg + 0.45, 4); C('TREY NYONI', 60, 'yel', 862, 1030, tg + 0.6, -2, maxw=250)

# ================================================================== 9 WINNER: "Then, stoppage time. A corner at the Kop end." / "Szoboszlai swings it in to the near post." / "Alexis Mac Allister heads it in. 90+1. 2-1."
scene('w1', 'dark', 'warm', ghost='90+1', cam='out', foot=('lfc',))
t0 = st('w1')
sfx('riser', on('w3', 'heads') - 2.6, 0.24)
board('box', t0 + 0.02)
mk(478, 122, 'gk', None, t0 + 0.2)
crowd([(430, 190), (520, 210), (585, 160), (370, 250), (500, 300), (640, 260), (330, 150)], 'cov', t0 + 0.2)
crowd([(560, 250), (610, 330), (450, 350), (700, 200)], 'lfc', t0 + 0.32)
C("90+1'", 120, 'yel', 800, 318, on('w1', 'stoppage'), 4)
N('CORNER · KOP END', 690, 640, on('w1', 'Kop'))
szo = mk(64, 150, 'lfc', 'SZOBOSZLAI', on('w1', 'corner'), 'b')
if 'szoboszlai' in PHOTOS: szp = PHC('szoboszlai', 220, 185, 830, on('w2', 'Szoboszlai'), -4); fade(szp, on('w3', 'heads') + 0.15, 0.15)
mac = mk(330, 330, 'lfc', 'MAC ALLISTER', on('w2', 'Szoboszlai', 0.1), 'b')
td = on('w2', 'swings')
cp = arrow((52, 112), (385, 168), td, 0.75, '#F1ECE0', c=(250, 330)); ball(cp, td, 0.75, hide=on('w3', 'heads') + 0.02)
move(mac, 392, 196, td + 0.25, 0.5)
zone(330, 96, 110, 120, on('w2', 'near'))
th = on('w3', 'heads') + 0.02
arrow((396, 160), (444, 98), th, 0.22, '#F2C200', wdt=12); ball([(396, 160), (444, 98)], th, 0.22)
N('HEADER', 250, 520, th + 0.1)
tg = on('w3', '2-1')
SB(470, 960, 0.62, 1, 1, th + 0.2, flips=((0, 2, tg, True),)); hitstop(tg + 0.1, '#ff3b3b')
scraps(540, 700, tg + 0.12, [CREAM, YEL, LFCR, '#fff'], 30)
if 'macallister' in PHOTOS:
    PHC('macallister', 240, 862, 860, tg + 0.4, 4); C('MAC ALLISTER', 60, 'yel', 862, 1030, tg + 0.55, -2, maxw=250)

# ================================================================== 10 NUMBERS: "The numbers. 30 shots to 14." / "10 on target: Carl Rushworth saved 8, and 2 went in."
scene('n1', 'dark', 'cool', ghost='30', cam='in', foot=('lfc', 'cov'))
t0 = st('n1')
C('SHOTS', 170, 'ink', 300, 390, t0 + 0.02, -2, big=True)
for r, (nm, v, col, key, y) in enumerate((('LIVERPOOL', 30, LFCR, '30', 540), ('COVENTRY', 14, COVB, '14', 680))):
    w = round(690 * v / 30); tt = on('n1', key)
    p = el(f'<div class="bar" style="width:{w}px"><div class="barf" style="background:{col}"></div><div class="barl" style="color:{"#fff" if r == 0 else "#0d1b3a"}">{nm}</div><div class="barn" id="bn{r}">0</div></div>', 120 + w / 2, y, 0)
    js.append(f'tl.set("#{p["id"]}",{{opacity:1}},{tt:.3f});')
    js.append(f'tl.fromTo("#{p["id"]} .barf",{{scaleX:0}},{{scaleX:1,duration:0.6,ease:"power3.out",immediateRender:false}},{tt:.3f});')
    js.append(f'tl.fromTo("#bn{r}",{{textContent:0}},{{textContent:{v},snap:{{textContent:1}},duration:0.6,ease:"power2.out",immediateRender:false}},{tt:.3f});')
    sfx('typing', tt, 0.35); sfx('pop', tt + 0.6, 0.5)
tt = on('n2', '10')
C('10 ON TARGET', 110, 'yel', 330, 815, tt, -2)
balls = []
for k in range(10):
    p = el('<div class="tb"></div>', 150 + k * 86, 930, 0); balls.append(p)
    js.append(f'tl.set("#{p["id"]}",{{opacity:1}},{tt + 0.1 + k * 0.03:.3f});')
    js.append(f'tl.fromTo("#{p["id"]}",{{scale:0.2,y:-30}},{{scale:1,y:0,duration:0.3,ease:"back.out(3)",immediateRender:false}},{tt + 0.1 + k * 0.03:.3f});')
ts = on('n2', 'saved')
for k in range(8):
    js.append(f'tl.to("#{balls[k]["id"]} .tb",{{backgroundColor:"{COVB}",scale:0.82,duration:0.18,ease:"back.out(3)"}},{ts + k * 0.04:.3f});')
sfx('typing', ts, 0.35)
C('8 SAVED · RUSHWORTH', 78, 'sky', 450, 1040, ts + 0.3, -1.5)
t2 = on('n2', '2 went')
for k in (8, 9):
    js.append(f'tl.to("#{balls[k]["id"]} .tb",{{backgroundColor:"{LFCR}",scale:1.25,boxShadow:"0 0 40px rgba(255,60,60,.95)",duration:0.25,ease:"back.out(3)"}},{t2:.3f});')
C('2 GOALS', 78, 'lfc', 868, 1040, t2 + 0.1, 2, big=True)
N('CORNERS 16-5 · THE WINNER CAME FROM ONE', 540, 318, t2 + 0.5)

# ================================================================== 11 NGUMOHA: "Rio Ngumoha completed 5 take-ons: beating a defender one against one." / "The most of any player, by Rousing the Kop's count."
scene('r1', 'green', 'warm', ghost='5', cam='in', foot=('lfc',))
t0 = st('r1')
C('RIO NGUMOHA', 190, 'lfc', 540, 390, t0 + 0.02, -2, big=True, maxw=920)
board('patch', t0 + 0.1, by=560, bh=520)
ng = mk(170, 420, 'lfc', 'NGUMOHA', t0 + 0.3, 'b')
mk(430, 270, 'cov', 'DEFENDER', t0 + 0.4, 'a', snd=False)
tt = on('r1', 'take-ons')
N('TAKE-ON = BEATING A DEFENDER 1 v 1', 540, 520, on('r1', 'beating'))
cp = arrow((200, 400), (720, 130), on('r1', 'beating'), 0.8, '#F2C200', c=(560, 430), wdt=12)
seg = 0.8 / (len(cp) - 1)
for k, (a, b) in enumerate(zip(cp, cp[1:])):
    js.append(f'tl.to("#{ng["id"]}",{{x:{b[0] - cp[0][0]:.1f},y:{b[1] - cp[0][1]:.1f},duration:{seg:.4f},ease:"none"}},{on("r1", "beating") + 0.05 + k * seg:.3f});')
cn = el(f'<div class="chip" style="font-size:110px;background-color:{YEL};color:{INK};text-shadow:0 0 40px rgba(255,255,255,.7)"><span id="tko">0</span> TAKE-ONS</div>', 320, 660, -2); land(cn, tt, 'typing', 0.4, big=True)
js.append(f'tl.fromTo("#tko",{{textContent:0}},{{textContent:5,snap:{{textContent:1}},duration:0.5,ease:"none",immediateRender:false}},{tt + 0.1:.3f});')
C('MOST OF ANY PLAYER', 84, 'ink', 700, 1022, on('r2', 'most'), -1.5, big=True, maxw=560)
N('PER ROUSING THE KOP · COMPLETED TAKE-ONS', 540, 318, on('r2', 'Rousing') - 0.2)

# ================================================================== 12 BARCOLA: "Bradley Barcola created 2 chances: passes that led to a shot."
scene('bb', 'deep', 'none', ghost='2', cam='out', foot=('lfc',))
t0 = st('bb')
C('BRADLEY BARCOLA', 160, 'ink', 540, 390, t0 + 0.02, -2, big=True, maxw=920)
HERO('barcola', 'lfc', 'BARCOLA', 290, 760, t0 + 0.15, 400, 0.78, -4)
C('2', 300, 'yel', 740, 650, on('bb', '2'), 3, big=True, glow=True)
C('CHANCES CREATED', 96, 'lfc', 720, 850, on('bb', 'chances'), -2, maxw=500)
N('= PASSES THAT LED TO A SHOT', 690, 950, on('bb', 'passes'))
N('PER ROUSING THE KOP · PLAYED 90 MIN', 540, 1050, on('bb', 'passes', 0.4))

# ================================================================== 13 ISAK: "Alexander Isak had 26 touches in 67 minutes: the fewest of any Liverpool starter, per Sofascore."
scene('i1', 'dark', 'cold', ghost='26', cam='in', foot=('lfc',))
t0 = st('i1')
C('ALEXANDER ISAK', 160, 'ink', 540, 385, t0 + 0.02, -2, big=True, maxw=920)
HERO('isak', 'lfc', 'ISAK', 270, 740, t0 + 0.15, 380, 0.7, -4)
tt = on('i1', '26')
for k in range(26):   # one dot per touch: 26 instances of one component, per-index delay
    p = el('<div class="td"></div>', 560 + (k % 7) * 62, 590 + (k // 7) * 62, 0)
    js.append(f'tl.set("#{p["id"]}",{{opacity:1}},{tt + k * 0.022:.3f});')
    js.append(f'tl.fromTo("#{p["id"]}",{{scale:0.1}},{{scale:1,duration:0.25,ease:"back.out(3)",immediateRender:false}},{tt + k * 0.022:.3f});')
sfx('typing', tt, 0.4)
C('26 TOUCHES', 130, 'yel', 740, 880, tt + 0.5, 2, big=True, glow=True, maxw=480)
N("67 MINUTES · 2 SHOTS, 1 ON TARGET", 540, 985, on('i1', '67'))
C('FEWEST OF ANY LIVERPOOL STARTER', 76, 'red', 540, 1058, on('i1', 'fewest'), -1)
N('PER SOFASCORE, VIA ROUSING THE KOP', 540, 300, on('i1', 'per') - 0.3)

# ================================================================== 14 MAN OF THE MATCH: "Man of the match, for This Is Anfield and GoalPost: Trey Nyoni."
scene('mm', 'red', 'warm', ghost='MOTM', cam='in', foot=())
t0 = st('mm')
C('MAN OF THE MATCH', 140, 'ink', 540, 385, t0 + 0.02, -2, big=True, maxw=920)
N('PER THIS IS ANFIELD + GOALPOST', 540, 492, on('mm', 'for'))
tny = on('mm', 'Trey')
HERO('nyoni', 'lfc', 'NYONI', 540, 765, tny - 0.3, 390, 0.86, -3)
CR('lfc', 180, 890, 640, tny - 0.2, 6)
C('TREY NYONI', 190, 'yel', 540, 1005, tny, 2, big=True, glow=True, maxw=900); sfx('sparkle', tny + 0.1, 0.3)
scraps(540, 1000, tny + 0.12, [CREAM, YEL, '#fff'], 18)

# ================================================================== 15 TABLE: "Liverpool had to come from behind again. But tonight they go from 5th to 3rd."
scene('tb', 'cream', 'none', ghost='3RD', cam='out', foot=('lfc',))
t0 = st('tb')
C('FROM BEHIND, AGAIN', 130, 'blk', 540, 385, on('tb', 'come'), -2, big=True, maxw=920)
N("THE CAUTION · JACQUET OFF INJURED 84'", 540, 490, on('tb', 'again'))
for k, lab in enumerate(('3RD', '4TH', '5TH')):
    p = el(f'<div class="rk">{lab}</div>', 230, 640 + k * 120, 0); js.append(f'tl.set("#{p["id"]}",{{opacity:1}},{t0 + 0.3 + k * 0.05:.3f});')
    p = el('<div class="rl"></div>', 620, 640 + k * 120, 0, w=520); js.append(f'tl.set("#{p["id"]}",{{opacity:1}},{t0 + 0.3 + k * 0.05:.3f});')
lv = C('LIVERPOOL', 110, 'lfc', 620, 880, t0 + 0.5, 0, maxw=420)
tcl = on('tb', '5th')
js.append(f'tl.to("#{lv["id"]}",{{y:-240,duration:0.7,ease:"back.inOut(1.6)"}},{tcl:.3f});'); sfx('whoosh', tcl, 0.35); sfx('impact-bass-1', tcl + 0.7, 0.5)
N('36 PTS', 920, 640, tcl + 0.8)
N('COVENTRY STAY 17TH · 16 PTS', 540, 990, tcl + 0.9)
N('TABLE: SAT 2 JAN, EVENING', 540, 1052, tcl + 1.0)

# ================================================================== 16 PROMPT + SHARE: "LUCK or QUALITY? Comment one word." / "Send this to a Liverpool fan."
scene('cm', 'tils', 'none', cam='in', foot=('lfc', 'cov'))
t = st('cm')
a1 = C('LUCK', 280, 'lfc', 340, 470, t + 0.02, -4, big=True)
a2 = C('OR', 110, 'ink', 560, 660, on('cm', 'or'), 3)
a3 = C('QUALITY?', 250, 'yel', 600, 840, on('cm', 'QUALITY?'), 2, big=True, glow=True, maxw=860)
a4 = C('COMMENT ONE WORD', 100, 'blk', 540, 1030, on('cm', 'Comment'), -1.5)
t = st('cta')
for a in (a1, a2, a3, a4): fade(a, t - 0.1, 0.1)
CR('lfc', 215, 310, 560, t + 0.02, -5); CR('cov', 215, 770, 560, t + 0.08, 5)
C('SEND THIS TO A', 140, 'ink', 540, 760, t + 0.1, -1.5)
C('LIVERPOOL FAN', 200, 'lfc', 540, 960, on('cta', 'Liverpool'), 2, big=True, glow=True, maxw=900)
CRED = ['SOURCES: LIVERPOOLFC.COM · THIS IS ANFIELD · MIRROR',
        PHOTO_CRED or 'NO PHOTOS · SYNTHETIC VOICE',
        'NOT AFFILIATED · CRESTS FOR IDENTIFICATION ONLY']
for k, txt in enumerate(CRED):
    p = el(f'<div class="cred">{txt}</div>', 540, 318 + 38 * k, 0); js.append(f'tl.set("#{p["id"]}",{{opacity:1}},{t + 0.2:.3f});')
CAP_END = END - 0.05


# ------------------------------------------------------------------ captions: two or three words at a time, timed to the voice
cap_html, cap_js = [], []
flat = []
LIM = 15
for d in S:
    tok = d['tok']; clause = []
    def emit(cl):
        tot = sum(len(tok[k]) + 1 for k in cl); nch = max(1, -(-tot // LIM)); acc = 0; ch = []; done = 0
        for k in cl:
            ch.append(k); acc += len(tok[k]) + 1
            if acc >= tot * (done + 1) / nch - 2 and done < nch - 1 and k != cl[-1]:
                flat.append((d, ch[0], ch)); ch = []; done += 1
        if ch: flat.append((d, ch[0], ch))
    for k, w in enumerate(tok):
        clause.append(k)
        if re.search(r'[.,?!:”]$', w) or k == len(tok) - 1:
            if flat and flat[-1][0] is d and not re.search(r'[.?!]”?$', tok[clause[0] - 1]) and sum(len(tok[j]) + 1 for j in flat[-1][2] + clause) <= LIM + 2:
                flat[-1][2].extend(clause)
            else: emit(clause)
            clause = []
def _t(n):
    if n >= len(flat): return CAP_END
    d, k0, _ = flat[n]; return 0.0 if n == 0 else d['start'] + d['dur'] * 0.97 * d['cum'][k0] / d['cum'][-1]
def _len(ch, d): return sum(len(d['tok'][k]) + 1 for k in ch)
chg = True
while chg:   # no caption under 0.8 s: merge a short chunk into its neighbour in the same line
    chg = False
    for n in range(len(flat)):
        if _t(n + 1) - _t(n) >= 0.8: continue
        d, k0, ch = flat[n]
        nx = n + 1 < len(flat) and flat[n + 1][0] is d and _len(ch + flat[n + 1][2], d) <= 25
        pv = n > 0 and flat[n - 1][0] is d and _len(flat[n - 1][2] + ch, d) <= 25
        if nx: flat[n] = (d, k0, ch + flat[n + 1][2]); del flat[n + 1]; chg = True; break
        if pv: flat[n - 1] = (d, flat[n - 1][1], flat[n - 1][2] + ch); del flat[n]; chg = True; break
cap_t = []
for n, (d, k0, ch) in enumerate(flat):
    t0 = d['start'] + d['dur'] * 0.97 * d['cum'][k0] / d['cum'][-1] - (0.04 if k0 else 0)
    if n == 0: t0 = 0.0
    if n + 1 < len(flat):
        d2, k2, _ = flat[n + 1]
        t1 = d2['start'] + d2['dur'] * 0.97 * d2['cum'][k2] / d2['cum'][-1] - (0.04 if k2 else 0)
        if d2 is not d: t1 = min(t1, d['start'] + d['dur'] + 0.25)
    else: t1 = CAP_END
    words = ' '.join(f'<b class="hot">{d["tok"][k]}</b>' if re.search(r'[0-9£€]', d['tok'][k]) else d['tok'][k] for k in ch)
    cap_html.append(f'<div class="cap" id="c{n}" data-layout-allow-overlap data-layout-allow-occlusion><span{' style="font-size:84px"' if _len(ch, d) > 19 else ''}>{words}</span></div>')
    cap_js.append(f'tl.set("#c{n}",{{opacity:1}},{t0:.3f});tl.set("#c{n}",{{opacity:0}},{t1:.3f});')
    if n: cap_js.append(f'tl.fromTo("#c{n} span",{{scale:1.12,y:8}},{{scale:1,y:0,duration:0.14,ease:"back.out(2)",immediateRender:false}},{t0:.3f});')
    cap_t.append((round(t0, 2), ' '.join(d['tok'][k] for k in ch)))

# ------------------------------------------------------------------ write
sc_html = []
NEWS = [('news1', 760, 1500, 3), ('news2', 260, 1650, -4), ('news1', 300, 120, 176), ('news2', 860, 200, 5)]
for n, c in enumerate(scenes):
    d = c['t1'] - c['t0']; i = c['id']
    nw = NEWS[n % 4]; nw2 = NEWS[(n + 2) % 4]
    FT = {1: [(760, 1610, 440, 8)], 2: [(300, 1600, 400, -6), (790, 1600, 400, 6)]}.get(len(c['foot']), [])
    foot = ''.join(f'<img class="ft" src="assets/img/cr_{club}.png" style="left:{x - h * 0.394:.0f}px;top:{y - h / 2:.0f}px;height:{h}px;transform:rotate({r}deg)">' for club, (x, y, h, r) in zip(c['foot'], FT))
    ghost = f'<div class="ghost" data-layout-ignore data-layout-allow-overlap>{c["ghost"]}</div>' if c['ghost'] else ''
    sc_html.append(f'''<div class="scene clip" id="{i}" data-start="{c['t0']:.3f}" data-duration="{d:.3f}" data-track-index="{n % 2}">
<div class="shk"><div class="pun"><div class="cam">
<div class="bg" style="background-image:url(assets/img/bg_{c['bg']}.jpg)"></div>
<div class="shaft"></div>
<div class="mid">{ghost}{foot}<img class="nw" id="{i}n1" src="assets/img/{nw[0]}.png" style="left:{nw[1] - 400}px;top:{nw[2] - 250}px"><img class="nw" id="{i}n2" src="assets/img/{nw2[0]}.png" style="left:{nw2[1] - 400}px;top:{nw2[2] - 250}px">
{chr(10).join(c['mid'])}</div>
<div class="fg">
{chr(10).join(c['fg'])}
</div></div></div></div>
<div class="grade" data-layout-ignore style="background:url(assets/img/vig.png) 0 0/100% 100%,linear-gradient({TINT[c['tint']]},{TINT[c['tint']]})"></div>
</div>''')
    a = 22 if n % 2 else -22
    if c['cam'] == 'hook':   # snap push-in that is already under way at frame 0, then a slow creep
        js.append(f'tl.fromTo("#{i} .cam",{{scale:0.93}},{{scale:1.0,duration:0.9,ease:"power3.out"}},0);')
        js.append(f'tl.to("#{i} .cam",{{scale:1.05,duration:{d - 0.9:.3f},ease:"sine.inOut"}},0.9);')
    else:
        z0, z1 = (1.0, 1.06) if c['cam'] == 'in' else (1.07, 1.01)
        js.append(f'tl.fromTo("#{i} .cam",{{scale:{z0}}},{{scale:{z1},duration:{d:.3f},ease:"sine.inOut",immediateRender:false}},{c["t0"]:.3f});')
    for lay, k in (('bg', 0.3), ('mid', 1.0), ('fg', 1.6)):
        js.append(f'tl.fromTo("#{i} .{lay}",{{x:{a * k:.1f}}},{{x:{-a * k:.1f},duration:{d:.3f},ease:"sine.inOut",immediateRender:false}},{c["t0"]:.3f});')
    js.append(f'tl.fromTo("#{i} .shaft",{{rotation:-4}},{{rotation:4,duration:{d:.3f},ease:"sine.inOut",immediateRender:false}},{c["t0"]:.3f});')
    # procedural wind: the newspaper scraps sway, one direction per scene, a function of timeline time only
    for q, (nn, r0) in enumerate(((f'{i}n1', nw[3]), (f'{i}n2', nw2[3]))):
        per = 1.5 + 0.3 * q; rep = max(0, int(d / per))
        js.append(f'tl.fromTo("#{nn}",{{rotation:{r0 - 1.4}}},{{rotation:{r0 + 1.4},duration:{per},yoyo:true,repeat:{rep},ease:"sine.inOut",immediateRender:false}},{c["t0"]:.3f});')
        js.append(f'gsap.set("#{nn}",{{rotation:{r0}}});')
    if c['t0'] > 0:   # whip-in on every cut
        js.append(f'tl.fromTo("#{i} .shk",{{y:{90 if n % 2 else -90}}},{{y:0,duration:0.3,ease:"power3.out",immediateRender:false,overwrite:"auto"}},{c["t0"]:.3f});')

comp = f'''<template>
  <style>
    @font-face{{font-family:'Courier Prime';font-weight:700;src:url(assets/fonts/courier-700-normal.ttf) format('truetype')}}
    @font-face{{font-family:'League Gothic';font-weight:400;src:url(assets/fonts/league-400-normal.ttf) format('truetype')}}
    #root{{position:absolute;inset:0;overflow:hidden;background:#101218;font-family:'League Gothic',sans-serif}}
    #root *{{box-sizing:border-box;margin:0}}
    #root .scene{{position:absolute;inset:0;overflow:hidden}}
    #root .shk,#root .pun,#root .cam{{position:absolute;inset:0;transform-origin:50% 42%}}
    #root .bg{{position:absolute;left:-100px;top:-100px;width:1280px;height:2120px;background-size:cover}}
    #root .shaft{{position:absolute;left:-260px;top:-500px;width:700px;height:2900px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.09) 45%,rgba(255,255,255,.02) 70%,rgba(255,255,255,0));transform-origin:50% 0}}
    #root .mid,#root .fg{{position:absolute;inset:0}}
    #root .ghost{{position:absolute;left:-200px;right:-200px;top:1270px;text-align:center;font-size:620px;line-height:1;color:rgba(255,255,255,.09);letter-spacing:6px;white-space:nowrap}}
    #root .ft{{position:absolute;filter:drop-shadow(7px 10px 0 rgba(0,0,0,.38))}}
    #root .nw{{position:absolute;width:800px;opacity:.16}}
    #root .e{{position:absolute;filter:drop-shadow(7px 10px 0 rgba(0,0,0,.38));white-space:nowrap}}
    #root .chip{{padding:.1em .3em .04em;line-height:1.05;letter-spacing:.02em;background-image:url(assets/img/grain.png)}}
    #root .note{{font-family:'Courier Prime',monospace;font-weight:700;font-size:30px;line-height:1.2;padding:8px 16px 5px;background:#F1ECE0 url(assets/img/grain.png);color:#1f1c1a}}
    #root .cred{{font-family:'Courier Prime',monospace;font-weight:700;font-size:28px;line-height:1;color:#F1ECE0;text-align:center;background:rgba(16,18,24,.82);padding:7px 12px 3px}}
    #root .cr{{display:block}}
    #root .sh{{display:block}}
    #root .ph{{position:relative;background:#F1ECE0;padding:10px;box-shadow:-5px -4px 0 rgba(255,255,255,.55)}}
    #root .ph img{{display:block;object-fit:cover}}
    #root .tape{{position:absolute;top:-22px;width:140px;height:44px;background:rgba(242,194,0,.82)}}
    #root .pb{{position:relative;background:url(assets/img/pitch.jpg) 0 0/cover;border:10px solid #F1ECE0;overflow:hidden}}
    #root .pb svg{{position:absolute;left:-10px;top:-10px}}
    #root .ill{{position:absolute;right:8px;bottom:8px;font-family:'Courier Prime',monospace;font-weight:700;font-size:24px;line-height:1;padding:6px 10px 3px;background:rgba(16,18,24,.82);color:#F1ECE0;letter-spacing:.06em}}
    #root .mke{{filter:drop-shadow(5px 8px 0 rgba(0,0,0,.45))}}
    #root .mkw{{position:relative}}
    #root .mk{{border-radius:50%}}
    #root .ml{{position:absolute;left:50%;transform:translateX(-50%);font-size:40px;line-height:1;padding:5px 12px 1px;background:#141210;color:#fff;letter-spacing:.04em}}
    #root .mla{{bottom:78px}}
    #root .mlb{{top:78px}}
    #root .arw{{position:absolute;overflow:visible;filter:drop-shadow(3px 5px 0 rgba(0,0,0,.4))}}
    #root .ball{{width:30px;height:30px;border-radius:50%;background:#fff;border:5px solid #141210;box-shadow:0 0 18px rgba(255,255,255,.9)}}
    #root .zone{{border-radius:8px}}
    #root .sb{{position:relative}}
    #root .sbi{{position:absolute;left:0;top:0;width:760px;height:346px;background:#141210 url(assets/img/grain.png);border:10px solid #F1ECE0}}
    #root .sr{{position:absolute;left:14px;right:14px;height:150px}}
    #root .sn{{position:absolute;left:0;top:10px;height:130px;padding-left:18px;font-size:118px;line-height:138px;color:#F1ECE0;letter-spacing:.03em}}
    #root .ss{{position:absolute;right:0;top:0;width:150px;height:150px}}
    #root .sd{{position:absolute;inset:0;background:#F1ECE0 url(assets/img/grain.png);color:#1f1c1a;font-size:150px;line-height:158px;text-align:center}}
    #root .sdn{{background-color:#F2C200;text-shadow:0 0 40px rgba(255,255,255,.8)}}
    #root .bar{{position:relative;height:110px}}
    #root .barf{{position:absolute;inset:0;transform-origin:0 50%}}
    #root .barl{{position:absolute;left:18px;top:0;font-size:72px;line-height:118px;letter-spacing:.03em}}
    #root .barn{{position:absolute;left:100%;top:0;width:150px;text-align:center;font-size:120px;line-height:118px;color:#F2C200}}
    #root .tb{{width:62px;height:62px;border-radius:50%;background:#F1ECE0;border:6px solid #141210}}
    #root .td{{width:44px;height:44px;border-radius:50%;background:#F1ECE0;border:5px solid #141210}}
    #root .rk{{font-size:96px;line-height:1;color:#1f1c1a;letter-spacing:.03em}}
    #root .rl{{height:8px;background:rgba(31,28,26,.35)}}
    #root .stamp{{padding:.02em .22em 0;line-height:1.05;border:.09em solid;border-radius:.1em;letter-spacing:.04em;background:rgba(16,18,24,.86);text-shadow:0 0 .2em currentColor}}
    #root .fb{{position:relative}}
    #root .fbi{{position:absolute;left:0;top:0;width:760px;height:400px;background:#141210 url(assets/img/grain.png);border:10px solid #F1ECE0}}
    #root .fbl{{position:absolute;left:0;right:0;top:16px;text-align:center;font-size:64px;color:#F1ECE0;letter-spacing:.05em;line-height:1}}
    #root .fslot{{position:absolute;left:40px;top:100px;width:660px;height:262px}}
    #root .fg0{{position:absolute;inset:0;background:#F1ECE0 url(assets/img/grain.png);color:#1f1c1a;font-size:262px;line-height:270px;text-align:center;opacity:0;letter-spacing:.02em}}
    #root .tline{{height:10px;background:#F1ECE0}}
    #root .tick{{font-family:'Courier Prime',monospace;font-weight:700;font-size:44px;color:#F1ECE0}}
    #root .mark{{width:60px;height:60px;border-radius:50%;background:#F2C200;border:8px solid #141210;box-shadow:0 0 40px rgba(242,194,0,.8)}}
    #root .strike{{height:26px;background:#D42A2A;transform-origin:0 50%}}
    #root .cf{{position:absolute;opacity:0}}
    #root .grade{{position:absolute;inset:0;pointer-events:none}}
    #flash{{position:absolute;inset:0;background:#fff;opacity:0;z-index:46;pointer-events:none}}
    #root .cap{{position:absolute;left:0;width:1080px;top:1118px;text-align:center;opacity:0;z-index:50}}
    #root .cap span{{display:inline-block;background:#141210;color:#fff;font-size:100px;line-height:1;padding:16px 32px 6px;letter-spacing:.025em;box-shadow:8px 10px 0 rgba(0,0,0,.4)}}
    #root .cap .hot{{color:#F2C200;font-weight:400}}
  </style>
  <div id="root" data-composition-id="film" data-width="1080" data-height="1920">
{chr(10).join(sc_html)}
    <div id="flash"></div>
{chr(10).join(cap_html)}
  </div>
  <script>
    window.__timelines = window.__timelines || {{}};
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join("    " + j for j in js)}
{chr(10).join("    " + j for j in cap_js)}
    tl.to({{}}, {{ duration: 0.01 }}, {END - 0.01});
    window.__timelines["film"] = tl;
  </script>
</template>
'''
os.makedirs('compositions', exist_ok=True)
open('compositions/film.html', 'w').write(comp)
index = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #0A0A0A; }}
      #root {{ position: relative; width: 1080px; height: 1920px; background: #0A0A0A; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="film" class="clip" data-composition-id="film" data-composition-src="compositions/film.html" data-start="0" data-duration="{END}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:1"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
'''
open('index.html', 'w').write(index)
json.dump(dict(END=END, ev=ev, photos=PHOTOS, scenes=[(c['id'], c['k0'], round(c['t0'], 3), round(c['t1'], 3), c['bg']) for c in scenes], caps=cap_t,
               lines=[(d['key'], d['start'], round(d['start'] + d['dur'], 3), d['show']) for d in S]), open('events.json', 'w'), ensure_ascii=False)
print('END', END, 'photos', PHOTOS, 'scenes', len(scenes), 'elements', uid[0], 'tweens', len(js), 'sfx', len(ev), 'captions', len(flat))
for (t, c), (t2, _) in zip(cap_t, cap_t[1:] + [(CAP_END, '')]):
    if t2 - t < 0.8: print(f'  SHORT {t:5.2f} {t2 - t:.2f}  {c}')
print('hook: led', round(on('h1', 'led'), 2), 'flip 2-1', round(on('h2', 'won'), 2), 'turn', round(st('tn'), 2), f'({st("tn") / END:.0%})', 'winner', round(on('w3', '2-1'), 2), f'({on("w3", "2-1") / END:.0%})')
