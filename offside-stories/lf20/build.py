"""LF-20 "Man City v Tottenham: four stories behind the fixture" (16:9, 1920x1080, 30 fps).
Paper-collage kit rewritten for 16:9: every scene is a .clip with three parallax layers (colour field 0.3x, paper 1x, stickers 1.6x),
a grade layer, and labels that land with stretch/squash and a sound. Cue times come from vo/script.json (gen_vo.py).
Facts: FACTS.md only. Type, numbers, paper shapes, drawn shirts and the two club crests (identification only). No photo, no footage.
Writes index.html, compositions/film.html, assets/audio/vo.wav, vo/times.json and events.json (sound events for mix.py)."""
import json, os, re, random, difflib
import numpy as np, soundfile as sf

S = json.load(open('vo/script.json'))
K = {d['key']: i for i, d in enumerate(S)}
HOLD = 1.6
END = round(S[-1]['start'] + S[-1]['dur'] + HOLD, 2)
sr = 24000; vo = np.zeros(int(END * sr))
for i, x in enumerate(S):
    a, _ = sf.read(f'vo/p{i:03d}.wav'); k = int(x['start'] * sr); vo[k:k + len(a)] = a
os.makedirs('assets/audio', exist_ok=True); sf.write('assets/audio/vo.wav', vo, sr)
random.seed(20)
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
INK, CREAM, YEL, RED, NAVY, SKY, GRN, BLK = '#1f1c1a', '#F1ECE0', '#F2C200', '#D42A2A', '#132257', '#6CABDD', '#0a7a3e', '#141210'
STY = {'ink': (CREAM, INK), 'yel': (YEL, INK), 'red': (RED, CREAM), 'blk': (BLK, CREAM), 'navy': (NAVY, CREAM), 'sky': (SKY, '#0d1b3a'), 'grn': (GRN, CREAM)}
TINT = {'none': 'rgba(0,0,0,0)', 'cool': 'rgba(30,70,160,.13)', 'warm': 'rgba(255,170,40,.10)', 'red': 'rgba(200,20,20,.13)', 'cold': 'rgba(0,170,200,.10)',
        'money': 'rgba(40,120,70,.10)', 'bright': 'rgba(255,255,255,.05)'}


def nid(p='e'):
    uid[0] += 1; return f'{p}{uid[0]}'


def sfx(name, t, vol): ev.append((name, round(max(0, t), 3), vol))


def scene(k0, k1, bg, tint='none', ghost='', cam='in', lead=0.14):
    """a scene covering spoken lines k0..k1; cut `lead` seconds before the first word"""
    t0 = 0.0 if K[k0] == 0 else st(k0) - lead
    if scenes: scenes[-1]['t1'] = t0
    c = dict(id=f's{len(scenes)}', t0=t0, t1=END, bg=bg, tint=tint, ghost=ghost, fg=[], mid=[], cam=cam, k0=k0)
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


TL = [('2004', 0), ('2017', 1), ('2019', 2), ('2021', 3), ('SUN', 4)]
TX = lambda k: 360 + 300 * k


def chapter(key, num, year, title, bg, tint, frm, to, sty='red'):
    c = scene(key, key, bg, tint, ghost=year, cam='out', lead=0.3)
    t = c['t0']; sfx('whoosh-cinematic', t - 0.1, 0.4)
    js.append(f'tl.fromTo("#wipe",{{xPercent:-130}},{{xPercent:130,duration:0.7,ease:"power2.inOut",immediateRender:false}},{t - 0.32:.3f});')
    C(f'STORY {num}', 150, 'yel', 520, 250, t + 0.12, -3, big=True)
    C(year, 300, 'ink', 560, 500, t + 0.3, 2, glow=False)
    C(title, 150, sty, 1330, 380, on(key, S[K[key]]['show'].split('. ')[1][:12]), -2, big=True)
    ln = el('<div class="tline"></div>', 960, 760, 0, w=1320); js.append(f'tl.set("#{ln["id"]}",{{opacity:1}},{t + 0.1:.3f});')
    for lab, k in TL:
        p = el(f'<div class="tick{" tk-on" if lab == year else ""}">{lab if lab != "SUN" else "SUNDAY"}</div>', TX(k), 800, 0)
        js.append(f'tl.set("#{p["id"]}",{{opacity:1}},{t + 0.1:.3f});')
    m = el('<div class="mark"></div>', TX(frm), 760, 0); js.append(f'tl.set("#{m["id"]}",{{opacity:1}},{t + 0.1:.3f});')
    js.append(f'tl.to("#{m["id"]}",{{x:{TX(to) - TX(frm)},duration:0.8,ease:"back.inOut(1.6)"}},{t + 0.5:.3f});'); sfx('whoosh', t + 0.6, 0.3); sfx('pop', t + 1.25, 0.5)
    hud.append((t, f'STORY {num} · {year}'))


hud = []

# ================================================================== COLD OPEN
# S1 o1: "Tottenham are 3-0 up at half-time. Man City are down to 10 men. And City win."
scene('o1', 'o1', 'split', 'none', cam='in')
CR('spurs', 330, 210, 420, 0.0, -5); CR('city', 330, 1710, 420, 0.0, 5)
B = board(960, 430, 1.0, 'TOTTENHAM', 'MAN CITY', '3', '0', 0.0)
ht = C('HALF-TIME', 130, 'yel', 960, 150, 0.0, -2)
t10 = on('o1', 'Man City'); tw = on('o1', 'And City', 0.25)
C('MAN CITY: 10 MEN', 130, 'red', 700, 730, on('o1', 'down'), 2, big=True)
flip(B, 'R', '4', tw, 'grn', big=True); hitstop(tw + 0.08)
fade(ht, tw, 0.1); C('FULL TIME', 130, 'ink', 960, 150, tw + 0.1, 2)
C('CITY WIN', 170, 'grn', 1400, 720, tw + 0.2, -6, big=True, glow=True); confetti(1400, 700, tw + 0.25, [SKY, CREAM, YEL])
N('FA CUP REPLAY · 4 FEB 2004', 960, 660, 0.9)

# S2 o2: "15 years later, City score in stoppage time to knock Spurs out of Europe. Then the goal is ruled out."
scene('o2', 'o2', 'dark', 'cold', ghost='2019')
C('15 YEARS LATER', 150, 'yel', 620, 190, st('o2') + 0.02, -2, big=True)
sh = SH('city', 'STERLING', 430, 540, on('o2', 'City score'), 0.78)
C('STOPPAGE TIME', 110, 'ink', 1280, 250, on('o2', 'stoppage'), 2)
g = C('CITY SCORE', 190, 'sky', 1280, 480, on('o2', 'City score', 0.2), -2, big=True)
tr = on('o2', 'ruled out')
sfx('riser', tr - 2.2, 0.25)
land(el(stamp('RULED OUT', 210, RED), 1280, 500, -9), tr, 'pop', 0.4, big=True); hitstop(tr + 0.08, '#ff3b3b'); tilt(sh, tr + 0.1, -16, 30)
N('CHAMPIONS LEAGUE QUARTER-FINAL · 17 APR 2019', 1280, 720, on('o2', 'knock'))

# S3 o3-o4: title
scene('o3', 'o4', 'tils', 'none', cam='out')
t = st('o3')
CR('city', 360, 230, 440, t + 0.02, -5, big=True); CR('spurs', 360, 1690, 440, on('o3', 'Tottenham'), 5, big=True)
C('MAN CITY v TOTTENHAM', 140, 'ink', 960, 170, t + 0.1, -1.5)
C('FOUR STORIES', 230, 'yel', 960, 420, on('o3', 'Four'), 2, big=True, glow=True)
C('BEHIND THE FIXTURE', 120, 'blk', 960, 640, on('o3', 'behind'), -2)
C('THIS SUNDAY', 120, 'red', 960, 790, on('o4', 'this Sunday'), 2, big=True)

# ================================================================== STORY 1: 2004
chapter('t1', 1, '2004', 'THE COMEBACK', 'navy', 'cool', 0, 0, 'sky')

scene('a1', 'a1', 'navy', 'cool', ghost='2004')
C('4 FEB 2004', 190, 'yel', 620, 240, on('a1', 'The 4th'), -2, big=True)
C('FA CUP', 180, 'blk', 1300, 260, on('a1', 'An FA'), 2)
C('REPLAY', 130, 'ink', 1330, 450, on('a1', 'replay'), -2)
C('WHITE HART LANE', 150, 'ink', 1010, 690, on('a1', 'White'), 1.5, big=True)
CR('spurs', 260, 330, 560, on('a1', 'White', 0.15), -6)
N('FIRST GAME, 25 JAN: MAN CITY 1-1 TOTTENHAM', 700, 430, on('a1', 'replay', 0.3))

scene('a2', 'a2', 'navy', 'cool', ghost='3-0')
B = board(960, 330, 0.9, 'TOTTENHAM', 'MAN CITY', '0', '0', st('a2'))
for k, (txt, key, cx, cy) in enumerate([("KING 2'", 'King', 400, 630), ('KEANE', 'Keane', 960, 640), ('ZIEGE · FREE KICK', 'Ziege', 1500, 630)]):
    tt = on('a2', key); C(txt, 110, 'ink' if k != 1 else 'yel', cx, cy, tt, [-3, 2, -2][k]); flip(B, 'L', str(k + 1), tt + 0.35, 'ink')
C('HALF-TIME: 3-0 SPURS', 90, 'blk', 960, 790, on('a2', '3-0'), -1)

scene('a3', 'a3', 'navy', 'red', ghost='2004')
sa = SH('city', 'ANELKA', 440, 480, st('a3'), 0.85, -3)
C("CITY'S TOP SCORER", 110, 'ink', 1260, 240, on('a3', 'top'), -2)
C('OFF INJURED', 200, 'red', 1260, 480, on('a3', 'gone off'), 2, big=True); tilt(sa, on('a3', 'gone off', 0.05))
N('FIRST HALF · REPLACED BY JON MACKEN', 1260, 690, on('a3', 'injured'))

scene('a4', 'a4', 'navy', 'red', ghost='45')
sb_ = SH('city', 'BARTON', 400, 500, on('a4', 'Joey'), 0.8, 3)
C('HALF-TIME WHISTLE', 110, 'yel', 620, 170, on('a4', 'on the half'), -2)
land(el(card('#FFD400'), 860, 470, -10), on('a4', 'Joey', 0.25), 'pop', 0.5)
land(el(card('#FFD400'), 980, 490, 6), on('a4', 'Joey', 0.45), 'pop', 0.5)
tso = on('a4', 'sent off')
land(el(card('#E0202A'), 1180, 450, 10), tso - 0.05, 'pop', 0.5, big=True)
C('SENT OFF', 210, 'red', 1490, 520, tso + 0.12, -4, big=True, glow=True); tilt(sb_, tso + 0.2, -14, 24)
N('REPORTED: SECOND YELLOW CARD, FOR DISSENT', 1200, 770, on('a4', 'reported'))

scene('a5', 'a5', 'navy', 'red', ghost='2004', cam='out')
C('3-0 DOWN', 210, 'ink', 450, 300, on('a5', '3-0'), -3, big=True)
C('10 MEN', 210, 'red', 1460, 330, on('a5', 'with 10'), 3, big=True)
C('AWAY FROM HOME', 150, 'yel', 960, 640, on('a5', 'away'), -1.5)
CR('city', 230, 960, 310, st('a5'), 0)

scene('a6', 'a6', 'navy', 'cool', ghost='?')
C('KEVIN KEEGAN', 170, 'ink', 560, 200, on('a6', 'Kevin'), -2, big=True)
N('MAN CITY MANAGER · TO HIS COACH', 560, 340, on('a6', 'turns'))
C("“WHERE'S THE NEAREST", 140, 'ink', 1020, 510, on('a6', 'Where'), 1.5)
C('JOB CENTRE?”', 200, 'red', 1180, 700, on('a6', 'job'), -2, big=True)
N('AS REPORTED BY THE GUARDIAN, 5 FEB 2004', 470, 690, on('a6', 'Where', 0.4))

scene('a7', 'a9', 'navy', 'bright', ghost='')
B = board(960, 350, 0.9, 'TOTTENHAM', 'MAN CITY', '3', '0', st('a7'))
C('SECOND HALF', 100, 'yel', 960, 110, st('a7') + 0.1, -1.5)
C("DISTIN 48'", 110, 'sky', 400, 660, on('a7', 'Distin'), -3); flip(B, 'R', '1', on('a7', '3-1'))
C('BOSVELT', 110, 'sky', 940, 690, st('a8') + 0.03, 2); flip(B, 'R', '2', on('a8', '3-2'))
C("WRIGHT-PHILLIPS 80'", 90, 'sky', 1480, 660, st('a9') + 0.03, -2); flip(B, 'R', '3', on('a9', '3-3'), big=True)
N('CITY STILL HAVE 10 MEN', 960, 810, on('a7', 'Distin', 0.4))

scene('a10', 'a11', 'sky', 'warm', ghost='90+')
C('STOPPAGE TIME', 130, 'blk', 520, 170, on('a10', 'stoppage'), -2)
SH('city', 'MACKEN', 420, 520, on('a10', 'Jon'), 0.82, -3, big=True)
N('ON FOR ANELKA', 420, 775, on('a10', 'replaced'))
B = board(1330, 500, 0.72, 'TOTTENHAM', 'MAN CITY', '3', '3', st('a10') + 0.15, 'pop')
th = on('a10', 'heads')
bl = el('<div class="ball"></div>', 1030, 250, 0); js.append(f'tl.set("#{bl["id"]}",{{opacity:1}},{th:.3f});')
js.append(f'tl.fromTo("#{bl["id"]}",{{x:900,y:-420,rotation:-500,scaleX:1.3,scaleY:0.8}},{{x:0,y:0,rotation:0,scaleX:1,scaleY:1,duration:0.4,ease:"power2.in",immediateRender:false}},{th:.3f});')
sfx('whoosh', th, 0.35)
C('HEADER', 150, 'red', 1250, 200, th + 0.38, 3, big=True)
sfx('riser', st('a11') - 2.6, 0.22)
t4 = on('a11', '4-3') + 0.1
flip(B, 'R', '4', t4, 'grn', big=True); hitstop(t4 + 0.08); confetti(1330, 480, t4 + 0.12, [SKY, CREAM, YEL], 28)
C('WITH 10 MEN', 130, 'red', 1330, 775, on('a11', 'With'), -2, big=True)
N('FULL TIME: TOTTENHAM 3-4 MAN CITY', 1330, 672, t4 + 0.5)

# ================================================================== STORY 2: 2019
chapter('t2', 2, '2019', 'THE SCREEN', 'sky', 'warm', 0, 2, 'blk')

scene('b1', 'b2', 'sky', 'warm', ghost='2019')
C('17 APR 2019', 150, 'yel', 430, 230, on('b1', 'The 17th'), -2, big=True)
C('CHAMPIONS LEAGUE', 120, 'blk', 1180, 215, on('b1', 'Champions'), 1.5)
C('QUARTER-FINAL · 2ND LEG', 100, 'ink', 1230, 380, on('b1', 'quarter'), -1.5)
C('ETIHAD STADIUM', 120, 'ink', 430, 440, on('b1', 'Etihad'), 2)
C('FIRST LEG: SPURS 1-0', 110, 'navy', 480, 680, on('b2', 'Spurs'), -2, big=True)
C('CITY: CHASING 4 TROPHIES', 90, 'yel', 1380, 690, on('b2', 'chasing'), 2)

scene('b3', 'b3', 'sky', 'warm', ghost="11'")
B = board(960, 320, 0.9, 'MAN CITY', 'TOTTENHAM', '0', '0', st('b3'))
tg = [on('b3', 'Sterling'), on('b3', 'Son'), on('b3', 'twice'), on('b3', 'Bernardo')]
for k, (txt, sty_, cx, side, d) in enumerate([("STERLING 4'", 'sky', 300, 'L', '1'), ("SON 7'", 'navy', 740, 'R', '1'), ("SON 10'", 'navy', 1140, 'R', '2'), ("B. SILVA 11'", 'sky', 1600, 'L', '2')]):
    C(txt, 100, sty_ if sty_ != 'sky' else 'ink', cx, 630 + (20 if k % 2 else 0), tg[k], [-3, 2, -2, 3][k]); flip(B, side, d, tg[k] + 0.3)
C('4 GOALS IN 11 MINUTES', 110, 'yel', 960, 775, on('b3', 'Four goals'), -1.5, big=True)

scene('b4', 'b4', 'sky', 'warm', ghost='4-2', cam='out')
B = board(960, 320, 0.9, 'MAN CITY', 'TOTTENHAM', '2', '2', st('b4'), 'pop')
C("STERLING 21'", 110, 'ink', 420, 630, on('b4', 'Sterling'), -3); flip(B, 'L', '3', on('b4', 'Sterling', 0.35))
C("AGUERO 59'", 110, 'ink', 1500, 630, on('b4', 'Aguero'), 3); flip(B, 'L', '4', on('b4', 'Aguero', 0.35), big=True)
C('AGGREGATE: CITY 4-3', 120, 'yel', 960, 780, on('b4', '4-3 overall'), -1.5, big=True)
N('ON THE NIGHT: 4-2', 960, 560, on('b4', '4-2'))

scene('b5', 'b6', 'dark', 'cold', ghost='VAR')
C('SPURS CORNER', 100, 'ink', 420, 160, on('b5', 'Spurs corner'), -2)
SH('spurs', 'LLORENTE', 400, 470, on('b5', 'Fernando'), 0.72, 3, big=True)
mo = monitor(1270, 400, on('b5', 'The referee'))
q = C('HANDBALL?', 170, 'ink', 1270, 400, on('b5', 'checks'), -2)
tg_ = on('b5', 'gives'); sfx('riser', tg_ - 1.8, 0.2)
fade(q, tg_ - 0.05, 0.08); land(el(stamp('GOAL GIVEN', 170, '#3ddc84'), 1270, 400, -7), tg_, 'pop', 0.4, big=True)
N("LLORENTE 73'", 400, 690, on('b5', 'Fernando', 0.4))
C('4-3 ON THE NIGHT', 72, 'ink', 330, 790, on('b6', '4-3'), -1.5)
C('4-4 ON AGGREGATE', 72, 'yel', 880, 790, on('b6', '4-4'), 1.5, big=True)
C('SPURS AHEAD: AWAY GOALS', 68, 'navy', 1490, 790, on('b6', 'Spurs are'), -1)

scene('b7', 'b8', 'dark', 'cold', ghost='90+')
C('STOPPAGE TIME', 120, 'yel', 450, 170, st('b7') + 0.03, -2, big=True)
ss = SH('city', 'STERLING', 420, 510, on('b7', 'Sterling'), 0.8, -3)
gg = C('GOAL!', 260, 'sky', 1270, 380, on('b7', 'scores'), -3, big=True, glow=True); confetti(1270, 380, on('b7', 'celebrate'), [SKY, CREAM], 26)
thru = C('CITY THINK THEY ARE THROUGH', 84, 'ink', 1270, 640, on('b7', 'They think'), 1.5)
tb = st('b8')
fade(gg, tb + 0.05, 0.15); fade(thru, tb + 0.05, 0.15); mo = monitor(1270, 400, tb + 0.1)
q = C('OFFSIDE?', 180, 'ink', 1270, 400, on('b8', 'checks'), -2)
N('AGUERO, IN THE BUILD-UP', 1270, 760, on('b8', 'Aguero'))
tn = on('b8', 'No goal'); sfx('riser', tn - 2.4, 0.28)
fade(q, tn - 0.05, 0.08); land(el(stamp('NO GOAL', 250, '#ff4848'), 1270, 400, -8), tn, 'pop', 0.4, big=True); hitstop(tn + 0.08, '#ff3b3b'); tilt(ss, tn + 0.15, -18, 36)

scene('b9', 'b9', 'tils', 'bright', ghost='', cam='out')
B = board(960, 310, 0.9, 'MAN CITY', 'TOTTENHAM', '4', '3', st('b9'))
N('FULL TIME · 17 APR 2019', 960, 90, st('b9') + 0.3)
C('AGGREGATE 4-4', 120, 'yel', 500, 620, on('b9', 'Tottenham'), -2)
C('SPURS GO THROUGH', 150, 'navy', 1300, 610, on('b9', 'go through'), 2, big=True); confetti(1300, 600, on('b9', 'go through', 0.1), [NAVY, CREAM, CREAM], 24)
N('ON AWAY GOALS', 500, 730, on('b9', 'go through', 0.3))
C('FIRST CHAMPIONS LEAGUE SEMI-FINAL', 90, 'ink', 960, 800, on('b9', 'their first'), -1)

# ================================================================== STORY 3: 2021
chapter('t3', 3, '2021', 'THE NO', 'navy', 'money', 2, 3, 'red')

scene('k1', 'k2', 'navy', 'money', ghost='2021')
SH('spurs', 'KANE', 400, 490, st('k1') + 0.05, 0.86, -3, big=True)
C('SUMMER 2021', 130, 'yel', 1080, 170, on('k1', 'Summer'), -2)
C('WANTS TO LEAVE', 120, 'ink', 1080, 340, on('k1', 'wants'), 2)
N("ENGLAND'S CAPTAIN", 400, 790, on('k1', 'England'))
CR('city', 260, 1660, 300, on('k2', 'Man City'), 6, big=True)
C('£100m', 260, 'yel', 1160, 600, on('k2', '£100'), -3, big=True, glow=True)
N('REPORTED OFFER · JUNE 2021', 1160, 790, on('k2', 'reported'))

scene('k3', 'k3', 'navy', 'money', ghost='NO')
C('DANIEL LEVY', 150, 'ink', 520, 200, on('k3', 'Daniel'), -2)
N('TOTTENHAM CHAIRMAN', 520, 330, on('k3', 'chairman'))
land(el(chip('£100m', 250, 'yel'), 1150, 400, 2), st('k3'), 'pop', 0.3)
tno = on('k3', 'says no', 0.2)
land(el(stamp('NO', 250, '#ff3030'), 1570, 540, -14), tno, 'pop', 0.4, big=True); hitstop(tno + 0.08, '#ff3b3b')
C('WOULD NOT NEGOTIATE', 110, 'ink', 640, 620, on('k3', 'would not'), 1.5)
N('AS REPORTED BY BBC SPORT AND SKY SPORTS, 25 AUG 2021', 700, 780, on('k3', 'Reports'))

scene('k4', 'k4', 'sky', 'money', ghost='£')
C('AUGUST 2021', 110, 'yel', 1080, 180, on('k4', 'In August'), -2)
C('£100m', 260, 'ink', 1260, 410, on('k4', '£100'), 2, big=True)
C('BRITISH RECORD', 120, 'red', 1260, 640, on('k4', 'British'), -2)
SH('city', 'GREALISH', 420, 490, on('k4', 'On Jack'), 0.85, -3, big=True)
N('REPORTED FEE · FROM ASTON VILLA', 1260, 780, on('k4', 'anyway'))

scene('k5', 'k5', 'navy', 'cool', ghost='“')
C('25 AUG 2021', 130, 'yel', 500, 170, on('k5', 'on the 25th'), -2)
C('HARRY KANE', 130, 'ink', 1200, 190, on('k5', 'Kane'), 2)
CR('spurs', 250, 250, 560, on('k5', 'Kane', 0.2), -5)
C('“I WILL BE STAYING', 150, 'ink', 1020, 400, on('k5', 'I will'), -1.5)
C('AT TOTTENHAM', 170, 'ink', 940, 590, on('k5', 'at Tottenham'), 1.5, big=True)
C('THIS SUMMER.”', 150, 'yel', 1300, 760, on('k5', 'this summer'), -2)

scene('k6', 'k7', 'red', 'warm', ghost='2023')
C('2 YEARS LATER', 130, 'ink', 500, 170, on('k6', 'Two years'), -2, big=True)
mn = C('MANCHESTER', 150, 'ink', 560, 400, on('k6', 'Not for'), 2)
stl = el('<div class="strike"></div>', 560, 400, -4, w=640); tq = on('k6', 'Manchester')
js.append(f'tl.set("#{stl["id"]}",{{opacity:1}},{tq:.3f});tl.fromTo("#{stl["id"]}",{{scaleX:0}},{{scaleX:1,duration:0.18,ease:"power2.out",immediateRender:false}},{tq:.3f});'); sfx('whoosh', tq - 0.05, 0.4)
C('MUNICH', 240, 'blk', 1330, 400, on('k6', 'For Munich', 0.1), -3, big=True, glow=True)
C('€100m UP FRONT', 120, 'yel', 560, 640, on('k7', '100 million'), -2, big=True)
N('REPORTED · BAYERN MUNICH, AUGUST 2023', 560, 780, on('k7', 'up front'))
tc = on('k7', 'all-time')
cn = el(f'<div class="chip" style="font-size:170px;background-color:{CREAM};color:{INK}"><span id="cnt">0</span> GOALS</div>', 1340, 640, 2); land(cn, tc, 'typing', 0.4, big=True)
js.append(f'var cv={{v:0}};tl.to(cv,{{v:280,duration:1.1,ease:"power2.out",onUpdate:function(){{document.getElementById("cnt").textContent=Math.round(cv.v)}}}},{tc + 0.1:.3f});')
sfx('pop', tc + 1.2, 0.6)
N("TOTTENHAM'S ALL-TIME TOP SCORER", 1340, 800, tc + 0.5)

# ================================================================== STORY 4: 2017
chapter('t4', 4, '2017', 'THE YES', 'sky', 'bright', 3, 1, 'grn')

scene('w1', 'w2', 'split', 'bright', ghost='2017')
C('JULY 2017', 130, 'yel', 960, 170, on('w1', 'July'), -2)
ws = SH('spurs', 'WALKER', 380, 500, on('w1', 'Kyle'), 0.82, -3, big=True)
wc = el(shirt('city', 'WALKER', 0.82), 380, 500, -3)
tsg = on('w1', 'signs')
js.append(f'tl.to("#{ws["id"]}",{{x:1160,rotation:4,duration:0.7,ease:"back.inOut(1.4)"}},{tsg:.3f});tl.set("#{ws["id"]}",{{opacity:0}},{tsg + 0.36:.3f});')
js.append(f'tl.set("#{wc["id"]}",{{opacity:1}},{tsg + 0.36:.3f});tl.fromTo("#{wc["id"]}",{{x:0}},{{x:1160,rotation:4,duration:0.7,ease:"back.inOut(1.4)",immediateRender:false}},{tsg:.3f});')
sfx('whoosh-cinematic', tsg - 0.05, 0.4); sfx('impact-bass-1', tsg + 0.7, 0.5)
N('TOTTENHAM', 380, 800, on('w1', 'Tottenham')); N('MAN CITY', 1540, 800, tsg + 0.7)
C('FIVE-YEAR DEAL', 100, 'ink', 960, 330, on('w1', 'five'), 2)
C('AROUND £50m', 170, 'ink', 850, 560, on('w2', 'around'), -2, big=True, glow=True)
N('REPORTED FEE', 850, 710, on('w2', 'reported'))

scene('w3', 'w3', 'sky', 'bright', ghost='£50m')
SH('city', 'WALKER', 400, 490, st('w3'), 0.85, 3)
C('WORLD RECORD', 160, 'yel', 1200, 230, on('w3', 'world'), -2, big=True)
C('FOR A DEFENDER', 120, 'ink', 1260, 390, on('w3', 'defender'), 1.5)
C('OR LEVEL WITH IT', 84, 'blk', 1260, 520, on('w3', 'or level'), -1.5)
C('MOST EXPENSIVE ENGLISH PLAYER', 84, 'red', 1260, 670, on('w3', 'the most'), 1.5, big=True)
N('AS REPORTED IN JULY 2017 · REPORTS DIFFERED ON THE EXACT FEE', 1180, 790, on('w3', 'Reports', 0.5))

scene('w4', 'w5', 'navy', 'cool', ghost='2009')
a = C('SHEFFIELD UNITED', 80, 'ink', 320, 200, on('w4', 'Sheffield'), -2)
b = C('SPURS · 2009', 90, 'yel', 830, 200, on('w4', 'joined Spurs'), 2)
c_ = C('MAN CITY · 2017', 90, 'sky', 1290, 200, on('w4', '2009', 0.25), -2)
for x, tt in ((540, on('w4', 'joined Spurs', 0.1)), (990, on('w4', '2009', 0.3))):
    ar = el('<div class="arrow"></div>', x, 190, 0, layer='mid', w=160); js.append(f'tl.set("#{ar["id"]}",{{opacity:1}},{tt:.3f});tl.fromTo("#{ar["id"]}",{{scaleX:0}},{{scaleX:1,duration:0.3,ease:"power2.out",immediateRender:false}},{tt:.3f});')
C('WHY LEAVE?', 150, 'yel', 400, 440, on('w5', 'Why'), -3, big=True)
C('“CAN HELP ME TAKE MY GAME', 110, 'ink', 1180, 470, on('w5', 'can help'), 1.5)
C('TO A NEW LEVEL.”', 170, 'sky', 1180, 650, on('w5', 'to a new'), -2, big=True)
N('KYLE WALKER ON PEP GUARDIOLA · MANCITY.COM, 14 JULY 2017', 960, 800, on('w5', 'His words'))

scene('w6', 'w6', 'tils', 'none', ghost='', cam='out')
C('2017', 110, 'yel', 560, 140, st('w6') + 0.05, -2); SH('city', 'WALKER', 560, 430, on('w6', 'one England'), 0.66, -3)
ty = on('w6', 'made the move'); land(el(stamp('YES', 190, '#2fd07a'), 560, 710, -8), ty, 'pop', 0.4, big=True)
C('2021', 110, 'yel', 1340, 140, on('w6', 'Four years'), 2); SH('spurs', 'KANE', 1340, 430, on('w6', 'the other'), 0.66, 3)
tn2 = on('w6', "didn't"); land(el(stamp('NO', 190, '#ff3030'), 1340, 710, 8), tn2, 'pop', 0.4, big=True); hitstop(tn2 + 0.08)
N('SPURS TO CITY', 960, 430, on('w6', 'from Spurs'))

# ================================================================== CLOSE
scene('z1', 'z3', 'dark', 'none', ghost='4', lead=0.3)
hud.append((scenes[-1]['t0'], ''))
C("SO THAT'S THE FIXTURE", 130, 'ink', 960, 150, st('z1') + 0.05, -1.5)
X = [270, 700, 1130, 1580]
C('2004', 90, 'yel', X[0], 340, on('z1', 'A comeback'), -2); C('4-3 · 10 MEN', 100, 'sky', X[0], 500, on('z1', 'with 10'), 2, big=True)
C('2019', 90, 'yel', X[1], 340, st('z2'), 2); C('GIVEN', 100, 'grn', X[1], 490, on('z2', 'given'), -2); C('TAKEN AWAY', 100, 'red', X[1], 650, on('z2', 'taken'), 2, big=True)
C('2021', 90, 'yel', X[2], 340, st('z3'), -2); C('£100m NO', 110, 'red', X[2], 500, on('z3', 'no.'), 2, big=True)
C('2017', 90, 'yel', X[3], 340, on('z3', 'And a'), 2); C('£50m YES', 100, 'grn', X[3], 500, on('z3', 'yes'), -2, big=True)
N('FEES AS REPORTED', 1355, 640, on('z3', 'yes', 0.3))

scene('z4', 'z4', 'tils', 'none', cam='in')
CR('city', 380, 250, 450, st('z4') + 0.02, -5, big=True); CR('spurs', 380, 1670, 450, on('z4', 'Tottenham'), 5, big=True)
C('MAN CITY v TOTTENHAM', 150, 'ink', 960, 200, st('z4') + 0.1, -1.5)
C('PREMIER LEAGUE', 130, 'blk', 960, 420, on('z4', 'Premier'), 2)
C('SUNDAY 3 JANUARY 2027', 150, 'yel', 960, 650, on('z4', 'This Sunday'), -2, big=True, glow=True)

scene('z5', 'z6', 'dark', 'none', cam='out')
C('WHICH IS THE BIGGEST STORY?', 130, 'yel', 960, 150, st('z5') + 0.05, -1.5, big=True)
for k, (lab, sty_) in enumerate([('1 · THE COMEBACK', 'sky'), ('2 · THE SCREEN', 'ink'), ('3 · THE NO', 'red'), ('4 · THE YES', 'grn')]):
    C(lab, 84, sty_, [330, 800, 1220, 1590][k], 320 + (20 if k % 2 else 0), on('z5', 'four', 0.12 * k), [-3, 2, -2, 3][k])
C('TELL ME IN THE COMMENTS', 100, 'ink', 960, 490, on('z5', 'Tell'), 1.5)
C('SUBSCRIBE', 150, 'red', 620, 640, on('z6', 'subscribe'), -3, big=True, glow=True)
C('OFFSIDE STORIES', 100, 'ink', 1300, 640, on('z6', 'Offside'), 2)
tcred = on('z5', 'Tell', 0.6)
for k, txt in enumerate(['SOURCES: BBC SPORT · THE GUARDIAN · SKY SPORTS · UEFA.COM · ESPN · CLUB SITES (LIST IN DESCRIPTION)',
                         'NO MATCH FOOTAGE · NO PHOTOS · ORIGINAL GRAPHICS AND MUSIC · SYNTHETIC VOICE',
                         'NOT AFFILIATED WITH MANCHESTER CITY, TOTTENHAM HOTSPUR OR THE PREMIER LEAGUE',
                         'CRESTS SHOWN FOR IDENTIFICATION ONLY']):
    p = el(f'<div class="cred">{txt}</div>', 960, 748 + 33 * k, 0); js.append(f'tl.set("#{p["id"]}",{{opacity:1}},{tcred:.3f});')
CAP_END = en('z6') + 0.15

# ------------------------------------------------------------------ captions: 2-4 words at a time, lower third, timed to the voice
cap_html, cap_js = [], []
flat = []
for d in S:
    tok = d['tok']; clause = []
    def emit(cl):
        tot = sum(len(tok[k]) + 1 for k in cl); nch = max(1, -(-tot // 24)); acc = 0; ch = []; done = 0
        for k in cl:
            ch.append(k); acc += len(tok[k]) + 1
            if acc >= tot * (done + 1) / nch - 2 and done < nch - 1 and k != cl[-1]:
                flat.append((d, ch[0], ch)); ch = []; done += 1
        if ch: flat.append((d, ch[0], ch))
    for k, w in enumerate(tok):
        clause.append(k)
        if re.search(r'[.,?!:”]$', w) or k == len(tok) - 1:
            # a one- or two-word clause joins the previous caption of the same sentence when it still fits
            if flat and flat[-1][0] is d and not re.search(r'[.?!]”?$', tok[clause[0] - 1]) and sum(len(tok[j]) + 1 for j in flat[-1][2] + clause) <= 26:
                flat[-1][2].extend(clause)
            else: emit(clause)
            clause = []
for n, (d, k0, ch) in enumerate(flat):
    t0 = d['start'] + d['dur'] * 0.97 * d['cum'][k0] / d['cum'][-1] - (0.04 if k0 else 0)
    if n == 0: t0 = 0.0
    if n + 1 < len(flat):
        d2, k2, _ = flat[n + 1]
        t1 = d2['start'] + d2['dur'] * 0.97 * d2['cum'][k2] / d2['cum'][-1] - (0.04 if k2 else 0)
        if d2 is not d: t1 = min(t1, d['start'] + d['dur'] + 0.25)
    else: t1 = CAP_END
    words = ' '.join(f'<b class="hot">{d["tok"][k]}</b>' if re.search(r'[0-9£€]', d['tok'][k]) else d['tok'][k] for k in ch)
    cap_html.append(f'<div class="cap" id="c{n}"><span>{words}</span></div>')
    cap_js.append(f'tl.set("#c{n}",{{opacity:1}},{t0:.3f});tl.set("#c{n}",{{opacity:0}},{t1:.3f});')
    if n: cap_js.append(f'tl.fromTo("#c{n} span",{{scale:1.12,y:8}},{{scale:1,y:0,duration:0.14,ease:"back.out(2)",immediateRender:false}},{t0:.3f});')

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
<div class="grade" style="background:url(assets/img/vig.png) 0 0/100% 100%,linear-gradient({TINT[c['tint']]},{TINT[c['tint']]})"></div>
</div>''')
    a = 26 if n % 2 else -26
    z0, z1 = (1.0, 1.06) if c['cam'] == 'in' else (1.07, 1.01)
    js.append(f'tl.fromTo("#{i} .cam",{{scale:{z0}}},{{scale:{z1},duration:{d:.3f},ease:"sine.inOut",immediateRender:false}},{c["t0"]:.3f});')
    for lay, k in (('bg', 0.3), ('mid', 1.0), ('fg', 1.6)):
        js.append(f'tl.fromTo("#{i} .{lay}",{{x:{a * k:.1f}}},{{x:{-a * k:.1f},duration:{d:.3f},ease:"sine.inOut",immediateRender:false}},{c["t0"]:.3f});')
    js.append(f'tl.fromTo("#{i} .shaft",{{rotation:-4}},{{rotation:4,duration:{d:.3f},ease:"sine.inOut",immediateRender:false}},{c["t0"]:.3f});')
    if c['t0'] > 0 and not c['k0'].startswith('t'):   # whip-in on every cut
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
    #root .grade{{position:absolute;inset:0;pointer-events:none}}
    #hudw{{position:absolute;right:56px;top:40px;height:84px;z-index:40}}
    #hudw img{{position:absolute;top:0;height:84px;filter:drop-shadow(3px 4px 0 rgba(0,0,0,.35))}}
    #root .hudt{{position:absolute;right:170px;top:20px;white-space:nowrap;font-size:46px;line-height:1;padding:6px 14px 2px;background:#141210;color:#F1ECE0;letter-spacing:.04em;opacity:0}}
    #wipe{{position:absolute;left:-10%;top:0;width:120%;height:100%;background:#F2C200;z-index:45;transform:skewX(-12deg)}}
    #flash{{position:absolute;inset:0;background:#fff;opacity:0;z-index:46;pointer-events:none}}
    #root .cap{{position:absolute;left:0;width:1920px;top:872px;text-align:center;opacity:0;z-index:50}}
    #root .cap span{{display:inline-block;background:#141210;color:#fff;font-size:92px;line-height:1;padding:14px 34px 6px;letter-spacing:.025em;box-shadow:8px 10px 0 rgba(0,0,0,.4)}}
    #root .cap .hot{{color:#F2C200;font-weight:400}}
  </style>
  <div id="root" data-composition-id="film" data-width="1920" data-height="1080">
{chr(10).join(sc_html)}
    <div id="hudw"><img src="assets/img/cr_city.png" style="right:66px"><img src="assets/img/cr_spurs.png" style="right:0">{''.join(hud_html)}</div>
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
               caps=[(round(float(re.search(r'opacity:1},([0-9.]+)', j).group(1)), 2)) for j in cap_js if 'opacity:1' in j],
               lines=[(d['key'], d['ch'], d['start'], round(d['start'] + d['dur'], 3)) for d in S]), open('events.json', 'w'))
print('END', END, 'scenes', len(scenes), 'elements', uid[0], 'tweens', len(js), 'sfx', len(ev), 'captions', len(flat))
