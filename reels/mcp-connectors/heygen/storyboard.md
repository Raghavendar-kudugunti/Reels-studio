# MCP connectors · HeyGen avatar version · storyboard v1 (awaiting approval)

- **Presenter:** your HeyGen photorealistic avatar `4e1d77ccc101432da998cddf40a97c03`, with its own appearance and voice.
- **Presentation guide:** Varun Mayya Look C (docs/03, docs/01).
  - The hook is a split screen with the evidence in the top half and the presenter in the bottom half, divided at y ≈ 960.
  - The presenter otherwise appears only on short bridges. Everything else is proof.
  - Cuts are hard cuts on sentence boundaries. The zoom-blur punch is used once.
- **Topic:** the same as the current reel (MCP connectors).
- **Script:** rewritten in the first person for the avatar ([script.txt](script.txt)). 172 words, ≈ 63 s at an assumed 175 wpm.
- **Timing:** all times are estimates and will be re-timed on the avatar's real audio.

**Most interesting visible thing (the hook):** a reply email appearing by itself in Gmail Drafts after one typed sentence. It's the payoff shown first, so the viewer stays to learn how.

## Storyboard
| # | Time (est.) | Exact narration | On screen | Avatar: position and movement (trigger) | Real asset |
|---|---|---|---|---|---|
| 1 | 0.0–3.0 | "I typed one sentence to Claude," | **Split.** Top: Claude chat, the one-line request sent. Bottom: avatar | Bottom half, chest-up, eyes in the lens. Raises **one index finger** on "one sentence" | R0 |
| 2 | 3.0–5.6 | "and this reply just showed up in my Gmail drafts." | Top hard-cuts to Gmail Drafts: the new draft lands at the top of the list; a highlight box draws round it on "this reply" | **Glance up** toward the top half on "this reply", back to the lens on "drafts" ⚑ | R5 |
| 3 | 5.6–8.0 | "I didn't copy anything. Didn't paste anything." | Top: the draft opens and its text is readable | Small **head shake** on "didn't copy", half-smile on "paste" | R5 |
| 4 | 8.0–9.9 | "Let me show you how." | Split holds | Short **pause (0.3 s)** before "show", then a **slight lean-in**. On "how", a zoom-blur punch on the bottom half (1.0 → 1.12 over 4 frames), then a hard cut ⚑ | — |
| 5 | 9.9–14.8 | "It's called a connector, and it runs on an open standard called MCP." | Full screen: the MCP website home page. A marker highlights "open protocol"; hard cut on "connector" to Claude's Connectors directory | — | W1, W2 |
| 6 | 14.8–18.2 | "You switch Gmail on once, in Settings, under Connectors." | Settings → Connectors → Gmail → **Connect** → *Connected*; editor zoom onto the Gmail row | — | R3 |
| 7 | 18.2–23.4 | "Then you just ask: find last week's invoice from Northwind and draft a reply." | The request types into Claude in real time; Send | — | R4 |
| 8 | 23.4–28.5 | "Claude searches your inbox, opens the thread, and writes the draft right inside Gmail." | Claude's tool steps appear (search, read thread, draft created); a highlight box jumps to each on its verb. Hard cut on "right inside Gmail" back to the Drafts list (callback to the hook) | — | R4, R5 |
| 9 | 28.5–31.0 | "Same trick works for Drive, for Calendar," | Two quick cuts on the names: Drive answer (1.2 s), Calendar answer (1.3 s), each held until its result is on screen | — | R6, R7 |
| 10 | 31.0–34.3 | "even Blender. I had it build this 3D scene." | The Blender viewport: the vault scene builds object by object; hold on the finished scene | — | R8 |
| 11 | 34.3–36.6 | "Here's the part most people miss." | **Full-screen close-up** | **Eyebrows lift** on "most people", **0.3 s pause** before "miss", eyes in the lens | — |
| 12 | 36.6–43.4 | "Every app speaks the same protocol, so a connector built once works in any AI app that supports MCP." | Full screen: the MCP site's list of apps that support it, scrolling slowly; marker on "MCP" in the list header | — | W3 |
| 13 | 43.4–44.8 | "But be careful." | **Full-screen close-up** | Smile drops; **palm-down "hold on" hand** on "careful" ⚑ | — |
| 14 | 44.8–49.5 | "If an email hides an instruction, a sloppy setup might follow it." | **Split.** Top: a made-up email (labelled *example · fictional*); a highlighter reveals a hidden white-on-white line that turns red. Bottom: avatar | Bottom half, chest-up. **Slight frown**, **glance up** on "hides" ⚑ | G4 (code) |
| 15 | 49.5–52.5 | "So keep send and delete on ask me first." | Top: the Gmail connector's tool permissions; Send and Delete flip to *ask first* as they're said | **Counts on two fingers** on "send" and "delete" ⚑ | R9a |
| 16 | 52.5–55.5 | "Claude stops and asks before anything goes out." | Full screen: Claude's approval prompt before sending; a highlight on the buttons | — | R9b |
| 17 | 55.5–60.0 | "Start small. Connect your calendar and ask what your week looks like." | Connectors → Google Calendar → Connected, then "What does my week look like?" and the week's events render | — | R10 |
| 18 | 60.0–63.4 | "Which app would you connect first? Tell me below." | **Full-screen close-up**; four app logos rise along the bottom like a poll | **Head tilt** and **open palm toward the lens** on "you", then **points down** on "below"; hold a smile for 0.6 s | — |

Something new happens on screen every 1.2–3 s, through cuts, highlights and screen action.

## Presenter appearances: **4** (≈ 24.7 s, 39 % of the runtime)
| # | Time | Layout | Why the edit goes to the avatar here |
|---|---|---|---|
| 1 | 0.0–9.9 | Split, bottom half | Hook: a personal claim while the evidence plays above; ends on the promise "let me show you how" |
| 2 | 34.3–36.6 | Full-screen close-up | A direct remark that turns from *what it does* to *why it works* |
| 3 | 43.4–52.5 | Full close-up, then split | A warning needs eye contact; the split keeps the hidden-instruction evidence visible while she or he explains |
| 4 | 60.0–63.4 | Full-screen close-up | A question to the viewer, which is the call to comment |

This is more presenter time than Varun's reels, which usually show the presenter for only 3–5 s at the start plus short bridges. If you want it closer to that, appearance 1 can end after row 2 (5.6 s) and rows 3–4 play over the draft alone.

## Needs a manual edit or check (⚑)
1. **Whether this HeyGen connection can use your avatar at all.**
   - It exposes HyperFrames `compose`, which writes the video from a text prompt with its own narration pipeline. None of its tools takes an avatar ID or voice directly.
   - On the first generation I'll ask for avatar `4e1d77ccc101432da998cddf40a97c03` with its own voice, then check whether it was honoured.
   - If not, the avatar clips have to be generated in the HeyGen app and uploaded, and I'd composite them here.
2. **Glances up at the evidence** (rows 2 and 14). Avatars look into the lens by default. A glance usually can't be prompted, so pick a take where it happens or drop the glance.
3. **Hand gestures** (rows 1, 13, 15 and 18). How much a photoreal avatar gestures depends on how it was trained and on the model. If the gestures don't come out, keep the line and accept its natural motion. Two-finger counting is the least likely to work.
4. **Chest-up in the bottom half.**
   - This depends on the avatar's source framing. If it's shot waist-up, the split needs about a 1.4× crop, which costs resolution.
   - I'll check the first clip and set the crop by hand.
5. **The zoom-blur punch** (row 4) and all highlights, markers and zooms are applied in our edit, not by HeyGen.
6. **The hidden-instruction email** (row 14) is code-made and fictional, labelled as an example.

## Real assets
| ID | Who | Capture | Start | Must be visible before the cut |
|---|---|---|---|---|
| R0 | you | Claude chat with Gmail on; type and send "Find last week's invoice from Northwind and draft a reply saying we'll pay Friday." | Empty input | The message sent and Claude starting its tool steps |
| R3 | you | Settings → Connectors → Gmail → Connect (blur the Google sign-in) | The Connectors list | Gmail row reads Connected |
| R4 | you | The same request as R0, recorded in full | Empty input | Search, read-thread and draft-created steps all shown |
| R5 | you | Gmail → Drafts, refresh, open the new draft | The list before refresh | Draft at the top, then opened with "pay Friday" readable |
| R6 | you | Drive connector: "Summarise my Q3 plan doc in 3 bullets" | Send pressed | 3 bullets with the doc named |
| R7 | you | Calendar connector: "What's on my calendar Thursday?" | Send pressed | Thursday's events listed |
| R8 | me | Blender via its MCP building the vault scene | Empty viewport | Vault, phone and key visible |
| R9a | you | The Gmail connector's tool permissions; set Send and Delete to ask first | The panel | Both toggles in their new state |
| R9b | you | "Send the draft to Northwind" and the approval prompt (**cancel, don't approve**) | Send pressed | The approval prompt fully visible |
| R10 | you | Connect Google Calendar, then "What does my week look like?" | The Connectors list | The week's events listed |
| W1–W3 | me | MCP website: home page, the "open protocol" line, the list of supporting apps (public pages, screenshots only) | — | — |
| G4 | me | The fictional email with a hidden line | — | — |

Record every Google capture on a **demo account with made-up emails**.

## After approval
- Generate only the opening presenter shot (rows 1–4, ≈ 9.9 s) with HeyGen and share the preview.
- Wait for your feedback before rendering the full reel.
- `render_video` is a paid HeyGen action, so I'll say before I call it.
