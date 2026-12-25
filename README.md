# UX Designer OS (uxos)

**A co-pilot for professional UX and product designers, inside Claude Code.** uxos builds a
persistent model of the product you're designing — domain, users, journeys, problems,
patterns, business rules — and carries you from understanding the product to a functional
prototype and a development handoff, without rebuilding context every session.

It works for **brownfield** (an existing product: web, iOS, Android, desktop) and
**greenfield** (starting from scratch).

> Co-pilot, not autopilot: every step ends at a review gate, nothing is written to the
> model without you seeing it, every claim carries its evidence, and uxos suggests next
> steps but never forces a sequence.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## What it does

- **Understands the product** — crawls a live URL, a repo, a running app, screenshots, or
  your existing documents (`/uxos:import`), and drafts the domain, user groups, personas,
  feature map, and journeys for you to confirm.
- **Finds and scopes problems** — UX matrices per journey, a problems register challenged by
  a critic agent, and a scope gate deciding what's worth solving. Optional competitor
  analysis mapped onto your own feature map, and optional user validation: interview guides
  to check the needs and personas with real users, and your notes turned into evidence.
- **Designs the solution** — journeys with How / Why / Technical delight per step, edge
  cases, screen specs, business rules in one register.
- **Prototypes it** — in **Claude Design** canvases and as a **functional prototype in your
  codebase** (real routes, mock data, enforced business rules, every state reachable),
  built from one atomic design system with no inline styling. Figma and design prompts for
  Stitch are supported too.
- **Hands off to development** — **Units**: Who / Why / What / How with Given-When-Then
  acceptance criteria, the single input for engineering, QA, and AI-DLC agents.
- **Stays current** — syncs with what developers actually build, checks the impact of a
  design change before it lands, and keeps Claude Design and code in step.

## Quick start

Requires [Claude Code](https://claude.com/claude-code).

```
/plugin marketplace add xianix-team/ux-os
/plugin install uxos@uxos-marketplace
```

Then, in your workspace or product repo:

```
/uxos:init
```

The first question is **brownfield or greenfield**. Already have personas, a feature map,
journeys, or an audit? Run `/uxos:import <file or folder>` first — uxos adopts them and
generates only what's missing. Anytime: `/uxos:status` shows where the project stands and
what to do next.

Full walkthrough: [**docs/guides/quick-start.md**](docs/guides/quick-start.md).

## How it flows

```
Understand            Scope                 Solve                        Build & hand off
──────────            ─────                 ─────                        ────────────────
init / import    →    problems         →    journey-design          →    design (Claude Design /
domain, users,        (brownfield)          edge-cases                     code prototype / Figma)
feature map,          competitors           screen-spec                  promote · mirror
journeys, patterns    (optional)            business rules               requirements (Units)
                      to-be-solved (G2)                                  sync · impact
```

| Stage | Commands |
|---|---|
| Set up | `/uxos:init` · `/uxos:import` · `/uxos:status` |
| Brownfield analysis | `/uxos:journeys` · `/uxos:matrix <J>` (all 22 checkpoints of the NN/g heuristic workbook, with a coverage table) · `/uxos:patterns` · `/uxos:problems` |
| Greenfield, in order | `/uxos:to-be-solved` · `/uxos:competitors` (optional) · `/uxos:blueprint` · `/uxos:journey-design` · `/uxos:screen-spec` · `/uxos:design-direction` (also for a revamp; mood board, style tiles, works for non-designers) · `/uxos:patterns` |
| Scope | `/uxos:to-be-solved` · `/uxos:competitors` (optional) · `/uxos:validate` (optional) · `/uxos:feature-mapping <feature>` · `/uxos:blueprint` |
| Solve | `/uxos:journey-design <J>` · `/uxos:edge-cases <J>` · `/uxos:screen-spec <J>` · `/uxos:crazy8 <J> <screen>` (optional) |
| Feedback | `/uxos:feedback` — triage user feedback (reviews, tickets, survey comments) against the model: a verdict per point with the reason; what you approve is queued, never started |
| Ideas | `/uxos:idea` — take a rough idea as far as mockups through the normal steps, step by step or in auto mode, kept apart from the product until you go ahead, park, or discard it |
| Design system | `/uxos:claude-design-library` · `/uxos:code-library` · `/uxos:figma-library` |
| Design & prototype | `/uxos:design <J> [claude-design\|code\|figma\|prompt]` · `/uxos:promote` · `/uxos:mirror` |
| Dev handoff | `/uxos:requirements <J>` (Units in `uxos/requirements/`, test cases in `uxos/test-cases/`) |
| Keep current | `/uxos:sync [repo]` · `/uxos:impact "<change>"` |

The recommended design setup is **Claude Design + a functional prototype in code**: on
greenfield, design starts in Claude Design and `/uxos:promote` moves it into code once
approved; from then on code is the single master and Claude Design mirrors it (you run
`/design-sync`; `/uxos:mirror` verifies and brings canvas changes back through the right
checks). Figma paths need the Figma connector authorized in your session; the code path
needs a real local checkout of the repo.

**What to give developers:** `uxos/requirements/` and `uxos/test-cases/`. Each journey's Units
file starts with how to build and run it, and needs nothing else from the model; its test
case file has a behaviour test case for every acceptance criterion. `uxos/design-records/` is your own
working record, not a handoff.

Everything uxos produces is a git-tracked `uxos/` folder in your project. Team-wide: commit
[`docs/guides/team-settings.example.json`](docs/guides/team-settings.example.json) as
`.claude/settings.json`.

## Three ways to use uxos

| Package | For | Install | Status |
|---|---|---|---|
| **Claude Code plugin** ([`plugin/`](plugin/README.md)) | designers in a terminal, VS Code, or the Claude desktop app | the marketplace commands above | **maintained** — the full experience |
| **MCP server** ([`mcp/`](mcp/)) | other MCP clients — Claude Desktop, Cursor, and others | `npx -y @99x-ai-dlc/uxos-skills-mcp` (in Claude Code: `claude mcp add -s user uxos-skills -- npx -y @99x-ai-dlc/uxos-skills-mcp`) | **maintained** — serves the skills, templates, and method; not yet the plugin's commands or hook |
| **claude.ai Skill** ([`skill/`](skill/README.md)) | claude.ai chat | upload a zip of `skill/` in claude.ai → Settings → Capabilities → Skills | **frozen at 0.35.0, not maintained** — parts don't work in claude.ai |

The plugin and the MCP server share one version and are released together.

## Repo layout

| Path | What |
|---|---|
| [`method/`](method/README.md) | **single source of truth** — orchestration, procedures, templates |
| [`plugin/`](plugin/README.md) | Claude Code plugin, generated from `method/` (commands and hooks are hand-written) |
| [`mcp/`](mcp/) | MCP server serving the skills, templates, and method (npm: `@99x-ai-dlc/uxos-skills-mcp`) |
| [`skill/`](skill/README.md) | claude.ai Skill — frozen at 0.35.0, not maintained |
| [`scripts/build.sh`](scripts/build.sh) | regenerates `plugin/` from `method/` |
| [`scripts/check.sh`](scripts/check.sh) | repo checks, run by CI on every pull request |
| [`tests/`](tests/README.md) | smoke tests against made-up projects, run by hand before each release |
| [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) | makes this repo an installable plugin marketplace |
| [`docs/guides/`](docs/guides/) | [quick start](docs/guides/quick-start.md), [testing the plugin](docs/guides/testing-the-plugin.md), team settings |
| [`docs/architecture/`](docs/architecture/) | the original design notes, from before uxos was built: [architecture](docs/architecture/architecture.md), [Part A workflow](docs/architecture/part-a-workflow.md), process diagrams |
| [`docs/background/`](docs/background/) | the original product intent, context, users, and personas behind uxos |

## Status

- **Part A (understand and scope)** — built, brownfield and greenfield.
- **Part B (solve and build)** — journey design, edge cases, screen specs, Units,
  design systems (Claude Design, code, Figma), design handoff and functional prototypes,
  promote and mirror, code sync, change impact — built. Solution testing is not built yet.

See [CHANGELOG.md](CHANGELOG.md) for what changed in each version.

## Contributing

Contributions are welcome — bug reports, procedure improvements, docs. `method/` is the
single source; edit it, run `bash scripts/build.sh`, and test against a fixture. Read
[CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request, and follow the
[Code of Conduct](CODE_OF_CONDUCT.md).

## License

[MIT](LICENSE) © 2026 Rasika Mahindasiri
