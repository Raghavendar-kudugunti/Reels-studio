# Extra props and states, executed at the end of build_scene.py (shares its helpers).
import bpy, math

HIDE = (0.001, 0.001, 0.001)
Vr = bpy.data.objects["V_root"]

# ---- drawer of scrambled passwords inside the vault (closed: front flush with the body) ----
drawer = empty("V_drawer", (0, -0.36, 0.26)); drawer.parent = Vr
rbox("V_drawerBox", (0.9, 0.5, 0.2), (0, 0, 0), M["steel"], 0.02, parent=drawer)
rbox("V_drawerFront", (0.96, 0.03, 0.24), (0, -0.25, 0), M["ceramic"], 0.015, parent=drawer)
text("V_drawerLbl", "PASSWORDS", (0, -0.27, 0), 0.06, M["ink"], FONT_MONO, parent=drawer)
for k in range(5):
    c = rbox(f"V_card{k}", (0.7, 0.006, 0.16), (0, 0.15 - 0.07 * k, 0.12), M["paper"], 0.0, parent=drawer)
    t = text(f"V_cardTxt{k}", ["a8f3e19c..", "7d9c0b42..", "e41f77a0..", "0b9d3c18..", "c2a6f5e1.."][k],
             (0, -0.005, 0.02), 0.045, M["red_txt"], FONT_MONO, parent=c)

# ---- flying password slips: reuse PW_slip*, hash text + plain text pair, hidden at start ----
plains = ["s3cr3t!", "hunter2", "Summer24", "pa$$w0rd", "qwerty1", "dragon99"]
hashes = ["a8f3e19c..", "7d9c0b42..", "e41f77a0..", "0b9d3c18..", "c2a6f5e1..", "5fe0a9d3.."]
pwr = bpy.data.objects["PW_root"]
pwr.location = (0, 0, 0)
for k in range(6):
    s = bpy.data.objects[f"PW_slip{k}"]
    s.location = (0, 0.4, 0.3); s.rotation_euler = (0, 0, 0); s.scale = HIDE
    old = bpy.data.objects[f"PW_txt{k}"]; old.data.body = hashes[k]
    t = text(f"PW_plain{k}", plains[k], (0, -0.006, 0), 0.06, M["red_txt"], FONT_MONO, parent=s)
    t.rotation_euler = (math.pi / 2, 0, 0); t.scale = HIDE

# ---- the hacker's claw (comes in from above) ----
claw = empty("Claw", (1.3, -1.4, 5.5))
cyl("Claw_arm", 0.05, 2.4, (0, 0, 1.2), M["red"], verts=24, parent=claw)
cyl("Claw_joint", 0.1, 0.12, (0, 0, 0), M["dark"], rot=(math.pi / 2, 0, 0), verts=32, parent=claw)
for sgn in (-1, 1):
    f = rbox(f"Claw_f{sgn}", (0.04, 0.06, 0.32), (0.09 * sgn, 0, -0.17), M["red_glow"], 0.01, parent=claw)
    f.rotation_euler = (0, math.radians(-14 * sgn), 0)

# ---- alarm strip material swap target is V_strip (teal_glow <-> red_glow) ----

# ---- phone screen UI states ----
phone = bpy.data.objects["Phone"]
bpy.data.objects["Phone_title"].data.body = "yourbank.com"
btn = rbox("Phone_btn", (0.56, 0.012, 0.13), (0, -0.058, -0.5), M["teal_glow"], 0.05, parent=phone)
text("Phone_btnTxt", "Use a passkey", (0, -0.07, -0.5), 0.055, M["ink"], FONT_UI, parent=phone)
scan = empty("Scan", (0, -0.07, 0.08)); scan.parent = phone; scan.scale = HIDE
torus("Scan_ring", 0.27, 0.012, (0, 0, 0), M["teal_glow"], rot=(math.pi / 2, 0, 0), parent=scan)
torus("Scan_face", 0.13, 0.01, (0, 0, 0), M["white_txt"], rot=(math.pi / 2, 0, 0), parent=scan)
for sx in (-0.045, 0.045):
    cyl(f"Scan_eye{sx}", 0.014, 0.01, (sx, 0, 0.03), M["white_txt"], rot=(math.pi / 2, 0, 0), verts=16, parent=scan)
text("Scan_lbl", "FACE CHECK · ON THIS PHONE", (0, -0.005, 0.33), 0.04, M["teal_txt"], FONT_MONO, parent=scan)
# glass lid over the chip (closed = visible)
lid = rbox("Chip_lid", (0.46, 0.01, 0.46), (0, -0.085, 0.08), M["glass"], 0.03, parent=phone)

# ---- key tag with its site address ----
key = bpy.data.objects["Key"]
tag = rbox("Key_tag", (0.17, 0.008, 0.06), (0, -0.012, -0.14), M["ceramic"], 0.01, parent=key)
tag.rotation_euler = (0, math.radians(-45), 0)
tt = text("Key_tagTxt", "yourbank.com", (0, -0.006, 0), 0.026, M["ink"], FONT_MONO, parent=tag)

# ---- the seed that splits into two keys ----
seed = bpy.ops.mesh.primitive_uv_sphere_add(radius=0.08, location=(0, -0.09, 0.08))
seed = bpy.context.active_object; seed.name = "Seed"; seed.data.materials.append(M["teal_glow"]); seed.parent = phone
seed.scale = HIDE; bpy.ops.object.shade_smooth()

# ---- the travelling public key (padlock) ----
pub = padlock("PubLock", (-1.6, -0.75, 1.0), M["teal_glow"], 0.9)
pub.scale = HIDE

# ---- challenge coin: starts hidden at the vault end of the tube ----
coin = bpy.data.objects["Coin"]; coin.location = (1.3, -0.55, 2.45); coin.scale = HIDE

# ---- fake site: red tube and red coin ----
cu = bpy.data.curves.new("FTube", "CURVE"); cu.dimensions = "3D"
sp = cu.splines.new("BEZIER"); sp.bezier_points.add(2)
for bp, p in zip(sp.bezier_points, [(-5.2, -0.15, 2.45), (-3.4, -0.55, 3.2), (-1.6, -0.55, 1.75)]):
    bp.co = p; bp.handle_left_type = bp.handle_right_type = "AUTO"
cu.bevel_depth = 0.07; cu.bevel_resolution = 6
ft = bpy.data.objects.new("FTube", cu); ft.data.materials.append(M["glass"]); link(ft)
cu2 = cu.copy(); cu2.bevel_depth = 0.012
fc = bpy.data.objects.new("FTube_core", cu2); fc.data.materials.append(M["red_glow"]); link(fc)
fcoin = empty("FCoin", (-5.2, -0.15, 2.45)); fcoin.scale = HIDE
cyl("FCoin_disc", 0.16, 0.03, (0, 0, 0), M["red"], rot=(math.pi / 2, 0, 0), verts=64, bevel=0.006, parent=fcoin)
text("FCoin_num", "C0DE\n6B1E", (0, -0.02, 0), 0.07, M["white_txt"], FONT_MONO, parent=fcoin)

# ---- red X (myth / refused) ----
xm = empty("XMark", (-1.6, -0.8, 1.0)); xm.scale = HIDE
for a in (45, -45):
    b = rbox(f"XMark_{a}", (0.07, 0.03, 0.7), (0, 0, 0), M["red_glow"], 0.01, parent=xm)
    b.rotation_euler = (0, math.radians(a), 0)

# ---- floating mono labels (Zedan-style grammar, our own type) ----
def label(name, body, loc, mat_=None, size=0.09):
    o = text(name, body, loc, size, mat_ or M["white_txt"], FONT_MONO)
    o.scale = HIDE
    return o
label("L_scrambled", "SCRAMBLED COPY", (1.3, -1.0, 0.62))
label("L_breach", "BREACH", (1.3, -1.2, 2.1), M["red_txt"], 0.16)
label("L_two", "1 PASSKEY = 2 KEYS", (-1.6, -0.9, 2.0), M["teal_txt"], 0.08)
label("L_lockOnly", "A LOCK. NOT A KEY.", (3.15, -0.4, 0.2), M["red_txt"], 0.11)
label("L_challenge", "CHALLENGE · USED ONCE", (-0.2, -0.7, 3.35), M["white_txt"], 0.13)
label("L_sig", "SIGNATURE ONLY", (-0.2, -0.7, 3.35), M["teal_txt"], 0.13)
label("L_nosecret", "NO SECRET ON THE WIRE", (-0.2, -0.7, 3.55), M["teal_txt"], 0.2)
label("L_nokey", "NO KEY FOR y0urbank.com", (-1.6, -0.9, 2.05), M["red_txt"], 0.075)
label("L_match", "MATCH", (3.15, -0.45, 2.45), M["teal_txt"], 0.16)

# inner light behind the vault door (seen when it opens)
cyl("V_inner", 0.5, 0.004, (0, -0.602, 1.0), M["teal_glow"], rot=(math.pi / 2, 0, 0), parent=Vr)
# fake tube hidden until the phishing beat
for n in ("FTube", "FTube_core"):
    bpy.data.objects[n].scale = HIDE
