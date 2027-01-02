# Renders the three shots of cartoon-test-4 "on twos": 12 unique frames per second, 720x1280, Cycles CPU.
#   python shots.py                 render every frame into work/frames/
#   python shots.py --part 0/2      render every 2nd frame starting at 0 (run two of these side by side)
#   python shots.py --frames 10,60  just those frame numbers (previews)
#   python shots.py --check         no render: print where every figure sits on screen (caption-band check)
import bpy, sys, os, math, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
import lib
from lib import *
from bpy_extras.object_utils import world_to_camera_view

ARGS = sys.argv[1:]


def arg(name, default=None):
    return ARGS[ARGS.index(name) + 1] if name in ARGS else default


FPS = 12
TIM = json.load(open(os.path.join(lib.HERE, 'vo/times.json')))
S1B, S2, S3, END = TIM['s1b'], TIM['s2'], TIM['s3'], TIM['END']
T_CONTACT = TIM['contact']
NF = int(round(END * FPS))
OUT = os.path.join(lib.HERE, arg('--out', 'work/frames'))
os.makedirs(OUT, exist_ok=True)

V_WALK, V_JOG = 0.98, 5.9            # ground speed the clips imply (measured from the planted foot)
T_WALK, T_JOG = 40 / 30, 28 / 30     # loop lengths in seconds

SCALE = float(arg('--scale', 1.0))
sc = setup_render(int(720 * SCALE), int(1280 * SCALE), samples=int(arg('--samples', 10)))
if arg('--threads'):
    sc.render.threads_mode = 'FIXED'
    sc.render.threads = int(arg('--threads'))
if arg('--out'):
    pass

# ------------------------------------------------------------------ cast
keane = make_figure('Keane', RED, '#F2EEE6', INK, 'KEANE', 16, hair_col=UMBER)
haal = make_figure('Haaland', SKY, '#F2EEE6', '#27415E', 'HAALAND', 15, hair_col='#B7975F')
ref = make_figure('Referee', '#3B3835', '#3B3835', '#3B3835', hair_col=SOOT, boot_col='#0E0C0B')


def show(fig, on):
    for o in fig.children:
        o.hide_render = not on


# ball: white, twelve ink patches
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.11, segments=24, ring_count=12)
ball = bpy.context.object
bpy.ops.object.shade_smooth()
ball.data.materials.append(toon('ball', '#F4EFE4', emit=0.18))
ball.data.materials.append(outline_mat())
m = ball.modifiers.new('Outline', 'SOLIDIFY')
m.thickness, m.offset, m.use_flip_normals, m.use_rim, m.material_offset = 0.009, 1, True, False, 1
phi = (1 + 5 ** 0.5) / 2
patch_mat = toon('ballpatch', INK, emit=0.03)
for v in [(0, 1, phi), (0, -1, phi), (0, 1, -phi), (0, -1, -phi), (1, phi, 0), (-1, phi, 0), (1, -phi, 0), (-1, -phi, 0),
          (phi, 0, 1), (-phi, 0, 1), (phi, 0, -1), (-phi, 0, -1)]:
    d = Vector(v).normalized()
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.046, segments=12, ring_count=6, location=d * 0.069)
    p = bpy.context.object
    p.data.materials.append(patch_mat)
    p.parent = ball

# red card
bpy.ops.mesh.primitive_cube_add(size=1)
card = bpy.context.object
card.scale = (0.125, 0.005, 0.17)
card.data.materials.append(toon('card', '#E0222B', emit=0.55))
card.data.materials.append(outline_mat())
m = card.modifiers.new('Outline', 'SOLIDIFY')
m.thickness, m.offset, m.use_flip_normals, m.use_rim, m.material_offset = 0.012, 1, True, False, 1

# ------------------------------------------------------------------ stadium (generic: no real ground, no crests, no ads)
world('#0E1118', 1.0)
bpy.ops.mesh.primitive_plane_add(size=1)
pitch = bpy.context.object
pitch.scale = (400, 400, 1)
pm = bpy.data.materials.new('pitch')
pm.use_nodes = True
nt = pm.node_tree
bsdf = nt.nodes['Principled BSDF']
bsdf.inputs['Roughness'].default_value = 1.0
geo = nt.nodes.new('ShaderNodeNewGeometry')
sep = nt.nodes.new('ShaderNodeSeparateXYZ')
mth = nt.nodes.new('ShaderNodeMath')
mth.operation = 'MULTIPLY'
mth.inputs[1].default_value = 1 / 11.0
frac = nt.nodes.new('ShaderNodeMath')
frac.operation = 'FRACT'
gt = nt.nodes.new('ShaderNodeMath')
gt.operation = 'GREATER_THAN'
gt.inputs[1].default_value = 0.5
mix = nt.nodes.new('ShaderNodeMix')
mix.data_type = 'RGBA'
mix.inputs['A'].default_value = hexc('#3F5F45')
mix.inputs['B'].default_value = hexc('#36533E')
nt.links.new(geo.outputs['Position'], sep.inputs[0])
nt.links.new(sep.outputs['X'], mth.inputs[0])
nt.links.new(mth.outputs[0], frac.inputs[0])
nt.links.new(frac.outputs[0], gt.inputs[0])
nt.links.new(gt.outputs[0], mix.inputs['Factor'])
nt.links.new(mix.outputs['Result'], bsdf.inputs['Base Color'])
pitch.data.materials.append(pm)
line_mat = emission('line', '#E9E3D3', 0.75)


def quad(x0, y0, x1, y1, z=0.004, mat=line_mat):
    bpy.ops.mesh.primitive_plane_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, z))
    o = bpy.context.object
    o.scale = (abs(x1 - x0), abs(y1 - y0), 1)
    o.data.materials.append(mat)
    return o


PX, PY = 52.5, 34.0
for y in (-PY, PY):
    quad(-PX, y - 0.06, PX, y + 0.06)
for x in (-PX, PX, 0):
    quad(x - 0.06, -PY, x + 0.06, PY)
bpy.ops.mesh.primitive_torus_add(major_radius=9.15, minor_radius=0.06, major_segments=96, minor_segments=4, location=(0, 0, 0.0))
bpy.context.object.scale = (1, 1, 0.05)
bpy.context.object.data.materials.append(line_mat)

# crowd: unlit speckle in palette colours, meant to sit out of focus
cm = bpy.data.materials.new('crowd')
cm.use_nodes = True
nt = cm.node_tree
nt.nodes.clear()
out = nt.nodes.new('ShaderNodeOutputMaterial')
em = nt.nodes.new('ShaderNodeEmission')
vor = nt.nodes.new('ShaderNodeTexVoronoi')
vor.inputs['Scale'].default_value = 2.6
tc = nt.nodes.new('ShaderNodeTexCoord')
ramp = nt.nodes.new('ShaderNodeValToRGB')
ramp.color_ramp.interpolation = 'CONSTANT'
cols = [SOOT, UMBER, '#2B2826', ASH, SKIN, SOOT, RED, '#2B2826', PAPER, UMBER, SKY, SOOT]
els = ramp.color_ramp.elements
els[0].position, els[0].color = 0.0, hexc(cols[0])
els[1].position, els[1].color = 1 / len(cols), hexc(cols[1])
for i in range(2, len(cols)):
    e = els.new(i / len(cols))
    e.color = hexc(cols[i])
nt.links.new(tc.outputs['Object'], vor.inputs['Vector'])
nt.links.new(vor.outputs['Color'], ramp.inputs['Fac'])
nt.links.new(ramp.outputs['Color'], em.inputs['Color'])
em.inputs['Strength'].default_value = 0.13
nt.links.new(em.outputs[0], out.inputs['Surface'])
roof_mat = emission('roof', '#17181C', 1.0)
board_mat = emission('board', '#CFC3A8', 0.5)
board2 = emission('board2', '#2B2826', 1.0)


def stand(cx, cy, length, rot):
    """Raked stand: sloped crowd face, dark roof slab, plain perimeter boards."""
    import bmesh
    me = bpy.data.meshes.new('stand')
    bm = bmesh.new()
    L = length / 2
    v = [bm.verts.new(p) for p in ((-L, 0, 1.2), (L, 0, 1.2), (L, 26, 17), (-L, 26, 17))]
    bm.faces.new(v)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new('stand', me)
    bpy.context.scene.collection.objects.link(o)
    o.location = (cx, cy, 0)
    o.rotation_euler = (0, 0, rot)
    o.data.materials.append(cm)
    for (y0, z0, y1, z1, mat) in ((8, 19.5, 28, 22.5, roof_mat), (-0.6, 0.0, -0.6, 1.0, board_mat), (26, 17, 28, 19.6, roof_mat)):
        me2 = bpy.data.meshes.new('part')
        bm = bmesh.new()
        if y0 == y1:
            vs = [bm.verts.new(p) for p in ((-L, y0, z0), (L, y0, z0), (L, y0, z1), (-L, y0, z1))]
        else:
            vs = [bm.verts.new(p) for p in ((-L, y0, z0), (L, y0, z0), (L, y1, z1), (-L, y1, z1))]
        bm.faces.new(vs)
        bm.to_mesh(me2)
        bm.free()
        o2 = bpy.data.objects.new('part', me2)
        bpy.context.scene.collection.objects.link(o2)
        o2.location = (cx, cy, 0)
        o2.rotation_euler = (0, 0, rot)
        o2.data.materials.append(mat)


stand(0, PY + 7, 150, 0)
stand(0, -PY - 7, 150, math.pi)
stand(PX + 8, 0, 110, -math.pi / 2)
stand(-PX - 8, 0, 110, math.pi / 2)

# floodlights: four banks with a soft halo; the actual light is four cool suns from the same corners + a warm fill
halo = bpy.data.materials.new('halo')
halo.use_nodes = True
nt = halo.node_tree
nt.nodes.clear()
out = nt.nodes.new('ShaderNodeOutputMaterial')
em = nt.nodes.new('ShaderNodeEmission')
em.inputs['Color'].default_value = hexc('#DCE9FF')
tr = nt.nodes.new('ShaderNodeBsdfTransparent')
tcn = nt.nodes.new('ShaderNodeTexCoord')
gr = nt.nodes.new('ShaderNodeTexGradient')
gr.gradient_type = 'SPHERICAL'
mp = nt.nodes.new('ShaderNodeMapping')
mp.inputs['Location'].default_value = (-1, -1, 0)
mp.inputs['Scale'].default_value = (2, 2, 2)
pw = nt.nodes.new('ShaderNodeMath')
pw.operation = 'POWER'
pw.inputs[1].default_value = 2.6
ms = nt.nodes.new('ShaderNodeMixShader')
nt.links.new(tcn.outputs['UV'], mp.inputs['Vector'])
nt.links.new(mp.outputs[0], gr.inputs['Vector'])
nt.links.new(gr.outputs['Fac'], pw.inputs[0])
nt.links.new(pw.outputs[0], ms.inputs['Fac'])
nt.links.new(tr.outputs[0], ms.inputs[1])
nt.links.new(em.outputs[0], ms.inputs[2])
em.inputs['Strength'].default_value = 3.0
nt.links.new(ms.outputs[0], out.inputs['Surface'])
halos = []
for sx in (-1, 1):
    for sy in (-1, 1):
        for k in (-1, 1):
            bpy.ops.mesh.primitive_plane_add(size=13, location=(sx * (PX - 8 + k * 9), sy * (PY + 36), 29))
            h = bpy.context.object
            h.data.materials.append(halo)
            h.visible_shadow = False
            halos.append(h)
        s = add_light('SUN', (sx * 42, sy * 42, 95), (0, 0, 0), 1.0, '#DDE8FF', size=2.5)
add_light('SUN', (-10, -30, 40), (0, 0, 0), 0.9, '#FFE9C8', size=6)

cam = add_camera(50)
cam.data.dof.use_dof = True
cam.data.clip_end = 400


# ------------------------------------------------------------------ helpers
def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, x):
    return a + (b - a) * x


def set_cam(pos, target, lens=50, ground=None, gy=0.615, fstop=2.0, focus=None):
    """Aim the camera, then lens-shift so `ground` (a point on the pitch under the main figure) sits at `gy`
    of the frame height from the top: feet stay above the caption band without tilting the camera."""
    cam.location = pos
    look_at(cam, target)
    cam.data.lens = lens
    cam.data.shift_y = 0.0
    cam.data.dof.aperture_fstop = fstop
    cam.data.dof.focus_distance = (Vector(focus if focus else target) - Vector(pos)).length
    if ground is not None:
        bpy.context.view_layer.update()
        y0 = 1 - world_to_camera_view(sc, cam, Vector(ground)).y
        cam.data.shift_y = 0.1
        bpy.context.view_layer.update()
        y1 = 1 - world_to_camera_view(sc, cam, Vector(ground)).y
        cam.data.shift_y = 0.1 * (gy - y0) / (y1 - y0)
    for h in halos:       # halos are billboards
        look_at(h, pos)


def set_ball(x, y, roll):
    ball.location = (x, y, 0.11)
    ball.rotation_euler = (0.3, roll, 0.5)


def hide_all():
    for f in (keane, haal, ref):
        show(f, False)
    ball.hide_render = True
    for c in ball.children:
        c.hide_render = True
    card.hide_render = True


def show_ball():
    ball.hide_render = False
    for c in ball.children:
        c.hide_render = False


# slow motion for the challenge: sim time runs at 1x, then eases down to SLOW from T_SLOW0..T_SLOW1
T_SLOW0, T_SLOW1, SLOW = T_CONTACT - 1.75, T_CONTACT - 1.35, 0.42


def rate(t):
    return lerp(1.0, SLOW, ease((t - T_SLOW0) / (T_SLOW1 - T_SLOW0)))


def sim(t, _c={}):
    """Integrated sim time since S2 for shot 2."""
    k = round(t * 240)
    if not _c:
        acc, _c[round(S2 * 240)] = 0.0, 0.0
        for i in range(round(S2 * 240) + 1, round(END * 240) + 2):
            acc += rate(i / 240) / 240
            _c[i] = acc
    return _c[max(min(k, max(_c)), min(_c))]


SLIDE_AT = 0.45                      # sim seconds from slide start to contact (lead foot fully extended)
S_CONTACT = sim(T_CONTACT)
S_SLIDE = S_CONTACT - SLIDE_AT
KY = 0.15                            # Keane runs a touch behind Haaland's line so his lead foot meets the far (right) leg


def keane_s2(s):
    """(pose, x) for shot 2 at sim time s. Jog loop ends exactly on frame 1 = first frame of Slide_Start."""
    if s < S_SLIDE:
        ph = (s - S_SLIDE) / T_JOG
        return sample_loop('Jog_Fwd_Loop', ph), -V_JOG * (S_SLIDE - s)
    tau = s - S_SLIDE
    tb = min(tau, 0.75)
    x = V_JOG * tb - 0.5 * 5.5 * tb * tb + max(0.0, tau - 0.75) * (V_JOG - 5.5 * 0.75)
    fr = 1 + tau * 30
    return (sample('Slide_Start', fr) if fr <= 26 else sample_loop('Slide_Loop', (fr - 26) / 60)), x


_, XK_C = keane_s2(S_CONTACT)
XH_C = XK_C + 0.95 + 0.10            # Haaland's body centre at contact: lead foot reaches his planted leg


def stage(t):
    """Pose everything for time t (seconds). Returns the figures that must stay clear of the caption band."""
    hide_all()
    if t < S1B:
        # ---- shot 1a: behind Keane as he walks at Haaland, who has the ball; slow push-in
        show(keane, True)
        show(haal, True)
        show_ball()
        xk = -5.0 + V_WALK * t
        apply_pose(keane, sample_loop('Walk_Loop', t / T_WALK))
        place(keane, xk, 0, -90)
        xh = 6.2 + V_WALK * 0.55 * t
        apply_pose(haal, sample_loop('Walk_Loop', 0.3 + 0.55 * t / T_WALK))
        place(haal, xh, -1.6, -90)
        set_ball(xh + 0.55, -1.45, (xh + 0.55) / 0.11)
        d = lerp(6.8, 5.2, ease(t / S1B))
        set_cam((xk - d, -0.75, 1.55), (xk + 2.0, -0.3, 1.0), lens=lerp(40, 44, ease(t / S1B)), ground=(xk, 0, 0), gy=0.565, fstop=1.4, focus=(xk, 0, 1.2))
        return [keane, haal]
    if t < S2:
        # ---- shot 1b: low tracking shot, Keane breaks into a run; camera swings from behind to his flank
        show(keane, True)
        u = (t - S1B) / (S2 - S1B)
        k = 0.8
        xk = -18 + V_JOG * k * (t - S1B)
        apply_pose(keane, sample_loop('Jog_Fwd_Loop', k * (t - S1B) / T_JOG))
        place(keane, xk, 0, -90)
        a = math.radians(lerp(198, 236, ease(u)))       # 180 = dead behind, 270 = square on his right flank
        r = lerp(6.4, 5.9, u)
        set_cam((xk + r * math.cos(a), r * math.sin(a), 0.95), (xk + 0.35, 0, 1.02), lens=50, ground=(xk, 0, 0), gy=0.585, fstop=1.6, focus=(xk, 0, 1.1))
        return [keane]
    if t < S3:
        # ---- shot 2: side-on. Camera trucks with Keane, Haaland comes into frame, slow motion into the slide, contact, cut
        show(keane, True)
        show(haal, True)
        show_ball()
        s = sim(t)
        pose, xk = keane_s2(s)
        apply_pose(keane, pose)
        place(keane, xk, KY, -90)
        xh = XH_C + V_WALK * (S_CONTACT - s)
        hp = sample_loop('Walk_Loop', 0.62 + (s - S_CONTACT) / T_WALK)
        if s > S_CONTACT:                                # first beat of the reaction only, then the cut
            hp = blend(hp, sample('Hit_Knockback', 2), min(0.6, (s - S_CONTACT) * 9))
            xh = XH_C + 1.2 * (s - S_CONTACT)
        apply_pose(haal, hp)
        place(haal, xh, 0, 90)
        bx = xh - 0.62 if s < S_CONTACT else XH_C - 0.62 + 6.0 * (s - S_CONTACT)
        set_ball(bx, -0.42, -bx / 0.11)
        gap = xh - xk
        u = ease((t - (T_SLOW0 - 0.7)) / 0.9)            # from "following Keane" to "two-shot"
        D = lerp(6.8, max(7.0, min(13.5, (gap / 2 + 1.3) / 0.2025)), u)
        lead = lerp(0.55, gap / 2, u)
        lead = min(lead, 0.2025 * D - 1.3)
        cx = xk + lead
        set_cam((cx - 0.12 * D, -D, 1.25), (cx, 0, 0.98), lens=50, ground=(cx, -0.45, 0), gy=0.61, fstop=2.0, focus=(cx, 0, 1.0))
        return [keane, haal]
    # ---- shot 3: low angle. Red card goes up with overshoot; Keane walks off
    show(keane, True)
    show(ref, True)
    card.hide_render = False
    tt = t - S3
    place(ref, 0, 0, 180)
    tau = max(0.0, tt - 0.10)
    u = 1 - math.exp(-6.0 * tau) * math.cos(9.0 * tau) if tau > 0 else 0.0
    neutral_pose(ref)
    apply_pose(ref, {})                                   # (neutral_pose already wrote the base)
    rotate_bone(ref, 'spine_02', (1, 0, 0), -3.5 * u)     # weight goes back as the arm goes up
    rotate_bone(ref, 'upperarm_r', (0, 1, 0), 74 - 90)    # from the relaxed 74 deg to straight down
    rotate_bone(ref, 'upperarm_r', (1, 0, 0), -(18 + 150 * u))
    rotate_bone(ref, 'lowerarm_r', (1, 0, 0), -(62 * (1 - min(1.0, u)) + 6))
    bpy.context.view_layer.update()
    hm = ref.matrix_world @ ref.pose.bones['hand_r'].matrix
    tip = ref.matrix_world @ ref.pose.bones['middle_01_r'].matrix
    up = (tip.translation - hm.translation).normalized()
    cpos = hm.translation + up * 0.20
    campos = Vector((0.6, -5.3, 0.5))
    n = (campos - cpos)
    n -= up * n.dot(up)
    n.normalize()
    cpos = cpos + n * 0.03
    xax = n.cross(up).normalized()
    card.matrix_world = Matrix(((xax.x, n.x, up.x, cpos.x), (xax.y, n.y, up.y, cpos.y), (xax.z, n.z, up.z, cpos.z), (0, 0, 0, 1))) @ Matrix.Diagonal((0.125, 0.005, 0.17, 1))
    # Keane, back to us, walking away with his head down
    dist = 1.2 + V_WALK * tt
    hd = facing(22)
    apply_pose(keane, sample_loop('Walk_Loop', 0.1 + tt / T_WALK))
    place(keane, -1.25 + hd.x * dist, 1.6 + hd.y * dist, 22)
    rotate_bone(keane, 'neck_01', (1, 0, 0), 16)
    rotate_bone(keane, 'Head', (1, 0, 0), 12)
    set_cam(campos - Vector((0, 0.25, 0)) * ease(tt / 2.0) * -1, (0.05, 0, 1.42), lens=lerp(30, 32, ease(tt / 2.0)), ground=(0, -0.2, 0), gy=0.615, fstop=2.8, focus=(0, 0, 1.4))
    return [ref, keane]


BAND_TOP = 0.655   # captions live below this fraction of the frame height (from the top)


def screen_extent(figs):
    bpy.context.view_layer.update()
    ys, xs = [], []
    for f in figs:
        for pb in f.pose.bones:
            for p in (pb.head, pb.tail):
                v = world_to_camera_view(sc, cam, f.matrix_world @ p)
                ys.append(1 - v.y)
                xs.append(v.x)
    return min(ys), max(ys), min(xs), max(xs)


frames = list(range(NF))
if arg('--frames'):
    frames = [int(x) for x in arg('--frames').split(',')]
if arg('--part'):
    i, n = [int(x) for x in arg('--part').split('/')]
    frames = [f for f in frames if f % n == i]

if '--check' in ARGS:
    worst = 0
    prev = {}
    slip = {}
    for f in range(NF):
        figs = stage(f / FPS)
        y0, y1, x0, x1 = screen_extent(figs)
        shot = 0 if f / FPS < S1B else 1 if f / FPS < S2 else 2 if f / FPS < S3 else 3
        for fg in figs:
            for b in ('ball_l', 'ball_r'):
                p = fg.matrix_world @ fg.pose.bones[b].head
                key = (shot, fg.name, b)
                if key in prev and prev[key].z < 0.035 and p.z < 0.035:
                    d = (Vector((p.x, p.y)) - Vector((prev[key].x, prev[key].y))).length
                    slip[(shot, fg.name)] = max(slip.get((shot, fg.name), 0), d)
                prev[key] = p.copy()
        worst = max(worst, y1)
        flag = '  <-- in caption band' if y1 > BAND_TOP - 0.012 else ''
        if f % 10 == 0 or (flag and f % 3 == 0) or "--all" in ARGS:
            print(f'f{f:03d} t={f / FPS:5.2f} top={y0:.3f} bottom={y1:.3f} x={x0:.2f}..{x1:.2f}{flag}')
    print('lowest joint at', round(worst, 3), 'band top', BAND_TOP)
    print('max planted-foot slip per 1/12 s (m):', {k: round(v, 3) for k, v in slip.items()})
    sys.exit()

t0 = time.time()
times = []
for f in frames:
    path = os.path.join(OUT, f'f_{f:04d}.png')
    if os.path.exists(path) and '--force' not in ARGS:
        continue
    t1 = time.time()
    stage(f / FPS)
    sc.frame_set(f)
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    times.append(time.time() - t1)
    print(f'FRAME {f} {times[-1]:.1f}s', flush=True)
if times:
    print(f'DONE {len(times)} frames, mean {sum(times) / len(times):.2f} s/frame, wall {time.time() - t0:.0f}s', flush=True)
    with open(os.path.join(lib.HERE, f'work/render_stats_{arg("--part", "all").replace("/", "of")}.json'), 'w') as fh:
        json.dump({'frames': len(times), 'mean_s': sum(times) / len(times), 'wall_s': time.time() - t0, 'per_frame': times}, fh)
