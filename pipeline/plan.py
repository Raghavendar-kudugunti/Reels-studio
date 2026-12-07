"""Stage 1: topic -> plan.json (research, sources, script, one scene per beat, the reel's look), written by Claude.
usage: python -I plan.py "<topic>" <motion|character> <out plan.json> [--from existing.json]
       python -I plan.py --fix-evidence <plan.json> <visuals.json>     (after capture: drop beats' evidence that failed)
Backends, first that works: ANTHROPIC_API_KEY (Messages API + web search) -> `claude -p` (your Claude Code login,
with WebSearch and WebFetch). --from skips the model and only validates a plan you wrote by hand.
Prints one JSON line: {"backend", "cost_usd", "words", "slug"}."""
import sys, os, json, re, subprocess, tempfile, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
TYPES = {"hook", "myth", "stat", "list", "flow", "compare", "chat", "code", "keyword", "icons", "analogy", "cta",
         "evidence", "phone", "counter", "strike", "waffle", "stamp", "title", "wheel"}
THEMES = {"advisory", "terminal", "lab", "ink", "warm", "classic", "studio"}
CAPTIONS = {"seam", "label", "token", "pill"}
MODEL = os.environ.get("REEL_MODEL", "claude-sonnet-5-5")


def ask_api(prompt):
    req = urllib.request.Request("https://api.anthropic.com/v1/messages", method="POST", headers={
        "x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01", "content-type": "application/json"},
        data=json.dumps({"model": MODEL, "max_tokens": 8000, "messages": [{"role": "user", "content": prompt}],
                         "tools": [{"type": "web_search_20250305", "name": "web_search", "max_uses": 8}]}).encode())
    r = json.load(urllib.request.urlopen(req, timeout=600))
    u = r["usage"]  # Sonnet list price: $3 / M input, $15 / M output, plus $10 per 1,000 searches
    searches = u.get("server_tool_use", {}).get("web_search_requests", 0)
    text = "".join(c.get("text", "") for c in r["content"] if c.get("type") == "text")
    return text, round(u["input_tokens"] * 3e-6 + u["output_tokens"] * 15e-6 + searches * .01, 4), "anthropic-api"


def ask_cli(prompt):
    # run outside the repo so the research session doesn't load this project's CLAUDE.md
    p = subprocess.run(["claude", "-p", "--output-format", "json", "--model", "sonnet", "--max-turns", "30",
                        "--allowedTools", "WebSearch", "WebFetch"],
                       input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=1200, cwd=tempfile.gettempdir())
    r = json.loads(p.stdout or "{}")
    if r.get("is_error") or not r.get("result"):
        sys.exit("plan: `claude -p` failed (%s). Run `claude` once and /login, or set ANTHROPIC_API_KEY, "
                 "or pass --plan <file>." % (r.get("result") or p.stderr.strip()[:200]))
    # signed in with a Claude subscription (Pro/Max), so this is not billed per call; total_cost_usd is only the API-equivalent figure
    return r["result"], 0.0, "claude-cli (subscription; API-equivalent $%.3f)" % r.get("total_cost_usd", 0)


def norm(w):
    return re.sub(r"[^a-z0-9%']", "", w.lower())


def flat(s):
    return re.sub(r"\s+", " ", s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')).strip()


def fallback(b, why):
    """A beat whose evidence can't be shown keeps its words but gets a plain card naming the claim (never a fake screenshot)."""
    words = b["say"].rstrip(".?!").split()
    b["scene"] = {"type": "keyword", "term": " ".join(words[:3])[:18], "def": " ".join(words[3:12])[:50], "fallback": why}


def validate(plan, mode):
    beats = plan["beats"]
    assert 5 <= len(beats) <= 18, f"{len(beats)} beats"
    if mode == "clean":  # the clean studio look is fixed: light studio, black-pill captions, no presenter
        plan["theme"], plan["captions"] = "studio", "pill"
    plan["theme"] = plan.get("theme") if plan.get("theme") in THEMES else "classic"
    plan["captions"] = plan.get("captions") if plan.get("captions") in CAPTIONS else ("token" if plan["theme"] == "classic" else "seam")
    srcs = {}
    for s in plan.get("sources", []):
        if s.get("id") and s.get("url"):
            s["quote"] = flat(s.get("quote", ""))
            s["shot"] = "viewport" if s.get("shot") == "viewport" else "passage"
            srcs[s["id"]] = s
    plan["sources"] = list(srcs.values())
    for i, b in enumerate(beats):
        b["say"] = re.sub(r"\s+", " ", b["say"]).strip()
        sc = b.setdefault("scene", {"type": "hook", "lines": [b["say"][:28]]})
        assert sc.get("type") in TYPES, f"beat {i + 1}: unknown scene type {sc.get('type')}"
        words = [norm(w) for w in b["say"].split()]
        b["keys"] = [k for k in b.get("keys", []) if norm(k) in words][:2]
        for it in sc.get("items", []) + sc.get("steps", []):  # 'on' words must be spoken, else fall back to even spacing
            if isinstance(it, dict) and it.get("on") and norm(it["on"]) not in words:
                it.pop("on")
        if sc["type"] in ("evidence", "phone"):
            src = srcs.get(sc.get("source"))
            if not src:
                fallback(b, "no such source")
            elif sc["type"] == "evidence":
                hl = flat(sc.get("highlight", ""))
                sc["highlight"] = hl if hl and hl.lower() in src["quote"].lower() else src["quote"]  # highlight must be part of the quote
        b["host"] = b.get("host", "none") if mode == "character" else "none"
        if b["host"] not in ("none", "split", "full"):
            b["host"] = "none"
        if b["host"] == "full" and sc["type"] in ("evidence", "phone"):  # a full-screen face would hide the proof
            b["host"] = "split"
    if mode == "character" and not any(b["host"] != "none" for b in beats):
        beats[0]["host"], beats[-1]["host"] = "split", "full"
    plan["slug"] = re.sub(r"[^a-z0-9-]+", "-", plan.get("slug") or plan["title"].lower()).strip("-")[:24] or "reel"
    plan["mode"] = mode
    return plan


def fix_evidence(plan_p, vis_p):
    plan, vis = json.load(open(plan_p, encoding="utf-8")), json.load(open(vis_p, encoding="utf-8"))
    dropped = []
    for b in plan["beats"]:
        sc = b["scene"]
        if sc["type"] in ("evidence", "phone") and not vis.get(sc.get("source"), {}).get("ok"):
            why = vis.get(sc.get("source"), {}).get("reason", "not captured")
            dropped.append(f"{sc.get('source')}: {why}")
            fallback(b, why)
    json.dump(plan, open(plan_p, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps({"evidence_beats": sum(b["scene"]["type"] in ("evidence", "phone") for b in plan["beats"]), "dropped": dropped}))


def main():
    if sys.argv[1] == "--fix-evidence":
        return fix_evidence(sys.argv[2], sys.argv[3])
    topic, mode, out = sys.argv[1], sys.argv[2], sys.argv[3]
    if "--from" in sys.argv:
        plan, cost, backend = json.load(open(sys.argv[sys.argv.index("--from") + 1], encoding="utf-8")), 0.0, "hand-written"
    else:
        prompt = open(os.path.join(HERE, "plan_prompt.md"), encoding="utf-8").read().replace("{{TOPIC}}", topic).replace("{{MODE}}", mode)
        text, cost, backend = ask_api(prompt) if os.environ.get("ANTHROPIC_API_KEY") else ask_cli(prompt)
        m = re.search(r"\{.*\}", text, re.S)
        plan = json.loads(m.group(0))
    plan.setdefault("title", topic)
    plan = validate(plan, mode)
    json.dump(plan, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    words = sum(len(b["say"].split()) for b in plan["beats"])
    print(json.dumps({"backend": backend, "cost_usd": cost, "words": words, "slug": plan["slug"],
                      "theme": plan["theme"], "captions": plan["captions"], "sources": len(plan["sources"])}))


main()
