import bpy, sys, os, math
from mathutils import Vector

argv = sys.argv[sys.argv.index('--')+1:]
model_path, donor_path, outdir, tag = argv[0], argv[1], argv[2], argv[3]
os.makedirs(outdir, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=model_path)

# geometry bounds of all mesh objects
meshes = [o for o in bpy.context.scene.objects if o.type=='MESH' and o.name!='Icosphere']
print("MESHES:", [(o.name, tuple(round(d,2) for d in o.dimensions)) for o in meshes])
mn = Vector((1e9,)*3); mx = Vector((-1e9,)*3)
for o in meshes:
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c)
        mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
print("WORLD BOUNDS min:", tuple(round(v,3) for v in mn), "max:", tuple(round(v,3) for v in mx), "height:", round(mx.z-mn.z,3))

arm = next((o for o in bpy.context.scene.objects if o.type=='ARMATURE'), None)
print("ARMATURE:", arm.name if arm else None, "bones:", len(arm.data.bones) if arm else 0)
if arm:
    print("BONE NAMES sample:", [b.name for b in arm.data.bones][:12])
    low = [b.name for b in arm.data.bones if any(k in b.name.lower() for k in ('leg','foot','toe','thigh','shin','knee'))]
    print("LEG BONES:", low)

scene = bpy.context.scene

try: scene.render.engine = 'BLENDER_EEVEE'
except: pass
scene.render.resolution_x = 540; scene.render.resolution_y = 960
scene.render.film_transparent = False
scene.world = bpy.data.worlds.new("W"); scene.world.use_nodes = True
scene.world.node_tree.nodes["Background"].inputs[0].default_value = (0.05,0.05,0.08,1)
scene.world.node_tree.nodes["Background"].inputs[1].default_value = 1.0

ctr = (mn+mx)/2; h = mx.z-mn.z
cam_data = bpy.data.cameras.new("C"); cam = bpy.data.objects.new("C", cam_data)
scene.collection.objects.link(cam); scene.camera = cam
def aim(dist_mult=1.15):
    cam.location = (ctr.x, ctr.y - h*dist_mult*1.4, ctr.z)
    d = Vector(ctr) - cam.location
    cam.rotation_euler = d.to_track_quat('-Z','Y').to_euler()
    cam_data.lens = 35
aim()
for (name, loc, energy, color) in [("K",(ctr.x+2, ctr.y-3, mx.z+1), 1200,(1,0.95,0.85)), ("F",(ctr.x-2.5, ctr.y-2, ctr.z), 500,(0.5,0.45,1)), ("R",(ctr.x, ctr.y+2.5, mx.z), 700,(1,1,1))]:
    ld = bpy.data.lights.new(name,'POINT'); ld.energy = energy; ld.color = color
    lo = bpy.data.objects.new(name, ld); lo.location = loc; scene.collection.objects.link(lo)

def render(name):
    scene.render.filepath = os.path.join(outdir, name)
    bpy.ops.render.render(write_still=True)
    print("RENDERED:", scene.render.filepath)

render(f"{tag}_rest.png")

# animation test: import donor, steal its actions, apply to model armature by name
if arm and donor_path and os.path.exists(donor_path):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=donor_path)
    print("ACTIONS:", [a.name for a in bpy.data.actions])
    act = None
    for a in bpy.data.actions:
        if 'club' in a.name.lower(): act = a
    if act is None and bpy.data.actions: act = list(bpy.data.actions)[0]
    if act:
        if not arm.animation_data: arm.animation_data_create()
        arm.animation_data.action = act
        scene.frame_set(int(act.frame_range[0] + (act.frame_range[1]-act.frame_range[0])*0.4))
        bpy.context.view_layer.update()
        # pose check: head bone world pos vs rest
        pb = arm.pose.bones.get('Head_skin') or (arm.pose.bones[0] if arm.pose.bones else None)
        if pb: print("POSE head world:", tuple(round(v,3) for v in (arm.matrix_world @ pb.head)))
        render(f"{tag}_dance_mid.png")
    # cleanup donor objects
    for o in list(bpy.context.scene.objects):
        if o not in before and o != arm:
            bpy.data.objects.remove(o, do_unlink=True)
print("DONE", tag)
