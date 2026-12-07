"""Stage 4 (character mode): talking presenter frames with SadTalker, locally on the GPU.
usage: python -I host.py <timeline.json> <voice.wav> <face.png> <page dir>
Consecutive presenter beats are merged into one segment. All segments' slices of the voice are joined and drive
ONE SadTalker run (--still --preprocess full --size 256: the whole portrait is kept, only the face moves), then the
frames are split back per segment: loading SadTalker once instead of per segment saves about a minute per segment.
Frames land in <page dir>/host/s<k>/f_NNNN.jpg and <page dir>/host.json lists them. SadTalker's own output goes to
<page dir>/host/sadtalker.log (a file, not a pipe: its progress bars once crashed a cp1252 pipe reader).
Prints {"segments", "seconds", "frames"}."""
import sys, os, json, glob, shutil, subprocess

FPS = 25
tl_p, voice, face, page = (os.path.abspath(p) for p in sys.argv[1:5])  # absolute: the ffmpeg concat list resolves relative paths against itself
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ST = os.environ.get("SADTALKER_DIR", os.path.join(ROOT, "vendor_ext", "SadTalker"))
PY = os.path.join(ST, ".venv", "Scripts", "python.exe")
tl = json.load(open(tl_p, encoding="utf-8"))
segs = []
for b in tl["beats"]:
    if b["host"] == "none":
        continue
    if segs and abs(segs[-1]["t1"] - b["t0"]) < 1e-3:
        segs[-1]["t1"] = b["t1"]
    else:
        segs.append({"t0": b["t0"], "t1": b["t1"]})
hostdir = os.path.join(page, "host")
shutil.rmtree(hostdir, ignore_errors=True)
work = os.path.join(hostdir, "_work")
os.makedirs(work)

# 1. one driving track: each segment's slice, back to back, cut on whole frames so the split below is exact
parts, off = [], 0
for k, s in enumerate(segs):
    s["a0"] = s["t0"]
    n = round((s["t1"] - s["t0"] + 0.2) * FPS)  # 0.2 s tail so the last word's mouth closes
    s["f0"], s["n"] = off, n
    off += n
    p = os.path.join(work, f"a{k}.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s['t0']:.3f}", "-t", f"{n / FPS:.3f}", "-i", voice,
                    "-af", f"apad=whole_dur={n / FPS:.3f}", "-ac", "1", "-ar", "16000", p], check=True)
    parts.append(p)
lst = os.path.join(work, "list.txt")
open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
drive = os.path.join(work, "drive.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", drive], check=True)

# 2. one SadTalker run
log = os.path.join(hostdir, "sadtalker.log")
with open(log, "w", encoding="utf-8", errors="replace") as lf:
    r = subprocess.run([PY, "inference.py", "--driven_audio", drive, "--source_image", os.path.abspath(face), "--result_dir", os.path.abspath(work),
                        "--still", "--preprocess", "full", "--size", "256", "--batch_size", "2"],
                       cwd=ST, env=dict(os.environ, PYTHONWARNINGS="ignore", PYTHONIOENCODING="utf-8"), stdout=lf, stderr=subprocess.STDOUT)
mp4 = [p for p in glob.glob(os.path.join(work, "**", "*.mp4"), recursive=True) if "enhanced" not in p]
if r.returncode or not mp4:
    sys.exit("SadTalker failed (full log: %s):\n%s" % (log, open(log, encoding="utf-8", errors="replace").read()[-1500:]))
allf = os.path.join(work, "frames")
os.makedirs(allf)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4[0], "-q:v", "3", os.path.join(allf, "f_%05d.jpg")], check=True)
frames = sorted(glob.glob(os.path.join(allf, "*.jpg")))

# 3. split the frames back into one folder per segment
total = 0
for k, s in enumerate(segs):
    d = os.path.join(hostdir, f"s{k}")
    os.makedirs(d)
    mine = frames[s["f0"]:s["f0"] + s["n"]] or frames[-1:]
    for i, f in enumerate(mine, 1):
        shutil.move(f, os.path.join(d, f"f_{i:04d}.jpg"))
    s["n"], s["dir"] = len(mine), f"s{k}"
    del s["f0"]
    total += s["n"]
w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0",
                                os.path.join(hostdir, "s0", "f_0001.jpg")], capture_output=True, text=True).stdout.strip().split(","))
shutil.rmtree(work, ignore_errors=True)
json.dump({"w": w, "h": h, "segs": segs}, open(os.path.join(page, "host.json"), "w"), indent=1)
print(json.dumps({"segments": len(segs), "seconds": round(sum(s["t1"] - s["t0"] for s in segs), 2), "frames": total}))
