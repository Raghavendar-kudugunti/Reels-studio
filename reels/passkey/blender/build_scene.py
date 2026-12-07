# Builds the "passkey" world in its own scene. Re-runnable: it deletes and rebuilds only the "Passkey" scene.
# Run inside Blender:  exec(open(r"C:/path/to/reels-studio/reels/passkey/blender/build_scene.py").read())
import bpy, math
from mathutils import Vector

SCN = "Passkey"
FONT_UI = "C:/Windows/Fonts/segoeuib.ttf"
FONT_MONO = "C:/Windows/Fonts/consolab.ttf"

# ---------- palette (our own; see storyboard.md "Look tokens") ----------
C = dict(
    ground=(0.004, 0.0045, 0.006), grid=(0.035, 0.04, 0.05),
    ceramic=(0.86, 0.87, 0.89), steel=(0.20, 0.21, 0.24), dark=(0.035, 0.037, 0.045),
    teal=(0.05, 0.75, 0.62), gold=(0.95, 0.66, 0.22), red=(1.0, 0.16, 0.14),
    paper=(0.93, 0.91, 0.86), glass=(0.6, 0.8, 0.9), screen=(0.02, 0.025, 0.035),
)

def lin(c):  # palette values are already ~linear; keep helper for clarity
    return (*c, 1.0)

# ---------- scene ----------
if SCN in bpy.data.scenes:
    old = bpy.data.scenes[SCN]
    for o in list(old.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.scenes.remove(old)
scn = bpy.data.scenes.new(SCN)
bpy.context.window.scene = scn
scn.render.engine = "BLENDER_EEVEE"
scn.render.resolution_x, scn.render.resolution_y = 1080, 1920
scn.render.fps = 30
scn.frame_start, scn.frame_end = 0, 1900
scn.view_settings.view_transform = "AgX"
scn.view_settings.look = "AgX - Punchy" if "AgX - Punchy" in [l.name for l in bpy.types.ColorManagedViewSettings.bl_rna.properties["look"].enum_items] else "None"
try:
    scn.eevee.use_raytracing = True
except Exception:
    pass

world = bpy.data.worlds.new("PK_World")
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.006, 0.007, 0.009, 1)
bg.inputs[1].default_value = 1.0
scn.world = world

col = scn.collection

def link(o):
    col.objects.link(o)
    return o

# ---------- materials ----------
def mat(name, color, metal=0.0, rough=0.4, emit=None, emit_str=0.0, alpha=1.0, transmission=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = lin(color)
    p.inputs["Metallic"].default_value = metal
    p.inputs["Roughness"].default_value = rough
    if transmission:
        p.inputs["Transmission Weight"].default_value = transmission
    if emit:
        p.inputs["Emission Color"].default_value = lin(emit)
        p.inputs["Emission Strength"].default_value = emit_str
    if alpha < 1.0:
        p.inputs["Alpha"].default_value = alpha
        m.surface_render_method = "BLENDED" if hasattr(m, "surface_render_method") else None
    return m

M = dict(
    ceramic=mat("PK_ceramic", C["ceramic"], 0.0, 0.32),
    steel=mat("PK_steel", C["steel"], 1.0, 0.28),
    dark=mat("PK_dark", C["dark"], 0.2, 0.45),
    teal=mat("PK_teal", C["teal"], 0.0, 0.25),
    teal_glow=mat("PK_teal_glow", C["teal"], 0.0, 0.3, C["teal"], 6.0),
    gold=mat("PK_gold", C["gold"], 1.0, 0.18),
    gold_glow=mat("PK_gold_glow", C["gold"], 1.0, 0.2, C["gold"], 3.0),
    red=mat("PK_red", C["red"], 0.0, 0.35),
    red_glow=mat("PK_red_glow", C["red"], 0.0, 0.3, C["red"], 8.0),
    paper=mat("PK_paper", C["paper"], 0.0, 0.7),
    ink=mat("PK_ink", (0.02, 0.02, 0.025), 0.0, 0.6),
    white_txt=mat("PK_white_txt", (0.9, 0.92, 0.95), 0.0, 0.5, (0.9, 0.92, 0.95), 1.5),
    teal_txt=mat("PK_teal_txt", C["teal"], 0.0, 0.5, C["teal"], 4.0),
    red_txt=mat("PK_red_txt", C["red"], 0.0, 0.5, C["red"], 4.0),
    screen=mat("PK_screen", C["screen"], 0.0, 0.08),
    glass=mat("PK_glass", C["glass"], 0.0, 0.03, None, 0, 1.0, 1.0),
)

# ground with a faint grid (procedural)
def ground_mat():
    m = bpy.data.materials.new("PK_ground")
    m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links
    p = N["Principled BSDF"]
    p.inputs["Base Color"].default_value = lin(C["ground"])
    p.inputs["Roughness"].default_value = 0.55
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Object"], sep.inputs[0])
    def line(axis):
        mod = N.new("ShaderNodeMath"); mod.operation = "PINGPONG"; mod.inputs[1].default_value = 0.5
        L.new(sep.outputs[axis], mod.inputs[0])
        lt = N.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = 0.006
        L.new(mod.outputs[0], lt.inputs[0])
        return lt
    mx = N.new("ShaderNodeMath"); mx.operation = "MAXIMUM"
    L.new(line(0).outputs[0], mx.inputs[0]); L.new(line(1).outputs[0], mx.inputs[1])
    mixc = N.new("ShaderNodeMix"); mixc.data_type = "RGBA"
    mixc.inputs[6].default_value = lin(C["ground"]); mixc.inputs[7].default_value = lin(C["grid"])
    L.new(mx.outputs[0], mixc.inputs[0])
    L.new(mixc.outputs[2], p.inputs["Base Color"])
    return m

# ---------- primitive helpers ----------
def rbox(name, size, loc, material, bevel=0.06, segs=4, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.active_object; o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        b = o.modifiers.new("bev", "BEVEL"); b.width = bevel; b.segments = segs; b.limit_method = "ANGLE"
    o.data.materials.append(material)
    bpy.ops.object.shade_smooth() if bevel else None
    if parent: o.parent = parent
    return o

def cyl(name, r, depth, loc, material, rot=(0, 0, 0), verts=64, bevel=0.0, parent=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.active_object; o.name = name
    if bevel:
        b = o.modifiers.new("bev", "BEVEL"); b.width = bevel; b.segments = 3; b.limit_method = "ANGLE"
    o.data.materials.append(material)
    bpy.ops.object.shade_smooth()
    if parent: o.parent = parent
    return o

def torus(name, R, r, loc, material, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot, major_segments=64, minor_segments=16)
    o = bpy.context.active_object; o.name = name
    o.data.materials.append(material)
    bpy.ops.object.shade_smooth()
    if parent: o.parent = parent
    return o

def text(name, body, loc, size, material, font=FONT_UI, rot=(math.pi / 2, 0, 0), align="CENTER", extrude=0.004, parent=None):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = body; cu.size = size; cu.align_x = align; cu.align_y = "CENTER"; cu.extrude = extrude
    try:
        cu.font = bpy.data.fonts.load(font, check_existing=True)
    except Exception:
        pass
    o = bpy.data.objects.new(name, cu)
    o.location = loc; o.rotation_euler = rot
    o.data.materials.append(material)
    link(o)
    if parent: o.parent = parent
    return o

def empty(name, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, None); o.location = loc; link(o); return o

# ---------- ground ----------
bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, 0))
g = bpy.context.active_object; g.name = "PK_Ground"; g.data.materials.append(ground_mat())

# ---------- VAULT (the website) ----------
def vault(prefix, x, y, domain, plate_mat, txt_mat):
    root = empty(prefix + "_root", (x, y, 0))
    body = rbox(prefix + "_body", (1.6, 1.2, 1.9), (0, 0, 0.95), M["ceramic"], 0.08, parent=root)
    rbox(prefix + "_plinth", (1.7, 1.3, 0.08), (0, 0, 0.04), M["dark"], 0.02, parent=root)
    door = empty(prefix + "_door", (0, -0.61, 1.0)); door.parent = root
    cyl(prefix + "_doorRing", 0.56, 0.06, (0, 0, 0), M["steel"], rot=(math.pi / 2, 0, 0), bevel=0.01, parent=door)
    cyl(prefix + "_doorFace", 0.48, 0.08, (0, -0.01, 0), M["dark"], rot=(math.pi / 2, 0, 0), bevel=0.01, parent=door)
    hub = cyl(prefix + "_hub", 0.09, 0.12, (0, -0.06, 0), M["steel"], rot=(math.pi / 2, 0, 0), parent=door)
    for k in range(3):
        a = k * 2 * math.pi / 3
        cyl(prefix + f"_spoke{k}", 0.022, 0.62, (0, -0.1, 0), M["steel"], rot=(0, a, 0), verts=24, parent=door)
    # status light strip
    rbox(prefix + "_strip", (1.2, 0.02, 0.05), (0, -0.605, 1.72), plate_mat, 0.01, parent=root)
    # domain sign on top
    sign = rbox(prefix + "_sign", (1.5, 0.08, 0.36), (0, -0.2, 2.22), M["screen"], 0.03, parent=root)
    text(prefix + "_domain", domain, (0, -0.25, 2.22), 0.2, txt_mat, FONT_UI, parent=root)
    rbox(prefix + "_signPost", (0.06, 0.06, 0.14), (0, -0.2, 1.96), M["steel"], 0.0, parent=root)
    return root

V = vault("V", 1.3, 0, "yourbank.com", M["teal_glow"], M["white_txt"])

# lock rack: pegboard beside the vault where public keys (padlocks) hang
rack = empty("Rack_root", (3.15, 0.1, 0))
rbox("Rack_board", (1.5, 0.06, 1.7), (0, 0, 1.15), M["dark"], 0.02, parent=rack)
text("Rack_label", "PUBLIC KEYS", (0, -0.05, 2.12), 0.11, M["white_txt"], FONT_MONO, parent=rack)

# ---------- PADLOCK (public key) ----------
def padlock(name, loc, material, scale=1.0, parent=None):
    root = empty(name, loc); root.scale = (scale, scale, scale)
    if parent: root.parent = parent
    rbox(name + "_body", (0.34, 0.14, 0.28), (0, 0, 0), material, 0.05, parent=root)
    sh = torus(name + "_shackle", 0.11, 0.026, (0, 0, 0.14), M["steel"], rot=(math.pi / 2, 0, 0), parent=root)
    # keyhole
    cyl(name + "_hole", 0.03, 0.02, (0, -0.07, 0.02), M["dark"], rot=(math.pi / 2, 0, 0), verts=24, parent=root)
    rbox(name + "_slot", (0.02, 0.02, 0.07), (0, -0.07, -0.03), M["dark"], 0.0, parent=root)
    return root

for i in range(3):
    for j in range(3):
        if (i, j) == (2, 2):
            continue  # the empty peg the new public key hangs on
        padlock(f"RackLock_{i}{j}", (-0.45 + 0.45 * j, -0.12, 1.65 - 0.48 * i), M["teal"], 0.9, parent=rack)

# ---------- PHONE (holds the private key) ----------
ph = empty("Phone_root", (-1.6, -0.6, 0))
rbox("Phone_dock", (1.0, 0.7, 0.12), (0, 0.1, 0.06), M["dark"], 0.04, parent=ph)
phone = empty("Phone", (0, 0, 0.9)); phone.parent = ph
rbox("Phone_body", (0.82, 0.09, 1.62), (0, 0, 0), M["dark"], 0.1, 6, parent=phone)
scr = rbox("Phone_screen", (0.74, 0.01, 1.52), (0, -0.046, 0), M["screen"], 0.08, 6, parent=phone)
rbox("Phone_island", (0.2, 0.012, 0.05), (0, -0.052, 0.69), M["dark"], 0.02, parent=phone)
# secure chip window on the screen (where the private key lives)
rbox("Chip_frame", (0.5, 0.012, 0.5), (0, -0.054, 0.08), M["steel"], 0.04, parent=phone)
rbox("Chip_well", (0.44, 0.014, 0.44), (0, -0.056, 0.08), M["screen"], 0.03, parent=phone)
text("Chip_label", "PRIVATE KEY · STAYS HERE", (0, -0.066, -0.27), 0.045, M["gold_glow"], FONT_MONO, parent=phone)
text("Phone_title", "Sign in", (0, -0.066, 0.52), 0.08, M["white_txt"], FONT_UI, parent=phone)

# ---------- GOLD KEY (private key) ----------
key = empty("Key", (0, -0.07, 0.08)); key.parent = phone
key.rotation_euler = (0, math.radians(45), 0)  # key lies along local X (bow left)
torus("Key_bow", 0.085, 0.024, (-0.12, 0, 0), M["gold"], rot=(math.pi / 2, 0, 0), parent=key)
cyl("Key_shaft", 0.018, 0.26, (0.06, 0, 0), M["gold"], rot=(0, math.pi / 2, 0), verts=24, parent=key)
for k, (dx, h) in enumerate([(0.12, 0.05), (0.16, 0.035), (0.185, 0.06)]):
    rbox(f"Key_tooth{k}", (0.022, 0.03, h), (dx, 0, -h / 2 - 0.012), M["gold"], 0.004, parent=key)
key.rotation_euler = (0, math.radians(45), 0)
key.scale = (1.25, 1.25, 1.25)

# ---------- PASSWORD slips (the old way) ----------
pw = empty("PW_root", (1.3, -0.9, 0))
for k in range(6):
    s = rbox(f"PW_slip{k}", (0.34, 0.004, 0.12), (-0.5 + 0.2 * k, -0.2 - 0.05 * k, 0.4 + 0.25 * (k % 3)), M["paper"], 0.0, parent=pw)
    s.rotation_euler = (math.radians(10 * k), math.radians(25 * k - 40), math.radians(15 * k))
    t = text(f"PW_txt{k}", ["s3cr3t!", "x9#Lq2", "hunter2", "a8f3e1..", "pa$$w0rd", "7d9c0b.."][k], (0, -0.004, 0), 0.05, M["red_txt"], FONT_MONO, parent=s)
    t.rotation_euler = (math.pi / 2, 0, 0)

# ---------- CHALLENGE coin ----------
coin = empty("Coin", (-0.1, -0.7, 2.6))
cyl("Coin_disc", 0.16, 0.03, (0, 0, 0), M["steel"], rot=(math.pi / 2, 0, 0), verts=64, bevel=0.006, parent=coin)
text("Coin_num", "7F3A\n91C2", (0, -0.02, 0), 0.07, M["white_txt"], FONT_MONO, parent=coin)
seal = cyl("Coin_seal", 0.07, 0.012, (0.08, -0.025, -0.06), M["gold_glow"], rot=(math.pi / 2, 0, 0), verts=32, parent=coin)
seal.hide_render = True; seal.hide_viewport = True

# ---------- TUBE between phone and vault ----------
cu = bpy.data.curves.new("Tube", "CURVE"); cu.dimensions = "3D"
sp = cu.splines.new("BEZIER"); sp.bezier_points.add(2)
pts = [(-1.6, -0.55, 1.75), (-0.2, -0.55, 3.0), (1.3, -0.55, 2.45)]
for bp, p in zip(sp.bezier_points, pts):
    bp.co = p; bp.handle_left_type = bp.handle_right_type = "AUTO"
cu.bevel_depth = 0.07; cu.bevel_resolution = 6
tube = bpy.data.objects.new("Tube", cu); tube.data.materials.append(M["glass"]); link(tube)
cu2 = cu.copy(); cu2.bevel_depth = 0.012
core = bpy.data.objects.new("Tube_core", cu2); core.data.materials.clear(); core.data.materials.append(M["teal_glow"]); link(core)

# ---------- FAKE vault (phishing) ----------
F = vault("F", -5.2, 0.4, "y0urbank.com", M["red_glow"], M["red_txt"])

# ---------- row of other sites (one key pair each) ----------
for k, d in enumerate(["mail.com", "shop.com", "game.net", "work.io"]):
    vault(f"R{k}", 1.3 + 2.4 * (k + 1), 3.0 + 1.5 * k, d, M["teal_glow"], M["white_txt"])

# ---------- lights ----------
def area(name, loc, rot, power, size, color=(1, 1, 1)):
    l = bpy.data.lights.new(name, "AREA"); l.energy = power; l.size = size; l.color = color
    o = bpy.data.objects.new(name, l); o.location = loc; o.rotation_euler = rot; link(o); return o
area("Key_light", (-2.5, -5, 7), (math.radians(40), 0, math.radians(-20)), 1500, 5)
area("Rim_light", (4, 5, 5), (math.radians(-50), 0, math.radians(150)), 900, 4, (0.7, 0.9, 1.0))
area("Top_soft", (0, 0, 9), (0, 0, 0), 600, 10)

# ---------- camera ----------
cd = bpy.data.cameras.new("PK_Cam"); cd.lens = 40; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36
cam = bpy.data.objects.new("PK_Cam", cd); link(cam); scn.camera = cam
cd.dof.use_dof = True; cd.dof.aperture_fstop = 4.0
tgt = empty("Cam_target", (0, 0, 1.2))
cd.dof.focus_object = tgt
tr = cam.constraints.new("TRACK_TO"); tr.target = tgt; tr.track_axis = "TRACK_NEGATIVE_Z"; tr.up_axis = "UP_Y"
cam.location = (0, -8, 3)

exec(open(r"C:/path/to/reels-studio/reels/passkey/blender/build_extras.py").read())
result = {"objects": len(scn.objects)}
