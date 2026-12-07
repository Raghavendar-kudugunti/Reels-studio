# reels-studio

> 🎬 **Watch the reels:** [Google Drive folder](https://drive.google.com/drive/folders/1ZnXaaKhIEnjGm5rce9HlbNKm2Sm4JFvu) · each video with notes: [VIDEOS.md](VIDEOS.md)

Topic in, vertical explainer reel out (1080×1920, about 45–65 s, voice, captions, sound effects).

```bash
./generate.sh "your topic" --mode character   # talking presenter + motion graphics
./generate.sh "your topic" --mode motion      # motion graphics only
```

Every video made so far is on one page: [`gallery/index.html`](gallery/index.html) (rebuilt after each run). The rendered MP4s are in Google Drive, linked from [VIDEOS.md](VIDEOS.md); they are not stored in git.

### Or make reels from the page

```bash
python serve.py        # then open http://127.0.0.1:8767
```

Type a prompt, pick **Character** or **Motion**, click **Generate**. The page runs `generate.sh` with your prompt, shows each stage
live (with a log and a Cancel button), and when it finishes the new reel appears at the top of the same page.
`serve.py` only listens on this computer, serves only the gallery and the rendered videos (never `.env` or code),
refuses requests from other websites, and runs one reel at a time. Opened straight from disk, the page still plays every
video; the Generate panel then tells you to start the server.

## What happens when you run it

| # | Stage | Tool | Runs on | Cost |
|---|---|---|---|---|
| 1 | **Plan**: Claude researches the topic (web search + fetch, primary sources first), copies exact quotes, writes the script (~150–180 words) and one scene per beat, and picks the reel's look (theme + caption style), as JSON | Claude (`claude -p`, or the Messages API when `ANTHROPIC_API_KEY` is set) | cloud | a few cents with an API key; included in a Claude subscription with `claude -p` |
| 1b | **Evidence**: opens every source the plan cites, finds the exact quoted sentence on the page, screenshots that passage and records where each highlighted word sits. A quote that isn't on the page is dropped (that beat becomes a plain card, never a mock screenshot). x.com blocks automated browsers: put your own screenshot in `reels/<slug>/page/visuals/<id>.png` and mark the source `"manual": true` | `pipeline/capture.mjs` (Playwright) | this PC | free |
| 2 | **Voice** | ElevenLabs API (`pipeline/tts_elevenlabs.py`) when a key is in `.env`; otherwise Kokoro 82M (`pipeline/tts_kokoro.mjs`) | cloud / this PC | ElevenLabs: ~900 characters of your plan per reel; Kokoro: free |
| 3 | **Word times**: Whisper transcribes the voice, the script words get its times | faster-whisper base.en (`tools/transcribe.py`, `pipeline/align.py`) | this PC | free |
| 4 | **Presenter** (character mode only): the portrait talks on each presenter beat | SadTalker (`pipeline/host.py`) | this PC (GPU) | free |
| 5 | **Page**: the timeline is injected into one HTML template that draws every frame | `pipeline/template/reel.html` (12 scene types, token captions) | this PC | free |
| 6 | **Sound**: effects placed on the page's own event times, mixed under the voice, −14 LUFS | `pipeline/mix.py` + `pipeline/kit/` (earshot-made effects) | this PC | free |
| 7 | **Render**: Chrome draws each frame, ffmpeg encodes H.264 30 fps + AAC | `tools/render_seek.mjs` | this PC | free |
| 8 | **Check**: contact sheet (a frame every 2 s) and a transcript of the finished MP4 against the script | `pipeline/check.py` | this PC | free |

Output, per run, in `reels/<slug>/`:
`plan.json`, `script.txt`, `timeline.json`, `audio/`, `page/reel.html` (open it in a browser and call `seek(t)`),
`renders/<slug>_vNN.mp4` (never overwritten), `renders/<slug>_vNN_sheet.jpg`, `renders/<slug>_vNN_run.json` (time and cost per stage).

**Look, per reel** (chosen by the plan from the story, so reels don't all look the same; see `docs/11_breakdown_evidence_reels.md`)
- Themes: `advisory` (ink navy + amber), `terminal` (charcoal + orange), `lab` (green), `ink` (violet), `warm` (brown + gold), `classic` (the old green-on-black).
- Captions: `seam` (small lead-in over a big accent payoff), `label` (key word in an accent label), `token` (green word, underline, caret).
- Evidence scenes: `evidence` (real screenshot, highlighter sweeps the spoken words), `phone` (the source page in a phone), `counter` (dot-matrix number counting up), `strike` (old value struck, new one stamped), `waffle` (100 squares), `stamp` (rubber stamp). The older types (hook, list, flow, compare, chat, code, keyword, …) still work.

**Modes**
- `motion`: graphics only. Scene types: hook, myth, stat, list, flow, compare, chat, code, keyword, icons, analogy, cta.
- `character`: the same, plus a presenter. The hook beat is a split screen (scene on top, presenter below, chest-up);
  the catch and the closing question cut to the presenter full screen. Default face: our AI-generated host
  (`reels/mcp-connectors/host/host_b_portrait.png`, an original face); `--face your.png` uses another portrait (head and shoulders, 9:16, facing the camera).

**Options**: `--plan file.json` (skip stage 1 and use your own plan, same schema as `pipeline/examples/*.plan.json`),
`--tts elevenlabs|kokoro` (default: ElevenLabs when a key is set), `--voice <id>` (ElevenLabs voice_id, default Nichalia for character and Bryan for motion; Kokoro: `af_heart` / `am_michael`),
`--face <png>`, `--speed <x>` (default 1.05 with ElevenLabs, 1.25 with Kokoro; both land near 180 wpm).

## Setup (Windows, Git Bash; once)

1. **Node 20+, Python 3.10+, ffmpeg, Google Chrome** on PATH.
2. **Voice model, Whisper model, Playwright**: `npx --yes explainroo doctor --fetch` downloads Kokoro (~860 MB) into `~/.cache/explainroo` and installs `playwright-core` in the npx cache; `generate.sh` finds both. (Set `PW_DIR` to use another `playwright-core`.)
3. **Python env for Whisper and the mixer**:
   ```bash
   python -m venv tools/.venv && tools/.venv/Scripts/pip install faster-whisper numpy
   ```
   and put the `base.en` CTranslate2 model in `tools/models/whisper-base.en` (see `docs/08_skills_and_tools.md`).
4. **Keys go in `.env`** in the repo root (it is in `.gitignore`; never commit it):
   ```
   ELEVENLABS_API_KEY=sk_...      # voice; key needs Text to Speech (Voices: Read and User: Access are useful)
   ANTHROPIC_API_KEY=sk-ant-...   # optional, see step 5
   ```
   Without an ElevenLabs key the free local Kokoro voice is used.
5. **Script writer**: either sign in the Claude Code CLI once (`claude`, then `/login`), or put `ANTHROPIC_API_KEY` in `.env`.
   Model: `REEL_MODEL` (default `claude-sonnet-5-5`).
6. **Character mode only, SadTalker** (NVIDIA GPU, 4 GB is enough at 256 px): clone SadTalker into `vendor_ext/SadTalker`,
   create `.venv` with Python 3.10 and `torch 2.1.2+cu118`, install its requirements with `vendor_ext/st_constraints.txt`,
   download its checkpoints (`scripts/download_models.sh`). Set `SADTALKER_DIR` if it lives elsewhere.

## Time and cost per video

Measured on this machine (Windows 11, RTX 2050 4 GB laptop GPU). Each run writes its own numbers to `renders/<slug>_vNN_run.json`, and the gallery shows them on every card.

| Video | Mode | Voice | Length | Made in | Slowest stage | Cost |
|---|---|---|---|---|---|---|
| `qr-code-repair_v01` | motion | Kokoro (local) | 59 s | 3 min 42 s | voice 78 s, render 105 s | $0.00 |
| `qr-code-repair_v02` | motion | ElevenLabs | 42 s | 2 min 10 s | render ≈ 100 s | $0.13 (759 characters) |
| `2fa-codes-offline_v01` | character | Kokoro (local) | 43 s | 12 min 58 s | presenter (SadTalker) 611 s for 12.6 s of presenter | $0.00 |

Per video, expect:
- **Motion**: about 2–4 minutes and about $0.13–0.17 with ElevenLabs (≈ 750–1,000 characters at Starter's $5 per 30,000), or $0 with Kokoro.
- **Character**: add roughly **50 s of GPU time per second of presenter** (≈ 10–15 min for 12–18 s of presenter on a 4 GB GPU). The presenter itself costs nothing.
- **Script**: $0 with `claude -p` signed in to a Claude Pro/Max plan (counts toward its usage limits; the run log notes the API-equivalent figure, about $0.08); with an API key, roughly $0.02–0.05 per plan (Sonnet, ~2–3k tokens in and out). Not measured yet: both test plans were written by hand with `--plan`, because the `claude` CLI is not signed in on this machine.

## Limits, honestly

- The voice is Kokoro: clear and free, but plainer than a paid voice. The presenter is SadTalker: lips and head move, the body
  only breathes and sways (added in the page). For a more lifelike presenter, a paid avatar API (HeyGen, Hedra, OmniHuman) can replace stage 4.
- Sound is checked by measurement (loudness, effects' level under the voice, transcript of the finished file), not by listening.
- Facts in the script come from the model; read `script.txt` before you post.

## Publishing to GitHub

```bash
./publish.sh --dry-run   # build and scan the public copy, show what would change, push nothing
./publish.sh             # publish it as origin/main
```

The GitHub repository is a **cleaned copy** of the local `main`: no videos (they are in Google Drive, see `VIDEOS.md`),
no third-party screenshots or photos (each emptied `visuals/` folder gets a `NOTE.md`), no local user paths, and a
GitHub no-reply author. `publish.sh` scans the copy for keys and personal data and refuses to push if it finds any.
A git hook (`.git/hooks/pre-push`, local only) refuses to push anything except the `public` branch, so a plain
`git push` can never upload the private history.
