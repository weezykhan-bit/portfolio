# ST-03 contact-frame scene for hosted Blender 5.2 (Higgsfield 3D Jutsu run_python). Ops build-scene-01 then fix-shorts-02.
# Generic faceless mannequins only: no names, numbers or likeness. Red = K_*, sky blue = H_*.
import bpy, bmesh, math
from mathutils import Vector
sc = bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)


def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92) if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


def mat(name, col, rough=0.6):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes.get('Principled BSDF'); b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    return m


M = dict(red=mat('M_red', srgb('#C8102E')), sky=mat('M_sky', srgb('#6CABDD')), grey=mat('M_mannequin', srgb('#B9B6B0'), 0.5),
         white=mat('M_shorts', srgb('#EDEBE6')), boot=mat('M_boot', srgb('#151515'), 0.4), ball=mat('M_ball', srgb('#F4F4F0'), 0.35),
         grass=mat('M_grass', srgb('#2F6B2C'), 0.9), line=mat('M_line', srgb('#F2F2EE'), 0.8), back=mat('M_back', srgb('#14161c'), 0.9))


def ellipsoid(name, parent, loc, centre, radii, m, seg=16, ring=10):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=ring, radius=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * radii[0] + centre[0], v.co.y * radii[1] + centre[1], v.co.z * radii[2] + centre[2]))
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(m)
    if parent: o.parent = parent
    o.location = loc; o.rotation_mode = 'XYZ'; return o


def box(name, parent, loc, mn, mx, m):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector(((v.co.x + .5) * (mx[0] - mn[0]) + mn[0], (v.co.y + .5) * (mx[1] - mn[1]) + mn[1], (v.co.z + .5) * (mx[2] - mn[2]) + mn[2]))
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(m); o.parent = parent; o.location = loc; return o


def add_part(o, centre, radii, m):
    bm = bmesh.new(); bm.from_mesh(o.data)
    if m.name not in [x.name for x in o.data.materials]: o.data.materials.append(m)
    mi = [x.name for x in o.data.materials].index(m.name)
    r = bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=1.0)
    for v in r['verts']: v.co = Vector((v.co.x * radii[0] + centre[0], v.co.y * radii[1] + centre[1], v.co.z * radii[2] + centre[2]))
    for f in {f for v in r['verts'] for f in v.link_faces}: f.material_index = mi; f.smooth = True
    bm.to_mesh(o.data); bm.free()


def figure(P, shirt, loc, face):
    root = bpy.data.objects.new(P + '_root', None); sc.collection.objects.link(root)
    root.location = loc; root.rotation_mode = 'XYZ'; root.rotation_euler = (0, 0, face)
    ellipsoid(P + '_pelvis', root, (0, 0, 0), (0, 0, -0.02), (0.12, 0.17, 0.11), M['white'])
    tor = ellipsoid(P + '_torso', root, (0, 0, 0.05), (0, 0, 0.30), (0.125, 0.205, 0.30), shirt)
    add_part(tor, (0, 0, 0.46), (0.11, 0.235, 0.09), shirt)
    hd = ellipsoid(P + '_head', tor, (0, 0, 0.58), (0, 0, 0.06), (0.05, 0.05, 0.07), M['grey'])
    add_part(hd, (0.0, 0, 0.21), (0.105, 0.095, 0.125), M['grey'])          # blank, faceless head
    for s, y in (('L', 1), ('R', -1)):
        ua = ellipsoid(f'{P}_ua{s}', tor, (0, 0.235 * y, 0.50), (0, 0, -0.15), (0.058, 0.058, 0.17), shirt)
        fa = ellipsoid(f'{P}_fa{s}', ua, (0, 0, -0.30), (0, 0, -0.14), (0.046, 0.046, 0.15), M['grey'])
        add_part(fa, (0, 0, -0.31), (0.045, 0.035, 0.06), M['grey'])
        th = ellipsoid(f'{P}_th{s}', root, (0, 0.10 * y, -0.05), (0, 0, -0.23), (0.085, 0.085, 0.25), M['grey'])
        add_part(th, (0, 0, -0.07), (0.1, 0.1, 0.11), M['white'])
        sh = ellipsoid(f'{P}_sh{s}', th, (0, 0, -0.46), (0, 0, -0.22), (0.062, 0.062, 0.25), shirt)
        box(f'{P}_bt{s}', sh, (0, 0, -0.44), (-0.05, -0.05, -0.075), (0.2, 0.05, 0.0), M['boot'])
    return root


figure('K', M['red'], (-0.1, 0.2, 0.80), 0.0)
figure('H', M['sky'], (1.05, 0.0, 1.0), math.pi)


def R(n, y=0.0, x=0.0, z=None):
    o = bpy.data.objects[n]; e = o.rotation_euler; o.rotation_euler = (x, y, e.z if z is None else z)


# contact pose. red: lunge, raised right leg extended, leaning back. blue: planted, contact at the near (right) knee, tipping back
R('K_torso', -0.35); R('K_head', 0.2); R('K_thR', -1.30); R('K_shR', 0.05); R('K_btR', 0.25); R('K_thL', 0.10); R('K_shL', 1.10); R('K_btL', -0.3)
R('K_uaR', -1.2, x=0.25); R('K_faR', -0.3); R('K_uaL', 0.8, x=-0.3); R('K_faL', -0.5)
R('H_root', -0.20, z=math.pi); R('H_torso', -0.15); R('H_head', -0.1); R('H_thR', -0.25); R('H_shR', 0.15); R('H_thL', 0.30); R('H_shL', 0.35)
R('H_uaR', -1.9, x=0.3); R('H_faR', -0.4); R('H_uaL', 1.3, x=-0.3); R('H_faL', -0.5)
ellipsoid('PROP_ball', None, (1.75, -0.45, 0.11), (0, 0, 0), (0.11, 0.11, 0.11), M['ball'], 20, 12)
bpy.ops.mesh.primitive_plane_add(size=60); g = bpy.context.object; g.name = 'ENV_pitch'; g.data.materials.append(M['grass'])
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -3.0, 0.003)); l = bpy.context.object; l.name = 'ENV_touchline'; l.scale = (60, 0.12, 1); l.data.materials.append(M['line'])
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -16, 6)); b = bpy.context.object; b.name = 'ENV_backdrop'; b.scale = (80, 12, 1); b.rotation_euler = (math.radians(90), 0, 0); b.data.materials.append(M['back'])
tgt = bpy.data.objects.new('CAM_target', None); sc.collection.objects.link(tgt); tgt.location = (0.45, 0.1, 0.78)
a = math.radians(25); Rr = 5.5
cd = bpy.data.cameras.new('CAM_main'); cd.lens = 50
cam = bpy.data.objects.new('CAM_main', cd); sc.collection.objects.link(cam)
cam.location = (0.45 - Rr * math.sin(a), 0.1 + Rr * math.cos(a), 1.05)
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'; sc.camera = cam


def light(name, kind, loc, energy, col=(1, 1, 1), rot=None):
    d = bpy.data.lights.new(name, kind); d.energy = energy; d.color = col
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.location = loc
    if rot: o.rotation_euler = rot
    return o


light('LGT_key', 'SUN', (-3, 6, 8), 3.5, (1, 0.97, 0.92), (math.radians(50), 0, math.radians(200)))
rim = light('LGT_rim', 'SPOT', (1.5, -4.5, 3.2), 900, (0.85, 0.9, 1.0)); rc = rim.constraints.new('TRACK_TO'); rc.target = tgt; rc.track_axis = 'TRACK_NEGATIVE_Z'; rc.up_axis = 'UP_Y'
rim.data.spot_size = math.radians(60)
light('LGT_fill', 'POINT', (-2.5, 4.0, 2.0), 150, (0.9, 0.95, 1.0))
w = sc.world or bpy.data.worlds.new('World'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.012, 0.014, 0.02, 1)
sc.render.engine = 'BLENDER_EEVEE'; sc.render.resolution_x = 540; sc.render.resolution_y = 960; sc.eevee.taa_render_samples = 8
sc.view_settings.view_transform = 'AgX'; sc.frame_start = 1; sc.frame_end = 56

# ---- fix-shorts-02: slimmer shorts and boots, blue boots flat
for P in ('K', 'H'):
    bpy.data.objects[P + '_pelvis'].scale = (0.85, 0.82, 0.85)
    for s in 'LR':
        o = bpy.data.objects[f'{P}_th{s}']; me = o.data; wi = [m.name for m in me.materials].index('M_shorts')
        bm = bmesh.new(); bm.from_mesh(me)
        for v in {v for f in bm.faces if f.material_index == wi for v in f.verts}: v.co = Vector((v.co.x * 0.88, v.co.y * 0.88, (v.co.z + 0.07) * 0.8 - 0.07))
        bm.to_mesh(me); bm.free()
        bpy.data.objects[f'{P}_bt{s}'].scale = (0.85, 0.8, 0.9)
bpy.data.objects['H_btL'].rotation_euler.y = -0.35; bpy.data.objects['H_btR'].rotation_euler.y = 0.1
