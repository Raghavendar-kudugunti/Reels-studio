"""Stage 3: script words + Whisper word times -> timeline.json (every beat, word and reveal gets a time).
usage: python -I align.py <plan.json> <whisper.json> <out timeline.json>
Script words keep their spelling (captions show the script, not Whisper's guesses); times come from Whisper.
Unmatched words are interpolated between matched neighbours. Prints a one-line report."""
import sys, json, re, difflib

plan, wh, out = json.load(open(sys.argv[1], encoding="utf-8")), json.load(open(sys.argv[2], encoding="utf-8")), sys.argv[3]
norm = lambda w: re.sub(r"[^a-z0-9%']", "", w.lower())
NUM = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven", "8": "eight", "9": "nine", "10": "ten"}

script = []  # (word, beat index)
for bi, b in enumerate(plan["beats"]):
    script += [(w, bi) for w in b["say"].split()]
hw = [(s, e, w) for seg in wh for s, e, w in seg["w"]]
A = [NUM.get(norm(w), norm(w)) for w, _ in script]
B = [NUM.get(norm(w), norm(w)) for _, _, w in hw]
times = [None] * len(script)
for blk in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
    for k in range(blk.size):
        times[blk.a + k] = list(hw[blk.b + k][:2])
matched = sum(t is not None for t in times)
# interpolate the gaps
known = [i for i, t in enumerate(times) if t]
for i in range(len(times)):
    if times[i] is None:
        lo = max([k for k in known if k < i], default=None); hi = min([k for k in known if k > i], default=None)
        t0 = times[lo][1] if lo is not None else 0.0
        t1 = times[hi][0] if hi is not None else t0 + 0.4 * (i - (lo or 0))
        n0 = lo if lo is not None else -1; n1 = hi if hi is not None else i + 1
        f = (i - n0) / (n1 - n0)
        s = t0 + (t1 - t0) * f
        times[i] = [s, s + max(0.12, (t1 - t0) / (n1 - n0) * 0.8)]

words = []
for (w, bi), (s, e) in zip(script, times):
    keys = {norm(k) for k in plan["beats"][bi].get("keys", [])}
    words.append({"w": w, "s": round(s, 3), "e": round(e, 3), "b": bi, "k": norm(w) in keys})
end = round(words[-1]["e"] + 0.9, 2)

beats = []
for bi, b in enumerate(plan["beats"]):
    bw = [x for x in words if x["b"] == bi]
    t0 = 0.0 if bi == 0 else round(bw[0]["s"] - 0.06, 3)
    beats.append({"t0": t0, "host": b["host"], "scene": b["scene"], "w0": words.index(bw[0]), "w1": words.index(bw[-1])})
for i, b in enumerate(beats):
    b["t1"] = beats[i + 1]["t0"] if i + 1 < len(beats) else end
    bw = words[b["w0"]:b["w1"] + 1]
    sc = b["scene"]
    items = sc.get("items") or sc.get("steps") or sc.get("options") or sc.get("lines") or []
    on, cur = [], b["t0"] + 0.25
    span = (min(b["t1"], bw[-1]["e"]) - b["t0"] - 0.35) / max(1, len(items))
    for j, it in enumerate(items):  # each item's reveal: its 'on' word if spoken, else even spacing
        t = None
        if isinstance(it, dict) and it.get("on"):
            t = next((x["s"] for x in bw if norm(x["w"]) == norm(it["on"]) and x["s"] >= cur - .05), None)
        on.append(round(t if t is not None else b["t0"] + 0.25 + span * j, 3))
        cur = on[-1]
    b["on"] = on

json.dump({"end": end, "fps": 30, "title": plan["title"], "mode": plan["mode"], "theme": plan.get("theme", "classic"), "captions": plan.get("captions", "token"), "words": words, "beats": beats},
          open(out, "w", encoding="utf-8"), indent=0, ensure_ascii=False)
wpm = round(len(words) / (words[-1]["e"] - words[0]["s"]) * 60)
print(json.dumps({"words": len(words), "matched": matched, "end": end, "wpm": wpm}))
