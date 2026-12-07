"""Stage 8 check: does the finished video still say every scripted word? (transcript of the render vs the script)
usage: python -I check.py <script.txt> <whisper.json>   -> {"script_words", "heard_ratio", "missing"}"""
import sys, json, re, difflib
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def say(n):  # 0-999 as words, so "25%" and "twenty five percent" compare equal
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("" if n % 10 == 0 else ONES[n % 10])
    return ONES[n // 100] + "hundred" + ("" if n % 100 == 0 else say(n % 100))
def toks(text):
    out = []
    for w in text.split():
        w = w.lower().replace("%", " percent").replace("-", " ")
        for x in w.split():
            x = re.sub(r"[^a-z0-9']", "", x)
            if x.isdigit() and len(x) <= 3: x = say(x)
            if x: out.append(x)
    return "".join(out)
norm = lambda w: w
# compare as letter streams (word splits like "twenty five" / "twentyfive" don't count as misses), report in words
a = list(toks(open(sys.argv[1], encoding="utf-8").read()))
b = list(toks(" ".join(w for seg in json.load(open(sys.argv[2], encoding="utf-8")) for _, _, w in seg["w"])))
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
hit = sum(x.size for x in sm.get_matching_blocks())
miss = ["".join(a[i1:i2]) for op, i1, i2, _, _ in sm.get_opcodes() if op in ("delete", "replace") and i2 - i1 > 2]
words = len(open(sys.argv[1], encoding="utf-8").read().split())
print(json.dumps({"script_words": words, "heard_ratio": round(hit / max(1, len(a)), 3), "missing": miss[:12]}))
