"""Local studio server: the gallery page plus a "Generate" button that runs ./generate.sh.

    python serve.py            then open http://127.0.0.1:8767

Only listens on this computer (127.0.0.1). Serves gallery/ and the reels' renders, nothing else
(never .env or code). One reel at a time; progress streams to the page, and when the run ends the
gallery (rebuilt by generate.sh) refreshes in place. Standard library only.
"""
import json, os, re, shutil, subprocess, sys, threading, time, uuid
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, unquote

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = int(os.environ.get("PORT", "8767"))
ORIGINS = {f"http://127.0.0.1:{PORT}", f"http://localhost:{PORT}"}
TYPES = {".html": "text/html; charset=utf-8", ".mp4": "video/mp4", ".jpg": "image/jpeg", ".png": "image/png", ".json": "application/json"}
# Git Bash, never WSL's bash.exe (which would not see this Windows folder the same way)
BASH = next((p for p in [os.environ.get("REEL_BASH", ""), r"C:\Program Files\Git\bin\bash.exe", r"C:\Program Files (x86)\Git\bin\bash.exe"]
             if p and os.path.exists(p)), None) or shutil.which("bash")
STAGES = ["plan", "evidence", "voice", "tighten", "transcribe", "align", "presenter", "page", "sound", "render", "check"]
JOBS, LOCK = {}, threading.Lock()


def env_has(key):
    if os.environ.get(key):
        return True
    try:
        return any(re.match(rf"\s*{key}\s*=\s*\S", l) for l in open(os.path.join(ROOT, ".env"), encoding="utf-8"))
    except OSError:
        return False


_cli = {"t": 0, "ok": False}
def claude_signed_in():
    if time.time() - _cli["t"] > 60:
        try:
            r = subprocess.run(["claude", "auth", "status"], capture_output=True, text=True, timeout=20, shell=os.name == "nt")
            _cli["ok"] = bool(json.loads(r.stdout or "{}").get("loggedIn"))
        except Exception:
            _cli["ok"] = False
        _cli["t"] = time.time()
    return _cli["ok"]


def busy():
    return any(j["state"] == "running" for j in JOBS.values())


def run_job(job):
    args = [BASH, os.path.join(ROOT, "generate.sh"), job["prompt"], "--mode", job["mode"]]
    p = subprocess.Popen(args, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", bufsize=1)
    job["pid"] = p.pid
    for line in p.stdout:
        line = line.rstrip("\n")
        job["lines"].append(line)
        m = re.match(r"== (\w+)", line)
        if m:
            job["stage"] = m.group(1)
        m = re.match(r"done: (/\S+\.mp4)$", line) or re.match(r"done: ([A-Za-z]:\S+\.mp4)$", line)
        if m:
            job["video"] = "reels/" + m.group(1).replace("\\", "/").split("/reels/", 1)[-1]
    code = p.wait()
    if job["state"] == "cancelled":
        return
    job["state"] = "done" if code == 0 and job.get("video") else "failed"
    if job["state"] == "failed":  # the last lines that say why (plan.py and generate.sh print plain reasons)
        tail = [l for l in job["lines"][-12:] if l.strip() and not l.startswith("==")]
        job["error"] = "\n".join(tail[-4:]) or f"generate.sh exited with code {code}"
    job["ended"] = time.time()


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, code, body, ctype="application/json", extra=None):
        b = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(b)

    def file(self, rel):
        p = os.path.normpath(os.path.join(ROOT, rel))
        ok = (p.startswith(os.path.join(ROOT, "gallery") + os.sep) or
              re.fullmatch(re.escape(os.path.join(ROOT, "reels")) + r"\\[^\\]+\\renders\\[^\\]+\.(mp4|jpg|json)", p) or
              re.fullmatch(re.escape(os.path.join(ROOT, "reels")) + r"/[^/]+/renders/[^/]+\.(mp4|jpg|json)", p))
        if not ok or not os.path.isfile(p):
            return self.send(404, {"error": "not found"})
        ctype = TYPES.get(os.path.splitext(p)[1], "application/octet-stream")
        size = os.path.getsize(p)
        rng = re.match(r"bytes=(\d*)-(\d*)", self.headers.get("Range", ""))
        with open(p, "rb") as f:
            if rng and ctype == "video/mp4":  # range requests, so the video player can seek
                a = int(rng.group(1) or 0); b = int(rng.group(2) or size - 1); b = min(b, size - 1)
                f.seek(a); data = f.read(b - a + 1)
                return self.send(206, data, ctype, {"Content-Range": f"bytes {a}-{b}/{size}", "Accept-Ranges": "bytes"})
            return self.send(200, f.read(), ctype, {"Accept-Ranges": "bytes"})

    def same_origin(self):
        # blocks other websites from starting runs on this machine (they would spend your credits)
        o = self.headers.get("Origin")
        return (o is None or o in ORIGINS) and self.headers.get("Content-Type", "").startswith("application/json")

    def do_GET(self):
        path = unquote(urlparse(self.path).path)
        if path == "/":
            return self.send(302, b"", "text/plain", {"Location": "/gallery/"})
        if path == "/api/status":
            return self.send(200, {"server": True, "busy": busy(), "bash": bool(BASH),
                                   "script_writer": env_has("ANTHROPIC_API_KEY") or claude_signed_in(),
                                   "elevenlabs": env_has("ELEVENLABS_API_KEY"),
                                   "running": next((k for k, j in JOBS.items() if j["state"] == "running"), None)})
        m = re.fullmatch(r"/api/jobs/(\w+)", path)
        if m:
            j = JOBS.get(m.group(1))
            if not j:
                return self.send(404, {"error": "no such job"})
            since = int(re.search(r"since=(\d+)", self.path).group(1)) if "since=" in self.path else 0
            return self.send(200, {k: j.get(k) for k in ("state", "stage", "video", "error", "mode", "started", "ended")} |
                             {"stages": STAGES, "lines": j["lines"][since:], "next": len(j["lines"])})
        rel = path.lstrip("/")
        if rel.endswith("/"):
            rel += "index.html"
        return self.file(rel)

    def do_POST(self):
        path = urlparse(self.path).path
        if not self.same_origin():
            return self.send(403, {"error": "forbidden"})
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0) or 0)) or b"{}")
        if path == "/api/generate":
            prompt = str(body.get("prompt", "")).strip()
            mode = body.get("mode")
            if mode not in ("motion", "character", "clean") or not (3 <= len(prompt) <= 4000):
                return self.send(400, {"error": "Give a prompt (3-4000 characters) and mode character, motion or clean."})
            with LOCK:
                if busy():
                    return self.send(409, {"error": "A reel is already being made. Wait for it or cancel it."})
                jid = uuid.uuid4().hex[:10]
                JOBS[jid] = {"prompt": prompt, "mode": mode, "state": "running", "stage": None, "lines": [], "started": time.time()}
            threading.Thread(target=run_job, args=(JOBS[jid],), daemon=True).start()
            return self.send(200, {"job": jid})
        if path == "/api/delete":
            # not erased: the video, its contact sheet and run log move to trash/<reel>/ (move them back to undo)
            rel = str(body.get("video", "")).split("#")[0].lstrip("/").replace("\\", "/")
            m = re.fullmatch(r"reels/([\w.-]+)/renders/([\w.-]+)\.mp4", rel)
            src = os.path.join(ROOT, *rel.split("/")) if m else ""
            if not m or not os.path.isfile(src):
                return self.send(400, {"error": "No such video."})
            if any(j["state"] == "running" and (j.get("video") or "") == rel for j in JOBS.values()):
                return self.send(409, {"error": "That video is still being made."})
            reel, stem = m.group(1), m.group(2)
            dest = os.path.join(ROOT, "trash", reel)
            os.makedirs(dest, exist_ok=True)
            moved = []
            for suffix in (".mp4", "_sheet.jpg", "_run.json"):
                f = os.path.join(ROOT, "reels", reel, "renders", stem + suffix)
                if os.path.isfile(f):
                    shutil.move(f, os.path.join(dest, stem + suffix)); moved.append(stem + suffix)
            subprocess.run([sys.executable, "-I", os.path.join(ROOT, "pipeline", "gallery.py"), ROOT], capture_output=True)
            return self.send(200, {"moved_to": f"trash/{reel}/", "files": moved})
        m = re.fullmatch(r"/api/jobs/(\w+)/cancel", path)
        if m and m.group(1) in JOBS:
            j = JOBS[m.group(1)]
            if j["state"] == "running" and j.get("pid"):
                j["state"] = "cancelled"
                subprocess.run(["taskkill", "/PID", str(j["pid"]), "/T", "/F"], capture_output=True) if os.name == "nt" else os.kill(j["pid"], 15)
            return self.send(200, {"state": j["state"]})
        return self.send(404, {"error": "not found"})


if __name__ == "__main__":
    if not BASH:
        sys.exit("Git Bash not found: install Git for Windows or set REEL_BASH to bash.exe")
    subprocess.run([sys.executable, "-I", os.path.join(ROOT, "pipeline", "gallery.py"), ROOT], capture_output=True)
    print(f"reels-studio: http://127.0.0.1:{PORT}   (Ctrl+C to stop)")
    ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
