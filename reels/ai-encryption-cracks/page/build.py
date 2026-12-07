"""Inject the timeline into reel.src.html -> reel.html.  usage: python -I build.py"""
import os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "reel.src.html"), encoding="utf-8").read()
open(os.path.join(here, "reel.html"), "w", encoding="utf-8").write(src.replace("/*DATA*/", "const TL = " + open(os.path.join(here, "..", "timeline.json"), encoding="utf-8").read() + ";"))
print("built")
