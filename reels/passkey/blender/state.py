# Applies shots.py states to the built scene. Shared by render_stills.py and animate.py.
import bpy, math, importlib.util
spec = importlib.util.spec_from_file_location("shots", r"C:/path/to/reels-studio/reels/passkey/blender/shots.py")
shots = importlib.util.module_from_spec(spec); spec.loader.exec_module(shots)
SHOTS = shots.SHOTS

def resolve(val, frac):
    if not isinstance(val, list):
        return val
    if frac <= val[0][0]:
        return val[0][1]
    for (f0, v0), (f1, v1) in zip(val, val[1:]):
        if f0 <= frac <= f1:
            u = (frac - f0) / (f1 - f0) if f1 > f0 else 1
            u = u * u * (3 - 2 * u)  # smoothstep
            if isinstance(v0, tuple):
                return tuple(a + (b - a) * u for a, b in zip(v0, v1))
            return v0 + (v1 - v0) * u
    return val[-1][1]

def apply_props(name, props, frac):
    o = bpy.data.objects[name]
    for k, v in props.items():
        v = resolve(v, frac)
        if k == "loc": o.location = v
        elif k == "rot": o.rotation_euler = v
        elif k == "s": o.scale = (v, v, v)
        elif k == "mat": o.material_slots[0].material = bpy.data.materials[v]
        elif k == "body": o.data.body = v

def prep():
    seal = bpy.data.objects["Coin_seal"]; seal.hide_render = False; seal.hide_viewport = False; seal.scale = (0.001,) * 3

def cumulative(i):
    """State dict after shots 0..i-1 fully played (frac 1)."""
    st = {}
    for sh in SHOTS[:i]:
        for name, props in sh["st"].items():
            st.setdefault(name, {}).update(props)
    return st

def set_camera(c):
    scn = bpy.context.scene
    cam = scn.objects["PK_Cam"]; tgt = scn.objects["Cam_target"]
    if "obj" in c:
        bpy.context.view_layer.update()
        p = bpy.data.objects[c["obj"]].matrix_world.translation
        c = dict(loc=(p.x, p.y - c["dist"], p.z + 0.08), tgt=(p.x, p.y, p.z + c.get("lift", 0)), lens=c["lens"])
    cam.location = c["loc"]; tgt.location = c["tgt"]; cam.data.lens = c["lens"]
    cam.data.dof.focus_object = None
    import mathutils
    cam.data.dof.focus_distance = (mathutils.Vector(c["loc"]) - mathutils.Vector(c["tgt"])).length

def capture_defaults():
    d = {}
    for sh in SHOTS:
        for name in sh["st"]:
            o = bpy.data.objects[name]
            d[name] = dict(loc=tuple(o.location), rot=tuple(o.rotation_euler), sc=tuple(o.scale),
                           mat=o.material_slots[0].material.name if o.material_slots else None,
                           body=o.data.body if o.type == "FONT" else None)
    return d

def reset(d):
    for name, v in d.items():
        o = bpy.data.objects[name]
        o.location = v["loc"]; o.rotation_euler = v["rot"]; o.scale = v["sc"]
        if v["mat"]: o.material_slots[0].material = bpy.data.materials[v["mat"]]
        if v["body"] is not None: o.data.body = v["body"]
