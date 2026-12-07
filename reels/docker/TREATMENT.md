# How Docker works · treatment

**Idea (one sentence):** Trace turns "it works on my machine" into a recipe that bakes into one sealed box (an **image**) that runs identically anywhere as a **container**, sharing the host's **kernel** instead of hauling a whole operating system, so the viewer finally gets why Docker ends that excuse.
**Promise (on screen by 3 s):** "It works on my machine." + **Docker**
**Hook (0–3 s, sound off):** `"It works on my machine."` at 96 px over Trace shrugging between a laptop with a green ✓ and a server with a red ✗; `Docker` label lands by 2.8 s at 64 px. CTA: none (ending line "ship the image").
**Terms (said and shown):** Docker · Dockerfile · image · container · kernel (+ virtual machine as the foil)
**Audience · channel:** developers and founders (Cortex brief audience) · Reels/Shorts · muted autoplay, phone
**Spec:** 1080×1920, 30 fps, ~58 s (voice-led; final length = tightened VO + 0.6 s) · deliverables: MP4, storyboard page

## Benchmark
- David Zedan's flat-cartoon business explainer (our ref d3): learn presenter inside one set, props entering on their nouns, one object per idea · don't take his characters, caption box or set.
- Cooking-show recipe cards (print and TV): learn the card that fills line by line, ingredients that go into one sealed container, the "here's one I made earlier" duplicate · don't take any show's branding.

## Structures considered
1. **One kitchen-counter set, presenter-led:** Trace at a counter; the Dockerfile is a recipe card that types real code; the image is a sealed lunchbox; containers are opened boxes that run. **Chosen:** every Docker word maps onto a thing you've touched (recipe, sealed box, the one stove everyone shares), and one set gives continuity.
2. Shipping port with cranes: rejected, it is Docker's own logo metaphor and the genre cliché.
3. Split screen laptop vs server: rejected, static, two worlds, no hero move.

## Dials
Clock: **voice** (ElevenLabs female, Nichalia, same as the studio's character voice) · Continuity: **morph chain** in one set (one hard cut: the final bookend) · Register: **handmade/playful presenter on an editorial base**, 30 fps, character springs ζ 0.6, UI ζ 0.85 · Text policy: **in-world labels** (card, terminal, box labels) + our token captions as subtitles.
Constant the eye holds: Trace at screen-left behind the counter, and the **lunchbox** (the image) once it exists.
Accent `#2F6FED` (blue) = **the packaged thing: image and container**. Red `#E5484D` = breaks, green `#2FA36B` = works. Ground: wall `#EFE9E1`, counter `#DCC9AE`, ink `#26262E`. Type: Inter Tight 800/600 (display/UI), JetBrains Mono 500 (code).

## Arc
Hook 0–3 s: laptop ✓ / server ✗, Trace shrugs · Turn ~30 s: "But here's the part people miss" (Trace stops, room dims a step) · **Hero moment = payoff ~37 s:** three tall virtual-machine towers each carrying a full OS **melt their OS layers into one wide shared base labelled "host kernel"**, and the containers sit light on top (the native trick: three objects become one). Loudest non-voice hit lands in the pause before "That's why…".
Arc quantity: working machines ✓ = 1 of 2 (hook) → 3 of 3 (end); identical containers 1 → 10.
Ending answers the opening: same laptop + server, now both ✓, the server's ✗ flips to ✓ (done right the second time).
Actions that must be seen: code typing in sync with the words; the card baking into the box; the box opening into a running container; 10 copies popping in with accelerating rhythm; the OS layers merging.
Cast: **Trace** (Look B: curly top bun, headphones, teal overshirt), screen-left, faces right; expressions on words: shrug/worried (hook), pointing (explains), typing (Dockerfile), thinking (turn), proud/thumbs (end).

## Beat sheet (times ESTIMATED until the voice is rendered)
| # | VO (anchor) | What happens | Reads | Transition out |
|---|---|---|---|---|
| 1 | "**It works on my machine.**" | laptop ✓, server ✗, Trace shrugs; hook text 96 px | hook text, ✓/✗ | camera holds |
| 2 | "…**Docker** is how you stop saying it." | label `Docker` drops onto the wall sign | name | — |
| 3 | "Your **app** never runs alone." | small box `app.py` on the counter | app | tags orbit it |
| 4 | "language **version**, **libraries** and **settings**" | three tags pop in, one per word | 3 tags | — |
| 5 | "laptop has one set… server has **another**… So it **breaks**." | laptop shows `Python 3.12`, server `Python 3.8`; app on the server cracks red | versions, crack | tags fly back |
| 6 | "Docker **packs** them together." | the tags snap into the app box | — | card slides in |
| 7 | "you write a recipe, called a **Dockerfile**." | recipe card titled `Dockerfile`; Trace types | term | — |
| 8 | "Start from **Python**. Copy in my **code**. **Install** what it needs. Then **run** it." | `FROM python:3.12-slim` / `COPY . /app` / `RUN pip install -r requirements.txt` / `CMD ["python", "app.py"]` type one per sentence | each line | — |
| 9 | "**docker build** bakes that recipe into an **image**" | terminal line types; card + app slide into the press; a sealed blue lunchbox drops out | term | box to centre |
| 10 | "a sealed, **read-only** snapshot…" | box x-ray: layers python / libraries / code; lock tab `read-only` | layers | — |
| 11 | "**docker run** starts that image as a **container**." | terminal line; lid lifts, the app inside runs (status dot green) | term | — |
| 12 | "Start **ten**, and all ten are **identical**." | 9 more pop into a grid, intervals halving; counter 1 → 10 | count | grid shrinks away |
| 13 | "But here's the part people **miss**." | Trace thinking; set dims one step; short silence | — | — |
| 14 | "A container is **not** a tiny computer." | mini computer next to a container gets a red ✕ | ✕ | — |
| 15 | "A **virtual machine** carries a whole **operating system**." | three tall towers: app / libs / **full OS** (heavy grey) | term, tall OS | — |
| 16 | **HERO** "Containers share the host's **kernel**…" | the three OS slabs slide down and **merge into one wide base `host kernel`**; small blue containers sit on top | term | — |
| 17 | "start in **seconds**, and one machine can run **many**." | more containers fill the base fast | — | — |
| 18 | "Same image on your **laptop**, on the **server**, on your **teammate's** machine." | one box copies onto 3 machines | 3 machines | — |
| 19 | "Same **result**." | three green ✓ in a row | ✓✓✓ | hard cut |
| 20 | "…**ship the image**." | bookend: laptop ✓ + server ✓; Trace thumbs-up holding the box | end line | end |

## Sound plan
Voice-led; no music bed in v1 (DECISION below). SFX with earshot, on word onsets: soft pops (tags, copies), key taps (code, shaped to each line's typing), a press thump + seal click (build), lid click + small whirr (run), a ratchet of ticks accelerating (ten copies), one low hit in the pause before "That's why" (hero), a bright chime on the three ✓ (payoff of the bookend). Effects 8–16 dB under the voice; mix −14 LUFS, ≤ −1 dBTP.

## Truth
See FACTS.md. Version numbers on screen (3.12, 3.8) are *illustrative*; "starts in seconds" is said, not shown as a number.

## Risks / least-sure-about
- The kernel merge must read in ~2 s; it gets the longest hold in the film.
- Trace's poses are discrete drawings (6 poses); motion comes from springs on position, head tilt and pose swaps on words, not limb animation.

## DECISIONS
- DECISION: kitchen/recipe metaphor, not shipping containers, because the port is Docker's own logo and the genre cliché.
- DECISION: light flat set (character mode, per the Cortex brief notes), dark code card for contrast.
- DECISION: no music bed in v1 because earshot's loops are short; effects + voice only, a bed can be added after.
