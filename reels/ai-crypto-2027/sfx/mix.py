# Copy of pipeline/mix.py with this reel's own cue list (studio rule: copy the mixer per reel).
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
def at(scene, word, k=0):  # onset of a spoken word inside a scene (the same helper the page uses)
    b = next(x for x in tl["beats"] if x["scene"]["type"] == scene)
    ws = [w for w in tl["words"][b["w0"]:b["w1"] + 1] if _n(w["w"]) == _n(word)]
    return (ws[k] if k < len(ws) else ws[0])["s"]
bt = lambda scene: next(x for x in tl["beats"] if x["scene"]["type"] == scene)["t0"]
# Cues for ai-crypto-2027: every one sits on a visible event of page/reel.src.html. (t, sound, align, peak dBFS, cap s)
cues = [
    (at("phonezoom", "tells"), "slide", "peak", -19, None),            # push into the phone
    (at("phonezoom", "post-quantum"), "tick_1", "onset", -19, None),     # highlighter starts
    (at("calendar", "until") + .5, "pop_1", "onset", -17, None),         # calendar flips in
    (at("calendar", "ai"), "hit", "peak", -12, None),                    # AI stamp
    (at("labs", "anthropic") - .1, "pop_2", "onset", -17, None),         # statement card drops
    (bt("labsquote"), "pop_3", "onset", -17, None),                      # quote card drops
    (at("labsquote", "separately"), "type_short", "onset", -25, .8),     # highlighter sweep
    (bt("labsmath"), "pop_1", "onset", -18, None),                       # "bug in an app" chip
    (at("labsmath", "bug") + .15, "bad", "onset", -15, None),            # crossed out
    (at("labsmath", "math"), "slide", "peak", -19, None),                # zoom on the line
    (bt("cisa"), "swish", "peak", -17, None),                            # CISA card slides in
    (at("cisaquote", "december"), "latch", "onset", -14, None),          # DEC 2 tile stamps
    (at("cisaquote", "impact"), "type_short", "onset", -25, .9),         # highlight sweep
    (bt("nine"), "pop_2", "onset", -17, None),
    (at("nine", "nine"), "tick_2", "onset", -17, None),                  # counter starts
    (at("nine", "apple"), "pop_1", "onset", -19, None),
    (at("nine", "google"), "pop_2", "onset", -19, None),
    (at("nine", "amazon"), "pop_3", "onset", -19, None),
    (at("nine", "meta"), "pop_1", "onset", -19, None),
    (at("xpost", "posted") - .2, "press", "onset", -13, None),           # hard cut to the post
    (at("deadline", "2029"), "bad", "onset", -15, None),                 # 2029 struck
    (at("deadline", "2027"), "hit", "peak", -11, None),                  # 2027 stamps
    (at("record", "record"), "slide", "peak", -18, None),                # envelope into the vault
    (at("record", "keep"), "tick_1", "onset", -19, None),                # clock starts
    (at("record", "break"), "latch", "onset", -15, None),                # lock opens
    (bt("presenter") - .03, "swish", "peak", -17, None),                 # cut to presenter
    (at("replies", "panic") - .1, "pop_2", "onset", -16, None),          # reply 1
    (at("replies", "sell"), "pop_3", "onset", -16, None),                # reply 2
    (bt("fineprint"), "swish", "peak", -18, None),
    (at("fineprint", "fix"), "good", "onset", -13, None),                # the fix exists
    (bt("waffle"), "type_long", "onset", -24, 1.4),                      # 73 squares fill
    (bt("waffle") + 1.4, "tick_2", "onset", -15, None),                  # 73% lands
    (bt("phoneback"), "slide", "peak", -19, None),                       # phone returns
    (bt("close") - .03, "swish", "peak", -18, None),                     # cut to the close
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
