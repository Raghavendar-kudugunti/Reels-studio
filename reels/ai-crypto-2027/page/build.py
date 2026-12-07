"""Inject timeline, presenter frame list and screenshot line boxes into reel.src.html -> reel.html.
usage: python -I build.py   (run in page/)"""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
rd = lambda p: open(os.path.join(here, p), encoding="utf-8").read()
host = rd("host.json") if os.path.exists(os.path.join(here, "host.json")) else "{}"
data = f"const TL = {rd('../timeline.json')};\nconst HOST = {host};\nconst LINES = {rd('../visuals/lines.json')};"
open(os.path.join(here, "reel.html"), "w", encoding="utf-8").write(rd("reel.src.html").replace("/*DATA*/", data))
print("built reel.html")
