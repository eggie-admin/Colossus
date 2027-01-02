import bpy, math, os, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index('--')+1:]
OUT = argv[0]

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

def mat(name, color, rough=0.9, metal=0.0, emit=None, emit_str=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*color, 1)
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metal
    if emit is not None:
        bsdf.inputs["Emission Color"].default_value = (*emit, 1)
        bsdf.inputs["Emission Strength"].default_value = emit_str
    return m

STONE   = mat("DarkStone", (0.055,0.05,0.075), 0.95)
STONE2  = mat("StoneTrim", (0.11,0.10,0.14), 0.9)
FLOOR   = mat("FloorStone", (0.07,0.065,0.09), 0.85)
GOLD    = mat("GoldTrim", (0.55,0.38,0.12), 0.35, 0.9, (0.35,0.22,0.05), 0.35)
CANDLE  = mat("CandleWax", (0.75,0.70,0.60), 0.6)
FLAME   = mat("Flame", (1.0,0.55,0.15), 0.4, 0.0, (1.0,0.45,0.08), 3.2)
GLASS = {
 'violet':  mat("GlassViolet",  (0.20,0.10,0.45), 0.3, 0.0, (0.36,0.20,0.95), 1.6),
 'crimson': mat("GlassCrimson", (0.40,0.05,0.10), 0.3, 0.0, (0.85,0.12,0.22), 1.4),
 'gold':    mat("GlassGold",    (0.45,0.32,0.08), 0.3, 0.0, (1.00,0.78,0.30), 1.5),
 'teal':    mat("GlassTeal",    (0.05,0.28,0.30), 0.3, 0.0, (0.10,0.70,0.72), 1.3),
}
LEAD = mat("LeadCame", (0.02,0.02,0.025), 0.7, 0.4)

def box(name, loc, scale, material, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.active_object; o.name = name; o.scale = scale
    bpy.ops.object.transform_apply(scale=True)
    if material: o.data.materials.append(material)
    return o

def cyl(name, loc, r, depth, material, verts=14):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc)
    o = bpy.context.active_object; o.name = name
    if material: o.data.materials.append(material)
    return o

# ---- floor & ceiling slab (footprint matches club set: 14 x 10, floor top y=0 in glTF => z=0 here) ----
box("Floor", (0,0,-0.05), (7,5,0.05), FLOOR)
# checker inlay: alternating darker tiles down the nave
for i in range(-6,7):
    for k in (-1,1):
        box(f"Tile_{i}_{k}", (i*1.0, k*1.5, 0.002), (0.48,0.48,0.004), STONE2 if (i+k)%2==0 else FLOOR)
box("Ceiling", (0,0,4.4), (7,5,0.1), STONE)

# ---- walls ----
box("WallBack",  (0, 5.0, 2.2), (7,0.15,2.2), STONE)     # altar end (Blender +Y)
box("WallFront", (0,-5.0, 2.2), (7,0.15,2.2), STONE)
box("WallL", (-7.0, 0, 2.2), (0.15,5,2.2), STONE)
box("WallR", ( 7.0, 0, 2.2), (0.15,5,2.2), STONE)

# ---- nave columns: two rows of 5 ----
col_x = (-2.6, 2.6); col_y = (-3.6,-1.8,0.0,1.8,3.6)
for x in col_x:
    for y in col_y:
        cyl(f"Col_{x}_{y}", (x,y,1.7), 0.16, 3.4, STONE2)
        box(f"ColBase_{x}_{y}", (x,y,0.15), (0.26,0.26,0.15), STONE)
        box(f"ColCap_{x}_{y}",  (x,y,3.45), (0.27,0.27,0.12), GOLD)
# side aisle columns (shorter, against walls)
for x in (-5.6, 5.6):
    for y in (-2.7, 0.0, 2.7):
        cyl(f"AisleCol_{x}_{y}", (x,y,1.5), 0.13, 3.0, STONE)

# ---- pointed arches across the nave (over each column pair) ----
def pointed_arch(name, y):
    # two leaning lintels + keystone diamond
    box(f"{name}_L", (-1.32, y, 3.95), (1.45,0.14,0.10), STONE2, rot=(0, math.radians(24), 0))
    box(f"{name}_R", ( 1.32, y, 3.95), (1.45,0.14,0.10), STONE2, rot=(0, math.radians(-24), 0))
    box(f"{name}_K", (0, y, 4.28), (0.16,0.16,0.16), GOLD, rot=(0,0,math.radians(45)))
for y in col_y:
    pointed_arch(f"Arch_{y}", y)

# ---- stained glass: lancet window builder (frame + pane grid + pointed top) ----
def lancet(name, cx, cy, cz, w, h, facing, palette):
    # facing: 'back' (on back wall, plane in XZ), 'side' (plane in YZ)
    rows, cols = 5, 3
    pw, ph = w/cols, (h*0.82)/rows
    for r in range(rows):
        for c in range(cols):
            gm = GLASS[palette[(r*cols+c) % len(palette)]]
            px = cx + (c-(cols-1)/2)*pw
            pz = cz + (r-(rows-1)/2)*ph
            if facing=='back':
                box(f"{name}_p{r}{c}", (px, cy, pz), (pw/2-0.015, 0.03, ph/2-0.015), gm)
            else:
                box(f"{name}_p{r}{c}", (cx, cy + (c-(cols-1)/2)*pw * (1 if cx<0 else -1), pz), (0.03, pw/2-0.015, ph/2-0.015), gm)
    # pointed cap: two small panes leaning
    gm = GLASS[palette[1 % len(palette)]]
    if facing=='back':
        box(f"{name}_capL", (cx-w*0.22, cy, cz+h*0.47), (w*0.26, 0.03, h*0.09), gm, rot=(0, math.radians(28),0))
        box(f"{name}_capR", (cx+w*0.22, cy, cz+h*0.47), (w*0.26, 0.03, h*0.09), gm, rot=(0, math.radians(-28),0))
        box(f"{name}_frame", (cx, cy-0.03, cz), (w/2+0.07, 0.02, h/2+0.07), LEAD)
    else:
        box(f"{name}_capL", (cx, cy-w*0.22, cz+h*0.47), (0.03, w*0.26, h*0.09), gm, rot=(math.radians(-28),0,0))
        box(f"{name}_capR", (cx, cy+w*0.22, cz+h*0.47), (0.03, w*0.26, h*0.09), gm, rot=(math.radians(28),0,0))
        box(f"{name}_frame", (cx-0.03 if cx<0 else cx+0.03, cy, cz), (0.02, w/2+0.07, h/2+0.07), LEAD)

pal1 = ['violet','gold','crimson','teal']
pal2 = ['crimson','violet','gold','teal']
pal3 = ['gold','teal','violet','crimson']
# back wall: three tall lancets
lancet("WinBackC", 0,    4.82, 2.1, 1.5, 3.4, 'back', pal1)
lancet("WinBackL", -2.9, 4.82, 1.9, 1.1, 2.8, 'back', pal2)
lancet("WinBackR",  2.9, 4.82, 1.9, 1.1, 2.8, 'back', pal3)
# side walls: three per side
for k, y in enumerate((-2.7, 0.0, 2.7)):
    lancet(f"WinL{k}", -6.82, y, 1.9, 1.1, 2.6, 'side', pal2 if k%2 else pal1)
    lancet(f"WinR{k}",  6.82, y, 1.9, 1.1, 2.6, 'side', pal3 if k%2 else pal1)

# ---- rose window on back wall, above center lancet ----
bpy.ops.mesh.primitive_torus_add(major_radius=0.85, minor_radius=0.07, major_segments=24, minor_segments=8,
                                 location=(0, 4.80, 3.95), rotation=(math.radians(90),0,0))
rose_frame = bpy.context.active_object; rose_frame.name="RoseFrame"; rose_frame.data.materials.append(GOLD)
for k in range(8):
    a = k * math.pi/4
    gm = GLASS[['violet','crimson','gold','teal'][k % 4]]
    box(f"RosePetal{k}", (0.42*math.cos(a), 4.82, 3.95+0.42*math.sin(a)), (0.30,0.03,0.30), gm, rot=(0,0,a))
cyl("RoseHub", (0,4.80,3.95), 0.20, 0.08, GLASS['gold'], verts=16).rotation_euler=(math.radians(90),0,0)

# ---- altar dais (far end) + altar block ----
box("Dais1", (0, 4.1, 0.07), (2.6,0.85,0.07), STONE2)
box("Dais2", (0, 4.35, 0.21), (2.2,0.60,0.07), STONE2)
box("Dais3", (0, 4.55, 0.35), (1.8,0.40,0.07), STONE)
box("Altar", (0, 4.55, 0.72), (1.05,0.28,0.30), STONE2)
box("AltarTop", (0, 4.55, 1.05), (1.15,0.34,0.035), GOLD)
box("AltarCross", (0, 4.55, 1.45), (0.035,0.035,0.34), GOLD)
box("AltarCrossBar", (0, 4.55, 1.52), (0.20,0.035,0.035), GOLD)

# ---- candle stands flanking the dais + along the nave ----
def candle_stand(name, x, y, n=5):
    cyl(f"{name}_pole", (x,y,0.55), 0.035, 1.1, GOLD, verts=10)
    box(f"{name}_base", (x,y,0.03), (0.16,0.16,0.03), GOLD)
    for k in range(n):
        a = k * (2*math.pi/n)
        cx, cy = x + 0.13*math.cos(a), y + 0.13*math.sin(a)
        cyl(f"{name}_c{k}", (cx,cy,1.18), 0.018, 0.16, CANDLE, verts=8)
        bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.016, radius2=0.0, depth=0.07, location=(cx,cy,1.30))
        f = bpy.context.active_object; f.name=f"{name}_f{k}"; f.data.materials.append(FLAME)
candle_stand("StandL", -1.7, 3.6)
candle_stand("StandR",  1.7, 3.6)
candle_stand("StandL2", -3.4, 0.9, 3)
candle_stand("StandR2",  3.4, 0.9, 3)

# ---- pews: two blocks of benches (silhouette furniture) ----
for sx in (-4.3, 4.3):
    for k, y in enumerate((-2.4,-1.2,0.0,1.2)):
        box(f"PewSeat_{sx}_{k}", (sx, y, 0.45), (1.05,0.16,0.05), STONE)
        box(f"PewBack_{sx}_{k}", (sx, y-0.20, 0.72), (1.05,0.045,0.30), STONE)
        box(f"PewLegA_{sx}_{k}", (sx-0.9, y, 0.22), (0.06,0.14,0.22), STONE2)
        box(f"PewLegB_{sx}_{k}", (sx+0.9, y, 0.22), (0.06,0.14,0.22), STONE2)

# ---- hanging chandelier over nave center ----
bpy.ops.mesh.primitive_torus_add(major_radius=0.95, minor_radius=0.05, major_segments=28, minor_segments=8,
                                 location=(0,0,3.6))
ch = bpy.context.active_object; ch.name="Chandelier"; ch.data.materials.append(GOLD)
cyl("ChandRod", (0,0,4.05), 0.025, 0.8, GOLD, verts=8)
for k in range(10):
    a = k * (2*math.pi/10)
    cx, cy = 0.95*math.cos(a), 0.95*math.sin(a)
    cyl(f"Chand_c{k}", (cx,cy,3.72), 0.02, 0.18, CANDLE, verts=8)
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.018, radius2=0.0, depth=0.08, location=(cx,cy,3.85))
    f = bpy.context.active_object; f.name=f"Chand_f{k}"; f.data.materials.append(FLAME)

# ---- center aisle runner (deep crimson carpet) ----
box("Runner", (0, -0.6, 0.006), (0.85, 3.6, 0.006), mat("RunnerCloth", (0.16,0.02,0.05), 1.0))

os.makedirs(os.path.dirname(OUT), exist_ok=True)
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', export_yup=True)
print("EXPORTED", OUT, os.path.getsize(OUT))
