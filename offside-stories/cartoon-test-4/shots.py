# Round 2. Renders the shots of cartoon-test-4 "on twos": 12 unique frames per second, 720x1280, Cycles CPU.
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
OUT = os.path.join(lib.HERE, arg('--out', 'work/frames2'))
os.makedirs(OUT, exist_ok=True)

V_WALK, V_JOG = 0.98 * 1.045, 5.9 * 1.045            # ground speed the clips imply (measured from the planted foot)
T_WALK, T_JOG = 40 / 30, 28 / 30     # loop lengths in seconds

SCALE = float(arg('--scale', 1.0))
sc = setup_render(int(720 * SCALE), int(1280 * SCALE), samples=int(arg('--samples', 8)))
sc.cycles.denoising_quality = 'BALANCED'      # round 2: cheaper denoise pays for the bigger figures
sc.cycles.denoising_prefilter = 'FAST'
if arg('--dq'):
    sc.cycles.denoising_quality = arg('--dq')
if arg('--dp'):
    sc.cycles.denoising_prefilter = arg('--dp')
if arg('--bvh'):
    sc.cycles.debug_bvh_type = arg('--bvh')
if arg('--threads'):
    sc.render.threads_mode = 'FIXED'
    sc.render.threads = int(arg('--threads'))
if arg('--out'):
    pass

# ------------------------------------------------------------------ cast
keane = make_figure('Keane', RED, '#F2EEE6', INK, 'KEANE', 16, hair_col=UMBER)
haal = make_figure('Haaland', SKY, '#F2EEE6', '#27415E', 'HAALAND', 15, hair_col='#B7975F')
ref = make_figure('Referee', '#55514C', '#403D39', '#403D39', hair_col=SOOT, boot_col='#0E0C0B')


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
world('#0B0E15', 1.0)


def _n(nt, kind, **kw):
    n = nt.nodes.new(kind)
    for k, v in kw.items():
        setattr(n, k, v)
    return n


def _math(nt, op, a, b=None, clamp=False):
    n = _n(nt, 'ShaderNodeMath', operation=op, use_clamp=clamp)
    for i, x in enumerate((a, b)):
        if x is None:
            continue
        if isinstance(x, (int, float)):
            n.inputs[i].default_value = x
        else:
            nt.links.new(x, n.inputs[i])
    return n.outputs[0]


# pitch: mowing stripes 5.5 m wide across the pitch, soft mottling and a fine grain
bpy.ops.mesh.primitive_plane_add(size=1)
pitch = bpy.context.object
pitch.scale = (400, 400, 1)
pm = bpy.data.materials.new('pitch')
pm.use_nodes = True
nt = pm.node_tree
bsdf = nt.nodes['Principled BSDF']
bsdf.inputs['Roughness'].default_value = 1.0
geo = _n(nt, 'ShaderNodeNewGeometry')
sep = _n(nt, 'ShaderNodeSeparateXYZ')
nt.links.new(geo.outputs['Position'], sep.inputs[0])
stripe = _math(nt, 'GREATER_THAN', _math(nt, 'FRACT', _math(nt, 'MULTIPLY', sep.outputs['X'], 1 / 6.0)), 0.5)
cross = _math(nt, 'GREATER_THAN', _math(nt, 'FRACT', _math(nt, 'MULTIPLY', sep.outputs['Y'], 1 / 6.0)), 0.5)
mix = _n(nt, 'ShaderNodeMix', data_type='RGBA')
mix.inputs['A'].default_value = hexc('#41773F')
mix.inputs['B'].default_value = hexc('#2F6236')
nt.links.new(stripe, mix.inputs['Factor'])
grain = _n(nt, 'ShaderNodeTexNoise')
grain.inputs['Scale'].default_value = 16.0
grain.inputs['Detail'].default_value = 2.0
mott = _n(nt, 'ShaderNodeTexNoise')
mott.inputs['Scale'].default_value = 0.55
mott.inputs['Detail'].default_value = 3.0
for tx in (grain, mott):
    nt.links.new(geo.outputs['Position'], tx.inputs['Vector'])
gain = _math(nt, 'MULTIPLY', _math(nt, 'ADD', _math(nt, 'MULTIPLY', grain.outputs[0], 0.50), 0.75),
             _math(nt, 'ADD', _math(nt, 'MULTIPLY', mott.outputs[0], 0.30), 0.85))
gain = _math(nt, 'MULTIPLY', gain, _math(nt, 'ADD', _math(nt, 'MULTIPLY', cross, 0.10), 0.95))
mul = _n(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
mul.inputs['Factor'].default_value = 1.0
nt.links.new(mix.outputs['Result'], mul.inputs['A'])
nt.links.new(gain, mul.inputs['B'])
nt.links.new(mul.outputs['Result'], bsdf.inputs['Base Color'])
pitch.data.materials.append(pm)
line_mat = emission('line', '#E9E3D3', 0.70)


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

# crowd: soft round blobs on a dark base, low contrast, darker towards the roof. Meant to sit far out of focus.
cm = bpy.data.materials.new('crowd')
cm.use_nodes = True
nt = cm.node_tree
nt.nodes.clear()
out = _n(nt, 'ShaderNodeOutputMaterial')
em = _n(nt, 'ShaderNodeEmission')
tc = _n(nt, 'ShaderNodeTexCoord')
vor = _n(nt, 'ShaderNodeTexVoronoi')
vor.inputs['Scale'].default_value = 0.95
nt.links.new(tc.outputs['Object'], vor.inputs['Vector'])
ramp = _n(nt, 'ShaderNodeValToRGB')
ramp.color_ramp.interpolation = 'CONSTANT'
cols = ['#4A4440', '#5B3A24', '#34302D', '#7A746A', '#94735A', '#3E3A37', '#8A3034', '#34302D', '#A39A86', '#5B3A24', '#55768F', '#443F3B']
els = ramp.color_ramp.elements
els[0].position, els[0].color = 0.0, hexc(cols[0])
els[1].position, els[1].color = 1 / len(cols), hexc(cols[1])
for i in range(2, len(cols)):
    e = els.new(i / len(cols))
    e.color = hexc(cols[i])
nt.links.new(vor.outputs['Color'], ramp.inputs['Fac'])
mr = _n(nt, 'ShaderNodeMapRange', interpolation_type='SMOOTHSTEP')
mr.inputs['From Min'].default_value, mr.inputs['From Max'].default_value = 0.10, 0.62
mr.inputs['To Min'].default_value, mr.inputs['To Max'].default_value = 0.62, 0.0
nt.links.new(vor.outputs['Distance'], mr.inputs['Value'])
cmix = _n(nt, 'ShaderNodeMix', data_type='RGBA')
cmix.inputs['A'].default_value = hexc('#1A181B')
nt.links.new(mr.outputs[0], cmix.inputs['Factor'])
nt.links.new(ramp.outputs['Color'], cmix.inputs['B'])
big = _n(nt, 'ShaderNodeTexNoise')
big.inputs['Scale'].default_value = 0.07
nt.links.new(tc.outputs['Object'], big.inputs['Vector'])
sepc = _n(nt, 'ShaderNodeSeparateXYZ')
nt.links.new(tc.outputs['Object'], sepc.inputs[0])
hfall = _n(nt, 'ShaderNodeMapRange')
hfall.inputs['From Min'].default_value, hfall.inputs['From Max'].default_value = 1.2, 17.0
hfall.inputs['To Min'].default_value, hfall.inputs['To Max'].default_value = 1.0, 0.45
nt.links.new(sepc.outputs['Z'], hfall.inputs['Value'])
cstr = _math(nt, 'MULTIPLY', _math(nt, 'MULTIPLY', _math(nt, 'ADD', _math(nt, 'MULTIPLY', big.outputs[0], 0.7), 0.6), hfall.outputs[0]), 0.13)
nt.links.new(cmix.outputs['Result'], em.inputs['Color'])
nt.links.new(cstr, em.inputs['Strength'])
nt.links.new(em.outputs[0], out.inputs['Surface'])
roof_mat = emission('roof', '#14151A', 1.0)
board_mat = emission('board', '#8E8674', 0.5)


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


def soft_disc(name, col, strength=1.0, power=1.6):
    """Camera-only disc with a soft radial edge; its opacity is the object colour's alpha."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = _n(nt, 'ShaderNodeOutputMaterial')
    em = _n(nt, 'ShaderNodeEmission')
    em.inputs['Color'].default_value = hexc(col)
    em.inputs['Strength'].default_value = strength
    tr = _n(nt, 'ShaderNodeBsdfTransparent')
    tcn = _n(nt, 'ShaderNodeTexCoord')
    gr = _n(nt, 'ShaderNodeTexGradient', gradient_type='SPHERICAL')
    mp = _n(nt, 'ShaderNodeMapping')
    mp.inputs['Location'].default_value = (-1, -1, 0)
    mp.inputs['Scale'].default_value = (2, 2, 2)
    oi = _n(nt, 'ShaderNodeObjectInfo')
    nt.links.new(tcn.outputs['UV'], mp.inputs['Vector'])
    nt.links.new(mp.outputs[0], gr.inputs['Vector'])
    fac = _math(nt, 'MULTIPLY', _math(nt, 'POWER', gr.outputs['Fac'], power), oi.outputs['Alpha'])
    ms = _n(nt, 'ShaderNodeMixShader')
    nt.links.new(fac, ms.inputs['Fac'])
    nt.links.new(tr.outputs[0], ms.inputs[1])
    nt.links.new(em.outputs[0], ms.inputs[2])
    nt.links.new(ms.outputs[0], out.inputs['Surface'])
    return m


def disc(mat, size=1.0):
    bpy.ops.mesh.primitive_plane_add(size=size)
    o = bpy.context.object
    o.data.materials.append(mat)
    o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
    return o


# floodlights: four banks with a soft halo; the actual light is four cool suns from the same corners + a warm fill
halo = soft_disc('halo', '#DCE9FF', 3.0, power=2.6)
halos = []
for sx in (-1, 1):
    for sy in (-1, 1):
        for k in (-1, 1):
            h = disc(halo, 13)
            h.location = (sx * (PX - 8 + k * 9), sy * (PY + 36), 29)
            h.color = (1, 1, 1, 1)
            halos.append(h)
        add_light('SUN', (sx * 42, sy * 42, 95), (0, 0, 0), 1.0, '#DDE8FF', size=2.5)
add_light('SUN', (-10, -30, 40), (0, 0, 0), 0.9, '#FFE9C8', size=6)

halo3 = disc(halo, 15)          # one floodlight glow placed for the red-card shot
halo3.color = (1, 1, 1, 0.8)

# contact shadows: a soft dark disc under each foot and a wider one under the hips
shadow_mat = soft_disc('contact', '#07120B', 1.0, power=1.3)
SHADOWS = {}
_zs = [0.006]
for fg in (keane, haal, ref):
    SHADOWS[fg.name] = [disc(shadow_mat), disc(shadow_mat), disc(shadow_mat)]
    for o in SHADOWS[fg.name]:
        _zs[0] += 0.0007
        o.location.z = _zs[0]


def update_shadows():
    bpy.context.view_layer.update()
    for fg in (keane, haal, ref):
        on = not fg.children[0].hide_render
        yaw = fg.rotation_euler[2]
        mw = fg.matrix_world
        pts = [((mw @ fg.pose.bones[f'foot_{s}'].head) + (mw @ fg.pose.bones[f'ball_{s}'].head)) / 2 for s in 'lr']
        hip = mw @ fg.pose.bones['pelvis'].head
        for o, p, (sx, sy), a in ((SHADOWS[fg.name][0], pts[0], (0.30, 0.46), None), (SHADOWS[fg.name][1], pts[1], (0.30, 0.46), None),
                                  (SHADOWS[fg.name][2], hip, (0.95, 1.10), 0.26 + 0.30 * max(0.0, min(1.0, (0.95 - hip.z) / 0.6)))):
            o.hide_render = not on
            o.location.x, o.location.y = p.x, p.y
            o.rotation_euler = (0, 0, yaw)
            o.scale = (sx, sy, 1)
            if a is None:
                a = 0.62 * max(0.0, min(1.0, 1 - (p.z - 0.06) / 0.28))
            o.color = (1, 1, 1, a)


# grass kicked up by the slide: small clods on ballistic paths plus a few soft puffs (deterministic, no physics cache)
import random
_rng = random.Random(16)
clod_mats = [toon('clod_a', '#2C5A30', emit=0.10), toon('clod_b', '#5C8F4A', emit=0.14), toon('clod_c', '#3B2C1E', emit=0.06)]
CLODS = []
for i in range(20):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=_rng.uniform(0.022, 0.045))
    o = bpy.context.object
    o.scale = (1.0, _rng.uniform(0.5, 0.9), _rng.uniform(0.35, 0.6))
    o.data.materials.append(clod_mats[i % 3])
    CLODS.append((o, 0.04 + 0.024 * i, _rng.uniform(0.55, 1.0), _rng.uniform(-0.22, 0.22),
                  Vector((_rng.uniform(3.2, 6.0), _rng.uniform(-1.3, 1.3), _rng.uniform(1.6, 3.6))), _rng.uniform(0, 6.28)))
puff_mat = soft_disc('puff', '#A9BE96', 0.50, power=1.5)
PUFFS = [(disc(puff_mat), 0.04 + 0.075 * i, _rng.uniform(0.4, 0.9), _rng.uniform(-0.15, 0.15)) for i in range(6)]

cam = add_camera(50)
cam.data.dof.use_dof = True
cam.data.clip_end = 400


# ------------------------------------------------------------------ helpers
def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, x):
    return a + (b - a) * x


def spring(tau, k=6.0, w=9.0):
    """0 -> 1 with a damped overshoot."""
    return 1 - math.exp(-k * tau) * math.cos(w * tau) if tau > 0 else 0.0


FIG_H = 1.87


def dist_for(frac, lens):
    """Camera distance at which a standing figure fills `frac` of the frame height."""
    return FIG_H * lens / (36.0 * frac)


def set_cam(pos, target, lens=50, ground=None, gy=0.80, fstop=2.0, focus=None):
    """Aim the camera, then lens-shift so `ground` (a point on the pitch under the main figure) sits at `gy`
    of the frame height from the top: the figure fills the frame without tilting the camera."""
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
    for o, *_ in CLODS:
        o.hide_render = True
    for o, *_ in PUFFS:
        o.hide_render = True
    halo3.hide_render = True


def show_ball():
    ball.hide_render = False
    for c in ball.children:
        c.hide_render = False


def read_pose(arm):
    return {pb.name: (pb.location.copy(), pb.rotation_quaternion.copy()) for pb in arm.pose.bones}


neutral_pose(ref)
NEUTRAL = read_pose(ref)
ARM_BONES = [b.name for b in ref.pose.bones if any(k in b.name for k in ('clavicle', 'arm', 'hand', 'index', 'middle', 'ring', 'pinky', 'thumb'))]

# slow motion for the challenge: sim time runs at 1x, then eases down to SLOW from T_SLOW0..T_SLOW1
T_SLOW0, T_SLOW1, SLOW = T_CONTACT - 1.75, T_CONTACT - 1.35, 0.42
T_CUT = T_SLOW0 - 0.05               # shot 2 cuts from "behind Haaland" to "behind Keane" as the slow motion starts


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
    """(pose, x, lift) for shot 2 at sim time s. Jog loop ends exactly on frame 1 = first frame of Slide_Start."""
    if s < S_SLIDE:
        ph = (s - S_SLIDE) / T_JOG
        return sample_loop('Jog_Fwd_Loop', ph), -V_JOG * (S_SLIDE - s), 0.0
    tau = s - S_SLIDE
    tb = min(tau, 0.75)
    x = V_JOG * tb - 0.5 * 5.5 * tb * tb + max(0.0, tau - 0.75) * (V_JOG - 5.5 * 0.75)
    fr = 1 + tau * 30
    return (sample('Slide_Start', fr) if fr <= 26 else sample_loop('Slide_Loop', (fr - 26) / 60)), x, -lib.LEG_LIFT * ease(tau / 0.3)


_, XK_C, _ = keane_s2(S_CONTACT)
XH_C = XK_C + 0.95 + 0.12            # Haaland's body centre at contact: lead foot reaches his planted leg


def shot_of(t):
    return 0 if t < S1B else 1 if t < S2 else 2 if t < T_CUT else 3 if t < S3 else 4


HALO_OK = {}


def stage(t):
    """Pose everything for time t (seconds). Returns (main figures, other visible figures)."""
    hide_all()
    r = _stage(t)
    update_shadows()
    ok = HALO_OK.get(shot_of(t))
    for i, h in enumerate(halos):
        h.hide_render = bool(ok is not None and not ok[i])
    return r


def _stage(t):
    if t < S1B:
        # ---- shot 1a: close behind Keane (name and number fill the frame) as he walks at Haaland; slow push-in
        show(keane, True)
        show(haal, True)
        show_ball()
        u = ease(t / S1B)
        xk = -5.0 + V_WALK * t
        apply_pose(keane, sample_loop('Walk_Loop', t / T_WALK))
        place(keane, xk, 0, -90)
        xh = 5.2 + V_WALK * 0.55 * t
        apply_pose(haal, sample_loop('Walk_Loop', 0.3 + 0.55 * t / T_WALK))
        place(haal, xh, -1.25, -90)
        set_ball(xh + 0.55, -1.05, (xh + 0.55) / 0.11)
        lens = 65
        d = dist_for(lerp(0.57, 0.66, u), lens)
        set_cam((xk - d, lerp(-0.42, -0.30, u), 1.32), (xk + 3.0, -0.33, 1.12), lens=lens, ground=(xk, 0, 0), gy=lerp(0.80, 0.83, u), fstop=3.2, focus=(xk, 0, 1.2))
        return [keane], [haal]
    if t < S2:
        # ---- shot 1b: low tracking shot, Keane breaks into a run; camera swings from behind to his flank and closes in
        show(keane, True)
        u = (t - S1B) / (S2 - S1B)
        k = 0.8
        xk = -18 + V_JOG * k * (t - S1B)
        apply_pose(keane, sample_loop('Jog_Fwd_Loop', k * (t - S1B) / T_JOG))
        place(keane, xk, 0, -90)
        a = math.radians(lerp(200, 242, ease(u)))       # 180 = dead behind, 270 = square on his right flank
        lens = 70
        r = dist_for(lerp(0.62, 0.68, ease(u)), lens)
        set_cam((xk + r * math.cos(a), r * math.sin(a), 0.85), (xk + 0.05, 0, 1.0), lens=lens, ground=(xk, 0, 0), gy=0.82, fstop=2.4, focus=(xk, 0, 1.1))
        return [keane], []
    if t < S3:
        show(keane, True)
        show(haal, True)
        show_ball()
        s = sim(t)
        pose, xk, kz = keane_s2(s)
        apply_pose(keane, pose)
        place(keane, xk, KY, -90, z=kz)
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
        if t < T_CUT:
            # ---- shot 2a: long lens over Haaland's shoulder (name and number large), Keane charging at us from deep
            u = (t - S2) / (T_CUT - S2)
            lens = 65
            d = dist_for(lerp(0.54, 0.62, ease(u)), lens)
            b = math.radians(14)
            cpos = Vector((xh + d * math.cos(b), -d * math.sin(b), 1.42))
            yaw = math.radians(lerp(9.8, 8.6, u))        # aim a little to Haaland's left so Keane has the open side of frame
            tgt = cpos + Vector((-math.cos(yaw), math.sin(yaw), -0.055)) * 10
            set_cam(cpos, tgt, lens=lens, ground=(xh, 0, 0), gy=lerp(0.80, 0.82, u), fstop=4.0, focus=(xh, 0, 1.2))
            return [haal], [keane]
        # ---- shot 2b: reverse angle, low and close behind Keane as he goes to ground; both players large at contact
        u = (t - T_CUT) / (T_CONTACT - T_CUT)
        e = ease(u)
        lens = 50
        a = math.radians(lerp(26, 33, e))
        dk = lerp(dist_for(0.57, lens), dist_for(0.515, lens) - 0.95, ease(u * 1.3))     # Haaland ends at about 52 % of the frame height
        cpos = Vector((xk - dk * math.cos(a), KY + dk * math.sin(a), lerp(1.05, 0.50, e)))
        mid = Vector((xk + min(gap, 7.0) * lerp(0.23, 0.50, ease(u)), 0.05, lerp(1.0, 0.85, e)))
        set_cam(cpos, mid, lens=lens, ground=(mid.x, 0, 0), gy=lerp(0.70, 0.655, e), fstop=2.8, focus=(xk + min(gap, 2.5) * 0.5, 0, 0.9))
        # grass and dust off the slide
        for o, ds, fx, dy, v, rot in CLODS:
            age = s - (S_SLIDE + ds)
            if age <= 0:
                continue
            _, x0, _ = keane_s2(S_SLIDE + ds)
            p = Vector((x0 + fx, KY + dy, 0.02)) + v * age + Vector((0, 0, -4.9 * age * age))
            if p.z < 0.0:
                continue
            o.hide_render = False
            o.location = p
            o.rotation_euler = (rot + age * 9, rot * 0.7 + age * 7, rot)
        for o, ds, fx, dy in PUFFS:
            age = s - (S_SLIDE + ds)
            if age <= 0 or age > 0.7:
                continue
            _, x0, _ = keane_s2(S_SLIDE + ds)
            o.hide_render = False
            o.location = (x0 + fx + 2.5 * age, KY + dy + 0.10, 0.10 + 0.30 * age)
            o.scale = (0.22 + 0.75 * age,) * 3
            o.color = (1, 1, 1, 0.30 * (1 - age / 0.7) * min(1.0, age / 0.06))
            look_at(o, cpos)
        return [keane, haal], []
    # ---- shot 3: low angle. Referee strides in, card goes up with overshoot, other arm points off; Keane walks away
    show(keane, True)
    show(ref, True)
    card.hide_render = False
    tt = t - S3
    RX = 0.46
    OX, OY = 16.5, 7.5                                            # clear of the halfway line and centre circle
    # step in: one decelerating stride towards camera, ending on a mid-stance pose, then settle into the stand
    T_IN, D_IN = 0.80, 0.62
    q = min(1.0, tt / T_IN)
    done = D_IN * (1 - (1 - q) ** 2)
    ph = REF_PH_END - (D_IN - done) / (V_WALK * T_WALK)
    w = ease((tt - 0.50) / 0.50)
    pose = blend(sample_loop('Walk_Loop', ph), NEUTRAL, w)
    for bname in ARM_BONES:
        pose[bname] = NEUTRAL[bname]
    apply_pose(ref, pose)
    dip = 0.035 * math.exp(-((tt - 0.78) / 0.16) ** 2)             # weight drops on the plant
    place(ref, OX + RX, OY + D_IN - done, 180, z=-dip)
    tau = max(0.0, tt - 0.10)
    u = spring(tau)
    v = spring(max(0.0, tt - 0.55), 7.0, 8.0)                       # pointing arm follows through later
    rotate_bone(ref, 'spine_01', (1, 0, 0), 5 * (1 - w))            # lean into the stride
    rotate_bone(ref, 'spine_02', (1, 0, 0), -4.5 * u)               # weight goes back as the arm goes up
    rotate_bone(ref, 'spine_03', (0, 0, 1), -7 * u + 5 * v)
    rotate_bone(ref, 'upperarm_l', (0, 1, 0), 90 - 74)              # card arm: from the relaxed 74 deg to straight down
    rotate_bone(ref, 'upperarm_l', (1, 0, 0), -(18 + 152 * u))
    rotate_bone(ref, 'lowerarm_l', (1, 0, 0), -(64 * (1 - min(1.0, u)) + 5))
    rotate_bone(ref, 'upperarm_r', (0, 1, 0), 54 * v)               # other arm: out to the side and forward, pointing off
    rotate_bone(ref, 'upperarm_r', (0, 0, 1), -24 * v)
    rotate_bone(ref, 'lowerarm_r', (1, 0, 0), -10 * v)
    rotate_bone(ref, 'Head', (0, 0, 1), -16 * ease((tt - 0.45) / 0.4))
    bpy.context.view_layer.update()
    hm = ref.matrix_world @ ref.pose.bones['hand_l'].matrix
    tip = ref.matrix_world @ ref.pose.bones['middle_01_l'].matrix
    up = (tip.translation - hm.translation).normalized()
    cpos = hm.translation + up * 0.19
    campos = Vector((OX, OY - lerp(dist_for(0.55, 35), dist_for(0.585, 35), ease(tt / 2.1)), lerp(0.50, 0.58, ease(tt / 2.1))))
    n = (campos - cpos)
    n -= up * n.dot(up)
    n.normalize()
    cpos = cpos + n * 0.03
    xax = n.cross(up).normalized()
    card.matrix_world = Matrix(((xax.x, n.x, up.x, cpos.x), (xax.y, n.y, up.y, cpos.y), (xax.z, n.z, up.z, cpos.z), (0, 0, 0, 1))) @ Matrix.Diagonal((0.125, 0.005, 0.17, 1))
    # Keane, back to us, walking away with his head down
    dist = 0.5 + V_WALK * tt
    hd = facing(8)
    apply_pose(keane, sample_loop('Walk_Loop', 0.1 + tt / T_WALK))
    place(keane, OX - 0.66 + hd.x * dist, OY + 1.1 + hd.y * dist, 8)
    rotate_bone(keane, 'neck_01', (1, 0, 0), 16)
    rotate_bone(keane, 'Head', (1, 0, 0), 12)
    set_cam(campos, (OX + 0.05, OY, 1.25), lens=35, ground=(OX + RX, OY, 0), gy=0.835, fstop=2.8, focus=(OX + RX, OY, 1.4))
    halo3.hide_render = False
    halo3.location = (OX - 16.0, OY + 96.0, 54.0)
    look_at(halo3, campos)
    return [ref], [keane]


# referee's stride ends on the walk phase where the feet pass each other (mid-stance), so the blend to standing is small
def _mid_stance():
    tr = lib.foot_track('Walk_Loop')
    best = min(range(len(tr)), key=lambda i: abs(tr[i][0][0] - tr[i][1][0]) + (0 if i > 3 else 9))
    return best / (len(tr) - 1)


REF_PH_END = _mid_stance()

# floodlight halos: a halo that the frame edge would cut anywhere in a shot is switched off for that shot
SHOT_T = [(0, S1B), (S1B, S2), (S2, T_CUT), (T_CUT, S3), (S3, END)]
for si, (ta, tb) in enumerate(SHOT_T):
    ok = [True] * len(halos)
    for j in range(7):
        stage(ta + (tb - ta - 1e-3) * j / 6)
        bpy.context.view_layer.update()
        for i, h in enumerate(halos):
            pts = [world_to_camera_view(sc, cam, h.matrix_world @ Vector((sx * 6.5, sy * 6.5, 0))) for sx in (-1, 1) for sy in (-1, 1)]
            if any(p.z <= 0 for p in pts):
                continue
            xs, ys = [p.x for p in pts], [p.y for p in pts]
            inside = min(xs) > 0.0 and max(xs) < 1.0 and min(ys) > 0.0 and max(ys) < 1.0
            outside = max(xs) < -0.02 or min(xs) > 1.02 or max(ys) < -0.02 or min(ys) > 1.02
            if not (inside or outside):
                ok[i] = False
    HALO_OK[si] = ok

import captions
HEAD_TOP = 0.30        # from the head bone's root to the top of the hair, metres
TORSO = ('pelvis', 'spine_01', 'spine_02', 'spine_03', 'neck_01', 'Head', 'clavicle_l', 'clavicle_r', 'upperarm_l', 'upperarm_r')


def scr(p):
    v = world_to_camera_view(sc, cam, p)
    return v.x, 1 - v.y


def fig_screen(f):
    """Screen measurements of one figure: head top, lowest foot, lowest head/torso joint, x range of the torso."""
    bpy.context.view_layer.update()
    mw = f.matrix_world
    hb = f.pose.bones['Head']
    top = mw @ (hb.head + (hb.tail - hb.head).normalized() * HEAD_TOP)
    tor = [scr(mw @ f.pose.bones[b].head) for b in TORSO] + [scr(top)]
    feet = [scr(mw @ f.pose.bones[b].head) for b in ('foot_l', 'foot_r', 'ball_l', 'ball_r')] + \
           [scr(mw @ f.pose.bones[b].tail) for b in ('ball_l', 'ball_r')]
    allp = tor + feet + [scr(mw @ f.pose.bones[b].head) for b in ('hand_l', 'hand_r', 'lowerarm_l', 'lowerarm_r', 'calf_l', 'calf_r')]
    return {'top': min(p[1] for p in allp), 'head': scr(top)[1], 'feet': max(p[1] for p in feet), 'torso_low': max(p[1] for p in tor),
            'tx0': min(p[0] for p in tor), 'tx1': max(p[0] for p in tor), 'x0': min(p[0] for p in allp), 'x1': max(p[0] for p in allp)}


frames = list(range(NF))
if arg('--frames'):
    frames = [int(x) for x in arg('--frames').split(',')]
if arg('--part'):
    i, n = [int(x) for x in arg('--part').split('/')]
    frames = [f for f in frames if f % n == i]

if '--check' in ARGS:
    # Round 2 rules: main figure 45-70 % of frame height; caption band centred 72-78 %, bottom above 84 %;
    # the caption never covers a head or torso; no figure cropped by the top or sides; the picture uses the full frame.
    NAMES = ['1a behind Keane', '1b run', '2a over Haaland', '2b slide', '3 red card']
    stats = {i: {'h': [], 'feet': [], 'bad': 0} for i in range(5)}
    prev, slip, problems = {}, {}, []
    for f in range(NF):
        t = f / FPS
        mains, others = stage(t)
        shot = shot_of(t)
        band = captions.band_at(t, TIM)
        note = []
        if band:
            c = (band[0] + band[1]) / 2
            if not (0.72 <= c <= 0.78) or band[1] > captions.CAP_MAX_BOTTOM:
                note.append(f'caption band {band[0]:.3f}-{band[1]:.3f} out of range')
        slide = shot == 3 and sim(t) > S_SLIDE + 0.12
        hs2b = []
        for k, fg in enumerate(mains + others):
            m = fig_screen(fg)
            main = k < len(mains)
            if band and m['torso_low'] > band[0] - 0.005 and m['tx1'] > captions.SIDE / captions.W and m['tx0'] < 1 - captions.SIDE / captions.W:
                note.append(f'{fg.name} torso at {m["torso_low"]:.3f} under caption top {band[0]:.3f}')
            if main:
                h = m['feet'] - m['head']
                if shot == 3:
                    hs2b.append(h if not (slide and fg is keane) else 0.0)
                else:
                    stats[shot]['h'].append(h)
                    if not (0.45 <= h <= 0.70):
                        note.append(f'{fg.name} fills {h:.2f}')
                stats[shot]['feet'].append(m['feet'])
                if m['head'] < 0.02 or m['tx0'] < 0.0 or m['tx1'] > 1.0:
                    note.append(f'{fg.name} cropped (head {m["head"]:.3f}, torso x {m["tx0"]:.2f}..{m["tx1"]:.2f})')
                lab0, lab1 = captions.LABEL[0] / captions.H, captions.LABEL[1] / captions.H
                if m['head'] < lab1 and m['tx1'] > 0.30 and m['tx0'] < 0.70:
                    note.append(f'{fg.name} head at {m["head"]:.3f} behind the label')
            for b in ('ball_l', 'ball_r'):
                p = fg.matrix_world @ fg.pose.bones[b].head
                key = (shot, fg.name, b)
                if key in prev and prev[key].z < 0.035 + lib.LEG_LIFT and p.z < 0.035 + lib.LEG_LIFT:
                    d = (Vector((p.x, p.y)) - Vector((prev[key].x, prev[key].y))).length
                    slip[(NAMES[shot], fg.name)] = max(slip.get((NAMES[shot], fg.name), 0), d)
                prev[key] = p.copy()
        if hs2b:                      # two-player set-up: the larger of the two is the main figure
            stats[shot]['h'].append(max(hs2b))
            if not (0.45 <= max(hs2b) <= 0.70):
                note.append(f'largest player fills {max(hs2b):.2f}')
        if note:
            stats[shot]['bad'] += 1
            problems.append(f'f{f:03d} t={t:5.2f} [{NAMES[shot]}] ' + '; '.join(note))
        if "--all" in ARGS:
            print(f'f{f:03d} t={t:5.2f}', [(fg.name, {k: round(v, 3) for k, v in fig_screen(fg).items()}) for fg in mains + others])
    for p in problems[:60]:
        print(p)
    for i in range(5):
        h = sorted(stats[i]['h'])
        ft = stats[i]['feet']
        print(f'{NAMES[i]:16s} main figure height {h[0]:.2f}..{h[-1]:.2f} (median {h[len(h) // 2]:.2f}) of frame; lowest foot {max(ft):.2f}; frames flagged {stats[i]["bad"]}')
    print('halos kept per shot:', {NAMES[i]: sum(v) for i, v in HALO_OK.items()})
    print('max planted-foot slip per 1/12 s (m):', {k: round(v, 3) for k, v in slip.items()})
    print('CHECK', 'OK' if not problems else f'{len(problems)} frames flagged')
    sys.exit()

t0 = time.time()
times = []
for f in frames:
    path = os.path.join(OUT, f'f_{f:04d}.png')
    if os.path.exists(path) and '--force' not in ARGS:
        continue
    t1 = time.time()
    stage(f / FPS)
    t_stage = time.time() - t1
    sc.frame_set(f)
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    times.append(time.time() - t1)
    print(f'FRAME {f} {times[-1]:.1f}s (staging {t_stage:.1f}s)', flush=True)
if times:
    print(f'DONE {len(times)} frames, mean {sum(times) / len(times):.2f} s/frame, wall {time.time() - t0:.0f}s', flush=True)
    with open(os.path.join(lib.HERE, f'work/render2_stats_{arg("--part", "all").replace("/", "of")}.json'), 'w') as fh:
        json.dump({'frames': len(times), 'mean_s': sum(times) / len(times), 'wall_s': time.time() - t0, 'per_frame': times}, fh)
