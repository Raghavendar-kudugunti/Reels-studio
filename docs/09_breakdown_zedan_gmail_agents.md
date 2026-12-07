# 09 · Breakdown: "Google just blocked AI agents from calling Gmail's API" (David Zedan)

A frame-by-frame study of one Short: what it says, how it hooks, and every visual and sound device it uses. It also covers why the reel reads as hand-made, not AI-generated. The last section lists what reels-studio borrows, which is grammar only, per the "original, not copied" rule in `CLAUDE.md`.

| | |
|---|---|
| URL | https://www.youtube.com/shorts/3VMOZK0uzzg |
| Channel | David Zedan (same creator as d1–d3 in `01_reference_breakdown.md`) |
| Uploaded | 2026-12-02 · 2.27 M views, 32 K likes, 1 K+ comments when studied (2026-12-06) |
| Format | 1080×1920, 30 fps, 70 s |
| Type | **news explainer**: a policy change, what it breaks, how to migrate, the bigger risk, and a share CTA |
| Look | Look A "Stage": a dark 3D product world, here mostly hardware-style 3D objects |
| Working files | `research/3VMOZK0uzzg/`: `ref.mp4`, `ref.info.json`, `sheets/s_01–06.jpg` (2 fps, 12 s per sheet), `frames/row1–2.jpg` (key frames), `tx/ref.json` (word timings) |

The news claims (dates, quotas, terms) are the video's own. They were not checked here.

## 1 · Measurements

| Measure | Value | How it was measured |
|---|---|---|
| Speech rate | **204 wpm** (236 words in 69.4 s) | Whisper word timings |
| Pauses > 0.3 s | 24 in total, all 0.32–0.70 s, all at sentence ends | word timings |
| Longest pause | 0.70 s, right after the hook sentence (3.6 s) | word timings |
| Hard cuts (scene > 0.25) | **3** in 70 s (36.8, 55.0, 62.1 s) | ffmpeg scene detect |
| Soft changes (scene > 0.12) | 22, about one every 3.2 s | ffmpeg scene detect |
| Loudness | −14.2 LUFS integrated, LRA 2.5 LU, peak −0.7 dBFS | ebur128 |
| Stereo | side channel −85 dB: **a mono mix** | L−R volumedetect |
| Speech gaps | −26 to −36 dB mean, so a **bed runs under the voice ~10–19 dB down**, with low end (<200 Hz at −33 dB) | volumedetect per gap |
| Effect hits | gap peaks of −7.5 dB (18.2 s) and −3.3 dB (63.7 s, "anywhere"): accents land on the cut words | volumedetect max |
| Tail | −51 dB after 69.4 s: the reel ends on silence, without a logo sting | volumedetect |

These figures were measured, not listened to.

## 2 · Content and hook

**Hook (0–3.6 s), as one sentence:** "Google just told every AI agent to stop calling Gmail's API."
- It works through **authority, then prohibition, then audience**. A giant (Google) gives an order ("told… to stop") to a group the viewer belongs to or builds ("every AI agent").
- It is news framed as a **threat to the viewer's own project**, and the 0.7 s pause after it lets it land.
- The picture says the same thing at the same time: cables pop out of the Gmail box on "stop".

**Beat map (the script's spine)**

| Time | Beat | Line (short) | Job |
|---|---|---|---|
| 0.0–3.6 | Hook | Google told agents to stop calling Gmail's API | threat + who it hits |
| 4.3–11.3 | The rule | from Feb 1st, go through Google's MCP servers or CLI | the facts: date, scope (Gmail, Drive, Calendar), the new route |
| 11.7–14.1 | Boundary | normal apps can keep the API | removes the false alarm; builds trust |
| 14.8–20.6 | Personal case | "Say you built an agent that reads your inbox…" | turns policy into the viewer's own story |
| 21.1–27.5 | Consequence | stuck on free-tier limits, breaking the terms | the pain, shown as errors |
| 27.5–36.7 | Fix | mark sign-in as AI agent, point at MCP server; 30 tools | the how-to, with concrete steps |
| 37.0–42.0 | Numbers | 5,000 free requests a day; pay from April 1st | quotas made physical |
| 42.3–54.3 | Twist / bigger stakes | "But the bigger change is the rules": 30-day memory limit, no training, cut off immediately | the second hook, mid-video |
| 54.3–61.9 | Callback + self-correction | "In my MCP video I said… just call the API. Google just took that choice away." | credibility; links his earlier video |
| 62.3–65.8 | Reassurance | "The API isn't going anywhere. Agents just have to come in through Google's door." | the takeaway line |
| 66.2–69.4 | CTA | "If your team runs an agent on Gmail, send this to whoever built it." | a **share** CTA aimed at a named person, not "follow" |

**Content techniques**
- **A second hook at 42 s** ("But the bigger change is the rules") restarts attention for anyone drifting.
- **Every abstract rule gets a concrete number or date**: Feb 1st, 30 tools, 5,000 a day, April 1st, 30 days.
- **"Say you built…"** puts the viewer into a worked example: one agent, every morning, reads and drafts.
- **Self-correction** ("I said X; that's no longer true") reads as honest and up to date, and costs nothing.
- **The CTA names a recipient** ("whoever built it"). It turns viewers into distributors, which suits B2B news.
- Sentences are short and spoken at 204 wpm, with no filler. Each sentence carries one fact.

## 3 · Presentation: one 3D world, used as a physical metaphor

The video never leaves one dark 3D "server room" world. **APIs are hardware.**

| Idea | Physical object (3D) |
|---|---|
| Gmail / Drive / Calendar APIs | white boxes with a product-coloured top, like network switches, labelled "REST API gmail.googleapis.com" |
| An app or agent calling the API | an orange cable with an RJ45-style plug in one of the box's ports |
| "stop calling" | plugs **pop out** of the ports |
| MCP server | a **black adapter** that clips on top of the box, green-lit, labelled `gmailmcp.googleapis.com` |
| Migrating to MCP | the plug lifts, turns and plugs into the adapter; the cable turns **green** |
| Rate limit / quota | a 3D **meter cabinet** with a rolling odometer (0042 → 5000), a 5,000 limit tag, an analog clock, a $ cost display and a date card |
| The agent | a small tablet-on-a-dock device showing "Inbox agent 7:00 AM" |
| Terms of service | a paper document that rises behind the scene, with clauses highlighted |
| Data the agent keeps | floating file cards: `memory_index.json`, `profile_hana.json`, `embeddings.npy` |
| "Google's door" | every cable re-routed through the green adapters |

Because the metaphor stays the same, the viewer learns the vocabulary once (cable = call, adapter = MCP), and every later beat reads instantly.

## 4 · Every visual device, with timestamps

### 4.1 3D (real-time-style, consistent models)
1. **Hero object intro** (0–1 s): the Gmail box, top-lit, with a green ring pulse under it.
2. **Camera pull-back and reveal** (1–2 s): the camera rises to show the cables fanning out to many agent screens, with a purple light streak along the floor.
3. **Physical action on a verb** (2.3 s, "stop"): plugs eject one by one with a bounce.
4. **3D calendar flip** (5–6 s): a page flips 31 → 1 "Feb 2027" in front of the box.
5. **Objects fly in on nouns** (6.8–8 s): the Drive box lands on "Drive", the Calendar box on "Calendar", and they line up in a row.
6. **Light trails** (9.5–10.5 s): green energy lines run between the boxes on "MCP servers".
7. **Plug-and-adapter close-up** (31–33.5 s): the plug turns in 3D and clicks into the adapter, then a top-down view of the adapter label.
8. **Meter cabinet** (37–41.5 s): the odometer rolls, the clock hand moves, the date card flips and the price display changes. It counts in real time.
9. **Cable yank** (53 s, "cut the agent off"): an extreme close-up as the cable pulls out of the adapter.
10. **Wide "rail" world** (60–61 s): a green conveyor or rail with a whole row of product boxes (mail, calendar, Slack-like, and others).
11. **Final wide** (62–66 s): every cable now glows green and runs through the adapters, the same set as the opening, changed. This is the **bookend**.

### 4.2 Flat UI rebuilt as cards, placed in the 3D space
- **App UIs rebuilt by hand** (not screenshots): an invoice app card ("Invoice #1042, $1,240, Sending → Sent"), a Gmail inbox list, a reply draft typing "Hi Hana, how about Tuesday at…", the Google Auth Platform "Create client" form, a "Usage tier" radio card, an Instagram-style share sheet.
- **HTTP lines typed in mono**: `POST gmail.googleapis.com /gmail/v1/users/me/messages/send 200 OK`, `GET …/messages`, `POST …/drafts`.
- **Terminal typing**: `gwscli auth login`, `gmail search_threads`, `$ fine-tune train.jsonl`.
- **A JSON config typed live**: `"gmail": { "serverUrl": "https://gmailmcp.googleapis.com/mcp/v1" }`.
- **A tool list panel** with a counter that counts up `2 → 30 tools` on "thirty", then highlights `search_threads`, then `send_message`/`reply` on "sending and replying".
- **Error badges that stack**: `403 User Rate Limit Exceeded` ×2 → ×3 → ×4 → ×5.
- **A legal clause highlighted** in lavender, then **in red** when broken ("b. Store any Google Technical Information for more than 30 days"); "immediately" highlighted in red.
- **Time-lapse by UI**: the inbox date ticks Nov 30 → Dec 1 → Dec 2; the agent's clock reads 6:59 → 7:00 across Dec 2 2026 → Jan 31 → **Feb 1 2027**; a "day 30 → day 31" bar purges data as particles.
- **A cursor that acts**: it clicks "Turn on the Scaled Tier", ticks "Use this client for an AI-powered agent", and selects "Daniel" in the share sheet before pressing Send.

### 4.3 Real images and footage (the human layer)
- **Reaction memes** dropped into the scene as a framed card: the shocked yellow cartoon creature (24.5–26 s, at "whatever tier you choose") and the "this is fine" dog in a burning room (61–62 s, at "took that choice away").
- **A live-action reaction clip**: a man in a suit, a TV-style reaction shot, at 43.5 s on "the bigger change is the rules".
- **Real-photo headshot avatars** for a team (Ava, Mei, Daniel, Leo, then Hana, Marc, Omar, Sofia) at 66.5–69.4 s, for the "your team" CTA.
- **The creator's own cartoon avatar** (beard, sunglasses, hoodie) at the bottom of the callback segment (56–59 s), standing under a diagram from his earlier video.

### 4.4 Structure devices
- **Video-in-video callback** (54.5–59 s): the frame shrinks into a phone-shaped card titled "Why do we need MCP", a clip of his own earlier Short, then pushes back out into the 3D world.
- **The subscribe button as a scene object**: a like / SUBSCRIBE / bell row appears at the top and the cursor clicks it (25–29 s: like, subscribe, bell), and again at 58–62 s. The ask is staged as an action, not a card at the end.
- **A watermark**: the "DZ" logo stays top-left the whole time.

### 4.5 Captions (Zedan's signature; **we do not copy it**, see our "token" style)
- Top band, centred, 1–2 lines. Words appear one at a time and blur in.
- Spoken words turn white and bold; earlier words go grey.
- One keyword per phrase sits in a blue **selection box with corner handles**, like a selected text layer in a design tool.
- The bottom ~20% of the frame is left black, behind the Shorts UI.

### 4.6 Layout and colour
- Near-black floor with a faint perspective grid, soft top light and a vignette.
- Accent colours come from the products: Gmail red, blue, yellow and green; cables are copper-orange (old way); MCP is **green** (new way); warnings are red.
- The colour change is the story: **orange cable = old API, green = MCP**.

**Count of distinct devices:** 11 kinds of 3D moves, ~10 kinds of rebuilt UI, 4 kinds of real media (2 memes, 1 live-action clip, real headshots, the creator avatar) and 4 structure devices, all under one caption system. There are only **3 hard cuts in 70 s**; every other change is a camera move inside one world.

## 5 · Sound

- **A mono mix at −14.2 LUFS**, with a narrow loudness range (2.5 LU): the voice is dense and always on top.
- **A low bed** under the voice, ~10–19 dB down, filling every gap.
- **Effect hits on cut words** (peaks in the gaps at 18.2 s and on "anywhere" at 63.7 s); the physical actions (plug pops, clicks, odometer) are where the effects sit.
- **No outro sting**: the reel stops on the last word and goes silent, which helps the loop back to the hook.

## 6 · Why it doesn't read as AI-generated

None of these is a single trick. Together they make the reel look *built*, not *prompted*:

1. **Object permanence.** The same Gmail box, with the same ports and labels, appears in the first and last shot and in between. Generated video drifts; this world keeps continuity.
2. **Readable, correct small text.** Real hostnames (`gmail.googleapis.com`, `gmailmcp.googleapis.com`), real-looking endpoints, tool names (`search_threads`, `create_draft`), a JSON key, CLI commands. AI imagery garbles small text; here every label is legible and correct.
3. **Numbers that stay consistent.** The odometer climbs to exactly the stated 5,000; dates move in order (Dec 2 2026 → Jan 31 → Feb 1 2027 → Apr 1); the 403 counter goes ×2 → ×5; the tool counter lands on 30. The picture *agrees with the voice*.
4. **Frame-exact sync to words.** Plugs eject on "stop", boxes land on their product names, the keyword box lands on the spoken syllable. That needs a timeline built on word timestamps, not a generated clip.
5. **Precise UI rebuilt with real product structure.** Forms, radio cards, share sheets and terminals look like the real tools (cursor, checkbox, redirect URI), not like a model's guess.
6. **Culture and people.** Well-known memes and a live-action reaction clip carry tone that a model would not choose; real headshots make "your team" human.
7. **The author's voice and history.** A cartoon of himself, a callback to his own earlier video, and a correction of his earlier advice. Generated content has no past.
8. **A designed metaphor.** One idea (APIs as hardware, MCP as an adapter, old orange vs new green) carried through the whole reel. That is an editorial choice, not texture.
9. **Restraint.** Three hard cuts, one world, one caption system, no stock transitions, no idle wobble. Generated reels tend to over-cut and over-decorate.

## 7 · What reels-studio takes (grammar only)

| Take | How we use it (our own version) |
|---|---|
| **One physical metaphor, held for the whole reel** | pick one object family per topic (`06_topic_to_look.md`) and change its state instead of cutting |
| **Colour as the plot** (old = one colour, new = another) | a two-state colour code per reel, chosen fresh each time |
| **Consistent numbers on screen** (counters that land exactly on the spoken figure) | every on-screen counter is driven by the same value the script says |
| **Small text must be real** (correct URLs, commands, code) | fits the Cortex brief's "real code typing in sync" twist directly |
| **A second hook at ~60% of the run time** ("But the bigger change…") | add as a spine rule check in `02_content_and_scripting.md` |
| **The share CTA aimed at a named role** ("send this to whoever built it") | use instead of "follow" for B2B dev topics (Cortex Labs) |
| **A bookend**: the first shot returns changed at the end | close every reel on the opening set in its new state |
| **The subscribe ask as an on-screen action, mid-reel** | our own version, not his button row |
| **Human layer** (reaction cards, avatars, a presenter) | in character mode, our Look B presenter does the reactions; no third-party memes or clips (rights) |

Not to take: the selection-box keyword caption, his button row, his avatar, memes, or the live-action clip.
