"""LF-21 "Who owned Carlos Tevez?" (16:9, 1920x1080, 30 fps). Same paper-collage kit as LF-20: every scene is a .clip with three
parallax layers (colour field 0.3x, paper 1x, stickers 1.6x), a grade layer, and labels that land with stretch/squash and a sound.
Cue times come from vo/script.json (gen_vo.py). Facts: FACTS.md only. Type, numbers, paper shapes, drawn shirts, three club crests
(identification only) and the licence-checked photos listed in FACTS.md (cropped and resized only). No footage.
Writes index.html, compositions/film.html, assets/audio/vo.wav and events.json (sound events for mix.py)."""
import json, os, re, random, difflib
import numpy as np, soundfile as sf
from PIL import Image

S = json.load(open('vo/script.json'))
K = {d['key']: i for i, d in enumerate(S)}
HOLD = 8.0      # the credits card
END = round(S[-1]['start'] + S[-1]['dur'] + HOLD, 2)
sr = 24000; vo = np.zeros(int(END * sr))
for i, x in enumerate(S):
    a, _ = sf.read(f'vo/p{i:03d}.wav'); k = int(x['start'] * sr); vo[k:k + len(a)] = a
os.makedirs('assets/audio', exist_ok=True); sf.write('assets/audio/vo.wav', vo, sr)
random.seed(21)
W, H = 1920, 1080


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
INK, CREAM, YEL, RED, NAVY, SKY, GRN, BLK, CLARET = '#1f1c1a', '#F1ECE0', '#F2C200', '#D42A2A', '#132257', '#6CC3EA', '#0a7a3e', '#141210', '#7A263A'
STY = {'ink': (CREAM, INK), 'yel': (YEL, INK), 'red': (RED, CREAM), 'blk': (BLK, CREAM), 'navy': (NAVY, CREAM), 'sky': (SKY, '#0d1b3a'), 'grn': (GRN, CREAM), 'claret': (CLARET, CREAM)}
TINT = {'none': 'rgba(0,0,0,0)', 'cool': 'rgba(30,70,160,.13)', 'warm': 'rgba(255,170,40,.10)', 'red': 'rgba(200,20,20,.13)', 'cold': 'rgba(0,170,200,.10)',
        'money': 'rgba(40,120,70,.10)', 'bright': 'rgba(255,255,255,.05)'}


def nid(p='e'):
    uid[0] += 1; return f'{p}{uid[0]}'


def sfx(name, t, vol): ev.append((name, round(max(0, t), 3), vol))


def scene(k0, k1, bg, tint='none', ghost='', cam='in', lead=0.14, at=None):
    """a scene covering spoken lines k0..k1; cut `lead` seconds before the first word"""
    t0 = at if at is not None else (0.0 if K[k0] == 0 else st(k0) - lead)
    if scenes: scenes[-1]['t1'] = t0
    c = dict(id=f's{len(scenes)}', t0=t0, t1=END, bg=bg, tint=tint, ghost=ghost, fg=[], mid=[], cam=cam, k0=k0, k1=k1, what=[])
    scenes.append(c); cur.clear(); cur.update(c=c)
    if t0 > 0: sfx('whoosh', t0 - 0.06, 0.28)
    return c


def el(inner, cx, cy, rot=0, layer='fg', w=None, cls=''):
    i = nid(); c = cur['c']
    c[layer].append(f'<div class="e {cls}" id="{i}" data-layout-allow-overlap data-layout-allow-overflow style="left:{cx:.0f}px;top:{cy:.0f}px;{f"width:{w}px;" if w else ""}opacity:0">{inner}</div>')
    js.append(f'gsap.set("#{i}",{{xPercent:-50,yPercent:-50,rotation:{rot}}});')
    return dict(id=i, rot=rot, cx=cx, cy=cy)


def land(p, t, snd='pop', vol=0.42, big=False, dr=None):
    """stretch on the way in, squash on impact, settle; rotation overshoots and rocks (secondary motion)"""
    i, rot = p['id'], p['rot']; dr = dr if dr is not None else random.choice([-9, 8, -6, 7])
    if t < 0.05:   # frame 0: already on screen and moving
        js.append(f'tl.set("#{i}",{{opacity:1}},0);')
        js.append(f'tl.fromTo("#{i}",{{scale:1.1,rotation:{rot + dr * 0.4}}},{{scale:1,rotation:{rot},duration:0.5,ease:"back.out(2.4)"}},0);')
    else:
        js.append(f'tl.set("#{i}",{{opacity:1}},{t:.3f});')
        a = 1.9 if big else 1.45
        js.append(f'tl.fromTo("#{i}",{{scaleX:{a * 0.86:.2f},scaleY:{a * 1.14:.2f},y:-46}},{{scaleX:1.08,scaleY:0.9,y:0,duration:0.11,ease:"power2.in",immediateRender:false}},{t:.3f});')
        js.append(f'tl.to("#{i}",{{scaleX:1,scaleY:1,duration:0.42,ease:"elastic.out(1.1,0.45)"}},{t + 0.11:.3f});')
        js.append(f'tl.fromTo("#{i}",{{rotation:{rot + dr}}},{{rotation:{rot},duration:0.7,ease:"elastic.out(1,0.38)",immediateRender:false}},{t:.3f});')
    if snd: sfx(snd, t + (0 if t < 0.05 else 0.09), vol)
    if big: sfx('impact-bass-1', t + 0.09, 0.5); shake(t + 0.11)
    return p


def shake(t, amp=12):
    js.append(f'tl.fromTo("#{cur["c"]["id"]} .shk",{{x:0}},{{x:{amp},duration:0.04,yoyo:true,repeat:5,ease:"none",immediateRender:false,overwrite:"auto"}},{t:.3f});')


def hitstop(t, col='#fff'):
    """flash, shake and a deep hit on the same frame; the landing element holds for 3 frames before it settles"""
    js.append(f'tl.set("#flash",{{backgroundColor:"{col}"}},{t:.3f});')
    js.append(f'tl.fromTo("#flash",{{opacity:0.85}},{{opacity:0,duration:0.32,ease:"power2.out",immediateRender:false}},{t:.3f});')
    shake(t + 0.1, 20); sfx('impact-bass-2', t, 0.75); sfx('sparkle', t + 0.12, 0.22)
    c = cur['c']['id']
    js.append(f'tl.fromTo("#{c} .cam",{{scale:1.09}},{{scale:1.0,duration:0.5,ease:"power3.out",immediateRender:false}},{t + 0.1:.3f});')


def confetti(cx, cy, t, cols, n=22):
    for k in range(n):
        i = nid('f'); ang = random.uniform(-3.0, -0.14); dist = random.uniform(220, 620); col = cols[k % len(cols)]
        cur['c']['fg'].append(f'<div class="cf" id="{i}" style="left:{cx}px;top:{cy}px;background:{col};width:{random.choice([14, 18, 24])}px;height:{random.choice([10, 14, 26])}px"></div>')
        x, y = dist * np.cos(ang), dist * np.sin(ang)
        js.append(f'tl.set("#{i}",{{opacity:1}},{t:.3f});')
        js.append(f'tl.fromTo("#{i}",{{x:0,y:0,rotation:0}},{{x:{x:.0f},y:{y:.0f},rotation:{random.randint(-400, 400)},duration:0.7,ease:"power3.out",immediateRender:false}},{t:.3f});')
        js.append(f'tl.to("#{i}",{{y:{y + random.uniform(260, 520):.0f},x:{x + random.uniform(-60, 60):.0f},rotation:{random.randint(-600, 600)},opacity:0,duration:{random.uniform(0.9, 1.4):.2f},ease:"power1.in"}},{t + 0.7:.3f});')


def poly():
    j = lambda: random.uniform(0, 2.2)
    return f'polygon({j():.1f}% {j() * 2:.1f}%,{100 - j():.1f}% {j() * 2:.1f}%,{100 - j():.1f}% {100 - j() * 2:.1f}%,{j():.1f}% {100 - j() * 2:.1f}%)'


def chip(text, size, sty='ink', glow=False):
    bg, fg = STY[sty]
    g = f'text-shadow:0 0 {size // 4}px {fg}88;' if glow else ''
    return f'<div class="chip" style="font-size:{size}px;background-color:{bg};color:{fg};{g}">{text}</div>'


def note(text): return f'<div class="note">{text}</div>'
def crest(club, h): return f'<img class="cr" src="assets/img/cr_{club}.png" style="height:{h}px">'
def stamp(text, size, col): return f'<div class="stamp" style="font-size:{size}px;color:{col};border-color:{col}">{text}</div>'
def card(col): return f'<div class="card" style="background:{col}"></div>'


SHIRT = '170,8 210,44 310,44 350,8 512,78 466,214 398,180 398,522 122,522 122,180 54,214 8,78'


KIT = {'whu': (CLARET, CREAM, SKY, SKY, None), 'shu': ('#f7f5ee', INK, INK, '#D42A2A', '#D42A2A'), 'wigan': ('#1d4fa3', CREAM, CREAM, '#1d4fa3', None),
       'mu': ('#C8201F', CREAM, CREAM, '#C8201F', None), 'plain': ('#d9d2c0', INK, INK, '#d9d2c0', None)}


def shirt(club, name, sc=0.8):
    """a drawn shirt: body colour, sleeves, optional stripes, the name on the back. Not a real kit design, only the club colours."""
    fill, ink, trim, sleeve, stripe = KIT[club]
    fs = min(104, 262 / (0.40 * len(name)))
    w, h = round(520 * sc), round(530 * sc); u = nid('k')
    st_ = ''
    if stripe:
        st_ = f'<clipPath id="cp{u}"><polygon points="{SHIRT}"/></clipPath><g clip-path="url(#cp{u})">' + ''.join(f'<rect x="{x}" y="0" width="46" height="530" fill="{stripe}"/>' for x in (30, 122, 214, 306, 398, 490)) + '</g>'
    plate = f'<rect x="{260 - 0.21 * fs * len(name) - 14:.0f}" y="{300 - fs * 0.5:.0f}" width="{0.42 * fs * len(name) + 28:.0f}" height="{fs * 0.98:.0f}" fill="#f7f5ee"/>' if stripe else ''
    return (f'<svg class="sh" width="{w}" height="{h}" viewBox="-14 -14 548 558"><defs><pattern id="wv{u}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(38)">'
            f'<rect width="7" height="2" fill="#000" opacity=".06"/></pattern></defs>'
            f'<polygon points="{SHIRT}" fill="{CREAM}" stroke="{CREAM}" stroke-width="26" stroke-linejoin="round"/>'
            f'<polygon points="{SHIRT}" fill="{fill}"/>{st_}'
            f'<polygon points="170,8 8,78 54,214 122,180" fill="{sleeve}"/><polygon points="350,8 512,78 466,214 398,180" fill="{sleeve}"/>'
            f'<polygon points="{SHIRT}" fill="url(#wv{u})"/>'
            f'<polygon points="350,8 512,78 466,214 398,180" fill="#000" opacity=".07"/>'
            f'<rect x="122" y="498" width="276" height="24" fill="{trim}"/><polygon points="205,40 315,40 300,62 220,62" fill="{trim}"/>{plate}'
            f'<text x="260" y="{300 + fs * 0.32:.0f}" text-anchor="middle" font-family="League Gothic" font-size="{fs:.0f}" fill="{ink}" letter-spacing="2">{name}</text></svg>')


def board(cx, cy, sc, left, right, dl, dr, t, snd='impact-bass-1'):
    """scoreboard: names on a black board, two digit cards that flip"""
    i = nid('b')
    inner = (f'<div class="sb" style="width:{1040 * sc:.0f}px;height:{380 * sc:.0f}px"><div class="sbi" style="transform:scale({sc});transform-origin:0 0">'
             f'<div class="nm" style="left:40px">{left}</div><div class="nm" style="right:40px;text-align:right">{right}</div><div class="dash"></div>'
             f'<div class="slot" id="{i}L"><div class="dg" style="opacity:1">{dl}</div></div><div class="slot" id="{i}R" style="left:590px"><div class="dg" style="opacity:1">{dr}</div></div>'
             f'</div></div>')
    p = el(inner, cx, cy, random.choice([-1.5, 1.2])); land(p, t, snd, 0.45)
    p.update(b=i, n={'L': 0, 'R': 0}, c=cur['c']); return p


def flip(B, side, digit, t, sty='yel', big=False):
    B['n'][side] += 1; i = nid('d'); bg, fg = STY[sty]
    slot = f'{B["b"]}{side}'
    # the new card is appended to the slot markup of its scene
    c = B['c']; k = next(n for n, x in enumerate(c['fg']) if f'id="{slot}"' in x)
    c['fg'][k] = c['fg'][k].replace(f'id="{slot}"' + ('' if side == 'L' else ' style="left:590px"') + '>',
                                    f'id="{slot}"' + ('' if side == 'L' else ' style="left:590px"') + f'><div class="dg" data-layout-allow-overlap id="{i}" style="background-color:{bg};color:{fg};z-index:{B["n"][side] + 1}">{digit}</div>', 1)
    js.append(f'tl.to("#{slot} .dg",{{scaleY:0.02,duration:0.08,ease:"power2.in",overwrite:"auto"}},{t:.3f});')
    js.append(f'tl.set("#{i}",{{opacity:1}},{t + 0.08:.3f});')
    js.append(f'tl.fromTo("#{i}",{{scaleY:0.02,scaleX:1.3}},{{scaleY:1,scaleX:1,duration:0.34,ease:"elastic.out(1.1,0.5)",immediateRender:false}},{t + 0.08:.3f});')
    sfx('impact-bass-1' if not big else 'impact-bass-2', t + 0.08, 0.5 if not big else 0.7); sfx('key-press', t, 0.5); shake(t + 0.12)


def C(text, size, sty, cx, cy, t, rot=None, big=False, glow=False, snd='pop'):
    return land(el(chip(text, size, sty, glow), cx, cy, rot if rot is not None else random.choice([-2.5, -1.5, 1.5, 2.5])), t, snd, 0.42, big)


def N(text, cx, cy, t): return land(el(note(text), cx, cy, random.choice([-0.8, 0.8])), t, 'click-soft', 0.5, dr=2)
def CR(club, h, cx, cy, t, rot=0, big=False): return land(el(crest(club, h), cx, cy, rot), t, 'pop', 0.4, big)
def SH(club, name, cx, cy, t, sc=0.8, rot=-4, big=False): return land(el(shirt(club, name, sc), cx, cy, rot), t, 'pop', 0.45, big)


def monitor(cx, cy, t):
    p = el('<div class="mon"><div class="monl">VIDEO REVIEW</div></div>', cx, cy, 0); land(p, t, 'key-press', 0.6); return p


def fade(p, t, d=0.2): js.append(f'tl.to("#{p["id"]}",{{opacity:0,duration:{d}}},{t:.3f});')
def tilt(p, t, r=-24, y=46): js.append(f'tl.to("#{p["id"]}",{{rotation:{r},y:{y},duration:0.5,ease:"bounce.out"}},{t:.3f});')


TL = ['AUG 2006', 'APR 2007', 'MAY 2007', 'SEPT 2008', 'MAR 2009']
TX = lambda k: 360 + 300 * k


def chapter(key, num, title, bg, tint, frm, to, sty='red', size=150):
    c = scene(key, key, bg, tint, ghost=str(num), cam='out', lead=0.3)
    t = c['t0']; sfx('whoosh-cinematic', t - 0.1, 0.4)
    js.append(f'tl.fromTo("#wipe",{{xPercent:-130}},{{xPercent:130,duration:0.7,ease:"power2.inOut",immediateRender:false}},{t - 0.32:.3f});')
    C(f'CHAPTER {num}', 150, 'yel', 520, 230, t + 0.12, -3, big=True)
    C(title, size, sty, 960, 480, on(key, S[K[key]]['show'].split('. ')[1][:10]), -2, big=True)
    ln = el('<div class="tline"></div>', 960, 730, 0, w=1320); js.append(f'tl.set("#{ln["id"]}",{{opacity:1}},{t + 0.1:.3f});')
    for n, lab in enumerate(TL):
        p = el(f'<div class="tick{" tk-on" if n == to else ""}">{lab}</div>', TX(n), 772, 0)
        js.append(f'tl.set("#{p["id"]}",{{opacity:1}},{t + 0.1:.3f});')
    m = el('<div class="mark"></div>', TX(frm), 730, 0); js.append(f'tl.set("#{m["id"]}",{{opacity:1}},{t + 0.1:.3f});')
    if to != frm:
        js.append(f'tl.to("#{m["id"]}",{{x:{TX(to) - TX(frm)},duration:0.8,ease:"back.inOut(1.6)"}},{t + 0.5:.3f});'); sfx('whoosh', t + 0.6, 0.3); sfx('pop', t + 1.25, 0.5)
    else:
        js.append(f'tl.fromTo("#{m["id"]}",{{scale:1.6}},{{scale:1,duration:0.5,ease:"elastic.out(1,0.4)",immediateRender:false}},{t + 0.5:.3f});'); sfx('pop', t + 0.5, 0.5)
    hud.append((t, f'{num} · {title}'))
    c['what'].append(f'chapter card {num}: yellow wipe, title lands, timeline marker {TL[frm]} to {TL[to]}')


PHOTOS = {  # name: (caption on the print, credit line on the print)  (licences: FACTS.md)
    'tevez2': ('CARLOS TEVEZ · PHOTO FROM 2008', 'PHOTO: GORDON FLOOD · CC BY 2.0 · CROPPED'),
    'tevez3': ('CARLOS TEVEZ (CENTRE) · PHOTO FROM 2009', 'PHOTO: GORDON FLOOD · CC BY 2.0'),
    'masch1': ('JAVIER MASCHERANO · PHOTO FROM 2008', 'PHOTO: ETYEK · CC BY 2.0 · CROPPED'),
    'masch2': ('JAVIER MASCHERANO · PHOTO FROM 2007', 'PHOTO: AGNIESZKA MIESZCZAK · CC BY 2.0 · CROPPED'),
    'warnock': ('NEIL WARNOCK · PHOTO FROM 2008', 'PHOTO: YNYSFORGAN_JACK · CC BY 2.0'),
    'curbishley': ('ALAN CURBISHLEY · PHOTO FROM 2007', 'PHOTO: EGGHEAD06 · PUBLIC DOMAIN'),
    'bramall': ('BRAMALL LANE · PHOTO FROM 2010', 'PHOTO: RICHARD BARRETT-SMALL · CC BY 2.0'),
    'boleyn2': ('BOLEYN GROUND (UPTON PARK) · PHOTO FROM 2008', 'PHOTO: EGGHEAD06 · PUBLIC DOMAIN'),
}
HAVE = {n for n in PHOTOS if os.path.exists(f'assets/img/ph_{n}.jpg')}
used_photos = []


def PH(name, cx, cy, t, h=430, rot=-3, big=False):
    """a photo as a paper print: cream border, caption and credit printed under it. The picture itself is never graded or recoloured."""
    cap, cred = PHOTOS[name]; cur['c']['tint'] = 'none'
    if name not in used_photos: used_photos.append(name)
    iw, ih = Image.open(f'assets/img/ph_{name}.jpg').size; w = round(h * iw / ih)
    return land(el(f'<div class="ph" style="width:{w + 28}px"><img src="assets/img/ph_{name}.jpg" style="width:{w}px;height:{h}px"><div class="phc">{cap}</div><div class="phk">{cred}</div></div>', cx, cy, rot), t, 'pop', 0.45, big)


def FACE(name, club, label, cx, cy, t, h=430, sc=0.8, rot=-3, big=False):
    """the photo when it passed the licence check and was downloaded; otherwise the drawn shirt with the name"""
    if name in HAVE: return PH(name, cx, cy, t, h, rot, big)
    return SH(club, label, cx, cy, t, sc, rot, big)


def arrow(x1, y1, x2, y2, t, col=CREAM, layer='fg', d=0.35):
    """a paper arrow that draws itself from (x1,y1) to (x2,y2)"""
    i = nid('a'); L_ = float(np.hypot(x2 - x1, y2 - y1)); ang = float(np.degrees(np.arctan2(y2 - y1, x2 - x1)))
    cur['c'][layer].append(f'<div class="arw" id="{i}" data-layout-allow-overlap data-layout-allow-overflow style="left:{x1}px;top:{y1 - 8}px;width:{L_:.0f}px;background:{col};opacity:0"><div class="arh" style="border-left-color:{col}"></div></div>')
    js.append(f'gsap.set("#{i}",{{rotation:{ang:.1f},transformOrigin:"0% 50%",scaleX:0}});')
    js.append(f'tl.set("#{i}",{{opacity:1}},{t:.3f});tl.to("#{i}",{{scaleX:1,duration:{d},ease:"power2.out"}},{t:.3f});'); sfx('whoosh', t - 0.03, 0.3)
    return i


def show(p, t): js.append(f'tl.set("#{p["id"]}",{{opacity:1}},{t:.3f});')


def coins(x1, y1, x2, y2, t, n=12):
    """instanced coins that arc from one crest to the other"""
    for k in range(n):
        p = el('<div class="coin">£</div>', x1, y1 + random.uniform(-26, 26), 0); tt = t + k * 0.09; i = p['id']
        js.append(f'tl.set("#{i}",{{opacity:1}},{tt:.3f});')
        js.append(f'tl.fromTo("#{i}",{{x:0,rotation:0}},{{x:{x2 - x1},rotation:{random.choice([-360, 360, 720])},duration:0.85,ease:"power1.inOut",immediateRender:false}},{tt:.3f});')
        js.append(f'tl.fromTo("#{i}",{{y:0}},{{y:{-random.uniform(70, 150):.0f},duration:0.42,ease:"power2.out",immediateRender:false}},{tt:.3f});')
        js.append(f'tl.to("#{i}",{{y:{y2 - y1},duration:0.43,ease:"power2.in"}},{tt + 0.42:.3f});')
        js.append(f'tl.set("#{i}",{{opacity:0}},{tt + 0.86:.3f});')
        if k % 3 == 0: sfx('click-soft', tt + 0.85, 0.3)
    sfx('sparkle', t + 0.1, 0.25)


def ST(text, size, col, cx, cy, t, rot=-6, big=True): return land(el(stamp(text, size, col), cx, cy, rot), t, 'pop', 0.4, big)
def BALL(cx, cy, t): return land(el('<div class="ball"></div>', cx, cy, 0), t, 'pop', 0.35)
def trow(pos, club, pts, cls, cy, t):
    return land(el(f'<div class="trow {cls}"><span class="tp">{pos}</span><span class="tn">{club}</span><span class="tv">{pts}</span></div>', 760, cy, 0), t, 'click-soft', 0.55, dr=1.5)


OKG = '#3ddc84'
hud = []

# ================================================================== COLD OPEN
# visual hook: both crests and the date are already on screen and moving at frame 0
scene('o1', 'o1', 'duel', 'none', cam='in')
CR('westham', 330, 300, 470, 0.0, -5); CR('sheffutd', 330, 1620, 470, 0.0, 5)
C('13 MAY 2007', 220, 'yel', 960, 250, 0.0, -2)
C('THE FINAL DAY', 180, 'ink', 960, 540, on('o1', 'The final'), 2, big=True)
N('PREMIER LEAGUE · 2006-07 SEASON', 960, 730, on('o1', 'of the season'))

scene('o2', 'o2', 'mu', 'none', ghost='')
C('OLD TRAFFORD', 150, 'ink', 700, 150, st('o2') + 0.02, -2)
CR('westham', 290, 330, 500, st('o2') + 0.1, -4); CR('manutd', 290, 1590, 500, on('o2', 'champions'), 4)
C('WEST HAM NEED A DRAW', 130, 'yel', 960, 400, on('o2', 'need a draw'), -1.5, big=True)
C('AWAY AT THE CHAMPIONS', 100, 'blk', 960, 600, on('o2', 'champions', 0.2), 2)
N('TO BE SURE OF STAYING UP', 960, 760, on('o2', 'to be sure'))

scene('o3', 'o3', 'mu', 'bright')
B = board(1040, 300, 0.85, 'MAN UTD', 'WEST HAM', '0', '0', st('o3'))
FACE('tevez2', 'whu', 'TEVEZ', 300, 470, st('o3') + 0.04, h=380, sc=0.7)
t = on('o3', '1-0')
flip(B, 'R', '1', t, 'sky', big=True); hitstop(t + 0.08)
C('TEVEZ', 170, 'claret', 640, 610, on('o3', 'scores'), -3, big=True)
C('WEST HAM STAY UP', 150, 'yel', 1330, 740, on('o3', 'West Ham stay'), 2, big=True, glow=True); confetti(1290, 680, on('o3', 'West Ham stay', 0.05), [CLARET, SKY, CREAM])
N('ON THE STROKE OF HALF-TIME', 1200, 520, on('o3', 'scores', 0.3))

scene('o4', 'o4', 'shu', 'red')
cr = CR('sheffutd', 380, 400, 450, st('o4') + 0.02, -4)
C('SHEFFIELD UNITED', 150, 'ink', 1240, 190, st('o4') + 0.1, 2)
t = on('o4', 'go down')
ST('RELEGATED', 200, RED, 1240, 440, t, -7); hitstop(t + 0.08, '#ff3b3b'); tilt(cr, t + 0.1, -14, 36)
C('BY ONE GOAL', 170, 'yel', 1240, 700, on('o4', 'By one'), 2, big=True)

scene('o5', 'o5', 'green', 'money', ghost='£')
C('TWO YEARS LATER', 140, 'yel', 560, 150, st('o5') + 0.02, -2, big=True)
CR('westham', 240, 300, 380, on('o5', 'West Ham'), -4); CR('sheffutd', 240, 1620, 380, on('o5', 'pay them'), 4)
arrow(450, 380, 1470, 380, on('o5', 'pay them', -0.15), YEL)
t = on('o5', '£20')
coins(450, 330, 1470, 330, t - 0.2, 12)
C('£20m', 300, 'ink', 960, 600, t, -2, big=True, glow=True)
N('A REPORTED FIGURE · TERMS CONFIDENTIAL', 960, 800, on('o5', 'reported'))

scene('o6', 'o6', 'whu', 'none', cam='out')
C('ONE QUESTION', 120, 'blk', 700, 130, st('o6') + 0.02, -2)
FACE('tevez2', 'whu', 'TEVEZ', 340, 510, st('o6') + 0.06, h=430, sc=0.8, big=True)
C('WHO OWNED', 230, 'yel', 1180, 370, on('o6', 'Who owned'), -2, big=True, glow=True)
C('CARLOS TEVEZ?', 230, 'ink', 1180, 640, on('o6', 'Carlos'), 2, big=True)

# ================================================================== 1. DEADLINE DAY
chapter('t1', 1, 'DEADLINE DAY', 'claret', 'warm', 0, 0, 'ink')

scene('a1', 'a1', 'claret', 'warm', ghost='2006')
C('NINE MONTHS EARLIER', 110, 'blk', 560, 150, st('a1') + 0.02, -2)
C('31 AUG 2006', 220, 'yel', 720, 380, on('a1', 'The 31st'), 2, big=True)
C('DEADLINE DAY', 170, 'ink', 1160, 640, on('a1', 'The last'), -2, big=True)
CR('westham', 250, 1560, 330, on('a1', 'The 31st', 0.2), 5)
N('LAST DAY OF THE SUMMER TRANSFER WINDOW', 560, 790, on('a1', 'transfer'))

scene('a2', 'a2', 'whu', 'none')
C('WEST HAM: TWO SIGNINGS', 100, 'ink', 620, 100, st('a2') + 0.02, -1.5)
FACE('tevez2', 'whu', 'TEVEZ', 560, 520, on('a2', 'Carlos'), h=400, sc=0.85, rot=-3, big=True)
FACE('masch1', 'whu', 'MASCHERANO', 1360, 520, on('a2', 'Javier'), h=400, sc=0.85, rot=3, big=True)
if 'masch1' not in HAVE:
    N('JAVIER MASCHERANO', 1360, 800, on('a2', 'Javier', 0.3))
if 'tevez2' not in HAVE: N('CARLOS TEVEZ', 560, 800, on('a2', 'Carlos', 0.3))

scene('a3', 'a3', 'sky', 'bright', ghost='22')
SH('whu', 'TEVEZ', 300, 450, st('a3') + 0.02, 0.62, -4); SH('whu', 'MASCHERANO', 660, 520, st('a3') + 0.14, 0.62, 3)
C('BOTH 22', 210, 'yel', 1380, 240, on('a3', '22'), 2, big=True)
C('ARGENTINA · 2006 WORLD CUP', 96, 'ink', 1330, 470, on('a3', 'Argentina'), -1.5)
C('FROM CORINTHIANS', 130, 'blk', 1330, 660, on('a3', 'Corinthians'), 2, big=True)
N('BRAZIL', 1330, 790, on('a3', 'in Brazil'))

scene('a5', 'a6', 'dark', 'cool')
N('WEST HAM STATEMENT · 31 AUGUST 2006', 620, 120, st('a5') + 0.05)
C('FEE: UNDISCLOSED', 110, 'yel', 1240, 300, on('a5', 'the fee'), 2)
C('“ALL OTHER ASPECTS OF THE TRANSFERS', 80, 'ink', 960, 490, on('a5', 'everything'), 1)
C('WILL REMAIN CONFIDENTIAL”', 100, 'ink', 960, 625, on('a5', 'will stay'), -1)
t = on('a5', 'confidential')
sc_ = ST('CONFIDENTIAL', 150, RED, 540, 300, t, -7)
sfx('riser', st('a6') - 0.9, 0.2)
C('WHERE THE TROUBLE STARTS', 120, 'red', 960, 775, on('a6', 'trouble'), 1.5, big=True)

# ================================================================== 2. WHO OWNED TEVEZ?
chapter('t2', 2, 'WHO OWNED TEVEZ?', 'court', 'cool', 0, 0, 'yel')

scene('b1', 'b1', 'court', 'cool')
C('A NORMAL TRANSFER', 100, 'blk', 520, 110, st('b1') + 0.02, -1.5)
CR('westham', 250, 300, 480, on('b1', 'a club'), -3)
SH('plain', 'PLAYER', 1620, 480, on('b1', 'a player'), 0.55, 3)
N('THE CLUB HOLDS TWO THINGS', 960, 230, on('b1', 'two things'))
t = on('b1', 'His registration')
arrow(450, 440, 640, 370, t - 0.1, SKY); C('1 · REGISTRATION', 120, 'sky', 1000, 360, t, -1.5, big=True)
N('LETS HIM PLAY', 1000, 470, on('b1', 'which lets'))
t = on('b1', 'And his economic', 0.25)
arrow(450, 540, 620, 640, t - 0.1, YEL); C('2 · ECONOMIC RIGHTS', 120, 'yel', 1020, 650, t, 1.5, big=True)

scene('b2', 'b2', 'court', 'money', ghost='£')
C('ECONOMIC RIGHTS', 180, 'yel', 960, 220, st('b2') + 0.02, -1.5, big=True)
C('= WHO GETS THE MONEY', 140, 'ink', 960, 470, on('b2', 'who gets'), 1.5, big=True)
C('WHEN HE IS SOLD', 120, 'blk', 960, 690, on('b2', 'when he'), -1.5)
sfx('sparkle', on('b2', 'money'), 0.25)

# the ownership diagram
scene('b3', 'b4', 'court', 'cool')
SH('whu', 'TEVEZ', 740, 340, st('b3') + 0.02, 0.5, -3); SH('whu', 'MASCHERANO', 1030, 340, st('b3') + 0.14, 0.5, 3)
t = on('b3', "West Ham's")
CR('westham', 220, 250, 340, t, -3); arrow(370, 340, 600, 340, t + 0.1, SKY); N('REGISTRATION', 490, 280, t + 0.25)
C('ECONOMIC RIGHTS', 90, 'yel', 1500, 250, on('b3', 'those rights'), 2)
ST("NOT WEST HAM'S", 96, RED, 1500, 410, on('b3', 'were not'), -5)
t = on('b4', 'four offshore')
C('HELD BY FOUR OFFSHORE COMPANIES', 76, 'yel', 620, 110, t, -1.5)
for k, (nm, cx, tx, ty) in enumerate([('MSI', 165, 680, 470), ('JUST SPORTS INC', 472, 720, 482), ('GLOBAL SOCCER AGENCIES', 1022, 1020, 482), ('MYSTERE SERVICES', 1587, 1090, 470)]):
    tt = t + 0.25 + k * 0.22
    C(nm, 64, 'blk', cx, 660, tt, [-2, 1.5, -1.5, 2][k]); arrow(cx, 615, tx, ty, tt + 0.12, YEL, d=0.3)
C('REPRESENTED BY KIA JOORABCHIAN', 80, 'ink', 960, 790, on('b4', 'Kia'), 1, big=True)

scene('b5', 'b5', 'dark', 'cold')
N("THERE'S A NAME FOR THAT", 560, 100, st('b5') + 0.02)
C('THIRD-PARTY OWNERSHIP', 180, 'yel', 960, 250, on('b5', 'third-party'), -1.5, big=True, glow=True)
C('SOMEONE OUTSIDE THE CLUBS', 120, 'ink', 960, 500, on('b5', 'someone'), 1.5)
C('OWNS A STAKE IN A PLAYER', 120, 'blk', 960, 700, on('b5', 'owns'), -1.5, big=True)

scene('b6', 'b6', 'sky', 'bright', ghost='?')
C("THE PART MOST PEOPLE DON'T KNOW", 90, 'blk', 670, 150, on('b6', 'the part'), -1.5, big=True)
C('2006', 200, 'ink', 400, 430, on('b6', 'In 2006'), -3)
C('NO RULE BANNED IT', 170, 'yel', 1180, 430, on('b6', 'no Premier'), 2, big=True)
C('OUTRIGHT', 160, 'red', 1180, 680, on('b6', 'outright'), -2, big=True)
N('PREMIER LEAGUE RULES, 2006-07', 420, 640, on('b6', 'Premier League'))

scene('b7', 'b7', 'court', 'cool')
C('WHAT THE RULES DID SAY', 100, 'blk', 560, 120, st('b7') + 0.02, -1.5)
N('PREMIER LEAGUE RULE U18, IN PLAIN WORDS', 1290, 230, on('b7', 'no outside', 0.3))
C('NO OUTSIDE PARTY', 150, 'ink', 700, 380, on('b7', 'no outside'), 1.5, big=True)
C('MAY INFLUENCE', 150, 'red', 1200, 560, on('b7', 'influence'), -2, big=True)
C("A CLUB'S POLICIES", 100, 'yel', 560, 740, on('b7', 'policies'), 2)
C('OR ITS TEAM', 100, 'yel', 1330, 770, on('b7', 'or its team'), -2)

scene('b8', 'b8', 'dark', 'red')
N('THE PREMIER LEAGUE SAID', 500, 110, st('b8') + 0.02)
C('THESE CONTRACTS', 140, 'ink', 600, 250, on('b8', 'these contracts'), -2)
C('ALLOWED THAT INFLUENCE', 130, 'red', 1120, 440, on('b8', 'allowed'), 1.5, big=True)
C('AND WERE NOT DISCLOSED', 130, 'yel', 820, 640, on('b8', 'not disclosed'), -1.5, big=True)
N('TO THE LEAGUE · RULE B13: GOOD FAITH', 1300, 780, on('b8', 'to the League'))

scene('b9', 'b9', 'claret', 'red')
C('MONTHS LATER', 150, 'ink', 580, 190, on('b9', 'months'), -2)
CR('westham', 300, 360, 520, on('b9', 'West Ham'), -4)
C('RELEGATION FIGHT', 190, 'red', 1190, 500, on('b9', 'relegation'), 2, big=True)
N('THE BOTTOM THREE GO DOWN', 1190, 700, on('b9', 'fight'))

# ================================================================== 3. THE FINE
chapter('t3', 3, 'THE FINE', 'dark', 'cold', 0, 1, 'red')

scene('c1', 'c1', 'court', 'cool')
C('MARCH 2007', 190, 'yel', 560, 210, st('c1') + 0.02, -2, big=True)
CR('westham', 240, 1560, 320, on('c1', 'West Ham'), 4)
ST('CHARGED', 200, RED, 1020, 470, on('c1', 'charges'), -6)
C('TWO RULES', 130, 'ink', 500, 650, on('c1', 'two'), 2)
N('U18: THIRD-PARTY INFLUENCE · B13: GOOD FAITH', 1020, 780, on('c1', 'rules'))

scene('c3', 'c3', 'dark', 'cold', ghost='£')
C('27 APRIL 2007', 120, 'yel', 480, 120, on('c3', 'The 27th'), -2)
C('WEST HAM PLEAD GUILTY', 130, 'ink', 720, 290, on('c3', 'plead'), 1.5, big=True)
N('INDEPENDENT PREMIER LEAGUE COMMISSION', 1350, 180, on('c3', 'An independent'))
t = on('c3', '£5.5')
C('£5.5m FINE', 270, 'red', 1060, 540, t, -2, big=True, glow=True); hitstop(t + 0.08, '#ff3b3b')
C('A PREMIER LEAGUE RECORD', 100, 'yel', 1180, 780, on('c3', 'A Premier'), 1.5, big=True)

scene('c4', 'c4', 'sky', 'bright', ghost='0')
ST('NO POINTS TAKEN AWAY', 140, RED, 960, 190, on('c4', 'no points'), -3)
C('POINTS DEDUCTION', 140, 'ink', 640, 440, on('c4', 'A points'), -1.5, big=True)
C('= POINTS REMOVED', 120, 'blk', 1200, 600, on('c4', 'points removed'), 1.5)
C('FROM YOUR LEAGUE TOTAL', 110, 'yel', 1060, 770, on('c4', 'league total'), -1.5)

scene('c5', 'c5', 'claret', 'red', ghost='3')
CR('westham', 270, 320, 320, st('c5') + 0.02, -4)
C('3 GAMES LEFT', 190, 'ink', 1140, 240, on('c5', 'three games'), 2, big=True)
C('3 POINTS FROM SAFETY', 160, 'red', 1060, 510, on('c5', 'three points'), -2, big=True)
N('WHEN THE FINE WAS ANNOUNCED, 27 APRIL 2007', 1060, 700, on('c5', 'safety'))

scene('c6', 'c6', 'court', 'cool')
C("THE COMMISSION'S REASONS INCLUDED", 86, 'blk', 700, 120, st('c6') + 0.02, -1)
C('1 · THE GUILTY PLEA', 120, 'ink', 660, 300, on('c6', 'the guilty'), 1.5, big=True)
C('2 · NEW OWNERS SINCE NOV 2006', 106, 'ink', 860, 490, on('c6', 'the change'), -1.5, big=True)
C('3 · THE EFFECT ON FANS AND PLAYERS', 96, 'ink', 960, 680, on('c6', 'the effect'), 1, big=True)

scene('c7', 'c7', 'whu', 'cool')
SH('whu', 'TEVEZ', 320, 470, st('c7') + 0.02, 0.8, -4)
N('WEST HAM TOLD THE PREMIER LEAGUE', 1000, 170, on('c7', 'West Ham told'))
C('THIRD-PARTY AGREEMENT: ENDED', 96, 'ink', 1200, 300, on('c7', 'the third-party'), 1.5)
ST('CLEARED TO PLAY', 160, OKG, 1200, 540, on('c7', 'cleared'), -5)
N('28 APRIL 2007', 1200, 730, on('c7', 'cleared', 0.35))

scene('c8', 'c8', 'duel', 'none', cam='out')
CR('sheffutd', 280, 1560, 300, st('c8') + 0.02, 4)
C('SHEFFIELD UNITED', 120, 'ink', 700, 170, st('c8') + 0.1, -2)
C('WOULD CHALLENGE THAT', 130, 'red', 760, 370, on('c8', 'challenge'), 1.5, big=True)
t = on('c8', 'But first')
bl = BALL(-80, 640, t - 0.1); js.append(f'tl.fromTo("#{bl["id"]}",{{x:0,rotation:0}},{{x:460,rotation:540,duration:0.7,ease:"power2.out",immediateRender:false}},{t - 0.1:.3f});')
C('BUT FIRST: THE FOOTBALL', 130, 'yel', 1100, 650, t + 0.15, -1.5, big=True)

# ================================================================== 4. THE GREAT ESCAPE
chapter('t4', 4, 'THE GREAT ESCAPE', 'claret', 'warm', 1, 2, 'sky')

scene('d1', 'd1', 'claret', 'cool', ghost='4-3')
C('4 MARCH 2007', 120, 'yel', 500, 110, on('d1', 'the 4th'), -2)
B = board(960, 400, 0.9, 'WEST HAM', 'TOTTENHAM', '3', '3', on('d1', 'West Ham lose'))
flip(B, 'R', '4', on('d1', '4-3'), 'red', big=True)
N('UPTON PARK · PREMIER LEAGUE', 760, 680, on('d1', 'at home'))
if 'boleyn2' in HAVE: PH('boleyn2', 1520, 700, on('d1', 'at home', 0.15), h=200, rot=3)

scene('d2', 'd2', 'claret', 'red', ghost='10')
SH('whu', 'TEVEZ', 300, 450, st('d2') + 0.02, 0.75, -4)
C('FIRST WEST HAM GOAL', 110, 'sky', 800, 170, on('d2', 'first'), 2, big=True)
C('10 POINTS FROM SAFETY', 160, 'red', 1150, 410, on('d2', 'ten points'), -2, big=True)
C('9 GAMES LEFT', 150, 'ink', 1150, 670, on('d2', 'nine games'), 2)

scene('d3', 'd3', 'sky', 'warm')
if 'curbishley' in HAVE:
    PH('curbishley', 300, 500, on('d3', 'Alan'), h=380, rot=-3)
else:
    C('ALAN CURBISHLEY', 130, 'ink', 520, 160, on('d3', 'Alan'), -2, big=True); N('WEST HAM MANAGER', 520, 290, on('d3', 'Alan', 0.3))
t = on('d3', 'they win')
for k in range(7): C('W', 110, 'grn', 720 + k * 128, 430, t + k * 0.1, [-4, 3, -2, 4, -3, 2, -4][k])
C('7 WINS IN THE LAST 9', 150, 'yel', 1100, 670, on('d3', 'seven'), -1.5, big=True)

scene('d4', 'd4', 'whu', 'none')
FACE('tevez2', 'whu', 'TEVEZ', 340, 500, st('d4') + 0.02, h=430, sc=0.8, big=True)
t = on('d4', 'seven goals')
C('7 GOALS', 260, 'yel', 1220, 280, t, 2, big=True, glow=True)
C('LAST 10 LEAGUE GAMES', 120, 'ink', 1220, 540, on('d4', 'last ten'), -1.5)
for k in range(7): BALL(870 + k * 118, 730, t + 0.25 + k * 0.08)

scene('d6', 'd6', 'mu', 'bright')
C('13 MAY 2007 · OLD TRAFFORD', 96, 'ink', 620, 110, on('d6', 'on the final'), -1.5)
B = board(960, 390, 0.9, 'MAN UTD', 'WEST HAM', '0', '0', on('d6', 'at Old'))
N('ON THE STROKE OF HALF-TIME', 640, 680, on('d6', 'on the stroke'))
C('TEVEZ AGAIN', 160, 'claret', 1400, 700, on('d6', "it's Tevez"), -3, big=True)
t = on('d6', '1-0')
flip(B, 'R', '1', t, 'sky', big=True); hitstop(t + 0.08); confetti(1300, 400, t + 0.1, [CLARET, SKY, CREAM])

scene('d7', 'd7', 'whu', 'warm')
CR('westham', 320, 360, 430, st('d7') + 0.02, -4, big=True)
C('15TH', 230, 'ink', 1000, 250, on('d7', '15th'), -2, big=True)
C('41 POINTS', 200, 'yel', 1360, 510, on('d7', '41'), 2, big=True)
t = on('d7', 'Safe')
ST('SAFE', 230, OKG, 720, 700, t, -8); confetti(720, 680, t + 0.05, [CLARET, SKY, YEL])

scene('d8', 'd8', 'dark', 'red', ghost='18')
C('SOMEBODY HAD TO', 150, 'ink', 960, 290, st('d8') + 0.03, -1.5)
C('TAKE THEIR PLACE', 200, 'red', 960, 560, on('d8', 'take'), 1.5, big=True)

# ================================================================== 5. SHEFFIELD UNITED GO DOWN
chapter('t5', 5, 'SHEFFIELD UNITED GO DOWN', 'shu', 'red', 2, 2, 'ink', size=120)

scene('e1', 'e1', 'shu', 'none')
C('SAME AFTERNOON', 110, 'blk', 520, 120, st('e1') + 0.02, -2)
C('BRAMALL LANE', 190, 'ink', 700, 310, on('e1', 'Bramall'), 1.5, big=True)
if 'bramall' in HAVE: PH('bramall', 1500, 400, on('e1', 'Bramall', 0.2), h=280, rot=3)
t = on('e1', 'Sheffield')
CR('sheffutd', 260, 420, 620, t, -4); C('v', 120, 'yel', 700, 640, on('e1', 'against'), 0); SH('wigan', 'WIGAN', 980, 620, on('e1', 'Wigan'), 0.5, 3)
N('13 MAY 2007 · PREMIER LEAGUE', 1460, 740, t + 0.3)

scene('e2', 'e2', 'shu', 'warm')
CR('sheffutd', 300, 360, 430, st('e2') + 0.02, -4)
C('ONLY NEED A DRAW', 190, 'yel', 1170, 320, on('e2', 'a draw'), 2, big=True)
C('TO STAY UP', 150, 'ink', 1170, 570, on('e2', 'to stay'), -2)
N('THEY START THE DAY 3 POINTS ABOVE THE BOTTOM THREE', 1060, 760, on('e2', 'only'))

scene('e3', 'e4', 'shu', 'cool')
B = board(960, 290, 0.85, 'SHEFF UTD', 'WIGAN', '0', '0', st('e3'))
C("SCHARNER 14'", 90, 'navy', 1500, 540, on('e3', 'Wigan score'), 2); flip(B, 'R', '1', on('e3', 'score first', 0.2), 'sky')
C("STEAD 38'", 90, 'red', 420, 540, on('e3', 'Jon Stead'), -2); flip(B, 'L', '1', on('e3', 'equalises'), 'ink')
N('FIRST-HALF STOPPAGE TIME', 960, 560, on('e4', 'first-half'))
sfx('riser', on('e4', 'a penalty') - 1.6, 0.2)
C('PENALTY TO WIGAN', 160, 'yel', 960, 720, on('e4', 'a penalty'), -1.5, big=True)

scene('e5', 'e5', 'dark', 'cold', ghost='PEN')
SH('wigan', 'UNSWORTH', 330, 440, st('e5') + 0.02, 0.78, -3)
C('DAVID UNSWORTH', 130, 'ink', 1060, 190, st('e5') + 0.12, 1.5)
C('A SHEFFIELD UNITED PLAYER', 100, 'red', 1200, 340, on('e5', 'He was'), -1.5)
C('UNTIL JANUARY', 130, 'yel', 1200, 500, on('e5', 'until'), 1.5, big=True)
bl = BALL(640, 720, on('e5', 'takes'))
t = on('e5', 'He scores')
js.append(f'tl.to("#{bl["id"]}",{{x:1060,y:-40,rotation:720,scale:0.6,duration:0.28,ease:"power2.in"}},{t - 0.25:.3f});'); sfx('whoosh', t - 0.25, 0.4)
C('HE SCORES', 170, 'sky', 1300, 710, t + 0.03, -3, big=True); hitstop(t + 0.1)

scene('e6', 'e6', 'shu', 'red')
C('FULL TIME', 100, 'ink', 700, 100, st('e6') + 0.02, -1.5)
B = board(960, 350, 0.9, 'SHEFF UTD', 'WIGAN', '1', '1', st('e6') + 0.02)
flip(B, 'R', '2', on('e6', '2-1', 0.1), 'sky', big=True)
C('THE FINAL TABLE', 150, 'yel', 960, 710, on('e6', 'the bottom'), -1.5, big=True)

# the league-table card
scene('e7', 'e8', 'dark', 'cool')
C('FINAL TABLE · 2006-07', 84, 'yel', 470, 100, st('e7') + 0.02, -1)
N('POS · CLUB · POINTS', 760, 180, st('e7') + 0.1)
trow('15', 'WEST HAM UNITED', '41', 'tsafe', 260, st('e7') + 0.12); trow('16', 'FULHAM', '39', '', 365, st('e7') + 0.24)
trow('17', 'WIGAN ATHLETIC', '38', '', 470, on('e7', 'Wigan')); t = on('e7', 'Sheffield')
trow('18', 'SHEFFIELD UNITED', '38', 'tdown', 620, t)
ln = el('<div class="rline"></div>', 760, 545, 0, w=1120); show(ln, on('e7', 'So it')); N('RELEGATION LINE', 1180, 545, on('e7', 'So it', 0.1))
C('GOAL DIFFERENCE', 76, 'yel', 1560, 240, on('e7', 'goal difference'), 1.5, big=True)
N('GOALS SCORED MINUS', 1590, 330, on('e7', 'goals scored')); N('GOALS CONCEDED', 1590, 385, on('e7', 'goals conceded'))
C('-22', 120, 'ink', 1590, 470, on('e8', 'minus 22'), -2, big=True)
t = on('e8', 'minus 23')
C('-23', 120, 'red', 1590, 620, t, 2, big=True); hitstop(t + 0.08, '#ff3b3b')
C('DOWN BY ONE GOAL', 130, 'yel', 900, 770, on('e8', 'Down by'), -1.5, big=True)

scene('e9', 'e9', 'shu', 'none')
C('THREE DAYS LATER', 130, 'yel', 640, 140, st('e9') + 0.02, -2)
if 'warnock' in HAVE:
    PH('warnock', 330, 520, on('e9', 'Neil'), h=380, rot=-3); C('NEIL WARNOCK', 150, 'ink', 1200, 360, on('e9', 'Neil', 0.1), 1.5, big=True)
else:
    C('NEIL WARNOCK', 200, 'ink', 820, 380, on('e9', 'Neil'), 1.5, big=True)
N('SHEFFIELD UNITED MANAGER', 1200, 500, on('e9', 'Neil', 0.35))
C('LEAVES THE CLUB', 150, 'red', 1200, 660, on('e9', 'leaves'), -2, big=True)
N('16 MAY 2007', 700, 780, on('e9', 'leaves', 0.3))

scene('e10', 'e10', 'dark', 'red')
CR('sheffutd', 340, 460, 450, st('e10') + 0.02, -4, big=True)
C('NOT FINISHED', 230, 'yel', 1250, 450, on('e10', 'not finished'), 2, big=True, glow=True)

# ================================================================== 6. THE CASE AND THE MONEY
chapter('t6', 6, 'THE CASE AND THE MONEY', 'court', 'cool', 2, 4, 'yel', size=130)

scene('f1', 'f1', 'court', 'cool')
CR('sheffutd', 240, 280, 300, st('f1') + 0.02, -4)
C("SHEFFIELD UNITED'S ARGUMENT", 96, 'blk', 960, 210, st('f1') + 0.1, 1.5)
C('WEST HAM SHOULD HAVE', 130, 'ink', 1060, 420, on('f1', 'West Ham should'), -1.5)
C('LOST POINTS', 210, 'red', 1060, 650, on('f1', 'lost points'), 2, big=True)

scene('f2', 'f2', 'court', 'cold')
C('STEP 1', 90, 'blk', 300, 110, st('f2') + 0.02, -2)
C('ARBITRATION', 210, 'yel', 820, 260, on('f2', 'arbitration'), -1.5, big=True, glow=True)
C('= A PRIVATE PANEL', 130, 'ink', 780, 490, on('f2', 'a private'), 1.5, big=True)
C('THAT SETTLES A DISPUTE', 110, 'ink', 960, 650, on('f2', 'settles'), -1.5)
C('INSTEAD OF A COURT', 110, 'blk', 1220, 790, on('f2', 'instead'), 1.5)

scene('f3', 'f3', 'dark', 'cool')
C('JULY 2007', 170, 'yel', 500, 170, st('f3') + 0.02, -2, big=True)
N('PREMIER LEAGUE ARBITRATION PANEL', 1230, 200, on('f3', 'The panel'))
C('SYMPATHY FOR SHEFFIELD UNITED', 100, 'ink', 960, 400, on('f3', 'sympathy'), 1.5)
C('BUT THE FINE STANDS', 170, 'red', 960, 630, on('f3', 'But it'), -1.5, big=True)
N('NO POINTS DEDUCTION', 960, 790, on('f3', 'stand'))

scene('f4', 'f4', 'court', 'red')
C('STEP 2 · THE HIGH COURT', 120, 'ink', 780, 200, on('f4', 'the High'), -1.5)
ST('PERMISSION REFUSED', 170, RED, 960, 480, on('f4', 'refuses'), -5)
N('13 JULY 2007 · NO APPEAL', 960, 720, on('f4', 'to appeal'))

scene('f5', 'f5', 'duel', 'none')
CR('sheffutd', 270, 1600, 470, st('f5') + 0.02, 4)
C('STEP 3 · A NEW CLAIM', 140, 'yel', 700, 200, on('f5', 'a new'), -1.5, big=True)
t = on('f5', 'against West')
CR('westham', 270, 320, 470, t, -4); arrow(1440, 470, 500, 470, t - 0.15, YEL)
C('CLUB AGAINST CLUB', 110, 'ink', 960, 610, on('f5', 'directly'), 1.5)
N('UNDER FOOTBALL ASSOCIATION RULES (FA RULE K ARBITRATION)', 960, 780, on('f5', 'under'))

scene('f6', 'f6', 'court', 'warm')
C('SEPTEMBER 2008', 170, 'yel', 640, 170, st('f6') + 0.02, -2, big=True)
CR('sheffutd', 210, 1650, 290, on('f6', 'Sheffield'), 4)
C('PANEL CHAIRED BY LORD GRIFFITHS', 96, 'ink', 820, 400, on('f6', 'A panel'), 1.5)
ST('RULES FOR SHEFFIELD UNITED', 130, OKG, 960, 640, on('f6', 'rules in'), -4)

scene('f7', 'f7', 'dark', 'cold')
C('THE PANEL FOUND', 110, 'yel', 480, 110, st('f7') + 0.02, -1.5)
N('WEST HAM TOLD THE LEAGUE', 500, 290, on('f7', 'told the League'))
C('AGREEMENT ENDED', 130, 'ink', 500, 430, on('f7', 'was ended'), -2, big=True)
N("TEVEZ'S REPRESENTATIVES WERE ASSURED", 1380, 440, on('f7', "Tevez's"))
C('IT STILL STOOD', 130, 'red', 1380, 580, on('f7', 'still stood'), 2, big=True)
N('FA ARBITRATION PANEL, SEPTEMBER 2008', 960, 780, on('f7', 'had told'))

scene('f8', 'f8', 'court', 'cool')
N('THE PANEL, ON TEVEZ', 460, 100, st('f8') + 0.02)
C('“WE HAVE NO DOUBT THAT THOSE', 88, 'ink', 960, 230, on('f8', 'We have'), -1)
C("[TEVEZ'S] SERVICES WERE WORTH", 88, 'ink', 960, 365, on('f8', 'services'), 1)
C('AT LEAST THREE POINTS', 150, 'yel', 960, 525, on('f8', 'at least'), -1.5, big=True, glow=True)
C('TO WEST HAM OVER THE SEASON”', 88, 'ink', 960, 685, on('f8', 'to West'), 1)
N('FA ARBITRATION PANEL, 2008 · AS REPORTED BY THE TELEGRAPH AND THE IRISH EXAMINER', 960, 800, on('f8', 'We have', 0.4))

scene('f9', 'f9', 'claret', 'none')
CR('westham', 210, 250, 200, st('f9') + 0.02, -4)
C('WEST HAM DID NOT AGREE', 120, 'yel', 1000, 190, on('f9', 'did not'), 1.5, big=True)
C("“WE DO NOT ACCEPT THAT ONE PLAYER'S", 82, 'ink', 960, 390, on('f9', 'We do not'), -1)
C('CONTRIBUTION CAN BE PLACED OVER', 82, 'ink', 960, 520, on('f9', 'contribution'), 1)
C('THAT OF THE TEAM AS A WHOLE”', 100, 'sky', 960, 660, on('f9', 'that of'), -1, big=True)
N("WEST HAM STATEMENT, SEPTEMBER 2008 · AS REPORTED BY BBC SPORT AND THE GUARDIAN", 960, 795, on('f9', 'Their statement'))

scene('f10', 'f10', 'green', 'money')
C('MARCH 2009', 170, 'yel', 520, 160, st('f10') + 0.02, -2, big=True)
N('BEFORE THE PANEL SETS A FIGURE', 1260, 190, on('f10', 'Before'))
t = on('f10', 'the two clubs')
CR('westham', 220, 330, 420, t, -4); CR('sheffutd', 220, 1590, 420, t + 0.12, 4)
C('THE CLUBS SETTLE', 170, 'ink', 960, 420, on('f10', 'settle'), 1.5, big=True)
C('SETTLEMENT = A DEAL THAT ENDS A CASE', 88, 'blk', 960, 640, on('f10', 'A settlement'), -1)
C('WITHOUT A FINAL RULING', 100, 'yel', 960, 780, on('f10', 'without'), 1)

# the money-flow card
scene('f11', 'f11', 'green', 'money', ghost='£')
CR('westham', 250, 290, 330, st('f11') + 0.02, -4); CR('sheffutd', 250, 1630, 330, st('f11') + 0.12, 4)
ST('TERMS CONFIDENTIAL', 96, RED, 780, 130, on('f11', 'confidential'), -3, big=False)
t = on('f11', '£20')
arrow(450, 330, 1470, 330, on('f11', 'Reports'), YEL); coins(450, 280, 1470, 280, t - 0.3, 14)
C('ABOUT £20m', 240, 'ink', 960, 560, t, -1.5, big=True, glow=True)
N('REPORTED FIGURE', 500, 770, on('f11', 'Reports', 0.2))
C('PAID OVER 5 YEARS', 110, 'yel', 1240, 770, on('f11', 'paid'), 1.5, big=True)

scene('f12', 'f12', 'dark', 'cool', ghost='?')
C('SO WHAT DID FOOTBALL', 150, 'ink', 960, 300, st('f12') + 0.03, -1.5)
C('DO ABOUT IT?', 210, 'yel', 960, 560, on('f12', 'do about'), 1.5, big=True)

# ================================================================== 7. WHAT CHANGED
chapter('t7', 7, 'WHAT CHANGED', 'sky', 'bright', 4, 4, 'ink')

scene('g1', 'g1', 'mu', 'none')
FACE('tevez2', 'mu', 'TEVEZ', 300, 470, st('g1') + 0.02, h=420, sc=0.8, big=True)
C('SUMMER 2007', 110, 'blk', 960, 130, st('g1') + 0.1, -1.5)
CR('manutd', 230, 1660, 300, on('g1', 'Manchester'), 4)
C('TO MANCHESTER UNITED', 110, 'ink', 1060, 330, on('g1', 'for Manchester'), 1.5, big=True)
C('THE TEAM HE HAD JUST SCORED AGAINST', 80, 'yel', 1180, 560, on('g1', 'The team'), -1, big=True)
N('TWO-YEAR LOAN · WEST HAM RECEIVED £2m TO RELEASE HIS REGISTRATION', 1160, 770, on('g1', 'scored'))

scene('g3', 'g3', 'court', 'cool')
C('FROM THE 2008-09 SEASON', 120, 'yel', 640, 150, on('g3', '2008'), -1.5, big=True)
N('PREMIER LEAGUE', 1300, 250, on('g3', 'the Premier'))
C('THIRD-PARTY OWNERSHIP', 150, 'ink', 960, 430, on('g3', 'the Premier', 0.15), 1)
t = on('g3', 'banned')
ST('BANNED', 230, RED, 1060, 680, t, -7); hitstop(t + 0.08, '#ff3b3b')

scene('g4', 'g4', 'dark', 'cold')
C('MAY 2015', 190, 'yel', 560, 210, st('g4') + 0.02, -2, big=True)
C('FIFA', 210, 'ink', 1350, 260, on('g4', 'FIFA'), 2)
t = on('g4', 'banned')
ST('BANNED WORLDWIDE', 180, RED, 960, 560, t, -5); hitstop(t + 0.08, '#ff3b3b')
N('IN FORCE FROM 1 MAY 2015', 960, 780, on('g4', 'worldwide'))

scene('g5', 'g5', 'shu', 'warm')
CR('sheffutd', 320, 360, 440, st('g5') + 0.02, -4, big=True)
C('BACK IN THE PREMIER LEAGUE', 100, 'ink', 1200, 190, on('g5', 'return'), 1.5)
C('2019', 300, 'yel', 1200, 450, on('g5', '2019'), -2, big=True, glow=True)
C('12 YEARS LATER', 150, 'red', 1200, 720, on('g5', 'Twelve'), 2, big=True)

# ================================================================== CLOSE
scene('z1', 'z1', 'duel', 'none', cam='out'); hud.append((st('z1') - 0.14, ''))
C('1 SIGNING', 160, 'ink', 520, 180, on('z1', 'One signing'), -2, big=True)
C('£5.5m RECORD FINE', 130, 'red', 1240, 330, on('z1', 'A record'), 2, big=True)
C('RELEGATED BY 1 GOAL', 130, 'yel', 680, 540, on('z1', 'A relegation'), -1.5, big=True)
C('REPORTED £20m SETTLEMENT', 120, 'grn', 1100, 750, on('z1', 'reported'), 1.5, big=True)

scene('z2', 'z2', 'whu', 'none')
C("HERE'S MY QUESTION", 100, 'blk', 620, 120, st('z2') + 0.02, -1.5)
C('SHOULD WEST HAM HAVE', 150, 'ink', 960, 320, on('z2', 'Should'), 1.5)
C('LOST POINTS IN 2007?', 200, 'yel', 960, 550, on('z2', 'lost points'), -1.5, big=True, glow=True)
C('TELL ME IN THE COMMENTS', 100, 'red', 960, 770, on('z2', 'Tell me'), 1.5)

scene('z3', 'z3', 'dark', 'cool')
C('OFFSIDE STORIES', 230, 'yel', 960, 300, st('z3') + 0.03, -1.5, big=True, glow=True)
C('SUBSCRIBE FOR THE NEXT STORY', 130, 'ink', 960, 580, on('z3', 'for the next'), 1.5, big=True)

# credits card (held to the end; the captions are finished by now)
CRED_T = en('z3') + 0.45
scene('z3', 'z3', 'dark', 'none', at=CRED_T, cam='in'); scenes[-1]['k0'] = 'credits'
pc = ' · '.join(f'{PHOTOS[n][0].split(" · ")[0].title()} ({PHOTOS[n][0].split("FROM ")[1]}): {PHOTOS[n][1].replace("PHOTO: ", "").title().replace("Cc By", "CC BY").replace("Ynysforgan_Jack", "ynysforgan_jack").replace("Etyek", "etyek")}' for n in used_photos)
cred = ['<b>CREDITS</b>',
        (f'Photos, Wikimedia Commons: {pc}.' if used_photos else 'No photographs are used in this video.'),
        'Club crests are shown for identification only. Offside Stories is not affiliated with any club, league, player or broadcaster.',
        'Sources: BBC Sport, The Guardian, The Telegraph, The Independent, Irish Examiner, Reuters, premierleague.com, whufc.com, RSSSF. Full list in the description.',
        'Narration uses a synthetic voice. Music and sound effects are made in code. No match footage is used.']
p = el('<div class="credits">' + ''.join(f'<p>{x}</p>' for x in cred) + '</div>', 960, 470, 0, w=1500); land(p, CRED_T + 0.1, 'click-soft', 0.5, dr=1)
CAP_END = en('z3') + 0.3

# ------------------------------------------------------------------ captions: two or three words at a time, lower third, timed to the voice.
# Every caption stays up for at least MINCAP seconds: a shorter one is joined to its neighbour in the same line.
MINCAP = 0.8
chunks = []
tk = lambda d, k: d['start'] + d['dur'] * 0.97 * d['cum'][k] / d['cum'][-1] - (0.04 if k else 0)
for li, d in enumerate(S):
    tok = d['tok']; n = len(tok)
    line_out = S[li + 1]['start'] if li + 1 < len(S) else CAP_END          # a caption at the end of a line stays up through the pause
    tw = lambda k: tk(d, k) if k < n else line_out
    i = 0
    while i < n:
        j = i + 1
        while j < n and tw(j) - tw(i) < MINCAP: j += 1
        # keep a clause together when one more word finishes it, and never leave a tail shorter than the minimum
        if j < n and j - i < 3 and re.search(r'[.,?!:”]$', tok[j]) and not re.search(r'[.,?!:”]$', tok[j - 1]): j += 1
        if j < n and line_out - tw(j) < MINCAP: j = n
        chunks.append([d, list(range(i, j))]); i = j
def t_in(n): return 0.0 if n == 0 else tk(chunks[n][0], chunks[n][1][0])
def t_out(n): return t_in(n + 1) if n + 1 < len(chunks) else CAP_END
chars = lambda seg, d: sum(len(d['tok'][k]) + 1 for k in seg)
cap_html, cap_js, cap_dur = [], [], []
for n, (d, ch) in enumerate(chunks):
    t0, t1 = t_in(n), t_out(n); cap_dur.append((round(t1 - t0, 3), len(ch), ' '.join(d['tok'][k] for k in ch)))
    words = ' '.join(f'<b class="hot">{d["tok"][k]}</b>' if re.search(r'[0-9£€]', d['tok'][k]) else d['tok'][k] for k in ch)
    small = ' style="font-size:78px"' if chars(ch, d) > 30 else ''
    cap_html.append(f'<div class="cap" id="c{n}"><span{small}>{words}</span></div>')
    cap_js.append(f'tl.set("#c{n}",{{opacity:1}},{t0:.3f});tl.set("#c{n}",{{opacity:0}},{t1:.3f});')
    if n: cap_js.append(f'tl.fromTo("#c{n} span",{{scale:1.12,y:8}},{{scale:1,y:0,duration:0.14,ease:"back.out(2)",immediateRender:false}},{t0:.3f});')
flat = chunks
print('captions', len(chunks), 'min s', min(c[0] for c in cap_dur), 'max words', max(c[1] for c in cap_dur), 'max chars', max(len(c[2]) for c in cap_dur),
      'words 2-3:', sum(1 for c in cap_dur if c[1] in (2, 3)), '4:', sum(1 for c in cap_dur if c[1] == 4), '5+:', sum(1 for c in cap_dur if c[1] > 4), '1:', sum(1 for c in cap_dur if c[1] == 1))

# ------------------------------------------------------------------ write
sc_html = []
NEWS = [('news1', 1500, 880, 3), ('news2', 250, 900, -4), ('news1', 420, 40, 176), ('news2', 1750, 260, 5)]
for n, c in enumerate(scenes):
    d = c['t1'] - c['t0']; i = c['id']
    nw = NEWS[n % 4]; nw2 = NEWS[(n + 2) % 4]
    ghost = f'<div class="ghost" data-layout-ignore data-layout-allow-overlap>{c["ghost"]}</div>' if c['ghost'] else ''
    sc_html.append(f'''<div class="scene clip" id="{i}" data-start="{c['t0']:.3f}" data-duration="{d:.3f}" data-track-index="{n % 2}">
<div class="shk"><div class="cam">
<div class="bg" style="background-image:url(assets/img/bg_{c['bg']}.jpg)"></div>
<div class="shaft"></div>
<div class="mid">{ghost}<img class="nw" src="assets/img/{nw[0]}.png" style="left:{nw[1] - 400}px;top:{nw[2] - 250}px;transform:rotate({nw[3]}deg)"><img class="nw" src="assets/img/{nw2[0]}.png" style="left:{nw2[1] - 400}px;top:{nw2[2] - 250}px;transform:rotate({nw2[3]}deg)">
{chr(10).join(c['mid'])}</div>
<div class="fg">
{chr(10).join(c['fg'])}
</div></div></div>
<div class="grade" data-layout-ignore style="background:url(assets/img/vig.png) 0 0/100% 100%,linear-gradient({TINT[c['tint']]},{TINT[c['tint']]})"></div>
</div>''')
    a = 26 if n % 2 else -26
    z0, z1 = (1.0, 1.06) if c['cam'] == 'in' else (1.07, 1.01)
    js.append(f'tl.fromTo("#{i} .cam",{{scale:{z0}}},{{scale:{z1},duration:{d:.3f},ease:"sine.inOut",immediateRender:false}},{c["t0"]:.3f});')
    for lay, k in (('bg', 0.3), ('mid', 1.0), ('fg', 1.6)):
        js.append(f'tl.fromTo("#{i} .{lay}",{{x:{a * k:.1f}}},{{x:{-a * k:.1f},duration:{d:.3f},ease:"sine.inOut",immediateRender:false}},{c["t0"]:.3f});')
    js.append(f'tl.fromTo("#{i} .shaft",{{rotation:-4}},{{rotation:4,duration:{d:.3f},ease:"sine.inOut",immediateRender:false}},{c["t0"]:.3f});')
    if c['t0'] > 0 and not c['k0'].startswith('t') and c['k0'] != 'credits':   # whip-in on every cut
        js.append(f'tl.fromTo("#{i} .shk",{{x:{90 if n % 2 else -90}}},{{x:0,duration:0.32,ease:"power3.out",immediateRender:false,overwrite:"auto"}},{c["t0"]:.3f});')

hud_html = []
hud.append((END, ''))
for n, (t, txt) in enumerate(hud[:-1]):
    if txt:
        hud_html.append(f'<div class="hudt" id="h{n}">{txt}</div>')
        js.append(f'tl.set("#h{n}",{{opacity:1}},{t + 0.5:.3f});tl.set("#h{n}",{{opacity:0}},{hud[n + 1][0]:.3f});')

comp = f'''<template>
  <style>
    @font-face{{font-family:'Courier Prime';font-weight:700;src:url(assets/fonts/courier-700-normal.ttf) format('truetype')}}
    @font-face{{font-family:'League Gothic';font-weight:400;src:url(assets/fonts/league-400-normal.ttf) format('truetype')}}
    #root{{position:absolute;inset:0;overflow:hidden;background:#101218;font-family:'League Gothic',sans-serif}}
    #root *{{box-sizing:border-box;margin:0}}
    #root .scene{{position:absolute;inset:0;overflow:hidden}}
    #root .shk,#root .cam{{position:absolute;inset:0;transform-origin:50% 46%}}
    #root .bg{{position:absolute;left:-100px;top:-60px;width:2120px;height:1200px;background-size:cover}}
    #root .shaft{{position:absolute;left:-300px;top:-500px;width:900px;height:1900px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.09) 45%,rgba(255,255,255,.02) 70%,rgba(255,255,255,0));transform-origin:50% 0}}
    #root .mid,#root .fg{{position:absolute;inset:0}}
    #root .ghost{{position:absolute;left:0;right:0;top:120px;text-align:center;font-size:760px;line-height:1;color:rgba(255,255,255,.07);letter-spacing:10px;white-space:nowrap}}
    #root .nw{{position:absolute;width:800px;opacity:.16}}
    #root .e{{position:absolute;filter:drop-shadow(7px 10px 0 rgba(0,0,0,.38));white-space:nowrap}}
    #root .chip{{padding:.1em .3em .04em;line-height:1.05;letter-spacing:.02em;background-image:url(assets/img/grain.png)}}
    #root .note{{font-family:'Courier Prime',monospace;font-weight:700;font-size:30px;line-height:1.2;padding:8px 16px 5px;background:#F1ECE0 url(assets/img/grain.png);color:#1f1c1a}}
    #root .cred{{font-family:'Courier Prime',monospace;font-weight:700;font-size:28px;line-height:1;color:#F1ECE0;text-align:center}}
    #root .cr{{display:block}}
    #root .sh{{display:block}}
    #root .stamp{{padding:.02em .22em 0;line-height:1.05;border:.09em solid;border-radius:.1em;letter-spacing:.04em;background:rgba(16,18,24,.82);text-shadow:0 0 .2em currentColor}}
    #root .card{{width:150px;height:210px;border-radius:14px;border:8px solid #F1ECE0}}
    #root .ball{{width:110px;height:110px;border-radius:50%;background:#f4f1e8;border:7px solid #1f1c1a;box-shadow:inset -14px -12px 0 rgba(0,0,0,.12)}}
    #root .sb{{position:relative}}
    #root .sbi{{position:absolute;left:0;top:0;width:1040px;height:380px;background:#141210 url(assets/img/grain.png);border:10px solid #F1ECE0}}
    #root .nm{{position:absolute;top:18px;font-size:76px;color:#F1ECE0;letter-spacing:.03em;line-height:1}}
    #root .dash{{position:absolute;left:485px;top:222px;width:70px;height:20px;background:#F1ECE0}}
    #root .slot{{position:absolute;left:230px;top:112px;width:220px;height:240px}}
    #root .dg{{position:absolute;inset:0;background:#F2C200 url(assets/img/grain.png);color:#1f1c1a;font-size:250px;line-height:252px;text-align:center;opacity:0;text-shadow:0 0 34px rgba(255,255,255,.55)}}
    #root .mon{{width:900px;height:460px;border-radius:26px;background:#071a24;border:12px solid #1c2a33;box-shadow:0 0 90px rgba(0,200,255,.5),inset 0 0 120px rgba(0,180,255,.28)}}
    #root .monl{{position:absolute;left:34px;top:22px;font-family:'Courier Prime',monospace;font-weight:700;font-size:30px;color:#7fe3ff;letter-spacing:.1em}}
    #root .tline{{height:10px;background:#F1ECE0}}
    #root .tick{{font-family:'Courier Prime',monospace;font-weight:700;font-size:34px;color:#F1ECE0;padding-top:26px}}
    #root .tk-on{{color:#F2C200}}
    #root .mark{{width:56px;height:56px;border-radius:50%;background:#F2C200;border:8px solid #141210;box-shadow:0 0 40px rgba(242,194,0,.8)}}
    #root .strike{{height:22px;background:#D42A2A;transform-origin:0 50%}}
    #root .arrow{{height:12px;background:#F1ECE0;transform-origin:0 50%}}
    #root .cf{{position:absolute;opacity:0}}
    #root .arw{{position:absolute;height:14px}}
    #root .arh{{position:absolute;right:-8px;top:-15px;width:0;height:0;border-left:34px solid;border-top:22px solid transparent;border-bottom:22px solid transparent}}
    #root .coin{{width:64px;height:64px;border-radius:50%;background:#F2C200;border:6px solid #1f1c1a;color:#1f1c1a;font-size:46px;line-height:56px;text-align:center}}
    #root .ph{{white-space:normal;padding:14px 14px 8px;background:#F1ECE0 url(assets/img/grain.png)}}
    #root .ph img{{display:block}}
    #root .phc{{font-family:'Courier Prime',monospace;font-weight:700;font-size:26px;line-height:1.2;color:#1f1c1a;padding-top:8px}}
    #root .phk{{font-family:'Courier Prime',monospace;font-weight:700;font-size:20px;line-height:1.3;color:#4a443c}}
    #root .trow{{width:1120px;height:92px;background:#F1ECE0 url(assets/img/grain.png);color:#1f1c1a;font-size:70px;line-height:98px;letter-spacing:.03em;position:relative}}
    #root .trow .tp{{position:absolute;left:28px}} #root .trow .tn{{position:absolute;left:150px}} #root .trow .tv{{position:absolute;right:36px}}
    #root .tsafe{{background-color:#7A263A;color:#F1ECE0}} #root .tdown{{background-color:#D42A2A;color:#F1ECE0}}
    #root .rline{{height:10px;background:repeating-linear-gradient(90deg,#F2C200 0 36px,rgba(0,0,0,0) 36px 56px)}}
    #root .credits{{white-space:normal;background:#F1ECE0 url(assets/img/grain.png);color:#1f1c1a;padding:36px 48px 30px;font-family:'Courier Prime',monospace;font-weight:700;font-size:30px;line-height:1.32}}
    #root .credits p{{margin:0 0 18px}} #root .credits b{{font-family:'League Gothic',sans-serif;font-weight:400;font-size:70px;letter-spacing:.04em}}
    #root .grade{{position:absolute;inset:0;pointer-events:none}}
    #hudw{{position:absolute;right:56px;top:40px;height:84px;z-index:40}}
    #hudw img{{position:absolute;top:0;height:84px;filter:drop-shadow(3px 4px 0 rgba(0,0,0,.35))}}
    #root .hudt{{position:absolute;right:196px;top:20px;white-space:nowrap;font-size:46px;line-height:1;padding:6px 14px 2px;background:#141210;color:#F1ECE0;letter-spacing:.04em;opacity:0}}
    #wipe{{position:absolute;left:-10%;top:0;width:120%;height:100%;background:#F2C200;z-index:45;transform:skewX(-12deg)}}
    #flash{{position:absolute;inset:0;background:#fff;opacity:0;z-index:46;pointer-events:none}}
    #root .cap{{position:absolute;left:0;width:1920px;top:872px;text-align:center;opacity:0;z-index:50}}
    #root .cap span{{display:inline-block;background:#141210;color:#fff;font-size:92px;line-height:1;padding:14px 34px 6px;letter-spacing:.025em;box-shadow:8px 10px 0 rgba(0,0,0,.4)}}
    #root .cap .hot{{color:#F2C200;font-weight:400}}
  </style>
  <div id="root" data-composition-id="film" data-width="1920" data-height="1080">
{chr(10).join(sc_html)}
    <div id="hudw"><img src="assets/img/cr_westham.png" style="right:92px"><img src="assets/img/cr_sheffutd.png" style="right:0">{''.join(hud_html)}</div>
    <div id="wipew" style="position:absolute;inset:0;overflow:hidden;z-index:45;pointer-events:none"><div id="wipe" data-layout-allow-overflow></div></div>
    <div id="flash"></div>
{chr(10).join(cap_html)}
  </div>
  <script>
    window.__timelines = window.__timelines || {{}};
    const tl = gsap.timeline({{ paused: true }});
    gsap.set("#wipe",{{xPercent:-130}});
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
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #0A0A0A; }}
      #root {{ position: relative; width: 1920px; height: 1080px; background: #0A0A0A; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1920" data-height="1080">
      <div id="film" class="clip" data-composition-id="film" data-composition-src="compositions/film.html" data-start="0" data-duration="{END}" data-track-index="0" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:1"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
'''
open('index.html', 'w').write(index)
json.dump(dict(END=END, ev=ev, scenes=[(c['id'], c['k0'], round(c['t0'], 3), round(c['t1'], 3), c['bg']) for c in scenes],
               caps=cap_dur, cap_min=min(c[0] for c in cap_dur), photos=used_photos, have=sorted(HAVE), credits_at=round(CRED_T, 3),
               lines=[(d['key'], d['ch'], d['start'], round(d['start'] + d['dur'], 3)) for d in S]), open('events.json', 'w'))
print('END', END, 'scenes', len(scenes), 'elements', uid[0], 'tweens', len(js), 'sfx', len(ev), 'captions', len(flat))
