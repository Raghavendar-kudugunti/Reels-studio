# Rebuild the scene, then render one still per shot to reels/passkey/stills/<id>.png
import bpy, os
exec(open(r"C:/path/to/reels-studio/reels/passkey/blender/build_scene.py").read())
exec(open(r"C:/path/to/reels-studio/reels/passkey/blender/state.py").read())
OUT = r"C:/path/to/reels-studio/reels/passkey/stills"
PCT = globals().get("STILL_PCT", 25)
ONLY = globals().get("ONLY", None)
FRAC = 0.7
scn = bpy.context.scene
scn.render.resolution_percentage = PCT
scn.eevee.taa_render_samples = 32
prep()
DEF = capture_defaults()
done = []
for i, sh in enumerate(SHOTS):
    if ONLY and sh["id"] not in ONLY:
        continue
    reset(DEF); prep()
    for name, props in cumulative(i).items():
        apply_props(name, props, 1.0)
    for name, props in sh["st"].items():
        apply_props(name, props, FRAC)
    set_camera(sh["cam"])
    scn.render.filepath = os.path.join(OUT, sh["id"] + ".png")
    bpy.ops.render.render(write_still=True)
    done.append(sh["id"])
result = {"rendered": done}
