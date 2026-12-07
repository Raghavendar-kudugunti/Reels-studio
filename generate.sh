#!/usr/bin/env bash
# One command, topic in -> vertical reel MP4 out.
#   ./generate.sh "your topic" --mode character      # talking presenter + motion graphics
#   ./generate.sh "your topic" --mode motion         # motion graphics only
#   ./generate.sh "your topic" --mode clean          # bright minimal studio look, kinetic type, no presenter
# Options:  --plan <plan.json>   skip the script-writing model and use a plan you wrote (same schema)
#           --tts kokoro|elevenlabs   default: elevenlabs when ELEVENLABS_API_KEY is set, else kokoro (free, local)
#           --voice <id>         Kokoro: am_michael (motion) / af_heart (character); ElevenLabs: a voice_id (Nichalia / Bryan)
#           --face <portrait.png> presenter photo for character mode (default: our AI host)
#           --speed <x>          voice speed, default 1.15 (ElevenLabs) / 1.25 (Kokoro)
#           --resume <slug>      continue reels/<slug>: reuse its plan, captures and recorded voice (no new research
#                                or voice credits), redo everything after the voice. TOPIC is then ignored.
# Output:   reels/<slug>/renders/<slug>_vNN.mp4 (never overwritten), run.json with time and cost per stage,
#           then the gallery (gallery/index.html) is rebuilt with every render.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
P="$ROOT/pipeline"
TOPIC="${1:?usage: ./generate.sh \"topic\" --mode character|motion}"; shift
MODE=motion PLAN_IN="" RESUME="" VOICE="" TTS="" FACE="$ROOT/reels/mcp-connectors/host/host_b_portrait.png" SPEED=""
while [ $# -gt 0 ]; do case "$1" in
  --mode) MODE="$2"; shift 2;; --plan) PLAN_IN="$2"; shift 2;; --resume) RESUME="$2"; shift 2;; --voice) VOICE="$2"; shift 2;;
  --face) FACE="$2"; shift 2;; --tts) TTS="$2"; shift 2;; --speed) SPEED="$2"; shift 2;; *) echo "unknown option $1"; exit 2;; esac; done
[ "$MODE" = motion ] || [ "$MODE" = character ] || [ "$MODE" = clean ] || { echo "--mode must be character, motion or clean"; exit 2; }
# keys: from .env next to this script (KEY=value lines, never committed), else the Windows user environment
if [ -f "$ROOT/.env" ]; then
  while IFS='=' read -r K V; do K="${K//[[:space:]]/}"; V="$(printf '%s' "$V" | tr -d '\r"')"
    case "$K" in ''|\#*) continue;; esac; [ -n "$V" ] && [ -z "${!K:-}" ] && export "$K=$V"; done < "$ROOT/.env"
fi
for K in ELEVENLABS_API_KEY ANTHROPIC_API_KEY; do
  if [ -z "${!K:-}" ] && command -v powershell.exe >/dev/null; then
    V=$(powershell.exe -NoProfile -Command "[Environment]::GetEnvironmentVariable('$K','User')" | tr -d '\r'); [ -n "$V" ] && export "$K=$V"; fi
done; unset V
[ -n "$TTS" ] || { [ -n "${ELEVENLABS_API_KEY:-}" ] && TTS=elevenlabs || TTS=kokoro; }
[ "$TTS" = kokoro ] || [ -n "${ELEVENLABS_API_KEY:-}" ] || { echo "--tts elevenlabs needs ELEVENLABS_API_KEY in the environment"; exit 2; }
# ElevenLabs at 1.2 read 207 wpm and Kokoro at 1.1 read 148; these defaults land near 180
[ -n "$SPEED" ] || { [ "$TTS" = elevenlabs ] && SPEED=1.15 || SPEED=1.25; }  # Ergo at 1.05 + tightening: 149 wpm
if [ -z "$VOICE" ]; then  # character: a woman's voice to match the default host; motion: a man's
  if [ "$TTS" = elevenlabs ]; then case "$MODE" in character) VOICE=XfNU2rGpBa01ckF309OY;; clean) VOICE=Xju4Klbc1r0SkckSAl5Q;; *) VOICE=bPMKpgEe88vKSwusXTMU;; esac   # Nichalia / Joel / Bryan
  else [ "$MODE" = character ] && VOICE=af_heart || VOICE=am_michael; fi; fi

PY="$ROOT/tools/.venv/Scripts/python.exe"; [ -x "$PY" ] || PY="$ROOT/tools/.venv/bin/python"
PW="${PW_DIR:-$(ls -d "$LOCALAPPDATA"/npm-cache/_npx/*/node_modules/playwright-core 2>/dev/null | head -1)}"
[ -d "$PW" ] || { echo "playwright-core not found: run  npx --yes explainroo doctor --fetch  (or set PW_DIR)"; exit 2; }
KIT="$ROOT/pipeline/kit"
T_ALL=$(date +%s)
stamp() { date +%s.%N; }
declare -A SEC
run() { local name="$1"; shift; local t0; t0=$(stamp); echo "== $name" >&2; local out; out=$("$@"); echo "$out" >&2;
        SEC[$name]=$(python -c "print(round($(stamp)-$t0,1))"); LAST="$out"; }

if [ -n "$RESUME" ]; then  # mode comes from the saved plan
  R="$ROOT/reels/$RESUME"; [ -f "$R/plan.json" ] || { echo "no plan at $R/plan.json"; exit 2; }
  MODE=$(python -c "import json,sys;print(json.load(open(sys.argv[1],encoding='utf-8'))['mode'])" "$R/plan.json")
fi
WORK="$(mktemp -d)"
# 1. plan (script + scenes)
if [ -n "$RESUME" ]; then
  SLUG="$RESUME"; PLAN_INFO=$(cat "$R/plan_info.json" 2>/dev/null || echo '{"backend":"resumed","cost_usd":0}'); EVID_INFO=$(cat "$R/evidence_info.json" 2>/dev/null || echo '{}')
  VOICE_INFO=$(cat "$R/audio/voice_info.json" 2>/dev/null || echo '{}'); rm -rf "${WORK:?}"
  [ -f "$R/audio/voice_raw.wav" ] || { echo "no recorded voice at $R/audio/voice_raw.wav"; exit 2; }
else
if [ -n "$PLAN_IN" ]; then run plan "$PY" -I "$P/plan.py" "$TOPIC" "$MODE" "$WORK/plan.json" --from "$PLAN_IN"
else run plan "$PY" -I "$P/plan.py" "$TOPIC" "$MODE" "$WORK/plan.json"; fi
PLAN_INFO="$LAST"
SLUG=$(python -c "import json,sys;print(json.load(open(sys.argv[1],encoding='utf-8'))['slug'])" "$WORK/plan.json")
R="$ROOT/reels/$SLUG"; mkdir -p "$R/audio" "$R/page" "$R/renders"
cp "$WORK/plan.json" "$R/plan.json"; rm -rf "${WORK:?}"
python -c "import json,sys;print(' '.join(b['say'] for b in json.load(open(sys.argv[1],encoding='utf-8'))['beats']))" "$R/plan.json" > "$R/script.txt"
printf '%s' "$PLAN_INFO" > "$R/plan_info.json"

# 1b. evidence: screenshot each cited passage on the real page; beats whose source can't be captured lose the card
EVID_INFO='{}'
if python -c "import json,sys;sys.exit(0 if json.load(open(sys.argv[1],encoding='utf-8')).get('sources') else 1)" "$R/plan.json"; then
  run evidence node "$P/capture.mjs" "$PW" "$R/plan.json" "$R/page/visuals"
  run evidence_fix "$PY" -I "$P/plan.py" --fix-evidence "$R/plan.json" "$R/page/visuals/visuals.json"
  EVID_INFO="$LAST"; printf '%s' "$EVID_INFO" > "$R/evidence_info.json"
fi

# 2. voice: ElevenLabs (paid, your key) or Kokoro (free, local)
if [ "$TTS" = elevenlabs ]; then run voice "$PY" -I "$P/tts_elevenlabs.py" "$R/script.txt" "$R/audio/voice_raw.wav" "$VOICE" "$SPEED"
else run voice node "$P/tts_kokoro.mjs" "$R/script.txt" "$R/audio/voice_raw.wav" "$VOICE" "$SPEED"; fi
VOICE_INFO="$LAST"; printf '%s' "$VOICE_INFO" > "$R/audio/voice_info.json"
fi  # end of the stages a resume skips
# 2b. tighten: shrink the pauses between sentences (ElevenLabs takes ran ~125 wpm, the references run 170-200)
run tighten bash -c "'$PY' -I '$ROOT/tools/transcribe.py' '$R/audio' '$R/audio/voice_raw.wav' >/dev/null && KEEP='{}' '$PY' -I '$ROOT/tools/tighten_vo.py' '$R/audio/voice_raw.wav' '$R/audio/voice_raw.json' '$R/audio/tight' && cp '$R/audio/tight.wav' '$R/audio/voice.wav'"
# 3. word times (Whisper, local) + alignment
run transcribe "$PY" -I "$ROOT/tools/transcribe.py" "$R/audio" "$R/audio/voice.wav"
run align "$PY" -I "$P/align.py" "$R/plan.json" "$R/audio/voice.json" "$R/timeline.json"
ALIGN_INFO="$LAST"
# 4. presenter (character mode only, SadTalker on the GPU)
rm -f "$R/page/host.json"
HOST_INFO='{}'
if [ "$MODE" = character ]; then run presenter "$PY" -I "$P/host.py" "$R/timeline.json" "$R/audio/voice.wav" "$FACE" "$R/page"; HOST_INFO="$LAST"; fi
# 5. page, 6. sound
run page "$PY" -I "$P/build_page.py" "$R/timeline.json" "$R/page"
run sound "$PY" -I "$P/mix.py" "$R/timeline.json" "$R/audio/voice.wav" "$KIT" "$R/audio/reel"
MIX_INFO="$LAST"
# 7. render (Chrome frame by frame -> H.264), next free version number
V=1; while [ -e "$R/renders/${SLUG}_v$(printf %02d $V).mp4" ]; do V=$((V+1)); done
OUT="$R/renders/${SLUG}_v$(printf %02d $V).mp4"
run render node "$ROOT/tools/render_seek.mjs" "$PW" "$R/page/reel.html" --video "$OUT" "$R/audio/reel_mix.wav"
# 8. check: contact sheet (one frame every 2 s) + does the finished file still say every word?
run check bash -c "ffmpeg -v error -y -i '$OUT' -vf 'fps=0.5,scale=270:-1,tile=8x4' -frames:v 1 '${OUT%.mp4}_sheet.jpg' && '$PY' -I '$ROOT/tools/transcribe.py' '$R/audio/check' '$OUT' >/dev/null && '$PY' -I '$P/check.py' '$R/script.txt' '$R/audio/check/$(basename "${OUT%.mp4}").json'"
CHECK_INFO="$LAST"

TOTAL=$(( $(date +%s) - T_ALL ))
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")
SECJSON=$(for k in "${!SEC[@]}"; do printf '"%s":%s,' "$k" "${SEC[$k]}"; done)
# values go in through the environment and a quoted heredoc: a prompt with quotes or $ signs can't break this
export RUN_OUT="$OUT" RUN_TOPIC="$TOPIC" RUN_MODE="$MODE" RUN_TTS="$TTS" RUN_DUR="$DUR" RUN_TOTAL="$TOTAL" RUN_SEC="{${SECJSON%,}}"   RUN_PLAN="$PLAN_INFO" RUN_VOICE="$VOICE_INFO" RUN_ALIGN="$ALIGN_INFO" RUN_HOST="$HOST_INFO" RUN_MIX="$MIX_INFO" RUN_CHECK="$CHECK_INFO" RUN_EVID="$EVID_INFO"   RUN_RATE="${ELEVEN_USD_PER_1K:-0.167}"
python - <<'EOF'
import json, os
E = os.environ
j = lambda k: json.loads(E[k] or "{}")
plan, voice = j("RUN_PLAN"), j("RUN_VOICE")
v = round(voice.get("characters", 0) / 1000 * float(E["RUN_RATE"]), 3) if E["RUN_TTS"] == "elevenlabs" else 0.0  # Starter: 5 USD per 30,000 characters
out = E["RUN_OUT"].replace("\\", "/")
run = {"topic": E["RUN_TOPIC"], "mode": E["RUN_MODE"], "voice": E["RUN_TTS"] + ":" + voice.get("voice", ""), "voice_chars": voice.get("characters", 0),
       "video": out.split("/reels/")[-1], "duration_s": round(float(E["RUN_DUR"]), 2), "wall_time_s": int(E["RUN_TOTAL"]), "stage_s": j("RUN_SEC"),
       "cost_usd": {"script": plan.get("cost_usd", 0), "voice": v, "presenter": 0, "render": 0, "total": round(plan.get("cost_usd", 0) + v, 3)},
       "script_backend": plan.get("backend"), "align": j("RUN_ALIGN"), "presenter": j("RUN_HOST"), "sound": j("RUN_MIX"), "check": j("RUN_CHECK"), "evidence": j("RUN_EVID")}
json.dump(run, open(out[:-4] + "_run.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(json.dumps(run, indent=1, ensure_ascii=False))
EOF
"$PY" -I "$P/gallery.py" "$ROOT" >&2
echo "done: $OUT"
