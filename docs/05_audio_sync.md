# 05 · Audio and sync

Claude can't hear, so sound was **measured**, not heard: integrated loudness (ffmpeg `ebur128`), level and spectrum inside speech gaps (from whisper word timings), stereo side-vs-mid energy (voice is centred, so stereo energy = music/SFX), and spectral-flux onsets that don't line up with word starts (= likely SFX). Treat the conclusions below as inferred.

## Measurements
| Video | Loudness | Gap level (no speech) | Bass vs mid in gaps | Stereo | Onsets on cuts |
|---|---|---|---|---|---|
| d1 Zedan | −14.2 LUFS | −27 dB | +19 dB (bass-heavy) | mono | 1/1 |
| d2 Zedan | −14.0 | −25 dB, very uneven (σ 6.9) | +14 dB | mono | 2/2 |
| d3 Zedan | −14.2 | −21 dB | +18 dB | stereo | — |
| v1 Varun | −11.9 | −17.5 dB | +10 dB | stereo | 3/13 |
| v2 Varun | −11.1 | −18 dB | +15 dB | stereo | 3/16 |
| v3 Varun | −18.3 | −24 dB | +10 dB | stereo | 11/39 |
| x1 100x | −16.2 | −24 dB | +12 dB | stereo | 6/14 |
| x2 100x | −16.9 | −23.5 dB | +7 dB (brighter) | stereo | 12/39 |
| x3 100x | −13.8 | −19.5 dB, uneven | +8 dB | stereo | 9/13 |

## What that means
- **Every reference has a continuous music bed**: no gap drops to silence.
- **Zedan**: quiet, dark, bass-heavy drone/pad ~16 dB under the voice, mastered to −14 LUFS, mono. Uneven gap levels in d2 = hits/whooshes in the pauses (scene swaps, attack impacts). Every on-screen action gets a small sound; on light sets (d3) a lighter, plucky bed.
- **Varun**: louder, mid-rich bed only 6–8 dB under voice, hot master (−11 LUFS); sounds on about 1 cut in 4 (impact/whoosh on big reveals, not every cut).
- **100x**: brighter, upbeat bed ~5–6 dB under voice; a whoosh/swish on most cuts (x3: 9 of 13).

## Rules for a new video
1. Voice is the clock. Every visual change starts on its anchor word's onset (from word timestamps), sound effects peak **one frame after** the picture.
2. Bed: Look A → dark ambient pad, −16 dB under voice (HyperFrames volume ≈ 0.14), low-passed; Look B/C → light pulse, −8 dB under voice.
3. SFX palette (≤ 6 kinds, 2–3 takes each, rotate): soft key tick (typing), pop (chip/label/number lands), whoosh (camera travel or card flies), click (cursor), tick-roll (odometer/roulette), low impact or riser→hit (payoff, once).
4. One effect at a time, ≥ 0.35 s apart, 3–6 dB over the bed, never on top of a stressed syllable.
5. Master to −14 LUFS, true peak ≤ −1 dBTP; check the render with `npx hyperframes audio <file> --json` and `ytb-edit-kit/tools/edit_kit/final_check.py` (re-transcribes the render: no SFX may hide a word).
6. Only sounds you have the rights to (`ytb-edit-kit/sfx/`, your own library, or a licensed catalog).
