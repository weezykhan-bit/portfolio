# Round 3. Renders the shots of cartoon-test-4 "on twos": 12 unique frames per second, 720x1280, Cycles CPU.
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
OUT = os.path.join(lib.HERE, arg('--out', 'work/frames3'))
os.makedirs(OUT, exist_ok=True)

V_WALK, V_JOG = 0.98 * 1.045, 5.9 * 1.045            # ground speed the clips imply (measured from the planted foot)
T_WALK, T_JOG = 40 / 30, 28 / 30     # loop lengths in seconds

SCALE = float(arg('--scale', 1.0))
sc = setup_render(int(720 * SCALE), int(1280 * SCALE), samples=int(arg('--samples', 6)))
sc.render.use_persistent_data = bool(int(arg('--persist', 1)))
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
ref = make_figure('Referee', '#55514C', '#403D39', '#403D39', hair_col=SOOT, boot_col='#0E0C0B', badge=False)


def show(fig, on):
    for o in fig.children:
        o.hide_render = not on


# ball: white, twelve ink patches
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.11, segments=24, ring_count=12)
ball = bpy.context.object
bpy.ops.object.shade_smooth()
def principled(name, col, rough, emit=0.0, coat=0.0):
    m_ = bpy.data.materials.new(name)
    m_.use_nodes = True
    b_ = m_.node_tree.nodes['Principled BSDF']
    b_.inputs['Base Color'].default_value = hexc(col)
    b_.inputs['Roughness'].default_value = rough
    b_.inputs['Emission Color'].default_value = hexc(col)
    b_.inputs['Emission Strength'].default_value = emit
    b_.inputs['Coat Weight'].default_value = coat
    return m_


PBR_PROPS = int(arg('--pbr', 1))
if PBR_PROPS:
    bm_ = principled('ball', '#F4EFE4', 0.36, emit=0.10, coat=0.3)       # semi-gloss, stitched panels as a bump
    nt_ = bm_.node_tree
    vo = nt_.nodes.new('ShaderNodeTexVoronoi')
    vo.feature = 'DISTANCE_TO_EDGE'
    vo.inputs['Scale'].default_value = 7.0
    tc_ = nt_.nodes.new('ShaderNodeTexCoord')
    nt_.links.new(tc_.outputs['Object'], vo.inputs['Vector'])
    mr_ = nt_.nodes.new('ShaderNodeMapRange')
    mr_.inputs['From Max'].default_value = 0.06
    nt_.links.new(vo.outputs['Distance'], mr_.inputs['Value'])
    bp_ = nt_.nodes.new('ShaderNodeBump')
    bp_.inputs['Strength'].default_value = 0.5
    bp_.inputs['Distance'].default_value = 0.01
    nt_.links.new(mr_.outputs['Result'], bp_.inputs['Height'])
    nt_.links.new(bp_.outputs['Normal'], nt_.nodes['Principled BSDF'].inputs['Normal'])
    ball.data.materials.append(bm_)
    boot_pbr = principled('boot_leather', '#17130F', 0.30, emit=0.02, coat=0.5)
    for fg_ in (keane, haal, ref):
        for o_ in fg_.children:
            for sl in o_.material_slots:
                if sl.material and sl.material.name.endswith('_boot'):
                    sl.material = boot_pbr
else:
    ball.data.materials.append(toon('ball', '#F4EFE4', emit=0.18))
ball.data.materials.append(outline_mat())
m = ball.modifiers.new('Outline', 'SOLIDIFY')
m.thickness, m.offset, m.use_flip_normals, m.use_rim, m.material_offset = 0.009, 1, True, False, 1
phi = (1 + 5 ** 0.5) / 2
patch_mat = principled('ballpatch', INK, 0.30, emit=0.02, coat=0.3) if PBR_PROPS else toon('ballpatch', INK, emit=0.03)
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
CROWD_GAIN = float(arg('--crowd', 0.62))
# crowd: 0 = noise texture only (round 2 style), 1 = live instances (16.7k supporters in every frame, about +2 s per
# delivered frame), 2 = the same instances baked once to a tile per tier (work/crowd_lo.png, crowd_up.png): default
BAKE = '--bake-crowd' in ARGS
CROWD_TILE, CROWD_PPM = 42.0, 80
CROWD_Z = {'lo': (1.2, 7.3), 'up': (9.1, 20.3)}
CROWD_PNG = {k: os.path.join(lib.HERE, f'work/crowd_{k}.png') for k in CROWD_Z}
PEOPLE = 1 if BAKE else int(arg('--people', 2))
if PEOPLE == 2 and not all(os.path.exists(p) for p in CROWD_PNG.values()):
    print('crowd tiles missing: run shots.py --bake-crowd first; using live instances for this run', flush=True)
    PEOPLE = 1
PEOPLE_GAIN = float(arg('--pgain', 0.60))
SEAT = float(arg('--seat', 0.88))
ROWP = float(arg('--rowp', 0.98))
PSCALE = float(arg('--pscale', 1.22))
WET = float(arg('--wet', 0.42))
KEY = float(arg('--key', 1.2))


def dusk_world():
    """Camera sees a dusk-blue gradient (pale at the horizon, deep blue overhead); the light gets a soft blue ambient."""
    w = bpy.data.worlds.new('Dusk')
    bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputWorld')
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(geo.outputs['Incoming'], sep.inputs[0])
    neg = nt.nodes.new('ShaderNodeMath')
    neg.operation = 'MULTIPLY'
    neg.inputs[1].default_value = -1.0          # Incoming points back at the camera: -z is the elevation of the view ray
    nt.links.new(sep.outputs['Z'], neg.inputs[0])
    rp = nt.nodes.new('ShaderNodeValToRGB')
    e = rp.color_ramp.elements
    e[0].position, e[0].color = 0.10, hexc('#5E689E')
    e[1].position, e[1].color = 0.74, hexc('#0A1230')
    for pos, col in ((0.24, '#33488C'), (0.42, '#182860')):
        e.new(pos).color = hexc(col)
    nt.links.new(neg.outputs[0], rp.inputs['Fac'])
    sky = nt.nodes.new('ShaderNodeBackground')
    nt.links.new(rp.outputs['Color'], sky.inputs['Color'])
    amb = nt.nodes.new('ShaderNodeBackground')
    amb.inputs['Color'].default_value = hexc('#9DB4E6')
    amb.inputs['Strength'].default_value = float(arg('--amb', 0.30))
    lp = nt.nodes.new('ShaderNodeLightPath')
    mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(lp.outputs['Is Camera Ray'], mix.inputs['Fac'])
    nt.links.new(amb.outputs[0], mix.inputs[1])
    nt.links.new(sky.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs['Surface'])


dusk_world()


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
mix.inputs['A'].default_value = hexc('#529A4A')
mix.inputs['B'].default_value = hexc('#40863F')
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
PBR = int(arg('--pbr', 1))
if PBR:
    blade = _n(nt, 'ShaderNodeTexNoise')
    blade.inputs['Scale'].default_value = 85.0          # blade-scale
    blade.inputs['Detail'].default_value = 1.0
    tuft = _n(nt, 'ShaderNodeTexNoise')
    tuft.inputs['Scale'].default_value = 9.0
    tuft.inputs['Detail'].default_value = 2.0
    damp = _n(nt, 'ShaderNodeTexNoise')
    damp.inputs['Scale'].default_value = 0.16
    damp.inputs['Detail'].default_value = 2.0
    for tx in (blade, tuft, damp):
        nt.links.new(geo.outputs['Position'], tx.inputs['Vector'])
    hgt = _math(nt, 'ADD', _math(nt, 'MULTIPLY', blade.outputs[0], 0.6), _math(nt, 'MULTIPLY', tuft.outputs[0], 0.4))
    bmp = _n(nt, 'ShaderNodeBump')
    bmp.inputs['Strength'].default_value = 0.22
    bmp.inputs['Distance'].default_value = 0.03
    nt.links.new(hgt, bmp.inputs['Height'])
    nt.links.new(bmp.outputs['Normal'], bsdf.inputs['Normal'])
    # planar reflection, the Cycles way: lower roughness where the grass is damp (patchy, stronger towards the touchlines)
    touch = _math(nt, 'DIVIDE', _math(nt, 'SUBTRACT', _math(nt, 'ABSOLUTE', sep.outputs['Y']), 6.0), 26.0, clamp=True)
    wet = _math(nt, 'MULTIPLY', _math(nt, 'MULTIPLY', _math(nt, 'SUBTRACT', damp.outputs[0], 0.35, clamp=True), 2.2, clamp=True),
                _math(nt, 'ADD', _math(nt, 'MULTIPLY', touch, 0.75), 0.25))
    rough = _math(nt, 'SUBTRACT', _math(nt, 'SUBTRACT', 0.86, _math(nt, 'MULTIPLY', stripe, 0.10)), _math(nt, 'MULTIPLY', wet, WET))
    nt.links.new(rough, bsdf.inputs['Roughness'])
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

HAZE = float(arg('--haze', 0.28))
STAND_GAIN = float(arg('--stand', 0.42))


def hazed(nt, col, gain=True):
    """Atmospheric perspective in the shader: mix a colour (socket or hex) towards the sky colour with distance from
    the camera (nothing up to 30 m, HAZE of the way at 150 m). No compositor pass needed."""
    cd = _n(nt, 'ShaderNodeCameraData')
    f = _math(nt, 'MULTIPLY', _math(nt, 'DIVIDE', _math(nt, 'SUBTRACT', cd.outputs['View Z Depth'], 30.0), 120.0, clamp=True), HAZE)
    mx = _n(nt, 'ShaderNodeMix', data_type='RGBA')
    if isinstance(col, str):
        mx.inputs['A'].default_value = hexc(col)
    else:
        nt.links.new(col, mx.inputs['A'])
    mx.inputs['B'].default_value = hexc('#8C93B8')
    nt.links.new(f, mx.inputs['Factor'])
    g = _n(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')      # one dial for the whole stand: an evening, not daylight
    g.inputs['Factor'].default_value = 1.0
    nt.links.new(mx.outputs['Result'], g.inputs['A'])
    g.inputs['B'].default_value = (STAND_GAIN, STAND_GAIN, STAND_GAIN, 1)
    return g.outputs['Result'] if gain else mx.outputs['Result']


def hazed_emission(name, col, strength=1.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = _n(nt, 'ShaderNodeOutputMaterial')
    e = _n(nt, 'ShaderNodeEmission')
    e.inputs['Strength'].default_value = strength
    nt.links.new(hazed(nt, col), e.inputs['Color'])
    nt.links.new(e.outputs[0], out.inputs['Surface'])
    return m


# ---- round 3 set: a bright floodlit evening. Packed two-tier stands in home red (soft, meant to sit out of focus),
# a light balcony front between the tiers, a lit roof with a pale front edge and a row of lamps under it, perimeter
# boards in plain colour blocks (no words, no brands), dusk-blue sky with a gradient. Generic ground, not a real one.
cm = bpy.data.materials.new('crowd')
cm.use_nodes = True
nt = cm.node_tree
nt.nodes.clear()
out = _n(nt, 'ShaderNodeOutputMaterial')
em = _n(nt, 'ShaderNodeEmission')
tc = _n(nt, 'ShaderNodeTexCoord')
vor = _n(nt, 'ShaderNodeTexVoronoi')
vor.inputs['Scale'].default_value = 1.25
nt.links.new(tc.outputs['Object'], vor.inputs['Vector'])
ramp = _n(nt, 'ShaderNodeValToRGB')
ramp.color_ramp.interpolation = 'CONSTANT'
cols = ['#B5343A', '#C94A4A', '#8E2A30', '#E6DCCB', '#B5343A', '#D8A07C', '#A32C33', '#3A2A2C', '#C94A4A', '#F0E9DC', '#A32C33',
        '#B5343A', '#6B2328', '#D8A07C', '#C0393E', '#E6DCCB']
els = ramp.color_ramp.elements
els[0].position, els[0].color = 0.0, hexc(cols[0])
els[1].position, els[1].color = 1 / len(cols), hexc(cols[1])
for i in range(2, len(cols)):
    e = els.new(i / len(cols))
    e.color = hexc(cols[i])
nt.links.new(vor.outputs['Color'], ramp.inputs['Fac'])
mr = _n(nt, 'ShaderNodeMapRange', interpolation_type='SMOOTHSTEP')
mr.inputs['From Min'].default_value, mr.inputs['From Max'].default_value = 0.12, 0.60
mr.inputs['To Min'].default_value, mr.inputs['To Max'].default_value = 0.92, 0.0
nt.links.new(vor.outputs['Distance'], mr.inputs['Value'])
cmix = _n(nt, 'ShaderNodeMix', data_type='RGBA')
cmix.inputs['A'].default_value = hexc('#5E2226')           # seats and shadow between people: dark red, not black
nt.links.new(mr.outputs[0], cmix.inputs['Factor'])
nt.links.new(ramp.outputs['Color'], cmix.inputs['B'])
big = _n(nt, 'ShaderNodeTexNoise')
big.inputs['Scale'].default_value = 0.07
nt.links.new(tc.outputs['Object'], big.inputs['Vector'])
sepc = _n(nt, 'ShaderNodeSeparateXYZ')
nt.links.new(tc.outputs['Object'], sepc.inputs[0])
hfall = _n(nt, 'ShaderNodeMapRange')
hfall.inputs['From Min'].default_value, hfall.inputs['From Max'].default_value = 1.2, 20.3
hfall.inputs['To Min'].default_value, hfall.inputs['To Max'].default_value = 1.0, 0.78
nt.links.new(sepc.outputs['Z'], hfall.inputs['Value'])
# gangways: a darker stripe up the stand every 14 m, so it reads as blocks of seats rather than a flat field
aisle = _math(nt, 'LESS_THAN', _math(nt, 'ABSOLUTE', _math(nt, 'SUBTRACT', _math(nt, 'FRACT', _math(nt, 'MULTIPLY', sepc.outputs['X'], 1 / 14.0)), 0.5)), 0.035)
cstr = _math(nt, 'MULTIPLY', _math(nt, 'MULTIPLY', _math(nt, 'ADD', _math(nt, 'MULTIPLY', big.outputs[0], 0.30), 0.80), hfall.outputs[0]),
             _math(nt, 'SUBTRACT', CROWD_GAIN * (0.62 if (PEOPLE == 1) else 1.0), _math(nt, 'MULTIPLY', aisle, 0.40 * (0.5 if (PEOPLE == 1) else 1.0))))
nt.links.new(hazed(nt, cmix.outputs['Result']), em.inputs['Color'])
nt.links.new(cstr, em.inputs['Strength'])
nt.links.new(em.outputs[0], out.inputs['Surface'])
cm_lo = cm_up = cm
if PEOPLE == 2:
    def tile_mat(key):
        m_ = bpy.data.materials.new('crowd_' + key)
        m_.use_nodes = True
        nt_ = m_.node_tree
        nt_.nodes.clear()
        out_ = _n(nt_, 'ShaderNodeOutputMaterial')
        em_ = _n(nt_, 'ShaderNodeEmission')
        tc_ = _n(nt_, 'ShaderNodeTexCoord')
        sp_ = _n(nt_, 'ShaderNodeSeparateXYZ')
        nt_.links.new(tc_.outputs['Object'], sp_.inputs[0])
        z0_, z1_ = CROWD_Z[key]
        cb = _n(nt_, 'ShaderNodeCombineXYZ')
        nt_.links.new(_math(nt_, 'DIVIDE', sp_.outputs['X'], CROWD_TILE), cb.inputs['X'])
        nt_.links.new(_math(nt_, 'DIVIDE', _math(nt_, 'SUBTRACT', sp_.outputs['Z'], z0_), z1_ - z0_), cb.inputs['Y'])
        img = _n(nt_, 'ShaderNodeTexImage')
        img.image = bpy.data.images.load(CROWD_PNG[key])
        img.extension = 'REPEAT'
        nt_.links.new(cb.outputs[0], img.inputs['Vector'])
        nt_.links.new(hazed(nt_, img.outputs['Color'], gain=False), em_.inputs['Color'])     # the tile already carries the stand gain
        nt_.links.new(em_.outputs[0], out_.inputs['Surface'])
        return m_
    cm_lo, cm_up = tile_mat('lo'), tile_mat('up')
wall_mat = hazed_emission('backwall', '#2A3148', 0.9)
roof_mat = hazed_emission('roof', '#465070', 0.9)               # underside of the roof, lit from the pitch
edge_mat = hazed_emission('roofedge', '#C9CEDA', 0.9)           # pale front edge of the roof
fascia_mat = hazed_emission('fascia', '#B9B2A6', 0.8)           # balcony front between the tiers


def block_mat(name, palette, block, strength, gap=0.0):
    """Emission in plain colour blocks along the object's X axis (perimeter boards, lamp rows). No text, no marks."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = _n(nt, 'ShaderNodeOutputMaterial')
    em = _n(nt, 'ShaderNodeEmission')
    tcb = _n(nt, 'ShaderNodeTexCoord')
    sp = _n(nt, 'ShaderNodeSeparateXYZ')
    nt.links.new(tcb.outputs['Object'], sp.inputs[0])
    u = _math(nt, 'MULTIPLY', sp.outputs['X'], 1 / block)
    idx = _math(nt, 'FRACT', _math(nt, 'MULTIPLY', _math(nt, 'FLOOR', u), 0.3819660113))
    rp = _n(nt, 'ShaderNodeValToRGB')
    rp.color_ramp.interpolation = 'CONSTANT'
    e = rp.color_ramp.elements
    e[0].position, e[0].color = 0.0, hexc(palette[0])
    e[1].position, e[1].color = 1 / len(palette), hexc(palette[1])
    for i in range(2, len(palette)):
        e.new(i / len(palette)).color = hexc(palette[i])
    nt.links.new(idx, rp.inputs['Fac'])
    nt.links.new(hazed(nt, rp.outputs['Color']), em.inputs['Color'])
    st = strength
    if gap:
        st = _math(nt, 'ADD', _math(nt, 'MULTIPLY', _math(nt, 'GREATER_THAN', _math(nt, 'FRACT', u), gap), strength), 0.30)
    if isinstance(st, (int, float)):
        em.inputs['Strength'].default_value = st
    else:
        nt.links.new(st, em.inputs['Strength'])
    nt.links.new(em.outputs[0], out.inputs['Surface'])
    return m


board_mat = block_mat('boards', ['#C8232B', '#F2EEE6', '#F4C543', '#27415E', '#F2EEE6', '#C8232B', '#2E7D4F', '#F2EEE6'], 7.0, 0.85)
if int(arg('--pbr', 1)):
    nt = board_mat.node_tree
    em_ = next(n for n in nt.nodes if n.type == 'EMISSION')
    out_ = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
    pb = _n(nt, 'ShaderNodeBsdfPrincipled')
    pb.inputs['Roughness'].default_value = 0.16
    col_ = em_.inputs['Color'].links[0].from_socket
    nt.links.new(col_, pb.inputs['Base Color'])
    nt.links.new(col_, pb.inputs['Emission Color'])
    pb.inputs['Emission Strength'].default_value = 0.55
    nt.links.new(pb.outputs[0], out_.inputs['Surface'])
lamp_mat = block_mat('lamps', ['#FFF6E0', '#F4F8FF'], 2.4, 3.0, gap=0.62)


STANDS = []


def stand(cx, cy, length, rot):
    STANDS.append((cx, cy, length, rot))
    """Two-tier raked stand: lower tier, balcony front, upper tier, back wall, lit roof with a pale edge and lamps, boards."""
    import bmesh
    L = length / 2
    parts = (  # (y0, z0, y1, z1, material) sections across the stand; y runs away from the pitch
        (-0.6, 0.0, -0.6, 1.0, board_mat),
        (0.0, 1.2, 11.0, 7.3, cm_lo), (11.0, 7.3, 11.0, 9.1, fascia_mat), (11.5, 9.1, 26.0, 20.3, cm_up),
        (26.0, 20.3, 26.0, 22.2, wall_mat), (3.0, 24.6, 27.0, 22.2, roof_mat), (3.0, 24.6, 3.0, 25.9, edge_mat),
        (3.4, 24.45, 3.95, 24.40, lamp_mat))
    for (y0, z0, y1, z1, mat) in parts:
        me2 = bpy.data.meshes.new('part')
        bm = bmesh.new()
        vs = [bm.verts.new(p) for p in ((-L, y0, z0), (L, y0, z0), (L, y1, z1), (-L, y1, z1))]
        bm.faces.new(vs)
        bm.to_mesh(me2)
        bm.free()
        o2 = bpy.data.objects.new('stand', me2)
        bpy.context.scene.collection.objects.link(o2)
        o2.location = (cx, cy, 0)
        o2.rotation_euler = (0, 0, rot)
        o2.data.materials.append(mat)
        o2.visible_shadow = False


stand(0, PY + 7, 178, 0)            # long enough to run into each other at the corners: a closed bowl
stand(0, -PY - 7, 178, math.pi)
stand(PX + 8, 0, 138, -math.pi / 2)
stand(-PX - 8, 0, 138, math.pi / 2)

# ---- procedural instancing: the crowd. One low-poly featureless supporter (38 triangles), instanced on a seeded grid of
# seats over both tiers of all four stands. Each instance gets its own height, lean and turn (from its seat quad) and a
# club-palette colour (Object Info > Random). Far, simple, out of focus: they read as people, not dots.
N_PEOPLE = 0
if PEOPLE == 1:
    import bmesh
    import random as _random
    pr = _random.Random(2001)

    def person_mesh():
        bm = bmesh.new()
        ring = lambda z, r, squash=0.72: [bm.verts.new((r * math.cos(i * math.pi / 3), r * squash * math.sin(i * math.pi / 3), z)) for i in range(6)]
        a, b, c = ring(0.0, 0.20), ring(0.42, 0.23), ring(0.58, 0.10)
        for lo, hi in ((a, b), (b, c)):
            for i in range(6):
                bm.faces.new((lo[i], lo[(i + 1) % 6], hi[(i + 1) % 6], hi[i]))
        torso_faces = len(bm.faces)
        top = bm.verts.new((0, 0, 0.84))
        h0, h1 = ring(0.62, 0.105, 1.0), ring(0.76, 0.105, 1.0)
        for i in range(6):
            bm.faces.new((c[i], c[(i + 1) % 6], h0[(i + 1) % 6], h0[i]))
            bm.faces.new((h0[i], h0[(i + 1) % 6], h1[(i + 1) % 6], h1[i]))
            bm.faces.new((h1[i], h1[(i + 1) % 6], top))
        bm.faces.ensure_lookup_table()
        for i, f in enumerate(bm.faces):
            f.material_index = 0 if i < torso_faces else 1
            f.smooth = True
        me_ = bpy.data.meshes.new('supporter')
        bm.to_mesh(me_)
        bm.free()
        return me_

    def random_palette(name, palette, strength, seed_mul):
        m_ = bpy.data.materials.new(name)
        m_.use_nodes = True
        nt_ = m_.node_tree
        nt_.nodes.clear()
        out_ = _n(nt_, 'ShaderNodeOutputMaterial')
        em_ = _n(nt_, 'ShaderNodeEmission')
        oi = _n(nt_, 'ShaderNodeObjectInfo')
        rp_ = _n(nt_, 'ShaderNodeValToRGB')
        rp_.color_ramp.interpolation = 'CONSTANT'
        e_ = rp_.color_ramp.elements
        pos = 0.0
        for i, (col_, share) in enumerate(palette):
            if i < 2:
                e_[i].position, e_[i].color = pos, hexc(col_)
            else:
                e_.new(pos).color = hexc(col_)
            pos += share
        nt_.links.new(_math(nt_, 'FRACT', _math(nt_, 'MULTIPLY', oi.outputs['Random'], seed_mul)), rp_.inputs['Fac'])
        nt_.links.new(hazed(nt_, rp_.outputs['Color']), em_.inputs['Color'])
        # top-lit look without lights: brighter towards the top of each figure
        tc = _n(nt_, 'ShaderNodeTexCoord')
        sp_ = _n(nt_, 'ShaderNodeSeparateXYZ')
        nt_.links.new(tc.outputs['Object'], sp_.inputs[0])
        nt_.links.new(_math(nt_, 'MULTIPLY', _math(nt_, 'ADD', _math(nt_, 'MULTIPLY', sp_.outputs['Z'], 0.55), 0.62), strength), em_.inputs['Strength'])
        nt_.links.new(em_.outputs[0], out_.inputs['Surface'])
        return m_

    sup = bpy.data.objects.new('supporter', person_mesh())
    bpy.context.scene.collection.objects.link(sup)
    sup.data.materials.append(random_palette('sup_shirt', [('#C8232B', 0.50), ('#A81E26', 0.14), ('#EFE9DD', 0.13), ('#D8414A', 0.10),
                                                           ('#2A2226', 0.07), ('#E9C24A', 0.06)], PEOPLE_GAIN, 1.0))
    sup.data.materials.append(random_palette('sup_head', [('#D9A77F', 0.30), ('#B98560', 0.22), ('#8A5E42', 0.18), ('#5A3E2E', 0.12),
                                                          ('#C8232B', 0.10), ('#2A2226', 0.08)], PEOPLE_GAIN * 0.95, 7.31))
    sup.visible_shadow = False
    verts, faces = [], []
    for (cx, cy, length, rot) in STANDS:
        R = Matrix.Rotation(rot, 3, 'Z')
        for (y0, z0, y1, z1, pitch_row) in ((0.5, 1.45, 10.6, 7.05, ROWP), (12.0, 9.35, 25.6, 19.95, ROWP * 1.08)):
            rows = int(math.hypot(y1 - y0, z1 - z0) / pitch_row)
            for r_ in range(rows):
                fy = y0 + (y1 - y0) * (r_ + 0.5) / rows
                fz = z0 + (z1 - z0) * (r_ + 0.5) / rows
                x = -length / 2 + 1.0 + pr.uniform(0, 0.3)
                while x < length / 2 - 1.0:
                    x += SEAT + pr.uniform(-0.05, 0.05)
                    if (x % 14.0) < 1.1 or pr.random() < 0.06:          # gangways and the odd empty seat
                        continue
                    k = PSCALE * pr.uniform(0.86, 1.16) * (1.0 if pr.random() > 0.12 else 1.32)     # height; one in eight is on their feet
                    yaw = pr.uniform(-0.5, 0.5) + rot
                    c_ = R @ Vector((x, fy + pr.uniform(-0.08, 0.08), fz)) + Vector((cx, cy, 0))
                    ax = Vector((math.cos(yaw), math.sin(yaw), 0)) * (k / 2)
                    ay = Vector((-math.sin(yaw), math.cos(yaw), pr.uniform(-0.10, 0.10))) * (k / 2)      # small lean
                    i0 = len(verts)
                    verts += [c_ - ax - ay, c_ + ax - ay, c_ + ax + ay, c_ - ax + ay]
                    faces.append((i0, i0 + 1, i0 + 2, i0 + 3))
    seats_me = bpy.data.meshes.new('seats')
    seats_me.from_pydata([tuple(v) for v in verts], [], faces)
    seats = bpy.data.objects.new('crowd_instancer', seats_me)
    bpy.context.scene.collection.objects.link(seats)
    sup.parent = seats
    seats.instance_type = 'FACES'
    seats.use_instance_faces_scale = True
    seats.show_instancer_for_render = False
    seats.show_instancer_for_viewport = False
    N_PEOPLE = len(faces)
    print('CROWD instances', N_PEOPLE, flush=True)
if BAKE:
    # render one 42 m section of each tier of the first stand, square-on and orthographic, and keep it as a tile
    cx_, cy_, len_, rot_ = STANDS[0]
    bcam = bpy.data.cameras.new('bake')
    bcam.type = 'ORTHO'
    bcam.ortho_scale = CROWD_TILE
    bo = bpy.data.objects.new('bake', bcam)
    bpy.context.scene.collection.objects.link(bo)
    sc.camera = bo
    sc.cycles.samples = 16
    sc.cycles.use_denoising = False
    for key, (z0_, z1_) in CROWD_Z.items():
        bo.location = (cx_ + CROWD_TILE / 2, cy_ - 2.0, (z0_ + z1_) / 2)
        bo.rotation_mode = 'XYZ'
        bo.rotation_euler = (math.pi / 2, 0, 0)
        sc.render.resolution_x, sc.render.resolution_y = int(CROWD_TILE * CROWD_PPM), int((z1_ - z0_) * CROWD_PPM)
        sc.render.resolution_percentage = 100
        sc.render.filepath = CROWD_PNG[key]
        bpy.ops.render.render(write_still=True)
    n_tile = sum(1 for f_ in seats_me.polygons if 0 <= (f_.center.x - cx_) < CROWD_TILE and abs(f_.center.y - cy_ - 13) < 14)
    json.dump({'instances_in_scene': N_PEOPLE, 'instances_in_tile': n_tile, 'triangles_per_instance': len(sup.data.polygons) + 6,
               'tile_m': CROWD_TILE, 'px_per_m': CROWD_PPM}, open(os.path.join(lib.HERE, 'work/crowd_bake.json'), 'w'))
    print('BAKED crowd tiles', CROWD_PNG, 'instances in tile', n_tile, flush=True)
    sys.exit()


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
SUNS = []
halos = []
for sx in (-1, 1):
    for sy in (-1, 1):
        for k in (-1, 1):
            h = disc(halo, 13)
            h.location = (sx * (PX - 8 + k * 9), sy * (PY + 36), 29)
            h.color = (1, 1, 1, 1)
            halos.append(h)
        SUNS.append(add_light('SUN', (sx * 42, sy * 42, 95), (0, 0, 0), KEY, '#E6EEFF', size=2.5))
add_light('SUN', (-10, -30, 40), (0, 0, 0), 1.0, '#FFE9C8', size=6)

RIM_GAIN = float(arg('--rim', 1.0))
RIM = add_light('SUN', (0, 0, 30), (0, 0, 0), 2.0, '#FFFFFF', size=1.5)     # aimed per shot by set_rim()

# wind: plain flags on poles along the balcony fronts, all blown the same way by a seeded wave (no marks on them)
import random
FLAG_NU, FLAG_NV, FLAG_L, FLAG_H = 7, 3, 3.6, 2.2
WIND = Vector((1.0, 0.28, 0.0)).normalized()
WPERP = Vector((-0.28, 1.0, 0.0)).normalized()
flag_mats = [hazed_emission('flag_red', '#D42C33', 0.9), hazed_emission('flag_white', '#F2EEE6', 0.85)]
pole_mat = hazed_emission('pole', '#D8D8D8', 0.7)
FLAGS = []
_fr = random.Random(7)
for (cx, cy, length, rot) in STANDS:
    R = Matrix.Rotation(rot, 3, 'Z')
    x = -length / 2 + 14
    while x < length / 2 - 14:
        base = R @ Vector((x + _fr.uniform(-2, 2), 10.7, 9.1)) + Vector((cx, cy, 0))
        me = bpy.data.meshes.new('flag')
        vs = [(0, 0, 0)] * (FLAG_NU * FLAG_NV)
        fs = [(i + j * FLAG_NU, i + 1 + j * FLAG_NU, i + 1 + (j + 1) * FLAG_NU, i + (j + 1) * FLAG_NU) for j in range(FLAG_NV - 1) for i in range(FLAG_NU - 1)]
        me.from_pydata(vs, [], fs)
        o = bpy.data.objects.new('flag', me)
        bpy.context.scene.collection.objects.link(o)
        o.data.materials.append(flag_mats[len(FLAGS) % 2])
        o.visible_shadow = False
        bpy.ops.mesh.primitive_cube_add(size=1, location=(base.x, base.y, base.z + 2.6))
        pole = bpy.context.object
        pole.scale = (0.09, 0.09, 5.2)
        pole.data.materials.append(pole_mat)
        pole.visible_shadow = False
        FLAGS.append((me, base + Vector((0, 0, 5.2)), _fr.uniform(0, 6.28), _fr.uniform(0, 6.28), _fr.uniform(0.85, 1.15)))
        x += 19


def update_flags(t):
    for me, top, p1, p2, k in FLAGS:
        co = []
        for j in range(FLAG_NV):
            for i in range(FLAG_NU):
                u = i / (FLAG_NU - 1)
                wave = 0.34 * u * math.sin(2 * math.pi * (1.05 * k * t - 1.25 * u) + p1) + 0.12 * u * math.sin(2 * math.pi * (2.3 * t - 2.8 * u) + p2)
                p = top + WIND * (u * FLAG_L) + WPERP * wave + Vector((0, 0, -j / (FLAG_NV - 1) * FLAG_H - 0.45 * u * u + 0.10 * wave))
                co += [p.x, p.y, p.z]
        me.vertices.foreach_set('co', co)
        me.update()


# volumetric light, the cheap way: a soft camera-facing beam under each floodlight glow (no volume scatter)
def beam_material():
    m = bpy.data.materials.new('beam')
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = _n(nt, 'ShaderNodeOutputMaterial')
    em = _n(nt, 'ShaderNodeEmission')
    em.inputs['Color'].default_value = hexc('#DCE9FF')
    em.inputs['Strength'].default_value = 1.6
    tr = _n(nt, 'ShaderNodeBsdfTransparent')
    uvn = _n(nt, 'ShaderNodeTexCoord')
    sp = _n(nt, 'ShaderNodeSeparateXYZ')
    nt.links.new(uvn.outputs['UV'], sp.inputs[0])
    across = _math(nt, 'POWER', _math(nt, 'SINE', _math(nt, 'MULTIPLY', sp.outputs['X'], math.pi)), 2.0)
    along = _math(nt, 'POWER', _math(nt, 'SUBTRACT', 1.0, sp.outputs['Y'], clamp=True), 1.4)
    fac = _math(nt, 'MULTIPLY', _math(nt, 'MULTIPLY', across, along), BEAM)
    ms = _n(nt, 'ShaderNodeMixShader')
    nt.links.new(fac, ms.inputs['Fac'])
    nt.links.new(tr.outputs[0], ms.inputs[1])
    nt.links.new(em.outputs[0], ms.inputs[2])
    nt.links.new(ms.outputs[0], out.inputs['Surface'])
    return m


BEAM = float(arg('--beam', 0.16))
beam_mat = beam_material()


def make_beam():
    me = bpy.data.meshes.new('beam')
    me.from_pydata([(0, 0, 0)] * 4, [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name='uv')
    for li, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
        uv.data[li].uv = c
    o = bpy.data.objects.new('beam', me)
    bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(beam_mat)
    o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
    return o


halo3 = disc(halo, 15)          # one floodlight glow placed for the red-card shot
halo3.color = (1, 1, 1, 0.8)
BEAMS = [(h, make_beam()) for h in halos + [halo3]] if BEAM > 0 else []


def update_beams():
    cp = Vector(cam.location)
    for h, b in BEAMS:
        b.hide_render = h.hide_render
        if h.hide_render:
            continue
        P = Vector(h.location)
        Q = Vector((P.x * 0.30, P.y * 0.25, 2.0))
        Q = P + (Q - P).normalized() * min(42.0, (Q - P).length)
        wv = (Q - P).cross(cp - P)
        if wv.length < 1e-6:
            b.hide_render = True
            continue
        wv.normalize()
        co = [P - wv * 2.2, P + wv * 2.2, Q + wv * 9.0, Q - wv * 9.0]
        b.data.vertices.foreach_set('co', [c for p in co for c in p])
        b.data.update()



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
STREAKS = [disc(puff_mat) for i in range(5)]

cam = add_camera(50)
cam.data.dof.use_dof = True
cam.data.clip_end = 400

# staging only needs the bones: keep the heavy meshes out of the viewport depsgraph so view_layer.update() is cheap
for fg in (keane, haal, ref):
    for o in fg.children:
        o.hide_viewport = True


# ------------------------------------------------------------------ helpers
def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, x):
    return a + (b - a) * x


def bump(x):
    """0 -> 1 -> 0 over x in 0..1, smooth at both ends (anticipation dips)."""
    return math.sin(math.pi * max(0.0, min(1.0, x))) ** 2


def spring(tau, k=6.0, w=9.0):
    """0 -> 1 with a damped overshoot."""
    return 1 - math.exp(-k * tau) * math.cos(w * tau) if tau > 0 else 0.0


FIG_H = 1.87
CAP = 0.752            # nothing protected (ball, boots, heads, torsos) may sit lower than this: the caption chip starts at 0.778
TORSO = ('pelvis', 'spine_01', 'spine_02', 'spine_03', 'neck_01', 'Head', 'clavicle_l', 'clavicle_r', 'upperarm_l', 'upperarm_r')
CUR = {'t': 0.0, 'shot': 0, 'contact': None}


def dist_for(frac, lens):
    """Camera distance at which a standing figure fills `frac` of the frame height."""
    return FIG_H * lens / (36.0 * frac)


def protected():
    """What a caption or name tag may never cover: (label, world point, radius in metres)."""
    pts = []
    if not ball.hide_render:
        pts.append(('ball', ball.matrix_world.translation.copy(), 0.125))
    for fg in (keane, haal, ref):
        if fg.children[0].hide_render:
            continue
        mw, pb = fg.matrix_world, fg.pose.bones
        for b in ('foot_l', 'foot_r', 'ball_l', 'ball_r'):
            pts.append((fg.name + ' boot', mw @ pb[b].head, 0.07))
        for b in ('ball_l', 'ball_r'):
            pts.append((fg.name + ' boot', mw @ pb[b].tail, 0.05))
        hb = pb['Head']
        pts.append((fg.name + ' head', mw @ (hb.head + (hb.tail - hb.head).normalized() * 0.13), 0.15))
        for b in TORSO:
            pts.append((fg.name + ' torso', mw @ pb[b].head, 0.12))
    if CUR['contact'] is not None:
        pts.append(('point of contact', CUR['contact'], 0.14))
    return pts


def drift(t, shot):
    """Slight handheld drift: seeded sums of slow sines, a different phase set per set-up. Returns (dx, dy, dz, yaw, pitch)."""
    r = random.Random(1000 + shot)
    out = []
    for amp in (0.022, 0.022, 0.012, 0.0022, 0.0016):
        out.append(amp * sum(math.sin(2 * math.pi * f * t + r.uniform(0, 6.28)) / (1 + i) for i, f in enumerate((0.23, 0.41, 0.77))))
    return out


def set_cam(pos, target, lens=50, ground=None, gy=0.74, fstop=2.0, focus=None, pan=0.0, cap=CAP, handheld=1.0):
    """Aim the camera, lens-shift so `ground` sits at `gy` of the frame height, then shift further up if any protected
    point (ball, boot, head, torso) would sit below `cap`. `pan` (degrees) swings the aim for whip-pans."""
    dx, dy, dz, dyaw, dpit = [v * handheld for v in drift(CUR['t'], CUR['shot'])]
    pos = Vector(pos) + Vector((dx, dy, dz))
    cam.location = pos
    look_at(cam, target)
    cam.rotation_quaternion = Quaternion((0, 0, 1), math.radians(pan) + dyaw) @ cam.rotation_quaternion @ Quaternion((1, 0, 0), dpit)
    CUR['pan'] = pan
    cam.data.lens = lens
    cam.data.shift_y = 0.0
    cam.data.dof.aperture_fstop = fstop
    cam.data.dof.focus_distance = (Vector(focus if focus else target) - pos).length
    bpy.context.view_layer.update()
    pts = protected()
    g0 = 1 - world_to_camera_view(sc, cam, Vector(ground)).y if ground is not None else None
    low0 = []
    for _, p, r in pts:
        v = world_to_camera_view(sc, cam, p)
        if v.z > 0.25 and -0.05 < v.x < 1.05:
            low0.append(1 - v.y + r * lens / (36.0 * v.z))
    ref_p = Vector(ground) if ground is not None else Vector(target)
    ya = 1 - world_to_camera_view(sc, cam, ref_p).y
    cam.data.shift_y = 0.1
    bpy.context.view_layer.update()
    yb = 1 - world_to_camera_view(sc, cam, ref_p).y
    per = (yb - ya) / 0.1                     # screen y moved per unit of lens shift (the same for every point)
    sh = (gy - g0) / per if g0 is not None else 0.0
    if low0:
        worst = max(low0) + sh * per
        if worst > cap:
            sh -= (worst - cap) / per
    cam.data.shift_y = sh
    bpy.context.view_layer.update()
    for h in halos:       # halos are billboards
        look_at(h, pos)
    CUR['campos'] = pos.copy()


def set_ball(x, y, roll, stretch=1.0):
    ball.location = (x, y, 0.11)
    if stretch != 1.0:                       # stretch along its travel (world X), volume kept
        ball.rotation_euler = (0, 0, 0)
        ball.scale = (stretch, 1 / math.sqrt(stretch), 1 / math.sqrt(stretch))
    else:
        ball.rotation_euler = (0.3, roll, 0.5)
        ball.scale = (1, 1, 1)


def hide_all():
    for f in (keane, haal, ref):
        show(f, False)
        f.scale = (1, 1, 1)
    ball.hide_render = True
    for c in ball.children:
        c.hide_render = True
    card.hide_render = True
    for o, *_ in CLODS:
        o.hide_render = True
    for o, *_ in PUFFS:
        o.hide_render = True
    for o in STREAKS:
        o.hide_render = True
    halo3.hide_render = True
    CUR['contact'] = None


def show_ball():
    ball.hide_render = False
    for c in ball.children:
        c.hide_render = False


def read_pose(arm):
    return {pb.name: (pb.location.copy(), pb.rotation_quaternion.copy()) for pb in arm.pose.bones}


neutral_pose(ref)
NEUTRAL = read_pose(ref)
ARM_BONES = [b.name for b in ref.pose.bones if any(k in b.name for k in ('clavicle', 'arm', 'hand', 'index', 'middle', 'ring', 'pinky', 'thumb'))]


# ------------------------------------------------------------------ inverse kinematics: planted feet stay planted
def _rot_about(arm, bone, axis, angle, pivot):
    pb = arm.pose.bones[bone]
    pb.matrix = Matrix.Translation(pivot) @ Matrix.Rotation(angle, 4, axis) @ Matrix.Translation(-pivot) @ pb.matrix
    bpy.context.view_layer.update()


def ik_leg(arm, side, target_world):
    """Analytic two-bone solve: bend the knee (in its current bend plane) until the hip-ankle distance matches, then
    swing the thigh so the ankle lands on the target."""
    bpy.context.view_layer.update()
    T = arm.matrix_world.inverted() @ Vector(target_world)
    th, ca, ft = (arm.pose.bones[f'{n}_{side}'] for n in ('thigh', 'calf', 'foot'))
    H, K, A = th.matrix.translation.copy(), ca.matrix.translation.copy(), ft.matrix.translation.copy()
    l1, l2 = (K - H).length, (A - K).length
    d = max(abs(l1 - l2) * 1.02, min((T - H).length, (l1 + l2) * 0.998))
    axis = (H - K).cross(A - K)
    if axis.length < 1e-5:
        axis = Vector(ca.matrix.col[0][:3])
    axis.normalize()
    cur = (H - K).angle(A - K)
    want = math.acos(max(-1.0, min(1.0, (l1 * l1 + l2 * l2 - d * d) / (2 * l1 * l2))))
    _rot_about(arm, ca.name, axis, want - cur, K)
    A2 = ft.matrix.translation.copy()
    q = (A2 - H).rotation_difference(T - H)
    th.matrix = Matrix.Translation(H) @ q.to_matrix().to_4x4() @ Matrix.Translation(-H) @ th.matrix
    bpy.context.view_layer.update()


PINC, PINS = {}, {}
PLANT_Z = {}


def _fk(fig, key, fn, k):
    ck = (key, k)
    if ck not in PINC:
        fn(k / 24.0)
        bpy.context.view_layer.update()
        mw = fig.matrix_world
        PINC[ck] = {s: (mw @ fig.pose.bones['ball_' + s].head).copy() for s in 'lr'}
    return PINC[ck]


def pinned(fig, key, fn, tm, body=None, force=False):
    """Pose `fig` with fn(tm) (plain clip playback + placement), then pin each planted foot where it first touched down.
    The ball of the foot is 'planted' while it is within 2.5 cm of its lowest height. `body` may then move the body
    (anticipation dip, lean); the legs are re-solved so the feet stay put. force=True solves both legs regardless."""
    thr = PLANT_Z[key.split(':')[0]]
    k0 = math.floor(tm * 24 + 1e-6)
    anchors = {}
    for s in 'lr':
        k = k0
        if _fk(fig, key, fn, k)[s].z >= thr:
            continue
        while (key, s, k) not in PINS:
            if k - 1 < k0 - 60 or _fk(fig, key, fn, k - 1)[s].z >= thr:
                PINS[(key, s, k)] = k
                break
            k -= 1
        start = PINS[(key, s, k)]
        for kk in range(k, k0 + 1):
            PINS[(key, s, kk)] = start
        anchors[s] = _fk(fig, key, fn, start)[s]
    fn(tm)
    bpy.context.view_layer.update()
    mw = fig.matrix_world
    targets = {}
    for s in 'lr':
        a = (mw @ fig.pose.bones['foot_' + s].head).copy()
        b = mw @ fig.pose.bones['ball_' + s].head
        if s in anchors and b.z < thr:
            a.x += anchors[s].x - b.x
            a.y += anchors[s].y - b.y
            targets[s] = a
        elif force:
            targets[s] = a
    if body:
        body()
    for s, a in targets.items():
        ik_leg(fig, s, a)
    return targets


# ------------------------------------------------------------------ timing
HOOK_END = 28 / 12                   # hook shot: the tackle first, 2.33 s; then the story starts with the walk-up
HOOK_FREEZE = 23 / 12                # hit stop on "five grand"
T_C = 181 / 12                       # the frame the boot meets the leg (T_CONTACT lies inside this frame)
HIT_STOP = 2 / 12                    # two drawings (four video frames) held on contact
T_SLOW0, T_SLOW1, SLOW = T_C - 1.75, T_C - 1.35, 0.42
T_CUT = T_SLOW0 - 0.05               # shot 2 cuts from "behind Haaland" to "behind Keane" as the slow motion starts


def rate(t):
    """Speed ramp on the tackle: real time -> slow motion -> (hit stop) -> real time."""
    if t >= T_C + HIT_STOP:
        return 1.0
    if t >= T_C:
        return 0.0
    return lerp(1.0, SLOW, ease((t - T_SLOW0) / (T_SLOW1 - T_SLOW0)))


def sim(t, _c={}):
    """Integrated sim time since S2 for shot 2."""
    k = round(t * 240)
    if not _c:
        acc, _c[round(S2 * 240)] = 0.0, 0.0
        for i in range(round(S2 * 240) + 1, round(END * 240) + 2):
            acc += rate((i - 0.5) / 240) / 240
            _c[i] = acc
    return _c[max(min(k, max(_c)), min(_c))]


SLIDE_AT = 0.45                      # sim seconds from slide start to contact (lead foot fully extended)
S_CONTACT = sim(T_C)
S_SLIDE = S_CONTACT - SLIDE_AT
AIM2B = float(arg('--aim2b', 0.0))
DKMIN = float(arg("--dkmin", 3.8))
BUMP2B = float(arg('--bump2b', 0.12))
DH2B = float(arg('--dh2b', 5.0))
CH2B = float(arg('--ch2b', 0.55))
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
    return 0 if t < HOOK_END - 1e-6 else 1 if t < S1B else 2 if t < S2 else 3 if t < T_CUT else 4 if t < S3 else 5


NAMES = ['0 hook: boot and ball', '1a behind Keane', '1b run', '2a over Haaland', '2b slide', '3 red card']
SIZES = ['close-up, fast push-in', 'medium from behind, slow push-in', 'low-angle hero, orbiting track', 'over-the-shoulder, rack focus',
         'low reverse, crash-in', 'low-angle hero, slow push-in']
# colour script, 3D half: key colour and level, rim colour and level per beat (compose.py grades the same beats)
BEAT = {0: ('#FFF0DC', 1.08, '#FFE2D0', 2.6), 1: ('#DDE8FF', 0.95, '#CFE0FF', 1.6), 2: ('#FFEBD2', 1.04, '#FFD0C0', 2.4),
        3: ('#EEF0FF', 1.00, '#C4E2FF', 2.2), 4: ('#FFF0DC', 1.08, '#FFF4EA', 2.6), 5: ('#D6DFF0', 0.92, '#E6EEFF', 1.9)}
HALO_OK = {}


def set_rim(subject, side=1.0):
    """Rim light per hero: a sun from behind the subject (seen from the camera), 35 degrees to one side and raised."""
    d = Vector(subject) - CUR['campos']
    d.z = 0
    d.normalize()
    d = Matrix.Rotation(math.radians(38 * side), 3, 'Z') @ d
    RIM.location = Vector(subject) + d * 40 + Vector((0, 0, 24))
    look_at(RIM, subject)


def stage(t):
    """Pose everything for time t (seconds). Returns (main figures, other visible figures)."""
    hide_all()
    shot = shot_of(t)
    CUR['t'], CUR['shot'] = t, shot
    kc, kg, rc, rg = BEAT[shot]
    for s_ in SUNS:
        s_.data.color = hexc(kc)[:3]
        s_.data.energy = KEY * kg
    RIM.data.color = hexc(rc)[:3]
    RIM.data.energy = rg * RIM_GAIN
    r = _stage(t)
    update_shadows()
    update_flags(t)
    ok = HALO_OK.get(shot)
    for i, h in enumerate(halos):
        h.hide_render = bool(ok is not None and not ok[i])
    update_beams()
    return r


def m_keane_walk(t):
    apply_pose(keane, sample_loop('Walk_Loop', t / T_WALK))
    place(keane, -5.0 + V_WALK * t, 0, -90)


def m_haal_walk1(t):
    apply_pose(haal, sample_loop('Walk_Loop', 0.3 + 0.55 * t / T_WALK))
    place(haal, 5.2 + V_WALK * 0.55 * t, -1.25, -90)


RUN_K = 0.8


def run_dist(tau):
    """Distance covered tau seconds into shot 1b: he holds a beat (wind-up), then eases up to speed. No linear start."""
    v = V_JOG * RUN_K
    a, b = 0.22, 0.85                      # still until a, full speed from b
    if tau <= a:
        return 0.0
    if tau >= b:
        return v * ((b - a) / 2 + (tau - b))
    x = (tau - a) / (b - a)
    return v * (b - a) * (x ** 3 - x ** 4 / 2)       # integral of ease(x)


def m_keane_run(tau):
    d = run_dist(tau)
    w = ease((tau - 0.18) / 0.55)
    pose = blend(sample_loop('Walk_Loop', 0.52), sample_loop('Jog_Fwd_Loop', 0.10 + d / (V_JOG * T_JOG)), w)
    apply_pose(keane, pose)
    place(keane, -18 + d, 0, -90)


def m_haal_s2(s):
    xh = XH_C + V_WALK * (S_CONTACT - s)
    hp = sample_loop('Walk_Loop', 0.62 + (s - S_CONTACT) / T_WALK)
    if s > S_CONTACT:                                # first beat of the reaction only, then the cut
        hp = blend(hp, sample('Hit_Knockback', 2), min(0.6, (s - S_CONTACT) * 9))
        xh = XH_C + 1.2 * (s - S_CONTACT)
    apply_pose(haal, hp)
    place(haal, xh, 0, 90)
    return xh


def m_keane_s2(s):
    pose, xk, kz = keane_s2(s)
    apply_pose(keane, pose)
    place(keane, xk, KY, -90, z=kz)
    return xk


OX, OY, RX = 16.5, 7.5, 0.46                                   # red-card spot: clear of the halfway line and centre circle
T_IN, D_IN = 0.80, 0.62


def m_ref(tt):
    """Referee: one decelerating stride towards camera, ending on a mid-stance pose, then settle into the stand."""
    q = max(0.0, min(1.0, tt / T_IN))
    done = D_IN * (1 - (1 - q) ** 2)
    ph = REF_PH_END - (D_IN - done) / (V_WALK * T_WALK)
    w = ease((tt - 0.50) / 0.50)
    pose = blend(sample_loop('Walk_Loop', ph), NEUTRAL, w)
    for bname in ARM_BONES:
        pose[bname] = NEUTRAL[bname]
    apply_pose(ref, pose)
    place(ref, OX + RX, OY + D_IN - done, 180)


def m_keane_off(tt):
    dist = 0.5 + V_WALK * tt
    hd = facing(8)
    apply_pose(keane, sample_loop('Walk_Loop', 0.1 + tt / T_WALK))
    place(keane, OX - 0.66 + hd.x * dist, OY + 1.1 + hd.y * dist, 8)


def tackle(s, t_fx, campos_fn):
    """Shared staging of the challenge at sim time s (used by the hook shot and by set-ups 2a/2b)."""
    show(keane, True)
    show(haal, True)
    show_ball()
    xh = m_haal_s2(s)
    if s <= S_CONTACT:
        pinned(haal, 'Walk:haal2', lambda x: m_haal_s2(x), s)
    xk = m_keane_s2(s)
    if s < S_SLIDE:
        ant = bump((s - (S_SLIDE - 0.16)) / 0.20)            # anticipation: he drops and leans before he goes to ground

        def body():
            keane.location.z -= 0.055 * ant
            rotate_bone(keane, 'spine_01', (1, 0, 0), 9 * ant)
        pinned(keane, 'Jog:keane2', lambda x: m_keane_s2(x), s, body=body if ant > 0.01 else None, force=ant > 0.01)
    fast = s > S_CONTACT
    bx = xh - 0.62 if not fast else XH_C - 0.62 + 6.0 * (s - S_CONTACT)
    set_ball(bx, -0.42, -bx / 0.11, stretch=1.30 if fast else 1.0)
    bpy.context.view_layer.update()
    if s > S_CONTACT - 0.12:
        kf = max((keane.matrix_world @ keane.pose.bones[b].tail for b in ('ball_l', 'ball_r')), key=lambda p: p.x)
        CUR['contact'] = kf.copy()
    return xk, xh


def slide_fx(s, cpos):
    """Grass clods, soft puffs and a ground-dust streak off the slide (seeded, ballistic, no physics cache)."""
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
    for i, o in enumerate(STREAKS):                       # dust lying along the slide path, laid down as he passes
        ds = 0.06 + 0.07 * i
        age = s - (S_SLIDE + ds)
        if age <= 0 or age > 0.9:
            continue
        _, x0, _ = keane_s2(S_SLIDE + ds)
        o.hide_render = False
        o.location = (x0 - 0.25, KY + (0.10 if i % 2 else -0.08), 0.03 + 0.001 * i)
        o.rotation_euler = (0, 0, 0)
        o.scale = (1.5 + 1.2 * age, 0.42 + 0.5 * age, 1)
        o.color = (1, 1, 1, 0.34 * (1 - age / 0.9) * min(1.0, age / 0.05))


def _stage(t):
    shot = shot_of(t)
    if shot == 0:
        # ---- hook: the tackle first. Close on boot and ball from low in front, fast push-in, slow motion, hit stop.
        u = min(1.0, t / HOOK_FREEZE)
        s = lerp(S_CONTACT - 0.40, S_CONTACT - 0.035, 1 - (1 - u) ** 2.2)     # decelerates into the freeze
        xk, xh = tackle(s, t, None)
        hold = max(0.0, t - HOOK_FREEZE)
        push = 1 - (1 - u) ** 3
        cpos = Vector((XK_C + 1.10, lerp(-3.15, -2.45, push) + 0.20 * hold, lerp(0.34, 0.17, push)))
        pan = 0.0
        if t >= HOOK_END - 2.5 / 12:                       # whip-pan out of the hook
            pan = -(9 if t < HOOK_END - 1.5 / 12 else 38)
        slide_fx(s, cpos)
        set_cam(cpos, (XK_C + 0.92, 0.0, 0.46), lens=42, ground=None, fstop=2.2, focus=(XK_C + 0.9, -0.1, 0.3), pan=pan, handheld=0.5)
        set_rim((XK_C + 0.5, 0, 0.5), -1)
        return [keane], [haal]
    if shot == 1:
        # ---- shot 1a: medium from behind Keane (name and number large) as he walks at Haaland; slow push-in
        show(keane, True)
        show(haal, True)
        show_ball()
        u = ease((t - HOOK_END) / (S1B - HOOK_END))
        xk = -5.0 + V_WALK * t
        pinned(haal, 'Walk:haal1', m_haal_walk1, t)
        pinned(keane, 'Walk:keane1', m_keane_walk, t)
        xh = 5.2 + V_WALK * 0.55 * t
        set_ball(xh + 0.55, -1.05, (xh + 0.55) / 0.11)
        lens = 65
        d = dist_for(lerp(0.53, 0.60, u), lens)
        pan = 0.0
        if t < HOOK_END + 1.5 / 12:                        # whip-pan arrives
            pan = 30 if t < HOOK_END + 0.5 / 12 else 7
        set_cam((xk - d, lerp(-0.50, -0.30, u), 1.32), (xk + 3.0, -0.33, 1.12), lens=lens, ground=(xk, 0, 0), gy=0.735, fstop=2.8,
                focus=(xk, 0, 1.2), pan=pan)
        set_rim((xk, 0, 1.2), 1)
        return [keane], [haal]
    if shot == 2:
        # ---- shot 1b: low-angle hero. Wind-up, then Keane breaks into a run; camera orbits from behind to his flank
        show(keane, True)
        tau = t - S1B
        u = tau / (S2 - S1B)
        ant = bump(tau / 0.50)                              # anticipation: crouch and lean before the first stride
        launch = bump((tau - 0.42) / 0.40)

        def body():
            keane.location.z -= 0.075 * ant
            keane.scale = (1 + 0.02 * ant - 0.012 * launch, 1 + 0.02 * ant - 0.012 * launch, 1 - 0.04 * ant + 0.03 * launch)
            rotate_bone(keane, 'spine_01', (1, 0, 0), 14 * ant)
            rotate_bone(keane, 'Head', (1, 0, 0), -8 * ant)
        pinned(keane, 'Jog:keane1b', m_keane_run, tau, body=body if tau < 0.85 else None, force=tau < 0.5)
        xk = -18 + run_dist(tau)
        a = math.radians(lerp(200, 242, ease(u)))       # 180 = dead behind, 270 = square on his right flank
        lens = 70
        r = dist_for(lerp(0.575, 0.615, ease(u)), lens)
        set_cam((xk + r * math.cos(a), r * math.sin(a), 0.80), (xk - 0.10, 0, 1.0), lens=lens, ground=(xk, 0, 0), gy=0.735, fstop=2.4,
                focus=(xk, 0, 1.1))
        set_rim((xk, 0, 1.1), -1)
        return [keane], []
    if shot in (3, 4):
        s = sim(t)
        xk, xh = tackle(s, t, None)
        gap = xh - xk
        if shot == 3:
            # ---- shot 2a: over Haaland's shoulder (name and number large); rack focus from his back to Keane charging in
            u = (t - S2) / (T_CUT - S2)
            lens = 65
            d = dist_for(lerp(0.535, 0.575, ease(u)), lens)
            b = math.radians(14)
            cpos = Vector((xh + d * math.cos(b), -d * math.sin(b), 1.42))
            yaw = math.radians(lerp(9.8, 8.6, u))        # aim a little to Haaland's left so Keane has the open side of frame
            tgt = cpos + Vector((-math.cos(yaw), math.sin(yaw), -0.055)) * 10
            rack = ease((u - 0.42) / 0.22)
            fpt = Vector((xh, 0, 1.2)).lerp(Vector((xk, KY, 1.2)), rack)
            set_cam(cpos, tgt, lens=lens, ground=(xh, 0, 0), gy=0.735, fstop=lerp(3.2, 2.0, rack), focus=fpt)
            set_rim((xh, 0, 1.2), 1)
            return [haal], [keane]
        # ---- shot 2b: reverse angle, low behind Keane; the camera crashes in as he goes to ground so a player always fills the frame
        w = ease((s - S_SLIDE + 0.20) / 0.30)
        u = (t - T_CUT) / (T_C - T_CUT)
        lens = 50
        a = math.radians(lerp(25, 33, w))
        dk = lerp(dist_for(0.60, lens), max(lerp(DKMIN, 3.25, ease((s - S_SLIDE - 0.04) / 0.22)), DH2B - min(gap, 7.0) * math.cos(a)), w) - 0.15 * ease(u)   # ends as a near-static camera holding Haaland's size
        cpos = Vector((xk - dk * math.cos(a), KY + dk * math.sin(a), lerp(1.05, CH2B, w)))
        mid = Vector((xk + min(gap, 7.0) * (lerp(0.16, 0.22, w) - BUMP2B * bump(w ** 2.2)) + AIM2B * w, 0.05, lerp(1.0, 0.80, w)))
        slide_fx(s, cpos)
        set_cam(cpos, mid, lens=lens, ground=(xk, KY, 0), gy=0.735, fstop=2.8, focus=(xk + min(gap, 2.5) * 0.5, 0, 0.9), handheld=0.6)
        set_rim((xk + gap * 0.5, 0, 0.9), 1)
        return ([keane, haal], []) if gap < 3.2 else ([keane], [haal])
    # ---- shot 3: low-angle hero. Referee strides in, arm dips then the card goes up with overshoot; Keane walks away
    show(keane, True)
    show(ref, True)
    card.hide_render = False
    tt = t - S3
    w = ease((tt - 0.50) / 0.50)
    land = bump((tt - 0.62) / 0.36)

    def body():
        ref.location.z -= 0.040 * land                                 # weight drops on the plant (knees give: IK keeps the feet)
        ref.scale = (1 + 0.012 * land, 1 + 0.012 * land, 1 - 0.022 * land)
    pinned(ref, 'Walk:ref', m_ref, tt, body=body, force=True)
    ant = bump(tt / 0.26)                                               # anticipation: the card arm dips back before it rises
    tau = max(0.0, tt - 0.17)
    u = spring(tau)
    v = spring(max(0.0, tt - 0.62), 5.0, 6.5)                           # pointing arm follows through later and looser
    v2 = spring(max(0.0, tt - 0.74), 4.5, 7.5)                          # forearm and hand drag behind the upper arm
    sway = 0.5 * math.sin(2 * math.pi * 0.45 * tt + 1.0) * ease((tt - 1.1) / 0.5)
    rotate_bone(ref, 'spine_01', (1, 0, 0), 5 * (1 - w) + 3 * ant)      # lean into the stride
    rotate_bone(ref, 'spine_02', (1, 0, 0), -4.5 * u)                   # weight goes back as the arm goes up
    rotate_bone(ref, 'spine_03', (0, 0, 1), -7 * u + 5 * v + 4 * ant)
    rotate_bone(ref, 'upperarm_l', (0, 1, 0), 90 - 74)                  # card arm: from the relaxed 74 deg to straight down
    rotate_bone(ref, 'upperarm_l', (1, 0, 0), -(18 + 152 * u) + 16 * ant)
    rotate_bone(ref, 'lowerarm_l', (1, 0, 0), -(64 * (1 - min(1.0, u)) + 5) - 10 * ant)
    rotate_bone(ref, 'upperarm_r', (0, 1, 0), 44 * v + 1.5 * sway)      # other arm: out and forward, pointing off, elbow soft
    rotate_bone(ref, 'upperarm_r', (0, 0, 1), -30 * v)
    rotate_bone(ref, 'lowerarm_r', (1, 0, 0), -(34 * v - 16 * v2))
    rotate_bone(ref, 'hand_r', (1, 0, 0), -14 * (v - v2) * 2 - 6 * v2)
    rotate_bone(ref, 'Head', (0, 0, 1), -16 * ease((tt - 0.28) / 0.34))  # the head leads the turn towards Keane
    bpy.context.view_layer.update()
    hm = ref.matrix_world @ ref.pose.bones['hand_l'].matrix
    tip = ref.matrix_world @ ref.pose.bones['middle_01_l'].matrix
    up = (tip.translation - hm.translation).normalized()
    cpos = hm.translation + up * 0.19
    push = ease(tt / 2.1)
    campos = Vector((OX + lerp(-0.12, 0.06, push), OY - lerp(dist_for(0.515, 35), dist_for(0.565, 35), push), lerp(0.50, 0.58, push)))
    n = (campos - cpos)
    n -= up * n.dot(up)
    n.normalize()
    cpos = cpos + n * 0.03
    xax = n.cross(up).normalized()
    card.matrix_world = Matrix(((xax.x, n.x, up.x, cpos.x), (xax.y, n.y, up.y, cpos.y), (xax.z, n.z, up.z, cpos.z), (0, 0, 0, 1))) @ Matrix.Diagonal((0.125, 0.005, 0.17, 1))
    # Keane, back to us, walking away with his head down
    pinned(keane, 'Walk:keane3', m_keane_off, tt)
    rotate_bone(keane, 'neck_01', (1, 0, 0), 16)
    rotate_bone(keane, 'Head', (1, 0, 0), 12)
    set_cam(campos, (OX + 0.05, OY, 1.25), lens=35, ground=(OX + RX, OY, 0), gy=0.74, fstop=2.8, focus=(OX + RX, OY, 1.4))
    set_rim((OX + RX, OY, 1.3), -1)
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

# lowest height of the ball of the foot in each locomotion clip (with the round-3 build): the planted threshold for IK pinning
for cname, T_ in (('Walk', T_WALK), ('Jog', T_JOG)):
    zs = []
    for i in range(32):
        apply_pose(keane, sample_loop(cname + ('_Loop' if cname == 'Walk' else '_Fwd_Loop'), i / 32))
        place(keane, 0, 0, 0)
        bpy.context.view_layer.update()
        zs += [(keane.matrix_world @ keane.pose.bones[b].head).z for b in ('ball_l', 'ball_r')]
    PLANT_Z[cname] = min(zs) + 0.025

# floodlight halos: a halo that the frame edge would cut anywhere in a shot is switched off for that shot
SHOT_T = [(0, HOOK_END), (HOOK_END, S1B), (S1B, S2), (S2, T_CUT), (T_CUT, S3), (S3, END)]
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
assert (captions.HOOK_END, captions.HOOK_FREEZE, captions.T_C, captions.HIT_STOP) == (HOOK_END, HOOK_FREEZE, T_C, HIT_STOP)
assert all(captions.shot_of(f / FPS, TIM) == shot_of(f / FPS) for f in range(NF))
HEAD_TOP = 0.30        # from the head bone's root to the top of the hair, metres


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
            'low': max(p[1] for p in allp), 'tx0': min(p[0] for p in tor), 'tx1': max(p[0] for p in tor), 'x0': min(p[0] for p in allp), 'x1': max(p[0] for p in allp)}


def circles_px():
    """Protected things as screen circles in 1080x1920 pixels: (label, x, y, r)."""
    out = []
    for lab, p, r in protected():
        v = world_to_camera_view(sc, cam, p)
        if v.z <= 0.2:
            continue
        out.append((lab, v.x * captions.W, (1 - v.y) * captions.H, r * cam.data.lens / (36.0 * v.z) * captions.H))
    return out


def hits(rect, circles, margin=8):
    x0, y0, x1, y1 = rect
    bad = []
    for lab, x, y, r in circles:
        if not (0 <= x <= captions.W and 0 <= y <= captions.H):
            continue
        dx = max(x0 - margin - x, 0, x - x1 - margin)
        dy = max(y0 - margin - y, 0, y - y1 - margin)
        if dx * dx + dy * dy < r * r:
            bad.append(lab)
    return sorted(set(bad))


frames = list(range(NF))
ONLY = arg('--only')
if arg('--frames'):
    frames = [int(x) for x in arg('--frames').split(',')]
if arg('--part'):
    i, n = [int(x) for x in arg('--part').split('/')]
    frames = [f for f in frames if f % n == i]

if '--check' in ARGS:
    # Round 3 rules, every frame: the caption chip and the name tags never cover the ball, a boot, a head, a torso or the
    # point of contact (tested as circles against the text rectangles at both video frames of each drawing); chip inside
    # 70-84 % of the height; main figure 45-70 % (set-up 2b: the larger of the two players; the hook is a close-up and
    # exempt); heads not cropped, not behind the label; Keane inside the frame in 2b; planted feet do not slip.
    stats = {i: {'h': [], 'feet': [], 'bad': 0, 'low': []} for i in range(6)}
    prev, slip, problems, layout = {}, {}, [], {}
    for f in range(NF):
        t = f / FPS
        if ONLY and str(shot_of(t)) not in ONLY:
            continue
        mains, others = stage(t)
        shot = shot_of(t)
        note = []
        circ = circles_px()
        stats[shot]['low'].append(max([(y + r) / captions.H for lab, x, y, r in circ if 0 <= x <= captions.W] or [0]))
        for tv in (t, t + 1 / 24):
            for kind, rect in captions.rects(tv, TIM):
                if kind == 'chip' and (rect[1] < 0.70 * captions.H or rect[3] > 0.84 * captions.H):
                    note.append(f'chip {rect[1] / captions.H:.3f}-{rect[3] / captions.H:.3f} outside 70-84 %')
                if rect[0] < 24 or rect[2] > captions.W - 24:
                    note.append(f'{kind} runs off the side')
                bad = hits(rect, circ)
                if bad:
                    note.append(f'{kind} over ' + ', '.join(bad))
        lab_rect = captions.label_rect()
        bad = [b for b in hits(lab_rect, circ, 0) if 'head' in b]
        if bad:
            note.append('label over ' + ', '.join(bad))
        if not card.hide_render:
            cx, cy = scr(card.matrix_world.translation)
            if lab_rect[0] - 40 < cx * captions.W < lab_rect[2] + 40 and lab_rect[1] - 60 < cy * captions.H < lab_rect[3] + 60:
                note.append('card touches the label')
            if cy < 0.03:
                note.append('card cropped')
        hs = []
        for k, fg in enumerate(mains + others):
            m = fig_screen(fg)
            if k < len(mains):
                hs.append(max(m['feet'], m['low']) - min(m['head'], m['top']) if shot == 4 else m['feet'] - m['head'])
                stats[shot]['feet'].append(m['feet'])
                if shot != 0 and not CUR['pan'] and (m['head'] < 0.02 or m['tx0'] < 0.0 or m['tx1'] > 1.0):
                    note.append(f'{fg.name} cropped (head {m["head"]:.3f}, torso x {m["tx0"]:.2f}..{m["tx1"]:.2f})')
                if shot in (2, 4) and fg is keane and (m['x0'] < 0.0 or m['x1'] > 1.0):
                    note.append(f'Keane leaves the frame (x {m["x0"]:.2f}..{m["x1"]:.2f})')
            for b in ('ball_l', 'ball_r'):
                p = fg.matrix_world @ fg.pose.bones[b].head
                key = (shot, fg.name, b)
                thr = PLANT_Z['Walk'] + 0.01
                if key in prev and prev[key].z < thr and p.z < thr and not (fg is keane and shot in (0, 4) and sim(t) > S_SLIDE) and shot != 0:
                    d = (Vector((p.x, p.y)) - Vector((prev[key].x, prev[key].y))).length
                    slip[(NAMES[shot], fg.name)] = max(slip.get((NAMES[shot], fg.name), 0), d)
                prev[key] = p.copy()
        if hs and shot != 0 and not CUR['pan']:
            stats[shot]['h'].append(max(hs))
            if not (0.45 <= max(hs) <= 0.70):
                note.append(f'largest main figure fills {max(hs):.2f}')
        if note:
            stats[shot]['bad'] += 1
            problems.append(f'f{f:03d} t={t:5.2f} [{NAMES[shot]}] ' + '; '.join(sorted(set(note))))
        layout[f] = {fg.name: [round(v, 4) for v in (fig_screen(fg)['x0'], fig_screen(fg)['x1'], fig_screen(fg)['top'], fig_screen(fg)['low'])] for fg in mains + others}
        if "--all" in ARGS:
            print(f'f{f:03d} t={t:5.2f}', layout[f])
    json.dump(layout, open(os.path.join(lib.HERE, 'work/layout3.json'), 'w'))
    for p in problems[:80]:
        print(p)
    for i in range(6):
        h = sorted(stats[i]['h']) or [0]
        print(f'{NAMES[i]:22s} [{SIZES[i]}] main figure {h[0]:.2f}..{h[-1]:.2f} (median {h[len(h) // 2]:.2f}) of frame; lowest protected point {max(stats[i]["low"] or [0]):.3f}; frames flagged {stats[i]["bad"]}')
    print('halos kept per shot:', {NAMES[i]: sum(v) for i, v in HALO_OK.items()})
    print('max planted-foot slip per 1/12 s (m):', {k: round(v, 3) for k, v in slip.items()})
    print('CHECK', 'OK' if not problems else f'{len(problems)} frames flagged')
    sys.exit()

t0 = time.time()
times, cpus = [], []
for f in frames:
    path = os.path.join(OUT, f'f_{f:04d}.png')
    if os.path.exists(path) and '--force' not in ARGS:
        continue
    t1 = time.time()
    c1 = time.process_time()
    stage(f / FPS)
    t_stage = time.time() - t1
    sc.frame_set(f)
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    times.append(time.time() - t1)
    cpus.append(time.process_time() - c1)
    print(f'FRAME {f} {times[-1]:.1f}s (staging {t_stage:.1f}s) cpu {cpus[-1]:.1f}s', flush=True)
if times:
    print(f'DONE {len(times)} frames, mean {sum(times) / len(times):.2f} s/frame, wall {time.time() - t0:.0f}s', flush=True)
    with open(os.path.join(lib.HERE, f'work/render3_stats_{arg("--part", "all").replace("/", "of")}.json'), 'w') as fh:
        json.dump({'frames': len(times), 'mean_s': sum(times) / len(times), 'mean_cpu_s': sum(cpus) / len(cpus), 'wall_s': time.time() - t0, 'per_frame': times}, fh)
