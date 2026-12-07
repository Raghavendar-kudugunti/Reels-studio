"""Rebuild gallery/index.html: one standalone page with every reel render, newest first, with its time and cost.
usage: python -I gallery.py <repo root>
Videos are linked by relative path (../reels/...), so the page works opened from disk or served from the repo root."""
import sys, os, glob, json, html, subprocess, datetime

root = sys.argv[1]
out_dir = os.path.join(root, "gallery"); os.makedirs(out_dir, exist_ok=True)
cards = []
for mp4 in glob.glob(os.path.join(root, "reels", "*", "renders", "*.mp4")):
    rel = os.path.relpath(mp4, out_dir).replace("\\", "/")
    reel = os.path.basename(os.path.dirname(os.path.dirname(mp4)))
    run_p = mp4[:-4] + "_run.json"
    run = json.load(open(run_p)) if os.path.exists(run_p) else None
    if run is None:
        d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4], capture_output=True, text=True).stdout.strip()
        dur = float(d or 0)
    else:
        dur = run["duration_s"]
    cards.append({"rel": rel, "name": os.path.basename(mp4)[:-4], "reel": reel, "run": run, "dur": dur, "mtime": os.path.getmtime(mp4)})
cards.sort(key=lambda c: (c["run"] is None, -c["mtime"]))


def title_of(c):
    plan_p = os.path.join(root, "reels", c["reel"], "plan.json")
    try:
        return json.load(open(plan_p, encoding="utf-8"))["title"]
    except Exception:
        return c["reel"].replace("-", " ").replace("_", " ").capitalize()


def mins(sec):
    return f"{sec // 60} min {sec % 60:02d} s" if sec >= 60 else f"{sec} s"


def card(c, i):
    r = c["run"]
    chips = [f'{c["dur"]:.0f} s']
    if r:
        chips += [{"character": "presenter", "clean": "clean"}.get(r["mode"], "graphics"), f'made in {mins(r["wall_time_s"])}', f'${r["cost_usd"]["total"]:.2f}']
    else:
        chips += ["hand-made"]
    return (f'<article class="reel"><div class="phone"><video src="{html.escape(c["rel"])}#t=2" controls preload="metadata" playsinline></video></div>'
            f'<div class="cap"><h2>{html.escape(title_of(c))}</h2><ul class="chips">{"".join(f"<li>{html.escape(x)}</li>" for x in chips)}</ul></div></article>')


gen = [c for c in cards if c["run"]]
avg = lambda k: sum(k(c) for c in gen) / len(gen) if gen else 0
summary = (f'<p class="sum">{len(cards)} reels so far. '
           + (f'{len(gen)} made by the generator, in about {avg(lambda c: c["run"]["wall_time_s"]) / 60:.0f} minutes and '
              f'{avg(lambda c: c["run"]["cost_usd"]["total"]) * 100:.0f} cents each.' if gen else "None from the generator yet.")
           + "</p>")
# the "Next reel" sheet: works when the page is served by serve.py, explains how to start it otherwise
STUDIO = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gallery_studio.html"), encoding="utf-8").read()
CSS = r"""
:root{--ink:#2A2440;--soft:#6E6787;--lav:#C9B8FF;--peach:#FFD6C2;--sky:#BFE2FF;--glass:rgba(255,255,255,.42);--edge:rgba(255,255,255,.75);--shadow:rgba(95,70,170,.22)}
*{box-sizing:border-box}
html{background:#F3EEFB}
body{margin:0;min-height:100vh;color:var(--ink);font:400 16px/1.6 "Plus Jakarta Sans",system-ui,sans-serif;
  background:
    radial-gradient(42vw 42vw at 8% 6%,rgba(201,184,255,.85),transparent 70%),
    radial-gradient(38vw 38vw at 92% 14%,rgba(255,214,194,.9),transparent 70%),
    radial-gradient(46vw 46vw at 70% 78%,rgba(191,226,255,.85),transparent 70%),
    radial-gradient(36vw 36vw at 12% 88%,rgba(255,224,240,.8),transparent 70%),#F3EEFB;background-attachment:fixed}
header{max-width:1240px;margin:0 auto;padding:64px 36px 10px}
.brand{display:inline-block;padding:6px 14px;border-radius:99px;background:var(--glass);border:1px solid var(--edge);backdrop-filter:blur(14px);font-weight:600;font-size:14px;color:var(--soft)}
h1{margin:18px 0 6px;font:400 clamp(56px,8vw,96px)/1 "Instrument Serif",Georgia,serif;letter-spacing:-.01em}
.sum{margin:0;max-width:60ch;color:var(--soft);font-size:18px}
code{font:600 .9em "Plus Jakarta Sans",sans-serif;background:rgba(255,255,255,.6);padding:2px 7px;border-radius:7px}
main{max-width:1240px;margin:0 auto;padding:30px 36px 90px;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:44px 32px}
.reel{position:relative;transition:transform .35s cubic-bezier(.2,.8,.2,1)}
.reel:hover,.reel:focus-within{transform:translateY(-6px)}
@media (prefers-reduced-motion:reduce){.reel{transition:none}.reel:hover,.reel:focus-within{transform:none}}
.phone{padding:9px;border-radius:34px;background:linear-gradient(160deg,rgba(255,255,255,.75),rgba(255,255,255,.35));border:1px solid var(--edge);
  backdrop-filter:blur(16px);box-shadow:0 24px 44px -22px var(--shadow),0 2px 6px rgba(95,70,170,.08)}
.phone video{display:block;width:100%;aspect-ratio:9/16;border-radius:26px;background:#1D1830}
.cap{padding:14px 8px 0}
.cap h2{margin:0;font-weight:700;font-size:17px;line-height:1.3}
.chips{list-style:none;margin:10px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:6px}
.chips li{padding:3px 10px;border-radius:99px;font-size:12.5px;font-weight:600;color:var(--soft);background:var(--glass);border:1px solid var(--edge);backdrop-filter:blur(10px)}
footer{max-width:1240px;margin:0 auto;padding:0 36px 48px;color:var(--soft);font-size:14px}
:focus-visible{outline:3px solid #8C6CF5;outline-offset:3px}
@media (max-width:640px){header{padding:36px 20px 0}main{padding:26px 20px 60px;gap:36px 18px;grid-template-columns:repeat(2,1fr)}.cap h2{font-size:15px}footer{padding:0 20px 40px}}
@media (max-width:380px){main{grid-template-columns:1fr}}
"""
page = (f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>reels studio</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Plus+Jakarta+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header><span class="brand">reels studio</span><h1>Your reels</h1>{summary}</header>
{STUDIO}<main>{"".join(card(c, i) for i, c in enumerate(cards))}</main>
<footer>Updated {datetime.datetime.now().strftime("%d %b %Y, %H:%M")}. To make reels from this page, open it with <code>python serve.py</code>.</footer></body></html>""")
open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8").write(page)
print(json.dumps({"gallery": os.path.join(out_dir, "index.html"), "videos": len(cards), "generated": len(gen)}))
