# Builds page/reel.html from reel.src.html: injects word timings, host stills and the audio mix as data URIs.
# usage: python -I build.py
import json, os, base64
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "reel.src.html"), encoding="utf-8").read()
words = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))
b64 = lambda p, m: f"data:{m};base64," + base64.b64encode(open(p, "rb").read()).decode()
img = {k: b64(os.path.join(HERE, f), "image/jpeg") for k, f in
       [("p0", "host_b_portrait.jpg"), ("p1", "host_p1_card.jpg"), ("p2", "host_p2_catch_crop.jpg")]}
ap = os.path.join(HERE, "..", "audio", "mcp_mix_96k.mp3")
if not os.path.exists(ap): ap = os.path.join(HERE, "..", "audio", "vo_final_96k.mp3")
aud = b64(ap, "audio/mpeg") if os.path.exists(ap) else ""
out = (src.replace("/*WORDS*/", "const WORDS=" + json.dumps(words) + ";")
          .replace("/*IMAGES*/", "const IMG=" + json.dumps(img) + ";")
          .replace("/*AUDIO*/", "const AUD=" + json.dumps(aud) + ";"))
import glob
talk = {n: len(glob.glob(os.path.join(HERE, "talk", n, "f_*.jpg"))) for n in ["hook", "key", "catch", "end"]}
open(os.path.join(HERE, "reel.html"), "w", encoding="utf-8").write(out.replace("/*TALK*/", "const TALK=" + json.dumps(talk) + ";"))
open(os.path.join(HERE, "reel_embed.html"), "w", encoding="utf-8").write(out.replace("/*TALK*/", ""))  # artifact: stills only, no frame files
print("reel.html built:", len(words["words"]), "words, end", words["end"], "audio:", os.path.basename(ap) if aud else "none")
