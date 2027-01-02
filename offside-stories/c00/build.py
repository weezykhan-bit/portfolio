"""C-00 "Tottenham said no to £100m for Harry Kane" (vertical Reel, 1080x1920, 30 fps). The LF-20 paper-collage look in 9:16:
every scene is a .clip with three parallax layers (colour field 0.3x, paper 1x, stickers 1.6x), a grade layer, and labels that land
with stretch/squash and a sound. Cue times come from vo/script.json (gen_vo.py).
Facts: FACTS.md only. Type, numbers, paper shapes, drawn shirts, the two club crests (identification only) and, when
assets/img/kane.jpg exists, one CC BY 2.0 photo of Harry Kane (crop only). No footage, no AI faces.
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
random.seed(100)
W, H = 1080, 1920
PHOTO = os.path.exists('assets/img/kane.jpg')
PH_AR = (lambda s: s[1] / s[0])(Image.open('assets/img/kane.jpg').size) if PHOTO else 1.0
PHW, PHY, PHW4 = 860, 880, 520   # photo card width and centre in the hook, width in the aftermath shot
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
STY = {'ink': (CREAM, INK), 'yel': (YEL, INK), 'red': (RED, CREAM), 'blk': (BLK, CREAM), 'navy': (NAVY, CREAM), 'sky': (SKY, '#0d1b3a'), 'grn': (GRN, CREAM), 'bay': (BAY, CREAM)}
TINT = {'none': 'rgba(0,0,0,0)', 'cool': 'rgba(30,70,160,.13)', 'warm': 'rgba(255,170,40,.10)', 'red': 'rgba(200,20,20,.13)', 'cold': 'rgba(0,170,200,.10)',
        'money': 'rgba(40,120,70,.10)', 'bright': 'rgba(255,255,255,.05)'}


def nid(p='e'):
    uid[0] += 1; return f'{p}{uid[0]}'


def sfx(name, t, vol): ev.append((name, round(max(0, t), 3), vol))


def scene(k0, bg, tint='none', ghost='', cam='in', lead=0.12, foot=('spurs',)):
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
    fill, ink, trim = {'spurs': ('#f7f5ee', NAVY, NAVY), 'city': (SKY, '#0d1b3a', '#f7f5ee')}[club]
    fs = min(104, 262 / (0.40 * len(name)))
    w, h = round(520 * sc), round(530 * sc)
    return (f'<svg class="sh" width="{w}" height="{h}" viewBox="-14 -14 548 558"><defs><pattern id="wv{uid[0]}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(38)">'
            f'<rect width="7" height="2" fill="#000" opacity=".06"/></pattern></defs>'
            f'<polygon points="{SHIRT}" fill="{CREAM}" stroke="{CREAM}" stroke-width="26" stroke-linejoin="round"/>'
            f'<polygon points="{SHIRT}" fill="{fill}"/><polygon points="{SHIRT}" fill="url(#wv{uid[0]})"/>'
            f'<polygon points="350,8 512,78 466,214 398,180" fill="#000" opacity=".07"/>'
            f'<rect x="122" y="498" width="276" height="24" fill="{trim}"/><polygon points="205,40 315,40 300,62 220,62" fill="{trim}"/>'
            f'<text x="260" y="{300 + fs * 0.32:.0f}" text-anchor="middle" font-family="League Gothic" font-size="{fs:.0f}" fill="{ink}" letter-spacing="2">{name}</text></svg>')


def photo(w): return f'<div class="ph" style="width:{w}px;height:{w * PH_AR:.0f}px"><img src="assets/img/kane.jpg" style="width:{w}px;height:{w * PH_AR:.0f}px"><div class="tape" style="left:{w * 0.5 - 90:.0f}px"></div></div>'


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
def PH(w, cx, cy, t, rot=-2, big=False): return land(el(photo(w), cx, cy, rot), t, 'pop', 0.45, big)
def fade(p, t, d=0.2): js.append(f'tl.to("#{p["id"]}",{{opacity:0,duration:{d}}},{t:.3f});')
def tilt(p, t, r=-24, y=46): js.append(f'tl.to("#{p["id"]}",{{rotation:{r},y:{y},duration:0.5,ease:"bounce.out",overwrite:"auto"}},{t:.3f});')


def strike(cx, cy, w, t, rot=-5):
    p = el('<div class="strike"></div>', cx, cy, rot, w=w)
    js.append(f'tl.set("#{p["id"]}",{{opacity:1}},{t:.3f});tl.fromTo("#{p["id"]}",{{scaleX:0}},{{scaleX:1,duration:0.18,ease:"power2.out",immediateRender:false}},{t:.3f});'); sfx('whoosh', t - 0.05, 0.4)


# Layout: every word sits inside the shared 9:16 safe area (y 288-1248, x 90-990); captions are the bottom of that band (y 1128-1250).
# Below it only decoration: ghost numerals, newspaper scraps, shirt hems.
# ================================================================== 1 HOOK: "Tottenham said no to Man City's reported £100m for Harry Kane."
scene('h', 'split', 'none', ghost='', cam='hook', foot=('spurs', 'city'))
tno = on('h', 'no') + 0.02
if PHOTO: PH(PHW, 540, PHY, 0.0, -2)
else: SH('spurs', 'KANE', 540, 930, 0.0, 1.75, -3)
CR('spurs', 220, 148, 900, 0.0, -7); CR('city', 220, 932, 900, 0.0, 7)
C('HARRY KANE', 160, 'ink', 540, 700, 0.0, 1.5)
C('£100m', 220, 'yel', 385, 440, 0.0, -3, glow=True)
N('REPORTED OFFER · JUNE 2021', 385, 580, 0.0)
land(el(stamp('NO', 230, '#ff3030'), 800, 455, -10), tno, 'pop', 0.4, big=True); hitstop(tno + 0.08, '#ff3b3b')
scraps(800, 455, tno + 0.1, [CREAM, YEL, RED], 20)

# ================================================================== 2 SET-UP: "Summer 2021. England's captain has told Spurs he wants to leave."
scene('s1', 'navy', 'cool', ghost='2021', cam='out')
C('SUMMER 2021', 160, 'yel', 520, 425, st('s1') + 0.02, -2, big=True)
sk = SH('spurs', 'KANE', 330, 810, on('s1', 'England'), 1.0, -4)
N("ENGLAND'S CAPTAIN", 330, 548, on('s1', 'captain'))
CR('spurs', 230, 830, 700, on('s1', 'Spurs'), 6)
C('WANTS TO LEAVE', 150, 'red', 610, 1010, on('s1', 'wants'), -2, big=True, maxw=860); tilt(sk, on('s1', 'wants', 0.12), -13, 18)

# ================================================================== 3 REFUSAL: "Reports say chairman Daniel Levy won't even negotiate."
scene('s2', 'navy', 'red', ghost='NO', cam='in')
land(el(chip('£100m', 250, 'yel', True), 540, 760, 2), st('s2'), 'pop', 0.3)
C('DANIEL LEVY', 180, 'ink', 540, 400, on('s2', 'chairman'), -2, big=True, maxw=880)
N('TOTTENHAM CHAIRMAN', 540, 542, on('s2', 'chairman', 0.2))
tn = on('s2', "won't")
strike(540, 760, 620, tn)
land(el(stamp("WON'T NEGOTIATE", 150, '#ff3030'), 540, 948, -4), tn + 0.16, 'pop', 0.4, big=True)
N('AS REPORTED: BBC SPORT, SKY SPORTS · 25 AUG 2021', 540, 1092, st('s2') + 0.25)

# ================================================================== 4 MONEY: "That August, City pay a reported £100m for Jack Grealish."
scene('s3', 'sky', 'money', ghost='2021', cam='out', foot=('city',))
C('AUGUST 2021', 140, 'yel', 520, 410, st('s3') + 0.02, -2)
CR('city', 220, 160, 650, on('s3', 'City'), -5)
feeboard(660, 650, 0.8, 'REPORTED FEE', '£ ?', '£100m', on('s3', 'City', 0.1), on('s3', '£100m'), 'yel', big=False)
SH('city', 'GREALISH', 290, 935, on('s3', 'for Jack'), 0.78, -4, big=True)
N('FROM ASTON VILLA', 720, 880, on('s3', 'for Jack', 0.2))
C('BRITISH RECORD', 130, 'red', 735, 1020, on('s3', 'Grealish', 0.1), 2, maxw=500)

# ================================================================== 5 QUOTE: "And Kane says: “I will be staying at Tottenham this summer.”"
scene('s4', 'navy', 'cool', ghost='”', cam='in')
C('25 AUG 2021', 120, 'yel', 370, 385, st('s4') + 0.02, -2)
CR('spurs', 200, 850, 420, st('s4') + 0.1, 6)
C('HARRY KANE', 130, 'ink', 420, 540, on('s4', 'Kane'), 2)
C('“I WILL BE STAYING', 130, 'ink', 540, 700, on('s4', '“I'), -1.5, maxw=880)
C('AT TOTTENHAM', 170, 'ink', 540, 868, on('s4', 'at Tottenham'), 1.5, big=True, maxw=880)
C('THIS SUMMER.”', 130, 'yel', 540, 1035, on('s4', 'this'), -2, maxw=880)

# ================================================================== 6 TURN: "Here's the twist."
scene('tw', 'red', 'warm', ghost='?', cam='in', lead=0.1, foot=())
sfx('riser', st('tw') - 2.5, 0.26)
C("HERE'S", 260, 'ink', 540, 520, st('tw') + 0.02, -3)
C('THE TWIST', 330, 'yel', 540, 850, on('tw', 'the'), 2, big=True, glow=True, maxw=880); hitstop(on('tw', 'the') + 0.08)
scraps(540, 850, on('tw', 'the') + 0.1, [CREAM, YEL, INK], 18)

# ================================================================== 7 SALE: "Two years later, Spurs sell him anyway."
scene('t1', 'red', 'warm', ghost='2023', cam='out')
C('2 YEARS LATER', 180, 'ink', 540, 420, st('t1') + 0.02, -2, big=True, maxw=880)
ln = el('<div class="tline"></div>', 540, 575, 0, w=660); js.append(f'tl.set("#{ln["id"]}",{{opacity:1}},{st("t1") + 0.1:.3f});')
for lab, x in (('2021', 210), ('2023', 870)):
    p = el(f'<div class="tick">{lab}</div>', x, 640, 0); js.append(f'tl.set("#{p["id"]}",{{opacity:1}},{st("t1") + 0.1:.3f});')
m = el('<div class="mark"></div>', 210, 575, 0); js.append(f'tl.set("#{m["id"]}",{{opacity:1}},{st("t1") + 0.1:.3f});')
js.append(f'tl.to("#{m["id"]}",{{x:660,duration:0.7,ease:"back.inOut(1.6)"}},{st("t1") + 0.25:.3f});'); sfx('whoosh', st('t1') + 0.3, 0.3); sfx('pop', st('t1') + 0.95, 0.5)
sk = SH('spurs', 'KANE', 320, 905, on('t1', 'Spurs'), 0.8, -3)
ts = on('t1', 'sell')
C('SPURS SELL', 200, 'blk', 700, 1020, ts, 2, big=True, maxw=540); tilt(sk, ts + 0.1, 15, 26)

# ================================================================== 8 PAYOFF: "To Bayern Munich. For a reported €100m up front."
scene('t2', 'dark', 'cold', ghost='2023', cam='in', foot=())
C('BAYERN MUNICH', 170, 'bay', 520, 395, st('t2') + 0.02, -2, big=True, maxw=880)
te = on('t2', '€100m')
sfx('riser', te - 2.0, 0.2)
feeboard(540, 725, 1.04, 'REPORTED INITIAL FEE', '€ ?', '€100m', on('t2', 'For'), te, 'yel'); hitstop(te + 0.08, '#ff3b3b')
scraps(540, 725, te + 0.12, [CREAM, YEL, BAY], 24)
N('REPORTED · 12 AUG 2023 · ABOUT £86m + ADD-ONS', 540, 1090, te + 0.55)
C('UP FRONT', 110, 'ink', 290, 985, on('t2', 'up front'), 2)
C('2021: £100m · NO', 84, 'red', 720, 990, on('t2', 'up front', 0.3), -2)

# ================================================================== 9 AFTERMATH: "He leaves as Tottenham's record scorer. 280 goals."
scene('t4', 'cream', 'none', ghost='280', cam='out')
if PHOTO: PH(PHW4, 540, 700, st('t4') + 0.02, 2)
else: SH('spurs', 'KANE', 540, 715, st('t4') + 0.02, 0.95, -3)
C("TOTTENHAM'S RECORD SCORER", 120, 'navy', 530, 400, on('t4', "Tottenham's"), -1.5, big=True, maxw=880)
tc = on('t4', '280')
cn = el(f'<div class="chip" style="font-size:200px;background-color:{YEL};color:{INK}"><span id="cnt">0</span> GOALS</div>', 540, 995, 2); land(cn, tc, 'typing', 0.4, big=True)
js.append(f'var cv={{v:0}};tl.to(cv,{{v:280,duration:0.9,ease:"power2.out",onUpdate:function(){{document.getElementById("cnt").textContent=Math.round(cv.v)}}}},{tc + 0.1:.3f});')
sfx('pop', tc + 1.0, 0.6)

# ================================================================== 10 SHARE: "Send this to a Spurs fan."
scene('cta', 'tils', 'none', cam='in', foot=('city', 'spurs'))
t = st('cta')
CR('city', 215, 310, 530, t + 0.02, -5); CR('spurs', 215, 770, 530, t + 0.08, 5)
C('SEND THIS TO A', 140, 'ink', 540, 722, t + 0.1, -1.5)
C('SPURS FAN', 205, 'navy', 540, 925, on('cta', 'Spurs'), 2, big=True, glow=True, maxw=880)
N('MAN CITY v TOTTENHAM · SUNDAY 3 JAN 2027', 510, 1070, t + 0.45)
CRED = ['SOURCES: BBC SPORT · THE GUARDIAN · SKY SPORTS',
        'PHOTO: BRAD TUTTEROW · CC BY 2.0 · CROPPED' if PHOTO else 'NO PHOTOS · SYNTHETIC VOICE',
        'NOT AFFILIATED · CRESTS FOR IDENTIFICATION ONLY']
for k, txt in enumerate(CRED):
    p = el(f'<div class="cred">{txt}</div>', 520, 318 + 38 * k, 0); js.append(f'tl.set("#{p["id"]}",{{opacity:1}},{t + 0.2:.3f});')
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
    cap_html.append(f'<div class="cap" id="c{n}" data-layout-allow-overlap data-layout-allow-occlusion><span>{words}</span></div>')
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
    #root .ph{{position:relative;box-shadow:-5px -4px 0 rgba(255,255,255,.55)}}
    #root .ph img{{display:block}}
    #root .tape{{position:absolute;top:-26px;width:180px;height:52px;background:rgba(242,194,0,.82)}}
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
json.dump(dict(END=END, ev=ev, photo=PHOTO, scenes=[(c['id'], c['k0'], round(c['t0'], 3), round(c['t1'], 3), c['bg']) for c in scenes], caps=cap_t,
               marks=dict(no=round(tno, 3), twist=round(st('tw'), 3), euro=round(te, 3)),
               lines=[(d['key'], d['start'], round(d['start'] + d['dur'], 3), d['show']) for d in S]), open('events.json', 'w'), ensure_ascii=False)
print('END', END, 'photo', PHOTO, 'scenes', len(scenes), 'elements', uid[0], 'tweens', len(js), 'sfx', len(ev), 'captions', len(flat))
for t, c in cap_t: print(f'  {t:5.2f}  {c}')
print('marks: NO', round(tno, 2), 'twist', round(st('tw'), 2), f'({st("tw") / END:.0%})', '€100m', round(te, 2))
