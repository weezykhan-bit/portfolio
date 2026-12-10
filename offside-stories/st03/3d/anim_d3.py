# ST-03 D3: animated tackle in the approved D2 look (built on revision 4 of the Higgsfield project).
# 56 frames @ 12 fps (run-in, slide, contact, fall). Generic faceless figures, no names/numbers/crests.
# Changes vs D2 still: (a) camera follows + pushes in, figures fill > half the crop at contact,
# (b) tan paper skin tone, (c) red figure in a proper sliding tackle (hip + trailing leg on the turf, lead leg out).
import bpy, math, random
from mathutils import Vector, Euler, Quaternion
from bpy_extras.object_utils import world_to_camera_view

NF, FC, FS = 56, 32, 19          # frames, contact frame, slide start (12 fps timeline)
FPS = 12.0
O = bpy.data.objects
sc = bpy.context.scene
sc.frame_start, sc.frame_end = 0, NF - 1
sc.render.fps = 12
sc.render.engine = 'BLENDER_EEVEE'; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 540, 960, 100
sc.eevee.taa_render_samples = 8      # runbook 3e: EEVEE 540x960, 8 samples


def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in c) + (1.0,)


# (b) tan paper skin (limbs separate from the white shorts; heads stay blank)
for n in bpy.data.materials['M_skin'].node_tree.nodes:
    if n.type == 'RGB': n.outputs[0].default_value = srgb('#C29A70')

# old still-only FX: remove static skid + turf (re-made as animated)
for o in list(O):
    if o.name.startswith('FX_'): bpy.data.objects.remove(o, do_unlink=True)


def lerp(a, b, t): return a + (b - a) * t
def ease(t): t = min(1, max(0, t)); return t * t * (3 - 2 * t)
def mix(A, B, t):
    out = {}
    for k in A:
        a, b = A[k], B.get(k, A[k])
        if isinstance(a, tuple) != isinstance(b, tuple):
            a, b = (a if isinstance(a, tuple) else (a, 0.0)), (b if isinstance(b, tuple) else (b, 0.0))
        out[k] = tuple(lerp(x, y, t) for x, y in zip(a, b)) if isinstance(a, tuple) else lerp(a, b, t)
    return out


def run_pose(phase, lean=0.15):
    s = math.sin(phase)
    return dict(th_R=(-0.55 * s, 0.0), th_L=(0.55 * s, 0.0),
                sh_R=0.25 + 1.2 * max(0.0, s), sh_L=0.25 + 1.2 * max(0.0, -s),
                bt_R=0.1, bt_L=0.1,
                ua_R=(-0.15, 0.65 * s), ua_L=(0.15, -0.65 * s), fa_R=-1.3, fa_L=-1.3,
                torso=lean, head=-0.1, bob=0.045 * abs(math.cos(phase)))


def apply(P, p, f):
    for k, v in p.items():
        if k in ('bob',): continue
        if k in ('torso', 'head'):
            o = O[f'{P}_{k}']; o.rotation_euler = (0, v, 0)
        else:
            part, side = k.split('_')
            o = O[f'{P}_{part}{side}']
            if isinstance(v, tuple):
                o.rotation_euler = (v[1], v[0], 0) if part in ('th', 'sh') else (v[0], v[1], 0)
            else:
                o.rotation_euler = (0, v, 0)
        o.keyframe_insert('rotation_euler', frame=f)


# ---------------- Blue (H): runs +X with the ball, right (near) leg planted at contact, caught, goes down on his right side, toward the camera and clear of the slider
H_CONTACT = dict(th_R=(-0.35, 0.0), th_L=(0.55, 0.0), sh_R=0.18, sh_L=1.15, bt_R=0.1, bt_L=0.3,
                 ua_R=(-0.6, 0.9), ua_L=(0.7, -1.2), fa_R=-0.8, fa_L=-0.7, torso=0.2, head=0.1, bob=0)
H_DOWN = dict(th_R=(0.45, 0.0), th_L=(-0.35, 0.15), sh_R=0.45, sh_L=0.9, bt_R=0.2, bt_L=0.3,
              ua_R=(-0.5, -2.4), ua_L=(0.6, -2.3), fa_R=-0.4, fa_L=-0.4, torso=0.15, head=-0.45, bob=0)
H_SPEED = 2.0
def h_state(f):
    t = f / FPS; tc = FC / FPS
    if f <= FC:
        x = (t - tc) * H_SPEED; ph = (t - tc) * (2 * math.pi / 0.62) + 2.2   # phase chosen so the right leg is forward/planted at contact
        p = run_pose(ph)
        w = ease((f - (FC - 5)) / 5.0)
        p = mix(p, H_CONTACT, w)
        return (x, 0.0, 1.0 + p['bob']), (0.0, 0.12, 0.0), p
    u = ease((f - FC) / 13.0)
    p = mix(H_CONTACT, H_DOWN, u)
    x = 0.15 * u + 0.05 * ease((f - FC) / 2.0)
    y = -0.38 * u                        # goes down on the near side (toward camera), clear of the slider's body
    z = lerp(1.0, 0.30, u) - (0.03 * ease((f - FC - 13) / 10.0) if f > FC + 13 else 0)
    tilt = lerp(0.12, 1.22, u) + (0.06 * ease((f - FC - 13) / 10.0) if f > FC + 13 else 0)
    roll = lerp(0.0, 0.75, u)            # topples onto his right side, head toward the camera, away from the slider
    return (x, y, z), (roll, tilt, 0.0), p


# ---------------- Red (K): runs -X, drops into a slide (hip + trailing leg on the turf, near lead leg out), studs reach the knee
K_SLIDE = dict(th_L=(-1.0, 0.0), sh_L=(0.0, 0.0), bt_L=0.0,       # near lead leg, extended forward-up to knee height
               th_R=(-0.68, -0.1), sh_R=(0.0, 1.55), bt_R=0.3,     # far trailing leg: thigh along the turf, shin folded under (sideways)
               ua_L=(1.25, -0.35), fa_L=-0.5,                      # near arm out for balance
               ua_R=(-0.35, 1.35), fa_R=-0.15,                     # far arm back, hand to the turf
               torso=0.30, head=0.35, bob=0)
K_AFTER = dict(K_SLIDE); K_AFTER.update(th_L=(-0.92, 0.0), ua_L=(1.05, -0.1), head=0.2, torso=0.22)
K_RUN_V, K_SLIDE_V0, K_DECEL = 3.2, 3.2, 2.6
def k_slide_dx(ts):                      # distance travelled ts seconds into the slide (decelerating)
    vmin = 0.3; tb = (K_SLIDE_V0 - vmin) / K_DECEL          # constant decel down to a slow creep, then creep
    if ts <= tb: return K_SLIDE_V0 * ts - 0.5 * K_DECEL * ts * ts
    return K_SLIDE_V0 * tb - 0.5 * K_DECEL * tb * tb + vmin * (ts - tb)
K_Y = 0.12
K_XC = 1.0                               # root x at contact (tuned so the sole meets the knee; refined by the solver below)
def k_state(f, xc=None):
    xc = K_XC if xc is None else xc
    t = f / FPS; ts_c = (FC - FS) / FPS
    x_fs = xc + k_slide_dx(ts_c)
    if f < FS:
        x = x_fs + (FS - f) / FPS * K_RUN_V
        p = run_pose((FS - f) / FPS * (2 * math.pi / 0.6) + 0.4, lean=0.2)
        w = ease((f - (FS - 3)) / 3.0)
        p = mix(p, K_SLIDE, w * 0.5)
        z = lerp(1.0 + p['bob'], 0.62, w * w); tilt = lerp(0.18, -0.35, w); roll = 0.0
        return (x, 0.0, z), (roll, tilt, math.pi), p
    ts = (f - FS) / FPS
    x = x_fs - k_slide_dx(ts)
    w = ease((f - FS) / 4.0)
    p = mix(mix(run_pose(0.4, 0.2), K_SLIDE, 0.5), K_SLIDE, w)
    roll_j = 0.0
    if f <= FC:                          # keep the slide alive: lead leg rises to the knee, arms/head/torso work for balance
        s = (f - FS) / float(FC - FS); a = 1.0 - ease(s)
        p['th_L'] = (p['th_L'][0] + 0.2 * a, p['th_L'][1])
        p['ua_L'] = (p['ua_L'][0] + 0.16 * a * math.sin(f * 1.3), p['ua_L'][1] + 0.12 * a * math.sin(f * 0.9 + 1.0))
        p['ua_R'] = (p['ua_R'][0] + 0.08 * a * math.sin(f * 1.1 + 2.0), p['ua_R'][1] + 0.10 * a * math.sin(f * 0.7))
        p['head'] = p['head'] + 0.07 * a * math.sin(f * 1.1)
        p['torso'] = p['torso'] + 0.06 * math.sin(math.pi * s) + 0.04 * a * math.sin(f * 0.8)   # braces into the contact
        roll_j = 0.03 * a * math.sin(f * 0.9)
    if f > FC: p = mix(K_SLIDE, K_AFTER, ease((f - FC) / 8.0))
    z = lerp(0.62, 0.19, w); tilt = lerp(-0.35, -0.85, w); roll = lerp(0.0, 0.18, w) + roll_j
    return (x, K_Y * w, z), (roll, tilt, math.pi), p


def place(P, st, f):
    loc, rot, p = st
    r = O[f'{P}_root']; r.location = loc; r.rotation_euler = Euler(rot, 'XYZ')
    r.keyframe_insert('location', frame=f); r.keyframe_insert('rotation_euler', frame=f)
    apply(P, p, f)


def wp(name, off=(0, 0, 0)): return O[name].matrix_world @ Vector(off)


# solve K_XC so the lead sole touches the blue right knee at the contact frame
place('H', h_state(FC), FC)
for it in range(3):
    place('K', k_state(FC), FC); sc.frame_set(FC); bpy.context.view_layer.update()
    sole = wp('K_btL', (0.06, 0, -0.08)); knee = wp('H_shR')
    K_XC += (knee.x + 0.07) - sole.x; K_Y += (knee.y - 0.03) - sole.y

ZLIFT = {}
for f in range(NF):
    place('H', h_state(f), f); place('K', k_state(f), f)
    if f != FC:                         # ground clamp: no boot sinks into the turf (contact frame is solved above and stays exact)
        sc.frame_set(f); bpy.context.view_layer.update()
        for P in ('H', 'K'):
            need = max([0.055 - wp(f'{P}_bt{s}').z for s in 'LR'] + [0.13 - wp(f'{P}_head').z]
                       + [0.04 - wp(f'{P}_hand{s}').z for s in 'LR'])
            if need > 0:
                r = O[f'{P}_root']; r.location.z += need; r.keyframe_insert('location', frame=f)
                ZLIFT[f'{P}{f}'] = round(need, 3)

# ball: at the blue player's feet (far side), then rolls on after contact
ball = O['PROP_ball']
for f in range(NF):
    hx = h_state(min(f, FC))[0][0]
    if f <= FC: x = hx + 0.55
    else:
        ts = (f - FC) / FPS; x = h_state(FC)[0][0] + 0.55 + 1.2 * ts - 0.4 * ts * ts
    ball.location = (x, 0.42 + (0.55 * ease((f - FC) / 8.0) if f > FC else 0.0), 0.11); ball.rotation_euler = (0, x / 0.11, 0)   # squirts away behind the slider
    ball.keyframe_insert('location', frame=f); ball.keyframe_insert('rotation_euler', frame=f)

# skid mark grows behind the slide; turf bits kicked up from the trailing hip
ink = bpy.data.collections['INK']
skm = bpy.data.materials['M_skid']
me = bpy.data.meshes.new('FX_skid'); me.from_pydata([(0, -0.16, 0), (1, -0.2, 0), (1, 0.22, 0), (0, 0.18, 0)], [], [(0, 1, 2, 3)])
me.materials.append(skm); sk = bpy.data.objects.new('FX_skid', me); sc.collection.objects.link(sk)
def ksx(f): return k_state(f)[0][0]
x0 = ksx(FS)
for f in range(NF):
    xe = ksx(max(f, FS)) + 0.1
    sk.location = (xe, 0.05, 0.004); sk.scale = (max(0.001, x0 - xe + 0.25), 1, 1)
    sk.keyframe_insert('location', frame=f); sk.keyframe_insert('scale', frame=f)
tm, so = bpy.data.materials['M_turf'], bpy.data.materials['M_soil']
rnd = random.Random(5)
def blob(name, rad, mat):
    import bmesh
    m = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=8, v_segments=6, radius=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * rad[0], v.co.y * rad[1], v.co.z * rad[2]))
    bm.to_mesh(m); bm.free(); m.materials.append(mat)
    o = bpy.data.objects.new(name, m); ink.objects.link(o); return o
for i in range(30):
    s0 = rnd.randint(FS + 1, FC + 3); s = rnd.uniform(0.018, 0.034)
    o = blob(f'FX_turf{i:02d}', (s * 1.5, s, s * 0.8), tm if i % 3 else so)
    px, py = ksx(s0) + 0.25, rnd.uniform(-0.15, 0.25)
    vx, vy, vz = rnd.uniform(0.6, 1.8), rnd.uniform(-0.4, 0.4), rnd.uniform(1.2, 2.4)
    for f in range(NF):
        tt = (f - s0) / FPS
        z = 0.05 + vz * tt - 4.9 * tt * tt
        vis = 0 <= tt and z > 0
        o.location = (px + vx * tt, py + vy * tt, max(z, 0.01)) if vis else (px, py, -1)
        o.rotation_euler = (tt * 9 + i, tt * 7, i)
        o.hide_render = not vis
        o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f); o.keyframe_insert('hide_render', frame=f)

# (a) camera: three-quarter from the near side (sees the blue player's front, the red lead leg and the contact),
# follows the action and pushes in; low, 3 deg dutch
cam = O['CAM_main']; cam.rotation_mode = 'QUATERNION'
AZ = math.radians(40); DIRV = Vector((math.sin(AZ), -math.cos(AZ), 0))
ROLL = math.radians(3.0); CROP_CY = 485.0         # compose crops render rows ~140..830; keep the action centred in that band
PN = ['head', 'handL', 'handR', 'btL', 'btR', 'root', 'shR', 'shL', 'faL', 'faR']
WPT = {}
for f in range(NF):
    sc.frame_set(f); bpy.context.view_layer.update()
    WPT[f] = {P: [wp(f'{P}_{n}') for n in PN if f'{P}_{n}' in O] for P in 'HK'}
    WPT[f]['H'].append(wp('H_head', (0, 0, 0.12)))
    WPT[f]['K'].append(wp('K_head', (0, 0, 0.12)))
    if f <= FC: WPT[f]['H'].append(Vector((h_state(f)[0][0] + 0.55, 0.42, 0.11)))   # the ball
def lens_sched(f): return lerp(24, 34, ease(f / FC)) if f <= FC else lerp(34, 31, ease((f - FC) / 8.0))
LENS = [lens_sched(f) for f in range(NF)]
def lens_at(f): return LENS[f]
def camz_at(f): return lerp(0.8, 0.66, ease(f / FC))
CDIST = 4.0
def cam_pose(tx, tz, f):
    tgt = Vector((tx, 0.05, tz)); loc = tgt + DIRV * CDIST; loc.z = camz_at(f)
    d = (tgt - loc).normalized(); r = d.cross(Vector((0, 0, 1))).normalized(); u = r.cross(d)
    r2 = math.cos(ROLL) * r + math.sin(ROLL) * u; u2 = -math.sin(ROLL) * r + math.cos(ROLL) * u
    return tgt, loc, d, r2, u2
def proj(P, pose, f):
    tgt, loc, d, r2, u2 = pose; v = P - loc; z = v.dot(d); fp = lens_at(f) / 36.0 * 960
    return 270 + fp * v.dot(r2) / z, 480 - fp * v.dot(u2) / z
def bbox(pts_, pose, f):
    q = [proj(P, pose, f) for P in pts_]; xs = [a for a, b in q]; ys = [b for a, b in q]
    return min(xs), max(xs), min(ys), max(ys)
def smooth(a, sg=2.2):
    out = []
    for i in range(len(a)):
        ws = [(math.exp(-((j - i) ** 2) / (2 * sg * sg)), a[min(len(a) - 1, max(0, j))]) for j in range(i - 7, i + 8)]
        out.append(sum(w * v for w, v in ws) / sum(w for w, v in ws))
    return out
def solve_center(fit_lens):
    TX, TZ = [], []
    for f in range(NF):
        kw = ease((f - 17) / 7.0)
        tx = h_state(f)[0][0] * (1 - kw) + (h_state(f)[0][0] + k_state(f)[0][0]) / 2 * kw; tz = 0.9
        for it in range(8):
            pose = cam_pose(tx, tz, f); fp = lens_at(f) / 36.0 * 960
            hb = bbox(WPT[f]['H'], pose, f); ab = bbox(WPT[f]['H'] + WPT[f]['K'], pose, f)
            cx = lerp((hb[0] + hb[1]) / 2 + 40, (ab[0] + ab[1]) / 2, kw)    # blue alone: a little lead room to his right
            cy = lerp((hb[2] + hb[3]) / 2, (ab[2] + ab[3]) / 2, kw)
            tx += (cx - 270) * CDIST / (fp * math.cos(AZ)); tz -= (cy - CROP_CY) * CDIST / fp
            if fit_lens and f >= 23:          # both players in shot: zoom out just enough to keep them inside the frame
                wpx = ab[1] - ab[0]
                if wpx > 470: LENS[f] = max(16.0, LENS[f] * 470.0 / wpx)
        TX.append(tx); TZ.append(tz)
    return TX, TZ
solve_center(True)
LENS = smooth([min(a, b) for a, b in zip(LENS, smooth(LENS, 1.5))], 1.5)   # smooth the zoom without undoing the fit
TX, TZ = solve_center(False)
TX, TZ = smooth(TX), smooth(TZ)
FRAMING = []
def cam_at(f): return Vector((TX[f], 0.05, TZ[f])), lens_at(f), CDIST
for f in range(NF):
    pose = cam_pose(TX[f], TZ[f], f); tgt, loc = pose[0], pose[1]
    cam.location = loc
    q = (tgt - loc).to_track_quat('-Z', 'Y'); cam.rotation_quaternion = q @ Quaternion((0, 0, 1), ROLL)
    cam.data.lens = lens_at(f)
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_quaternion', frame=f); cam.data.keyframe_insert('lens', frame=f)
    FRAMING.append([round(v) for v in bbox(WPT[f]['H'] + (WPT[f]['K'] if f >= 20 else []), pose, f)])

# rim light follows behind the action
rim = O['LGT_rim']
for f in range(NF):
    tgt = cam_at(f)[0]; rim.location = tgt + Vector((-1.2, 4.2, 2.8))
    rim.rotation_euler = (tgt + Vector((0, 0, -0.1)) - rim.location).to_track_quat('-Z', 'Y').to_euler()
    rim.keyframe_insert('location', frame=f); rim.keyframe_insert('rotation_euler', frame=f)

# every key LINEAR: per-frame poses are computed above, no overshoot between keys
for ob in list(O) + [cam.data]:
    ad = ob.animation_data
    if ad and ad.action:
        try:
            for fc_ in ad.action.fcurves:
                for kp in fc_.keyframe_points: kp.interpolation = 'LINEAR'
        except AttributeError:
            pass

# 2D anchors per frame (render px, 540x960) for the compose layer
pts = {}
for f in range(NF):
    sc.frame_set(f); bpy.context.view_layer.update()
    def px(v):
        c = world_to_camera_view(sc, cam, v); return [round(c.x * 540, 1), round((1 - c.y) * 960, 1)]
    pts[f] = dict(H_head=px(wp('H_head', (0, 0, 0.12))), K_head=px(wp('K_head', (0, 0, 0.12))), H_knee=px(wp('H_shR')),
                  K_sole=px(wp('K_btL', (0.06, 0, -0.08))), K_hip=px(wp('K_root')), H_foot=px(wp('H_btR')),
                  K_foot=px(wp('K_btR')), H_hip=px(wp('H_root')))
sc.frame_set(FC)
gap = (wp('K_btL', (0.06, 0, -0.08)) - wp('H_shR'))
result = dict(K_XC=round(K_XC, 3), contact_gap=[round(v, 3) for v in gap], pts=pts, framing=FRAMING, zlift=ZLIFT)
