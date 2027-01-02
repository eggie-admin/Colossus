import bpy, sys, os
from mathutils import Vector

argv = sys.argv[sys.argv.index('--')+1:]
set_path, lum_path, donor_path, out_png = argv

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=set_path)
bpy.ops.import_scene.gltf(filepath=lum_path)
arm = next((o for o in bpy.context.scene.objects if o.type=='ARMATURE'), None)
print("ARMATURE:", arm.name if arm else None)

before = set(bpy.context.scene.objects)
bpy.ops.import_scene.gltf(filepath=donor_path)
act = None
for a in bpy.data.actions:
    if 'sway' in a.name.lower(): act = a
if act is None and bpy.data.actions: act = list(bpy.data.actions)[0]
scene = bpy.context.scene
if arm and act:
    if not arm.animation_data: arm.animation_data_create()
    arm.animation_data.action = act
    scene.frame_set(int(act.frame_range[0] + (act.frame_range[1]-act.frame_range[0])*0.35))
    print("ACTION APPLIED:", act.name)
for o in list(bpy.context.scene.objects):
    if o not in before and o is not arm and o.type != 'CAMERA':
        # donor meshes are none (clips only) but donor armature may exist; remove donor-only objects except keep model's
        if o.type == 'ARMATURE' and o is not arm:
            bpy.data.objects.remove(o, do_unlink=True)

scene.render.engine = 'BLENDER_EEVEE'
scene.render.resolution_x = 540; scene.render.resolution_y = 960
scene.world = bpy.data.worlds.new("W"); scene.world.use_nodes = True
scene.world.node_tree.nodes["Background"].inputs[0].default_value = (0.02,0.015,0.04,1)
scene.world.node_tree.nodes["Background"].inputs[1].default_value = 0.6

cam_data = bpy.data.cameras.new("C"); cam = bpy.data.objects.new("C", cam_data)
scene.collection.objects.link(cam); scene.camera = cam
cam.location = (0.4, -4.6, 1.15)
target = Vector((0, 0.6, 0.85))
cam.rotation_euler = (target - cam.location).to_track_quat('-Z','Y').to_euler()
cam_data.lens = 30

for (name, loc, energy, color) in [("GoldKey",(0,3.5,3.2), 900,(1.0,0.85,0.55)),
                                   ("VioletFill",(-3.5,-1.5,2.2), 500,(0.45,0.35,1.0)),
                                   ("Front",(0.5,-3.5,1.6), 350,(1.0,0.95,0.9))]:
    ld = bpy.data.lights.new(name,'POINT'); ld.energy = energy; ld.color = color
    lo = bpy.data.objects.new(name, ld); lo.location = loc; scene.collection.objects.link(lo)

scene.render.filepath = out_png
bpy.ops.render.render(write_still=True)
print("RENDERED:", out_png, os.path.getsize(out_png))
