# AI found cracks in internet encryption: research, script, visuals, storyboard (for review)

Researched Dec 7, 2026. The look follows `docs/11_breakdown_evidence_reels.md`:
- real evidence cards on one persistent stage, with few hard cuts;
- a palette chosen for this story, the "security advisory": ink navy `#0E1626`, paper `#F3EFE6`, signal amber `#FFB020`, alert red `#E5484D`;
- two-tier captions at the seam: a small white lead-in over a big amber payoff;
- the presenter, our AI host, only where she helps.

---

## 1. Three stories from X

| | Hook (one line) | Original source | What viewers can see | Verified against |
|---|---|---|---|---|
| **A ✔ selected** | "AI models found weaknesses in the math that protects the internet, and Cloudflare just moved its deadline from 2029 to 2027." | [@eastdakota on X, Dec 3, 2026](https://x.com/eastdakota/status/2128489246545867062) (Cloudflare CEO, 739K views) | The post and its angry replies; the government statement; a test page that tells *your* phone whether its connection is post-quantum secure | **Primary, all opened:** [Anthropic + OpenAI statement, Dec 5](https://www.anthropic.com/news/joint-statement-cryptography); [NSA/CISA/ONCD statement, Dec 2](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities); [9-company statement, Dec 2](https://openai.com/index/joint-statement-post-quantum-cryptography/); [Cloudflare blog, Dec 3](https://blog.cloudflare.com/project-quantum-leap/) |
| B | "Amazon just gave away a 1.1-trillion-parameter AI model, but it wins mostly on Amazon's own tests." | Jeff Bezos's X thread on Ergo (Dec 1–2); [model card](https://huggingface.co/Amazon-FMR/Ergo) | The Hugging Face model card, the benchmark chart (3 of 7 tests are Amazon's own), the $1 / $3 per million token price | Several independent reports ([Business Standard](https://www.business-standard.com/technology/tech-news/amazon-ergo-enters-open-weight-ai-race-with-1-1-trillion-parameter-model-126120200316_1.html), [letsdatascience](https://letsdatascience.com/blog/amazon-ergo-wins-own-coding-tests-kimi-wins-public-ones), [technology.org](https://www.technology.org/2026/12/02/amazon-ergo-open-weight-model-1-1-trillion-parameters-reinvent/)); I couldn't open the primary model card or the Bezos posts from here |
| C | "Google's new voice AI starts answering in 0.39 seconds, more than 3× faster than the last one." | Google's Gemini 4 Live launch, Dec 2 | Google's own side-by-side demo video and the latency chart | Several independent reports ([Android Headlines](https://www.androidheadlines.com/2026/12/google-gemini-4-live-translate-launch.html), [WOWTALE](https://en.wowtale.net/2026/12/04/236283/), [orcarouter](https://www.orcarouter.ai/blog/gemini-4-live-launch)); I couldn't open the Google blog from here, and sources disagree on the old latency (1.18 s vs 1.44 s) |

**Why A:** it's the only one fully verified against primary sources, and its evidence is strong on screen: two official statements, a famous CEO's post, a real fight in the replies, and a page viewers can open themselves. It matters to everyone, not just developers. B is a good benchmark reel like the Sarvam reference, but its numbers are Amazon's own. C is a speed claim that's hard to prove in a reel.

**What the sources do *not* say, and the script must not claim:**
- Which cryptography is weak. Neither the labs nor the government name it.
- That anything has been "cracked". The government says "not an immediate and widespread threat", and the labs say "not an immediate threat to the public".
- That these findings are Anthropic's November lattice papers. The labs' statement says they are unrelated.
- What we *can* say, quoting Cloudflare: it is moving "every system that depends on RSA or elliptic curve cryptography" to post-quantum.

---

## 2. Voiceover (179 words, ≈ 61 s at 175 wpm)

> Open this page on your phone. It tells you one thing: is your connection *post-quantum secure*?
> Until this week, almost nobody cared. Then AI changed that.
> Anthropic and OpenAI were testing AI models they haven't released yet. Separately, both found weaknesses in some of the math that protects the internet. Not a bug in an app. A weakness in the math itself, and it had always been there.
> They told the US government. On December 2nd, the NSA and CISA said these discoveries "impact the security of some cryptography currently in use."
> That same day, nine companies, including Apple, Google, Amazon and Meta, backed a faster switch.
> Then Cloudflare's CEO posted this. Their deadline was 2029. Now it's 2027.
> Why the rush? Someone can record your encrypted traffic today, and keep it until they can break it.
> The replies? "You're creating panic to sell your product."
> But read the fine print. It's not an immediate threat, and the fix already exists. Seventy-three percent of human traffic to Cloudflare already uses it.
> So open that page. Does yours say secure?

Every sentence above maps to a quote or number in a primary source. Section 3 gives the link for each.

---

## 3. Real visuals

The files are in [`visuals/`](visuals/), captured Dec 7, 2026 from the live pages by [`visuals/capture.mjs`](visuals/capture.mjs). Screenshots are at 2.5× for sharp crops.

| ID | What it shows | File | Source page | Status |
|---|---|---|---|---|
| V7 | "You are using **X25519MLKEM768** which is **post-quantum secure**." plus the visitor → Cloudflare diagram | [V7_pq_test.png](visuals/V7_pq_test.png) | https://pq.cloudflareresearch.com/ | ✔ captured (headless Chrome). **Also record on your phone** (see C3) |
| V5 | Anthropic + OpenAI statement: title and date | [V5_labs_title.png](visuals/V5_labs_title.png) | https://www.anthropic.com/news/joint-statement-cryptography | ✔ |
| V5b | "…while testing unreleased models, researchers at Anthropic and OpenAI separately found weaknesses in some of the cryptography that protects the internet. The weaknesses are in the underlying mathematics and have always existed…" | [V5b_labs_found.png](visuals/V5b_labs_found.png) | same | ✔ |
| V5c | "…migration of our own systems … to the first half of 2027…" | [V5c_labs_2027.png](visuals/V5c_labs_2027.png) | same | ✔ (spare) |
| V4 | CISA press release title, Dec 02 2026, ONCD/NSA/CISA | [V4_cisa_title.png](visuals/V4_cisa_title.png) | https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities | ✔ |
| V4b | "…American SI companies have disclosed discoveries that impact the security of some cryptography currently in use. … do not present an immediate and widespread threat…" | [V4b_cisa_disclosed.png](visuals/V4b_cisa_disclosed.png) | same | ✔ |
| V6 | Nine-company statement: title, date, the signer line "Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI, and Oracle" | — | https://openai.com/index/joint-statement-post-quantum-cryptography/ | **capture needed** (C2): the site blocks automated browsers |
| V1 | Matthew Prince's post: "…Our previous deadline for getting it done was 2029. Based on new information, we're moving that up to 2027…" with the link card, timestamp "7:29 PM · Dec 3, 2026" and "739.1K Views" | — | https://x.com/eastdakota/status/2128489246545867062 | **capture needed** (C1): X blocks automated browsers |
| V2 | Replies: @bernard_parah "Creating panic in order to sell your product?" (1.6K likes); @RN72686 "Are you creating panic as a marketing strategy?" (943 likes) | — | https://x.com/bernard_parah/status/2128491032459546949 and the thread above | **capture needed** (C1). Skip the @devchart reply (profanity) |
| V3 | Cloudflare blog headline "Project Quantum Leap: Cloudflare will be fully post-quantum in 2027" | [V3_cloudflare_title.png](visuals/V3_cloudflare_title.png) | https://blog.cloudflare.com/project-quantum-leap/ | ✔ |
| V3b | "…AI-accelerated research has given us a second reason, and a reason to move faster…" | [V3b_cloudflare_reason.png](visuals/V3b_cloudflare_reason.png) | same | ✔ |
| V3c | "Someone can record encrypted traffic today and store it until they find a way to break it…" | [V3c_cloudflare_record.png](visuals/V3c_cloudflare_record.png) | same | ✔ |
| V3d | The new timeline table (2026 → Q1 2027 → Q2 2027 → 2027) | [V3d_cloudflare_timeline.png](visuals/V3d_cloudflare_timeline.png) | same | ✔ (spare) |
| V3e | "Today, 73% of human connections to Cloudflare's network use post-quantum encryption…" | [V3e_cloudflare_73.png](visuals/V3e_cloudflare_73.png) | same | ✔ |

No footage is used, so there are no timestamps. Every product or statement claim is a real screenshot; the only drawn elements are the record → break-later diagram and the number graphics, labelled as graphics.

### Capture needed (for you, about 5 minutes)
- **C1 · X post and two replies.** Open the post on your phone or laptop. Screenshot the post card, then scroll and screenshot the two replies named in V2. Light mode, no account details visible.
- **C2 · Nine-company statement.** Open the openai.com link in your browser and screenshot the title, date and signer line. Decline the cookie banner first.
- **C3 · Phone test (optional, for realism).** Screen-record your phone opening `pq.cloudflareresearch.com`, scrolling until the green "post-quantum secure" line is visible (≈ 4 s).

---

## 4. Shot-by-shot storyboard

Layout:
- The stage is ink navy with a faint grid. Evidence cards are paper-white, tilted 1–3°, and drop in with a shadow.
- The source line sits under every card in small mono type (`anthropic.com/news · Dec 5, 2026`).
- Captions are two-tier at y ≈ 1500: a small white lead-in over a big amber payoff.
- The presenter appears twice, as a bottom-half cut-out (SadTalker host, chest-up).

Times are estimates at 175 wpm; the generator re-times them on the real voice.

| Time | Exact voiceover | Image / footage | What appears on screen | Cut, zoom, highlight |
|---|---|---|---|---|
| 0.0–2.4 | "Open this page on your phone." | V7 (or C3 phone recording) | A phone frame fills the stage, showing the Cloudflare Research test page | Starts already 1.08× zoomed and settles to 1.0 by "phone" |
| 2.4–4.6 | "It tells you one thing: is your connection *post-quantum secure*?" | V7 | Zoom into the line "You are using X25519MLKEM768 which is **post-quantum secure**" | Push in 1.0 → 1.9× on "tells"; amber highlighter sweeps "post-quantum secure" on those words; **hold 1 s** so it can be read |
| 4.6–7.6 | "Until this week, almost nobody cared. Then AI changed that." | — | The phone slides down-left; a calendar tile "DEC 2026" flips in; on "AI" a red stamp **AI** hits the tile | Stamp lands on "AI" with a 4-frame shake |
| 7.6–11.0 | "Anthropic and OpenAI were testing AI models they haven't released yet." | V5 | Statement card drops in (title + "Dec 5, 2026"); source line `anthropic.com/news` | Card lands on "Anthropic"; underline draws under "joint statement" on "OpenAI" |
| 11.0–14.6 | "Separately, both found weaknesses in some of the math that protects the internet." | V5b | Second card overlaps the first: the quote paragraph | Highlighter sweeps "separately found weaknesses in some of the cryptography that protects the internet" in step with the words; **hold** |
| 14.6–18.2 | "Not a bug in an app. A weakness in the math itself, and it had always been there." | V5b | An "app" icon chip appears and gets crossed out on "Not a bug"; then the card zooms into "underlying mathematics and have always existed" | Cross-out on "bug"; zoom 1.0 → 1.6× on "math itself"; highlight "have always existed" on "always" |
| 18.2–20.4 | "They told the US government." | V4 | CISA release card slides in from the right over the labs' cards (title, "December 02, 2026", ONCD · NSA · CISA) | Slide lands on "government"; the labs' cards dim to 40% |
| 20.4–25.6 | "On December 2nd, the NSA and CISA said these discoveries 'impact the security of some cryptography currently in use.'" | V4b | Quote paragraph card; a date tile "DEC 2" stamps in on "December 2nd" | Highlight "disclosed discoveries that impact the security of some cryptography currently in use" word by word; **hold 1.2 s** |
| 25.6–29.8 | "That same day, nine companies, including Apple, Google, Amazon and Meta, backed a faster switch." | V6 (C2) | Statement card; on each company name its word in the signer line lights amber; a counter "9" ticks up | Each name lights on its spoken word (4 hits); counter 1 → 9 across the sentence |
| 29.8–32.0 | "Then Cloudflare's CEO posted this." | V1 (C1) | **Hard cut** (the reel's one cut): the X post card fills the frame on a clean paper background | Cut on "posted"; card scales in from 0.94 |
| 32.0–35.6 | "Their deadline was 2029. Now it's 2027." | V1 + graphic | "2029" in the post's text gets a red strike on "2029"; a big amber dot-matrix **2027** stamps over it on "2027"; view count "739.1K" pulses | Strike on "2029"; stamp + 6-frame shake on "2027" |
| 35.6–40.4 | "Why the rush? Someone can record your encrypted traffic today, and keep it until they can break it." | V3c + drawn diagram | Split: top shows the Cloudflare paragraph V3c; bottom shows a drawn diagram: a padlocked envelope drops into a vault ("record today"), then a clock spins and the lock opens ("break later") | Highlight "record encrypted traffic today and store it" on "record"; envelope on "record", vault on "keep", lock opens on "break" |
| 40.4–43.0 | "The replies?" | — | **Presenter**, full frame, eyebrow raise, small head tilt | Presenter in on "replies" (bottom-half cut-out widens to full frame) |
| 43.0–46.4 | "'You're creating panic to sell your product.'" | V2 (C1) | Two reply cards stack over the presenter's chest (like the Sarvam reference); like counts visible (1.6K, 943) | Replies drop in one per beat ("panic", "sell"); a small rotated **"1.6K agree"** label |
| 46.4–50.2 | "But read the fine print. It's not an immediate threat, and the fix already exists." | V4b and V5b crops | Back to the stage: two strips from the statements, "do not present an immediate and widespread threat" and "aren't an immediate threat to the public" | Highlighter on both strips on "not an immediate threat"; a green ✓ chip on "fix already exists" |
| 50.2–54.6 | "Seventy-three percent of human traffic to Cloudflare already uses it." | V3e + graphic | Waffle grid of 100 squares, 73 fill amber one row at a time; the V3e quote card sits underneath with its source line | Squares fill from "Seventy" to "percent"; "73%" counter lands on "percent"; highlight "73% of human connections" |
| 54.6–56.8 | "So open that page." | V7 / C3 | The phone from the opening slides back up to centre | Callback to the hook |
| 56.8–59.6 | "Does yours say secure?" | — | **Presenter** bottom half, open palm to the lens; the phone above her shows the green line | Palm on "yours"; hold a smile 0.6 s; end 0.8 s after "secure" |

**Presenter appearances: 2** (≈ 6 s, 10% of the runtime): the twist (40.4–46.4) and the close (56.8–59.6). The opening uses the phone instead of a face, because "open this page" is something the viewer can do.

**Hard cuts: 1** (29.8, to the X post). Everything else is cards on one stage, per docs/11.

---

## 5. Notes before production
- **The generator can't build this yet.** It needs new scene types: post, quote, highlight sweep, waffle, stamp, phone frame, and evidence images from `visuals/`. That work is described at the end of docs/11; the rest of the pipeline (voice, presenter, sound, render) is ready.
- **After your review**, the order would be:
  1. You capture C1–C3.
  2. I add the evidence scene types and the per-reel palette to the template.
  3. Voice with ElevenLabs: about 1,000 characters, roughly $0.17.
  4. The presenter (two short shots, about 6 s, so about 5 minutes of GPU time).
  5. Render and check.
