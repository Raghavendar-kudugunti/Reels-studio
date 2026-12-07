# Brief · Cortex Labs reels

Source: the challenge brief the user shared on 2026-12-06 ("02 / Build & Ship: Five skills, one chain") plus the client card.

## The client
| | |
|---|---|
| Company | **Cortex Labs** (beta, AI tools) |
| Product | Monitoring and evals platform for AI agents |
| Audience | Developers and founders |
| Character | **Trace**, a robot with a monitor face |
| Topic ideas | "Why your agent needs evals"; "RAG in 40 seconds" |
| Twist | **Real code types on screen in sync with the voice** |

## What has to be delivered
- **4 production-ready Reels**: 2 with the character, 2 without; each pair in its own style. No voice lag, no glitches.
- **One prompt, one finished Reel**: a main skill chains five skills, run as `./generate.sh "your topic" --mode character  # or motion`. It is run live in a demo.
- **Five skills**, each a reusable SKILL.md plus scripts (Claude Code, Codex or Antigravity):
  1. **Script**: a hook that stops the scroll in 3 s, one clear idea, ends with a call to action.
  2. **Storyboard**: per scene the line spoken, what is on screen, the motion, on-screen text and duration.
  3. **Voice**: natural English AI voice-over with word-level timestamps for syncing.
  4. **Render**: each scene built in HyperFrames, synced to the voice, exported as a 1080×1920 MP4.
  5. **Caption**: burned-in word-synced captions, and the post caption (hook, body, CTA, hashtags).
- **Submit**: a standalone HTML page or Next.js app with all the videos; the repo with a README (setup, how to run, time and cost per video); a LinkedIn or X post with one Reel.

## How it maps onto what reels-studio already does (reels/next-word)
| Brief step | Our step (CLAUDE.md) | Already proven on Next-Word | Gap for this brief |
|---|---|---|---|
| 1 Script | 2 Script | 9-beat spine, hook in the first line, fact checks | the brief wants a **CTA** at the end (Next-Word ended on "check.") and a 3 s hook rule |
| 2 Storyboard | 3 Storyboard | 33 rows: line, picture, motion, text, sound, time | add explicit **on-screen text** and **duration** columns as the brief names them |
| 3 Voice | 4 Voice | ElevenLabs + word timings, tightened to ~180 wpm | timestamps come from our Whisper pass; ElevenLabs' own timestamps would remove a step |
| 4 Render | 6–7 Picture, render | HyperFrames chosen, but the Next-Word reel was rendered from the animatic page | real HyperFrames scenes (Node ≥ 22.19 needed); **character rig**; **code typing synced to words** |
| 5 Caption | captions inside 3/6 | "token" captions synced to words | burned in by the render, plus the **post caption** text (hook, body, CTA, hashtags) |
| Main skill | — | each step was run by hand | `generate.sh "topic" --mode character|motion` chaining all five (not built yet, by request) |

## Modes and the four reels
- **motion** mode = the Next-Word format: one continuous dark UI world, analogy object, token captions, effects on words.
- **character** mode = the same format with **Trace** as the presenter inside the world: Trace reacts on the words, and its monitor face shows states.
- The twist fits both: code typing on screen word-synced (in character mode it can type on Trace's own face).
- Open: which topics go to which pair (two topic ideas were given for four reels), and whether each mode's two reels share one look.

## Decisions
- **Character (character-mode reels): Look B, "The lead"**, chosen by the user on 2026-12-06. Curly top bun, headphones around the neck, teal overshirt (#1F9E8F, shade #178074) over a white tee, skin #C98B62, hair #1F1714, dark trousers. Drawn by `figure(LOOKS[1], expression, pose)` in `reels/cortex-trace/character/human.html` (6 expressions, 6 poses). This is one character type; the user may add other types later.
- **Voice: female.** Candidates already found in ElevenLabs (English, educational): Nichalia Schwartz `XfNU2rGpBa01ckF309OY` (friendly, bright, 20s–30s American), Hope `WZlYpi1yf6zJhNWXih74` (calm, confident, clear), Abigail `7jQ3jNk3Fcw65sWUmzun` (warm, educational). Not chosen yet; price with `estimate_only` and ask before generating.
- **No reel is generated yet**, by the user's request.

## Status
- 2026-12-06: brief recorded; character exploration started (`reels/cortex-trace/character/`). No pipeline built, by the user's request.
- 2026-12-06: the user turned down a robot ("we don't need a robot face"): **Trace is a human cartoon presenter**, an original take on the flat big-head people in the David Zedan Meta reference (d3), not modelled on anyone in it. Three looks drawn in `reels/cortex-trace/character/human.html` (A builder: fringe, glasses, purple hoodie; B lead: bun, headphones, teal overshirt; C founder: beanie, beard, badge), each with 6 expressions and 6 poses, built from parts so faces and poses can change on spoken words. Character reels use a light flat set (wall + floor); motion reels keep the dark UI world. Robot options (`index.html`) are kept for reference only.
