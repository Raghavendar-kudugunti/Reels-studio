"""Inject the timeline into reel.src.html -> reel.html.  usage: python -I build.py [timeline.json]  (default ../timeline.json)"""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
tl = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "timeline.json")
src = open(os.path.join(here, "reel.src.html"), encoding="utf-8").read()
open(os.path.join(here, "reel.html"), "w", encoding="utf-8").write(src.replace("/*DATA*/", "const TL = " + open(tl, encoding="utf-8").read() + ";"))
print("built from", os.path.basename(tl))
