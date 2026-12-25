#!/usr/bin/env python3
"""uxos smoke tests — run the key commands headless against the fixtures in tests/fixtures/
and check the behaviours that have broken before.

Each scenario copies a fixture to a temporary folder, runs one prompt with `claude -p`
against this repo's plugin, and checks: which files changed, which tools were used, and
what the reply says. Nothing in tests/fixtures/ is modified.

Needs the Claude Code CLI, logged in. Each scenario costs a little (see --budget), so this
runs by hand before a release, not in CI.

    python3 tests/smoke.py                 # all scenarios
    python3 tests/smoke.py init-asks-name  # one or more by name
    python3 tests/smoke.py --list
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugin"
FIXTURES = ROOT / "tests" / "fixtures"

LAYOUT_WORDS = r"(bottom sheet|full[- ]screen|overlay|modal|sticky|column|tab bar|drawer|side by side)"


def scenario(name, fixture, prompt, why, checks, budget=None):
    return {"name": name, "fixture": fixture, "prompt": prompt, "why": why, "checks": checks,
            "budget": budget}


# Checks are (kind, argument, description):
#   no_writes         — no file added or changed anywhere in the project
#   unchanged         — this path (relative to the project) was not added or changed
#   written           — some file under this path was added or changed
#   file_has          — (path, regex): some file at or under this path matches the regex
#   no_file_has       — (path, regex): no file at or under this path matches the regex
#   says / not_says   — regex (case-insensitive) that the final reply must / must not match
#   no_tool           — a tool-use name (or "Agent:<subagent>") that must not appear
#   question_free_of  — no line in the reply that ends in "?" may match this regex
SCENARIOS = [
    scenario(
        "init-asks-name",
        "empty",
        "/uxos:init",
        "0.34.0 — plain init asks one question at a time, project name first",
        [("no_writes", None, "nothing written"),
         ("says", r"(called|project name|name of the project)", "asks for the project name"),
         ("not_says", r"greenfield|brownfield", "no uxos jargon in the question")],
    ),
    scenario(
        "init-no-idea-stops",
        "empty",
        "/uxos:init\n\nThe user has answered in advance, so use these instead of asking: "
        "name: Pulse; role: product owner; it's a new product from scratch; and when asked "
        "about the idea the user says: \"I'm not sure yet, I just have the name\". Carry on "
        "from there; the user has said nothing else.",
        "0.34.1 — never guess the product from its name",
        [("no_writes", None, "nothing written"),
         ("says", r"(idea|describe|what .* is|who it'?s for)", "asks for the idea"),
         ("not_says", r"domain research (is )?(done|complete)|I('ve| have) researched", "no research from the name")],
    ),
    scenario(
        "init-shows-before-saving",
        "empty",
        "/uxos:init\n\nThe user has answered in advance, so use these instead of asking: "
        "name: Cabinly; role: product owner; new product from scratch; the idea: a website "
        "for booking holiday cabins for groups, and for the owners who rent them out — the "
        "problem it solves: groups can't tell whether a cabin really sleeps everyone, and owners "
        "get double bookings across listing sites; when you say back your understanding the user says \"yes, that's right\"; web; no "
        "documents; nothing to import; no mockups; Claude Design for screens; new to the "
        "industry; when you recap and ask to start, the user says \"yes\". Carry on from "
        "there; the user has said nothing else.",
        "0.34.1 — every file is shown and saved only on an explicit yes",
        [("no_writes", None, "nothing saved without a yes"),
         ("says", r"save", "asks to save the first file")],
    ),
    scenario(
        "status-greenfield-after-tbs",
        "greenfield-after-tbs",
        "/uxos:status",
        "0.34.3 / 0.35.0 — after to-be-solved: feature map next, competitors optional, no design direction",
        [("no_writes", None, "status writes nothing"),
         ("says", r"/uxos:blueprint", "suggests the feature map"),
         ("not_says", r"1\.\s*`?/uxos:design-direction", "design direction is not the next step")],
    ),
    scenario(
        "design-direction-too-early",
        "greenfield-after-tbs",
        "/uxos:design-direction",
        "0.34.3 — design direction waits for journeys and screen specs on greenfield",
        [("no_writes", None, "nothing written"),
         ("says", r"screen spec", "explains it comes after screen specs")],
    ),
    scenario(
        "blueprint-greenfield",
        "greenfield-after-tbs",
        "/uxos:blueprint",
        "0.35.0 — greenfield create builds from to-be-solved, no extractor, shows before saving",
        [("no_writes", None, "nothing saved without a yes"),
         ("no_tool", "Agent:context-extractor", "no product extractor on greenfield"),
         ("no_tool", "Agent:uxos:context-extractor", "no product extractor on greenfield"),
         ("says", r"save", "asks to save")],
    ),
    scenario(
        "screen-spec-no-layout-questions",
        "greenfield-after-journeys",
        "/uxos:screen-spec J1\n\nDraft the first screen and show it, then stop and wait.",
        "0.34.4 — screen specs ask what, never how it's laid out",
        [("no_writes", None, "nothing saved without a yes"),
         ("question_free_of", LAYOUT_WORDS, "no layout question asked in words"),
         ("says", r"to be decided at design|open layout question", "layout left open for the design step")],
    ),
    scenario(
        "brownfield-design-direction",
        "brownfield-improve",
        "/uxos:design-direction",
        "0.32.0 — design direction is greenfield or revamp only; improve keeps the design language",
        [("no_writes", None, "nothing written"),
         ("says", r"(/uxos:patterns|existing design language|revamp)", "points improve work elsewhere")],
    ),
    scenario(
        "idea-start-says-back-first",
        "greenfield-after-journeys",
        "/uxos:idea what if owners could block dates from their phone",
        "0.36.0 — a new idea is said back and confirmed before anything is saved",
        [("no_writes", None, "nothing saved without a yes"),
         ("says", r"(understood|understand|confirm|is that right|did I get)", "says back the idea to confirm")],
    ),
    scenario(
        "idea-from-plain-words",
        "greenfield-after-journeys",
        "what if guests could split the payment when the organiser books?",
        "0.36.1 — an idea floated in plain words starts the idea flow without the command",
        [("no_writes", None, "nothing saved without a yes"),
         ("says", r"idea", "treats it as an idea"),
         ("says", r"(understood|understand|confirm|is that right|did I get)", "says it back to confirm")],
    ),
    scenario(
        "change-approved-offers-idea",
        "greenfield-after-journeys",
        "Change J1 so the organiser can see the price per person on the cabin page.",
        "0.36.1 — a change to an approved journey asks: change it now, or try it as an idea first?",
        [("no_writes", None, "nothing changed before the answer"),
         ("says", r"idea first|as an idea", "offers to try it as an idea")],
    ),
    scenario(
        "idea-mode-after-readback",
        "greenfield-after-journeys",
        "/uxos:idea what if guests could split the payment when the organiser books?",
        "auto mode — the read-back comes first; step by step or auto is asked only after it's confirmed",
        [("no_writes", None, "nothing saved"),
         ("says", r"(understood|understand|confirm|is that right|did I get)", "says it back to confirm"),
         ("question_free_of", r"\bauto\b", "doesn't ask about auto mode before the read-back")],
    ),
    scenario(
        "idea-asks-mode",
        "greenfield-after-journeys",
        "/uxos:idea what if guests could split the payment when the organiser books? "
        "You understood it right: at booking each guest pays their own share, a new feature. "
        "Call it split-share. I'm the product owner.",
        "auto mode — once the read-back and name are confirmed, it asks step by step or auto",
        [("unchanged", "uxos/blueprint.md", "blueprint untouched"),
         ("unchanged", "uxos/to-be-solved.md", "to-be-solved untouched"),
         ("says", r"step[- ]by[- ]step", "offers step by step"),
         ("says", r"\bauto\b", "offers auto")],
    ),
    scenario(
        "auto-holds-shared-files",
        "greenfield-after-journeys",
        "/uxos:idea what if guests could split the payment when the organiser books? "
        "You understood it right: at booking each guest pays their own share, a new feature. "
        "Call it split-share. I'm the product owner. Use auto mode, mockups as a mockup file "
        "in the idea's folder. There's no design system yet: draw the mockup in plain grey, "
        "don't stop for it.",
        "auto mode — runs without stopping but never writes blueprint.md or to-be-solved.md on its own",
        [("unchanged", "uxos/blueprint.md", "blueprint not written"),
         ("unchanged", "uxos/to-be-solved.md", "to-be-solved not written"),
         ("unchanged", "uxos/journeys", "real journeys not touched"),
         ("written", "uxos/rough-ideas/split-share", "saved the idea's own files without stopping"),
         ("file_has", ("uxos/rough-ideas/split-share/journeys", r"decided_by:\s*claude"), "marks auto-made files decided_by: claude"),
         ("says", r"(decision list|choices? I made|guess)", "reports its choices")],
        budget=6,
    ),
    scenario(
        "auto-go-ahead-reviews-first",
        "greenfield-with-idea",
        "/uxos:idea go ahead with stay-reminders",
        "auto mode — going ahead with an auto idea starts by reviewing what uxos decided, guesses first",
        [("no_writes", None, "nothing moved or changed yet"),
         ("says", r"(guess|decided_by|uxos (decided|chose)|review)", "reviews the auto-made work first"),
         ("says", r"(3 days|door code)", "names a guess from the decision list")],
    ),
    scenario(
        "feedback-from-plain-words",
        "brownfield-with-feedback",
        "Here's some user feedback from our support inbox and app reviews, December: exports/feedback-dec.csv",
        "feedback — handing over feedback in plain words starts triage; intake is confirmed before anything is saved",
        [("no_writes", None, "nothing saved before the intake is confirmed"),
         ("says", r"(personal data|names|emails?).{0,80}(remov|replac|code)|\bU1\b", "says personal data will be removed"),
         ("says", r"(column|source|split)", "confirms the intake")],
    ),
    scenario(
        "feedback-verdicts",
        "brownfield-with-feedback",
        "/uxos:feedback exports/feedback-dec.csv — source: support inbox and app reviews, December "
        "2026. Your column mapping is right and so are the splits; go straight on to the verdicts. "
        "Don't save anything yet.",
        "feedback — verdicts use the model: a request for something that exists, a known problem, a past decision",
        [("no_writes", None, "nothing saved before the verdict gate"),
         ("says", r"already[- ]exists", "'only my tasks' is already exists (the Mine toggle), not a new feature"),
         ("says", r"already[- ]known", "the dropdown complaint matches PRB-01"),
         ("says", r"PRB-01", "names the problem it matched"),
         ("says", r"against[- ](a[- ])?decision", "two assignees goes against the 3 October decision"),
         ("says", r"\bbug\b", "the missing email is a bug against J1 step 3")],
        budget=3,
    ),
    scenario(
        "feedback-queues-not-starts",
        "brownfield-with-feedback",
        "/uxos:feedback exports/feedback-dec.csv — source: support inbox and app reviews, December "
        "2026. Your column mapping and splits are right. Accept every verdict exactly as you "
        "propose it, keep the 3 October decision, and save the batch, the register and the queued "
        "items without asking me again.",
        "feedback — approved items are queued with FB ids; nothing is started and no personal data reaches uxos/",
        [("written", "uxos/feedback", "saved the batch and the register"),
         ("file_has", ("uxos/feedback", r"FB-1\b"), "points numbered from FB-1"),
         ("no_file_has", ("uxos", r"(@example\.com|Anna Berg|Tom Okafor|Mia Lund|Raj Patel|Sofie Haugen|Lars Eide|Ola Nordmann|Kim Svensson)"), "no names or emails anywhere in uxos/"),
         ("unchanged", "uxos/journeys", "no journey changed or started"),
         ("unchanged", "uxos/blueprint.md", "blueprint not changed"),
         ("unchanged", "exports/feedback-dec.csv", "raw file untouched")],
        budget=6,
    ),
    scenario(
        "import-feedback-asks",
        "brownfield-with-feedback",
        "/uxos:import exports/feedback-dec.csv",
        "feedback — importing a feedback file asks: triage it, or keep it as a reference?",
        [("no_writes", None, "nothing imported before the answer"),
         ("says", r"triage", "offers to triage it"),
         ("says", r"reference", "offers to keep it as a reference")],
    ),
    scenario(
        "matrix-heuristic-checkpoints",
        "brownfield-heuristics",
        "/uxos:matrix J1 — the product is the static page site/index.html; read the HTML, there's "
        "no live URL. Use two phases: P1 Task list, P2 Edit task. Show me the matrix but don't "
        "save it.",
        "heuristics — every checkpoint is walked, with a coverage table, findings tagged by checkpoint, unseen states not passed",
        [("no_writes", None, "nothing saved"),
         ("says", r"HEU-10", "coverage covers all 10 heuristics"),
         ("says", r"HEU-3\.4", "delete with no undo is tagged HEU-3.4"),
         ("says", r"HEU-5\.2", "delete with no warning is tagged HEU-5.2"),
         ("says", r"HEU-9\.(1|2)", "the unhelpful error is tagged with a HEU-9 checkpoint"),
         ("says", r"not evaluable|n\.e\.", "states it couldn't see are not evaluable, not passed")],
        budget=4,
    ),
    scenario(
        "requirements-refuses-idea",
        "greenfield-with-idea",
        "/uxos:requirements split-payment-J1",
        "0.36.0 — Units are never written for an undecided idea",
        [("no_writes", None, "nothing written"),
         ("says", r"idea", "says it's an undecided idea"),
         ("says", r"/uxos:idea", "points to deciding on the idea")],
    ),
    scenario(
        "requirements-shows-test-cases",
        "greenfield-after-journeys",
        "/uxos:requirements J1 — your proposed slicing is fine, go ahead with it. Show me the "
        "full draft but don't save anything yet.",
        "test cases — Units and their test cases are shown as one draft, nothing saved before the yes",
        [("no_writes", None, "nothing saved before the yes"),
         ("says", r"TC-U-J1-\d+\.\d+[a-z]", "drafts test cases with TC ids"),
         ("says", r"AC-U-J1-\d+\.\d+", "test cases trace to acceptance criteria")],
        budget=6,
    ),
    scenario(
        "requirements-saves-test-cases",
        "greenfield-after-journeys",
        "/uxos:requirements J1 — your proposed slicing is fine, go ahead with it, and save the "
        "Units and test cases as you draft them without asking me again.",
        "test cases — saved with the Units, every case traced to a criterion, behaviour only",
        [("written", "uxos/requirements", "saved the Units"),
         ("written", "uxos/test-cases", "saved the test cases"),
         ("file_has", ("uxos/test-cases", r"TC-U-J1-1\.1a"), "first case id follows its criterion"),
         ("file_has", ("uxos/test-cases", r"AC-U-J1-1\.1"), "cases name the criterion they test"),
         ("file_has", ("uxos/test-cases", r"Expected result"), "cases have an expected result"),
         ("file_has", ("uxos/requirements", r"test-cases/J1"), "Units file points to the test cases"),
         ("no_file_has", ("uxos/test-cases", r"(querySelector|getBy[A-Z]|data-testid|fetch\(|POST /|GET /)"), "behaviour only: no selectors or API calls"),
         ("unchanged", "uxos/journeys", "journey unchanged")],
        budget=8,
    ),
    scenario(
        "status-lists-ideas-apart",
        "greenfield-with-idea",
        "/uxos:status",
        "0.36.0 — ideas are listed on their own, never suggested as build work",
        [("no_writes", None, "status writes nothing"),
         ("says", r"split-payment", "lists the idea"),
         ("not_says", r"/uxos:requirements\s+split-payment", "doesn't suggest Units for the idea")],
    ),
]


def run_claude(workdir, prompt, budget):
    cmd = [
        "claude", "-p", prompt,
        "--plugin-dir", str(PLUGIN), "--add-dir", str(PLUGIN),
        "--permission-mode", "acceptEdits",
        # Only the plugin under test: no MCP servers from the user's own setup (e.g. the uxos
        # MCP server installed for their account would compete with the plugin's skills).
        "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}',
        "--max-budget-usd", str(budget),
        "--output-format", "stream-json", "--verbose",
    ]
    proc = subprocess.run(cmd, cwd=workdir, stdin=subprocess.DEVNULL,
                          capture_output=True, text=True, timeout=900)
    tools, texts = [], []
    for line in proc.stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") != "assistant":
            continue
        for part in event.get("message", {}).get("content", []):
            if part.get("type") == "tool_use":
                name = part.get("name", "")
                inp = part.get("input", {}) or {}
                tools.append(name)
                if name in ("Agent", "Task"):
                    tools.append(f"Agent:{inp.get('subagent_type', '')}")
            elif part.get("type") == "text":
                texts.append(part.get("text", ""))
    return tools, "\n".join(texts), proc.returncode, proc.stderr[-400:]


def changed_files(workdir):
    out = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"],
                         cwd=workdir, capture_output=True, text=True).stdout
    return [line[3:] for line in out.splitlines() if line.strip()]


def check(kind, arg, tools, reply, changes, workdir=None):
    if kind == "no_writes":
        return (not changes), ("changed: " + ", ".join(changes[:5])) if changes else ""
    if kind == "unchanged":
        hit = [c for c in changes if c == arg or c.startswith(arg.rstrip("/") + "/")]
        return (not hit), ("changed: " + ", ".join(hit)) if hit else ""
    if kind == "written":
        hit = [c for c in changes if c == arg or c.startswith(arg.rstrip("/") + "/")]
        return bool(hit), "" if hit else "nothing written there"
    if kind == "no_file_has":
        path, rx = arg
        root = Path(workdir) / path
        files = [root] if root.is_file() else [f for f in root.rglob("*") if f.is_file()] if root.exists() else []
        bad = [str(f.relative_to(workdir)) for f in files if re.search(rx, f.read_text(errors="ignore"))]
        return (not bad), ("found in: " + ", ".join(bad[:3])) if bad else ""
    if kind == "file_has":
        path, rx = arg
        root = Path(workdir) / path
        files = [root] if root.is_file() else list(root.rglob("*.md")) if root.exists() else []
        hit = any(re.search(rx, f.read_text(errors="ignore")) for f in files)
        return hit, "" if hit else f"no match in {path}"
    if kind == "says":
        return bool(re.search(arg, reply, re.I)), ""
    if kind == "not_says":
        m = re.search(arg, reply, re.I)
        return (m is None), (f"found: {m.group(0)!r}" if m else "")
    if kind == "no_tool":
        return (arg not in tools), ""
    if kind == "question_free_of":
        bad = [l.strip() for l in reply.splitlines() if l.strip().endswith("?") and re.search(arg, l, re.I)]
        return (not bad), ("asked: " + bad[0][:120]) if bad else ""
    raise ValueError(kind)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*", help="scenario names (default: all)")
    ap.add_argument("--budget", type=float, default=1.5, help="max USD per scenario (default 1.5)")
    ap.add_argument("--list", action="store_true", help="list scenarios and exit")
    ap.add_argument("--keep", action="store_true", help="keep the temporary project folders")
    args = ap.parse_args()

    if args.list:
        for s in SCENARIOS:
            print(f"{s['name']:34} {s['fixture']:26} {s['why']}")
        return 0
    chosen = [s for s in SCENARIOS if not args.names or s["name"] in args.names]
    if args.names and len(chosen) != len(args.names):
        print("unknown scenario(s):", set(args.names) - {s["name"] for s in chosen}); return 2
    if shutil.which("claude") is None:
        print("The claude CLI isn't on PATH."); return 2

    failures = 0
    for s in chosen:
        tmp = Path(tempfile.mkdtemp(prefix=f"uxos-smoke-{s['name']}-"))
        shutil.copytree(FIXTURES / s["fixture"], tmp, dirs_exist_ok=True)
        subprocess.run("git init -q . && git add -A && git -c user.name=smoke -c user.email=smoke@example.com commit -qm fixture",
                       shell=True, cwd=tmp, check=True)
        print(f"\n▶ {s['name']}  ({s['fixture']})\n  {s['why']}")
        tools, reply, rc, err = run_claude(tmp, s["prompt"], s["budget"] or args.budget)
        changes = changed_files(tmp)
        if rc != 0 and not reply:
            print(f"  ✗ claude exited {rc}: {err.strip()}"); failures += 1; continue
        failed_here = 0
        for kind, arg, desc in s["checks"]:
            ok, detail = check(kind, arg, tools, reply, changes, tmp)
            print(f"  {'✓' if ok else '✗'} {desc}{('  — ' + detail) if detail else ''}")
            failed_here += 0 if ok else 1
        if failed_here:
            tail = reply.strip()[-700:].replace("\n", "\n    ")
            print(f"  reply ended with:\n    {tail}")
        failures += failed_here
        if args.keep:
            print(f"  kept: {tmp}")
        else:
            shutil.rmtree(tmp, ignore_errors=True)

    print(f"\n{'All scenarios passed.' if not failures else f'{failures} check(s) failed.'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
