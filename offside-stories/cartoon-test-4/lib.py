# Shared helpers for cartoon-test-4: load the CC0 Quaternius mannequin, dress it in a football kit,
# sample/blend the library's animation clips, toon materials, outline, stadium set.
# Run inside the test venv (pip install bpy). No GPU needed: Cycles on CPU.
import bpy, bmesh, math, os
from mathutils import Vector, Quaternion, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
FBX1 = os.path.join(HERE, 'assets/quaternius/UAL1_Standard.fbx')
FBX2 = os.path.join(HERE, 'assets/quaternius/UAL2_Standard.fbx')


def hexc(h, a=1.0):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c) + (a,)


INK, PAPER, SOOT, ASH, UMBER, SKIN = '#1B1714', '#E8DBBF', '#4A4743', '#8F8A80', '#5B3A24', '#D49A6A'
RED, SKY, YELLOW = '#C8232B', '#6CABDD', '#F4C543'

# ---------------------------------------------------------------- materials


def lighter(col, k=0.5):
    """Hex colour blended k of the way to white."""
    h = col.lstrip('#')
    return '#' + ''.join(f'{round(int(h[i:i + 2], 16) * (1 - k) + 255 * k):02X}' for i in (0, 2, 4))


def toon(name, col, emit=0.10, tex=None, ink_col='#FFFFFF', size=0.62, smooth=0.12, badge=None, badge_col=None):
    """Cel-ish material: Cycles Toon BSDF + a little self-colour so night shadows stay readable.
    tex: optional RGBA image (name/number print) mixed over the base colour by its alpha."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    t = nt.nodes.new('ShaderNodeBsdfToon')
    t.inputs['Size'].default_value = size
    t.inputs['Smooth'].default_value = smooth
    e = nt.nodes.new('ShaderNodeEmission')
    e.inputs['Strength'].default_value = emit
    add = nt.nodes.new('ShaderNodeAddShader')
    base = hexc(col)
    if tex is not None:
        im = nt.nodes.new('ShaderNodeTexImage')
        im.image = tex
        im.extension = 'CLIP'
        mix = nt.nodes.new('ShaderNodeMix')
        mix.data_type = 'RGBA'
        mix.inputs['A'].default_value = base
        mix.inputs['B'].default_value = hexc(ink_col)
        nt.links.new(im.outputs['Alpha'], mix.inputs['Factor'])
        nt.links.new(mix.outputs['Result'], t.inputs['Color'])
        nt.links.new(mix.outputs['Result'], e.inputs['Color'])
    else:
        t.inputs['Color'].default_value = base
        e.inputs['Color'].default_value = base
    if badge is not None:
        # CREST SLOT. `badge` is an RGBA image mapped on the shirt's "badge" UV layer (left chest, 80 x 96 mm).
        # badge_col given: the image is only a mask (the plain placeholder shield) filled with that colour.
        # badge_col None: the image's own colours are used, so a real crest PNG can be dropped in later.
        uvn = nt.nodes.new('ShaderNodeUVMap')
        uvn.uv_map = 'badge'
        bi = nt.nodes.new('ShaderNodeTexImage')
        bi.image = badge
        bi.extension = 'CLIP'
        nt.links.new(uvn.outputs['UV'], bi.inputs['Vector'])
        bm_ = nt.nodes.new('ShaderNodeMix')
        bm_.data_type = 'RGBA'
        if tex is not None:
            nt.links.new(mix.outputs['Result'], bm_.inputs['A'])
        else:
            bm_.inputs['A'].default_value = base
        if badge_col is not None:
            bm_.inputs['B'].default_value = hexc(badge_col)
        else:
            nt.links.new(bi.outputs['Color'], bm_.inputs['B'])
        nt.links.new(bi.outputs['Alpha'], bm_.inputs['Factor'])
        nt.links.new(bm_.outputs['Result'], t.inputs['Color'])
        nt.links.new(bm_.outputs['Result'], e.inputs['Color'])
    nt.links.new(t.outputs[0], add.inputs[0])
    nt.links.new(e.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], out.inputs['Surface'])
    m.diffuse_color = base
    return m


_ol = {}


def outline_mat():
    """Ink for the inverted-hull outline: only back faces seen by the camera are drawn; invisible to light."""
    if 'm' in _ol:
        return _ol['m']
    m = bpy.data.materials.new('InkOutline')
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    e = nt.nodes.new('ShaderNodeEmission')
    e.inputs['Color'].default_value = hexc(INK)
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    lp = nt.nodes.new('ShaderNodeLightPath')
    mul = nt.nodes.new('ShaderNodeMath')
    mul.operation = 'MULTIPLY'          # draw = camera ray AND front-facing (hull normals are flipped)
    inv = nt.nodes.new('ShaderNodeMath')
    inv.operation = 'SUBTRACT'
    inv.inputs[0].default_value = 1.0
    nt.links.new(geo.outputs['Backfacing'], inv.inputs[1])
    nt.links.new(inv.outputs[0], mul.inputs[0])
    nt.links.new(lp.outputs['Is Camera Ray'], mul.inputs[1])
    mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(mul.outputs[0], mix.inputs['Fac'])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(e.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs['Surface'])
    _ol['m'] = m
    return m


def emission(name, col, strength=1.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    e = nt.nodes.new('ShaderNodeEmission')
    e.inputs['Color'].default_value = hexc(col)
    e.inputs['Strength'].default_value = strength
    nt.links.new(e.outputs[0], out.inputs['Surface'])
    return m


# ---------------------------------------------------------------- mannequin + clips
_base = {}


def load_base():
    """Import both library files once. Returns (armature, mesh). All clips end up in bpy.data.actions."""
    if _base:
        return _base['arm'], _base['mesh']
    bpy.ops.import_scene.fbx(filepath=FBX1)
    arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
    mesh = [o for o in bpy.data.objects if o.type == 'MESH'][0]
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=FBX2)
    for o in set(bpy.data.objects) - before:   # second copy of the same mannequin: keep only its actions
        bpy.data.objects.remove(o, do_unlink=True)
    arm.animation_data_clear()
    arm.location = (0, 0, 0)
    arm.name = 'BaseArm'
    mesh.name = 'BaseBody'
    _base.update(arm=arm, mesh=mesh)
    return arm, mesh


_clips = {}


def clip(name):
    """Clip -> {'n': last frame, 'bones': {bone: {'loc':[3 fcurves], 'rot':[4 fcurves]}}}."""
    if name in _clips:
        return _clips[name]
    load_base()
    act = next(a for a in bpy.data.actions if a.name.endswith('|' + name))
    fcs = []
    for layer in act.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                fcs += list(bag.fcurves)
    bones = {}
    for fc in fcs:
        dp = fc.data_path
        if not dp.startswith('pose.bones["'):
            continue
        b = dp.split('"')[1]
        prop = dp.rsplit('.', 1)[1]
        key = {'location': 'loc', 'rotation_quaternion': 'rot', 'scale': 'scl'}.get(prop)
        if key is None:
            continue
        bones.setdefault(b, {}).setdefault(key, {})[fc.array_index] = fc
    c = {'n': act.frame_range[1], 'bones': bones}
    _clips[name] = c
    return c


def sample(name, frame):
    """Pose of a clip at a (float) frame: {bone: (loc Vector, quat Quaternion)}."""
    c = clip(name)
    frame = max(1.0, min(c['n'], frame))
    pose = {}
    for b, ch in c['bones'].items():
        loc = Vector([ch['loc'][i].evaluate(frame) if 'loc' in ch and i in ch['loc'] else 0.0 for i in range(3)])
        if 'rot' in ch:
            q = Quaternion([ch['rot'][i].evaluate(frame) if i in ch['rot'] else (1.0 if i == 0 else 0.0) for i in range(4)])
            q.normalize()
        else:
            q = Quaternion()
        pose[b] = (loc, q)
    return pose


def sample_loop(name, phase):
    c = clip(name)
    return sample(name, 1 + (phase % 1.0) * (c['n'] - 1))


def blend(pa, pb, w):
    """Blend two poses (w=0 -> pa, 1 -> pb)."""
    if w <= 0:
        return pa
    if w >= 1:
        return pb
    out = {}
    for b in pa:
        la, qa = pa[b]
        lb, qb = pb.get(b, pa[b])
        out[b] = (la.lerp(lb, w), qa.slerp(qb, w))
    return out


def apply_pose(arm, pose, extra=None):
    """Write a pose to an armature. extra: {bone: Quaternion} post-multiplied in bone-local space."""
    for pb in arm.pose.bones:
        if pb.name in pose:
            loc, q = pose[pb.name]
            pb.rotation_mode = 'QUATERNION'
            pb.location = loc
            pb.rotation_quaternion = q
    if extra:
        for b, q in extra.items():
            pb = arm.pose.bones[b]
            pb.rotation_quaternion = pb.rotation_quaternion @ q


def place(arm, x, y, yaw_deg, z=0.0):
    """yaw 0 = facing +Y, positive yaw turns toward -X (counter-clockwise from above)."""
    arm.location = (x, y, z + LEG_LIFT)
    arm.rotation_euler = (0, 0, math.pi + math.radians(yaw_deg))


def facing(yaw_deg):
    a = math.radians(yaw_deg)
    return Vector((-math.sin(a), math.cos(a), 0))


# ---------------------------------------------------------------- kit
def _dominant(obj):
    names = [g.name for g in obj.vertex_groups]
    dom = []
    for v in obj.data.vertices:
        best, bw = '', 0
        for g in v.groups:
            if g.weight > bw:
                best, bw = names[g.group], g.weight
        dom.append(best)
    return dom


def _fill_concave(bm, iters, strength=0.8):
    """Cloth does not follow grooves: move every interior vertex outward (never inward) toward its neighbours'
    mean, along its normal. Fills the mannequin's joint grooves and creases, leaves convex forms alone."""
    import numpy as np
    bm.verts.ensure_lookup_table()
    bm.verts.index_update()
    n = len(bm.verts)
    ed = np.array([[e.verts[0].index, e.verts[1].index] for e in bm.edges], dtype=np.int64)
    deg = np.maximum(np.bincount(ed.ravel(), minlength=n), 1).astype(np.float64)[:, None]
    P = np.array([v.co[:] for v in bm.verts], dtype=np.float64)
    fixed = np.array([v.is_boundary for v in bm.verts])
    N = None
    for it in range(iters):
        if it % 6 == 0:
            for v, p in zip(bm.verts, P):
                v.co = p
            bm.normal_update()
            N = np.array([v.normal[:] for v in bm.verts], dtype=np.float64)
        acc = np.zeros_like(P)
        np.add.at(acc, ed[:, 0], P[ed[:, 1]])
        np.add.at(acc, ed[:, 1], P[ed[:, 0]])
        d = ((acc / deg - P) * N).sum(1)
        d = np.clip(d, 0, None)
        d[fixed] = 0
        P += N * d[:, None] * strength
    for v, p in zip(bm.verts, P):
        v.co = p
    bm.normal_update()


def _shell(src, name, keep_face, planes, inflate, close_torso=False, skirt=None, fill=0, crotch=None, collar=None):
    """Cloth shell cut out of the body mesh in rest pose: keep faces, trim with clean planes, inflate.
    close_torso: fill the mannequin's waist/back grooves by raising each torso vertex's radius (about the
    vertical body axis) to at least its neighbours' mean, so the cloth hangs instead of hugging every groove."""
    o = src.copy()
    o.data = src.data.copy()
    o.name = name
    bpy.context.scene.collection.objects.link(o)
    dom = _dominant(o)
    bm = bmesh.new()
    bm.from_mesh(o.data)
    mw = o.matrix_world
    kill = [f for f in bm.faces if not keep_face(mw @ f.calc_center_median(), [dom[v.index] for v in f.verts])]
    bmesh.ops.delete(bm, geom=kill, context='FACES')
    imw = mw.inverted()
    for co, no in planes:   # plane given in world space; the side the normal points to is removed
        geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
        bmesh.ops.bisect_plane(bm, geom=geom, plane_co=imw @ Vector(co), plane_no=(imw.to_3x3() @ Vector(no)).normalized(),
                               clear_outer=True, clear_inner=False, dist=1e-5)
    if collar:      # clean neckline: a tilted plane (lower at the front) applied only around the neck
        co, no, rad = collar
        fs = [f for f in bm.faces if all(math.hypot((mw @ v.co).x, (mw @ v.co).y) < rad for v in f.verts)]
        geom = list({v for f in fs for v in f.verts}) + list({e for f in fs for e in f.edges}) + fs
        bmesh.ops.bisect_plane(bm, geom=geom, plane_co=imw @ Vector(co), plane_no=(imw.to_3x3() @ Vector(no)).normalized(),
                               clear_outer=True, clear_inner=False, dist=1e-5)
    bm.verts.ensure_lookup_table()
    if close_torso:
        W = {v: mw @ v.co for v in bm.verts}
        tv = [v for v in bm.verts if abs(W[v].x) < 0.185]
        bins = {}
        for v in tv:
            bins.setdefault(int(math.floor(W[v].z / 0.04)), []).append(W[v].y)
        yc = {k: (min(ys) + max(ys)) / 2 for k, ys in bins.items()}

        def ycen(z):            # piecewise-linear through the slice centres, so the axis has no steps
            t = z / 0.04 - 0.5
            k0 = int(math.floor(t))
            a = yc.get(k0, yc.get(k0 + 1, 0.0))
            b = yc.get(k0 + 1, a)
            return a + (b - a) * (t - k0)
        cen = {v: ycen(W[v].z) for v in tv}
        r = {v: math.hypot(W[v].x, W[v].y - cen[v]) for v in tv}
        r0 = dict(r)
        for _ in range(close_torso):
            nr = {}
            for v in tv:
                nb = [r[e.other_vert(v)] for e in v.link_edges if e.other_vert(v) in r]
                nr[v] = max(r[v], sum(nb) / len(nb)) if nb else r[v]
            r = nr
        for v in tv:
            if r0[v] > 1e-4:
                k = r[v] / r0[v]
                w = W[v]
                v.co = imw @ Vector((w.x * k, cen[v] + (w.y - cen[v]) * k, w.z))
        for _ in range(4):
            inner = [v for v in bm.verts if not v.is_boundary]
            bmesh.ops.smooth_vert(bm, verts=inner, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    if fill:
        _fill_concave(bm, fill)
        for _ in range(3):
            inner = [v for v in bm.verts if not v.is_boundary]
            bmesh.ops.smooth_vert(bm, verts=inner, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
        for _ in range(40):      # clean the cut edges (collar, cuffs): each edge vertex to the mean of its edge neighbours
            new = {}
            for v in bm.verts:
                if v.is_boundary:
                    nb = [e.other_vert(v).co for e in v.link_edges if e.is_boundary]
                    if len(nb) == 2:
                        new[v] = v.co * 0.5 + (nb[0] + nb[1]) * 0.25
            for v, c in new.items():
                v.co = c
    if skirt:       # free-hanging hem: extrude the bottom loop straight down with a slight flare
        z_cut, z_to, flare = skirt
        for step in (0.5, 1.0):
            es = [e for e in bm.edges if e.is_boundary and all((mw @ v.co).z < z_cut + 0.004 for v in e.verts)]
            z_cut = z_cut + (z_to - z_cut) * (step if step == 0.5 else 1.0)
            r = bmesh.ops.extrude_edge_only(bm, edges=es)
            for v in [g for g in r['geom'] if isinstance(g, bmesh.types.BMVert)]:
                w = mw @ v.co
                f = 1 + (flare - 1) * step
                v.co = imw @ Vector((w.x * f, -0.02 + (w.y + 0.02) * f, z_cut))
            z_cut_prev = z_cut
            z_cut = z_cut if step == 1.0 else z_cut
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.normal_update()
    side = {v: (1.0 if (mw @ v.co).x >= 0 else -1.0) for v in bm.verts}
    for v in bm.verts:
        v.co += v.normal * (inflate(mw @ v.co) if callable(inflate) else inflate)
    if crotch is not None:
        # Inflated inner thighs run into each other. Above the crotch line: cut away what crossed the middle and
        # weld the two halves into one front panel. Below it: keep two separate legs with a small gap.
        clamped = set()
        for v in bm.verts:
            w = mw @ v.co
            if w.z >= crotch:
                if side[v] * w.x < 0.002:
                    v.co = imw @ Vector((0.0, w.y, w.z))
                    clamped.add(v)
            elif side[v] * w.x < 0.007:
                v.co = imw @ Vector((side[v] * 0.007, w.y, w.z))
        dead = [f for f in bm.faces if all(v in clamped for v in f.verts)]
        bmesh.ops.delete(bm, geom=dead, context='FACES')
        seam = [v for v in bm.verts if v.is_valid and v in clamped]
        bmesh.ops.remove_doubles(bm, verts=seam, dist=0.012 / max(1e-9, mw.to_scale().x))
        near = [v for v in bm.verts if abs((mw @ v.co).x) < 0.05 and (mw @ v.co).z > crotch - 0.02 and not v.is_boundary]
        for _ in range(6):
            bmesh.ops.smooth_vert(bm, verts=near, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(o.data)
    bm.free()
    return o


def _print_image(surname, number, w=512, h=512):
    """Shirt-back print (surname arc + number) as an RGBA Blender image. Generic block letters, no crest."""
    from PIL import Image, ImageDraw, ImageFont
    font = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
    im = Image.new('RGBA', (w, h), (255, 255, 255, 0))
    d = ImageDraw.Draw(im)
    fs = 84 if len(surname) <= 5 else 66
    f1 = ImageFont.truetype(font, fs)
    tw = d.textlength(surname, font=f1)
    sp = min(10, max(0, (w * 0.80 - tw) / max(1, len(surname) - 1)))
    total = tw + sp * (len(surname) - 1)
    x = (w - total) / 2
    for ch in surname:
        d.text((x, 112), ch, font=f1, fill=(255, 255, 255, 255), anchor='ls')
        x += d.textlength(ch, font=f1) + sp
    f2 = ImageFont.truetype(font, 250)
    d.text((w / 2, 350), str(number), font=f2, fill=(255, 255, 255, 255), anchor='ms')
    path = os.path.join(HERE, 'assets', f'print_{surname.lower()}.png')
    im.save(path)
    img = bpy.data.images.load(path)
    img.colorspace_settings.name = 'sRGB'
    return img


BADGE_C, BADGE_W, BADGE_H = (-0.082, 1.372), 0.080, 0.096     # chest badge: centre (x, z) in the rest pose, size in metres


def badge_image(path=None):
    """RGBA image for the chest-badge slot. Default: a plain shield mask (no crest, no marks) written to
    assets/badge_shield.png. Pass the path of a crest PNG (RGBA, about 5:6, transparent corners) to use that instead."""
    if path is None:
        from PIL import Image, ImageDraw
        w, h = 250, 300
        im = Image.new('RGBA', (w, h), (255, 255, 255, 0))
        d = ImageDraw.Draw(im)
        pts = [(22, 20), (w - 22, 20), (w - 22, 150)]
        for i in range(0, 21):           # rounded point at the bottom
            a = i / 20
            x = (w - 22) - (w / 2 - 22) * a
            pts.append((x, 150 + 128 * (1 - (1 - a) ** 2.2)))
        pts += [(w - p[0], p[1]) for p in reversed(pts[2:-1])]
        d.polygon(pts, fill=(255, 255, 255, 255))
        path = os.path.join(HERE, 'assets', 'badge_shield.png')
        im.save(path)
    img = bpy.data.images.load(path)
    img.colorspace_settings.name = 'sRGB'
    return img


def _blur_weights(o, passes, keep=None):
    """Blur an object's bone weights along its surface. keep(world_co) -> 0..1 limits where the blur applies."""
    import numpy as np
    me = o.data
    n, nb = len(me.vertices), len(o.vertex_groups)
    W = np.zeros((n, nb), dtype=np.float32)
    for v in me.vertices:
        for g in v.groups:
            W[v.index, g.group] = g.weight
    ed = np.array([e.vertices[:] for e in me.edges], dtype=np.int64)
    deg = np.maximum(np.bincount(ed.ravel(), minlength=n), 1).astype(np.float32)[:, None]
    mw = o.matrix_world
    k = np.ones((n, 1), dtype=np.float32) if keep is None else np.array([[keep(mw @ v.co)] for v in me.vertices], dtype=np.float32)
    for _ in range(passes):
        acc = np.zeros_like(W)
        np.add.at(acc, ed[:, 0], W[ed[:, 1]])
        np.add.at(acc, ed[:, 1], W[ed[:, 0]])
        W = W + k * 0.5 * (acc / deg - W)
    idx = np.argsort(-W, axis=1)[:, :4]
    groups = list(o.vertex_groups)
    for g in groups:
        g.remove(range(n))
    for vi in range(n):
        ws = W[vi, idx[vi]]
        tot = float(ws.sum())
        if tot <= 0:
            continue
        for j in range(4):
            if ws[j] > 0.01:
                groups[idx[vi, j]].add([vi], float(ws[j] / tot), 'REPLACE')


def _continuous_skin(arm, src, voxel=float(os.environ.get('SKIN_VOXEL', 0.0055)), smooth_w=36, fatten=0.0, name='BodyT'):
    """The library mannequin is built from separate rigid segments with ball joints (knee, elbow, shoulder,
    waist), which open up like a crash-test dummy when posed. Fuse it into ONE continuous skin: voxel-remesh
    the T-pose body, copy the bone weights over from the nearest original surface, then blur the weights
    along the surface so joints bend as soft tissue instead of sliding plates."""
    import numpy as np
    from mathutils.bvhtree import BVHTree
    dg = bpy.context.evaluated_depsgraph_get()
    tmp = src.copy()
    tmp.data = src.data.copy()
    bpy.context.scene.collection.objects.link(tmp)
    for md in list(tmp.modifiers):
        tmp.modifiers.remove(md)
    if fatten:      # cloth base: swell every rigid segment so they overlap; the remesh union then has no joint grooves
        for v in tmp.data.vertices:
            v.co = v.co + v.normal * fatten
    rm = tmp.modifiers.new('Remesh', 'REMESH')
    rm.mode = 'VOXEL'
    rm.voxel_size = voxel
    rm.adaptivity = 0
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    me = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg))
    bpy.data.objects.remove(tmp, do_unlink=True)
    bm = bmesh.new()
    bm.from_mesh(me)
    for _ in range(10 if fatten else 3):
        bmesh.ops.smooth_vert(bm, verts=bm.verts[:], factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    bm.to_mesh(me)
    bm.free()
    # weights from the original
    names = [g.name for g in src.vertex_groups]
    nb = len(names)
    sm = src.data
    W0 = np.zeros((len(sm.vertices), nb), dtype=np.float32)
    for v in sm.vertices:
        for g in v.groups:
            W0[v.index, g.group] = g.weight
    bvh = BVHTree.FromPolygons([v.co for v in sm.vertices], [p.vertices[:] for p in sm.polygons])
    n = len(me.vertices)
    W = np.zeros((n, nb), dtype=np.float32)
    for v in me.vertices:
        loc, nor, idx, dist = bvh.find_nearest(v.co)
        pv = sm.polygons[idx].vertices
        d = np.array([(sm.vertices[i].co - loc).length for i in pv]) + 1e-5
        w = 1.0 / d
        W[v.index] = (W0[list(pv)] * w[:, None]).sum(0) / w.sum()
    ed = np.array([e.vertices[:] for e in me.edges], dtype=np.int64)
    deg = np.bincount(ed.ravel(), minlength=n).astype(np.float32)[:, None]
    fine = [i for i, nme in enumerate(names) if any(k in nme for k in ('index', 'middle', 'ring', 'pinky', 'thumb', 'hand'))]
    hand = W[:, fine].sum(1) > 0.5
    for it in range(smooth_w):
        acc = np.zeros_like(W)
        np.add.at(acc, ed[:, 0], W[ed[:, 1]])
        np.add.at(acc, ed[:, 1], W[ed[:, 0]])
        Wn = 0.5 * W + 0.5 * acc / np.maximum(deg, 1)
        if it >= 5:
            Wn[hand] = W[hand]
        W = Wn
    # keep the 4 strongest bones per vertex
    idx = np.argsort(-W, axis=1)[:, :4]
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    o.parent = arm
    o.matrix_parent_inverse = src.matrix_parent_inverse.copy()
    o.matrix_world = src.matrix_world.copy()
    o.vertex_groups.clear()
    groups = [o.vertex_groups.new(name=nm) for nm in names]
    for vi in range(n):
        ws = W[vi, idx[vi]]
        tot = float(ws.sum())
        if tot <= 0:
            continue
        for k in range(4):
            if ws[k] > 0.01:
                groups[idx[vi, k]].add([vi], float(ws[k] / tot), 'REPLACE')
    bpy.context.view_layer.update()
    return o


def build_kit_templates():
    """Continuous skin, then shirt and shorts shells cut from it; socks/boots/hair painted as material slots."""
    arm, raw = load_base()
    arm.data.pose_position = 'REST'
    bpy.context.view_layer.update()
    body = _continuous_skin(arm, raw)
    raw.hide_render = True
    torso = ('spine_01', 'spine_02', 'spine_03', 'clavicle_l', 'clavicle_r', 'upperarm_l', 'upperarm_r', 'pelvis', 'neck_01', 'thigh_l', 'thigh_r')

    def in_shirt(c, d):
        if not (c.z > 0.88 and abs(c.x) < 0.42 and all(x in torso for x in d)):
            return False
        return not (c.z > 1.46 and math.hypot(c.x, c.y + 0.012) < 0.088)      # neck hole
    fat = _continuous_skin(arm, raw, voxel=0.007, fatten=CLOTH_FAT, name='FatT')
    shirt = _shell(fat, 'ShirtT', in_shirt,
                   [((0, 0, 1.045), (0, 0, -1)), ((0.39, 0, 0), (1, 0, 0)), ((-0.39, 0, 0), (-1, 0, 0))],
                   inflate=0.0, fill=SHIRT_FILL, skirt=(1.045, 0.915, 1.15), collar=((0, 0, 1.487), (0, 0.40, 1), 0.125))
    hips = ('pelvis', 'thigh_l', 'thigh_r', 'spine_01', 'spine_02')
    shorts = _shell(fat, 'ShortsT',
                    lambda c, d: all(x in hips for x in d) and 0.58 < c.z < 1.03,
                    [((0, 0, 0.640), (0, 0, -1)), ((0, 0, 0.955), (0, 0, 1))],
                    inflate=lambda w: 0.012 * max(0.0, min(1.0, (0.93 - w.z) / 0.29)) - 0.030 * max(0.0, min(1.0, (w.z - 0.875) / 0.05)), fill=SHORTS_FILL)
    fat.hide_render = True
    # UVs for the back print: planar projection from behind (figure faces +Y, so the back is the -Y half)
    me = shirt.data
    while me.uv_layers:
        me.uv_layers.remove(me.uv_layers[0])
    uv = me.uv_layers.new(name='print')
    me.uv_layers.active = uv
    uv.active_render = True
    mw = shirt.matrix_world
    W = [mw @ v.co for v in me.vertices]
    bins = {}
    for w in W:
        if abs(w.x) < 0.19:
            bins.setdefault(round(w.z / 0.04), []).append(w.y)
    ymid = {k: (min(v) + max(v)) / 2 for k, v in bins.items()}
    for poly in me.polygons:
        ws = [W[i] for i in poly.vertices]
        back = all(abs(w.x) < 0.19 and w.y < ymid.get(round(w.z / 0.04), 0) - 0.01 for w in ws)
        for li in poly.loop_indices:
            co = W[me.loops[li].vertex_index]
            uv.data[li].uv = ((co.x + 0.21) / 0.42, (co.z - 1.04) / 0.42) if back else (0.001, 0.001)
    # second UV layer: the chest-badge slot, a planar projection of the front of the shirt around BADGE_C
    uvb = me.uv_layers.new(name='badge')
    for poly in me.polygons:
        ws = [W[i] for i in poly.vertices]
        front = all(abs(w.x) < 0.19 and w.y > ymid.get(round(w.z / 0.04), 0) + 0.01 for w in ws)
        for li in poly.loop_indices:
            co = W[me.loops[li].vertex_index]
            uvb.data[li].uv = (0.5 + (BADGE_C[0] - co.x) / BADGE_W * BADGE_SIGN, 0.5 + (co.z - BADGE_C[1]) / BADGE_H) if front else (0.001, 0.001)
    me.uv_layers.active = uv
    # round 3: the hem and the armpits get extra weight blur, so the hem moves as one soft ring and sleeves do not crease hard
    _blur_weights(shirt, 10)
    _blur_weights(shirt, 50, lambda w: max(0.0, min(1.0, (1.13 - w.z) / 0.08)))
    _blur_weights(shirt, 24, lambda w: max(0.0, min(1.0, (abs(w.x) - 0.11) / 0.06)) * max(0.0, min(1.0, (w.z - 1.22) / 0.06)))
    _blur_weights(shorts, 8)
    # body: clean loops where sock meets skin and along the hairline; drop skin hidden under the kit
    bm = bmesh.new()
    bm.from_mesh(body.data)
    mwb = body.matrix_world
    imw = mwb.inverted()
    geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
    bmesh.ops.bisect_plane(bm, geom=geom, plane_co=imw @ Vector((0, 0, 0.475)), plane_no=(imw.to_3x3() @ Vector((0, 0, 1))).normalized(), dist=1e-5)
    hf = [f for f in bm.faces if all((mwb @ v.co).z > 1.56 for v in f.verts)]
    geom = list({v for f in hf for v in f.verts}) + list({e for f in hf for e in f.edges}) + hf
    bmesh.ops.bisect_plane(bm, geom=geom, plane_co=imw @ Vector(HAIR_P0), plane_no=(imw.to_3x3() @ Vector(HAIR_N)).normalized(), dist=1e-5)
    hidden = []
    for f in bm.faces:
        ws = [mwb @ v.co for v in f.verts]
        if all(abs(w.x) < 0.35 and 0.70 < w.z < 1.43 for w in ws):
            hidden.append(f)
    bmesh.ops.delete(bm, geom=hidden, context='FACES')
    bm.to_mesh(body.data)
    bm.free()
    dom = _dominant(body)
    body.data.materials.clear()
    for i in range(5):
        body.data.materials.append(None)
    for o in (shirt, shorts):
        o.data.materials.clear()
        o.data.materials.append(None)
        o.data.materials.append(None)
    foot = ('foot_l', 'foot_r', 'ball_l', 'ball_r', 'ball_leaf_l', 'ball_leaf_r')
    for poly in body.data.polygons:
        c = mwb @ poly.center
        poly.use_smooth = True
        if c.z < 0.125 and abs(c.x) < 0.3:
            poly.material_index = 2
        elif c.z < 0.475 and abs(c.x) < 0.3:
            poly.material_index = 1
        elif c.z > 1.56 and (c - Vector(HAIR_P0)).dot(Vector(HAIR_N)) > 0:
            poly.material_index = 3
        else:
            poly.material_index = 0
    for o in (shirt, shorts):
        for poly in o.data.polygons:
            poly.use_smooth = True
            poly.material_index = 0
    arm.data.pose_position = 'POSE'
    for o in (body, shirt, shorts):
        o.hide_render = True
    return body, shirt, shorts


# Footballer build, applied as pose-bone scale (length along the bone, thickness across it). The clips only
# write location and rotation, so this survives every pose. Children do not inherit the scale.
SHIRT_FILL, SHORTS_FILL, CLOTH_FAT = 8, 0, 0.018
BADGE_SIGN = 1.0
# Round 3: a lean professional footballer. Against round 2: shoulders another 9 % narrower, upper arm 12 % and forearm
# 10 % thinner, neck and trapezius smaller, chest flatter, thighs 9 % slimmer, calves 5 %.
BUILD = {                       # bone: (length, thickness)
    'clavicle': (0.765, 0.80), 'upperarm': (1.0, 0.74), 'lowerarm': (1.0, 0.72), 'hand': (0.90, 0.88),
    'neck_01': (1.0, 0.81), 'spine_03': (1.0, 0.82), 'spine_02': (1.0, 0.86), 'spine_01': (1.0, 0.91),
    'thigh': (1.045, 0.855), 'calf': (1.05, 0.89),
}
LEG_LIFT = 0.0                  # how much longer legs raise the hips; set by apply_build, used by place()


def apply_build(arm):
    global LEG_LIFT
    for b in arm.data.bones:
        if not any(k in b.name for k in ('index', 'middle', 'ring', 'pinky', 'thumb')):
            b.inherit_scale = 'NONE'
    lift = 0.0
    for pb in arm.pose.bones:
        key = pb.name[:-2] if pb.name[-2:] in ('_l', '_r') else pb.name
        if key in BUILD:
            ln, th = BUILD[key]
            pb.scale = (th, ln, th)
            if pb.name in ('thigh_l', 'calf_l'):
                lift += (ln - 1) * pb.bone.length
    LEG_LIFT = lift


_tmpl = {}
CORRECTIVE = int(os.environ.get('CORRECTIVE', 10))
HAIR_P0, HAIR_N = (0, 0.085, 1.765), (0, -0.62, 0.78)


def make_figure(name, shirt_col, shorts_col, sock_col, surname=None, number=None, hair_col=UMBER, boot_col=INK, print_col='#FFFFFF', subsurf=0, outline=0.011,
                badge=True, crest=None):
    # badge=True reserves a plain shield on the left chest in a lighter tone of the shirt. crest='path/to/crest.png'
    # puts that image in the same slot instead (not used in this test: no real crests).
    """A dressed, rigged copy of the mannequin. Returns the armature object (children: body, shirt, shorts)."""
    if not _tmpl:
        _tmpl['body'], _tmpl['shirt'], _tmpl['shorts'] = build_kit_templates()
    base_arm, _ = load_base()
    arm = base_arm.copy()          # shares armature data, own pose
    arm.name = name
    arm.animation_data_clear()
    bpy.context.scene.collection.objects.link(arm)
    apply_build(arm)
    tex = _print_image(surname, number) if surname else None
    bimg = badge_image(crest) if (badge or crest) else None
    mats = {
        'body': [toon(name + '_skin', SKIN, emit=0.12), toon(name + '_sock', sock_col), toon(name + '_boot', boot_col, emit=0.03),
                 toon(name + '_hair', hair_col, emit=0.05)],
        'shirt': [toon(name + '_shirt', shirt_col, emit=0.12, tex=tex, ink_col=print_col, badge=bimg,
                       badge_col=None if crest else lighter(shirt_col, 0.55))],
        'shorts': [toon(name + '_shorts', shorts_col, emit=0.10)],
    }
    for key in ('body', 'shirt', 'shorts'):
        o = _tmpl[key].copy()
        o.data = _tmpl[key].data.copy()
        o.name = f'{name}_{key}'
        o.hide_render = False
        bpy.context.scene.collection.objects.link(o)
        o.parent = arm
        o.matrix_parent_inverse = _tmpl[key].matrix_parent_inverse.copy()
        while len(o.data.materials) < len(mats[key]) + 1:
            o.data.materials.append(None)
        for i, m in enumerate(mats[key]):
            o.data.materials[i] = m
        ink_slot = len(mats[key])
        o.data.materials[ink_slot] = outline_mat()
        for md in list(o.modifiers):
            o.modifiers.remove(md)
        am = o.modifiers.new('Armature', 'ARMATURE')
        am.object = arm
        if key != 'body' and CORRECTIVE:
            cs = o.modifiers.new('Relax', 'CORRECTIVE_SMOOTH')      # irons out skinning creases (armpit, hem) against the rest shape
            cs.factor, cs.iterations, cs.smooth_type, cs.rest_source = 0.6, CORRECTIVE, 'LENGTH_WEIGHTED', 'ORCO'
        if key != 'body':
            so = o.modifiers.new('Hem', 'SOLIDIFY')
            so.thickness = 0.008
            so.offset = -1
        if subsurf:
            ss = o.modifiers.new('Sub', 'SUBSURF')
            ss.levels = ss.render_levels = subsurf
        if outline:
            ol = o.modifiers.new('Outline', 'SOLIDIFY')   # inverted hull
            ol.thickness = outline
            ol.offset = 1
            ol.use_flip_normals = True
            ol.use_rim = False
            ol.material_offset = ink_slot
            ol.use_quality_normals = True
    return arm


# ---------------------------------------------------------------- scene, outline, set
def setup_render(w=720, h=1280, samples=12, freestyle=False, line=2.0, transparent=False):
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = samples
    sc.cycles.use_adaptive_sampling = False
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 3
    sc.cycles.diffuse_bounces = 1
    sc.cycles.glossy_bounces = 1
    sc.cycles.transparent_max_bounces = 12
    sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False
    sc.render.threads_mode = 'AUTO'
    sc.render.resolution_x, sc.render.resolution_y = w, h
    sc.render.resolution_percentage = 100
    sc.render.film_transparent = transparent
    sc.render.image_settings.file_format = 'PNG'
    sc.render.use_persistent_data = True
    sc.view_settings.view_transform = 'Standard'
    sc.view_settings.look = 'None'
    sc.render.use_freestyle = freestyle
    if freestyle:
        sc.render.line_thickness = line
        vl = bpy.context.view_layer
        fs = vl.freestyle_settings
        fs.crease_angle = math.radians(120)
        for ls in list(fs.linesets):
            fs.linesets.remove(ls)
        ls = fs.linesets.new('ink')
        ls.select_silhouette = True
        ls.select_border = True
        ls.select_crease = False
        ls.select_material_boundary = True
        ls.select_external_contour = True
        ls.linestyle.color = hexc(INK)[:3]
        ls.linestyle.thickness = line
    return sc


def world(col, strength=1.0):
    w = bpy.data.worlds.new('World')
    bpy.context.scene.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes['Background']
    bg.inputs[0].default_value = hexc(col)
    bg.inputs[1].default_value = strength
    return w


def add_light(kind, loc, target, energy, col='#FFFFFF', size=1.0, spot_deg=50):
    l = bpy.data.lights.new(kind, kind)
    l.energy = energy
    l.color = hexc(col)[:3]
    if kind == 'AREA':
        l.size = size
    if kind == 'SPOT':
        l.spot_size = math.radians(spot_deg)
        l.spot_blend = 0.4
        l.shadow_soft_size = size
    if kind == 'SUN':
        l.angle = math.radians(size)
    o = bpy.data.objects.new(kind, l)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    look_at(o, target)
    return o


def look_at(o, target, roll=0.0):
    d = Vector(target) - Vector(o.location)
    q = d.to_track_quat('-Z', 'Y')
    o.rotation_mode = 'QUATERNION'
    o.rotation_quaternion = q @ Quaternion((0, 0, 1), roll)


def add_camera(lens=50):
    cam = bpy.data.cameras.new('Cam')
    cam.lens = lens
    cam.sensor_fit = 'VERTICAL'
    cam.sensor_height = 36
    o = bpy.data.objects.new('Cam', cam)
    bpy.context.scene.collection.objects.link(o)
    bpy.context.scene.camera = o
    return o


def rotate_bone(arm, bone, axis, deg):
    """Rotate a pose bone about an armature-space axis through its head (figure faces -Y, left arm +X there)."""
    bpy.context.view_layer.update()
    pb = arm.pose.bones[bone]
    M = pb.matrix.copy()
    h = M.translation.copy()
    pb.matrix = Matrix.Translation(h) @ Matrix.Rotation(math.radians(deg), 4, Vector(axis)) @ Matrix.Translation(-h) @ M
    bpy.context.view_layer.update()


def neutral_pose(arm):
    """Relaxed standing pose built from the T-pose: arms hanging slightly away from the body, elbows soft."""
    apply_pose(arm, sample('A_TPose', 1))
    for side, s in (('l', 1), ('r', -1)):
        rotate_bone(arm, f'upperarm_{side}', (0, 1, 0), 74 * s)
        rotate_bone(arm, f'upperarm_{side}', (1, 0, 0), 6)
        rotate_bone(arm, f'lowerarm_{side}', (1, 0, 0), 14)
        rotate_bone(arm, f'hand_{side}', (0, 1, 0), 6 * s)


def foot_track(name, n=None):
    """Per-frame (forward, height) of both feet in a clip, in metres relative to the figure (forward = facing)."""
    arm, _ = load_base()
    c = clip(name)
    N = int(c['n'])
    out = []
    for f in range(1, N + 1):
        apply_pose(arm, sample(name, f))
        bpy.context.view_layer.update()
        row = []
        for b in ('foot_l', 'foot_r', 'pelvis', 'ball_l', 'ball_r'):
            t = arm.pose.bones[b].matrix.translation
            row.append((-t.y, t.z, t.x))
        out.append(row)
    return out


def clip_speed(name):
    """Ground speed (m/s) a looping locomotion clip implies: how fast the planted foot travels backwards."""
    tr = foot_track(name)
    v = []
    for side in (0, 1):
        zmin = min(r[side][1] for r in tr)
        for i in range(len(tr) - 1):
            if tr[i][side][1] < zmin + 0.015 and tr[i + 1][side][1] < zmin + 0.015:
                v.append((tr[i][side][0] - tr[i + 1][side][0]) * 30.0)
    v.sort()
    return v[len(v) // 2] if v else 0.0
