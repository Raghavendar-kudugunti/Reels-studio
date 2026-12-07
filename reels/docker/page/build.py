# Builds page/reel.html from reel.src.html: injects Trace's drawing code and the word timings.
# usage: python -I build.py [words.json]
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "reel.src.html"), encoding="utf-8").read()
trace = open(os.path.join(HERE, "..", "..", "cortex-trace", "character", "trace.js"), encoding="utf-8").read()
wp = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "words.json")
words = json.load(open(wp, encoding="utf-8"))
import base64
ap = os.path.join(HERE, "..", "audio", "docker_mix_96k.mp3")
aud = ("data:audio/mpeg;base64," + base64.b64encode(open(ap, "rb").read()).decode()) if os.path.exists(ap) else ""
out = src.replace("/*TRACE*/", trace).replace("/*WORDS*/", "const WORDS=" + json.dumps(words) + ";").replace("/*AUDIO*/", "const AUD=" + json.dumps(aud) + ";")
open(os.path.join(HERE, "reel.html"), "w", encoding="utf-8").write(out)
print("reel.html built:", words.get("status"), len(words["words"]), "words, end", words["end"])
