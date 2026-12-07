# TEMPLATE: copy into reels/<name>/sfx/ and replace CUES with that reel's cue list (times = voice word onsets).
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

CUES = [
    (2.04, "pop_1", "onset", -16, None, "S02 whole answer drops in"),
    (4.11, "stamp_1", "onset", -12, None, "S03 red X stamps"),
    (8.97, "tick_1", "onset", -20, None, "S06 'The' drops in"),
    (9.71, "typing", "onset", -22, 1.40, "S07 words append"),
    (11.95, "whoosh_1", "peak", -18, None, "S08 camera glides to keyboard"),
    (12.59, "typing", "onset", -22, 1.25, "S09 typing I'm running"),
    (14.62, "pop_1", "onset", -17, None, "S10 chip 'late'"),
    (15.63, "pop_2", "onset", -17, None, "S10 chip 'out'"),
    (16.09, "pop_3", "onset", -17, None, "S10 chip 'to'"),
    (18.97, "whoosh_2", "peak", -15, None, "S11 crane down onto the field"),
    (21.33, "roll", "onset", -24, 1.20, "S13 score wave + odometer"),
    (25.43, "pop_1", "onset", -15, None, "S14 'late' column rises"),
    (27.22, "pop_2", "onset", -15, None, "S15 'out' column rises"),
    (28.90, "drop", "onset", -16, None, "S16 banana twitches"),
    (31.18, "spin", "onset", -24, 1.35, "S17 selector ring sweeps"),
    (32.56, "tick_2", "onset", -17, None, "S18 ring stops, column flashes"),
    (33.30, "click", "onset", -20, None, "S19 cursor clicks SUBSCRIBE"),
    (34.10, "whoosh_1", "peak", -19, None, "S19 'late' flies into the strip"),
    (35.38, "tick_3", "onset", -20, None, "S21 cycle 1"),
    (35.94, "tick_1", "onset", -20, None, "S21 cycle 2"),
    (37.20, "roll", "onset", -24, 1.15, "S22 odometer rolls"),
    (38.40, "pop_3", "onset", -14, None, "S22 650 lands"),
    (40.70, "whoosh_2", "peak", -19, None, "S23 knob slides in"),
    (42.31, "ratchet_1", "peak", -20, 0.45, "S24 knob turns down"),
    (45.04, "ratchet_1", "peak", -20, 0.45, "S25 knob turns up"),
    (47.26, "pop_1", "onset", -17, None, "S26 strip 1"),
    (48.52, "pop_2", "onset", -17, None, "S26 strip 2"),
    (49.18, "pop_3", "onset", -17, None, "S26 strip 3"),
    (50.63, "stop_hit", "onset", -12, None, "S27 'catch': everything dims"),
    (52.15, "pop_1", "onset", -15, None, "S28 LIKELY column"),
    (54.30, "whoosh_1", "peak", -18, None, "S29 camera rises to the phone"),
    (55.32, "glitch", "onset", -20, None, "S29 book cover flickers out"),
    (56.08, "typing", "onset", -22, 1.50, "S30 confident summary types"),
    (58.18, "stamp_2", "onset", -11, None, "S30 MADE UP stamp"),
    (59.20, "whoosh_2", "peak", -18, None, "S31 pull back"),
    (63.60, "riser", "end", -16, None, "S33 riser into 'check'"),
    (63.66, "end_hit", "peak", -9, None, "S33 checkbox ticks"),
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
