# Shot list for the passkey reel: one row per visual change on its anchor word.
# The same data drives the storyboard stills (render_stills.py), storyboard.md, and the final animation (animate.py).
# Object values: loc/rot are in the object's parent space; s = uniform scale (0 hides); mat = material name; body = text.
# A value may be a list of (fraction_of_shot, value) waypoints for moves inside the shot.
import math

H = 0.001  # hidden scale

def cam(target, dist, yaw=0.0, pitch=12.0, lens=40, lift=0.0):
    """Camera looking at target from dist; yaw rotates around Z (0 = from the front, -Y)."""
    y, p = math.radians(yaw), math.radians(pitch)
    tx, ty, tz = target
    loc = (tx + dist * math.cos(p) * math.sin(y), ty - dist * math.cos(p) * math.cos(y), tz + dist * math.sin(p))
    return dict(loc=loc, tgt=(tx, ty, tz + lift), lens=lens)

# key world points
VAULT = (1.3, -0.3, 1.05)
DOOR = (1.3, -0.6, 1.0)
DRAWER = (1.3, -0.9, 0.35)
RACK = (3.15, 0.0, 1.15)
PHONE = (-1.6, -0.6, 0.95)
CHIP = (-1.6, -0.67, 0.98)
APEX = (-0.2, -0.55, 2.75)
FAKE = (-5.2, 0.2, 1.2)
MID = (-0.1, -0.4, 1.4)

TUBE = [(0.0, (1.3, -0.55, 2.45)), (0.5, (-0.2, -0.55, 2.86)), (1.0, (-1.6, -0.55, 1.78))]
TUBE_BACK = [(f, p) for f, p in reversed([(1 - f, p) for f, p in TUBE])]
FTUBE = [(0.0, (-5.2, -0.15, 2.45)), (0.5, (-3.4, -0.55, 3.03)), (0.85, (-1.75, -0.55, 1.85)), (1.0, (-2.3, -0.55, 2.3))]

SLIP_OUT = {f"PW_slip{k}": dict(s=1.5, loc=(0.7 + 0.24 * k, -1.6 - 0.2 * (k % 2), 0.55 + 0.32 * (k % 3)),
                                rot=(math.radians(8 * k - 20), math.radians(18 * k - 45), math.radians(12 * k - 30))) for k in range(6)}

SHOTS = [
 dict(id="S01", t=0.0, vo="Every **site** you log into", cam=cam(VAULT, 5.2, -18, 10, lift=0.5),
      pic="The website as a white vault, `yourbank.com` sign lit on top; four more vaults (mail, shop, game, work) recede behind it on the dark grid.",
      motion="slow push-in from frame 0 (already fully drawn)", sound="low bed in at level",
      st={}),
 dict(id="S02", t=1.3, vo="keeps a **scrambled** copy of your password.", cam=cam(DRAWER, 3.2, -8, 18, lift=0.6),
      pic="The vault's bottom drawer slides out: paper cards printed with hashes (`a8f3e19c..`). Mono label SCRAMBLED COPY.",
      motion="drawer slides out 0.5 m, cards rise 2 cm in a stagger", sound="drawer slide",
      st={"V_drawer": dict(loc=(0, -0.85, 0.26)), "L_scrambled": dict(s=1, loc=(1.3, -1.45, 0.75))}),
 dict(id="S03", t=3.6, vo="One **breach**,", cam=cam(DOOR, 4.4, 0, 8, lift=0.7),
      pic="Strip and sign go red. A red claw drops from above and rips the cards out; they fly at the camera. Label BREACH.",
      motion="claw drops on the word, cards burst outward with spin", sound="alarm hit + paper burst",
      st={"V_strip": dict(mat="PK_red_glow"), "Claw": dict(loc=[(0, (1.3, -1.4, 5.5)), (0.4, (1.3, -1.25, 0.75)), (1.0, (1.3, -1.6, 2.6))]),
          "L_scrambled": dict(s=H), "L_breach": dict(s=1, loc=(1.3, -1.3, 2.35)), **SLIP_OUT}),
 dict(id="S04", t=4.7, vo="and hackers start **unscrambling**.", cam=cam((1.2, -1.5, 1.1), 3.0, 0, 6, lift=0.55),
      pic="Close on the flying cards: each hash flips to plain text: `hunter2`, `Summer24`, `pa$$w0rd`.",
      motion="cards flip 180° one by one, 80 ms stagger", sound="ticks per flip",
      st={**{f"PW_txt{k}": dict(s=H) for k in range(6)}, **{f"PW_plain{k}": dict(s=1) for k in range(6)},
          "Claw": dict(loc=(1.3, -1.6, 6.0)), "L_breach": dict(s=H)}),
 dict(id="S05", t=6.6, vo="**Passkeys** fix that.", cam=cam(MID, 6.2, -6, 10, lift=0.5),
      pic="A teal pulse sweeps the floor; cards burn away, drawer shuts, strip back to teal. Camera pulls back to reveal the phone on its dock left of the vault.",
      motion="pull-back and pan left in one move", sound="whoosh + soft chime",
      st={**{f"PW_slip{k}": dict(s=H) for k in range(6)}, "V_drawer": dict(loc=(0, -0.36, 0.26)), "V_strip": dict(mat="PK_teal_glow")}),
 dict(id="S06", t=7.8, vo="And your **phone** already has them.", cam=cam(PHONE, 3.3, -4, 4, lift=0.45),
      pic="Phone fills the frame: `yourbank.com` sign-in screen, a glass chip window in the middle with the gold key inside, teal button `Use a passkey`.",
      motion="camera settles on the phone", sound="tick",
      st={}),
 dict(id="S07", t=9.9, vo="your phone builds **two** keys.", cam=cam(CHIP, 2.0, 0, 3, lift=0.35),
      pic="The chip lid slides up; a teal seed rises and splits: the gold key and a teal padlock float side by side. Label 1 PASSKEY = 2 KEYS.",
      motion="split on 'two': both pieces pop out ±0.25 m", sound="pop-pop",
      st={"Chip_lid": dict(s=H), "Key": dict(loc=(-0.17, -0.3, 0.16), s=1.8),
          "PubLock": dict(s=0.6, loc=(-1.43, -0.95, 1.1)), "L_two": dict(s=1, loc=(-1.6, -0.95, 1.6))}),
 dict(id="S08", t=11.9, vo="A **private** key that never leaves your devices.", cam=cam(CHIP, 1.7, 0, 3, lift=0.25),
      pic="The gold key sinks back into the chip; the glass lid closes over it. Gold label PRIVATE KEY · STAYS HERE.",
      motion="key back in, lid snaps shut", sound="click",
      st={"Key": dict(loc=(0, -0.07, 0.08), s=1.25), "Chip_lid": dict(s=1), "L_two": dict(s=H),
          "PubLock": dict(s=0.6, loc=(-1.25, -0.95, 1.3))}),
 dict(id="S09", t=14.3, vo="And a **public** key it hands to the website.", cam=cam(APEX, 3.8, -4, 8, lift=-0.2),
      pic="The teal padlock enters the tube and rides it over to the vault.",
      motion="padlock follows the tube, camera pans with it", sound="tube whoosh",
      st={"PubLock": dict(s=0.9, loc=[(0, (-1.6, -0.55, 1.85)), (0.5, (-0.2, -0.55, 2.86)), (1.0, (1.3, -0.55, 2.5))])}),
 dict(id="S10", t=16.6, vo="The site only stores the **public** key.", cam=cam(RACK, 3.3, 6, 6, lift=0.45),
      pic="Beside the vault, a pegboard labelled PUBLIC KEYS full of teal padlocks; the new one hangs on the last empty peg.",
      motion="padlock drops onto its peg with a small swing", sound="metal clink",
      st={"PubLock": dict(s=0.9, loc=[(0, (1.3, -0.55, 2.5)), (0.5, (3.6, -0.3, 1.3)), (1.0, (3.6, -0.02, 0.69))])}),
 dict(id="S11", t=18.8, vo="So if hackers break in, they steal a **lock**. Not a key.", cam=cam(RACK, 3.6, 6, 8, lift=0.4),
      pic="The red claw comes back and lifts one padlock off the board, then stops: label A LOCK. NOT A KEY.",
      motion="claw grabs and lifts on 'lock', freezes on 'not a key'", sound="claw servo, then a dry tick",
      st={"Claw": dict(loc=[(0, (2.7, -0.4, 5.0)), (0.35, (2.7, -0.05, 1.95)), (1.0, (2.7, -0.45, 2.45))]),
          "RackLock_00": dict(loc=[(0.35, (-0.45, -0.12, 1.65)), (1.0, (-0.45, -0.5, 2.15))]),
          "L_lockOnly": dict(s=1, loc=(3.15, -0.6, 0.15))}),
 dict(id="S12", t=22.0, vo="Say you **log in**.", cam=cam(PHONE, 3.3, -4, 4, lift=0.45),
      pic="Back on the phone; the button `Use a passkey` is pressed (a ring pulses out from it).",
      motion="button dips 2 mm and a ring expands", sound="tap",
      st={"Claw": dict(loc=(2.7, -0.4, 6.0)), "RackLock_00": dict(loc=(-0.45, -0.12, 1.65)), "L_lockOnly": dict(s=H),
          "Phone_btn": dict(s=[(0, 1.0), (0.3, 0.9), (0.6, 1.0)])}),
 dict(id="S13", t=23.2, vo="The site sends your phone a **challenge**: a random number, used once.", cam=cam(APEX, 4.2, -2, 10, lift=-0.1),
      pic="A steel coin stamped `7F3A 91C2` pops out of the vault top and rolls through the tube to the phone. Label CHALLENGE · USED ONCE.",
      motion="coin follows the tube; camera tracks", sound="coin ping + roll",
      st={"Coin": dict(s=1, loc=TUBE), "L_challenge": dict(s=1)}),
 dict(id="S14", t=26.6, vo="Your phone asks for your **face** or fingerprint.", cam=cam(CHIP, 2.2, 0, 3, lift=0.3),
      pic="The coin sits on top of the phone; a teal face-scan ring spins on the screen. Label FACE CHECK · ON THIS PHONE.",
      motion="ring draws on 'face', spins once", sound="scan sweep",
      st={"L_challenge": dict(s=H), "Coin": dict(loc=(-1.6, -0.65, 1.95)), "Scan": dict(s=1)}),
 dict(id="S15", t=28.6, vo="Your face **never** leaves the phone.", cam=cam(PHONE, 3.6, 0, 6, lift=0.6),
      pic="Wider: the scan stays on the phone; the tube above stays empty and dark.",
      motion="small pull-back to show the empty tube", sound="—",
      st={}),
 dict(id="S16", t=30.4, vo="Then the private key **signs** the challenge,", cam=cam((-1.6, -0.7, 1.55), 1.9, 0, 4, lift=0.15),
      pic="Lid opens, the gold key rises and stamps the coin: a gold seal appears on it.",
      motion="key presses into the coin on 'signs', seal flashes", sound="stamp thud",
      st={"Scan": dict(s=H), "Chip_lid": dict(s=H),
          "Key": dict(loc=[(0, (0, -0.07, 0.08)), (0.5, (0, -0.25, 0.75)), (1.0, (0, -0.07, 0.08))], s=1.5),
          "Coin_seal": dict(s=[(0, H), (0.5, 1.0)])}),
 dict(id="S17", t=32.3, vo="and sends back **only** the signature.", cam=cam(APEX, 4.2, -2, 10, lift=-0.1),
      pic="Lid closes. The sealed coin rides the tube back to the vault. Label SIGNATURE ONLY.",
      motion="coin follows the tube back", sound="tube whoosh (reverse)",
      st={"Chip_lid": dict(s=1), "Key": dict(loc=(0, -0.07, 0.08), s=1.25),
          "Coin": dict(loc=TUBE_BACK), "L_sig": dict(s=1)}),
 dict(id="S18", t=34.4, vo="The site checks it with the **public** key.", cam=cam(RACK, 3.0, 4, 6, lift=0.45),
      pic="The coin drops in front of the padlock board; the user's padlock lights up.",
      motion="coin slides to the padlock; padlock glows", sound="rising tone",
      st={"L_sig": dict(s=H), "Coin": dict(loc=(3.6, -0.35, 1.2))}),
 dict(id="S19", t=36.4, vo="**Match.**", cam=cam((3.6, -0.02, 0.85), 2.2, 4, 4, lift=0.3),
      pic="Shackle springs open with a teal flash. Big label MATCH.",
      motion="shackle up 6 cm, flash 100 ms", sound="lock click + chime",
      st={"PubLock_shackle": dict(loc=(0, 0, 0.21)), "L_match": dict(s=1, loc=(3.6, -0.55, 1.5))}),
 dict(id="S20", t=37.1, vo="**You're in.**", cam=cam(DOOR, 3.6, -6, 6, lift=0.5),
      pic="The vault door wheel spins and the door swings open; teal light spills out.",
      motion="wheel spins 120°, door swings 70°", sound="heavy latch + air",
      st={"L_match": dict(s=H), "V_door": dict(rot=[(0, (0, 0, 0)), (0.4, (0, math.radians(120), 0))], loc=[(0.4, (0, -0.61, 1.0)), (1.0, (0.75, -0.8, 1.0))])}),
 dict(id="S21", t=38.2, vo="No secret crossed the **internet**.", cam=cam(MID, 7.0, -10, 14, lift=0.6),
      pic="Wide: phone, tube, vault and pegboard in one frame. Tube core glows teal; label NO SECRET ON THE WIRE above it.",
      motion="pull-back to the widest shot so far", sound="bed swells",
      st={"Coin": dict(s=H), "L_nosecret": dict(s=1)}),
 dict(id="S22", t=40.4, vo="But the bigger win is **phishing**.", cam=cam((-5.2, -0.2, 1.2), 5.0, -12, 8, lift=0.5),
      pic="Second hook. The camera whips left past the phone to a second vault with a RED sign: `y0urbank.com`.",
      motion="fast whip-pan left, slight overshoot", sound="whoosh + low hit",
      st={"FTube": dict(s=1), "FTube_core": dict(s=1), "L_nosecret": dict(s=H), "V_door": dict(rot=(0, 0, 0), loc=(0, -0.61, 1.0))}),
 dict(id="S23", t=42.4, vo="Every passkey is tied to one website's **address**.", cam=dict(obj="Key_tag", dist=1.1, lens=40, lift=0.12),
      pic="Macro on the gold key in its chip: its tag reads `yourbank.com`.",
      motion="push-in to the tag", sound="tick",
      st={}),
 dict(id="S24", t=45.0, vo="A fake site with a look-alike name **asks** for it.", cam=cam((-3.4, -0.4, 1.9), 4.6, -6, 10, lift=0.0),
      pic="The fake vault fires a red coin `C0DE 6B1E` down a red tube toward the phone.",
      motion="red coin follows the red tube", sound="harsh ping",
      st={"FCoin": dict(s=1, loc=FTUBE[:3])}),
 dict(id="S25", t=47.4, vo="Your phone has **nothing** to give.", cam=cam(PHONE, 3.4, -10, 6, lift=0.55),
      pic="The chip stays shut; the red coin bounces off the phone's top. A red ✕ stamps over the screen.",
      motion="coin bounce; ✕ scales 1.4 → 1", sound="dull bonk + stamp",
      st={"FCoin": dict(loc=[(0, (-1.75, -0.55, 1.85)), (1.0, (-2.4, -0.6, 2.3))]), "XMark": dict(s=1)}),
 dict(id="S26", t=48.9, vo="No key exists for that **address**.", cam=cam(PHONE, 3.2, -4, 4, lift=0.5),
      pic="Label NO KEY FOR y0urbank.com above the phone, the gold key's `yourbank.com` tag visible below it.",
      motion="label types on", sound="tick per word",
      st={"XMark": dict(s=H), "L_nokey": dict(s=1), "FCoin": dict(s=H)}),
 dict(id="S27", t=51.0, vo="A password works **anywhere** you type it.", cam=cam((-5.0, -0.4, 1.1), 4.8, -8, 8, lift=0.5),
      pic="A paper slip `hunter2` slides into the fake vault's door; its sign flashes, door pops open. Fake site gets in.",
      motion="slip flies into the fake door", sound="paper swish + creak",
      st={"L_nokey": dict(s=H), "PW_slip1": dict(s=1.5, loc=[(0, (-3.8, -2.0, 1.2)), (1.0, (-5.2, -0.4, 1.0))], rot=(0, 0, 0)),
          "F_door": dict(loc=[(0.6, (0, -0.61, 1.0)), (1.0, (0.75, -0.8, 1.0))])}),
 dict(id="S28", t=53.0, vo="A passkey only works where it was **made**.", cam=cam((-1.6, -0.3, 1.2), 8.0, -70, 12, lift=0.4),
      pic="Wide on both: teal tube from phone to `yourbank.com` glowing; red tube to `y0urbank.com` goes dark.",
      motion="pull-back to show both sites", sound="chime",
      st={"PW_slip1": dict(s=H), "F_door": dict(loc=(0, -0.61, 1.0)), "FTube_core": dict(mat="PK_dark")}),
 dict(id="S29", t=55.2, vo="Passwords aren't going **away** tomorrow.", cam=cam((4.5, 2.0, 1.2), 8.5, 20, 10, lift=0.6),
      pic="The row of five vaults: mail, shop, game, work, bank.",
      motion="slow lateral track along the row", sound="bed",
      st={}),
 dict(id="S30", t=57.0, vo="But wherever you see 'use a **passkey**', take it.", cam=cam(PHONE, 3.0, -4, 4, lift=0.4),
      pic="Phone close-up, the teal `Use a passkey` button pressed; a teal ring pulses out.",
      motion="button press pulse", sound="tap + chime",
      st={"Phone_btn": dict(s=[(0, 1.0), (0.35, 0.9), (0.6, 1.0)])}),
 dict(id="S31", t=59.2, vo="And if someone you know still uses **one** password everywhere,", cam=cam((4.5, 2.0, 1.2), 8.5, 20, 10, lift=0.6),
      pic="The same slip `hunter2` hangs in front of every vault in the row: one password, five sites.",
      motion="slips pop in one per vault, left to right", sound="five ticks",
      st={**{f"PW_slip{k}": dict(s=2.6, rot=(0, 0, 0), loc=[(0.15 * k, (p[0], p[1] - 1.5, 0.3)), (0.15 * k + 0.2, p)])
             for k, p in enumerate([(1.3, -1.0, 1.0), (3.7, 2.0, 1.0), (6.1, 3.5, 1.0), (8.5, 5.0, 1.0), (10.9, 6.5, 1.0)])},
          **{f"PW_plain{k}": dict(body="hunter2") for k in range(5)}}),
 dict(id="S32", t=62.0, vo="send them **this**.", cam=cam(VAULT, 5.2, -18, 10, lift=0.5),
      pic="Bookend of S01: same framing, but the slips are gone and the PUBLIC KEYS board glows teal beside the vault.",
      motion="cut back to the opening frame, hold 1 s", sound="bed out on the last word",
      st={**{f"PW_slip{k}": dict(s=H) for k in range(6)}, "FTube": dict(s=H), "FTube_core": dict(s=H)}),
]
END_T = 63.5

# Real-voice timing (written by storyboard/retime.py) overrides the estimates above.
import json as _json, os as _os
_tp = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)) if "__file__" in globals() else r"C:/path/to/reels-studio/reels/passkey/blender", "timing.json")
if _os.path.exists(_tp):
    _tj = _json.load(open(_tp))
    for _s in SHOTS:
        _s["t"] = _tj["t"].get(_s["id"], _s["t"])
    END_T = _tj["end"]
