# 07 · Code architecture and rendering

## Stack
| Layer | Tool | Why |
|---|---|---|
| Composition + render | **HyperFrames** (`npx hyperframes`, HTML → deterministic MP4, headless Chrome seeks a paused timeline) | the engine both `ytb-edit-kit` and `hyperframes` skills target; frame-exact, editable |
| 2D motion | **GSAP** timelines registered as `window.__timelines["<id>"]` | eases, staggers, labels by word time |
| 3D fields (1,000s of objects) | **Three.js** `InstancedMesh`, drawn from `hf-seek` time | DOM can't hold 10k tiles |
| Diagrams / icons | inline **SVG** | crisp at 1080×1920 |
| Captions | caption host with word groups timed from `words_tight.json` | `hyperframes/references/captions.md` |
| Voice timing | `ytb-edit-kit/tools/transcribe.py` + `tighten.py` (faster-whisper) | word onsets drive every cue |
| QA | `npx hyperframes check`, `snapshot --review`, ffmpeg scene detection, `final_check.py` | |

Prerequisites: Node ≥ 22.19 (this machine has 22.17.1 → update first), FFmpeg (installed), Python 3.10+ (installed).

## Project layout
```
video-llm-next-word/
  SPEC.md                 # LOOK / MOTION / SHOTS / BANNED / QA (hyperframes spec.md template)
  ledger.json             # seam vector ledger (motion-doctrine), even for one continuous world
  index.html              # root: 1080x1920, data-fps=30, variables, scene hosts, <audio> voice/bed/sfx
  compositions/
    world.html            # the single continuous stage (camera group + sub-sets)
    captions.html         # all caption groups (data-track-kind="captions")
    subscribe.html        # mid-video subscribe gag overlay
  assets/
    voice.wav  words_tight.json  bed.mp3  sfx/*.wav  fonts/*.woff2
  src/
    cues.js               # word → time lookup: cue("rolls") returns onset seconds
    components/           # reusable builders (below)
```

## Reusable components (build once, reuse across videos)
| Component | Props | Behaviour |
|---|---|---|
| `Camera(group)` | keyframes `[{t, x, y, scale, rotX}]` | one transform on the stage group; `power2.inOut` between keys |
| `CaptionGroup` | words[], keyword index, look (A/B/C) | word-by-word white→grey, keyword selection box with handles |
| `KeywordBox` | target word span | handles first frame, box grows 120 ms `back.out(1.6)` |
| `MonoLabel` | text, anchor, leader angle | leader draws 150 ms, text types 20 ms/char |
| `Odometer` | from, to, digits | vertical digit strips, `power3.out` |
| `TileField` (Three.js) | count, cols, label fn, heights(t) | instanced tiles in perspective, per-tile height/colour from a pure `f(t)` |
| `ProbBars` | tokens[{text,p}] | bars rise to p, top one lit, re-sort animation |
| `Roulette` | bars, winner, spins | selector sweeps across bars decelerating onto the winner (seeded) |
| `PhoneUI` | text, suggestions[] | dark phone with keyboard + suggestion bar, typing cursor |
| `Dial` | value(t) | temperature knob with tick marks; drives `ProbBars` flatten/sharpen |
| `StampX` | target | red ✕ scale-in 100 ms + target desaturates |
| `SubscribeGag` | t0 | 👍 / SUBSCRIBE / 🔔 bar, cursor clicks like → subscribe → bell |

## Animation rules in code
- Everything is a function of timeline time: no `Math.random()` (use `seeded(i)`), no timers, no `repeat:-1`.
- Cue every tween with `cue("<anchor word>")`; never hard-code seconds in scene code.
- Eases: enter `back.out(1.6)` (≤ 300 ms) for chips/labels, `power3.out` for counters, `power2.inOut` for camera, exit `power2.in` at 75 % of entry.
- One hero move at a time; secondary moves 50–70 % distance, 100–200 ms later.
- Typography as CSS variables on root: `--ground`, `--ink`, `--dim`, `--accent`, `--ok`, `--bad`, `--font-ui`, `--font-mono`.

## Render & check loop
1. `transcribe.py voice.wav script.txt` → `tighten.py` → `words_tight.json`.
2. Build; `npx hyperframes check --json` → fix all errors.
3. `npx hyperframes snapshot --at <each beat's anchor>` → compare against the approved storyboard frames.
4. `npx hyperframes render -o renders/v01.mp4` (never overwrite; bump v02…).
5. Scene-detect the render vs planned changes; grab frames ±2 at every seam; `final_check.py` for loudness and buried words.
