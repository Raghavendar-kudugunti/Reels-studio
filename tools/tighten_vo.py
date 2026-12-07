"""Tighten a voice-over: shrink silent gaps between words, keep dramatic ones, remap word times.
usage: python tighten_vo.py in.mp3 words.json out_prefix
KEEP env var (JSON {word: seconds}) keeps a longer pause before dramatic words; default is Next-Word's set."""
import sys, os, json, subprocess, wave, numpy as np
SR = 48000
src, wj, out = sys.argv[1], sys.argv[2], sys.argv[3]
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32).copy()
W = [w for s in json.load(open(wj)) for w in s["w"]]
KEEP_BEFORE = json.loads(os.environ.get("KEEP", '{"banana": 0.45, "describe": 0.45, "check": 0.45}'))
TARGET, THR, MARGIN, FADE = .22, .30, .10, int(.012 * SR)

def rms_db(x):
    return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)

cuts = []  # (start_s, end_s) removed
for i in range(len(W) - 1):
    e, b = W[i][1], W[i + 1][0]
    nxt = W[i + 1][2].strip().strip('",.?!…').lower()
    tgt = KEEP_BEFORE.get(nxt, TARGET)
    if b - e <= max(THR, tgt + .05):
        continue
    # find where the word's tail really fades (whisper ends run early) and where the next onset really starts
    hop = int(.01 * SR)
    fr = lambda t: rms_db(a[int(t * SR):int(t * SR) + hop])
    t = e
    # walk through the trailing consonant; a stop closure (the silent "t" in "catch") is not the end:
    # the word ends only when the next 150 ms stay quiet
    while t < b and max(fr(t + k * .01) for k in range(15)) > -42:
        t += .01
    c0 = t + .07
    t = b
    while t > c0 and fr(t - .01) > -30:  # walk back through the onset (breaths below -30 may be cut)
        t -= .01
    c1 = t - .06
    if c1 - c0 < .05:
        continue
    seg = a[int(c0 * SR):int(c1 * SR)]
    if rms_db(seg) > -28:  # not a pause: leave it
        continue
    keep = (c0 - e) + (b - c1)  # pause already kept on both sides
    remove = min(c1 - c0, (b - e) - max(tgt, keep))
    if remove > .03:
        mid = (c0 + c1) / 2
        cuts.append((mid - remove / 2, mid + remove / 2))

# rebuild audio with short fades at every join
parts, last = [], 0.0
for r0, r1 in cuts:
    parts.append(a[int(last * SR):int(r0 * SR)].copy())
    last = r1
parts.append(a[int(last * SR):].copy())
ramp = np.linspace(0, 1, FADE, dtype=np.float32)
for k, p in enumerate(parts):
    if len(p) > 2 * FADE:
        if k > 0: p[:FADE] *= ramp
        if k < len(parts) - 1: p[-FADE:] *= ramp[::-1]
y = np.concatenate(parts)
with wave.open(out + "_raw.wav", "wb") as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
m = subprocess.run(["ffmpeg", "-i", out + "_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                    "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
two = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
       f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out + "_raw.wav", "-af", two, "-ar", str(SR), out + ".wav"], check=True)

def remap(t):
    sh = 0.0
    for r0, r1 in cuts:
        if t >= r1: sh += r1 - r0
        elif t > r0: sh += t - r0
    return round(t - sh, 3)

words = [{"id": f"w{i}", "text": w[2].strip(), "start": remap(w[0]), "end": remap(w[1])} for i, w in enumerate(W)]
json.dump(words, open(out + "_words.json", "w"), indent=0)
print(f"cuts {len(cuts)}, removed {sum(r1 - r0 for r0, r1 in cuts):.1f}s, new length {len(y) / SR:.2f}s, "
      f"speech end {words[-1]['end']}s, wpm {len(words) / words[-1]['end'] * 60:.0f}")
