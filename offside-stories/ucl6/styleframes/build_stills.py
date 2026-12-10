# UCL MD6 styleframes: 9 stills (3 directions x 3 moments) in one HyperFrames composition.
# Run from offside-stories/ucl6:  python3 build.py  ->  index.html
# Then from the repo root: node .claude/skills/hyperframes/scripts/plugin-cli.mjs snapshot offside-stories/ucl6 --at 1.5,4.5,...
# Data: FACTS.md (every number on screen is listed there with its sources).
import re
exec(open('../t03/rig.py').read())

Y, R, CR, INK = '#F2C200', '#D7261E', '#F1ECE0', '#1f1c1a'
GOALS = [("2'", 'MBAPPÉ', 'R', '0–1'), ("4'", 'DIOMANDE', 'R', '0–2'), ("13'", 'ØDEGAARD', 'A', '1–2'),
         ("19'", 'MBAPPÉ', 'R', '1–3'), ("38'", 'GYÖKERES', 'A', '2–3'), ("45+3'", 'BELLINGHAM', 'R', '2–4')]
# pos, code, name, pts, crest file (None = no crest in repo -> text tile), move
TABLE = [(1, 'RMA', 'REAL MADRID', 18, 'c_rma.png', 'up'), (2, 'BAR', 'BARCELONA', 15, None, ''), (3, 'PSG', 'PARIS SG', 14, None, ''),
         (4, 'COM', 'COMO', 13, None, ''), (5, 'BET', 'REAL BETIS', 13, None, ''), (6, 'BVB', 'DORTMUND', 13, 'crest_bvb.png', ''),
         (7, 'LIV', 'LIVERPOOL', 12, 'crest_lfc.svg', 'down'), (8, 'SCP', 'SPORTING CP', 11, None, ''), (9, 'ARS', 'ARSENAL', 11, 'c_afc.png', 'down')]

def badge(code, f, cls='tile'):
    return f'<span class="{cls}"><img src="assets/img/{f}" alt=""></span>' if f else f'<span class="{cls} tx">{code}</span>'

def avatar(pfx, pose_name):
    h = avatar_html(open('../avatar/avatar.svg').read())
    h = h.replace('stroke-width="6" style="opacity:0"/><g id="mouth">', 'stroke-width="6" style="opacity:1"/><g id="mouth" style="opacity:0">')
    a, b, c, e = POSES[pose_name]
    h = h.replace('transform:rotate(8deg)', f'transform:rotate({a}deg)').replace('transform:rotate(-8deg)', f'transform:rotate({c}deg)')
    h = h.replace('id="foreL" style="', f'id="foreL" style="transform:rotate({b}deg);').replace('id="foreR" style="', f'id="foreR" style="transform:rotate({e}deg);')
    h = re.sub(r'id="([^"]+)"', lambda m: f'id="{pfx}_{m.group(1)}"', h)
    h = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{pfx}_{m.group(1)})', h)
    h = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{pfx}_{m.group(1)}"', h)
    return h.replace(f'id="{pfx}_av"', f'id="{pfx}_av" class="av"')

PITCH = ('<svg class="pitch" width="1080" height="1920" viewBox="0 0 1080 1920" fill="none" stroke="rgba(255,255,255,.6)" stroke-width="6">'
         '<g transform="translate(0,%d)"><rect x="90" y="430" width="900" height="740" rx="4"/><path d="M408 1170 A132 132 0 0 1 672 1170"/>'
         '<rect x="273" y="430" width="534" height="235"/><rect x="419" y="430" width="242" height="80"/><circle cx="540" cy="585" r="6" fill="rgba(255,255,255,.6)"/>'
         '<path d="M455 665 A110 110 0 0 0 625 665"/><rect x="491" y="398" width="98" height="32" stroke="#fff" stroke-width="8"/>%s</g></svg>')
def dot(x, y, cls, dy, lab=''):
    return f'<div class="dot {cls}" style="left:{x-26}px;top:{y-26+dy}px">{lab}</div>'
def arrow(d, dash=False, w=10):
    return f'<path d="{d}" stroke="{Y}" stroke-width="{w}" stroke-linecap="round" fill="none" marker-end="url(#ah)" {"stroke-dasharray=\'4 22\'" if dash else ""}/>'
DEFS = f'<defs><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{Y}" stroke="none"/></marker></defs>'

S = []  # scenes
# ---------------- A · COLLAGE SCOREBOARD ----------------
def flip(n, x, y, w, h, fs, mid=None):
    m = f'<i class="fold" style="font-size:{fs}px;line-height:{h}px">{mid}</i>' if mid else ''
    return f'<div class="flip" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;font-size:{fs}px;line-height:{h}px">{n}{m}<u></u></div>'
S.append(('A1', f'''<div class="board"></div><img class="paper" src="assets/img/news2.png" style="left:-90px;top:300px;width:760px;transform:rotate(-5deg)" alt="">
<img class="paper" src="assets/img/news1.png" style="left:330px;top:1130px;width:900px;transform:rotate(3deg)" alt="">
<div class="strip" style="left:150px;top:212px;transform:rotate(-1.5deg)">CHAMPIONS LEAGUE · MATCHDAY 6</div>
<img class="stk gh" src="assets/img/c_afc.png" style="left:8px;top:262px;width:372px;transform:rotate(-17deg);opacity:.16" alt=""><img class="stk gh" src="assets/img/c_afc.png" style="left:34px;top:300px;width:372px;transform:rotate(-12deg);opacity:.3" alt="">
<img class="stk" src="assets/img/c_afc.png" style="left:64px;top:340px;width:372px;transform:rotate(-7deg)" alt="">
<img class="stk gh" src="assets/img/c_rma.png" style="left:742px;top:268px;width:330px;transform:rotate(18deg);opacity:.16" alt=""><img class="stk gh" src="assets/img/c_rma.png" style="left:712px;top:306px;width:330px;transform:rotate(12deg);opacity:.3" alt="">
<img class="stk" src="assets/img/c_rma.png" style="left:680px;top:348px;width:330px;transform:rotate(6deg)" alt="">
{flip(2, 250, 800, 250, 330, 330)}<div class="dash" style="left:512px;top:940px"></div>{flip(4, 580, 800, 250, 330, 330, mid=3)}
<div class="lab red" style="left:74px;top:1180px;font-size:104px;transform:rotate(-2deg)">ARSENAL: 4 GOALS CONCEDED<br>IN 5 GAMES</div>
<div class="lab yel" style="left:120px;top:1440px;font-size:118px;transform:rotate(1.6deg)">THEN 4 IN 45 MINUTES</div>'''))

rows = ''
for i, (mn, nm, side, sc) in enumerate(GOALS):
    x = 70 if side == 'A' else 400
    rows += (f'<div class="gs {"ga" if side=="A" else "gr"}" style="left:{x}px;top:{690+i*112}px;transform:rotate({(-1.2,0.9,1.4,-0.8,-1.5,1.1)[i]}deg)">'
             f'<b>{mn}</b>{nm}<em>{sc}</em></div>')
S.append(('A2', f'''<div class="board" style="background-position:-1100px 0"></div><img class="paper" src="assets/img/news1.png" style="left:-120px;top:560px;width:1000px;transform:rotate(-3deg)" alt="">
<img class="paper" src="assets/img/news2.png" style="left:420px;top:900px;width:760px;transform:rotate(4deg)" alt="">
<div class="strip" style="left:190px;top:206px;transform:rotate(1deg)">FULL TIME · EMIRATES STADIUM</div>
<img class="stk" src="assets/img/c_afc.png" style="left:70px;top:300px;width:230px;transform:rotate(-6deg)" alt=""><img class="stk" src="assets/img/c_rma.png" style="left:790px;top:304px;width:212px;transform:rotate(6deg)" alt="">
{flip(2, 340, 318, 170, 236, 236)}<div class="dash" style="left:522px;top:420px;width:36px"></div>{flip(4, 570, 318, 170, 236, 236)}
<div class="lab ink" style="left:84px;top:584px;font-size:54px;transform:rotate(-2deg)">ARSENAL</div><div class="lab ink" style="left:748px;top:584px;font-size:54px;transform:rotate(2deg)">REAL MADRID</div>
{rows}
<div class="stamp" style="left:120px;top:1385px">ALL 6 GOALS<br>BEFORE HALF-TIME</div>'''))

rows = ''
for i, (p, code, nm, pts, f, mv) in enumerate(TABLE):
    y = 470 + i * 102 + (74 if p == 9 else 0)
    rows += (f'<div class="ts {"tsa" if p==9 else ""}" style="top:{y}px;transform:rotate({(0.5,-0.4,0.3,-0.5,0.4,-0.3,0.5,-0.4,-1.2)[i]}deg)"><b>{p}</b>{badge(code, f)}'
             f'<span class="nm">{nm}</span><em>{pts}</em></div>')
S.append(('A3', f'''<div class="board" style="background-position:-2100px 0"></div><img class="paper" src="assets/img/news2.png" style="left:380px;top:240px;width:760px;transform:rotate(5deg)" alt="">
<div class="strip" style="left:60px;top:206px;transform:rotate(-1.2deg)">AFTER MATCHDAY 6 · 2 GAMES LEFT</div>
<div class="lab red" style="left:60px;top:300px;font-size:112px;transform:rotate(-1.5deg)">WHO SKIPS THE PLAY-OFF?</div>
{rows}
<div class="lab yel" style="left:548px;top:478px;font-size:44px;transform:rotate(-2deg);z-index:9;padding:10px 16px 4px;box-shadow:4px 6px 0 rgba(0,0,0,.5)">THROUGH TO LAST 16</div>
<div class="tear" style="top:1290px"><span>— TOP 8 GO STRAIGHT TO THE LAST 16 —</span></div>
<div class="stamp" style="left:420px;top:1492px;font-size:84px;padding:8px 26px;transform:rotate(-4deg)">9TH = PLAY-OFF PLACE</div>'''))

# ---------------- B · TACTICS BOARD + AVATAR ----------------
dy = 190
p1 = PITCH % (dy, DEFS + arrow('M330 790 Q430 700 548 706', dash=True) + arrow('M566 690 L574 452'))
S.append(('B1', f'''<div class="grass"></div>{p1}
<div class="sbar" style="top:200px"><img src="assets/img/c_afc.png" alt="">ARS <span>2–4</span> RMA<img src="assets/img/c_rma.png" alt=""><i>FT</i></div>
<div class="ln" style="top:322px">Arsenal conceded <span class="hot">4 goals</span> in 5 games.<br>Then <span class="hot">4 in 45 minutes.</span></div>
{dot(330, 790, 'wht', dy, '25')}{dot(560, 706, 'wht', dy, '10')}{dot(470, 640, 'red', dy)}{dot(640, 650, 'red', dy)}{dot(380, 700, 'red', dy)}{dot(700, 760, 'red', dy)}{dot(540, 462, 'gk', dy)}
<div class="ball" style="left:566px;top:{560+dy}px"></div><div class="ball gho" style="left:563px;top:{610+dy}px"></div><div class="ball gho2" style="left:561px;top:{655+dy}px"></div>
<div class="tag" style="left:620px;top:{540+dy}px">2' MBAPPÉ · 0–1</div><div class="tag dk" style="left:112px;top:{1100+dy}px">ILLUSTRATIVE POSITIONS</div>
<div class="chipb" style="left:56px;top:1392px"><small>REAL MADRID</small>6 WINS<br>FROM 6</div>
{avatar('b1', 'wave')}'''))

p2 = PITCH % (dy, DEFS + arrow('M300 1090 Q420 860 628 800', dash=True) + arrow('M640 790 Q690 690 640 600') + arrow('M628 588 L506 452'))
sc = ''.join(f'<div class="mt {"mta" if s=="A" else ""}"><b>{m}</b>{n}</div>' for m, n, s, _ in GOALS)
S.append(('B2', f'''<div class="grass"></div>{p2}
<div class="sbar" style="top:200px"><img src="assets/img/c_afc.png" alt="">ARS <span>2–4</span> RMA<img src="assets/img/c_rma.png" alt=""><i>FT</i></div>
<div class="ln" style="top:322px;font-size:66px">Goal 4 of 6: one long ball, <span class="hot">one sprint,</span> far corner.</div>
{dot(300, 1090, 'wht', dy, '8')}{dot(640, 596, 'wht', dy, '10')}{dot(596, 700, 'red', dy)}{dot(430, 660, 'red', dy)}{dot(540, 462, 'gk', dy)}
<div class="dot wht gd" style="left:{640-26}px;top:{790-26+dy}px"></div><div class="dot wht gd2" style="left:{672-26}px;top:{700-26+dy}px"></div>
<div class="ball" style="left:520px;top:{462+dy}px"></div>
<div class="num" style="left:400px;top:{880+dy}px">1</div><div class="num" style="left:560px;top:{760+dy}px">2</div><div class="num" style="left:590px;top:{486+dy}px">3</div>
<div class="tag" style="left:690px;top:{566+dy}px">19' MBAPPÉ · 1–3</div><div class="tag dk" style="left:112px;top:{1100+dy}px">ILLUSTRATIVE POSITIONS</div>
<div class="chipb" style="left:700px;top:860px;transform:rotate(3deg);font-size:62px"><small>ALL 6 GOALS</small>BEFORE<br>HALF-TIME</div>
<div class="mts" style="left:50px;top:1352px">{sc}</div>
{avatar('b2', 'up')}'''))

rows = ''
for p, code, nm, pts, f, mv in [TABLE[0], TABLE[1], TABLE[6], TABLE[7], TABLE[8]]:
    rows += ('<div class="cut">TOP 8 · STRAIGHT TO THE LAST 16</div>' if p == 9 else '') + \
            f'<div class="row {"rowa" if p==9 else ""}"><b>{p}</b>{badge(code, f, "rt")}{nm}<span>{pts}</span></div>' + \
            ('<div class="dots">· · ·</div>' if p == 2 else '')
p3 = PITCH % (dy, '')
S.append(('B3', f'''<div class="grass"></div><div style="opacity:.28">{p3}</div>
<div class="ln" style="top:206px">Real Madrid: <span class="hot">through.</span><br>Arsenal: <span class="hot">9th.</span></div>
<div class="tbl" style="top:400px">{rows}</div>
<div class="chipb" style="left:56px;top:1392px"><small>9TH TO 24TH</small>PLAY-OFF<br>ROUND</div>
{avatar('b3', 'point')}'''))

# ---------------- C · DATA BROADCAST ----------------
S.append(('C1', f'''<div class="dark"></div><div class="slash" style="left:-200px;top:520px"></div><div class="slash s2" style="left:520px;top:1180px"></div>
<div class="kick" style="top:214px">CHAMPIONS LEAGUE · MATCHDAY 6 · ARSENAL</div>
<div class="h" style="top:270px">GOALS CONCEDED</div>
<div class="col" style="left:60px;top:470px"><div class="roll" data-layout-ignore aria-hidden="true">3</div><div class="bign cr">4</div><div class="roll dn" data-layout-ignore aria-hidden="true">5</div><p>FIRST 5 GAMES</p></div>
<div class="col" style="left:560px;top:470px"><div class="roll y" data-layout-ignore aria-hidden="true">3</div><div class="bign y">4</div><div class="roll dn y" data-layout-ignore aria-hidden="true">5</div><p class="y">LAST NIGHT, 45 MIN</p></div>
<div class="barl" style="top:1130px">MINUTES IT TOOK</div>
<div class="bar" style="top:1186px;width:960px;background:{CR}"><span>450</span></div>
<div class="bar" style="top:1296px;width:96px;background:{Y}"><span style="left:118px;color:{Y}">45</span><i></i><i></i><i></i></div>
<div class="lock" style="top:1440px"><span class="bd"><img src="assets/img/c_afc.png" alt=""></span>ARSENAL <b>2–4</b> REAL MADRID<span class="bd"><img src="assets/img/c_rma.png" alt=""></span></div>'''))

tk = ''
for i, (mn, nm, side, sc_) in enumerate(GOALS):
    y = 800 + i * 104
    tk += (f'<div class="tk {"tka" if side=="A" else "tkr"}" style="top:{y}px"><b>{mn}</b><span>{nm}</span><em>{sc_}</em></div>')
S.append(('C2', f'''<div class="dark"></div><div class="slash" style="left:-260px;top:300px"></div>
<div class="kick" style="top:214px">FULL TIME · EMIRATES STADIUM · 9 DEC</div>
<span class="bd big" style="left:70px;top:300px"><img src="assets/img/c_afc.png" alt=""></span><span class="bd big" style="left:790px;top:300px"><img src="assets/img/c_rma.png" alt=""></span>
<div class="score" style="top:250px"><span class="cr">2</span><i></i><span class="y">4</span></div>
<div class="tn" style="left:40px;top:540px">ARSENAL</div><div class="tn" style="left:760px;top:540px">REAL MADRID</div>
<div class="axis" style="top:790px;height:640px"></div><div class="barl" style="top:690px;text-align:center;left:0;width:1080px">GOAL TIMELINE · FIRST HALF</div>
{tk}
<div class="half" style="top:1462px"><div style="width:716px;background:{Y};color:#111">1ST HALF <b>6</b></div><div class="h0">2ND HALF <b>0</b></div></div>'''))

rows = ''
for i, (p, code, nm, pts, f, mv) in enumerate(TABLE):
    y = 428 + i * 108 + (58 if p == 9 else 0)
    arrow_ = {'up': '<i class="up">▲</i>', 'down': '<i class="dn">▼</i>', '': '<i class="eq">–</i>'}[mv]
    ghost = f'<div class="tr gh9" style="top:{y-58}px"></div><div class="tr gh9b" style="top:{y-30}px"></div>' if p == 9 else ''
    rows += ghost + (f'<div class="tr {"tra" if p==9 else ""}{" tr1" if p==1 else ""}" style="top:{y}px"><b>{p}</b>{badge(code, f, "bd sm")}<span class="nm">{nm}</span>'
             f'<div class="pb" style="width:{pts*17}px"></div><em>{pts}</em>{arrow_}</div>')
S.append(('C3', f'''<div class="dark"></div><div class="slash s2" style="left:420px;top:200px"></div>
<div class="kick" style="top:214px">LEAGUE PHASE · AFTER 6 OF 8 GAMES</div>
<div class="h" style="top:262px;font-size:124px">THE TOP 8 LINE</div>
{rows}
<div class="cutc" style="top:{428+8*108+4}px"><span>TOP 8 → ROUND OF 16</span><span class="r">9–24 → PLAY-OFF</span></div>
<div class="note" style="top:1512px"><b>REAL MADRID</b> FIRST CLUB THROUGH · <b>ARSENAL</b> 9TH ON GOAL DIFFERENCE</div>'''))

DUR = 3
clips = ''.join(f'<div class="clip sc s{n[0]}" id="{n}" data-start="{i*DUR}" data-duration="{DUR}" data-track-index="{i%2}"><div class="z" id="{n}z">{h}</div></div>\n' for i, (n, h) in enumerate(S))
tw = ''.join(f'tl.fromTo("#{n}z",{{scale:1.035}},{{scale:1,duration:{DUR},ease:"power2.out"}},{i*DUR});' for i, (n, h) in enumerate(S))
CSS = open('style.css').read()
open('index.html', 'w').write(f'''<!doctype html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{len(S)*DUR}" data-width="1080" data-height="1920">
{clips}</div>
<script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});{tw}window.__timelines["main"]=tl;</script>
</body></html>''')
print('wrote index.html', len(S), 'scenes')
