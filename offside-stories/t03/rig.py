# Avatar rig: body SVG + two jointed arms (HTML divs, CSS rotation at shoulder and elbow).
def arm_html(side):
    # slim arm, 66px wide, shoulder pivot at (33,0); hangs down (+y)
    up = ('<svg width="66" height="175" viewBox="0 0 66 175" style="overflow:visible">'
          '<path d="M5 0 C5 -11 61 -11 61 0 L57 162 C57 172 9 172 9 162 Z" fill="#f4f4ef" stroke="#2a1d17" stroke-width="5"/>'
          '<path d="M19 40 C23 80 23 120 20 150" fill="none" stroke="#cfd2c8" stroke-width="4"/></svg>')
    th = 10 if side == 'L' else 56
    fo = ('<svg width="66" height="230" viewBox="0 0 66 230" style="overflow:visible">'
          '<path d="M9 0 L57 0 L54 92 L12 92 Z" fill="#f4f4ef" stroke="#2a1d17" stroke-width="5" stroke-linejoin="round"/>'
          '<path d="M11 78 L55 78" stroke="#2a1d17" stroke-width="4"/>'
          '<rect x="19" y="88" width="28" height="20" rx="7" fill="#e2ab8b" stroke="#2a1d17" stroke-width="5"/>'
          '<rect x="11" y="102" width="44" height="52" rx="18" fill="#ecbd9f" stroke="#2a1d17" stroke-width="5"/>'
          '<rect x="25" y="142" width="16" height="58" rx="8" fill="#ecbd9f" stroke="#2a1d17" stroke-width="5"/>'
          f'<ellipse cx="{th}" cy="124" rx="9" ry="16" fill="#ecbd9f" stroke="#2a1d17" stroke-width="5"/>'
          '<path d="M18 146 C26 151 40 151 48 146" fill="none" stroke="#c98f70" stroke-width="4"/></svg>')
    x = 172 if side == 'L' else 362
    return (f'<div class="arm" id="arm{side}" style="position:absolute;left:{x}px;top:604px;width:66px;height:175px;transform-origin:33px 0;transform:rotate({8 if side=="L" else -8}deg)">'
            f'{up}<div class="fore" id="fore{side}" style="position:absolute;left:0;top:152px;width:66px;height:230px;transform-origin:33px 0">{fo}</div></div>')

def avatar_html(svg):
    for i in ['faceclip','faceP','lens','skin','beard','side','hair','shirt']:
        svg = svg.replace(f'id="{i}"', f'id="av_{i}"').replace(f'url(#{i})', f'url(#av_{i})').replace(f'href="#{i}"', f'href="#av_{i}"')
    svg = svg.replace('<g id="mouth">', '<path id="mClosed" d="M276 446 C290 452 310 452 324 446" fill="none" stroke="#7d302d" stroke-width="6" style="opacity:0"/><g id="mouth">')
    svg = svg.replace(' <!-- brows -->', ' <g id="brows">').replace(' <!-- sunglasses -->', ' </g>\n <!-- sunglasses -->')
    # head group so the head can tilt/nod separately from the body
    svg = svg.replace(' <!-- ears -->', ' <g id="head" style="transform-origin:300px 520px">\n <!-- ears -->')
    svg = svg.replace('</g>\n</svg>', '</g>\n</g>\n</svg>')
    # average build: narrower shirt, neck and face
    svg = svg.replace('M62 760 C72 650 135 596 228 576 L372 576 C465 596 528 650 538 760 Z','M120 760 C128 664 172 604 240 580 L360 580 C428 604 472 664 480 760 Z')
    svg = svg.replace('M150 650 C168 690 172 725 170 760 M450 650 C432 690 428 725 430 760','M188 664 C198 700 202 730 200 760 M412 664 C402 700 398 730 400 760')
    svg = svg.replace('M246 488 L246 588 C276 606 324 606 354 588 L354 488 Z','M262 488 L262 588 C284 604 316 604 338 588 L338 488 Z')
    svg = svg.replace('M246 520 C280 548 320 548 354 520 L354 488 L246 488 Z','M262 520 C286 544 314 544 338 520 L338 488 L262 488 Z')
    svg = svg.replace('<g id="head" style="transform-origin:300px 520px">','<g id="head" style="transform-origin:300px 520px"><g transform="translate(36 0) scale(0.88 1)">')
    svg = svg.replace('</g>\n</g>\n</svg>','</g>\n</g></g>\n</svg>')
    return f'<div id="av"><div id="avbody">{svg}</div>{arm_html("L")}{arm_html("R")}</div>'

# poses: (upperL, foreL, upperR, foreR) in degrees; L positive = swing out/up to viewer's left
POSES = {
 'rest':  (8, 0, -8, 0),
 'point': (122, -4, -8, 0),
 'up':    (8, 0, -165, 0),
 'wave':  (8, 0, -148, -12),
 'shrug': (42, -48, -42, 48),
 'both':  (142, 0, -142, 0),
 'lines': (92, 0, -92, 0),
 'count': (25, 0, -8, 0),
}
def pose(name, t, d=0.38):
    a, b, c, e = POSES[name]
    return (f'tl.to("#armL",{{rotation:{a},duration:{d},ease:"power3.out"}},{t:.3f});'
            f'tl.to("#foreL",{{rotation:{b},duration:{d},ease:"power3.out"}},{t:.3f});'
            f'tl.to("#armR",{{rotation:{c},duration:{d},ease:"power3.out"}},{t:.3f});'
            f'tl.to("#foreR",{{rotation:{e},duration:{d},ease:"power3.out"}},{t:.3f});')
