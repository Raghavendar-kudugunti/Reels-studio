"""Stage 5: inject the timeline (and presenter frame list) into a copy of template/reel.html.
usage: python -I build_page.py <timeline.json> <page dir>     -> <page dir>/reel.html"""
import sys, os, json

HERE = os.path.dirname(os.path.abspath(__file__))
tl, page = sys.argv[1], sys.argv[2]
host_p = os.path.join(page, "host.json")
host = open(host_p, encoding="utf-8").read() if os.path.exists(host_p) else "{}"
src = open(os.path.join(HERE, "template", "reel.html"), encoding="utf-8").read()
vis_p = os.path.join(page, "visuals", "visuals.json")  # evidence captures (pipeline/capture.mjs)
vis = open(vis_p, encoding="utf-8").read() if os.path.exists(vis_p) else "{}"
data = f"const TL = {open(tl, encoding='utf-8').read()};\nconst HOST = {host};\nconst VIS = {vis};"
open(os.path.join(page, "reel.html"), "w", encoding="utf-8").write(src.replace("/*DATA*/", data))
print(json.dumps({"page": os.path.join(page, "reel.html")}))
