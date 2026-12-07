# Docker reel mixer (copy of tools/mix_sfx.py): cue times come from page/cues.json, the same cues that drive the picture.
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
c = lambda k: _C["next"] + .8 if k == "cut" else _C[k]
CUES = [
    (0.35, "tick_1", "onset", -20, None, "hook: laptop tick badge"),
    (0.80, "bad", "onset", -18, None, "hook: server X badge"),
    (1.50, "pop_1", "onset", -18, None, "Docker plate pops on the wall"),
    (c("app") - .05, "pop_2", "onset", -18, None, "app.py box appears"),
    (c("version"), "pop_1", "onset", -20, None, "tag Python 3.12"),
    (c("libs"), "pop_3", "onset", -20, None, "tag libraries"),
    (c("settings"), "pop_2", "onset", -20, None, "tag settings"),
    (c("laptop") + .2, "swish", "peak", -22, None, "laptop + server slide back in"),
    (c("breaks"), "bad", "onset", -16, None, "app cracks on the server"),
    (c("packs") + .2, "slide", "peak", -20, None, "tags fly into the app box"),
    (c("recipe") + .2, "slide", "peak", -20, None, "Dockerfile card slides in"),
    (c("l1"), "type_short", "onset", -24, 0.75, "types FROM line"),
    (c("l2"), "type_short", "onset", -24, 0.6, "types COPY line"),
    (c("l3"), "type_long", "onset", -24, 1.2, "types RUN line"),
    (c("l4"), "type_short", "onset", -24, 0.75, "types CMD line"),
    (c("build"), "tick_2", "onset", -20, None, "terminal: docker build"),
    (c("image"), "press", "onset", -14, None, "the sealed box drops out of the press"),
    (c("readonly"), "tick_1", "onset", -20, None, "read-only tab"),
    (c("run"), "tick_2", "onset", -20, None, "terminal: docker run"),
    (c("container"), "latch", "onset", -16, None, "lid clicks open"),
] + [(c("ten") + [0, .32, .56, .74, .88, .99, 1.10, 1.21, 1.32, 1.43][i], f"pop_{1 + i % 3}", "onset", -19 - (i % 2), None, f"copy {i + 1} of 10")
     for i in range(10)] + [
    (c("notcomp") + .45, "bad", "onset", -16, None, "red X on the tiny PC"),
    (c("vm") + .3, "swish", "peak", -20, None, "VM towers rise"),
    (c("kernel") + .4, "hit", "peak", -9, None, "HERO: three OS slabs merge into one host kernel"),
] + [(c("only") + i * .12, f"pop_{1 + i % 3}", "onset", -20, None, "containers land on the kernel") for i in range(3)] + [
    (c("many") + i * .12, f"pop_{1 + i % 3}", "onset", -22, None, "more containers") for i in range(6)] + [
    (c("same") - .1, "pop_1", "onset", -18, None, "image box appears"),
    (c("onlaptop") + .4, "tick_1", "onset", -21, None, "copy lands on laptop"),
    (c("onserver") + .4, "tick_2", "onset", -21, None, "copy lands on server"),
    (c("team") + .4, "tick_1", "onset", -21, None, "copy lands on teammate"),
    (c("result"), "good", "onset", -14, None, "three ticks"),
    (c("ship") + .8, "good", "onset", -13, None, "bookend: the server turns green"),
]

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
