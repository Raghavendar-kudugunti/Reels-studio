"""Measure reference videos' audio without ears: loudness, music bed in speech gaps, stereo side energy, SFX onsets vs cuts.
expects <dir>/vids/<n>.mp4, <dir>/tx/<n>.json (transcribe.py) and <dir>/cuts_<n>.txt (ffmpeg scene cuts).
usage: tools/.venv/Scripts/python -I tools/analyze_reference_audio.py <dir>
Results are inferred, not heard: say so.
"""
"""Infer music bed + SFX hits without ears.
Voice is mixed centre (mono) -> side channel (L-R) carries stereo music/SFX.
Gaps between whisper words -> residual level = music bed level.
Onsets in mid/side broadband flux -> SFX hits; compared against visual cut times."""
import sys, json, subprocess, numpy as np, os
S = sys.argv[1]
SR = 22050
HOP = 0.02

def load(v):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True).stdout
    a = np.frombuffer(raw, np.float32).reshape(-1, 2)
    return a

def db(x):
    return 20 * np.log10(np.maximum(x, 1e-6))

def frames_rms(x):
    h = int(SR * HOP)
    n = len(x) // h
    return np.sqrt((x[: n * h].reshape(n, h) ** 2).mean(1))

def flux(x):
    h = int(SR * HOP); w = 1024
    n = (len(x) - w) // h
    win = np.hanning(w)
    prev = None; out = np.zeros(n)
    for i in range(n):
        sp = np.abs(np.fft.rfft(x[i * h:i * h + w] * win))[40:]  # >~860 Hz
        sp = np.log1p(sp)
        if prev is not None:
            out[i] = np.maximum(sp - prev, 0).sum()
        prev = sp
    return out

report = {}
for name in sorted(os.listdir(os.path.join(S, "vids"))):
    n = name[:-4]
    a = load(os.path.join(S, "vids", name))
    mid = (a[:, 0] + a[:, 1]) / 2; side = (a[:, 0] - a[:, 1]) / 2
    rm, rs = frames_rms(mid), frames_rms(side)
    side_ratio = float(np.median(db(rs)) - np.median(db(rm)))
    # speech gaps
    tx = json.load(open(os.path.join(S, "tx", n + ".json")))
    words = [w for s in tx for w in s["w"]]
    speech = np.zeros(len(rm), bool)
    for w0, w1, _ in words:
        speech[int(w0 / HOP):int(w1 / HOP) + 1] = True
    gap_db = float(np.median(db(rm[~speech]))) if (~speech).sum() > 10 else None
    sp_db = float(np.median(db(rm[speech])))
    # onsets on side+mid flux
    f = flux(mid + 0.0)
    thr = np.median(f) + 3.0 * np.std(f)
    peaks = [i for i in range(1, len(f) - 1) if f[i] > thr and f[i] >= f[i - 1] and f[i] >= f[i + 1]]
    # keep peaks not at a word onset (+-60ms) -> likely SFX
    wstarts = np.array([w[0] for w in words])
    sfx = []
    for p in peaks:
        t = p * HOP
        if len(wstarts) == 0 or np.min(np.abs(wstarts - t)) > 0.06:
            if not sfx or t - sfx[-1] > 0.3:
                sfx.append(round(t, 2))
    side_peaks = []
    sd = db(rs); base = np.median(sd)
    for i in range(1, len(sd) - 1):
        if sd[i] > base + 15 and sd[i] >= sd[i - 1] and sd[i] >= sd[i + 1]:
            t = round(i * HOP, 2)
            if not side_peaks or t - side_peaks[-1] > 0.4:
                side_peaks.append(t)
    cuts = [float(c) for c in open(os.path.join(S, f"cuts_{n}.txt")).read().split()]
    near = sum(1 for c in cuts if any(abs(c - t) < 0.25 for t in sfx + side_peaks))
    dur = len(rm) * HOP
    wpm = len(words) / dur * 60
    report[n] = dict(dur=round(dur, 1), words=len(words), wpm=round(wpm), speech_db=round(sp_db, 1),
                     gap_db=None if gap_db is None else round(gap_db, 1),
                     bed_below_voice_db=None if gap_db is None else round(sp_db - gap_db, 1),
                     side_minus_mid_db=round(side_ratio, 1),
                     sfx_onsets=len(sfx), sfx_per_10s=round(len(sfx) / dur * 10, 1),
                     side_spikes=len(side_peaks), cuts=len(cuts), cuts_with_sound=near,
                     sfx_times=sfx[:40], side_times=side_peaks[:30])
    print(n, {k: v for k, v in report[n].items() if not k.endswith("times")}, flush=True)
json.dump(report, open(os.path.join(S, "audio_report.json"), "w"), indent=1)
