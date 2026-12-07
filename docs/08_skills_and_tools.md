# 08 · Skills and tools

Every skill and tool used to make `reels/next-word`, where it lives, how to run it, and what went wrong the first time. Grouped by the step of `CLAUDE.md` that uses it. Commands assume the working directory is `C:\path\to\reels-studio`.

## What is installed where

| Thing | Where | Kind | Used in step |
|---|---|---|---|
| Style kit | `docs/00`–`07` | this project | 1–3 |
| Vendored skills | `vendor/<repo>/skills/<name>/SKILL.md` | copied files, read on demand (not auto-loaded) | 2, 3, 6 |
| Studio scripts | `tools/*.py`, `tools/render_reel.mjs` | this project | 4–7 |
| Whisper | `tools/.venv` (faster-whisper 1.2.1) + `tools/models/whisper-base.en` | this project | 4, 5, reference analysis |
| ElevenLabs | claude.ai connector, tools `mcp__…__creative_*` | your account, free tier | 4 |
| earshot | skill `~/.claude/skills/earshot`; CLI via `uv tool` (`earshot`, v1.0.0 with listen/measure/images extras) | user-wide | 5 |
| explainroo | Claude Code plugin `explainroo@explainroo` (user scope) + `npx --yes explainroo` (0.6.2); models in `~/.cache/explainroo` | user-wide | 6 (alternative engine) |
| Playwright | `playwright-core` 1.63 inside explainroo's npx cache (path printed by `npx --yes explainroo doctor`, "runs from") | borrowed | 7 |
| Artifacts | claude-artifacts tools (`publish_files`, `guide`) | Claude | 3 |
| Blender MCP | Blender 5.3 with the MCP add-on running; tools `mcp__Blender__*` (`execute_blender_code` runs bpy) | user's Blender app | 3, 6 (3D look) |
| Also available, not used yet | user skills `video-director` (directing coded videos), `real-sound` (licensed real recordings, music edits) | user-wide | 5, 6 |

Machine: Node 22.17.1, ffmpeg 9.0.1 (winget, on PATH), Chrome at `C:/Program Files/Google/Chrome/Application/chrome.exe`, Python 3.13, uv.

## Step 1–3 · Research, script, storyboard

**Reference analysis** (how `docs/01`–`05` and `09` were made; `vendor/ytb-research-skills/skills/video-breakdown/SKILL.md` is the method). Work in `research/<video id>/`:
```bash
uvx yt-dlp --no-playlist -f "bv*[height<=1920]+ba/b" --merge-output-format mp4 -o "ref.%(ext)s" --write-info-json "<youtube url>"   # fetch a Short (no install; uv runs it)
python -I -X utf8 ...                                                                              # read ref.info.json with utf8: descriptions hold emoji
ffmpeg -i ref.mp4 -vf "fps=2,scale=180:-1,tile=8x3:padding=4:color=white" sheets/ref_%02d.jpg     # contact sheets, 12 s each
ffmpeg -i ref.mp4 -vf "select='gt(scene,0.3)',showinfo" -an -f null - 2>&1 | grep -o 'pts_time:[0-9.]*'   # hard cuts
ffmpeg -ss 22.5 -t 1.6 -i ref.mp4 -vf "fps=10,scale=160:-1,tile=8x2" strip.jpg                   # motion at a transition
tools/.venv/Scripts/python -I tools/transcribe.py tx/ ref.mp4                                     # words + timings
tools/.venv/Scripts/python -I tools/analyze_reference_audio.py <dir>                              # music bed, SFX, loudness
```
Read every contact sheet as an image. Sound is inferred from measurements (voice is centred, so stereo side energy and gap levels reveal the bed).

**Skills to read** (all in `vendor/`):
- `ytb-research-skills/skills/script` — writing rules (one idea a sentence, "but/so" links, no AI clichés, proof notes). `hook-machine` — hook patterns. `video-breakdown` — studying new references.
- `ytb-edit-kit/skills/script-and-audio` — writing in visual beats; `edit` — pace and layout rules (something new every 2–3 s, nothing overlaps, text fits its box); `tools/edit_kit/KINDS.md` lists shot types.
- `mattpocock-skills/skills/writing-for-agents` — how docs like these are written; `writing-beats` — grounding each concept before a beat uses it; `grill-me` — interviewing the user one question at a time.
- `hyperframes/skills/hyperframes/references/{look,spec,story,types/explainer,types/vertical}.md` — the spec template, BANNED defaults, vertical safe zone (x 120–888, y 288–1248).

**Animatic page**: copy `reels/next-word/storyboard/index.html` (one `frame(i,p)` function draws each beat; `B` holds the beats; `WT` the word onsets; `SI` the first word index of each beat). Before the first publish of a session call the artifact `guide` (topic `pages`). Embed audio as a data URI (see rules in `CLAUDE.md`).

## Step 4 · Voice (ElevenLabs connector)

1. `creative_list_voices` (languages `en`, use case `informative_educational`) — free. Next-Word used **Bryan** `bPMKpgEe88vKSwusXTMU`.
2. `creative_generate_speech` with `model_id: eleven_v4`, `estimate_only: true` first (a 1,150-character script, 2 takes = 2,236 credits), then ask the user, then run it once (never call again to retry: it charges again). Light tags such as `[curious]`, `[amused]`, `[serious]` steer delivery.
3. `creative_get_generations` (free) gives each take's `preview_url`; download with `curl`.
4. Time and tighten:
```bash
tools/.venv/Scripts/python -I tools/transcribe.py reels/<n>/audio reels/<n>/audio/take2.mp3
KEEP='{"but": 0.4}' tools/.venv/Scripts/python -I tools/tighten_vo.py reels/<n>/audio/take2.mp3 reels/<n>/audio/take2.json reels/<n>/audio/take2_tight
ffmpeg -i take2_tight.wav -af "atempo=1.06,alimiter=limit=0.84:level=false" take2_final.wav   # only if still under ~175 wpm; never past 1.10
tools/.venv/Scripts/python -I tools/transcribe.py check/ take2_final.wav                      # then diff the word lists
```
`KEEP` (JSON, optional) keeps a longer pause before dramatic words; without it the Next-Word set is used. For a Blender reel, `reels/passkey/storyboard/retime.py` then aligns script to transcript and writes `blender/timing.json` (shot starts) and `storyboard/words.json` (caption words). Lessons: raw ElevenLabs takes ran ~158 wpm (Nichalia ~170) with ~12 s of pauses; the references run 177–208. The first tightening clipped word endings (temperature → "temper"); the re-transcription diff caught it. Whisper writes "ChatGPT" as "Chad GPT": a transcription quirk, not the voice.

## Step 5 · Sound effects (earshot)

Load the `earshot` skill and follow it. What worked for Next-Word:
```bash
earshot make --spec reels/<n>/sfx/sfx_spec.json -o reels/<n>/sfx/kit        # one call for the whole family
earshot make "typing on a keyboard, 1.6 seconds" --sound type/mechanical --events 9 --dur 1.6 -o kit/typing.wav
earshot sounds --search ratchet                                               # find a learned sound
```
- Read every line: only `clean` files are usable (ratchet take 2 failed its audit); `--events N` makes a row (typing without it was one keystroke); `dur` is not followed by every design (trim in the mix instead).
- Real recordings that fit explainers: `stamp/press` (✕, MADE UP), `water/drop` (comic beat), `ratchet/wrench` (dials). Motion family: `thump/door` pops, `tick/key`, `whoosh/sweep`, `whoosh/fast`, `rise/breath` into `logo/bag` for the final hit.
- Place with a copy of `tools/mix_sfx.py` (cue list = word onsets; `onset` for hits, `peak` for whooshes and ratchets, `end` for the riser). Next-Word: 37 cues, effects 7.5–15.5 dB under the voice, mix −14.8 LUFS / −1.2 dBTP, transcript of the mix = all 191 words.
- Listening checks (`earshot timeline --cues`, `sheet`, `critique`) need the models (~1.1 GB, `earshot doctor --fetch`); not downloaded yet. Check sync on the effects-only stem: on the full mix the voice sits on every cue and fakes perfect sync.
- No music bed yet; every reference has one (`docs/05_audio_sync.md`). earshot has only three short loops; `real-sound` covers licensed music.

## Step 6 · Picture

- **HyperFrames** (planned final engine, `docs/07_code_architecture.md`): read `vendor/hyperframes/skills/hyperframes/SKILL.md` first, then `motion-doctrine` (vector law, no idle wobble), `cut-the-curve`, `seam-craft`, `captions-overlay`. Its CLI needs **Node ≥ 22.19**; this machine has 22.17.1, so update Node before the first `npx hyperframes`. `reverse-any-video` is a paid clone tool: not for this studio's original reels.
- **explainroo** (installed alternative): load the `explainroo` skill; `npx --yes explainroo docs`; formats `vertical-short`, looks incl. `midnight`; it makes its own music and effects and can take ElevenLabs voice (`explainroo connect elevenlabs`, its own key) or a recording. It adds an explainroo.com watermark unless `"watermark": false`.

### Blender (3D world, Look A "dark 3D studio")
Worked example: `reels/passkey/blender/`. Blender must be open with the MCP add-on connected.
- `build_scene.py` (+ `build_extras.py`) builds the whole world in its **own scene** (`Passkey`), so the user's default scene is never touched; re-running rebuilds only that scene.
- `shots.py` is the single source of truth: one dict per shot (anchor word, camera via `cam(target, dist, yaw, pitch)`, object states, picture/motion/sound notes). Values can be `[(fraction, value), ...]` waypoints for moves inside a shot.
- `state.py` applies states (defaults captured after build, reset before each shot); `render_stills.py` renders one still per shot: run it through `execute_blender_code` with `exec(open(r".../render_stills.py").read())`, setting `STILL_PCT` (25 for checks, 50 for the storyboard) and `ONLY=[ids]` first. 16 stills at 50 % fit in one call.
- `storyboard/make_storyboard.py` writes `storyboard.md` and the animatic page (`template.html` → `index.html`, stills embedded as JPEG data URIs).
- Lessons: `bpy.ops.object.transform_apply()` defaults to location **and** rotation too; pass `location=False, rotation=False, scale=True` or every part pivots around its parent. Hide props by scaling to 0.001 so they can pop in with animation. A 9:16 camera only fits ~3 m across at 6 m: wide "both sides" shots need a side angle (yaw ±70°) so the objects line up in depth. Captions are not drawn in Blender; they go over the frames afterwards.

### Character reels in HTML (no Blender)
Worked example: `reels/docker/`. Trace (Look B) is drawn by `reels/cortex-trace/character/trace.js` (extracted from `human.html`: `body(L, pose)` + `head(L, expression)`, `L = LOOKS[1]`). The reel is `page/reel.src.html`, a pure function of time (`window.DUR`, `FPS`, `seek(t)`, `READY`, the `video-director` contract); every beat is the onset of a phrase in `page/words.json`, so swapping in the real voice's word timings retimes the whole film. `python -I page/build.py` injects Trace + words into `page/reel.html`. Captions measure each word with a canvas in the real font (estimating width per character overlapped words).
`node tools/render_seek.mjs <pw dir> <page.html> --stills <dir> <t1,t2,...>` renders stills; `--video <out.mp4> [audio.wav]` renders the film.

### AI presenter as animated stills (worked example `reels/mcp-connectors/`)
- Free ElevenLabs plan: **talking-video models are refused** ("video generation needs a paid plan"), and there is a **daily image limit** (hit after 3 images). Price with `estimate_only` first; a refused node is not charged.
- `gpt-image-2.5-sunburst` defaults to **16:9 and makes one image per call** whatever `generations_count` says. Create the node with `creative_add_flow_node` + `model_parameters {"aspect_ratio":"9:16"}`, then `creative_run_flow_nodes`, so no landscape run is wasted. 1K at 9:16 is 720×1280 (190 credits).
- Same face in a new pose: wire the portrait's node into a `gemini-2.5-flash-image` node (`connect_from`), 9:16, about 267 credits. Editing from a reference costs more than a fresh image.
- Free fallback for an extra beat: an ffmpeg crop of the portrait (`crop=450:800:135:60,scale=1080:1920:flags=lanczos`), desaturated in the page.
- The page draws stills with drift only (no lip-sync): keep the face small or on a gesture while she talks. Recording slots (`slot()` in `page/reel.src.html`) mark each screen capture the user supplies, with its end state and a progress bar.
- `page/build.py` embeds stills (JPEG) and the mix as data URIs; earshot kits can be reused across reels (`sfx/kit` copied from Docker).

## Step 7 · Render and check

```bash
node tools/render_reel.mjs "<playwright-core dir>" reels/<n>/storyboard/index.html reels/<n>/sfx/vo_mix.wav reels/<n>/renders/<n>_v01.mp4 30
ffmpeg -i out.mp4 -vf "select='not(mod(n\,60))',scale=180:-1,tile=8x4" sheet.jpg                         # whole-reel sheet
ffmpeg -i out.mp4 -vf "fps=2,crop=1080:300:0:220,scale=360:-1,tile=4x16" capband_%d.jpg                  # caption band every 0.5 s
ffmpeg -i out.mp4 -af ebur128=peak=true -f null -                                                       # loudness
```
`node tools/screenshot_page.mjs <playwright-core dir> <page.html> full.png [after.png "<selector to click>"]` checks any local page (and its console errors) when the browser pane cannot open files in this folder; read the PNG as an image.

`render_reel.mjs` drives Chrome frame by frame through the page's scrub control (1,925 frames ≈ 3–4 min) and muxes H.264 + AAC. The caption-band scan found the one overlap in v01 (the chat bubble crossing the caption during a pan).

## One-command generator (`./generate.sh "topic" --mode character|motion`)
The studio steps above, automated for fast reels (no storyboard approval stop; for a flagship reel use the manual steps). Code in `pipeline/`, usage and setup in `README.md`.
- Stages: `plan.py` (Claude writes `plan.json`: beats with `say`, `keys`, `host`, `scene` from 12 types; `--plan` takes a hand-written one, examples in `pipeline/examples/`) → voice (`tts_elevenlabs.py` with `ELEVENLABS_API_KEY` from `.env`, else `tts_kokoro.mjs`, Kokoro from explainroo's cache) → `tools/transcribe.py` → `align.py` (script words keep spelling, Whisper gives times; item reveals on their `on` word) → `host.py` (character: SadTalker per presenter segment, frames into `page/host/`) → `build_page.py` (injects into `template/reel.html`) → `mix.py` (cues from the same timeline, gain + limiter to −14 LUFS) → `tools/render_seek.mjs` → `check.py` (transcript of the MP4 vs script) → `gallery.py` (`gallery/index.html`).
- `python serve.py` (port 8767) adds a Generate panel to the gallery: POST /api/generate runs generate.sh in Git Bash (never WSL bash), the page polls /api/jobs/<id> and swaps in the rebuilt gallery. It serves only gallery/ and reels/*/renders/*.(mp4|jpg|json).
- Lessons: a shell script cannot use the ElevenLabs MCP connector, so it needs an API key; keys live in `.env` (gitignored). Never edit `generate.sh` while a run is going: bash reads it as it runs and the run dies. Kokoro at speed 1.1 read 148 wpm, 1.25 reads ~187. ffmpeg `loudnorm` linear mode fell back to −16 LUFS; measure + gain + limiter hits −14.2…−14.7. Whisper writes numbers as digits, so the check compares letter streams with numbers spelled out. `claude -p` is not signed in on this PC (the desktop app's login is separate).
- Measured (RTX 2050, local): motion reel ≈ 4 min; character reel ≈ 13 min, of which SadTalker ≈ 10 min for 12.6 s of presenter.
- Evidence style (Dec 7, 2026): `capture.mjs` finds the plan's verbatim quote in the page DOM (whitespace/quote-normalised), screenshots a full-page clip around it (document coordinates: viewport-relative clips failed once the page scrolled) and stores per-phrase line boxes, so the highlighter covers only the words of that beat. x.com and openai.com refuse automated browsers: never work around that; ask the user for screenshots. Worked example of the look, hand-directed: `reels/ai-crypto-2027/`.
- Publishing (Dec 7, 2026): GitHub `Raghavendar-kudugunti/Reels-studio` is public and gets only `./publish.sh` output: a commit per publish on branch `public`, built from main's files minus videos/audio and third-party images, with local paths scrubbed. Never push `main` (the pre-push hook blocks it). Videos: Google Drive folder "reels-studio renders", links in VIDEOS.md, shared view-by-link; the Drive connector uploads only files under ~7 MB, so bigger renders go up as two-pass re-encodes at ~6.3 MB.
