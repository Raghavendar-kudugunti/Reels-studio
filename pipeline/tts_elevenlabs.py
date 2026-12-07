"""Stage 2 (paid option): narration from the ElevenLabs API. Used by generate.sh when ELEVENLABS_API_KEY is set
(or --tts elevenlabs). Each sentence is one request with the previous text as context, so the tone carries over.
usage: python -I tts_elevenlabs.py <script.txt> <out.wav> [voice_id] [speed]
env:   ELEVENLABS_API_KEY (required), ELEVEN_MODEL (default eleven_multilingual_v2)
Prints {"seconds", "characters", "voice"}: characters are what your plan is billed for."""
import sys, os, re, json, subprocess, tempfile, urllib.request

src, out = sys.argv[1], sys.argv[2]
voice = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] else "bPMKpgEe88vKSwusXTMU"  # "Bryan", used for reels/next-word
speed = float(sys.argv[4]) if len(sys.argv) > 4 else 1.1
key, model = os.environ["ELEVENLABS_API_KEY"], os.environ.get("ELEVEN_MODEL", "eleven_multilingual_v2")
text = re.sub(r"\s+", " ", open(src, encoding="utf-8").read()).strip()
sents = [s.strip() for s in re.findall(r"[^.!?]+[.!?]+[\"')]*|[^.!?]+$", text) if s.strip()]
tmp = tempfile.mkdtemp()
parts = []
for i, s in enumerate(sents):
    body = {"text": s, "model_id": model, "previous_text": " ".join(sents[max(0, i - 2):i]) or None,
            "next_text": sents[i + 1] if i + 1 < len(sents) else None,
            "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.2, "speed": min(1.2, max(0.7, speed))}}
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128", method="POST",
                                 headers={"xi-api-key": key, "content-type": "application/json"}, data=json.dumps(body).encode())
    p = os.path.join(tmp, f"{i:03d}.mp3")
    with urllib.request.urlopen(req, timeout=120) as r, open(p, "wb") as f:
        f.write(r.read())
    wav = p[:-4] + ".wav"  # decode each clip first: concatenating MP3s with WAV silence made ffmpeg report invalid data
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-ac", "1", "-ar", "44100", "-c:a", "pcm_s16le", wav], check=True)
    parts.append(wav)
# join with 0.12 s gaps, mono 24 kHz WAV like the Kokoro stage
lst = os.path.join(tmp, "list.txt")
gap = os.path.join(tmp, "gap.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", "0.12", "-c:a", "pcm_s16le", gap], check=True)
with open(lst, "w") as f:
    for p in parts:
        f.write(f"file '{p}'\nfile '{gap}'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-ac", "1", "-ar", "24000", out], check=True)
sec = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout)
print(json.dumps({"seconds": round(sec, 2), "characters": len(text), "voice": voice}))
