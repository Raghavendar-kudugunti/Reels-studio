# 08 · Storyboard — "How ChatGPT actually writes an answer"

**Status: PROPOSAL — awaiting approval. Nothing is rendered.**

| | |
|---|---|
| Format | 1080×1920, 30 fps, ~66 s, voice-over driven |
| Look | A · Stage, dark UI sub-world (why: [06_topic_to_look.md](../../docs/06_topic_to_look.md)) |
| Analogy | your phone keyboard's 3 word suggestions → a field of 100,000+ word pieces |
| Hook type | belief-flip (d1 pattern) |
| One world | the phone sits at the top of an endless tile floor; the camera only travels, it never cuts |

Timings are estimates at 190 wpm; they are re-timed to the real voice-over word onsets before build. Numbers marked *(illus.)* are illustrative, everything else is factual.

## Script (197 words)
> Everyone thinks ChatGPT writes the whole answer, then shows it to you. It doesn't. It never has the answer ready. So how does it write anything?
> It just guesses the next word. Over and over.
> Open your phone keyboard. Type "I'm running"… and it suggests: late, out, to. ChatGPT does the same thing, just way bigger.
> It reads everything you've typed, then scores every word piece it knows. Over a hundred thousand of them. "Late" might get forty percent. "Out", twenty. "Banana"… almost zero.
> Then it spins a weighted wheel, picks one, sticks it on the end, and starts again. One piece at a time. A five-hundred-word answer is around six hundred and fifty spins.
> There's a dial called temperature. Turn it down, it always takes the top guess. Turn it up, it takes risks. That's why the same question can get a different answer every time.
> But here's the catch. It picks what sounds likely, not what's true. Ask about a book that doesn't exist, and the most likely next words… describe it anyway.
> It doesn't know the answer. It knows what an answer sounds like. So when it sounds sure… check.

Fact notes: GPT-4-class vocabularies are ~100k (cl100k) to ~200k (o200k) tokens → "over a hundred thousand". English averages ~1.3 tokens per word → 500 words ≈ 650 tokens. Temperature → 0 approaches always taking the top token. 40 % / 20 % / ~0 % are *(illus.)*. The book in S29 is invented on purpose.

## Look tokens
`--ground #0B0C0F` · `--stage-edge #000` · `--ink #F4F4F2` · `--dim #7C7F87` · `--accent #4C7DFF` (keyword box outline; fill `#1B2A4A`) · `--ok #3DDC84` (the chosen piece) · `--bad #FF4D4D` (✕, made up) · tiles `#1A1C21` top / `#2A2D35` edge, labels `#C9CCD3`.
Fonts: UI/caption = Inter Tight 600/400 (45 px), mono labels = JetBrains Mono 500 caps 18 px +8 % tracking, hero numerals = Inter Tight 800 (220 px).
Layout bands: top bar 0–188 (black, your logo 96 px top-left), stage 188–1568, bottom 1568–1920 black. Captions y ≈ 400 inside the stage (S29–S33: same).

## Frames
Columns: **#** · **Time** · **VO (anchor word in bold)** · **Picture** (objects, layout, on-screen text) · **Motion / camera** · **Out** (transition) · **Sound**

| # | Time | VO | Picture | Motion / camera | Out | Sound |
|---|---|---|---|---|---|---|
| S01 | 0.0–1.2 | Everyone thinks **ChatGPT** | Dark phone (760×1300 px, 48 px radius) centred, top of its screen visible: chat app, user bubble "Why is the sky blue?". Caption "Everyone thinks ChatGPT", box on *ChatGPT*. Frame 0 already fully drawn | camera push 1.00→1.04 over the beat | — | bed starts at level (no fade-in) |
| S02 | 1.2–3.6 | writes the **whole** answer, then shows it to you | A finished 5-line answer drops into the assistant bubble *all at once*. Mono label `WHAT PEOPLE IMAGINE` with leader to the bubble | bubble scale 0.96→1 in 150 ms; label leader draws 150 ms | — | pop |
| S03 | 3.8–4.6 | It **doesn't**. | Red ✕ stamps over the answer; answer desaturates to grey | ✕ scale 1.4→1, 100 ms | — | low thud |
| S04 | 4.6–6.2 | It never has the answer **ready**. | Answer words fall out of the bubble one by one, leaving an empty bubble with a caret ▍ | words drop 60 px + fade, 20 ms stagger, `power2.in` | — | soft scatter tick |
| S05 | 6.4–8.1 | So how does it write **anything**? | Empty bubble, caret blinking (2 blinks) | slow push 1.04→1.15 into the bubble; 0.4 s hold at end | — | bed only |
| S06 | 8.4–9.8 | It just guesses the **next word**. | Three ghost candidates (`The` `Blue` `Light`) flicker above the caret; `The` drops into place | candidates fade 80 ms each; winner slides 20 px down | — | tick |
| S07 | 9.8–11.2 | **Over and over**. | Words append fast: "The sky looks blue because…"; mono counter `WORD 1 2 3 4 5` | 1 word / 220 ms | camera travel ↓ | key ticks (3 takes) |
| S08 | 11.6–13.0 | Open your phone **keyboard**. | Camera glides down the phone to its keyboard; chat becomes a messages input field | pan y +900 px, `power2.inOut` 0.9 s | — | whoosh |
| S09 | 13.0–14.0 | Type "I'm **running**"… | Keys light as typed; input shows `I'm running▍` | 45 ms per letter, key glow 120 ms | — | key ticks |
| S10 | 14.0–16.2 | and it suggests: **late**, **out**, **to**. | Suggestion bar above keyboard fills: `late` · `out` · `to`, each on its word; box on *suggests* | chips `back.out(1.6)` 220 ms, one per word | — | pop ×3 (rotate) |
| S11 | 16.5–19.0 | ChatGPT does the same thing, just way **bigger**. | The three chips lift off the phone; camera tilts down and the chips land on an endless floor of dark tiles reaching the horizon (TileField reveal) | push into bar 1.0→1.6, then crane: rotX 0→55°, field fades up from depth fog | — | big whoosh + low swell |
| S12 | 19.3–22.0 | It **reads** everything you've typed, | "I'm running" floats as a glowing text strip above the field; a scan line sweeps L→R across it. Label `CONTEXT` | scan 0.8 s `power1.inOut` | — | soft sweep |
| S13 | 22.0–25.0 | then **scores** every word piece it knows. Over a **hundred thousand** of them. | Score wave runs from the strip across the field, tiles brightening near→far; tile labels visible up close (`late` `out` `to` `fast` `home` `the` `ing` `banana`…). Odometer `100,000+ WORD PIECES` | diagonal stagger 8 ms/tile; odometer `power3.out` 1.2 s | — | tick-roll |
| S14 | 25.3–26.8 | "**Late**" might get forty percent. | Tile `late` rises into a tall column; label `40%` *(illus.)* | rise 400 ms `power3.out` | — | pop |
| S15 | 26.8–27.8 | "**Out**", twenty. | `out` rises to half that; label `20%`; every other tile becomes a short stick of varying height | 300 ms | — | pop (take 2) |
| S16 | 27.8–29.0 | "**Banana**"… almost zero. | Quick pan to a far tile `banana`, it twitches up 2 px; label `0.0001%` *(illus.)* — the joke beat | camera whip-pan 0.4 s, settle | — | tiny bloop |
| S17 | 29.3–31.0 | Then it **spins** a weighted wheel, | A bright selector ring sweeps across the columns, slowing on tall ones (the weighting is visible). **Subscribe bar** (👍 SUBSCRIBE 🔔) appears above the caption | selector decelerates over 1.6 s (seeded) | — | tick per column |
| S18 | 31.0–32.4 | **picks** one, | Ring stops on `late`; column flashes `--ok` green. Cursor clicks 👍 | flash 150 ms | — | selection pop, then click 0.35 s later |
| S19 | 32.4–33.4 | sticks it on the **end**, | `late` flies up into the strip → "I'm running **late**". Cursor clicks SUBSCRIBE → grey "SUBSCRIBED" | flight on a curve 500 ms `power2.inOut` | — | short whoosh |
| S20 | 33.4–34.2 | and starts **again**. | Columns collapse and re-rise with new heights (`for` `again` `.`). Cursor rings 🔔; subscribe bar leaves at 35.0 | collapse 200 ms, rise 300 ms | — | bell click |
| S21 | 34.5–36.0 | One piece **at a time**. | Four fast cycles: rise → ring → fly; strip grows "I'm running late for the meeting" | 0.35 s per cycle | — | soft ticks |
| S22 | 36.0–39.2 | A five-hundred-word answer is around **six hundred and fifty** spins. | Camera cranes up: the strip becomes a full paragraph; hero numeral `650` rolls up from `000`; label `SPINS`, sub-label `≈1.3 PIECES PER WORD` | crane 1.2 s; odometer 1.5 s | camera travel → | tick-roll → pop on landing |
| S23 | 39.5–41.0 | There's a dial called **temperature**. | A dark metal knob (ticks 0 → 2, label `TEMPERATURE`) slides in beside four columns `late` `out` `to` `fast` | knob enters x +300→0, `power3.out` 500 ms | — | whoosh (take 2) |
| S24 | 41.2–43.8 | Turn it **down**, it always takes the top guess. | Knob turns to 0.2; `late` shoots to ~95 %, others flatten to zero; ring lands on `late` three times; three strips all read "…late" | knob rotate 400 ms; ring snaps 150 ms ×3 | — | ratchet clicks |
| S25 | 44.0–45.8 | Turn it **up**, it takes risks. | Knob to 1.6; columns even out; ring wanders, lands on `to` | knob 400 ms; ring 900 ms | — | ratchet + pop |
| S26 | 46.0–49.6 | That's why the **same** question can get a **different** answer every time. | Three strips stack: "I'm running late." / "I'm running out of time." / "I'm running to the store." — one per anchor word; box on *different* | each strip `back.out(1.6)` 220 ms | — | pop ×3 (rotate) |
| S27 | 50.0–51.4 | But here's the **catch**. | Everything dims to 40 %; 0.4 s stillness | slow push 1.0→1.05 | — | bed low-passes (the one music change) |
| S28 | 51.4–53.6 | It picks what sounds **likely**, not what's **true**. | Tall blue column labelled `LIKELY`; beside it a dashed hollow column `TRUE?` of unknown height | likely rises 300 ms; true outline draws 400 ms | camera travel ↑ | pop |
| S29 | 53.9–56.0 | Ask about a **book** that doesn't exist, | Camera rises back to the phone. User bubble: "Summarize *The Quiet Algebra of Rivers* by H. Vellacourt". A book cover materialises, then flickers to a dashed outline; label `NOT A REAL BOOK` | travel 0.9 s; cover flicker 3 frames | — | whoosh, glitch-free flicker tick |
| S30 | 56.0–59.0 | and the most likely next words… describe it **anyway**. | Assistant types a confident summary ("A haunting novel about a mapmaker who…"), tiny bars flicker under each word. 0.5 s pause on "…"; on *anyway* a red `MADE UP` stamp | type 30 ms/char; stamp 100 ms | — | keys → impact on *anyway* |
| S31 | 59.4–61.2 | It doesn't **know** the answer. | Camera pulls far back: small phone on top of the vast glowing field | pull-back scale 1.0→0.45, 1.4 s | — | bed swells back |
| S32 | 61.2–63.0 | It knows what an answer **sounds like**. | The field's column heights re-arrange into a sound-wave silhouette under the phone | wave forms L→R 900 ms | — | soft swell |
| S33 | 63.4–65.6 | So when it sounds sure… **check**. | Caption "check." in keyword box; cursor ticks a checkbox next to the answer; hold 0.6 s → hard end at 66.2 | riser from *sure*, hit on *check* | end | riser → hit (once in the film) |

## Transitions & continuity
- No hard cuts. Two camera vectors: **down** = "into the mechanism" (S08, S11), **up** = "back to the real answer" (S22, S28→S29, S31). Never reversed without a cause.
- The phone, the strip of text and the tile field are the same objects for the whole film.
- Subscribe gag S17–S20 (~45–53 % in, like d2/d3).

## Open items to settle before build
1. **Voice-over**: you record it (best match to the references), or a TTS voice. I'll re-time every cue to its word onsets.
2. **Logo** for the top-left mark, or leave the bar empty.
3. **Music bed & SFX files** you have the rights to (or I list what to download).

## Re-timed to the voice-over (supersedes the Time column above)

Voice: ElevenLabs `eleven_v4`, voice "Bryan" (`bPMKpgEe88vKSwusXTMU`), take 2. Pauses over 0.30 s shortened to 0.22 s (0.45 s kept before "Banana", "Describe" and "check"), sped up 1.06x with pitch kept, loudness -14.7 LUFS, true peak -1.5 dBFS. 64.2 s, 180 wpm. A re-transcription found every scripted word intact.

Files: `audio/take2_final.wav` (master), `audio/take2_final_words.json` (word onsets for every cue), `audio/take1_final.*` (alternate take).

| # | Time (s) | First word |
|---|---|---|
| S01 | 0.00–1.28 | Everyone |
| S02 | 1.28–4.00 | writes |
| S03 | 4.00–4.81 | It |
| S04 | 4.81–6.47 | It |
| S05 | 6.47–7.95 | So |
| S06 | 7.95–9.71 | It |
| S07 | 9.71–11.54 | Over |
| S08 | 11.54–12.59 | Open |
| S09 | 12.59–13.91 | Type, |
| S10 | 13.91–16.39 | And |
| S11 | 16.39–19.59 | Chad |
| S12 | 19.59–21.18 | It |
| S13 | 21.18–25.43 | then |
| S14 | 25.43–27.22 | Late |
| S15 | 27.22–28.67 | Out, |
| S16 | 28.67–30.73 | Banana, |
| S17 | 30.73–32.56 | Then |
| S18 | 32.56–33.22 | picks |
| S19 | 33.22–34.37 | sticks |
| S20 | 34.37–35.38 | and |
| S21 | 35.38–36.85 | One |
| S22 | 36.85–40.39 | A |
| S23 | 40.39–42.03 | There's |
| S24 | 42.03–44.72 | Turn |
| S25 | 44.72–46.65 | Turn |
| S26 | 46.65–50.20 | That's |
| S27 | 50.20–51.36 | But |
| S28 | 51.36–54.04 | It |
| S29 | 54.04–56.08 | Ask |
| S30 | 56.08–58.74 | and |
| S31 | 58.74–60.18 | It |
| S32 | 60.18–62.22 | It |
| S33 | 62.22–64.20 | So |

## Captions: "token" style (replaces the reference's selection box)
The Zedan keyword box (navy fill, blue outline, corner handles) is not used. This film's captions act out its idea, the AI writing one piece at a time:
- Words rise 8 px into place and fade in over 90 ms on their spoken onset; earlier words in the line stay white (#F4F4F2, Inter Tight 600, 45 px).
- The keyword is the "picked piece": green #3DDC84, weight 800, with a 6 px green bar drawing under it left to right over 180 ms, 50 ms after its onset.
- A green block caret (0.42 x 0.9 em, radius 3 px) follows the newest word; it blinks (2.4 Hz) only once the voice has paused for 0.35 s.

## Sound effects (earshot)
37 cues made with earshot 1.0.0 (`sfx/sfx_spec.json`, rendered to `sfx/kit/`), placed on the voice's word onsets by `sfx/mix.py`; the cue list with times and reasons is `sfx/vo_cues.json`.
- Kit: thump/door pops (3 takes), tick/key (3), type/mechanical rows, whoosh/sweep (2), whoosh/fast, stamp/press (2, a real rubber stamp), water/drop (Banana), tick rows for counters and the wheel, ratchet/wrench trimmed to 0.45 s, click/cursor, glitch/short, hit/drop (the "catch"), rise/breath into logo/bag on "check". ratchet_2 was not used (earshot's audit found comb ring in its tail).
- Levels: effects 7.5-15.5 dB under the voice's peak around each cue (median 15.5); hits loudest, ticks and rows quietest. Peaks only limited where voice + effect overshot -1.5 dBFS.
- Master `sfx/vo_mix.wav`: -14.8 LUFS, -1.2 dBTP. A re-transcription of the mix hears all 191 words of the voice-only take: no effect masks a word.
- Not yet: a music bed (the references all have one) and an earshot listening pass (`timeline`, `critique`), which needs its listen extra (about 1.1 GB of models).
