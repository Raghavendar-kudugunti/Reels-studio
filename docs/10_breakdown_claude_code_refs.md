# 10 · Breakdown: two Claude Code Shorts (one presenter, 2025–26)

References (local copies only, not redistributed):
- **R1** `research/cc_oneclick/ref.mp4`: "Claude Can Now Build And Install Your App In One Click". 47.1 s, 720×1280, 29.97 fps.
- **R2** `research/cc_4skills/ref.mp4`: "4 Claude Skills That Turn Claude Code Into A Completely Different Tool". 84.1 s, 720×1280, 29.97 fps.

Working files: `sheets/s_NN.jpg` (2 fps, timestamped), `sheets/zoom_*.jpg` (5 fps around transitions), `tx/ref.json`.

## What was verified and how

**Pictures.** Checked from frames at 2 fps, and at 5 fps around every transition.
- Wording and timings in the tables come from the frames.
- A move that happens between two sampled frames is described by its start and end state.

**R2 voice.** Transcribed with Whisper (base.en). 324 words at **232 wpm**. The transcript matches the burned-in captions.

**R1 voice.** Not transcribed.
- Whisper produced unrelated sentences in three attempts: plain, with voice-activity detection, and band-filtered.
- earshot `describe` classifies the track as speech: AudioSet *Speech* 0.85, *Speech synthesizer* 0.69. It peaks at 0.0 dBFS (clipped).
- So the R1 voiceover below is **read from its burned-in captions**. The first 2.4 s have no captions, so the opening line is unknown.
- I can't tell whether R1's voice is synthetic. The 0.69 *Speech synthesizer* score only suggests it.

**Loudness.**
- R1: −14.6 LUFS, mono.
- R2: −17.8 LUFS.

**Not listened to.** All sound statements are measurements.

**Hard cuts** (ffmpeg scene > 0.25):
- R1 has 6: 2.40, 3.30, 10.31, 30.03, 31.30, 44.74.
- R2 has 9: 1.43, 5.77, 46.5–48.1 (inside the launch-video preview), 75.21, 77.81, 81.78.
- Everything else is a crossfade, a page-curl, or motion inside one canvas.

---

## R1 · "Build and install your app in one click" (47.1 s)

### Shot log
| Time | Narrator (from captions) | What we see | How it moves |
|---|---|---|---|
| 0.00–2.40 | *(no captions; opening line unknown)* | **Split screen.** Top: Claude desktop "What should we build tonight?", "Build me a habit tracker with streaks" typed, Send clicked, code streams, the *Streaks* app renders. Bottom: presenter, mid shot. Between them the title "ONE-CLICK / BUILD YOUR OWN APP" | Title letters pop in out of order (0.2–1.0 s, "O…C" → "ONE-CLICK" → subline). The top half is a sped-up recording. A soft gradient dissolves the top into the title band |
| 2.40–3.30 | "…and install them." | Full frame: a macOS-style desktop on an orange gradient wallpaper with a Dock. The "Install 'Streaks' as an app?" dialog; the cursor clicks **Install** | Hard cut. The app window sits inset on the wallpaper (editor framing). Captions: white text on a black box, at the lower third |
| 3.30–3.55 | "Anything…" | The window fades away to bare wallpaper | Editor fade |
| 3.55–4.00 | "…you make as…" | An X post by the official Claude dev account unrolls from the bottom-right corner | Editor transition: a 3D **page-curl with pixel slicing**, with the X icon in the Dock as its origin |
| 4.00–6.60 | "…an artifact can now live on your Mac or Windows desktop." | The post: "install Claude artifacts as desktop apps on Mac and Windows". Its embedded video plays | Editor **word highlighter**: a white box marks the post's words in step with the voice. The cursor drifts |
| 6.60–7.50 | "Describe what you want," | Crossfade to the Claude prompt. "Build me a habit tracker with daily…" types | 0.4 s crossfade |
| 7.50–9.00 | "let Claude build it," | Send, then the Habit Tracker renders | Typing and render are recording speed, sped up |
| 9.00–10.30 | "hit 'Install as app'." | The artifact header menu drops down; the cursor goes to **Install as app** (Beta) | Editor **punch-in zoom** on the menu, about 1.6×. The menu opening is the app's own motion |
| 10.31–11.30 | "and it opens…" | The install dialog over a dimmed window; Install is clicked and the dialog dissolves | Hard cut, then app motion |
| 11.30–12.60 | "…in its own window like everything else on your computer." | *Streaks* as a standalone window; a dot is clicked | Slow editor push-in |
| 13.00–14.30 | "It plugs into your connectors," | A Connectors side panel slides in; the Calendar, Health and Reminders toggles flip on | App motion (panel slide) |
| 14.40–15.50 | "and with your permission, it can ping you…" | macOS "would like to send notifications" banner; **Allow** is clicked | App motion; editor zoom toward the top right |
| 15.50–17.00 | "…with notifications" | Notification banners stack at the top right | App motion |
| 17.00–18.30 | "or sit in your menu bar." | Cursor to the menu bar; a dropdown "Meditate · 10 min" | App motion |
| 18.30–18.90 | "packaging, code signing," | Page-curl to a second post | Same curl transition |
| 18.90–21.00 | "…or API key to set up." | Post: "You don't have to package or sign the app, or set up an API key" | Word highlighter in step with the voice |
| 21.00–23.30 | "The only cost is usage: building the app, and…" | Crossfade to Settings → **Plan usage limits**; "building apps" is highlighted; the bars read 12 % → 34 % | Crossfade; the bars are app state, the highlight is the editor's |
| 23.30–26.30 | "…every request it makes to Claude comes out of your plan's limits." | A "Today" app: "Plan my afternoon around the dentist" → an answer appears | Recording |
| 26.30–26.90 | "It's rolling…" | Page-curl to the post again | Curl |
| 26.90–30.00 | "…out in beta on every plan through the Claude desktop app." | "It's in beta on all plans in Claude Desktop" highlighted; the embedded video cycles example apps (clock, colour wheel, weather 112°, a planner) | Highlighter plus the video playing inside the post |
| **30.03–31.30** | "Here's where this goes." | **Presenter**, full frame, close-up, palms pressed together | Hard cut in and out. Captions keep the black box |
| 31.30–33.90 | "Everyone builds their own software whenever they need it." | *Streaks*: a dot is clicked and the badge turns green, "5 of 5" | Hard cut; app motion |
| 34.00–35.50 | "Then the AI labs move from apps to…" | A launcher: "focus timer for deep work" → **Build "Focus Timer"** | Crossfade; app motion |
| 35.50–36.90 | "…the operating system, and…" | "Building Focus Timer…" spinner → a 25:00 timer | App motion |
| 36.90–38.80 | "everything you use runs on their layer." | A grid of six home-made apps (Today, Streaks, Focus, Budget donut, Spanish cards, Weekend checklist) | Editor **zoom-out** from one window to the grid; tiles fade in |
| 39.00–40.80 | "At that point, apps aren't [products] anymore." | A "Your apps" table. *Made by* says "You + Claude", *Price* says "Yours", next to paid apps at $29.99 and $4.99/mo. The *Made by* sort is clicked | App motion |
| 41.00–42.80 | "They're made as you do; they change as you do;" | A "Your run plan" app: a slider is dragged and the weekly bars regrow (5 km → marathon, 12 weeks) | App motion |
| 42.80–44.70 | "many last only as long as you need them," | "Goa trip · split the bill": **Settle up** → "All settled ✓" → a banner says the app won't be needed again | App motion |
| **44.74–47.12** | "and an AI lab generates them on the spot." | **Presenter**, full frame, both hands gesturing outward | Hard cut; the reel ends on him, with no end card |

### Presenter (R1): 3 appearances, about 6.1 s in total (13 % of the runtime)
| # | Time | Length | Framing / placement | Expression / gesture | Shares the screen with | Why the edit goes to him here |
|---|---|---|---|---|---|---|
| 1 | 0.00–2.40 | 2.4 s | Mid shot, bottom half of a 50/50 split, blurred library background, white hoodie with a large logo | Talking, both hands shaping the air | Top half: the live build of the app; middle band: the title | Puts a trusted face on the claim while the proof plays above |
| 2 | 30.03–31.30 | 1.3 s | Full frame, tighter close-up | Palms together, a "now listen" beat | Captions only | Act break: from *what shipped* to *what it means*. The face marks the change of gear |
| 3 | 44.74–47.12 | 2.4 s | Full frame, close-up | Hands open outward, "on the spot" | Captions only | Delivers the thesis as a personal opinion and ends the reel |

No other people appear: no B-roll of people, and none inside the screenshots.

---

## R2 · "4 Claude Code skills" (84.1 s)

### Shot log
| Time | Narrator (Whisper, checked against captions) | What we see | How it moves |
|---|---|---|---|
| 0.00–1.43 | "These four Claude skills…" | **Split screen.** Top: four app-style icons (pink brain, white ghost, orange "brag.", eye) pop into a 2×2 grid; the title "4 CLAUDE CODE SKILLS YOU NEED" types in. Bottom: presenter, mid shot | Icons pop one at a time (overshoot); the title is revealed letter by letter |
| 1.43–1.60 | "…turn Claude Code…" | The four icons fly into a Claude Code prompt box | Hard cut, then a **match move**: the icons travel into the next layout |
| 1.60–3.80 | "…into a completely different tool," | A dark Claude Code card. The four skill chips appear; "/plugin install all four" types; a ✓ lands on each chip; the header reads "Claude Code · 4 skills on" | All code-made motion graphics, in the style of the real UI. Captions: white text with no box, centred low |
| 3.90–4.30 | "and using them…" | Preview 1: a web of X-post cards around the ghost logo | Hard swap; each preview lasts about 0.5 s |
| 4.30–4.90 | "…might put you…" | Preview 2: a codebase graph (src/, auth/, api/…) | Hard swap |
| 4.90–5.77 | "…ahead of most…" | Preview 3: /brag rendering a lime-green launch video | Hard swap |
| 5.77–6.90 | "…people using AI right now." | Preview 4: a film strip with an active frame and a timestamped list | Hard cut |
| 7.00–9.40 | "Number one is a skill called I Have ADHD." | A tab bar "01 02 03 04" slides down with 01 active; a GitHub-style repo card "ayghri / i-have-adhd" fades in (About, tags, 62.8k stars) | The repo name gets a white **highlight box** on its name |
| 9.40–12.90 | "It finally stops Claude from spamming you with massive walls of text." | Terminal: "explain this function". A wall of text scrolls fast, then collapses to a two-line answer with the fix in a list | The scroll is a code-made speed-up; the collapse is a fade |
| 13.00–15.20 | "Normally, if you ask it to explain a complex codebase," | The codebase graph; "Explain how this codebase works" types into an input | Nodes fade in; the input types |
| 15.30–17.00 | "it writes an essay…" | A dense essay scrolls | Scroll |
| 17.00–18.70 | "…you immediately have to ask it to summarize anyway." | "can you summarize that?" types under the essay | Typing caret |
| 18.80–21.30 | "With this skill, it puts the actual answer and a short summary right at the very top," | The i-have-adhd card: old paragraphs dim and collapse; a green **ANSWER** card rises to the top and a **TLDR** card follows | Cards slide up; the rest dims to 30 % |
| 21.40–24.30 | "then lets you choose if you want to read the rest." | An accordion: "Why this happens / Step-by-step fix / Edge cases / Full explanation". "Step-by-step fix" turns white and expands | Accordion expand (code-made) |
| 24.30–26.90 | "Number two is the Grokbot webhook skill, which lets you…" | Tab 02 active; the next repo card pushes in from the right | Horizontal push, like a carousel |
| 26.90–29.30 | "…control Grokbot straight from Claude Code." | Card: "/grokbot-webhook research X" types; a GrokBot row appears with the status "connected · task received" | Typing; the row slides in; the status dot turns green |
| 29.30–31.80 | "Since Grokbot has full access to X posts," | The ghost logo in a ring, with six X-post cards wired to it | Cards pop in on the lines |
| 31.80–36.30 | "Claude can automatically hand off any Twitter research to it. Claude just waits for Grokbot's answer," | Terminal: the request, then "Skill loaded", then "This is X research, so I'll hand it to GrokBot", then "Waiting for GrokBot… (59s → 73s)" | Lines appear in order; the seconds counter ticks |
| 36.30–39.00 | "pulls it in and keeps going with whatever you asked it to do." | "Read (GrokBot reply) 22 posts" → "Got it. Building your X tool radar page now." → "Write (x-tool-radar.html)" | Lines append |
| 39.00–42.80 | "It basically gives Claude live X data without you ever leaving your terminal." | A new query; X posts stream into the terminal one at a time | List grows about 0.5 s per item |
| 42.80–45.00 | "Number three is a skill called slash brag." | Tab 03; the "latent-spaces / brag" repo card | Same push and highlight |
| 45.00–48.00 | "It turns any side project you've built into a 20-second launch video." | "/brag ./pulse-app", then a **launch video plays inside the card**: logo → "Build habits that stick." → "Track every habit." phone → "4,791 → 12,343 streaks" → "Launching today." | The video's own hard cuts (scene detection flags 46.5–48.1) |
| 48.00–52.80 | "You just run it on your app, wait about ten minutes, and it outputs a full promo clip ready to post." | "$ /brag ./my-app"; a progress bar with a clock 00:00 → 10:00; then a launch.mp4 tile marked "ready to post" | Bar fills; the clock races |
| 53.00–55.30 | "One test run used about six dollars in tokens," | A token panel: the total rolls $1.51 → $4.89 → $5.96 → $6.04 | **Odometer** number roll |
| 55.50–58.30 | "which is nothing compared to editing a launch video from scratch." | An editing-timeline graphic fills with coloured clips; a red counter "3 → 9 → 13 → 14 hours"; the header reads "/brag $6 · 10 min" | Clips stack in; the counter rolls |
| 58.30–60.00 | "Number four is Claude Watch," | Tab 04; the "claude-watch" repo card | Push and highlight |
| 60.00–62.40 | "an open-source repo that fixes Claude's biggest blind spot:" | A blurred video under a crossed-out eye: "Claude can't watch this". Reply: "I can't watch video files" | Fade in |
| 62.40–63.80 | "video." | The video un-blurs (a live-stream clip with a person in a helicopter); the old reply is struck through; "Skill(watch)" answers | Blur to sharp; a strike-through line draws |
| 64.00–66.80 | "You install it into Claude Code, plug in a Whisper API key," | "/plugin install watch@claude-watch" → "installed"; a WHISPER_API_KEY field fills with dots; a green ✓ | Typing; the ✓ pops |
| 67.00–69.40 | "and paste any video link, even an Instagram Reel." | An Instagram Reel link card is pasted; "/watch what happens in this reel?" types | Paste pop, then typing |
| 69.40–71.80 | "Claude scans it frame by frame and generates a full report," | A film strip scrolls under a highlight frame; a timestamped list grows; "Write report.md" | Strip scrolls left; the list appends |
| 72.00–75.00 | "with a TL;DR, a table of the visuals and key moments." | report.md: a TLDR box, then a thumbnail table, then a key-moments timeline with dots | Sections fade in one per noun |
| 75.21–77.80 | "It'll definitely burn through your session credits," | A light Settings → Usage screen; the "Current session" bar rises 18 % → 96 % | Hard cut to a **light** screen (the only one in R2); the bar fills |
| 77.81–79.40 | "so be mindful of the prompt, but it actually works." | Back to dark: "/watch summarize the hook only" in a green-bordered box, then "report.md ✓ done" | Hard cut |
| 79.40–81.70 | "I'll be covering more Claude skills like these every week." | The four repo cards fan and stack | Cards slide into a stack |
| **81.78–84.07** | "Tell me in the comments which of these you'd actually use." | **Presenter**, full frame, close-up, palms together | Hard cut. The caption switches to a black box |

### Presenter (R2): 2 appearances, about 3.7 s in total (4 % of the runtime)
| # | Time | Length | Framing / placement | Expression / gesture | Shares the screen with | Why the edit goes to him here |
|---|---|---|---|---|---|---|
| 1 | 0.00–1.43 | 1.4 s | Mid shot, bottom half of a 50/50 split | Talking, hands open | Top: the four icons and the title | Face plus promise in the first second |
| 2 | 81.78–84.07 | 2.3 s | Full frame, close-up | Palms together, a direct ask | Boxed caption | The call to comment is a personal request, so it needs a face |

**People inside the B-roll** are counted separately, and none of them is the presenter:
- **63.0–64.0 and 67.5–71.8:** a live streamer in a helicopter, shown inside the claude-watch demo (video thumbnail and film strip).
- **29.3–42.8:** small initial avatars on the X-post cards. These are drawn, not photos.

---

## How the two reels hold attention

| | R1 | R2 |
|---|---|---|
| **First spoken hook** | Not verifiable (no captions before 2.4 s). The **title** carries it: "ONE-CLICK / BUILD YOUR OWN APP" | "These four Claude skills turn Claude Code into a completely different tool, and using them might put you ahead of most people using AI right now." (Superlative plus fear of falling behind) |
| **First proof visual** | 0.6–2.0 s: an app gets built live in the top half; then 2.5 s, the Install dialog | 1.6–3.8 s: "/plugin install all four" with ✓s; then 3.9–6.9 s, a four-shot montage of the results |
| **Claim → demo → payoff** | Claim (title) → **official post** as proof → 6-step demo (describe, build, install, window, connectors, notifications) → limits and cost → availability → **face**: "here's where this goes" → vision told through 5 home-made apps → face states the thesis | List promise → each item: repo card (name) → the **problem shown** → the **fix shown** → one cost or catch line → a weekly-series promise → face asks for comments |
| **Open loop** | "Here's where this goes" at 30 s (second hook, at 64 %) | The 01–04 tab bar: the viewer always sees how many are left |
| **Captions** | 1–3 words, white on a solid black box, a mono-like grotesk, fixed at about 72 % height, no colour emphasis | 2–3 words, white with **no box** over dark UI, the same grotesk, about 72 % height. They switch to a black box over busy cards and over the face |
| **Colours** | Warm: terracotta and peach gradient wallpaper, cream UI, orange accents | Near-black ground, white ink, green = success (✓, ANSWER, status), lime for the launch video, red for the hours counter |
| **Editor moves** (not the app) | Page-curl/pixel-slice transitions (×3), punch-in zooms on menus and banners, the word highlighter on posts, crossfades, a zoom-out to the app grid, windows inset on a wallpaper with a Dock | Almost everything is **code-built UI**: a match move of the icons, carousel pushes, the repo highlight box, odometer rolls, a progress bar, a list that appends, a blur-to-sharp, a strike-through |
| **Movement inside the app** | Menus opening, dialogs, notification banners, the connector toggles, app state changing (dots, sliders, "All settled") | Hard to separate: the terminal and repo screens look like recreated mock-ups (perfect data, invented handles), so their motion is also designed |
| **Pace** | About 3 s per visual state; 6 hard cuts; 2 face returns | 232 wpm; a state change every 1.5–2.5 s; 1 face return |

### Lessons for our reels (grammar only; never copy the look or wording)
1. **A split-screen hook works:** the face on one half and the proof playing on the other in the first 1.5–2.5 s. Build our own layout for it, not their title band.
2. **The face returns only on gear changes:** the opening, the act break or catch, and the call to comment. In these references the presenter is on screen for 4–13 % of the runtime.
3. **Proof before explanation.** Each claim is followed within a second by a screen that shows it happening.
4. **Every demo row ends on a visible result** before the cut: "5 of 5", "All settled ✓", "report.md ✓ done".
5. **A progress device for lists** (01–04) and a **cost line** in each item make the reel feel honest and keep viewers watching.
