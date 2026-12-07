"""Stage 6: sound effects on the picture's own event times, mixed under the voice, loudness -14 LUFS.
usage: python -I mix.py <timeline.json> <voice.wav> <kit dir> <out prefix>
Cue times come from the same timeline that drives the page, so every effect lands on a visible change.
Writes <prefix>_mix.wav (normalised) and <prefix>_cues.json; prints the measured report."""
import sys, json, subprocess, wave, re
import numpy as np

SR = 48000
tl_p, voice_p, kit, out = sys.argv[1:5]
tl = json.load(open(tl_p, encoding="utf-8"))


def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                        capture_output=True).stdout, np.float32).copy()


cues = []  # (t, sound, align, peak dBFS, cap s)
for i, b in enumerate(tl["beats"]):
    sc, t0, t1, on, d = b["scene"], b["t0"], b["t1"], b["on"], b["t1"] - b["t0"]
    if i:
        cues.append((t0, "swish", "peak", -22, None))
    ty = sc["type"]
    if b["host"] == "full":
        continue
    if ty == "hook":
        cues.append((t0 + .12, "pop_1", "onset", -21, None))
    elif ty == "myth":
        cues += [(t0 + d * .38 + .15, "bad", "onset", -18, None), (t0 + d * .52, "good", "onset", -19, None)]
    elif ty == "stat":
        cues += [(t0 + .15, "type_short", "onset", -27, .9), (t0 + 1.15, "hit", "peak", -17, None)]
    elif ty in ("list", "flow", "icons", "cta"):
        cues += [(t, f"pop_{1 + j % 3}", "onset", -20, None) for j, t in enumerate(on)]
    elif ty == "compare":
        cues += [(t0 + .1, "pop_1", "onset", -20, None), (t0 + d * .38, "pop_2", "onset", -20, None)]
        if sc.get("winner") in ("left", "right"):
            cues.append((t0 + d * .7, "good", "onset", -18, None))
    elif ty == "chat":
        cps = max(30, len(sc["prompt"]) / (d * .35))
        cues += [(t0 + .15, "type_long", "onset", -26, min(1.6, len(sc["prompt"]) / cps)), (t0 + .15 + len(sc["prompt"]) / cps + .45, "pop_2", "onset", -21, None)]
    elif ty == "code":
        cues += [(t, "type_short", "onset", -26, .8) for t, l in zip(on, sc.get("lines", [])) if l.startswith("$")]
        if sc.get("lines"):
            cues.append((on[-1], "good", "onset", -20, None))
    elif ty == "keyword":
        cues += [(t0 + .15, "type_short", "onset", -25, .8)]
    elif ty in ("evidence", "phone"):  # card drops in, highlighter starts while the quote is spoken
        cues += [(t0 + .05, "pop_2", "onset", -19, None)] + ([(t0 + d * .3, "type_short", "onset", -27, .7)] if ty == "evidence" else [(t0 + .1, "slide", "peak", -21, None)])
    elif ty == "counter":
        cues += [(t0 + .2, "type_short", "onset", -26, 1.0), (t0 + 1.3, "hit", "peak", -15, None)]
    elif ty == "strike":
        cues += [(t0 + .05, "pop_1", "onset", -20, None), (t0 + d * .3, "bad", "onset", -16, None), (t0 + d * .55, "hit", "peak", -13, None)]
    elif ty == "waffle":
        cues += [(t0 + .4, "type_long", "onset", -26, 1.3), (t0 + 1.7, "tick_2", "onset", -17, None)]
    elif ty == "title":
        cues += [(t0 + .12, "slide", "peak", -21, None)] + ([(t0 + .55, "pop_2", "onset", -20, None)] if sc.get("pill") else [])
    elif ty == "wheel":
        cues += [(t, f"tick_{1 + j % 2}", "onset", -21, None) for j, t in enumerate(on)]
    elif ty == "stamp":
        cues += [(t0 + .2, "hit", "peak", -13, None)]
    elif ty == "analogy":
        cues += [(t0 + d * .35, "slide", "peak", -21, None), (t0 + d * .5, "latch", "onset", -19, None)]

voice = load(voice_p)
dur = max(len(voice) / SR, tl["end"]) + 0.3
sfx = np.zeros(int(dur * SR), np.float32)
cache, report = {}, []
for t, name, align, peak_db, cap in sorted(cues):
    if name not in cache:
        cache[name] = load(f"{kit}/{name}.wav")
    x = cache[name].copy()
    if cap:
        x = x[:int(cap * SR)]
        f = min(len(x) // 4, int(.04 * SR)); x[-f:] *= np.linspace(1, 0, f, dtype=np.float32)
    peak_db += 4  # first generated reels sat ~20 dB under the voice; the studio target is 8-16
    x *= 10 ** (peak_db / 20) / (np.abs(x).max() + 1e-9)
    start = t - .015 if align == "onset" else t - int(np.argmax(np.abs(x))) / SR
    s = max(0, int(round(start * SR)))
    sfx[s:s + len(x)] += x[:max(0, len(sfx) - s)]
    v = voice[max(0, int((t - .4) * SR)):int((t + .4) * SR)]
    vpk = 20 * np.log10(max(float(np.abs(v).max()) if len(v) else 1e-9, 1e-9))
    if vpk > -40:  # only judge effects that sit under speech
        report.append({"t": round(t, 2), "sound": name, "under_voice_db": round(vpk - peak_db, 1)})

mix = sfx.copy(); mix[:len(voice)] += voice
with wave.open(out + "_sum.wav", "wb") as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes((np.clip(mix * .5, -1, 1) * 32767).astype(np.int16).tobytes())
# loudness to -14 LUFS: measure, apply the gain, then limit only the peaks (-1.5 dBTP); loudnorm's linear mode
# silently fell back to -16 when the true-peak budget was short
def integrated(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
gain = -14 - integrated(out + "_sum.wav")
for _ in range(2):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out + "_sum.wav", "-af",
                    f"volume={gain:.2f}dB:precision=float,alimiter=limit=0.84:attack=1:release=50:level=false",
                    "-ar", str(SR), "-c:a", "pcm_s16le", out + "_mix.wav"], check=True)
    gain += -14 - integrated(out + "_mix.wav")
m2 = subprocess.run(["ffmpeg", "-hide_banner", "-i", out + "_mix.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m2)[-1])
json.dump(report, open(out + "_cues.json", "w"), indent=1)
und = sorted(r["under_voice_db"] for r in report) or [0]
print(json.dumps({"cues": len(report), "lufs": lufs, "sfx_under_voice_median_db": und[len(und) // 2], "sfx_under_voice_min_db": und[0]}))
