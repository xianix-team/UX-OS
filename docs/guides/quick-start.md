# UX Designer OS — Quick Start

A copy-paste reference for new users. Everything below runs **inside a `claude` session in
a terminal or VS Code's integrated terminal** — not this desktop app's Code tab, not the VS
Code extension's chat sidebar. Full explanation of why: [`testing-the-plugin.md`](testing-the-plugin.md).

Each command ends with a ranked "Next" suggestion — you're never stuck guessing what comes
after. `/uxos:status` works anytime and tells you where a project stands.

---

## 0. One-time setup

```bash
npm install -g @anthropic-ai/claude-code
```
```bash
cd <an empty folder for this project>
claude
```
Inside the `claude` prompt:
```
/plugin marketplace add xianix-team/ux-os
/plugin install uxos@uxos-marketplace
```

### Giving it a URL? It needs a browser

A URL input only works properly if Claude can **actually browse** — not just fetch the page.
A plain fetch returns static HTML: no rendered pages, no computed styles, no screenshots, no
clicking through flows. In the Claude desktop app, the built-in browser pane does this with nothing to install.
In a terminal or VS Code, that means the **Claude in Chrome** extension. You don't have to
remember this — `/uxos:init` (and `patterns`, `matrix`, `journeys`) checks first, and if
there's no browser it stops and offers you a choice instead of failing halfway.

**uxos never takes over your own browser without asking.** Research runs in the background
(web search and fetch). For live pages it prefers the desktop app's built-in browser pane,
which is separate from yours. It uses your own Chrome only after you say yes, once per
session. If you ever see "no browser" while the extension is connected, update the plugin
(`/plugin update uxos@uxos-marketplace`) and restart the session.

`/uxos:init` will also always ask whether you have **code repo access**, even when you gave a
URL — the repo is the best structural signal for the feature map, the URL adds screens,
styles, and flow detail.

To set it up yourself:
1. Install the **Claude in Chrome** extension (v1.0.36+) from the
   [Chrome Web Store](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn)
   — Chrome, Edge, or another Chromium browser (not Safari or Firefox).
2. Start with `claude --chrome`, or run `/chrome` inside a running session.
3. Check `/chrome` shows **Status: Enabled** and **Extension: Installed**.

Needs a direct Anthropic plan (Pro, Max, Team, or Enterprise) signed in via `/login` — not an
API key, and not Bedrock/Vertex/Foundry — and doesn't work in WSL. No browser? You can still
proceed with a code repo, screenshots, or Figma instead, or accept a clearly-labelled
reduced mode.

---

### Using another tool instead of Claude Code?

uxos is also an **MCP server**, for Claude Desktop, Cursor, and other tools that support MCP.
Add it with the command `npx -y @99x-ai-dlc/uxos-skills-mcp` in that tool's MCP settings (in
Claude Code: `claude mcp add -s user uxos-skills -- npx -y @99x-ai-dlc/uxos-skills-mcp`). It
serves the same skills, templates, and method as the plugin, but not yet the plugin's slash
commands or its hook — so ask in plain words ("start a uxos project for…") and the client
fetches the right skill. The plugin is the full experience; use it where you can.

## How uxos works with you

A few rules hold in every command:

- **Nothing is saved without your yes.** Every file is shown to you first. Say yes to save
  it, or say what to change. Anything uxos worked out rather than found is marked
  `Inferred —`, so you can check it.
- **It never guesses from a name.** It asks what the product is in your words. If you can't
  say yet, it stops and waits rather than inventing it.
- **Plain words and pictures for choices about looks.** Questions about how a screen is laid
  out are shown as rough sketches side by side, or left open for the design step, never
  asked in words.
- **Suggestions, never orders.** Every command ends with a ranked "Next" list. You can always
  do something else.
- **Files have a status.** `draft` (still being worked on), `approved` (you said yes), or
  `stale` (something it was built from changed since; `/uxos:status` points these out).

## 0.5 Already have some of this? Import it first

If you already have a domain write-up, personas, a feature map, journeys, an audit, brand
guidelines, or research — **don't recreate them.** Point at them, in any format:

```
/uxos:import <file, folder, or URL>        # or paste the content
```

It reads everything (Word, PDF, spreadsheets, images, exports — whatever you have), sorts
each document into the artifact it resembles, and shows you the mapping before writing
anything. Documents that are relevant, readable, and free of secrets get **copied into
`uxos/sources/`** so every artifact traces back to its source; your originals are never
touched. Your content is kept in your own words and moved into the right template — anything
the template has no slot for goes under "Additional (imported)", and anything you *don't*
have stays empty and is listed as missing rather than invented. Then `/uxos:init` generates
only the gaps.

Two things to know: `uxos/sources/` is committed along with `uxos/`, so if the repo is
shared or public, add it to `.gitignore`; and imported material is marked
`designer-supplied` — adopted, not validated. A client requirements document isn't
converted; it's kept as the input for `/uxos:requirements-gap`. A file of user feedback
(reviews, tickets, survey comments) isn't converted either: uxos asks whether to triage it
with `/uxos:feedback` (§12) or keep it as a reference.

`/uxos:init` also asks whether you have any of this, so you can skip straight to it there.

---

## 1. Start a project

```
/uxos:init
```

Just type that and press enter. It asks what it needs **one question at a time, in plain
words** — no design jargon:

1. the project name;
2. **your role** (designer, product owner, founder, developer…), so every later step pitches
   its questions to you;
3. **is this a new product starting from scratch, or one that already exists?** Everything
   after branches on the answer (uxos calls these *greenfield* and *brownfield*; you don't
   need to);
4. **the idea, in your own words**: what it is, who it's for, what problem it solves. uxos
   says back what it understood and checks with you. The project name is only a label:
   nothing is researched or assumed from it. If you can't describe it yet, it stops and picks
   up later.

Then platform, what material you have, and which design tools you'll use. It recaps your
answers and asks before it reads or crawls anything, and shows each file before saving it.

**Brownfield** — answer the questions, or paste a block like this right after (adjust the
bracketed parts — for a multi-app/connected product, list every surface, see the note
below):

```
Project: <name>
Role: <designer / product owner / …>
Idea: <what the product does and who uses it>
Platform: web
Inputs: live URL — <paste> (or: code repo — <path or git URL>)
Domain familiarity: somewhat
Test credentials: none for now
```

> **Connected apps (e.g. a public site + an admin panel + a client portal)** are ONE
> product with multiple surfaces, not three separate projects — list all the URLs/repos in
> one `/uxos:init` and say explicitly they're connected. See [`part-a-workflow.md`](../architecture/part-a-workflow.md) for
> the fuller pattern.

It crawls/reads, drafts the model, and stops at **gate G1** — a review block. Fix what
matters, then:
```
continue
```

**Greenfield** — paste a block like this instead:
```
Project: <name>
Role: <designer / product owner / founder / …>
Idea: <what it is, who it's for, and the problem it solves>
Platform: web
Reference material: <a PRD/BRD, brand guidelines, competitor products for inspiration — any or none>
Domain familiarity: not very
```
It researches the domain (this is the primary evidence source — there's no product to
observe). **You review the domain study section by section** before it's saved: what was
researched (with sources), what was inferred, and anything you know that it didn't find.
A one-click yes on a long study would be a rubber stamp. Then it proposes user groups for
you to choose, and personas that carry the domain specifics forward. **No gate G1** — nothing was crawled to
review. Go to §2B.

---

## 2A. Brownfield — map the existing journeys, get the project ready

```
/uxos:journeys
```
Pick which journeys are **key** when asked. This writes each one's flow steps + diagram.

```
/uxos:patterns
```
Reverse-engineers the product's design patterns, organised by **atomic level, bottom-up**:
foundations (colour palette first, then typography, then spacing/radius/elevation) → atoms →
molecules → organisms → templates. Each level notes what it's composed of, and the
inconsistency register tags each problem with its level — a button styled three ways (an
atom) is the cause of the messy forms (molecules) and screens built on it.

*(Optional, before any Figma handoff later)*
```
/uxos:figma-library
```
Builds the Figma design system from the canonical patterns above, in that same order —
colour, typography, spacing/radius/elevation, then atoms, molecules, organisms, templates —
and **stops for your confirmation after each stage**, since a flaw in an atom propagates
into everything built from it. Each level uses only instances of the one below, with every
value bound to a variable. Screens (Pages) come later, from `/uxos:design`, assembled from
these.

**The project is now "ready"** — domain, product context, user groups, personas, blueprint,
key journeys, and patterns all exist. Everything below builds on this.

---

## 2B. Greenfield — from scope to screens, then the look and feel

The order matters: **what the product does comes before how it looks.** to-be-solved →
feature map → journeys → screen specs → design direction → patterns → design.

```
/uxos:to-be-solved
```
No `problems.md` exists yet, so this runs `problem-validation` internally first:
consolidates the confirmed personas' pain points/goals/needs **by theme** (not per-persona —
a cross-cutting issue like "Communication" shouldn't get duplicated across every persona it
touches), with severity, impact, and dependencies. Then the usual scope gate — `yes` / `no`
/ `defer` per theme item, with a response type.

*(optional — only if a client gave you a requirements document)*
```
/uxos:requirements-gap <path or pasted client doc>
```
Cross-checks the client's own functional + non-functional requirements against what you
just drafted, both directions, plus a fixed NFR sweep (performance, security, accessibility,
scalability, privacy, localization, reliability, data retention, maintainability — the
category clients forget most). Catches what the client's requirements missed, and what you
have that they didn't ask for.

*(optional)* `/uxos:competitors` — see what people already use before you solve anything
(§7).

```
/uxos:blueprint
```
Solves the approved to-be-solved items into a high-level feature map. It grows as
journeys and screen specs get designed — that's expected, not a gap.

```
/uxos:journey-design "<journey>"
/uxos:screen-spec "<journey>"
```
Detail each key journey — every step with How, Why and Technical delight — then spec the
screens it touches: entry points, actions, controls, states, and how each is arranged. Same
commands as adding a feature; see §3 for what each one does. Layout choices you can't judge
without seeing them (one column or two, a sheet or a full screen) are listed as **Open
layout questions** and settled at the design step, on the canvas.

```
/uxos:design-direction
```
Once the key screens are specified, before any of them is designed. Stage-gated — one decision at a time, confirmed before the
next: already-fixed brand constraints, design philosophy, colour, typography, spacing/
density, accessibility baseline, iconography, platform convention stance. There's no
existing product to extract patterns from, so this *is* the source of truth for visual
direction — and because the screens are known by now, the style tiles show one of them.

**Not a designer, or running it with a client?** It asks who is answering first. Anyone who
isn't a designer is asked about their product and customers, not design terms, and chooses
by looking at **style tiles**: the same piece of your product drawn in 2–3 directions. The
technical details are worked out from the personas, with a reason given for each. You can
also bring a **mood board**: screenshots or links of designs you like. uxos asks what you
like about each and uses that as inspiration, never copying another brand's logo or
palette. The result records who decided what, and starts with a plain-words summary you
can share.

**Revamping an existing product?** The same step runs on a brownfield revamp. It starts by
going through today's design to keep, change, or drop each part, and `/uxos:patterns`
then re-runs to follow the new direction.

```
/uxos:patterns
```
On greenfield this doesn't reverse-engineer anything. The foundations (colour, typography,
spacing…) come straight from `design-direction.md`; the organisms and templates come from
your screen specs, and the atoms and molecules are a proposed starter set shaped by the
direction.

**The project is now ready to design** — scope, feature map, journeys, screen specs, design
direction and patterns all exist. Build the design system and the screens next (§8).

---

## 3. Add a new feature

```
/uxos:feature-mapping "<feature name or idea>"
```
Walks 5 stages — driver, capability sketch, placement, conflict check, downstream summary —
confirming at each before writing anything.

**Only a first thought so far?** Use `/uxos:idea` instead (§10): the same steps, kept apart
from the product until you decide after seeing a mockup.

```
/uxos:blueprint uxos/feature-mapping/<slug>.md
```
Adds the confirmed node to the feature-map tree (shows the diff first).

```
/uxos:journey-design "<feature name>"
```
Drafts the full journey — Step / How / Why / Technical-delight — as one proposal; name any
step numbers to redo.

*(optional, recommended)*
```
/uxos:edge-cases "<feature name>"
```
Systematically checks input/data, state/timing, actor/permission, system/network,
cross-surface handoff, and accessibility edge cases against this journey's actual steps —
never runs on its own, but worth doing before handoff.

*(strongly recommended before handoff)*
```
/uxos:screen-spec "<feature name>"
```
A journey's steps only cover the **primary path** — this specs every screen it touches:
how the user actually gets there (entry points), sub-actions beside the main one, filters/
sort/search controls, and any nav/menu updates. Skip this and design-handoff will warn you
that it's only building the best-case interaction.

*(building as code? run this once first)*
```
/uxos:code-library
```
The code counterpart to `/uxos:figma-library`: builds your design system **in code**, bottom-up
— colour tokens, typography tokens, spacing/radius/elevation, then atoms, molecules,
organisms, templates — and stops for your confirmation after each level. It matters most
where there's nothing to compose from yet (greenfield, or a product styled by one-off
overrides): without a library, "build from components" quietly turns into inline CSS.

```
/uxos:design "<feature name>" figma
```
or `claude-design`, `prompt` (Stitch/another tool), or `code` (build a working prototype in the
repo). This is the design handoff.

**Claude Design** gives you one canvas per journey: an artboard for every screen in the
screen spec *and* for each of its states (empty, error, loading…), labelled with steps and
unit ids, with limits and messages taken from `business-rules.md`. No Figma licence or
connector needed — good for ideation and client demos. Build the shared design system once
first with `/uxos:claude-design-library`. Collect feedback as comments on the canvas, then run
`/uxos:design <journey> claude-design` again: uxos reads the comments and revises the same
canvas. It needs the Claude desktop app (or a claude.ai-linked session); where Claude Design
isn't available, uxos says so and offers the other targets.

**The code path holds to a build contract:** every value is a token, styling lives only in
the component layer, screens only compose, no static inline styling (dynamic values go
through CSS variables or props), atomic structure, accessibility at the atom. The prototype
is isolated by default — new branch, its own route or flag, mock fixtures, no backend
wiring. After **each screen** an audit scans for inline styles, raw colours, magic values,
styling inside screens and components defined in screens; findings block your confirmation
unless you record an override. It can't judge visual fidelity, so it also runs the prototype
for you to look at.


*(the dev handoff — for engineering, QA, and AI-DLC agents)*
```
/uxos:requirements "<feature name>"
```
Writes the journey up as development **Units**: each one a buildable slice with Who, Why
(user story + trace to to-be-solved), What, How (flow, screens, states, data, business
rules) and Given/When/Then acceptance criteria with stable ids. It folds in the screen spec,
edge cases and related UX issues automatically, proposes the slicing for your OK first, and
marks any unit with open questions `not-ready` instead of guessing. In the same step it
writes the **test cases** (below). It's built from the screen specs, so run it after
`/uxos:screen-spec`, and again once the design is built so the Build notes are current.

### Test cases come with the Units

When you write the requirements, you know best what each unit must do and how to tell it
works. So uxos writes the test cases then, not later: one or more for every acceptance
criterion, in `uxos/test-cases/<journey>.md`, beside the Units.

Each case says, as the user sees it:

| Field | What it holds |
|---|---|
| Tests | the acceptance criterion, and the state, edge case or UX issue it covers |
| Type | happy path · state · edge case · problem fix · NFR |
| Preconditions | who the user is and what's already true |
| Steps | the actions, numbered, as the user takes them |
| Test data | made-up example values, never real or client data |
| Expected result | what the user sees or can do |
| Rules | the business rules it checks, with the value it expects |

For example, in a bill-splitting app:

> **TC-U-J1-2.1a** — Split evenly between three people
> Tests `AC-U-J1-2.1` · happy path
> Preconditions: Sam is signed in, in a group with Alex and Priya
> Steps: 1. Add an expense of £60.00 for "Dinner". 2. Choose "Split evenly". 3. Save
> Expected result: the split summary shows £20.00 owed by each person
> Rules: `BR-2` amounts are rounded to the penny

**Ids trace back.** `TC-U-J1-2.1a` and `TC-U-J1-2.1b` are two cases of `AC-U-J1-2.1`. A
developer who puts the case id in a test's name lets uxos see it's tested: the next
`/uxos:sync` marks the case **Covered**.

**One draft, one yes.** You see the Units and their test cases together, and one yes saves
both. To change something, name the unit; redoing a unit redoes its cases.

**Nothing is guessed.** A value the model doesn't give, such as a limit or an error message,
is `needs decision` in the case too, and its unit stays `not-ready`. A unit is ready only
when every acceptance criterion has a test case.

**Behaviour only.** Cases describe what the user does and sees, not how to test it in code:
no selectors, no API calls. Developers choose how to test each case and add their own
technical tests.

Units written before 0.39.0 have no test cases. `/uxos:status` and the next-steps block
suggest re-running `/uxos:requirements <journey>`, which adds them and keeps the unit ids.

**This is what you give developers:** `uxos/requirements/` and `uxos/test-cases/`. Each Units
file opens with **Start here** (build order, what's ready, how to run the prototype, where the
test cases are), and each unit's Build notes say what to build from and what's left to wire. `uxos/design-records/` is your own working record of what
was drawn, built, and checked; developers don't need it. In a project from before 0.30.0 that
folder is `uxos/handoff/`, and uxos offers once to rename it.

---

## 4. Analyse an existing journey — matrix and issues (brownfield)

Greenfield has no existing journeys to matrix — this section is for improving something
that already exists; skip to §3 if you're still on a greenfield project.

```
/uxos:matrix <journey-id>
```
Builds the UX Matrix for one journey — phases as columns, Nielsen heuristics + IxD/IA rows
filled in automatically, evidence rows (analytics / business data / interviews) left for
you to paste in if you have them.

### Every heuristic, point by point

Under each of Nielsen's 10 heuristics, uxos checks the questions from the Nielsen Norman
Group *Heuristic Evaluation Workbook*: 22 checkpoints, each with an id you'll see in the
findings.

| Heuristic | Checkpoints |
|---|---|
| 1 Visibility of system status | `1.1` the design makes clear what state it's in · `1.2` feedback comes quickly after each action |
| 2 Match with the real world | `2.1` users know the words it uses · `2.2` controls follow real-world conventions |
| 3 User control and freedom | `3.1` go back a step · `3.2` ways out are easy to find · `3.3` cancel an action easily · `3.4` undo and redo |
| 4 Consistency and standards | `4.1` industry and platform conventions · `4.2` visual treatments used consistently |
| 5 Error prevention | `5.1` helpful constraints prevent slips · `5.2` a warning before risky actions |
| 6 Recognition rather than recall | `6.1` important information stays visible · `6.2` help offered in context |
| 7 Flexibility and efficiency | `7.1` accelerators (shortcuts on web and desktop, gestures on touch) · `7.2` personalisation |
| 8 Aesthetic and minimalist design | `8.1` focus on the essentials · `8.2` no distracting, unnecessary elements |
| 9 Recognise and recover from errors | `9.1` errors look like errors · `9.2` errors offer a way to fix them |
| 10 Help and documentation | `10.1` help is easy to search · `10.2` help in context, when it's needed |

The full wording is in `templates/heuristics.md` in the plugin.

**On every phase it can reach**, each checkpoint gets one result:
- **pass**: checked, no problem;
- **issue**: a problem, which becomes a finding tagged with the checkpoint;
- **n/a**: doesn't apply here (no undo needed on a read-only screen; gestures on a web app);
- **not evaluable**: couldn't be checked (an error state it never saw, a screen behind a
  login). uxos never marks something "pass" that it didn't see.

**Then, "anything else under this heuristic?"** The workbook's questions don't cover
everything: an error message full of codes, or not knowing where you are, still matter.
Problems found this way are tagged with the heuristic alone, e.g. `HEU-9`.

### What you get

The matrix starts with a **coverage table**, so you can see at a glance what was checked:

| Heuristic | P1 Task list | P2 Edit task |
|---|---|---|
| 1 Visibility of system status | 1 pass · 1 n.e. | 1 pass · 1 issue |
| 3 User control and freedom | 2 pass · 1 n/a · 1 issue | 1 pass · 3 issue |
| … | | |
| **Checked** | 19 of 22 | 21 of 22 |

(`n.e.` = not evaluable.) Then the findings, each tagged with its checkpoint:

> **H3** (HEU-3.4 Undo and redo) — Deleting a task removes it at once, with no undo.
> Sev: **high**. observed

At the end, an appendix lists every checkpoint that didn't pass on each phase, with a short
reason. Everything not listed passed.

### Getting fewer "not evaluable"

uxos can only check what it can see. To get more checkpoints checked:
- give it a **test account** for screens behind a login (you sign in, it continues);
- show it the **awkward states**: an error, an empty list, a slow upload. Screenshots of
  them work too;
- if it only has screenshots, include more than the happy path.

The `General issues` part of the matrix says what would let the remaining checkpoints be
checked.

A matrix made before 0.38.0 has no coverage table. The next time you update it with
`/uxos:matrix`, uxos offers to re-check it against the checkpoints.

```
/uxos:problems
```
Derives the problems register from the matrix — severity, location, type, evidence tier,
affected personas, a recommended direction. `ux-critic` challenges each finding before it's
final, including whether its checkpoint is the right one. When the same checkpoint fails in
three or more places ("no undo" on four screens), it's offered as one cluster, because it
usually has one fix.

```
/uxos:to-be-solved
```
The scope gate — decide `yes` / `no` / `defer` / `needs-verification` per pain point, and
set a **response type**. A `yes` with response type `new-feature` or `journey-improvement` /
`journey-redesign` sends you back into §3's chain (`journey-design` → `design`) for that
specific item.

---

## 5. After developers build — keep uxos in sync

A feature you ideated and prototyped in uxos gets built by developers later. uxos finds out
from the code, not from you.

- If the project has a repo (set at `/uxos:init`, or add it any time with
  `/uxos:sync <repo path or git URL>`), every command that reads the model first checks for
  new commits on the main branch. If there are any, it asks whether to sync before going on.
- ```
  /uxos:sync
  ```
  reads the new commits, matches them to the model, and shows one report: features that
  were only ideas and are now **built**, flows that **changed**, units that are **partly**
  done, test cases that now have a test (**covered**), things built that uxos **never
  saw**, and things **removed**. You accept or reject
  each item; nothing changes until you do. Accepted changes are tagged `[from code]` and
  logged in `uxos/sync-log.md`.
- Ask developers to put the unit id (e.g. `U-J3-2`) in commit messages or PR titles. It's
  printed at the top of every Units file, and it turns guesses into exact matches. Ask them
  too to put the test case id (e.g. `TC-U-J3-2.1a`) in the name of the test that checks it.

**Got code access only after the documents were built?** Run `/uxos:sync <repo path or git
URL>`. The first time, it reads the code and proposes additions and corrections to what you
already have — business rules into `business-rules.md`, confirmed or corrected features in the
blueprint, hidden branches in journeys, edge cases the code already handles, exact design
tokens, answers to open questions — without regenerating anything. Same report, same
accept-or-reject. After that it switches to normal syncing.

**Business rules live in one place:** `uxos/business-rules.md`. Every rule (limits,
validation, cut-offs, refunds, status changes, permissions) gets an id like `BR-3`, its
value, whether it exists today or is only proposed, and where it came from. Journeys and the
Units handoff cite the ids, and syncing with the code keeps the register current — when a
rule changes, the report shows which journeys and units are affected.

uxos only reads the repo — it never pulls, checks out, or changes your working tree, and
feature branches don't count as built. When something built came from user feedback,
sync also marks those feedback points done, and a bug from feedback whose fix shows up in
the commits is marked fixed.

---

## 6. Optional — check the needs with real users

```
/uxos:validate
```
On greenfield and add-feature work, the to-be-solved list rests on domain analysis,
personas built without research, and stakeholder requests. This plans a small study to
check the riskiest of those with real users before you design: it breaks each item into
bets (the problem is real, frequent enough, how people cope today, whether they'd change),
ranks them by risk, writes down what would prove each wrong, and drafts a screener and an
interview guide per user group. Choose **personas and needs** to check the personas too.

You run the sessions. Then `/uxos:validate findings` turns your notes into evidence — each
bet supported, refuted or mixed, with counts and quotes — and proposes updates: personas
first, then to-be-solved, with refuted items going back to the scope gate. uxos never
invents what users said. Keep raw notes and names out of `uxos/`. Problems that came from
user feedback (§12) can be checked here too: users said it, and a study shows how common it
is.

Skip it if you'd rather validate later with the prototype.

## 7. Optional — see what competitors do

```
/uxos:competitors
```
Not required, but uxos suggests it at useful moments — after domain research on
greenfield, before scoping on brownfield, or when a feature's only reason is "a competitor
has it". It proposes competitors in four groups — **direct**, **indirect**, **substitutes**
(what people do instead today), and **analogous** (best-in-class at one step, from another
field) — and you confirm the list. It then maps them onto *your* feature map: what's
**table stakes**, what's a **differentiator**, and the **whitespace** nobody serves well.
For 2–3 of them it walks your key journeys on their public site (read-only — no sign-ups),
reads public reviews for recurring complaints, and links each finding to your to-be-solved
list, journeys, or personas. Everything is dated and evidence-tagged; "they have it" alone
never decides scope. Re-run it later to refresh.

---

## 8. Designing in Claude Design, prototyping in code

> **Note:** standalone Claude Design (claude.ai/design) closes by December 14, 2026 — Claude
> Design now lives in Claude. uxos creates design systems and canvases as artifacts in
> Claude. If a project you set up earlier has closed or moved, uxos shows the message and
> stops rather than working around it.

The recommended setup — no Figma licence, and one design system instead of two.

**Greenfield (no code yet):** design starts in Claude Design.
```
/uxos:claude-design-library      # the design system, built in Claude Design
/uxos:design J1 claude-design    # one canvas per journey — screens, states, 2-3 directions
```
Share the canvas with your client; their comments become decisions in the journey, screen
spec, or patterns. When the first journeys are approved:
```
/uxos:promote
```
translates the Claude Design System and approved screens into a real code library and a
**functional prototype**, checks it looks the same side by side, and from then on the
**code is the master**. You run `/design-sync` once, and Claude Design becomes a mirror of
the code (read-only, so nothing drifts).

**Brownfield (code exists):** the code is the master from day one — run `/design-sync`
to bring your component library into Claude Design, then explore on canvases built from it.

**The prototype is functional**, not static screens: real routes between screens, sample
data shaped by the Units, business rules that actually behave (limits, messages), a
state switcher to show empty / loading / error / edge-case states, and unit and
acceptance-criteria ids on the screens for QA.

**Changed something in Claude Design later?**
```
/uxos:mirror
```
finds what changed on canvases (and in comments) and routes each change properly — a
colour through `/uxos:impact`, a component through the code library, a screen through the
prototype — so it lands in code first; then it asks you to run `/design-sync` and checks
Claude Design matches.

---

## 9. A client asks for a design change — check the impact first

"Can we make the button blue darker?" Before touching anything:
```
/uxos:impact "make the primary button blue darker"
```
uxos works out whether that colour is a **token** (and which one — a palette value or a
role like "primary action"), a setting on one component, or a value **hardcoded** with no
token. Then it counts every place it's used — components, screens, journeys, units — in
`patterns.md`, the code, Figma, and Claude Design, whichever you have, and lists
**look-alikes**: the same colour used without the token, which a token change would miss.

You get the options side by side — change it **everywhere** (the token), only **where it
means this** (a new token), only on **this component** (a variant), or a **one-off** — each
with how many places it touches, a contrast check against every background it sits on, and
the built screens QA would need to re-test. Nothing changes until you pick one; then it's
applied through the library command for your design system. Works the same for fonts,
spacing, corners, shadows, or a whole component. The report is saved in `uxos/impact/`,
handy for the client conversation.

---

## 10. A rough idea — try it before it becomes the product

Some input is only a first thought. To see it as a mockup without it becoming part of the
product, just say so ("what if owners could block dates from their phone?"), or use the
command:
```
/uxos:idea "what if owners could block dates from their phone"
```
It goes through **the same steps as any other work**, in full: why and where it fits, the
feature map, the journey, screen specs, and a mockup. No shortcuts, because shortcuts are
where things drift. The difference is where it's kept:

- its journeys, screen specs and mockups go in `uxos/rough-ideas/<name>/`;
- what it adds to the feature map or to-be-solved is marked `idea: <name>`;
- nothing else in uxos treats it as real: no Units, no dev handoff, nothing added to the
  design system or the product's code.

### Step by step or auto

After uxos says the idea back and you confirm it, it asks how to work:
```
How do you want to work on this idea?
1. Step by step: you check each stage before it's saved (recommended)
2. Auto: I make the calls, design the screens, and show you everything at the end
   with the choices I made
```
- **Step by step** is the usual way: you see each stage (the journey, the screen specs, the
  mockup) and say yes before it's saved. Choose it when the idea matters or you already have
  opinions about how it should work.
- **Auto** is for a quick "would this even work?". uxos still runs every stage and writes
  every document, but takes its own recommendation wherever it would normally ask you.
  Choose it when you'd rather react to a first version than answer questions.

Saying "just show me" or "don't ask me every step" makes uxos suggest auto, but it always
asks. If you choose auto, it asks one more thing: where the mockups go. A mockup file in the
idea's folder is the fastest; Claude Design, Figma or a design prompt are offered if your
project uses them.

**While auto runs** you see one short line per stage ("journey done, starting screen
specs"). It stops to ask only when:
- the idea would contradict something already approved;
- another idea changes the same thing in the opposite direction;
- the mockup needs a component it can't draw from your design system;
- something outside the idea is missing, like `patterns.md`. That's work on the product,
  so it's your call.

Anything else it isn't sure about, it guesses and tells you at the end.

**At the end** you get:
1. **The mockups.**
2. **The decision list:** every choice uxos made and every guess, stage by stage, guesses
   first because that's where it may have drifted. For example:

   | Stage | What uxos chose | What it didn't | Choice or guess |
   |---|---|---|---|
   | Journey | the reminder goes out 3 days before check-in | 1 day before; the organiser picks | guess |
   | Screen specs | the door code shows only on arrival day | show it in the reminder | guess |
   | Mockups | one screen with the packing list on it | a separate packing list screen | choice |

3. **The files it wrote**, all in the idea's folder.
4. **What it wants to add to the feature map or to-be-solved.** Auto never writes these on
   its own; you choose **Add them** or **Not yet**. The idea and its mockups work either
   way.
5. **What next:** decide (go ahead, park, discard), **change a choice** from the list (uxos
   redoes that stage and every stage after it), **switch to step by step** from a stage you
   pick, or leave it for now.

You can also stop an auto run yourself at any point and carry on step by step.

**Nothing auto made counts as approved.** Its files are drafts marked `decided_by: claude`.
If you go ahead, uxos first walks you through each one, guesses first, and you approve them
the normal way before edge cases and Units start. Auto makes exploring faster; it never
shortens the way into the product.

### Deciding

Once you've seen the mockups, run `/uxos:idea` again and choose:
- **go ahead:** uxos runs the steps it skipped (edge cases, then Units), moves the files into
  the project, and takes the `idea:` marks off;
- **park it:** kept for later, still apart;
- **discard it:** uxos lists everything it will remove and restores what the idea changed,
  only on your yes.

**Asked to change something already approved?** uxos asks once: *"Change it now, or try it
as an idea first?"* So a half-meant comment doesn't quietly change an approved journey.

`/uxos:status` lists ideas on their own, and flags ones untouched for 60 days or ideas that
change the same thing.

---

## 11. Not happy with a screen — Crazy 8
```
/uxos:crazy8 J1 "Booking summary"
```
Eight genuinely different directions for one screen, drawn as rough grey boxes on one page.
Choose each time: a **workshop** (people sketch for eight minutes, then uxos reads the photos
into cards) or **AI** (eight directions, each changing a different thing: layout, how you
interact, what comes first, and so on). You pick one or combine parts. Nothing reaches the
screen spec or the design system until you confirm the choice; then `/uxos:design` builds it.

---

## 12. User feedback — sort it against the model

When a batch of user feedback comes in (app reviews, support tickets, survey or NPS comments,
a list of feature requests), hand it to uxos:
```
/uxos:feedback feedback-december.csv
```
Or just say it: "here's some user feedback from the support inbox" and attach or paste it. A
file, a folder, a spreadsheet export or pasted text all work. If you import a file that looks
like feedback with `/uxos:import`, uxos asks: *"Triage it against the model, or keep it as a
reference document?"*

Do this every time a batch arrives. uxos remembers every earlier batch.

### What happens

**1. Intake.** uxos asks where the feedback came from and which dates it covers, and
confirms which column is the comment, the date, the channel and the rating. Then:
- **Personal data is removed** before anything is saved: names, emails, phone numbers and
  account ids are taken out, and each person becomes a code like `U4`. Keep the raw file
  outside `uxos/` (or in `uxos/feedback/raw/`, which uxos offers to git-ignore).
- **Each message is split into single points,** numbered `FB-1`, `FB-2`… and kept in the
  user's exact words. "Let me assign a task to two people. Also a calendar view would be
  great" becomes two points.
- More than about 50 points? uxos groups them into themes first and goes theme by theme.

You confirm the intake before it goes on.

**2. Verdicts.** Each point is checked against what uxos already knows: the feature map,
journeys, screen specs, problems, to-be-solved, ideas, business rules, Units and earlier
feedback. Each gets a verdict, the reason (naming what it matched), and how sure uxos is:

| Verdict | Means | If you approve it |
|---|---|---|
| new feature | the product doesn't do it, and nothing blocks it | an undecided to-be-solved candidate, or try it as an idea |
| improvement | an existing journey or screen falls short | a problem in the problems register (brownfield) or a to-be-solved candidate (greenfield) |
| already known | it's already a problem, a to-be-solved item or an idea | its count goes up; nothing new is added |
| already exists | the product does this; they didn't find it | a findability or wording problem, not dismissed |
| bug | the product doesn't do what its journey, spec or Units say | a row in the bugs list for developers |
| against a decision | you decided against it before (uxos shows when and why) | you keep the decision, or reopen it at the scope decision |
| not for us | off-topic, a pricing complaint, praise, or a user group out of scope | kept in the register with the reason |
| unclear | can't tell what they mean | a follow-up question |

For example, in a task app:

| Said | Verdict | Why |
|---|---|---|
| "Please add a way to see only my own tasks" | already exists | the "Mine" toggle does this; they didn't find it |
| "The assignee dropdown is massive" (2 people) | already known | matches PRB-01 |
| "Let me assign a task to two people" | against a decision | decided no on 3 October: one owner per task |
| "I never got an email when assigned" | bug | J1 step 3 says the assignee gets an email |
| "A calendar view of due dates would be great" | new feature | nothing in the feature map does this |

Points that say the same thing are grouped, with a count.

**3. You decide.** For each verdict: accept, change it, split or merge entries, or skip it
for now. You can accept a whole verdict at once ("accept all not for us"). Nothing is saved
until you've been through them.

**4. Queued, not started.** What you approve goes into the model's existing lists, with
the `FB` ids attached:
- new problems go to the problems register as `User-reported`;
- new features and greenfield improvements become **undecided** candidates in to-be-solved;
- bugs go to `uxos/feedback/bugs.md`.

uxos never starts building from feedback. You pick items up through the normal steps:
`/uxos:problems` to discuss new problems, `/uxos:to-be-solved` to decide what's in scope,
then journeys, screen specs and design as usual. Approving a verdict means "this belongs in
the list", not "build it". A popular request still goes through the same scope decision; the
count is evidence, not a decision.

### What it keeps

```
uxos/feedback/
  register.md                   every point from every batch, and what became of it
  2026-12-11-support/triage.md  one batch: intake, verdicts, what was queued, follow-ups
  bugs.md                       bugs for developers
```

The register is how the next batch can say "already reported 14 times since October", and
how you can tell a customer "your feedback became this journey". Each point moves from
`queued` to `in progress` (decided yes) to `done` when `/uxos:sync` sees it built.
`/uxos:status` shows a feedback line: batches, points queued, unclear points waiting, and
the most-reported open item.

---

## 13. Working as a team

`uxos/` is a folder of plain files in your project, so the team shares it through git like
any other files.

- **Work on a branch,** not straight on `main`, and merge when the work is agreed. Whatever
  is on `main` is what everyone else sees, and what `/uxos:sync` counts as the truth.
- **Commit when a step is saved and approved,** with a message saying which step (e.g.
  "J3 screen specs").
- **A push shares your changes with everyone who pulls.** If you're unsure, push your branch
  and open a pull request, so someone can look first.
- **Rough ideas are separate folders,** so two people working on different ideas won't
  clash.
- **Public repo?** Keep `uxos/sources/` and anything with client data out of it (add them to
  `.gitignore`).
- **Raw user feedback never goes in the repo.** `/uxos:feedback` saves only the cleaned
  copy, with names and emails removed. Keep the original export outside `uxos/`.

---

## Anytime

```
/uxos:status
```
Where the project stands, and the ranked next-step suggestions — safe to run whenever, and
writes nothing.

---

## Full command index

| Command | What it does |
|---|---|
| `/uxos:import <path>` | adopt documents you already have (any format, file or folder) instead of recreating them |
| `/uxos:init` | start a project, one plain question at a time: name, your role, new or existing, the idea in your words; then crawl inputs (existing) or research the domain (new); gate G1 (existing only) |
| `/uxos:journeys` | brownfield — name + map the key journeys |
| `/uxos:matrix <J>` | brownfield — UX matrix for one journey: the 22 NN/g heuristic checkpoints on every phase, with a coverage table |
| `/uxos:patterns` | reverse-engineer (brownfield) or populate from design-direction (greenfield) |
| `/uxos:problems` | brownfield — derive + critique the problems register |
| `/uxos:to-be-solved` | scope gate — decide what to solve, set response types (runs problem-validation internally on greenfield) |
| `/uxos:requirements-gap [doc]` | greenfield — cross-check a client FR/NFR doc against to-be-solved, both ways + NFR sweep |
| `/uxos:design-direction` | greenfield or revamp — the look and feel before any screen work; works for non-designers (mood board, style tiles, plain language) |
| `/uxos:feature-mapping <feature>` | add-feature: driver, placement, conflict check |
| `/uxos:blueprint [source]` | create the feature map, or update it (diff, confirm) |
| `/uxos:journey-design <journey>` | create / update / enrich a journey in full detail |
| `/uxos:edge-cases <journey>` | systematic edge-case register — suggested, never forced |
| `/uxos:requirements <journey>` | dev handoff: Units (Who/Why/What/How + acceptance criteria) plus a test case for every criterion, folding in screen specs, edge cases, UX issues |
| `/uxos:crazy8 <journey> <screen>` | optional: eight different directions for a screen that isn't working — as a workshop or by AI — grey-box, pick one, nothing applied until you confirm |
| `/uxos:idea [idea]` | a rough idea taken as far as mockups through the normal steps, saved in `uxos/rough-ideas/` and flagged `idea:`; no edge cases, Units, or dev handoff until you go ahead — or park or discard it |
| `/uxos:feedback [file]` | triage user feedback against the model: personal data removed, a verdict per point with the reason, approved items queued (never started), a running register across batches |
| `/uxos:screen-spec <journey>` | per-screen spec — entry points, sub-actions, controls, nav updates, states |
| `/uxos:figma-library` | build/update the Figma design system bottom-up by atomic level, confirmed stage by stage (run once) |
| `/uxos:code-library` | build/extend the design system in code bottom-up, confirmed level by level (run once before the first code handoff) |
| `/uxos:claude-design-library` | build/update the design system in Claude Design, bottom-up, confirmed level by level (run once before the first canvas) |
| `/uxos:design <journey> [claude-design\|code\|figma\|prompt]` | hand off to a Claude Design canvas, a functional prototype in code, Figma, or a prompt |
| `/uxos:validate [plan\|findings]` | optional: check the to-be-solved needs, and the personas if you choose, with real users — bets, screener, interview guides; then your notes as evidence |
| `/uxos:competitors [names/URLs]` | optional: competitors mapped onto your model — table stakes, differentiators, whitespace, journey walk-throughs, review themes |
| `/uxos:promote [journeys]` | greenfield: move the design from Claude Design into a code library + functional prototype; code becomes the master |
| `/uxos:mirror [push\|pull\|verify]` | keep Claude Design and code in step — push via your `/design-sync`, pull canvas changes back into code |
| `/uxos:impact "<change>"` | before a design change: is it a token, where is it used, change it here or everywhere — with contrast and re-test checks |
| `/uxos:sync [repo]` | first time: enrich existing documents from the code (business logic etc.); after that: bring the model in line with what developers built |
| `/uxos:status` | where things stand + suggested next steps |

## Getting new versions

You get a new version when it's **released**, not every time someone changes the repo, and
only after you update. Inside `claude`:
```
/plugin marketplace update uxos-marketplace
/plugin update uxos@uxos-marketplace
```
or from a terminal:
```bash
claude plugin marketplace update uxos-marketplace && claude plugin update uxos@uxos-marketplace
```
Then restart the session. Claude Code can also keep a marketplace updated automatically;
look for the setting under Marketplaces in `/plugin`. What changed in each version is in the
[CHANGELOG](../../CHANGELOG.md) and on the repo's Releases page.

Using the MCP server? End the command with `@latest`
(`npx -y @99x-ai-dlc/uxos-skills-mcp@latest`) so it picks up each release.
