# git word-diff: storyboard (for approval, not rendered yet)

- **Brief:** a puzzle reel for developers who know basic Git, using the exact voiceover and terminal text supplied.
- **Look:** the **Clean** (Pinterest-reference) style, with no human characters.
  - Off-white studio `#F1F1EE` with a faint 96 px grid and soft light in the centre.
  - Ink `#141518`, one warm accent (orange `#E8613C`), and a soft blurred ring as the only decoration.
  - git's own colours for the diff: red `#D9352B`, green `#1F9D55`.
- **Voice:** ElevenLabs "Joel – Inspiring American Male Narrator" (`Xju4Klbc1r0SkckSAl5Q`), once it's added to your account.
- **Length:** ≈ 24 s (54 words at ~165 wpm, plus the puzzle pause and the end hold). Times below are estimates; the render re-times every visual on the real voice.

## Verified terminal text
Checked with git 2.49 in a scratch repo:
```
$ git diff
-Send the report to all users on Friday.
+Send the report to active users on Friday.

$ git diff --word-diff
Send the report to [-all-]{+active+} users on Friday.
```
git prints `-Send` / `+Send` with **no space** after the sign; the brief shows `- Send`. The storyboard uses git's exact output.

## The terminal card (used in every shot)
- A white card 960 px wide with a 28 px radius and a soft shadow, centred at y ≈ 760.
- A slim title bar with three grey dots and `notes.txt` in small grey mono.
- Text is JetBrains Mono 40 px, left-aligned at x = 120. The two diff lines sit on the same baseline grid, 64 px apart, with identical size and indent.
- Diff lines have git's tint behind them: the `-` line on a pale red band, the `+` line on a pale green band. The sign characters are coloured too.

## Storyboard
| # | Time (est.) | Exact voiceover | On screen | Motion / emphasis |
|---|---|---|---|---|
| 1a | 0.0–1.8 | "One word changed here." | **Opens directly on the card**, both diff lines already visible; small grey `$ git diff` above them | No intro. The card is already in place on frame 1; only the light drifts. |
| 1b | 1.8–3.8 | "Who stopped getting the Friday report?" | Same card. "Friday" and "report" get no marks; nothing hints at the answer | Hold. The only change: a thin orange **thinking ring** starts at the top right of the card. |
| 1c | 3.8–5.4 | *(silence, 1.6 s)* | Same card | **The question hangs.** The ring completes one turn in 1.6 s (a timer for the viewer), and the card breathes very slightly (scale 1.000 → 1.006). Nothing else moves. |
| 2a | 5.4–6.6 | "Inactive users." | Same card; the ring fades | Nothing on the lines yet: the answer is spoken first. |
| 2b | 6.6–7.6 | "'All' became…" | On **"All"**: an underline draws under **all** in line 1 (red, 6 px, left to right in 0.25 s) | Only that word changes; the rest stays still. |
| 2c | 7.6–8.4 | "…'active.'" | On **"active"**: an underline draws under **active** in line 2 (green, same weight and speed) | Same. Both underlines stay. |
| 2d | 8.4–11.2 | "Easy to miss when Git shows the whole sentence twice." | On **"whole sentence twice"**: the unchanged parts of both lines dim to 35% for a moment, showing they are identical, then return | A slow dim and return over 1.2 s; the two underlined words stay at full strength. |
| 3a | 11.2–14.2 | "Next time, run git diff with the word-diff flag." | Below the card, a black pill types **`git diff --word-diff`** in white mono, letter by letter, finishing on "flag" | Typing only, no camera move. |
| 3b | 14.2–16.8 | "Watch those two lines collapse into one." | On **"collapse"**: the two diff lines slide together vertically and **merge into one line**. The words they share overlap exactly, and the changed words make room for `[-all-]{+active+}` | The one big move of the reel (0.6 s, ease in-out). It ends on the verified output: `Send the report to [-all-]{+active+} users on Friday.` |
| 4a | 16.8–19.6 | "Now you can read the sentence once…" | The single output line, centred, with `[-all-]` in **red** and `{+active+}` in **green**. **Brackets and signs stay visible**, so the change reads without colour too. | Hold. A soft highlight band sweeps the line once, left to right, on "read the sentence once". |
| 4b | 19.6–22.6 | "…and see exactly who gets the report." | Same line; on **"who"** a small green tick sits under `{+active+}` | Hold. |
| 4c | 22.6–24.0 | *(end hold)* | **Ends on the command:** the black pill `git diff --word-diff` sits alone in the middle, large enough to copy (64 px mono), with the output line small above it | Ends 1.2 s after the last word. |

## Captions
Captions are dark words at y ≈ 1640, with the key word in a black pill: *Friday*, *All*, *active*, *word-diff*, *collapse*, *once*. They follow the voice word by word. They never cover the terminal card, which stays the visual throughout.
- **Option:** turn captions off for Shot 1. Then the puzzle is only the terminal text and the spoken question, which makes viewers read the lines themselves.

## Sound (measured, not listened to)
- A soft key-tap bed while the command types (3a).
- A low "whoosh-click" on the merge (3b).
- One gentle tick when each underline lands (2b, 2c).
- Nothing during the 1.6 s puzzle pause: silence is the point.
- Mix at −14 LUFS, effects 10–16 dB under the voice.

## Not included, by design
No presenter, no human or cartoon character, no logos, no extra text beyond the supplied lines, the command and the captions.

## Needs your OK
1. Approve the storyboard. The render starts after that.
2. Add **Joel** to your ElevenLabs voices ("Add to my voices"). The voiceover uses about 330 characters (~$0.06).
3. Choose: git's exact `-Send` (as above), or `- Send` with a space like the brief.
4. Choose: captions on for Shot 1, or off so the viewer reads the puzzle cold.
