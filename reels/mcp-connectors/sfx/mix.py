# MCP connectors reel mixer (copy of tools/mix_sfx.py): cue times come from page/cues.json, the same cues that drive the picture.
# Lessons: never scale the whole mix to stop overshoot (it dropped the voice to -16 LUFS); limit only the peaks.
#          Compare each effect with the voice over +-0.4 s, not +-0.1 s. Re-transcribe the mix: no word may be lost.
"""Place earshot effects on the voice-over's word onsets and mix.
Each cue: (time s, file, align, peak dBFS, length cap s or None, frame/why)
align: 'onset' starts the file 15 ms before the cue, 'peak' lands the file's loudest moment on the cue,
'end' lands the file's peak (a riser's climax) on the cue.
usage: python mix.py <voice.wav> <kit dir> <out prefix>"""
import sys, json, subprocess, wave, numpy as np

SR = 48000
voice_p, kit, out = sys.argv[1], sys.argv[2], sys.argv[3]

_C = json.load(open(__file__.rsplit("sfx", 1)[0] + "page/cues.json"))["cue"]
c = lambda k: _C[k]
CUES = [
    (0.10, "pop_1", "onset", -20, None, "title words pop"),
    (c("just") + .05, "bad", "onset", -18, None, "red underline on 'no access'"),
    (c("unless") - .03, "swish", "peak", -22, None, "hard cut to full-frame host"),
    (c("key"), "tick_1", "onset", -20, None, "glint on the card"),
    (c("thatkey") + .2, "swish", "peak", -20, None, "card flies out of her hand"),
    (c("connector") + .2, "latch", "onset", -16, None, "card flips to CONNECTOR"),
    (c("built") + .3, "slide", "peak", -21, None, "stripe draws"),
    (c("mcp"), "press", "onset", -14, None, "MCP notches light"),
    (c("changes") + .3, "slide", "peak", -20, None, "corridor rolls in"),
    (c("without") + .35, "pop_1", "onset", -19, None, "trip 1"),
    (c("ask"), "pop_2", "onset", -19, None, "trip 2"),
    (c("paste"), "pop_3", "onset", -19, None, "trip 3"),
    (c("paste") + .45, "bad", "onset", -16, None, "3 TRIPS stamp"),
    (c("gmail") + 1.1, "good", "onset", -16, None, "Gmail connected"),
    (c("find"), "type_long", "onset", -25, 1.5, "prompt typing"),
    (c("searches"), "tick_1", "onset", -20, None, "search step outlined"),
    (c("reads"), "tick_2", "onset", -20, None, "read step outlined"),
    (c("appears") + .9, "good", "onset", -14, None, "draft saved"),
    (c("drive") - .25, "swish", "peak", -22, None, "card to Drive door"),
    (c("drive") + .2, "latch", "onset", -17, None, "Drive door unlocks"),
    (c("calendar") - .25, "swish", "peak", -22, None, "card to Calendar door"),
    (c("calendar") + .2, "latch", "onset", -17, None, "Calendar door unlocks"),
    (c("blender") - .25, "swish", "peak", -22, None, "card to Blender door"),
    (c("blender") + .2, "latch", "onset", -17, None, "Blender door unlocks"),
] + [(c("fits") + i * .36, f"tick_{1 + i % 2}", "onset", -24, None, f"notches light, row {i + 1}") for i in range(3)] + [
    (c("protocol"), "hit", "peak", -10, None, "HERO: every lock shows the same pattern"),
] + [(c("once") + i * .12, f"pop_{1 + i % 3}", "onset", -22, None, f"block {i + 1}") for i in range(6)] + [
    (c("any") + .55, "good", "onset", -17, None, "chat app: green"),
    (c("speaks") + .2, "tick_1", "onset", -19, None, "code editor: green"),
    (c("speaks") + .32, "tick_2", "onset", -19, None, "agent: green"),
    (c("catch") - .03, "swish", "peak", -20, None, "hard cut to host close-up"),
    (c("whoever") + .2, "slide", "peak", -20, None, "stranger drags the card"),
    (c("whoever") + .9, "bad", "onset", -18, None, "doors open for the stranger"),
    (c("email") + .6, "slide", "peak", -21, None, "highlighter sweep"),
    (c("careless"), "bad", "onset", -15, None, "hidden line turns red"),
    (c("choose") + .6, "tick_1", "onset", -20, None, "Send toggled to ask first"),
    (c("choose") + .9, "tick_2", "onset", -20, None, "Delete toggled to ask first"),
    (c("approve"), "pop_2", "onset", -18, None, "approval prompt"),
    (c("sends"), "latch", "onset", -18, None, "lock chip SENDS"),
    (c("deletes"), "latch", "onset", -18, None, "lock chip DELETES"),
    (c("pays"), "latch", "onset", -18, None, "lock chip PAYS"),
    (c("start") + 1.0, "good", "onset", -16, None, "Calendar connected"),
    (c("askweek"), "type_short", "onset", -25, 0.9, "question typing"),
    (c("which") - .03, "swish", "peak", -21, None, "cut to host"),
] + [(c("which") + .3 + i * .12, f"pop_{1 + i % 3}", "onset", -21, None, f"poll glyph {i + 1}") for i in range(4)]

def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                        capture_output=True).stdout, np.float32).copy()

def db(x):
    return float(20 * np.log10(max(float(x), 1e-9)))

voice = load(voice_p)
dur = len(voice) / SR + 0.6
sfx = np.zeros(int(dur * SR), np.float32)
cache, report = {}, []
for t, name, align, peak_db, cap, why in CUES:
    if name not in cache:
        cache[name] = load(f"{kit}/{name}.wav")
    x = cache[name].copy()
    pk_i = int(np.argmax(np.abs(x)))
    if cap:  # trim around the peak, keep the attack, fade the cut
        a0 = max(0, pk_i - int(cap * SR * .4)) if align == "peak" else 0
        x = x[a0:a0 + int(cap * SR)]
        pk_i = int(np.argmax(np.abs(x)))
        f = min(len(x) // 4, int(.04 * SR))
        x[-f:] *= np.linspace(1, 0, f, dtype=np.float32)
    peak_db = peak_db + (0 if name == "hit" else 3)  # second pass: +3 dB brought the median to the 8-16 dB band
    x *= 10 ** (peak_db / 20) / (np.abs(x).max() + 1e-9)
    if align == "onset":
        start = t - .015
    else:  # peak or end: the loudest sample lands on t
        start = t - pk_i / SR
    s = int(round(start * SR))
    sfx[s:s + len(x)] += x[:max(0, len(sfx) - s)]
    v = voice[max(0, int((t - .4) * SR)):int((t + .4) * SR)]
    vpk = db(np.abs(v).max()) if len(v) else -99
    report.append(dict(t=t, sound=name, start=round(start, 3), peak_db=peak_db, voice_peak_db=round(vpk, 1),
                       under_voice_db=round(vpk - peak_db, 1), why=why))

mix = np.zeros_like(sfx)
mix[:len(voice)] += voice
mix += sfx
pk = np.abs(mix).max()

def write(p, y):
    with wave.open(p, "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())

# write the sum as float, then limit only the overshoots to -1.5 dBFS (no gain change elsewhere)
with wave.open(out + "_sum.wav", "wb") as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes((np.clip(mix * .5, -1, 1) * 32767).astype(np.int16).tobytes())  # -6 dB headroom, restored below
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out + "_sum.wav", "-af",
                "volume=6dB:precision=float,alimiter=limit=0.8414:attack=2:release=40:level=false",
                "-ar", str(SR), "-c:a", "pcm_s16le", out + "_mix.wav"], check=True)
write(out + "_sfx_stem.wav", sfx)
json.dump(report, open(out + "_cues.json", "w"), indent=1)
gaps = [round(b["start"] - a["start"], 2) for a, b in zip(report, report[1:])]
print(f"{len(report)} cues, mix {len(mix) / SR:.2f}s, sum peak {db(pk):.1f} dBFS, "
      f"closest cue gap {min(gaps)} s, effects under voice peak: "
      f"min {min(r['under_voice_db'] for r in report)} dB, median {sorted(r['under_voice_db'] for r in report)[len(report) // 2]} dB")
