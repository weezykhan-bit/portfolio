# Avatar rig: body SVG + two jointed arms (HTML divs, CSS rotation at shoulder and elbow).
def arm_html(side):
    # local coords: shoulder at (45,0), arm hangs down (+y). Hand ends pointing down.
    up = ('<svg width="90" height="175" viewBox="0 0 90 175" style="overflow:visible">'
          '<path d="M8 0 C8 -14 82 -14 82 0 L78 160 C78 172 12 172 12 160 Z" fill="#f4f4ef" stroke="#2a1d17" stroke-width="5"/>'
          '<path d="M24 40 C30 80 30 120 26 150" fill="none" stroke="#cfd2c8" stroke-width="4"/></svg>')
    fo = ('<svg width="90" height="230" viewBox="0 0 90 230" style="overflow:visible">'
          '<path d="M13 0 L77 0 L72 92 L18 92 Z" fill="#f4f4ef" stroke="#2a1d17" stroke-width="5" stroke-linejoin="round"/>'
          '<path d="M16 78 L74 78" stroke="#2a1d17" stroke-width="4"/>'
          '<rect x="26" y="88" width="38" height="22" rx="8" fill="#e2ab8b" stroke="#2a1d17" stroke-width="5"/>'
          '<rect x="16" y="104" width="58" height="58" rx="22" fill="#ecbd9f" stroke="#2a1d17" stroke-width="5"/>'
          f'<rect x="{38 if side=="L" else 34}" y="150" width="18" height="62" rx="9" fill="#ecbd9f" stroke="#2a1d17" stroke-width="5"/>'
          f'<ellipse cx="{16 if side=="L" else 74}" cy="128" rx="11" ry="18" fill="#ecbd9f" stroke="#2a1d17" stroke-width="5"/>'
          '<path d="M24 150 C34 156 58 156 68 150" fill="none" stroke="#c98f70" stroke-width="4"/></svg>')
    x = 110 if side == 'L' else 400
    return (f'<div class="arm" id="arm{side}" style="position:absolute;left:{x}px;top:612px;width:90px;height:175px;transform-origin:45px 0;transform:rotate({12 if side=="L" else -12}deg)">'
            f'{up}<div class="fore" id="fore{side}" style="position:absolute;left:0;top:150px;width:90px;height:230px;transform-origin:45px 0">{fo}</div></div>')

def avatar_html(svg):
    for i in ['faceclip','faceP','lens','skin','beard','side','hair','shirt']:
        svg = svg.replace(f'id="{i}"', f'id="av_{i}"').replace(f'url(#{i})', f'url(#av_{i})').replace(f'href="#{i}"', f'href="#av_{i}"')
    svg = svg.replace('<g id="mouth">', '<path id="mClosed" d="M276 446 C290 452 310 452 324 446" fill="none" stroke="#7d302d" stroke-width="6" style="opacity:0"/><g id="mouth">')
    svg = svg.replace(' <!-- brows -->', ' <g id="brows">').replace(' <!-- sunglasses -->', ' </g>\n <!-- sunglasses -->')
    # head group so the head can tilt/nod separately from the body
    svg = svg.replace(' <!-- ears -->', ' <g id="head" style="transform-origin:300px 520px">\n <!-- ears -->')
    svg = svg.replace('</g>\n</svg>', '</g>\n</g>\n</svg>')
    return f'<div id="av"><div id="avbody">{svg}</div>{arm_html("L")}{arm_html("R")}</div>'

# poses: (upperL, foreL, upperR, foreR) in degrees; L positive = swing out/up to viewer's left
POSES = {
 'rest':  (12, 0, -12, 0),
 'point': (138, -28, -14, 4),     # left arm up-left at the board
 'up':    (10, 0, -168, 14),      # right index finger up ("one thing")
 'wave':  (8, 0, -140, -30),
 'shrug': (70, -95, -70, 95),
 'both':  (128, -20, -128, 20),   # both arms up (celebrate)
 'count': (30, 140, -12, 0),      # left forearm up across body, finger up
}
def pose(name, t, d=0.22):
    a, b, c, e = POSES[name]
    return (f'tl.to("#armL",{{rotation:{a},duration:{d},ease:"back.out(1.7)"}},{t:.3f});'
            f'tl.to("#foreL",{{rotation:{b},duration:{d},ease:"back.out(1.7)"}},{t:.3f});'
            f'tl.to("#armR",{{rotation:{c},duration:{d},ease:"back.out(1.7)"}},{t:.3f});'
            f'tl.to("#foreR",{{rotation:{e},duration:{d},ease:"back.out(1.7)"}},{t:.3f});')
