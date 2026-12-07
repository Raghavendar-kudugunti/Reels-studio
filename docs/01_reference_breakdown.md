# 01 · Reference breakdown (9 Shorts)

Method (from `ytb-research-skills/video-breakdown`): frames every 0.5 s as contact sheets, 10 fps strips at transitions, ffmpeg scene-cut detection, faster-whisper word timings, and an audio analysis that measures sound instead of hearing it (see [05_audio_sync.md](05_audio_sync.md)). All 720×1280, 24–30 fps.

| # | Video | Len | Type | Look | Hook (exact first line) |
|---|---|---|---|---|---|
| d1 | Zedan · quantum computers | 144 s | myth-bust explainer | A · dark 3D | "Everyone says a quantum computer tries every answer at once. If it did, it would be useless." |
| d2 | Zedan · server attacked in 74 s | 84 s | experiment + explainer + advice | A · dark UI/globe | "What if you left a server open to the whole internet and told nobody? I did, and it got attacked in just 74 seconds." |
| d3 | Zedan · why Zuckerberg can't be fired | 58 s | business explainer | A · flat cartoon set | "Why can't Mark Zuckerberg get fired like Jensen Huang?" |
| v1 | Varun · GTA VI on a Mac | 95 s | breaking news + how it works + skepticism | C | "A developer claims he's playing GTA 6 on a Mac at around 30fps." |
| v2 | Varun · Riemann hypothesis | 79 s | breaking news + concept explainer | C | "Breaking news, an Anthropic mathematician claims he and Claude just proved the Riemann hypothesis" |
| v3 | Varun · lead into gold | 87 s | science news explainer | C | "Physicists at CERN just turned lead into gold in a lab." |
| x1 | 100x · Claude solved VP vs VNP | 55 s | AI news + analogy explainer | B · paper | "Claude just solved VP versus VNP, a math problem that's been open since 1979." |
| x2 | 100x · Altman's AGI test | 69 s | AI news + concept explainer | B/C mix | "Sam Altman named the one problem that would prove AGI." |
| x3 | 100x · 16-year-old's AI tool | 48 s | creator story | C-lite | "This 16-year-old made an AI tool in just three hours, and now has thousands of users in just a week." |

## Per-video beat maps (condensed)

### d1 — quantum (the clearest model for a "how it really works" Short)
0–3 s myth stated → 3.6 s "If it did, it would be useless" (contradiction) → 5.5 s open question "So what does it actually do?" → 7.4 s thesis "isn't trying every answer, it's making the wrong ones shrink" → 12 s **everyday analogy**: suitcase lock (3 wheels → 1,000 codes → 500 tries) → 24 s normal computer = same, faster → 27 s qubits (light switch 0/1 vs mix) → 36 s wave over 1,000 codes (field of locks, stick heights) → 45 s problem: looking collapses it → 56 s requirement: tall on the right code → 60 s "But how?" → lock already *checks* → flip the right one upside down → mirror over average → 3× taller (**subscribe gag ~30–35 s**) → 104 s "That's one round" → 25 rounds vs 500 tries; 800 vs 500,000 → 121 s name it (Grover's) + limitation (fridge, 180× colder than space) → 134 s consequence for the viewer: "breaking the encryption your bank uses today". Visual: one continuous dark world, the lock field is the recurring set.

### d2 — server
Question hook + "I did" proof + number (74 s) → stakes ("9,000 times in one day") → open question (how found / what after) → mechanism 1: 4 billion addresses, ZMap < 1 h (globe, rays) → mechanism 2: closed port replies RST → twist "strangest hit" 12 s after HTTPS cert → cert transparency log (crt.sh UI) → motive: money (crypto, Docker API, .env) → "Nobody got in. But only because…" → 4 concrete fixes, each on a terminal → final gotcha (Docker skips UFW). Mid subscribe gag at ~45 s.

### d3 — Zuckerberg
Comparison question (Zuckerberg vs Jensen) → absurd claim ("every investor could vote to fire him and he'd still be CEO") → "Here's why." → 2006 story ($1B Yahoo offer, odometer counting up) → dual-class shares (1 vote vs 10 coin stacks) → the number punch: 13 % → 61 % (two tube gauges filling) → contrast Jensen 3.5 % → test case "what if everyone ganged up" (61–39) → real event (May vote FAILED stamp) → escalation (new no-vote share, APPROVED) → comment-bait question with GENIUS/PROBLEM vote pills.

### v1 / v2 / v3 — Varun
Shared spine: **claim in one line (with the number) → "Here's how that happened / let me explain" → background facts with dates → mechanism (UI stack / chalk math / element tile) → the catch / skepticism ("for now it's still a claim", "this is piracy") → wide consequence line.** Presenter on screen only in the first 3–5 s and in short bridges; everything else is proof (articles, GitHub, tweets) or b-roll.

### x1 / x2 / x3 — 100x
Spine: **news claim with age/number ("since 1979", "in three hours") → "So here's what it's about" → analogy (two Excel formulas; two rule books; Lego) → why it was hard (person + quote card, timeline of 47 years) → what's new (the AI angle) → "But here's the catch" (not verified yet) → forward-looking close ("just imagine what happens when we get there") or CTA ("follow 100x for more").**

## What all nine share
1. First line = the whole claim, with a number or a named person. No greeting, no intro card; picture shows it on frame 0.
2. An explicit pivot to explanation within 4–12 s ("Here's how", "So what does it actually do?", "So here's what it's about").
3. Exactly one everyday analogy carries the concept.
4. Numbers on screen for every number spoken.
5. A "but here's the catch" turn in the last third.
6. End on a consequence or an open question, not a summary. Shorts end abruptly (≤ 1 s after the last word).
