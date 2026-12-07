# 03 · Visual style, palette, typography, layout

Measured from frames of the 9 references (720×1280 source, values scaled ×1.5 to a **1080×1920** build canvas). "Measured" = sampled pixels / boxes. "Est." = eyeballed from contact sheets.

The three channels are three different *looks* but share one **grammar**: one subject, centred, one idea per frame, captions synced to the word, and the keyword visually marked. Pick the look per topic with [06_topic_to_look.md](06_topic_to_look.md).

---

## Look A — "Stage" (David Zedan)

A single continuous animated world per video. Zero or near-zero hard cuts (d1: 1 cut in 144 s, d3: 0 cuts in 58 s). The camera moves through one set.

### Frame layout (measured)
| Band | y range @1080×1920 | Content |
|---|---|---|
| Top bar | 0 – 188 | solid black, channel logo 96 px top-left |
| Stage | 188 – 1568 | the animated world (≈ 1080×1380, a near-4:5 window) |
| Bottom bar | 1568 – 1920 | solid black / continuation of dark scene; platform UI lives here |

Captions sit **inside the stage, top third** (y ≈ 380–420), never at the bottom. On light sets (d3 cartoon) captions move to y ≈ 1300 as a dark pill.

### Palette (three sub-worlds, same grammar)
| World | Used for | Ground | Ink | Accent(s) |
|---|---|---|---|---|
| Dark 3D hardware (d1 quantum) | physics / hardware | `#000000` | `#FFFFFF` / dim `#8A8A8A` | magenta glow `#E040C8`, warm gold metal `#ECC39E` `#C8AC84` |
| Dark UI / terminal (d2 server) | cybersecurity / software | `#0E0E10` → `#16171B` | `#F4F4F2` | terminal green `#3DDC84`, alert red `#FF4D4D`, earth-blue rim `#2F6BFF` |
| Flat cartoon room (d3 Meta) | business / people / money | wall `#E9E9E6`, floor `#D8C3A0` | `#111111` | Meta blue `#2F6FE4`, NVIDIA green `#2BA84A`, stamp red `#E0413A`, orange card `#F08A3C` |

### Caption system (signature)
- Face: geometric sans, Medium/Semibold (≈ Google Sans / Inter Tight look). Size ≈ 45 px @1080 (measured 30 px @720).
- Words appear one at a time. **Spoken word = white `#FFFFFF` bold; already-spoken words = grey `#8A8A8A` regular**; 1–2 lines, ≤ 5 words.
- **Keyword box**: the key word gets a navy fill `#1B2A4A` at ~80% + 1.5 px blue outline `#4C7DFF` + two small round handles (top-left, bottom-right), like a selected text box in a design tool. Appears on 1 of ~3 caption groups.
- Light-set variant (d3): black rounded pill `#111` with white bold text, unspoken remainder in grey.

### Visual elements & metaphors
- **Everyday analogy object** carries the abstract idea: suitcase combination lock = password/answer search (d1); a slot of sticks rising = probability amplitude; a voting machine & coin-stack shares = voting power (d3); a server rack + globe = "open to the internet" (d2).
- **Scale by repetition**: one object → a field of 1,000 copies (grid recedes in perspective) to show "all possibilities".
- **Small mono labels with leader lines**: `0.1% EACH`, `ROUND 1 · 0.9%`, `500 ON AVERAGE` — 10–12 px caps @720 (≈ 16 px @1080), letter-spaced, white, thin 1 px leader.
- **UI recreations**: terminal windows, browser windows with certificate viewers, cert transparency log tables — drawn clean, monochrome with one accent.
- **Selection brackets** `⌜ ⌟` around the focused object; red ✕ for "useless/wrong".
- **Mid-video subscribe gag** (≈ 30–45 % into video): YouTube-style 👍 · SUBSCRIBE · 🔔 bar, a cursor clicks like → subscribe (turns grey "SUBSCRIBED") → bell. Lives above the caption and never stops the explanation.
- **End**: question to the audience + two vote pills (`GENIUS` green / `PROBLEM` red) + comment box (d3) — a comment-bait CTA.

### Lighting & depth
Dark worlds: single soft key from above, strong falloff to black at stage edges, depth-of-field blur on far rows, glow only on the "active" element (the one the line is about). Flat world: no shadows except contact ellipses, flat fills, 2–3 px dark outlines.

---

## Look B — "Paper collage" (100x Engineers, x1)

Talking-head (top or full) interleaved with full-frame paper-collage explainers.

| Token | Value |
|---|---|
| Ground | warm paper `#E2D8CB` (measured) |
| Card | off-white `#FAF8F4` with a hard black 2 px offset shadow edge (bottom/left) |
| Ink | `#1A1A1A` |
| Accent | terracotta `#D9735A` (cursor, highlights, photo plinths, pixel mascot) |
| Caption pill | `#6C5D55` warm grey, white text, ≈ 30 px @1080, bottom ≈ y 1150 |
| Display | high-contrast serif (Lora / Source Serif look), 60–90 px |
| Formula / code | serif italic in "Excel fx" input boxes |

Elements: tilted paper documents (arXiv-style page) with a highlighter swipe; ruler timeline with year flag; oversized terracotta cursor that points, clicks and drags; cut-out B/W photo on a tilted terracotta rhombus plinth; padlock icon that unlocks; pixel-art mascot; quote card with big serif open-quote.

## Look C — "News cut" (Varun Mayya; also x2/x3)

| Token | Value |
|---|---|
| Hook layout | top half = title graphic on black, bottom half = presenter (split at y ≈ 960) |
| Title | ultra-heavy condensed caps (Anton / Bebas look), white, sometimes chrome/gradient fill (GTA logo) with a thin italic subtitle |
| Captions | tiny (≈ 26–30 px @1080) single phrase; either white on 70% black chip, or **yellow `#F5F000`** pixel-ish sans on pure black, at y ≈ 1400 |
| Ground for graphics | pure black `#000` |
| Proof artifacts | tweets, news pages, papers on black; key phrase **highlighted with white or orange marker block** |
| Explainer bits | element tile (Pb → Au morph), chalk-hand formulas (`ζ(s)`) with handwritten annotations + arrows, white line-art orbits/spirals |
| B-roll | full-bleed photo/video (stock / AI) every 1–2 s |

---

## Typography rules (all looks)
1. One display face + one caption face + one mono label face. Never more.
2. Caption ≤ 5 words per group, ≤ 2 lines, centred, width ≤ 900 px.
3. Numbers are the hero when the line is a number: set the number 3–6× caption size (`12s`, `74.0`, `13%`, `47 years`).
4. Minimum readable size 28 px @1080; mono labels may go to 18 px only as secondary annotations.

## Layout rules
- One subject centred; the subject fills ≥ 40 % of the stage height.
- The caption never covers the subject: it sits above it (Look A) or below it (B, C).
- Inside the 9:16 safe band: x 120–888, y 288–1248 for anything that must be read.
