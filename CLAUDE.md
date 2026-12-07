# reels-studio

Code-made vertical explainer reels (1080×1920, ~60 s) in a style learned from 9 reference Shorts (David Zedan, Varun Mayya, 100x Engineers). `docs/` is the shared style kit; each reel lives in `reels/<name>/`. `reels/next-word/` is the finished first reel and the worked example for every step below.

## Making a reel: steps, the skill for each, and when the step is done

Read the pointer's file when its step starts, not before.

1. **Look**: classify the topic and pick look, sub-world and analogy object with `docs/06_topic_to_look.md`. Done when the look, the analogy object and the reason are written at the top of `reels/<name>/storyboard.md`.
2. **Script**: write it with `vendor/ytb-research-skills/skills/script/SKILL.md` and `.../hook-machine/SKILL.md`, shaped by `docs/02_content_and_scripting.md`. Done when it fits the 9-beat spine, runs 55–65 s at ~180–190 wpm, and every number is sourced or marked *illustrative*.
3. **Storyboard**: one row per visual change on its anchor word, as in `reels/next-word/storyboard.md`; visual rules in `docs/03_visual_style.md` and `docs/04_motion_and_pacing.md`. Publish an animatic page with the artifact tools (copy `reels/next-word/storyboard/index.html`). Done when no row runs past ~3 s without a change. **Stop for the user's approval here.**
4. **Voice**: ElevenLabs connector (`creative_generate_speech`, `eleven_v4`; price with `estimate_only` and ask before spending credits). Then `tools/transcribe.py` → `tools/tighten_vo.py` → transcribe the result again and diff. Done when the diff is empty and the voice is 175–190 wpm at about −14 LUFS.
5. **Sound effects**: the `earshot` skill (`earshot make --spec`), placed on word onsets with a copy of `tools/mix_sfx.py`. Done when every file reads `clean`, the effects sit 8–16 dB under the voice, and a transcript of the mix still has every word.
6. **Picture**: HyperFrames (`vendor/hyperframes/skills/hyperframes/SKILL.md`, motion law in `.../motion-doctrine/SKILL.md`), the `explainroo` skill for its own looks, or **Blender via its MCP** for the dark 3D studio look (worked example `reels/passkey/blender/`); an AI-generated presenter as animated stills plus screen-recording slots: `reels/mcp-connectors/page/`. Animatic-only: `tools/render_reel.mjs`. Done when the render is checked frame by frame (contact sheet, caption band every 0.5 s, no overlaps).
7. **Deliver**: MP4 to `reels/<name>/renders/<name>_vNN.mp4` (never overwrite; bump the version), send it with SendUserFile.

**Publishing:** GitHub gets only `./publish.sh` (cleaned copy); never `git push` main. Videos go to Google Drive, linked from `VIDEOS.md`.

**Fast path:** `./generate.sh "topic" --mode character|motion` runs steps 2–7 unattended (no approval stop); see `README.md` and `pipeline/`.

All commands, install state and the lessons behind each rule: `docs/08_skills_and_tools.md`. Read it before the first tool call of a step you have not done in this session.

## Standing rules

- **Original, not copied**: borrow the references' grammar (pacing, structure, one-object metaphors), never a signature element as-is. The keyword caption style is our own "token" style (green picked word, drawing underline, typing caret), described in `reels/next-word/storyboard.md`.
- **Measured, not heard**: you cannot hear audio. Report sound as measurements (LUFS, dB under the voice, transcript diff) and say it was not listened to.
- **Credits are the user's**: ElevenLabs is on the free tier (10,000 characters a month). Price first, then ask.
- **Artifact audio must be embedded** as a `data:audio/mpeg;base64,...` URI; a separate audio file next to the page is blocked by the page's security policy.
- Paths in bash: Windows-style absolute paths; guard variables in `rm` as `"${VAR:?}"`.
