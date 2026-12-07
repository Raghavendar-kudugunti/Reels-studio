"""Word-level transcription with faster-whisper (local, free).

usage:  tools/.venv/Scripts/python -I tools/transcribe.py <out_dir> <audio_or_video> [more files...]
writes: <out_dir>/<name>.json  [{"s","e","t","w":[[start,end,word],...]}]  and  <name>.txt (readable)

Notes learned the hard way:
- Audio is decoded with ffmpeg and handed to whisper as an array, because faster-whisper's own
  PyAV decoder breaks with the installed `av` version ("unexpected keyword argument metadata_errors").
- Model: base.en from tools/models/whisper-base.en (set WM to use another folder). The Hugging Face
  client stalled on this machine, so the model files were fetched with curl (see docs/08_skills_and_tools.md).
- Whisper's word END times run early (it clips trailing consonants); use word STARTS for cues.
"""
import sys, json, os, subprocess
import numpy as np
from faster_whisper import WhisperModel

here = os.path.dirname(os.path.abspath(__file__))
model_dir = os.environ.get("WM", os.path.join(here, "models", "whisper-base.en"))
m = WhisperModel(model_dir, device="cpu", compute_type="int8")
out_dir = sys.argv[1]
os.makedirs(out_dir, exist_ok=True)
for f in sys.argv[2:]:
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                     capture_output=True).stdout, np.float32)
    segs, _ = m.transcribe(a, word_timestamps=True, vad_filter=False)
    out = [{"s": round(s.start, 2), "e": round(s.end, 2), "t": s.text.strip(),
            "w": [[round(w.start, 2), round(w.end, 2), w.word] for w in s.words]} for s in segs]
    name = os.path.splitext(os.path.basename(f))[0]
    json.dump(out, open(os.path.join(out_dir, name + ".json"), "w"), indent=0)
    open(os.path.join(out_dir, name + ".txt"), "w", encoding="utf-8").write(
        "\n".join(f"[{o['s']:6.2f}-{o['e']:6.2f}] {o['t']}" for o in out))
    print("done", name, flush=True)
