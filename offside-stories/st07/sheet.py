"""Figure design sheet (the GATE): every body type, front + action poses. Writes sheet.html; screenshot with headless Chrome."""
import sys
from figures import *

POSES = {
    'front': dict(view='front', sa1=12, ea1=-8, sa2=12, ea2=-8, hip1=4, kn1=0, hip2=4, kn2=0, hand1='open', hand2='open', brow='flat', mouth='flat', look=(0, 0)),
    'punch': dict(lean=14, head=-6, sa1=88, ea1=4, sa2=40, ea2=95, hip1=28, kn1=-16, hip2=-26, kn2=-14, brow='angry', mouth='grit', look=(1, 0)),
    'wind-up': dict(lean=-6, head=4, sa1=-55, ea1=100, sa2=60, ea2=80, hip1=10, kn1=-20, hip2=-18, kn2=-6, brow='angry', mouth='shout', look=(1, 0.1)),
    'kick': dict(lean=-12, head=10, sa1=-40, ea1=40, sa2=70, ea2=30, hip1=72, kn1=-12, hip2=-6, kn2=-10, brow='up', mouth='grin', look=(1, -0.6), foot1=20),
    'run': dict(lean=18, head=-8, sa1=-50, ea1=95, sa2=55, ea2=80, hip1=48, kn1=-30, hip2=-30, kn2=-85, brow='up', mouth='shout', look=(1, 0)),
    'hit': dict(lean=-24, head=-28, sa1=-120, ea1=30, sa2=150, ea2=-20, hip1=22, kn1=-30, hip2=-14, kn2=-4, brow='worried', mouth='o', look=(-0.6, 0.6), hand1='open', hand2='open'),
    'point': dict(lean=-2, head=-4, sa1=105, ea1=-6, sa2=-10, ea2=55, hip1=8, kn1=-6, hip2=-8, kn2=-4, hand1='point', hand2='fist', brow='up', mouth='shout', look=(1, 0.4)),
    'tut': dict(lean=6, head=8, sa1=40, ea1=100, sa2=-5, ea2=30, hip1=4, kn1=-6, hip2=-6, kn2=-6, hand1='point', brow='worried', mouth='frown', look=(1, -0.2)),
    'back': dict(view='back', sa1=14, ea1=-10, sa2=14, ea2=-10, hip1=4, kn1=0, hip2=4, kn2=0, hand1='fist', hand2='fist'),
    'card': dict(lean=-2, head=-6, sa1=168, ea1=-4, sa2=-10, ea2=40, hip1=8, kn1=-6, hip2=-8, kn2=-4, hand1='hold', hand2='fist'),
    'cheer': dict(view='front', sa1=150, ea1=-20, sa2=150, ea2=-20, hip1=8, kn1=0, hip2=8, kn2=0, hand1='fist', hand2='open', brow='up', mouth='grin', look=(0, 0.3)),
}
ROWS = [
    ('blue', ['front', 'back', 'kick', 'run']),
    ('red', ['front', 'back', 'kick', 'cheer']),
    ('ref', ['front', 'card', 'point', 'run']),
    ('fanb', ['front', 'cheer', 'point', 'wind-up']),
    ('fanr', ['front', 'cheer', 'hit', 'point']),
    ('kidb', ['front', 'cheer', 'run', 'kick']),
]


def cell(who, pname, seed):
    p = dict(POSES[pname]); c = CAST[who]
    p.update(x=260, y=620 - (c['thigh'] + c['shin']) * 0.92, sc=0.92 if who not in ('kid', 'kidb') else 1.15)
    if who in ('kid', 'kidb'):
        p['y'] = 620 - (c['thigh'] + c['shin']) * 1.12 - 8
    pen = Pen(seed)
    body = f'<ellipse cx="250" cy="630" rx="150" ry="16" fill="{INK}" opacity="0.18"/>' + figure(who, p, pen)
    if pname == 'card':
        import build
        (wx, wy), _ = build.wrist(who, p, 1)
        body += build.redcard(pen, wx + 10, wy - 40, 0.45, 8)
    return f'<div class="card"><svg viewBox="0 0 520 700" width="268" height="361">{body}</svg><p>{pname}</p></div>'


if __name__ == '__main__':
    tag = sys.argv[1] if len(sys.argv) > 1 else 'v1'
    rows = ''
    sd = 3
    for who, ps in ROWS:
        rows += f'<div class="who"><h3>{CAST[who]["name"]}</h3><div class="row">' + ''.join(cell(who, p, sd + i) for i, p in enumerate(ps)) + '</div></div>'
        sd += 11
    # boil strip: the same punch drawn 3 times with new seeds (how a held pose "boils")
    import build
    boil = ''.join(cell('red', 'kick', 100 + k) for k in range(3))
    balls = (f'<div class="card"><svg viewBox="0 0 300 300" width="180" height="180">{build.redcard(Pen(41), 150, 150, 0.8, -8)}</svg><p>red card</p></div>'
             f'<div class="card"><svg viewBox="0 0 700 420" width="360" height="216">{build.scoreboard(Pen(42), 350, 210, 0.6, "249", "1", "1")}</svg><p>scoreboard</p></div>'
             f'<div class="card"><svg viewBox="0 0 300 300" width="180" height="180">{build.mball(Pen(43), 150, 150, 100, 30)}</svg><p>ball</p></div>')
    sw = ''.join(f'<div class="sw"><div style="background:{c}"></div><b>{n}</b><code>{c}</code></div>' for n, c in PALETTE)
    html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;background:{PAPER};font-family:Arial,sans-serif;color:{INK};width:2400px}}
.wrap{{padding:36px 44px}} h1{{font-size:50px;margin:0 0 6px;font-family:'Archivo Black',Arial}} .sub{{font-size:21px;margin:0 0 20px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:22px 40px}} .who h3{{font-size:25px;margin:0 0 6px}} .row{{display:flex;gap:8px}}
.card{{background:#fff4;border:4px solid {INK};padding:4px}} .card p{{font-weight:700;font-size:18px;margin:2px 0 0}}
.bottom{{display:flex;gap:30px;margin-top:26px;align-items:flex-start}} .pal{{display:grid;grid-template-columns:1fr 1fr;gap:10px 24px}}
.sw{{display:flex;align-items:center;gap:10px;font-size:19px}} .sw div{{width:60px;height:60px;border:4px solid {INK}}} .sw code{{font-size:19px}}
</style></head><body><div class="wrap"><h1>Offside Stories · ST-07 Merseyside derby · cast sheet (locked house style) ({tag})</h1>
<p class="sub">Locked round-2 rigs reused. Players and referee are generic FACELESS figures (runbook 3e): no eyes, nose or mouth, face in cel shadow; kits in club colours, no crest, no name, no number. Fans are invented and keep cartoon faces. Accents: Everton blue + Liverpool red.</p>
<div class="grid">{rows}</div>
<div class="bottom"><div><h3>Line boil: one punch, 3 redraws</h3><div class="row">{boil}</div></div><div><h3>Prop</h3><div class="row">{balls}</div></div>
<div><h3>Palette (8)</h3><div class="pal">{sw}</div></div></div></div></body></html>'''
    open(f'review/sheet-{tag}.html', 'w').write(html)
    print('ok')
