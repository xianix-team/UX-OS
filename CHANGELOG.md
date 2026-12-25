# Changelog

All notable changes to UX Designer OS. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/) — the version is the `version` in
`plugin/.claude-plugin/plugin.json`. Pre-1.0: minor versions add capabilities, patch
versions fix them.

## [Unreleased]

## [0.39.0] — 2026-12-25

### Added
- **Test cases in the dev handoff.** `/uxos:requirements` now writes
  `uxos/test-cases/<journey>.md` with the Units: one or more behaviour test cases for every
  acceptance criterion, each with preconditions, user steps, made-up test data, the expected
  result and the business rules it checks. Ids trace to the criterion (`TC-U-J1-2.1a` tests
  `AC-U-J1-2.1`). Units and test cases are shown as one draft and saved on one yes. A unit
  is `not-ready` while any criterion has no test case or a case has `needs decision` in it.
  `code-sync` marks a case covered when a test names its id. Journeys with Units from before
  this release are offered a re-run that adds the test cases and keeps the unit ids.

## [0.38.0] — 2026-12-15

### Added
- **`/uxos:feedback`: triage user feedback against the model.** Takes a batch in any format
  (reviews, support tickets, survey or NPS comments), removes personal data, splits it into
  single points (`FB-<n>`), and checks each against the blueprint, journeys, problems,
  to-be-solved, ideas, business rules and earlier feedback. Each point gets a verdict with
  the reason: new feature, improvement, already known, already exists, bug, against a
  decision, not for us, unclear. The user approves or changes them; approved items are
  queued (problems register, to-be-solved candidates, a bugs list) and never started.
  `uxos/feedback/register.md` keeps every point across batches. Starts from the command,
  from plain words ("here's some user feedback"), or when `/uxos:import` meets a feedback
  file. New evidence label `User-reported` and driver `user-feedback`; `code-sync` marks
  feedback done when its item is built. Spec in `docs/specs/feedback.md`.
- **Heuristic checkpoints in the UX Matrix.** Under each of Nielsen's 10 heuristics, the
  matrix now checks the 22 questions from the Nielsen Norman Group Heuristic Evaluation
  Workbook (`templates/heuristics.md`, ids like `HEU-3.4`, in our own words, credited). Each
  checkpoint gets pass / issue / n/a / not evaluable on every reachable phase, never "pass"
  for something not seen, then "anything else under this heuristic?" catches the rest
  (tagged `HEU-<n>`). The matrix has a coverage table and an appendix of non-passing
  checkpoints. Findings and problems are typed by checkpoint; the same checkpoint failing in
  three or more places is offered as one cluster; `ux-critic` checks the tag fits. Older
  matrices offer a re-check when updated. `check.sh` checks checkpoint ids. Spec in
  `docs/specs/heuristic-checkpoints.md`.

## [0.37.0] — 2026-12-01

### Added
- **Auto mode for ideas.** After the read-back, `/uxos:idea` asks: step by step
  (recommended) or auto. Auto runs every step of the normal flow, takes uxos's own
  recommendation at each check, and ends with the mockups and a decision list of every
  choice and guess. Change a choice and that step and the ones after it are redone.
  Blueprint and to-be-solved entries are held until a yes at the end; auto-made files are
  `status: draft`, `decided_by: claude`; going ahead reviews each one the normal way first.
  Auto stops to ask if the idea contradicts approved work, another idea pulls the opposite
  way, or a component can't be drawn from the design system. Spec in
  `docs/specs/idea-auto-mode.md`.

## [0.36.1] — 2026-11-30

### Added
- **Ideas start without the command.** Floating an idea in plain words ("what if…", "I have
  an idea", "just a thought") starts the idea flow. And when a request would change
  something already approved (a journey, screen spec, to-be-solved item or blueprint node),
  uxos asks once, before drafting: "Change it now, or try it as an idea first?" It doesn't
  ask for drafts, new work, or fixes, and never twice for the same change. In the method,
  the hook, the `idea` procedure, and the four procedures that change approved work.
- Smoke tests `idea-from-plain-words` and `change-approved-offers-idea`.

## [0.36.0] — 2026-11-26

### Added
- **`/uxos:idea` — rough ideas, as far as mockups, without becoming the product.** From
  customer feedback: first thoughts were being saved into the model and treated as decided.
  An idea now runs through the normal procedures in full (feature mapping or a to-be-solved
  row, blueprint, journeys, screen specs, mockups), with no light path. Its own files live in
  `uxos/rough-ideas/<name>/`, and what it adds to the blueprint or to-be-solved is flagged
  `idea: <name>`, keeping the old text so a discard can restore it. Edge cases, Units and
  the dev handoff wait. After seeing the mockups, the user goes ahead (the skipped steps
  run, files move into the model, flags come off), parks it, or discards it, each on a yes.
  Mockups for an idea never touch the design system, `patterns.md`, or the product's code.
  Every procedure that treats the model as real ignores ideas: Units, code-sync,
  promote-to-code, requirements-gap, competitor rows, change impact counts, G2.
  `/uxos:status` lists ideas on their own, flags ones idle for 60 days, and flags
  overlapping ideas (never blocks them). New template `idea.md`; spec in
  `docs/specs/idea.md`.

### Changed
- **The claude.ai skill is frozen at 0.35.0** and no longer generated from `method/`: its
  instructions were written for Claude Code (files, slash commands, hooks), so parts don't
  work in claude.ai, and there's no known user. `skill/` stays as a labelled snapshot; the
  plugin and the MCP server are the maintained ways to use uxos. `build.sh` and `check.sh`
  cover `plugin/` only.
- README: "Three ways to use uxos" with each one's status; the quick start explains the MCP
  server; `/uxos:crazy8` added to the plugin README.
- **Smoke tests:** `tests/smoke.py` runs the key commands headless against made-up projects in
  `tests/fixtures/` (empty, greenfield at three stages, a brownfield improve project) and
  checks behaviours that broke this month — nothing saved without a yes, the greenfield order,
  no guessing from the project name, no extractor on greenfield, no layout questions. Run by
  hand before each release.
- `check.sh` catches unquoted frontmatter values containing `: `, which the MCP server's
  YAML parser rejects (the skill would be skipped).
- CI runs the MCP server's tests on every pull request, not only at release; `npm pkg fix`
  applied to `mcp/package.json` (the `bin` path) to clear npm's publish warning.

## [0.35.0] — 2026-11-17

Fixes from a full audit of the method, commands, templates, and docs.

### Fixed
- **`/uxos:blueprint` on greenfield** ran the product extractor in create mode; it now builds
  from the approved to-be-solved list, and shows the tree before saving.
- **Competitor analysis timing** still followed the old greenfield order (offered before the
  to-be-solved list); it's now offered after to-be-solved and before the feature map.
- **`design_master`** was set to Claude Design for every new product, even when the designer
  chose Figma or prompts. It's now set only when Claude Design is in `design_tools`, and the
  promote and mirror suggestions apply only then.
- **The research helper and your browser.** `context-extractor` runs as a helper and can't
  ask, so the browser is settled in the main conversation first and passed in its task; it
  never uses Claude in Chrome unless the task says the designer agreed.
- **Units come after screen specs** in the solve loop (they're built from them), and are
  refreshed when the design is built.
- **Status means something.** `status` is now `draft` → `approved` (set when the designer says
  yes to saving) → `stale` (set by `next-steps` when something upstream changes later).
  "Confirmed" journeys now mean `status: approved`.
- `matrix`, `journeys`, and `edge-cases` show their draft and save only on a yes, in the
  command itself.

### Changed
- SCHEMA: added `design-prompt`; design direction covers revamp; removed the `decision` and
  `work-package` artifacts nothing produces (and `feeds: work-packages/` from to-be-solved).
- Product context, user groups, persona, and open-questions templates are named by path in
  their procedures.
- The method's intake asks the user's role, as `/uxos:init` does.

## [0.34.8] — 2026-11-17

### Fixed
- **Research no longer takes over your browser.** In a session without background web tools,
  domain research fell back to driving the designer's own Chrome (Claude in Chrome) without
  asking — their logged-in profile, in the browser they were using. Now research uses
  background web search and fetch; if those are missing, the isolated built-in browser pane;
  the designer's Chrome only after they say yes; otherwise it stops and says what's missing.
  `browser-preflight` prefers the built-in pane over Chrome for live pages too, and asks before
  using Chrome every session. In `analyse-domain`, `competitor-analysis`, `browser-preflight`,
  and the method.

## [0.34.7] — 2026-11-14

### Changed
- **Detail flows down the chain, not around it (greenfield).** 0.34.6 had journey design and
  screen specs re-read `domain.md` and offer "Proposed" extras from it. That went around the
  chain (domain → user groups → personas → to-be-solved → feature map → journeys → screen
  specs) and around the to-be-solved scope gate. Reverted: journeys and screen specs build on
  what's upstream, as before, and the Domain grounding table and Proposed extras are gone. The
  real loss was earlier, so the fix is there: on greenfield, `capture-users` writes each
  persona pain point, goal, and need as the concrete situation the domain study found, cited,
  and `problem-validation` carries those specifics into the to-be-solved items. If a screen
  needs something that isn't upstream, it's raised as a gap in the to-be-solved list.
  Brownfield is unchanged.

## [0.34.6] — 2026-11-14

From a greenfield incident report: the prototype came out generic because concrete domain
research never reached the screens, and the domain study itself drifted into a product
teardown and was barely reviewed.

### Fixed
- **Screens use the domain research.** Journey design and screen specs re-read `domain.md`
  and ground each step and screen in its real mechanics — how information reaches users, their
  terms, their limits — cited `[from domain.md §n]`. Screen specs gain a **Domain grounding**
  table per screen. Grounded ideas beyond the brief are offered as **Proposed — … [from …]**.
  `problem-validation` keeps the mechanics in to-be-solved items instead of flattening them
  into themes. A method rule separates *invented* detail (still forbidden) from *grounded*
  detail (expected).
- **The domain study is reviewed properly.** `analyse-domain` walks the designer through it
  section by section — researched vs inferred, "anything wrong or missing?", "what do you
  know that I haven't found?" — before saving, and records `reviewed` in the frontmatter.
- **The domain study stays domain-general.** Specific products are listed by name and left
  for `/uxos:competitors`; their features, partners, and figures don't go in `domain.md`.

### Added
- `/uxos:init` asks "Have you sketched or mocked up this idea already — even roughly, or with
  AI?", and design direction's mood board asks about the designer's own mockups by name.

## [0.34.5] — 2026-11-14

### Fixed
- **Claude Design wasn't found in some sessions.** `claude-design-library` and design-handoff's
  Claude Design path looked only for the Artifact tool's `quickstart` action, and stopped when
  a session offered Claude Design another way. They now try each route in turn — `quickstart`,
  an Artifact `scope: types` listing, an artifacts connector's type tools — and only stop if
  none exists, offering code first (then `/design-sync`), Figma, or later. `DesignSync` is
  never used to build a design; it only serves the designer's own `/design-sync`.

### Changed
- **Standalone Claude Design closes by December 14, 2026** (Claude Design now lives in Claude).
  uxos creates design systems and canvases as artifacts in Claude, and if a call is refused
  because a project has closed or moved, it passes on the server's message and stops. Noted in
  the method, `claude-design-library`, `design-mirror`, and the quick start.

## [0.34.4] — 2026-11-14

### Fixed
- **Layout choices are shown, not asked.** Screen specs asked questions like "should the
  summary open as a bottom sheet or a full screen?" before anything was drawn — a product
  owner can't answer that, and a designer only partly. Screen specs now ask only what a
  screen holds and does; without an artboard, Composition stays `to be decided at design`
  with the choices listed under a new **Open layout questions** table. The design step
  settles them by looking — alternatives on the Claude Design canvas, or grey-box sketches
  before a code screen is built — and to decide one earlier, uxos draws the options side by
  side. A method rule says so.

### Added
- `/uxos:init` asks **"What's your role on this project?"** (designer, product owner, founder,
  developer, other) and records `user_role`, so every step pitches its questions to who's
  answering; `design-direction` starts from it.

## [0.34.3] — 2026-11-14

### Fixed
- **Greenfield order.** After the to-be-solved list, uxos suggested setting the design
  direction — choosing the look and feel before anything was worked out about what the
  product does. The order is now: to-be-solved → competitor analysis (optional) → feature
  map → journeys → screen specs → **design direction** → patterns → design system → design.
  `next-steps` suggests `/uxos:blueprint` after to-be-solved and never design direction before
  key journeys have screen specs; `/uxos:design-direction` says so if run early. Style tiles
  now use a real screen from the screen specs, and greenfield `pattern-study` takes its
  organisms and templates from them instead of a guessed starter set. Quick start and README
  follow the same order.

## [0.34.2] — 2026-11-14

### Fixed
- **Helpers never write the model.** In one run, research was handed to a background fork
  told to write `uxos/domain.md` itself — which would save it without the designer seeing
  it, and the fork went on to unrelated work. Now only the main conversation writes under
  `uxos/`: a subagent, fork, or the `context-extractor` agent researches and reports back,
  and the main conversation drafts, shows, and saves on approval. Handed-off tasks say "don't
  write any files" and carry only that task. In the method, `analyse-domain`, `/uxos:init`,
  and the uxos hook.

## [0.34.1] — 2026-11-14

### Fixed
- **`/uxos:init` no longer guesses the product from its name.** With no documents and no
  industry knowledge, it could research a domain and draft users from the project name
  alone. Intake now asks "Tell me about the idea, in your own words" — what it is, who it's
  for, what problem it solves — asks for whatever's missing, says back what it understood
  (including the industry), and confirms before anything else. If the idea can't be
  described yet, it stops rather than guessing. `analyse-domain` confirms the domain from
  that description before researching, and `capture-users` draws on it; neither uses the
  project name. A new honesty rule says so.
- **Nothing is saved without approval.** `/uxos:init` wrote its files first and reviewed
  them afterwards, and `/uxos:patterns` didn't review at all. Now every new or changed file
  under `uxos/` is shown as a draft and saved only on an explicit yes — answering the next
  question doesn't count. `init` goes one file at a time, starting with `product-context.md`;
  `problems` and `to-be-solved` show the finished file before saving. Drafts keep what the
  designer said apart from what uxos inferred (`Inferred —`). The rule is in the method and
  reminded on every prompt by the uxos hook.

## [0.34.0] — 2026-11-14

From this release the Claude Code plugin and the npm MCP package
(`@99x-ai-dlc/uxos-skills-mcp`) share **one version** and are released together from one
`vX.Y.Z` tag. The number jumps from 0.32.1 because the npm package had already been published
as 0.33.0 and 0.33.1, both containing plugin 0.32.1.

### Added
- **`/uxos:crazy8 <journey> <screen>`** — Crazy 8s for a screen that isn't working. A brief
  from the model ends in a "How might we…?"; then, chosen each time, a **workshop** (people
  sketch, uxos reads their photos into cards and groups duplicates, offering its own ideas
  only afterwards) or **AI** (eight screens, each varying a different dimension: layout,
  interaction, priority, disclosure, entry point, metaphor, density, one rule broken on
  purpose). All directions are grey-box wireframes on one page. The designer picks one or
  combines parts; nothing is written to the screen spec, journey, design system, or code
  until the choice is confirmed, and new components still join the system only through
  `design-handoff`.
- `check.sh` fails if the plugin and the npm package versions differ.

### Changed
- **`/uxos:init` needs nothing after it.** Type it and press enter; it asks one question at
  a time, in plain language, with options to click where Claude Code supports it: the
  project name, then "a new product starting from scratch, or one that already exists?"
  (greenfield and brownfield are never asked by name), where people use it, what you can
  share, and so on. The model folder defaults to `./uxos` without asking, and it recaps
  the answers before reading anything. A name or link typed after the command still works.

## [0.32.1] — 2026-11-11

### Fixed
- `next-steps` pointed to `/uxos:respond`, which doesn't exist; it now suggests
  `/uxos:feature-mapping` or `/uxos:journey-design`. `/uxos:design-direction` named a
  `/uxos:capture-users` command that doesn't exist.
- The claude.ai Skill described itself as brownfield-only.

### Added
- `scripts/check.sh` and a GitHub Actions check on every pull request: generated files match
  `method/`, manifests parse, every skill and command has its frontmatter, referenced
  templates and `/uxos:` commands exist, the version has a changelog entry, scripts parse.
- Versions are tagged and published as GitHub releases from this one on.

### Changed
- `docs/architecture/` is labelled as the original design notes from before uxos was built.

## [0.32.0] — 2026-11-10

Design direction for people who aren't designers, and for revamps.

### Added
- `design-direction` asks **who is answering** — a designer, someone else, or a workshop.
  Anyone who isn't a designer gets plain-language mode: questions about their product and
  customers instead of design terms, choices made by looking, and technical details derived
  from the personas with a reason they can follow.
- **Style tiles** — the same real piece of the product drawn in 2–3 directions, in
  `uxos/design-direction/style-tiles.html`, every value a CSS custom property.
- **Mood board** — share screenshots or links of what you have in mind; uxos reads each,
  asks what you like about it, extracts the visual qualities with their source, and asks
  about conflicts. References are inspiration: a brand's logo, artwork, or exact palette is
  never copied.
- Every decision records who made it (`client`, `designer`, `derived`), with
  `needs_designer_review` when no designer was involved, and an **In plain words** summary
  to share after a workshop.

### Changed
- `design-direction` now also runs on a brownfield **revamp**, starting from keep / change /
  drop on the as-is design; `pattern-study` then re-runs with §6 following the direction,
  each item marked `kept`, `changed`, or `new`. Improve and add-feature are unchanged.

## [0.31.0] — 2026-11-10

### Added
- **`/uxos:validate`** — optional user validation before design. Plan mode breaks the
  to-be-solved items, and optionally the personas, into bets, ranks them by risk, records what
  would prove each wrong, and writes a screener by user group (never persona traits) and an
  interview guide per group that asks about context before pain, every question tied to a bet.
  Findings mode codes the designer's session notes, rules on each bet with counts and quotes,
  and proposes updates: personas (confirm, revise, split, merge, missing segment), then
  to-be-solved, with refuted items going back to the scope gate.
- Evidence tags `[interviewed, <date>, n=<N>]` and `[surveyed, <date>, n=<N>]`; a Validation
  section in the persona and to-be-solved templates.
- An honesty rule: never simulate users.

## [0.30.0] — 2026-11-06

Makes the Units the one thing developers receive. Clients liked them as a dev handoff, and said
the `handoff/` folder made little sense to developers. It was never written for them.

### Added
- Units files open with a **Start here** block: the journey, build order, what's ready and
  blocked, how to run the prototype, and where the design system lives.
- Unit **Build notes** gain Build from, Left to wire, and Accepted differences from the design.
  `design-handoff` updates them, with the designer's OK, when a prototype is built or changed.
- `next-steps` suggests refreshing Units when the design record has moved on or Start here is
  missing, and says to give developers `uxos/requirements/`.

### Changed
- **`uxos/handoff/` is now `uxos/design-records/`**, and the `handoff` template is `design-record`.
  Existing projects keep working: uxos treats the old folder as the new one and offers once to
  rename it, never without a yes. Declining sets `design_records_path` in `product-context.md`.
- In Units files, Sources moved from the top to the end.

## [0.29.0] — 2026-11-06

Closes the gap between "did I build it?" and "does it work?", found by the designer spotting
defects on the page that every check had passed.

### Added
- **Perceivability check** in the `code-build-contract` audit, on the rendered screen in every
  theme: 3:1 for boundaries needed to operate something; a designer-set **region boundary
  minimum** for cards, frames, bands, and panels. Measured against the real parent; prefer a
  different fill over a heavier edge. A finding blocks like any other audit finding.
- `design-parity` **second baseline:** under `design_master: code`, a rewrite is also compared
  with the previous code, and claims dropped along the way go to the designer. This part still
  runs when the artboard is unreachable.
- `loop-preflight` — checks the designer is looking at the current build: server process, page
  freshness, same origin. The state switcher now shows a build stamp, because the agent can't
  see the designer's tab.
- `design-handoff` Path D: an annotation convention, so frames and labels can't be mistaken for
  design. Annotation stays out of Composition blocks.
- Templates: region boundary minimum in `design-direction`; perceivability and dropped-claims
  tables in `handoff`.

### Changed
- Docs: replaced examples drawn from a real project with a made-up one.

## [0.28.0] — 2026-11-02

Stops code drifting from approved designs. A faithful build used to get every element
right and the arrangement wrong, because nothing in the model said *where* things go.

### Added
- **Composition block** in screen specs — shell (content column, gutter, what sticks),
  sections in order with anchor ids and arrangement, element kinds that carry meaning,
  verbatim text. Extracted from the artboard where one exists, decided with the designer
  where not; `to be decided at design` is allowed, a guess is not. Claude Design handoffs
  write it back from the confirmed artboard.
- `design-parity` — compares a built screen with its artboard in four mechanical
  dimensions (inventory, geometry, semantics, content), shell first and across every
  artboard of the journey; classifies each difference (translation error, rule-driven,
  capability, taste) and records the table in the handoff. Taste deviations never ship
  unasked.
- `artboard-preflight` — confirms the artboard is reachable and renderable before a code
  build or parity check; otherwise stops, or continues labelled *built without seeing the
  design*.
- `code-build-contract`: rule 9 (a note about what a design shows is a citation, read in
  the same pass) and a **deviation budget** (inventory, arrangement, element kind:
  zero tolerance; quoted text: verbatim; geometry: one spacing step).
- Handoff template: **Design parity** section.
- Open-source project files: `LICENSE` (MIT), `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`,
  this changelog, and GitHub issue and pull-request templates.

### Changed
- `design-handoff` code path builds the shared shell first and confirms it with measured
  numbers, then builds each screen from its Composition block and runs `design-parity`;
  "ran it and looked at it" no longer counts.
- `promote-to-code` and `design-mirror` (push verify, as a spot check) use `design-parity`.
- `docs/` organised into `guides/`, `architecture/` (with `images/`), and `background/`.

## [0.27.0] — 2026-10-29

### Added
- **Claude Design + functional code prototype, one design master.** `design_master`
  (`claude-design` | `code`) in `product-context.md` decides which side is the design
  system's source of truth.
- `/uxos:promote` — greenfield switch from Claude Design to code once canvases are
  approved: library + prototype built from the Claude Design System, visual parity check,
  then Claude Design mirrors the code.
- `/uxos:mirror` — push (designer runs `/design-sync`, uxos verifies) and pull-back
  (canvas, comment, or system changes routed through impact / code-library /
  design-handoff so they land in code first).
- The code handoff is now a **functional prototype**: routes, fixtures shaped by units'
  Data tables, business rules enforced from one `BR` constants file, a prototype-only
  state switcher, `data-unit` / `data-ac` markers.
- `/uxos:init` asks which design tools the project uses (recommends Claude Design + code).

### Changed
- `code-build-contract`: every component's atomic level must be visible (level folders on
  greenfield, `@level` tags on brownfield); new audit checks for unknown level and
  prototype-only tooling leaking into the product.
- `claude-design-library` mirrors from code when code is master; builds in Claude Design
  only before code exists.

## [0.26.0] — 2026-10-29

### Added
- `/uxos:competitors` — optional competitor analysis mapped onto the model: direct,
  indirect, substitute, and analogous competitors; coverage against the blueprint → table
  stakes, differentiators, whitespace; live, read-only journey walk-throughs; review themes
  counted from reviews actually read; `CMP-<n>` implications. Suggested by next-steps,
  never required. Competitor parity is supporting evidence, never a driver.

## [0.25.0] — 2026-10-29

### Added
- `/uxos:impact` — before a design change lands: is it a token, how many places use it,
  change it here or everywhere. Traces uses across patterns, code, Figma, and Claude
  Design; flags look-alikes; contrast, state, and built-unit re-test checks. Read-only
  until an option is named.

## [0.24.0] — 2026-10-26

### Added
- Claude Design as a design-handoff target: `/uxos:claude-design-library` and one canvas
  per journey with artboards per screen and state.

## [0.23.2] — 2026-10-23

### Added
- `business-rules.md` — one register of product rules (`BR-<n>`), cited by journeys and
  units, kept current by code sync.

## [0.22.0] — 2026-10-23

### Added
- Late repo onboarding: `/uxos:sync <repo>` on a model with no baseline enriches the
  existing documents from the code instead of regenerating them.

## [0.21.2] — 2026-10-23

### Added
- `/uxos:sync` and a prompt hook that checks for new commits — the model follows what
  developers build (built / changed / partial / new / removed), applied only on
  confirmation.

## [0.20.0] — 2026-10-22

### Changed
- `/uxos:requirements` writes development **Units** (Who / Why / What / How +
  Given-When-Then acceptance criteria) — the single handoff to engineering, QA, and
  AI-DLC agents.

## [0.19.1] — 2026-10-21

### Changed
- The skill-first rule covers all project work; the hook gives the `METHOD.md` path.

## [0.19.0] — 2026-10-21

### Added
- Skill-first rule: project work is routed through uxos procedures before general
  knowledge.

## [0.18.0] — 2026-10-14

### Added
- Code path: `code-build-contract`, `/uxos:code-library`, and a per-screen audit.

## [0.17.1] — 2026-10-12

### Fixed
- Browser preflight loads deferred browser tools before deciding none exist.
- `/uxos:init` always asks about code repo access.

## [0.17.0] — 2026-10-06

### Added
- `/uxos:import` — adopt existing documents instead of recreating them.

## [0.16.0] — 2026-10-06

### Added
- Browser preflight; atomic design order for patterns and the Figma library.

## [0.15.0] — 2026-10-01

### Added
- Greenfield support in the same tool.

## Before 0.15.0 — 2026-09-10 to 2026-09-30

### Added
- Part A: persistent project model, brownfield analysis, multi-platform support (0.2.0).
- `method/` as the single source, building `plugin/` and `skill/`.
- `/uxos:feature-mapping`, `/uxos:journey-design`, `/uxos:blueprint` update mode,
  `/uxos:design` (Figma, design prompt, code), `/uxos:figma-library`.
- Git-URL repo extraction; business rules and journeys from code.
- `/uxos:edge-cases`, `/uxos:requirements`, `/uxos:screen-spec`.
- `docs/quick-start.md`.

[Unreleased]: https://github.com/xianix-team/UX-OS/compare/v0.39.0...HEAD
[0.39.0]: https://github.com/xianix-team/UX-OS/releases/tag/v0.39.0
[0.38.0]: https://github.com/xianix-team/UX-OS/releases/tag/v0.38.0
[0.37.0]: https://github.com/xianix-team/UX-OS/releases/tag/v0.37.0
[0.36.1]: https://github.com/xianix-team/UX-OS/releases/tag/v0.36.1
[0.36.0]: https://github.com/xianix-team/UX-OS/releases/tag/v0.36.0
[0.35.0]: https://github.com/xianix-team/UX-OS/releases/tag/v0.35.0
[0.34.8]: https://github.com/xianix-team/UX-OS/releases/tag/v0.34.8
[0.34.7]: https://github.com/xianix-team/UX-OS/releases/tag/v0.34.7
[0.34.6]: https://github.com/xianix-team/UX-OS/releases/tag/v0.34.6
[0.34.5]: https://github.com/xianix-team/UX-OS/releases/tag/v0.34.5
[0.34.4]: https://github.com/xianix-team/UX-OS/releases/tag/v0.34.4
[0.34.3]: https://github.com/xianix-team/UX-OS/releases/tag/v0.34.3
[0.34.2]: https://github.com/xianix-team/UX-OS/releases/tag/v0.34.2
[0.34.1]: https://github.com/xianix-team/UX-OS/releases/tag/v0.34.1
[0.34.0]: https://github.com/xianix-team/UX-OS/releases/tag/v0.34.0
[0.32.1]: https://github.com/xianix-team/UX-OS/releases/tag/v0.32.1
