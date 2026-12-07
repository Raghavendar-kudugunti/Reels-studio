# Short-form motion graphics kit — read me first

Analysis of 9 reference Shorts (David Zedan ×3, Varun Mayya ×3, 100x Engineers ×3) turned into rules an AI coding agent can follow to make a new, code-rendered vertical explainer in the same style.

## Workflow (follow in order; each step ends on its check)
1. **Pick the look** with [06_topic_to_look.md](06_topic_to_look.md). Done when the topic is classified and the analogy object is named.
2. **Write the script** with [02_content_and_scripting.md](02_content_and_scripting.md). Done when it fits the 9-beat spine, is 55–65 s at ~190 wpm, and every number is sourced or marked illustrative.
3. **Storyboard** every visual change, one row per anchor word, like [reels/next-word/storyboard.md](../reels/next-word/storyboard.md). Done when no row exceeds ~3 s without a new change. **Stop and get human approval here.**
4. **Record / time the voice** ([05_audio_sync.md](05_audio_sync.md)). Done when `words_tight.json` exists.
5. **Build** per [07_code_architecture.md](07_code_architecture.md) using the tokens in [03_visual_style.md](03_visual_style.md) and the motion rules in [04_motion_and_pacing.md](04_motion_and_pacing.md). Done when `npx hyperframes check` passes and snapshots match the storyboard.
6. **Render & verify**: scene-detect, seam frames, loudness −14 LUFS, no buried words.

## Files
| File | Holds |
|---|---|
| [01_reference_breakdown.md](01_reference_breakdown.md) | per-video hooks, beat maps, what all nine share |
| [02_content_and_scripting.md](02_content_and_scripting.md) | script spine, hook types, attention techniques, writing rules |
| [03_visual_style.md](03_visual_style.md) | the three looks: palettes, type, layout bands, caption system, metaphors |
| [04_motion_and_pacing.md](04_motion_and_pacing.md) | measured pacing, entrances/exits, camera, transitions, emphasis |
| [05_audio_sync.md](05_audio_sync.md) | measured audio, music bed, SFX rules, sync |
| [06_topic_to_look.md](06_topic_to_look.md) | decision procedure: topic → look → analogy → devices → sound |
| [07_code_architecture.md](07_code_architecture.md) | HyperFrames + GSAP + Three.js project, reusable components |
| [08_skills_and_tools.md](08_skills_and_tools.md) | every skill and tool per step: where installed, commands, lessons |
| [09_breakdown_zedan_gmail_agents.md](09_breakdown_zedan_gmail_agents.md) | frame-by-frame study of a 3D news explainer: hook, metaphor, every device, why it doesn't read as AI |
| [10_breakdown_claude_code_refs.md](10_breakdown_claude_code_refs.md) | shot logs of two screen-proof Shorts (one-click apps, 4 skills): presenter returns, captions, editor moves vs app motion |
| [11_breakdown_evidence_reels.md](11_breakdown_evidence_reels.md) | four "evidence" reels: real X posts and source cards as paper, few hard cuts, one palette and caption style per reel, numbers as objects; rules to adopt |
| [reels/next-word/storyboard.md](../reels/next-word/storyboard.md) | the proposed new video, 33 frames |

## Sources used
- `heygen-com/hyperframes` skills: hyperframes (contract, look, spec, captions, sound, vertical, explainer), motion-doctrine, seam-craft.
- `Mohcen56/ytb-research-skills`: video-breakdown, hook-machine, script.
- `Mohcen56/ytb-edit-kit`: edit, script-and-audio, shot KINDS, transcribe/tighten tools.
- `mattpocock/skills`: writing-for-agents (how these docs are structured), writing-beats (grounding each concept before a beat uses it).

## Ground rules
- Borrow grammar, never content: no clips, logos, characters or wording from the references.
- Real names and numbers only, or marked illustrative.
- Only media you have rights to.
