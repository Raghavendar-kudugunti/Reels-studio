# Aligns the script to the real voice's word timings and writes page/words.json (status RENDERED).
# usage: python -I page/words_from_vo.py   (from reels/docker)
import difflib, json, re
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
script = open("script.txt", encoding="utf-8").read().split()
W = [w for s in json.load(open("audio/check/take1_tight.json")) for w in s["w"]]
sc, tx = [norm(w) for w in script], [norm(w[2]) for w in W]
tx = [t.replace("10", "ten") for t in tx]
m = {}
for op, a, b, c, d in difflib.SequenceMatcher(None, sc, tx, autojunk=False).get_opcodes():
    if op in ("equal", "replace"):
        for k in range(b - a):
            m[a + k] = (min(c + k, d - 1), (d - c) > (b - a) and k == b - a - 1, d)
out = []
for i, w in enumerate(script):
    if i not in m:
        raise SystemExit("unaligned word: " + w)
    j, last, d = m[i]
    e = W[d - 1][1] if last else W[j][1]   # a word Whisper split ("Docker file") ends at its last piece
    out.append(dict(w=w, s=round(W[j][0], 3), e=round(e, 3)))
json.dump(dict(status="RENDERED", file="audio/vo_final.wav", words=out, end=round(W[-1][1] + 0.7, 2)), open("page/words.json", "w"))
print(len(out), "words; end", round(W[-1][1] + 0.7, 2))
