# Re-times shots.py to the real voice: aligns the script to the transcript, then each shot starts on the onset
# of its first VO word. Writes blender/timing.json (read by shots.py) and storyboard/words.json (caption words).
# usage: python -I retime.py   (from reels/passkey/storyboard)
import difflib, importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__)); REEL = os.path.dirname(HERE)
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())

script = open(os.path.join(REEL, "script.txt"), encoding="utf-8").read().split()
W = [w for s in json.load(open(os.path.join(REEL, "audio", "vo_final_words.json"))) for w in s["w"]]
tx = [norm(w[2]) for w in W]
sc = [norm(w) for w in script]
# script word index -> transcript word index (equal and replace blocks; "look-alike" splits are handled by replace)
m = {}
for op, a, b, c, d in difflib.SequenceMatcher(None, sc, tx, autojunk=False).get_opcodes():
    if op in ("equal", "replace"):
        for k in range(b - a):
            m[a + k] = min(c + k, d - 1) if d > c else None
words = []
for i, w in enumerate(script):
    j = m.get(i)
    if j is None:
        continue
    words.append(dict(w=w, s=round(W[j][0], 3), e=round(W[j][1], 3)))

spec = importlib.util.spec_from_file_location("shots", os.path.join(REEL, "blender", "shots.py"))
shots = importlib.util.module_from_spec(spec); spec.loader.exec_module(shots)
timing, pos = {}, 0
for sh in shots.SHOTS:
    first = [norm(x) for x in sh["vo"].replace("**", "").split()][:3]
    for i in range(pos, len(script) - 2):
        if [norm(x) for x in script[i:i + 3]][:len(first)] == first:
            pos = i
            break
    else:
        raise SystemExit(f"cannot place {sh['id']}")
    j = m.get(pos)  # transcript index of the shot's first word
    timing[sh["id"]] = round(max(0.0, W[j][0] - 0.06), 3) if sh["id"] != "S01" else 0.0
    pos += 1
end = round(W[-1][1] + 0.6, 2)
json.dump(dict(t=timing, end=end), open(os.path.join(REEL, "blender", "timing.json"), "w"), indent=1)
json.dump(words, open(os.path.join(HERE, "words.json"), "w"))
print(json.dumps(timing)); print("end", end, "| words", len(words))
