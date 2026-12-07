# 06 · Topic → look rulebook

How the three channels match their visuals to the subject, written as a decision procedure. Run it before writing any storyboard.

## Step 1 — classify the topic by what the viewer is missing
| The viewer is missing… | Topic shape | Reference examples | Look |
|---|---|---|---|
| **how an invisible mechanism works** | "Everyone thinks X. Actually…" / "How does X really work?" | quantum search (d1), internet scanning (d2), voting power (d3) | **A · Stage** (continuous world) |
| **what just happened and whether to believe it** | "X just did Y" + proof + catch | GTA on Mac (v1), Riemann claim (v2), lead→gold (v3) | **C · News cut** |
| **why a piece of AI/tech news matters** | news claim + one concept + catch | VP vs VNP (x1), AGI test (x2), teen's app (x3) | **B · Paper collage** (or C if mostly proof artifacts) |

Tie-breakers: no presenter footage available → A or B (both are 100 % code). Topic is mainly people and money → A with the flat-cartoon set. Topic is mainly proof documents (tweets, papers, repos) → C.

## Step 2 — pick the sub-world from the subject's own material (Look A)
| Subject's material | Sub-world | Ground / accent | Renderer |
|---|---|---|---|
| physical hardware, physics, chips | dark 3D studio | black, gold metal, one magenta/cyan glow on the active part | Three.js |
| software, networks, security, AI | dark UI world: windows, terminals, chips of text, a globe | `#0B0C0F`, white ink, blue keyword box, green = chosen/ok, red = wrong | HTML/SVG + Three.js for fields |
| business, money, people, history | flat cartoon room set | light wall + tan floor, brand colours of the companies | SVG |

## Step 3 — choose the analogy object (all looks)
The analogy must be **an object the viewer has touched this week**, it must be able to **multiply** (1 → 1,000) and to **react** (glow, rise, lock, cross out). Zedan: suitcase lock. 100x: Excel formula, Lego, rule book. Varun: building blocks, periodic-table tile.

## Step 4 — choose the visual device per beat by information shape
| Line shape | Device | Seen in |
|---|---|---|
| a number lands | hero numeral + odometer roll + mono label | d1 "500 tries", d2 "74.0", d3 "13 % → 61 %" |
| all possibilities | one object → field of N copies receding in perspective | d1 1,000 locks |
| likelihood / amount | object heights / tube gauges / bars | d1 sticks, d3 tubes |
| myth vs truth | wrong item ✕ stamped red, right one lit | d1 random code ✕ |
| steps in order | stack that builds one layer per word | v1 Mac translator stack |
| time span | ruler timeline scrolling + year counter | x1 1979 → 2026 |
| proof | real UI recreated (tweet, page, terminal) + highlighter | v2, x3, d2 |
| a person | cut-out photo on a plinth + name + quote card | x1 Leslie Valiant |
| "it's alive / it's acting" | cursor or bot moves and clicks; the click causes the change | x1 cursor, d2 bots |

## Step 5 — choose the sound to match the look
A → dark ambient bed −16 dB; B → light warm pulse −8 dB; C → driving bed −7 dB, impacts on reveals. (Details: [05_audio_sync.md](05_audio_sync.md).)

## Worked decision for the proposed video
Topic: *How ChatGPT actually writes an answer.* The viewer is missing **an invisible mechanism** → Look A. Subject material = **software/AI** → dark UI world. Analogy object = **the phone keyboard's word suggestions** (touched daily, multiplies into a field of ~100,000 word pieces, reacts by rising into bars). No presenter footage needed → fully code-rendered.
