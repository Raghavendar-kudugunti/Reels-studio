"""ai-encryption-cracks mix: voice + explainroo music bed (ducked, with a real silence before the payoff) + earshot effects.
Every cue sits on an event of page/reel.src.html; files are placed by their measured peak (kit/manifest.json).
usage: python -I mix.py      -> reel_mix.wav (-14 LUFS), reel_cues.json"""
import json, re, subprocess, wave
import numpy as np
SR = 48000
tl = json.load(open("../timeline.json", encoding="utf-8")); W, B = tl["words"], tl["beats"]
man = {s["name"]: s for s in json.load(open("kit/manifest.json"))["sounds"]}
n = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
bt = lambda name: next(b for b in B if b["scene"]["type"] == name)
def at(scene, word, k=0):
    b = bt(scene); ws = [w for w in W[b["w0"]:b["w1"] + 1] if n(w["w"]) == n(word)]; return (ws[k] if k < len(ws) else ws[0])["s"]
def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).copy()
peak_s = lambda name: float(re.search(r"peak at ([\d.]+)", json.dumps(man[name])).group(1)) if "peak" in json.dumps(man[name]) else 0.0

payoff = at("lock", "locks")
tS = at("stress", "stress-test"); hits = []; h = payoff
while h < tl["end"] - .5: hits.append(h); h += .5 if h < tS else (.25 if h < tS + 1.5 else .125)
# (time, sound, align 'onset'|'peak', peak dBFS, why)
CUES = [
    (bt("apps")["t0"] + .35, "whoosh_soft", "peak", -24, "icon card slides up"),
    (at("apps", "openai"), "pop", "onset", -22, "OpenAI chip"),
    (at("apps", "anthropic"), "pop", "onset", -22, "Anthropic chip"),
    (bt("statement")["t0"] + .45, "slide", "peak", -22, "statement card lands"),
    (at("statement", "separately") - .1, "tick", "onset", -24, "highlighter starts"),
    (at("everyday", "banking"), "pop", "onset", -21, "bank icon"),
    (at("everyday", "messaging"), "pop", "onset", -21, "chat icon"),
    (at("everyday", "websites"), "pop", "onset", -21, "web icon"),
    (at("always", "not"), "hit", "peak", -16, "NOT NEW HACKS"),
    (at("always", "always") - .05, "tick", "onset", -24, "highlight 'always existed'"),
    (at("checks", "post-quantum"), "success", "onset", -21, "check 1"),
    (at("checks", "immediate"), "success", "onset", -21, "check 2"),
    (bt("gov")["t0"] + .3, "slide", "peak", -22, "CISA card"),
    (bt("migration")["t0"] + .3, "whoosh_soft", "peak", -24, "X post card"),
    (at("migration", "2027") - .05, "drop", "onset", -15, "2027 stamps in"),
    (payoff, "impact", "peak", -9, "PAYOFF: the first test hits the lock"),
] + [(hh, "tick", "onset", -27 if hh < tS else -29, "test bounces off") for hh in hits[1:]]

voice = load("../audio/voice.wav"); music = load("music.wav")
dur = max(len(voice) / SR, tl["end"]) + .4; N = int(dur * SR)
mus = np.zeros(N, np.float32); mus[:min(N, len(music))] = music[:N] * 10 ** (4 / 20)   # bed up 4 dB from explainroo's default
# real silence before the payoff: the bed dips out for 0.35 s and comes back on the hit
t = np.arange(N) / SR; d0, d1 = payoff - .45, payoff
env = np.ones(N, np.float32); env[(t > d0) & (t < d1)] = 0
ramp = (t >= d0 - .08) & (t <= d0); env[ramp] = np.minimum(env[ramp], (d0 - t[ramp]) / .08)
back = (t >= d1) & (t <= d1 + .3); env[back] = (t[back] - d1) / .3
mus *= env
sfx = np.zeros(N, np.float32); report = []
for tc, name, align, pk, why in CUES:
    if "bounces" not in why: pk += 3  # main effects 15-18 dB under the voice; the stress-test ticks stay quiet
    x = load(f"kit/{name}.wav"); x *= 10 ** (pk / 20) / (np.abs(x).max() + 1e-9)
    start = tc - .015 if align == "onset" else tc - int(np.argmax(np.abs(x))) / SR
    s = max(0, int(round(start * SR))); sfx[s:s + len(x)] += x[:max(0, N - s)]
    v = voice[max(0, int((tc - .4) * SR)):int((tc + .4) * SR)]; vpk = 20 * np.log10(max(float(np.abs(v).max()) if len(v) else 1e-9, 1e-9))
    report.append({"t": round(tc, 2), "sound": name, "why": why, "under_voice_db": round(vpk - pk, 1) if vpk > -40 else None})
mix = sfx + mus; mix[:len(voice)] += voice[:N]
def write(p, y):
    with wave.open(p, "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
write("reel_sum.wav", mix * .5)
def lufs(p): return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr)[-1])
g = -14 - lufs("reel_sum.wav")
for _ in range(2):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "reel_sum.wav", "-af", f"volume={g:.2f}dB:precision=float,alimiter=limit=0.8:attack=1:release=50:level=false", "-ar", str(SR), "-c:a", "pcm_s16le", "reel_mix.wav"], check=True)
    g += -14 - lufs("reel_mix.wav")
json.dump(report, open("reel_cues.json", "w"), indent=1)
und = sorted(r["under_voice_db"] for r in report if r["under_voice_db"] is not None)
print(json.dumps({"cues": len(report), "lufs": lufs("reel_mix.wav"), "music_lufs_alone": lufs("music.wav"), "sfx_under_voice_median_db": und[len(und) // 2], "payoff_at": round(payoff, 2)}))
