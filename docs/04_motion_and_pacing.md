# 04 · Motion, transitions, pacing, emphasis

Measured with ffmpeg scene detection (`select='gt(scene,0.3)'`) and 10 fps frame strips across transitions. Frame counts are at 30 fps.

## Pacing numbers (measured)

| Video | Length | Hard cuts | Avg shot | Words/min | Notes |
|---|---|---|---|---|---|
| d1 Zedan quantum | 144 s | 1 | 72 s | see 05 | one continuous camera; ~1 visual change every 1.5–2.5 s *inside* the shot |
| d2 Zedan server | 84 s | 2 | 28 s | | continuous; chapters = world swaps (globe → terminal → browser) |
| d3 Zedan Meta | 58 s | 0 | 58 s | | one cartoon room; props enter/exit |
| v1 Varun GTA | 95 s | 13 | 6.8 s | | long UI-stack explainer in the middle |
| v2 Varun Riemann | 79 s | 16 | 4.6 s | | chalk math segment 7–29 s with no cuts |
| v3 Varun lead→gold | 87 s | 39 | 2.2 s | | b-roll every ~2 s |
| x1 100x Claude math | 55 s | 14 | 3.7 s | | paper collage sections |
| x2 100x AGI | 69 s | 39 | 1.7 s | | fastest; stock b-roll per noun |
| x3 100x 16-yr-old | 48 s | 13 | 3.4 s | | tweet/UI proof cards |

**Rule that unifies them:** something new on screen every **1.5–3 s**. Zedan achieves it with *no cuts* (camera move, prop entrance, number tick, caption keyword box); Varun/100x achieve it with cuts. Choose one mechanism per segment, never both at once.

## Motion rules

### Camera (Look A — continuous world)
- One virtual camera for the whole film. Moves: slow dolly-in (scale 1.00 → 1.12 over 2–4 s), crane up/down to reveal a field (tilt 15–35°), lateral track along a row of objects, push *through* an object into its inside (exploded view: hardware layers separate vertically 40–80 px each).
- Ease: `power2.inOut` for camera travel, 0.8–2.5 s. Camera never stops fully while narration continues; holds are ≤ 0.6 s (the "stillness before climax").
- Depth: far rows blur (CSS `filter: blur()` only on generated layers, or Three.js DOF), near rows sharp.

### Element entrances
| Element | Motion (measured / est.) |
|---|---|
| Caption word | appears instantly on its word onset (hard switch, no fade); previous words dim to grey in 2 frames |
| Keyword box | frame 1: two corner handles appear; frame 2–4: box fill + outline grows from the word bounds (scale 0.9 → 1, `back.out(1.6)`, 120 ms) |
| Card / label (Look B) | scale 0.05 → 1.04 → 1.0 in 6–7 frames (`back.out(1.7)`) from its own centre |
| Mono label with leader | leader line draws (stroke-dashoffset) 150 ms, then text types on 20 ms/char |
| Number counter | digits roll like an odometer (each digit a vertical strip, `power3.out`, 400–900 ms); timelines scroll in sync with the count |
| Field of objects | stagger rise from below 20–40 px, 8 ms per item, diagonal wave from the focused object outward |
| "Wrong" item | red ✕ stamps in (scale 1.4 → 1, 100 ms) + item desaturates/greys |
| Highlight on documents | marker block wipes left→right behind the phrase, 250–400 ms, `power2.out` |
| Cursor (Look B) | oversized terracotta arrow glides on a curved path (`power2.inOut`, 400–700 ms), click = scale 0.85 → 1 over 80 ms, causes the next change on the same frame |
| Element morph (Pb→Au) | tile flips/fades colour 300 ms while the symbol cross-dissolves; numbers re-roll |

### Exits
Exit ≈ 75 % of entry duration. Old content leaves with the camera (pushed off-frame by the move), not by fading in place. In cut-based looks the exit *is* the cut.

### Transitions (between segments)
1. **Hard cut** on a sentence boundary (Look B/C default). Never a crossfade.
2. **Camera travel** to the next part of the same world (Look A default).
3. **Zoom-blur punch** (Varun, measured at v3 13.0 s): talking head pushes in 1.0 → 1.15 with motion blur over 4 frames, cut to black explainer on frame 5.
4. **Scale-burst of a card** to fill the frame, revealing the next scene inside it.
Use at most 2–3 transition types per film and repeat them.

### Emphasis toolkit (in order of strength)
1. Keyword box on the caption word (cheap, use on ~1 of 3 groups).
2. The number becomes the hero (big numeral, odometer roll).
3. Object reacts physically on the word (glows, rises, stamps ✕, unlocks).
4. Camera move lands on the word.
5. Mid-film subscribe gag or a full world swap (once).

## Banned (the references never do these)
Spins, glitch transitions, star wipes, shaky cam, idle floating/breathing loops, two unrelated elements entering at the same time, text moving while it is read, bouncy `elastic`/`bounce` eases.
