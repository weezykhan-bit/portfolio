# figure-turnaround.png: the dressed figure in a neutral standing pose from front, side, back and three-quarter.
import bpy, sys, os, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
import lib
from lib import *

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(lib.HERE, 'work/turnaround3_raw.png')
sc = setup_render(1800, 1100, samples=24, line=2.6)
world(PAPER, 1.0)
views = [(0, 'front'), (90, 'side'), (180, 'back'), (-140, 'three-quarter')]
for i, (a, _) in enumerate(views):
    f = make_figure(f'K{i}', RED, '#F2EEE6', INK, 'KEANE', 16, hair_col=UMBER)
    place(f, (i - 1.5) * 1.05, 0, 180 + a)      # camera sits at -Y, so yaw 180 shows the front
    neutral_pose(f)
cam = add_camera()
cam.data.type = 'ORTHO'
cam.data.ortho_scale = 2.15 * 1800 / 1100
cam.location = (0, -10, 0.93)
cam.rotation_euler = (math.radians(90), 0, 0)
add_light('SUN', (-3, -6, 6), (0, 0, 1), 3.2, '#FFF4E0', size=8)
add_light('SUN', (5, 4, 4), (0, 0, 1), 1.6, '#CFE0FF', size=8)
# floor for contact shadow
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, 0))
bpy.context.object.data.materials.append(toon('floor', PAPER, emit=0.55))
sc.render.filepath = out
t = time.time()
bpy.ops.render.render(write_still=True)
print('TURNAROUND', round(time.time() - t, 1), 's')
