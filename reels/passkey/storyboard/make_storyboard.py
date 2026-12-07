# Writes reels/passkey/storyboard.md and storyboard/index.html (animatic) from blender/shots.py and the rendered stills.
# usage: python -I make_storyboard.py   (run from reels/passkey/storyboard)
import base64, html, importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
REEL = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location("shots", os.path.join(REEL, "blender", "shots.py"))
shots = importlib.util.module_from_spec(spec); spec.loader.exec_module(shots)
S, END = shots.SHOTS, shots.END_T

def dur(i):
    return (S[i + 1]["t"] if i + 1 < len(S) else END) - S[i]["t"]

# ---------- storyboard.md ----------
script = open(os.path.join(REEL, "script.txt"), encoding="utf-8").read().strip()
words = len(script.split())
rows = []
for i, s in enumerate(S):
    rows.append(f"| {s['id']} | {s['t']:.1f}–{s['t'] + dur(i):.1f} | {s['vo']} | {s['pic']} | {s['motion']} | {s['sound']} | ![](storyboard/jpg/{s['id']}.jpg) |")
md = f"""# Storyboard: "Passkeys, explained with a vault and a key"

**Status: PROPOSAL, awaiting approval.** Voice: ElevenLabs Nichalia (take 1 of 2), tightened to {END:.1f} s, 186 wpm, −14.3 LUFS; every shot below starts on the onset of its first spoken word.

| | |
|---|---|
| Format | 1080×1920, 30 fps, ~{END:.0f} s, voice-over driven |
| Look | A · Stage, **dark 3D studio** (rendered in Blender 5.3, EEVEE) |
| Why this look | the viewer is missing *how an invisible mechanism works* (`docs/06_topic_to_look.md`, step 1); security has no physical form, so we give it one |
| Reference grammar | `docs/09_breakdown_zedan_gmail_agents.md`: one physical world for the whole reel, colour as the plot, real small text, numbers that agree with the voice, a second hook at ~60 %, a bookend, a share CTA |
| Analogy | the website is a **vault**; your private key is a **gold key** that never leaves the phone's chip; the public key is a **teal padlock** the site hangs on its board; the challenge is a **coin** sent through a tube; the signature is a **gold seal** |
| Colour plot | red = passwords and attackers · teal = passkeys · gold = the private key |
| One world | every shot is a camera move in the same set; only the bookend (S32) is a cut |
| Captions | our "token" style (green picked word, drawing underline, caret), burned in over the top band; not drawn in Blender |
| Voice | ElevenLabs **Nichalia Schwartz** `XfNU2rGpBa01ckF309OY`, eleven_v4, take 1 (`audio/vo_final.wav`, words in `storyboard/words.json`) |

## Script ({words} words)
> {script.replace(chr(10), chr(10) + '> ')}

**Fact notes.** Passkeys are FIDO2/WebAuthn credentials: one key pair per site; the server stores only the public key; sign-in signs a one-time server challenge with the private key after a local face, fingerprint or PIN check; the biometric never leaves the device; the credential is bound to the site's domain (relying-party ID), so a look-alike domain gets nothing. "Never leaves your devices" (plural) because synced passkeys move between your own devices end-to-end encrypted. Site names (`yourbank.com`, `y0urbank.com`, mail/shop/game/work) and the coin numbers are *illustrative*.

## Look tokens
Ground `#0B0C0F`-ish with a faint grid · ceramic white vaults · steel and graphite · teal `rgb(13,191,158)` (passkey) · gold `rgb(242,168,56)` (private key) · red `rgb(255,41,36)` (passwords, attacker) · mono labels in Consolas Bold, site names in Segoe UI Bold.

## Frames
| # | Time | VO (anchor word in bold) | Picture | Motion | Sound | Still |
|---|---|---|---|---|---|---|
""" + "\n".join(rows) + """

## Build after approval
1. Voice: done (take 1; re-transcription diff clean apart from \"crossed\", which Whisper hears as \"cross\" in both raw takes: not listened to).
2. Timing: done (`storyboard/retime.py` → `blender/timing.json`).
3. `blender/animate.py` keyframes every shot state at its word (snappy ease, 0.3–0.5 s settles) and the camera between shots; render 1080×1920 PNG frames in Blender (EEVEE).
4. Captions burned in over the frames (token style); sound effects with earshot on the anchor words; bed under the voice.
"""
open(os.path.join(REEL, "storyboard.md"), "w", encoding="utf-8").write(md)

# ---------- animatic page ----------
imgs = {s["id"]: "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(HERE, "jpg", s["id"] + ".jpg"), "rb").read()).decode() for s in S}
WJ = os.path.join(HERE, "words.json")
VW = json.load(open(WJ)) if os.path.exists(WJ) else None
data = []
for i, s in enumerate(S):
    toks = s["vo"].split()
    keys, inb = set(), False
    for w in toks:
        if w.startswith("**") or w.startswith("'**"): inb = True
        if inb: keys.add(re.sub(r"[^a-z0-9]", "", w.lower()))
        if w.rstrip(".,:'?").endswith("**"): inb = False
    if VW:
        t0, t1 = s["t"], s["t"] + dur(i)
        seg = [w for w in VW if t0 - 0.02 <= w["s"] < t1 - 0.02]
        ws = [dict(w=w["w"], s=w["s"], k=re.sub(r"[^a-z0-9]", "", w["w"].lower()) in keys) for w in seg]
    else:
        ws = [dict(w=w.replace("**", ""), s=None, k=re.sub(r"[^a-z0-9]", "", w.lower()) in keys) for w in toks]
    data.append(dict(id=s["id"], t=s["t"], d=round(dur(i), 2), ws=ws, pic=s["pic"], motion=s["motion"], sound=s["sound"]))
AP = os.path.join(REEL, "audio", "vo_final_96k.mp3")
AUD = ("data:audio/mpeg;base64," + base64.b64encode(open(AP, "rb").read()).decode()) if os.path.exists(AP) else ""

page = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
page = page.replace("/*DATA*/", "const SH=" + json.dumps(data) + ";const IMG=" + json.dumps(imgs) + f";const END={END};const AUD=" + json.dumps(AUD) + ";")
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print("storyboard.md and index.html written;", words, "words,", len(S), "shots")
