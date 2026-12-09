# ST-03 D2: rebuilt contact-moment scene for the improved 3D toon look.
# Generic faceless footballers (no names / numbers / badges / likeness). Deletes the revision-2 mannequin
# scene and rebuilds; revision 2 stays recoverable in the Higgsfield project history.
import bpy, bmesh, math
from mathutils import Vector, Euler, Quaternion

RENDER = False  # committed build; the D2 still came from query q-d2-pass3 (identical code with RENDER = True)

POSE = dict(
    H_root=(0.0, 0.0, 1.0, 0.05, 0.0),            # x y z, tilt about Y, facing (rad about Z)
    H_torso=0.30, H_head=0.25,
    H_thR=(-0.40, 0.0), H_shR=0.15, H_btR=0.10,      # near (right) leg planted: the one caught
    H_thL=(0.50, 0.0), H_shL=1.00, H_btL=0.3,        # far leg trailing
    H_uaR=(-0.45, 2.1), H_faR=-0.5, H_uaL=(0.5, -1.9), H_faL=-0.6,
    K_root=(1.20, 0.0, 0.66, 0.0, math.pi),
    K_torso=0.85, K_head=0.05,
    K_thL=(-1.45, 0.0), K_shL=0.0, K_btL=0.5,        # near (left) lead leg, extended to the knee
    K_thR=(0.15, 0.0), K_shR=1.35, K_btR=0.4,        # far trailing leg, knee near the turf
    K_uaL=(0.55, 1.5), K_faL=-0.4, K_uaR=(-0.6, -1.2), K_faR=-0.5,
)
CAM = dict(loc=(-0.35, -5.6, 0.58), target=(0.62, 0.0, 0.72), lens=34, roll_deg=4.0)

def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in c) + (1.0,)

# ---------- wipe
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.cameras, bpy.data.lights):
    for d in list(coll):
        if d.users == 0: coll.remove(d)
sc = bpy.context.scene
ink = bpy.data.collections.get('INK') or bpy.data.collections.new('INK')
if ink.name not in sc.collection.children: sc.collection.children.link(ink)

# ---------- toon material
RIM_DIR = Vector((0.15, 1.0, 0.8)).normalized()
def toon(name, hexcol, rim=True):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links; N.clear()
    out = N.new('ShaderNodeOutputMaterial')
    dif = N.new('ShaderNodeBsdfDiffuse')
    s2r = N.new('ShaderNodeShaderToRGB'); L.new(dif.outputs[0], s2r.inputs[0])
    bw = N.new('ShaderNodeRGBToBW'); L.new(s2r.outputs[0], bw.inputs[0])
    ramp = N.new('ShaderNodeValToRGB'); ramp.color_ramp.interpolation = 'CONSTANT'
    e = ramp.color_ramp.elements
    e[0].position = 0.0; e[0].color = (0.56, 0.56, 0.60, 1)
    e[1].position = 0.10; e[1].color = (1, 1, 1, 1)
    L.new(bw.outputs[0], ramp.inputs[0])
    col = N.new('ShaderNodeRGB'); col.outputs[0].default_value = srgb(hexcol)
    mul = N.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'
    mul.inputs['Factor'].default_value = 1.0
    L.new(col.outputs[0], mul.inputs[6]); L.new(ramp.outputs[0], mul.inputs[7])
    last = mul.outputs[2]
    if rim:   # crisp back-light rim: surfaces facing away from camera AND towards the rim light
        geo = N.new('ShaderNodeNewGeometry')
        lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = 0.5
        g1 = N.new('ShaderNodeMath'); g1.operation = 'GREATER_THAN'; g1.inputs[1].default_value = 0.62
        L.new(lw.outputs['Facing'], g1.inputs[0])
        dot = N.new('ShaderNodeVectorMath'); dot.operation = 'DOT_PRODUCT'
        L.new(geo.outputs['Normal'], dot.inputs[0]); dot.inputs[1].default_value = RIM_DIR
        g2 = N.new('ShaderNodeMath'); g2.operation = 'GREATER_THAN'; g2.inputs[1].default_value = 0.25
        L.new(dot.outputs['Value'], g2.inputs[0])
        mm = N.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'
        L.new(g1.outputs[0], mm.inputs[0]); L.new(g2.outputs[0], mm.inputs[1])
        k = N.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = 0.6
        L.new(mm.outputs[0], k.inputs[0])
        rimc = N.new('ShaderNodeMix'); rimc.data_type = 'RGBA'; rimc.blend_type = 'SCREEN'
        L.new(k.outputs[0], rimc.inputs['Factor']); L.new(last, rimc.inputs[6])
        rimc.inputs[7].default_value = srgb('#FFF4D6')
        last = rimc.outputs[2]
    em = N.new('ShaderNodeEmission'); L.new(last, em.inputs[0])
    L.new(em.outputs[0], out.inputs[0])
    return m

def flat(name, hexcol, strength=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; N.clear()
    out = N.new('ShaderNodeOutputMaterial'); em = N.new('ShaderNodeEmission')
    em.inputs[0].default_value = srgb(hexcol); em.inputs[1].default_value = strength
    nt.links.new(em.outputs[0], out.inputs[0]); return m

M = dict(
    red=toon('M_red', '#DA291C'), sky=toon('M_sky', '#6CABDD'), skin=toon('M_skin', '#E9DCC4'),
    shorts=toon('M_shorts', '#F6F2E8'), sock_k=toon('M_sock_red', '#2a2624'), sock_h=toon('M_sock_sky', '#6CABDD'),
    boot=toon('M_boot', '#1f1c1a'), sole=toon('M_sole', '#CFC6B4', rim=False), ball=toon('M_ball', '#F6F2E8'),
    turf=toon('M_turf', '#2f5f27', rim=False), soil=toon('M_soil', '#6b5636', rim=False), dust=toon('M_dust', '#D8CBAE', rim=False),
    skid=flat('M_skid', '#7a6a45'), line=toon('M_line', '#EFE8D8', rim=False),
)

# ---------- geometry helpers (meshes are built in local space; limbs hang along -Z)
def mk(name, verts, faces, parent, loc, mats, matfn, ink_on=True):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    for mt in mats: me.materials.append(mt)
    for p in me.polygons:
        p.use_smooth = True
        p.material_index = matfn(p.center)
    o = bpy.data.objects.new(name, me)
    (ink if ink_on else sc.collection).objects.link(o)
    o.parent = parent; o.location = loc
    return o

def lathe(profile, n=18):
    verts, faces = [], []
    for z, r in profile:
        for i in range(n):
            a = 2 * math.pi * i / n; verts.append((r * math.cos(a), r * math.sin(a), z))
    R = len(profile)
    for j in range(R - 1):
        for i in range(n):
            a, b = j * n + i, j * n + (i + 1) % n
            faces.append((a, b, b + n, a + n))
    faces.append(tuple(range(n - 1, -1, -1))); faces.append(tuple((R - 1) * n + i for i in range(n)))
    return verts, faces

def tcap_prof(L, r0, r1, body=8, cap=4):
    pr = []
    for k in range(cap, 0, -1):
        a = math.pi / 2 * k / cap; pr.append((r0 * math.sin(a), max(r0 * math.cos(a), 0.004)))
    for k in range(body + 1):
        t = k / body; pr.append((-L * t, r0 + (r1 - r0) * t))
    for k in range(1, cap + 1):
        a = math.pi / 2 * k / cap; pr.append((-L - r1 * math.sin(a), max(r1 * math.cos(a), 0.004)))
    return pr

def ell_prof(rz, rings=12):
    return [(rz * math.cos(math.pi * k / rings), max(math.sin(math.pi * k / rings), 0.02)) for k in range(rings + 1)]

def ellipsoid(name, parent, loc, rad, mats, matfn=lambda c: 0, center=(0, 0, 0), ink_on=True, rot=None):
    v, f = lathe(ell_prof(1.0), 20)
    v = [(x * rad[0] + center[0], y * rad[1] + center[1], z * rad[2] + center[2]) for x, y, z in v]
    o = mk(name, v, f, parent, loc, mats, matfn, ink_on)
    if rot: o.rotation_euler = rot
    return o

def limb(name, parent, loc, L, r0, r1, mats, matfn):
    v, f = lathe(tcap_prof(L, r0, r1), 18)
    return mk(name, v, f, parent, loc, mats, matfn)

def empty(name, parent=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, None); sc.collection.objects.link(o); o.parent = parent; o.location = loc; return o

# ---------- footballer
def player(P, shirt, sock):
    r = POSE[P + '_root']
    root = empty(P + '_root', None, r[:3]); root.rotation_euler = Euler((0, r[3], r[4]), 'XYZ')
    pel = ellipsoid(P + '_pelvis', root, (0, 0, -0.02), (0.13, 0.18, 0.12), [M['shorts']])
    tor = empty(P + '_torso', root, (0, 0, 0.06)); tor.rotation_euler = (0, POSE[P + '_torso'], 0)
    ellipsoid(P + '_chest', tor, (0, 0, 0), (0.12, 0.175, 0.25), [shirt], center=(0, 0, 0.25))
    ellipsoid(P + '_shoulders', tor, (0, 0, 0), (0.11, 0.25, 0.08), [shirt], center=(0, 0, 0.43))
    limb(P + '_neck', tor, (0, 0, 0.58), 0.08, 0.05, 0.055, [M['skin']], lambda c: 0)
    hd = empty(P + '_head', tor, (0, 0, 0.56)); hd.rotation_euler = (0, POSE[P + '_head'], 0)
    ellipsoid(P + '_skull', hd, (0, 0, 0), (0.10, 0.088, 0.115), [M['skin']], center=(0.01, 0, 0.12))
    for s, sy in (('L', 1), ('R', -1)):
        ua_r = POSE[f'{P}_ua{s}']
        ua = limb(f'{P}_ua{s}', tor, (0, 0.235 * sy, 0.45), 0.28, 0.058, 0.045, [shirt, M['skin']],
                  lambda c: 0 if c.z > -0.12 else 1)
        ua.rotation_euler = (ua_r[0], ua_r[1], 0)
        fa = limb(f'{P}_fa{s}', ua, (0, 0, -0.28), 0.24, 0.044, 0.034, [M['skin']], lambda c: 0)
        fa.rotation_euler = (0, POSE[f'{P}_fa{s}'], 0)
        ellipsoid(f'{P}_hand{s}', fa, (0, 0, -0.26), (0.045, 0.032, 0.065), [M['skin']])
        th_r = POSE[f'{P}_th{s}']
        th = limb(f'{P}_th{s}', root, (0, 0.10 * sy, -0.05), 0.46, 0.095, 0.062, [M['shorts'], M['skin']],
                  lambda c: 0 if c.z > -0.17 else 1)
        th.rotation_euler = (th_r[1], th_r[0], 0)
        sh = limb(f'{P}_sh{s}', th, (0, 0, -0.46), 0.42, 0.062, 0.040, [M['skin'], sock],
                  lambda c: 1 if c.z < -0.06 else 0)
        sh.rotation_euler = (0, POSE[f'{P}_sh{s}'], 0)
        bt = empty(f'{P}_bt{s}', sh, (0, 0, -0.44)); bt.rotation_euler = (0, POSE[f'{P}_bt{s}'], 0)
        ellipsoid(f'{P}_boot{s}', bt, (0, 0, 0), (0.125, 0.048, 0.05), [M['boot']], center=(0.06, 0, -0.03))
        ellipsoid(f'{P}_sole{s}', bt, (0, 0, 0), (0.12, 0.044, 0.012), [M['sole']], center=(0.06, 0, -0.078))
    return root

player('H', M['sky'], M['sock_h'])
player('K', M['red'], M['sock_k'])
ellipsoid('PROP_ball', None, (0.62, -0.55, 0.11), (0.11, 0.11, 0.11), [M['ball']])

# ---------- slide energy: skid mark, turf spray, dust puff (at the slide's ground contact, NOT at the knee)
v = [(1.40, -0.02, 0.004), (3.8, -0.14, 0.004), (3.8, 0.34, 0.004), (1.40, 0.26, 0.004)]
mk('FX_skid', v, [(0, 1, 2, 3)], None, (0, 0, 0), [M['skid']], lambda c: 0, ink_on=False)
import random; rnd = random.Random(7)
for i in range(26):
    x = 1.6 + rnd.uniform(0.0, 0.7); y = rnd.uniform(-0.25, 0.2); z = 0.06 + (x - 1.55) * rnd.uniform(0.3, 1.1)
    s = rnd.uniform(0.016, 0.032)
    ellipsoid(f'FX_turf{i:02d}', None, (x, y, z), (s * 1.5, s, s * 0.8), [M['turf'] if i % 3 else M['soil']],
              rot=(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(0, 3)))
# dust burst is drawn in 2D (cut-paper puffs) in compose.py

# ---------- stylised stadium (no signage, no real-stadium detail)
pitch_m = bpy.data.materials.new('M_pitch'); pitch_m.use_nodes = True
nt = pitch_m.node_tree; N = nt.nodes; Lk = nt.links
src = toon('M_tmp', '#ffffff', rim=False)
for n in list(N): N.remove(n)
# rebuild as toon with a striped base
out = N.new('ShaderNodeOutputMaterial'); dif = N.new('ShaderNodeBsdfDiffuse'); s2r = N.new('ShaderNodeShaderToRGB')
Lk.new(dif.outputs[0], s2r.inputs[0]); bw = N.new('ShaderNodeRGBToBW'); Lk.new(s2r.outputs[0], bw.inputs[0])
ramp = N.new('ShaderNodeValToRGB'); ramp.color_ramp.interpolation = 'CONSTANT'
ramp.color_ramp.elements[0].color = (0.62, 0.62, 0.66, 1); ramp.color_ramp.elements[1].position = 0.10
Lk.new(bw.outputs[0], ramp.inputs[0])
tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); Lk.new(tc.outputs['Object'], sep.inputs[0])
dv = N.new('ShaderNodeMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = 2.5; Lk.new(sep.outputs[1], dv.inputs[0])
fr = N.new('ShaderNodeMath'); fr.operation = 'FRACT'; Lk.new(dv.outputs[0], fr.inputs[0])
lt = N.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = 0.5; Lk.new(fr.outputs[0], lt.inputs[0])
mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; Lk.new(lt.outputs[0], mx.inputs['Factor'])
mx.inputs[6].default_value = srgb('#4E8A3E'); mx.inputs[7].default_value = srgb('#5C9A48')
mul = N.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.inputs['Factor'].default_value = 1
Lk.new(mx.outputs[2], mul.inputs[6]); Lk.new(ramp.outputs[0], mul.inputs[7])
em = N.new('ShaderNodeEmission'); Lk.new(mul.outputs[2], em.inputs[0]); Lk.new(em.outputs[0], out.inputs[0])
bpy.data.materials.remove(src)
v = [(-40, -30, 0), (40, -30, 0), (40, 21, 0), (-40, 21, 0)]
mk('ENV_pitch', v, [(0, 1, 2, 3)], None, (0, 0, 0), [pitch_m], lambda c: 0, ink_on=False)
v = [(-40, 3.0, 0.003), (40, 3.0, 0.003), (40, 3.12, 0.003), (-40, 3.12, 0.003)]
mk('ENV_touchline', v, [(0, 1, 2, 3)], None, (0, 0, 0), [M['line']], lambda c: 0, ink_on=False)
v = [(-40, 9.0, 0.003), (40, 9.0, 0.003), (40, 9.15, 0.003), (-40, 9.15, 0.003)]
mk('ENV_line2', v, [(0, 1, 2, 3)], None, (0, 0, 0), [M['line']], lambda c: 0, ink_on=False)

stand = bpy.data.materials.new('M_stand'); stand.use_nodes = True
nt = stand.node_tree; N = nt.nodes; Lk = nt.links; N.clear()
out = N.new('ShaderNodeOutputMaterial'); em = N.new('ShaderNodeEmission'); Lk.new(em.outputs[0], out.inputs[0])
tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); Lk.new(tc.outputs['Object'], sep.inputs[0])
cmb = N.new('ShaderNodeCombineXYZ')
sx = N.new('ShaderNodeMath'); sx.operation = 'MULTIPLY'; sx.inputs[1].default_value = 3.2; Lk.new(sep.outputs[0], sx.inputs[0])
sz = N.new('ShaderNodeMath'); sz.operation = 'MULTIPLY'; sz.inputs[1].default_value = 2.6; Lk.new(sep.outputs[2], sz.inputs[0])
Lk.new(sx.outputs[0], cmb.inputs[0]); Lk.new(sz.outputs[0], cmb.inputs[1])
fl = N.new('ShaderNodeVectorMath'); fl.operation = 'FLOOR'; Lk.new(cmb.outputs[0], fl.inputs[0])
fv = N.new('ShaderNodeVectorMath'); fv.operation = 'FRACTION'; Lk.new(cmb.outputs[0], fv.inputs[0])
sub = N.new('ShaderNodeVectorMath'); sub.operation = 'SUBTRACT'; sub.inputs[1].default_value = (0.5, 0.5, 0)
Lk.new(fv.outputs[0], sub.inputs[0])
ln = N.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; Lk.new(sub.outputs[0], ln.inputs[0])
dot = N.new('ShaderNodeMath'); dot.operation = 'LESS_THAN'; dot.inputs[1].default_value = 0.30; Lk.new(ln.outputs['Value'], dot.inputs[0])
wn = N.new('ShaderNodeTexWhiteNoise'); wn.noise_dimensions = '3D'; Lk.new(fl.outputs[0], wn.inputs['Vector'])
cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'CONSTANT'
els = cr.color_ramp.elements
els[0].color = srgb('#4a4655'); els[1].position = 0.35; els[1].color = srgb('#5b3a3d')
e3 = els.new(0.55); e3.color = srgb('#3d5266'); e4 = els.new(0.78); e4.color = srgb('#6b6558')
Lk.new(wn.outputs['Value'], cr.inputs[0])
mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; Lk.new(dot.outputs[0], mx.inputs['Factor'])
mx.inputs[6].default_value = srgb('#191b2a'); Lk.new(cr.outputs[0], mx.inputs[7])
Lk.new(mx.outputs[2], em.inputs[0])
v = [(-40, 21, 0), (40, 21, 0), (40, 21, 1.1), (-40, 21, 1.1)]
mk('ENV_wall', v, [(0, 1, 2, 3)], None, (0, 0, 0), [flat('M_wall', '#23263a')], lambda c: 0, ink_on=False)
v = [(-40, 21.5, 1.1), (40, 21.5, 1.1), (40, 34, 13.5), (-40, 34, 13.5)]
mk('ENV_stand', v, [(0, 1, 2, 3)], None, (0, 0, 0), [stand], lambda c: 0, ink_on=False)
v = [(-40, 34, 13.5), (40, 34, 13.5), (40, 34.5, 15.2), (-40, 34.5, 15.2)]
mk('ENV_roof', v, [(0, 1, 2, 3)], None, (0, 0, 0), [flat('M_roof', '#101220')], lambda c: 0, ink_on=False)
glow = flat('M_flood', '#FFF1C8', 6.0)
for nm, x in (('ENV_floodL', -2.2), ('ENV_floodR', 4.6)):
    ellipsoid(nm, None, (x, 33.0, 17.0), (0.9, 0.3, 0.55), [glow], ink_on=False)
    v = [(x - 0.08, 33.2, 0), (x + 0.08, 33.2, 0), (x + 0.08, 33.2, 16.6), (x - 0.08, 33.2, 16.6)]
    mk(nm + '_mast', v, [(0, 1, 2, 3)], None, (0, 0, 0), [flat('M_mast' + nm, '#0e1020')], lambda c: 0, ink_on=False)

w = sc.world or bpy.data.worlds.new('World'); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes.get('Background'); bg.inputs[0].default_value = srgb('#121426'); bg.inputs[1].default_value = 0.25

# ---------- lights
def aim(obj, target):
    d = Vector(target) - obj.location; obj.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
sd = bpy.data.lights.new('LGT_key', 'SUN'); sd.energy = 3.0; sd.angle = 0.05
sun = bpy.data.objects.new('LGT_key', sd); sc.collection.objects.link(sun); sun.location = (-3, -6, 8); aim(sun, (0.6, 0, 0))
rd = bpy.data.lights.new('LGT_rim', 'SPOT'); rd.energy = 3000; rd.spot_size = 1.2; rd.use_shadow = False
rim = bpy.data.objects.new('LGT_rim', rd); sc.collection.objects.link(rim); rim.location = (0.8, 4.5, 3.6); aim(rim, (0.6, 0, 0.8))

# ---------- camera: near side = -Y (red lead leg + blue right knee face the lens), low, 4 deg dutch
cd = bpy.data.cameras.new('CAM_main'); cd.lens = CAM['lens']; cd.sensor_fit = 'AUTO'
cam = bpy.data.objects.new('CAM_main', cd); sc.collection.objects.link(cam)
cam.location = CAM['loc']; cam.rotation_mode = 'QUATERNION'
q = (Vector(CAM['target']) - Vector(CAM['loc'])).to_track_quat('-Z', 'Y')
cam.rotation_quaternion = q @ Quaternion((0, 0, 1), math.radians(CAM['roll_deg']))
sc.camera = cam

# ---------- render settings (production spec: EEVEE 540x960, 8 samples)
r = sc.render; r.engine = 'BLENDER_EEVEE'; r.resolution_x = 540; r.resolution_y = 960; r.resolution_percentage = 100
sc.eevee.taa_render_samples = 8
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
r.use_freestyle = True; r.line_thickness_mode = 'ABSOLUTE'
vl = sc.view_layers[0]; fs = vl.freestyle_settings
for l in list(fs.linesets): fs.linesets.remove(l)
ls = fs.linesets.new('INK'); ls.select_by_collection = True; ls.collection = ink
ls.select_by_visibility = True; ls.visibility = 'VISIBLE'
ls.select_silhouette = True; ls.select_border = True; ls.select_crease = False; ls.select_external_contour = True
if ls.linestyle is None: ls.linestyle = bpy.data.linestyles.new('LS_ink')
ls.linestyle.color = (0.06, 0.05, 0.05); ls.linestyle.thickness = 2.6

bpy.context.view_layer.update()
def wpos(name, off=(0, 0, 0)):
    o = bpy.data.objects[name]; return [round(v, 3) for v in (o.matrix_world @ Vector(off))]
result = dict(H_kneeR=wpos('H_shR'), H_footR=wpos('H_btR'), K_kneeL=wpos('K_shL'), K_soleL=wpos('K_btL', (0.06, 0, -0.08)),
              K_kneeR=wpos('K_shR'), K_footR=wpos('K_btR'), H_head=wpos('H_head'), K_head=wpos('K_head'),
              n_objects=len(bpy.data.objects))
if RENDER:
    t = artifacts.file(name='D2.png', media_type='image/png')
    r.image_settings.media_type = 'IMAGE'; r.image_settings.file_format = 'PNG'; r.filepath = t.path
    bpy.ops.render.render(write_still=True); t.publish()
    # camera-space projection of the key points for the 2D overlay anchors
    from bpy_extras.object_utils import world_to_camera_view
    def px(p):
        c = world_to_camera_view(sc, cam, Vector(p)); return [round(c.x * 540), round((1 - c.y) * 960)]
    result['px'] = {k: px(v) for k, v in result.items() if isinstance(v, list)}
