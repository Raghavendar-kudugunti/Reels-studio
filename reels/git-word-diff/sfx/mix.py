# Copy of pipeline/mix.py with this reel's own cue list.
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


import re as _re
_n = lambda s: _re.sub(r"[^a-z0-9]", "", s.lower())
def at(word, k=0, end=False):
    ws = [w for w in tl["words"] if _n(w["w"]) == _n(word)]
    w = ws[k] if k < len(ws) else ws[-1]
    return w["e"] if end else w["s"]
# git-word-diff cues: each on a visible change of page/reel.src.html; nothing during the puzzle pause. (t, sound, align, dB, cap)
cues = [
    (at("all"), "tick_1", "onset", -22, None),                 # red underline under "all"
    (at("active"), "tick_2", "onset", -22, None),              # green underline under "active"
    (at("next") + .2, "type_long", "onset", -28, 1.6),         # command types into the pill
    (at("collapse") - .05, "slide", "peak", -20, None),        # the two lines slide together
    (at("collapse") + .55, "latch", "onset", -18, None),       # ...and click into one
    (at("who", 1), "good", "onset", -20, None),                # green tick under {+active+}
    (tl["words"][-1]["e"] + .15, "pop_2", "onset", -21, None), # the command takes the stage
]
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
