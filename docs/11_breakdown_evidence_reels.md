# 11 · Breakdown: "evidence" reels (batch 3, Dec 2026)

Four reels, analysed from contact sheets at 1 fps, scene-change detection and Whisper transcripts. The media stays local
(`research/batch3/`, gitignored); only this analysis is committed. Use their **grammar**, never their signature elements
(see "Original, not copied" in `CLAUDE.md`).

| Short name | Length | Words / wpm | Presenter | Hard cuts (scene > 0.25) |
|---|---|---|---|---|
| `riemann` (a maths proof made with Claude) | 65 s | ≈ 175 / 165 | a real woman, lav mic in hand, full frame 0–8 s and 61–65 s, bottom half in between | 4 |
| `sarvam` (an Indian lab's new model vs critics) | 65 s | ≈ 200 / 190 | an illustrated cartoon man, bottom third, ~12 poses | 2 |
| `repo` (a GitHub repo of AI projects) | 43 s | ≈ 120 / 170 | none | 2 |
| `blackfriday` (4 things to build before a deadline) | 67 s | ≈ 175 / 160 | none; a small pixel mascot hops between elements | 13 |

## What they share, and our generator does not

1. **Real evidence, on screen for 2–5 s, every time a claim is made.**
   - The real X post that started the story, screenshotted and laid on the frame like a paper card, slightly rotated, with drop shadow and sometimes a strip of tape.
   - Replies stacked under it, each sliding in on its word.
   - A blog or certificate quote, shown as a white card with source and date in small type; a highlighter sweeps the key sentence as it is spoken.
   - The product's own page or app, recorded or rebuilt, and a footer line naming the source (`x.com/...`, `sarvam.ai/blogs/...`).
   - Our generator only draws generic cards.
2. **Almost no hard cuts.**
   - Riemann: 4, Sarvam: 2, Repo: 2.
   - The frame is a persistent stage: the presenter or the layout stays, and evidence cards fly in, swap and morph on top.
   - "Cut on the word" means a new element lands on the word, not a new shot.
3. **One accent colour per reel, plus one paper colour.**
   - Riemann: amber on warm brown, with LED/dot-matrix numerals and icons (`167 YEARS`, `$880,000`, `250,000`, `NOV 21`).
   - Sarvam: orange on charcoal, with charts on cream paper.
   - Repo and Blackfriday: near-black that switches to an off-white "paper" theme a third of the way in.
   - We use the same green-on-black every time, which is why our reels look alike.
4. **Captions are not one style.**
   - Riemann: two tiers at the seam between evidence and presenter; a small white lead-in ("a computer checks") over a big amber payoff ("every single step").
   - Sarvam: top line, words appear as spoken, the key word inside a solid orange label.
   - Repo and Blackfriday: a top line with a serif-italic accent word inside a text-selection box (blue outline with handles), the rest sans.
   - Ours: always the green word with underline and caret, always at the same height.
5. **Numbers are objects.**
   - A waffle grid where 1 square is 1 billion parameters, lit squares for "only uses a small part of itself".
   - A star counter running up to 143K with its growth curve.
   - A pixel grid of 1–40 where the primes light up.
   - Bar charts that fill to the real benchmark values, with the subject's bar in the accent colour and a rotated "5th of 7" stamp.
6. **Sticker language.**
   - Rotated labels ("$1.5B startup", "fast & cheap", "about 1/6 the price"), stamps ("NO", "UNPROVEN", "ANSWER ✓"), a calendar tile with the date, and a numbered card stack for list items ("01 of 04").
7. **The presenter is a performer, not a talking head.**
   - Hand gestures land on beats: hands to cheeks on the shocking number, a raised finger on "but", palms out on "so".
   - Sarvam swaps illustrated poses on beats, which is cheap and expressive.
   - Riemann returns full frame for the last line.
8. **Shape of the script** (the same in all four):
   - Result first ("just got cracked", "has 143,000 stars", "one of the first replies asked: can it beat Claude Opus?").
   - Then the name of the thing, one concrete example walked through (what someone tried → what happened → the number), the twist ("but people are upset for a different reason" / "nobody understands why"), and a one-line verdict.
   - The CTA is a comment keyword, and only in creator reels.

## Rules to adopt

- **Evidence beat:** every factual claim gets a real artefact on screen for at least 2 s.
  - The artefact is an X post, a blog quote, a benchmark table or a product screen, with its source in small type.
  - If we can't get the real one, the storyboard says **capture needed**; never a mock presented as evidence.
- **Stage, don't cut:** keep one layout per act; bring evidence in as cards on top of it. At most one hard cut per act, used for the theme switch or the presenter's return.
- **Pick a palette per reel** from the story (the brand's colour, the paper of the source): accent + paper + dark. Never reuse the last reel's.
- **Caption style per reel:** choose from two-tier seam, label-on-key-word and selection-box accent. Keep our token style only for code topics.
- **Numbers become a picture** (grid, counter, bar, calendar) and land on the spoken number.
- **Presenter appearances:** open, the twist and the close. Between them, the presenter is either off screen or a small, gesturing cut-out at the bottom.

## In the generator (built Dec 7, 2026)

- `pipeline/plan_prompt.md`: research first, copy verbatim quotes, choose `theme` and `captions`, evidence beats first.
- `pipeline/capture.mjs`: screenshots the exact passage and the DOM boxes of each beat's highlight phrase; unverifiable quotes are dropped (`plan.py --fix-evidence`).
- `pipeline/template/reel.html`: themes, `seam`/`label` captions, scenes `evidence`, `phone`, `counter`, `strike`, `waffle`, `stamp`.
- Not built yet: `chart` (bar chart from real values) and X post cards from a user-supplied screenshot with a reply stack.
