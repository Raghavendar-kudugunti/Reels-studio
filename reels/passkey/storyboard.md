# Storyboard: "Passkeys, explained with a vault and a key"

**Status: PROPOSAL, awaiting approval.** Voice: ElevenLabs Nichalia (take 1 of 2), tightened to 68.4 s, 186 wpm, −14.3 LUFS; every shot below starts on the onset of its first spoken word.

| | |
|---|---|
| Format | 1080×1920, 30 fps, ~68 s, voice-over driven |
| Look | A · Stage, **dark 3D studio** (rendered in Blender 5.3, EEVEE) |
| Why this look | the viewer is missing *how an invisible mechanism works* (`docs/06_topic_to_look.md`, step 1); security has no physical form, so we give it one |
| Reference grammar | `docs/09_breakdown_zedan_gmail_agents.md`: one physical world for the whole reel, colour as the plot, real small text, numbers that agree with the voice, a second hook at ~60 %, a bookend, a share CTA |
| Analogy | the website is a **vault**; your private key is a **gold key** that never leaves the phone's chip; the public key is a **teal padlock** the site hangs on its board; the challenge is a **coin** sent through a tube; the signature is a **gold seal** |
| Colour plot | red = passwords and attackers · teal = passkeys · gold = the private key |
| One world | every shot is a camera move in the same set; only the bookend (S32) is a cut |
| Captions | our "token" style (green picked word, drawing underline, caret), burned in over the top band; not drawn in Blender |
| Voice | ElevenLabs **Nichalia Schwartz** `XfNU2rGpBa01ckF309OY`, eleven_v4, take 1 (`audio/vo_final.wav`, words in `storyboard/words.json`) |

## Script (210 words)
> Every site you log into keeps a scrambled copy of your password. One breach, and hackers start unscrambling.
> Passkeys fix that. And your phone already has them.
> When you make a passkey, your phone builds two keys. A private key that never leaves your devices. And a public key it hands to the website.
> The site only stores the public key. So if hackers break in, they steal a lock. Not a key.
> Say you log in. The site sends your phone a challenge: a random number, used once.
> Your phone asks for your face or fingerprint. Your face never leaves the phone.
> Then the private key signs the challenge, and sends back only the signature.
> The site checks it with the public key. Match. You're in. No secret crossed the internet.
> But the bigger win is phishing.
> Every passkey is tied to one website's address. A fake site with a look-alike name asks for it. Your phone has nothing to give. No key exists for that address.
> A password works anywhere you type it. A passkey only works where it was made.
> Passwords aren't going away tomorrow. But wherever you see "use a passkey", take it.
> And if someone you know still uses one password everywhere, send them this.

**Fact notes.** Passkeys are FIDO2/WebAuthn credentials: one key pair per site; the server stores only the public key; sign-in signs a one-time server challenge with the private key after a local face, fingerprint or PIN check; the biometric never leaves the device; the credential is bound to the site's domain (relying-party ID), so a look-alike domain gets nothing. "Never leaves your devices" (plural) because synced passkeys move between your own devices end-to-end encrypted. Site names (`yourbank.com`, `y0urbank.com`, mail/shop/game/work) and the coin numbers are *illustrative*.

## Look tokens
Ground `#0B0C0F`-ish with a faint grid · ceramic white vaults · steel and graphite · teal `rgb(13,191,158)` (passkey) · gold `rgb(242,168,56)` (private key) · red `rgb(255,41,36)` (passwords, attacker) · mono labels in Consolas Bold, site names in Segoe UI Bold.

## Frames
| # | Time | VO (anchor word in bold) | Picture | Motion | Sound | Still |
|---|---|---|---|---|---|---|
| S01 | 0.0–1.2 | Every **site** you log into | The website as a white vault, `yourbank.com` sign lit on top; four more vaults (mail, shop, game, work) recede behind it on the dark grid. | slow push-in from frame 0 (already fully drawn) | low bed in at level | ![](storyboard/jpg/S01.jpg) |
| S02 | 1.2–3.8 | keeps a **scrambled** copy of your password. | The vault's bottom drawer slides out: paper cards printed with hashes (`a8f3e19c..`). Mono label SCRAMBLED COPY. | drawer slides out 0.5 m, cards rise 2 cm in a stagger | drawer slide | ![](storyboard/jpg/S02.jpg) |
| S03 | 3.8–4.3 | One **breach**, | Strip and sign go red. A red claw drops from above and rips the cards out; they fly at the camera. Label BREACH. | claw drops on the word, cards burst outward with spin | alarm hit + paper burst | ![](storyboard/jpg/S03.jpg) |
| S04 | 4.3–6.7 | and hackers start **unscrambling**. | Close on the flying cards: each hash flips to plain text: `hunter2`, `Summer24`, `pa$$w0rd`. | cards flip 180° one by one, 80 ms stagger | ticks per flip | ![](storyboard/jpg/S04.jpg) |
| S05 | 6.7–8.0 | **Passkeys** fix that. | A teal pulse sweeps the floor; cards burn away, drawer shuts, strip back to teal. Camera pulls back to reveal the phone on its dock left of the vault. | pull-back and pan left in one move | whoosh + soft chime | ![](storyboard/jpg/S05.jpg) |
| S06 | 8.0–11.1 | And your **phone** already has them. | Phone fills the frame: `yourbank.com` sign-in screen, a glass chip window in the middle with the gold key inside, teal button `Use a passkey`. | camera settles on the phone | tick | ![](storyboard/jpg/S06.jpg) |
| S07 | 11.1–12.9 | your phone builds **two** keys. | The chip lid slides up; a teal seed rises and splits: the gold key and a teal padlock float side by side. Label 1 PASSKEY = 2 KEYS. | split on 'two': both pieces pop out ±0.25 m | pop-pop | ![](storyboard/jpg/S07.jpg) |
| S08 | 12.9–15.5 | A **private** key that never leaves your devices. | The gold key sinks back into the chip; the glass lid closes over it. Gold label PRIVATE KEY · STAYS HERE. | key back in, lid snaps shut | click | ![](storyboard/jpg/S08.jpg) |
| S09 | 15.5–17.8 | And a **public** key it hands to the website. | The teal padlock enters the tube and rides it over to the vault. | padlock follows the tube, camera pans with it | tube whoosh | ![](storyboard/jpg/S09.jpg) |
| S10 | 17.8–20.2 | The site only stores the **public** key. | Beside the vault, a pegboard labelled PUBLIC KEYS full of teal padlocks; the new one hangs on the last empty peg. | padlock drops onto its peg with a small swing | metal clink | ![](storyboard/jpg/S10.jpg) |
| S11 | 20.2–23.7 | So if hackers break in, they steal a **lock**. Not a key. | The red claw comes back and lifts one padlock off the board, then stops: label A LOCK. NOT A KEY. | claw grabs and lifts on 'lock', freezes on 'not a key' | claw servo, then a dry tick | ![](storyboard/jpg/S11.jpg) |
| S12 | 23.7–24.7 | Say you **log in**. | Back on the phone; the button `Use a passkey` is pressed (a ring pulses out from it). | button dips 2 mm and a ring expands | tap | ![](storyboard/jpg/S12.jpg) |
| S13 | 24.7–28.3 | The site sends your phone a **challenge**: a random number, used once. | A steel coin stamped `7F3A 91C2` pops out of the vault top and rolls through the tube to the phone. Label CHALLENGE · USED ONCE. | coin follows the tube; camera tracks | coin ping + roll | ![](storyboard/jpg/S13.jpg) |
| S14 | 28.3–31.3 | Your phone asks for your **face** or fingerprint. | The coin sits on top of the phone; a teal face-scan ring spins on the screen. Label FACE CHECK · ON THIS PHONE. | ring draws on 'face', spins once | scan sweep | ![](storyboard/jpg/S14.jpg) |
| S15 | 31.3–33.2 | Your face **never** leaves the phone. | Wider: the scan stays on the phone; the tube above stays empty and dark. | small pull-back to show the empty tube | — | ![](storyboard/jpg/S15.jpg) |
| S16 | 33.2–35.2 | Then the private key **signs** the challenge, | Lid opens, the gold key rises and stamps the coin: a gold seal appears on it. | key presses into the coin on 'signs', seal flashes | stamp thud | ![](storyboard/jpg/S16.jpg) |
| S17 | 35.2–37.5 | and sends back **only** the signature. | Lid closes. The sealed coin rides the tube back to the vault. Label SIGNATURE ONLY. | coin follows the tube back | tube whoosh (reverse) | ![](storyboard/jpg/S17.jpg) |
| S18 | 37.5–39.4 | The site checks it with the **public** key. | The coin drops in front of the padlock board; the user's padlock lights up. | coin slides to the padlock; padlock glows | rising tone | ![](storyboard/jpg/S18.jpg) |
| S19 | 39.4–40.1 | **Match.** | Shackle springs open with a teal flash. Big label MATCH. | shackle up 6 cm, flash 100 ms | lock click + chime | ![](storyboard/jpg/S19.jpg) |
| S20 | 40.1–40.8 | **You're in.** | The vault door wheel spins and the door swings open; teal light spills out. | wheel spins 120°, door swings 70° | heavy latch + air | ![](storyboard/jpg/S20.jpg) |
| S21 | 40.8–42.6 | No secret crossed the **internet**. | Wide: phone, tube, vault and pegboard in one frame. Tube core glows teal; label NO SECRET ON THE WIRE above it. | pull-back to the widest shot so far | bed swells | ![](storyboard/jpg/S21.jpg) |
| S22 | 42.6–44.7 | But the bigger win is **phishing**. | Second hook. The camera whips left past the phone to a second vault with a RED sign: `y0urbank.com`. | fast whip-pan left, slight overshoot | whoosh + low hit | ![](storyboard/jpg/S22.jpg) |
| S23 | 44.7–47.5 | Every passkey is tied to one website's **address**. | Macro on the gold key in its chip: its tag reads `yourbank.com`. | push-in to the tag | tick | ![](storyboard/jpg/S23.jpg) |
| S24 | 47.5–50.2 | A fake site with a look-alike name **asks** for it. | The fake vault fires a red coin `C0DE 6B1E` down a red tube toward the phone. | red coin follows the red tube | harsh ping | ![](storyboard/jpg/S24.jpg) |
| S25 | 50.2–52.2 | Your phone has **nothing** to give. | The chip stays shut; the red coin bounces off the phone's top. A red ✕ stamps over the screen. | coin bounce; ✕ scales 1.4 → 1 | dull bonk + stamp | ![](storyboard/jpg/S25.jpg) |
| S26 | 52.2–54.2 | No key exists for that **address**. | Label NO KEY FOR y0urbank.com above the phone, the gold key's `yourbank.com` tag visible below it. | label types on | tick per word | ![](storyboard/jpg/S26.jpg) |
| S27 | 54.2–56.2 | A password works **anywhere** you type it. | A paper slip `hunter2` slides into the fake vault's door; its sign flashes, door pops open. Fake site gets in. | slip flies into the fake door | paper swish + creak | ![](storyboard/jpg/S27.jpg) |
| S28 | 56.2–58.9 | A passkey only works where it was **made**. | Wide on both: teal tube from phone to `yourbank.com` glowing; red tube to `y0urbank.com` goes dark. | pull-back to show both sites | chime | ![](storyboard/jpg/S28.jpg) |
| S29 | 58.9–60.9 | Passwords aren't going **away** tomorrow. | The row of five vaults: mail, shop, game, work, bank. | slow lateral track along the row | bed | ![](storyboard/jpg/S29.jpg) |
| S30 | 60.9–63.9 | But wherever you see 'use a **passkey**', take it. | Phone close-up, the teal `Use a passkey` button pressed; a teal ring pulses out. | button press pulse | tap + chime | ![](storyboard/jpg/S30.jpg) |
| S31 | 63.9–67.1 | And if someone you know still uses **one** password everywhere, | The same slip `hunter2` hangs in front of every vault in the row: one password, five sites. | slips pop in one per vault, left to right | five ticks | ![](storyboard/jpg/S31.jpg) |
| S32 | 67.1–68.4 | send them **this**. | Bookend of S01: same framing, but the slips are gone and the PUBLIC KEYS board glows teal beside the vault. | cut back to the opening frame, hold 1 s | bed out on the last word | ![](storyboard/jpg/S32.jpg) |

## Build after approval
1. Voice: done (take 1; re-transcription diff clean apart from "crossed", which Whisper hears as "cross" in both raw takes: not listened to).
2. Timing: done (`storyboard/retime.py` → `blender/timing.json`).
3. `blender/animate.py` keyframes every shot state at its word (snappy ease, 0.3–0.5 s settles) and the camera between shots; render 1080×1920 PNG frames in Blender (EEVEE).
4. Captions burned in over the frames (token style); sound effects with earshot on the anchor words; bed under the voice.
