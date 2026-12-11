---
name: idea
description: Take a rough idea as far as mockups through the normal uxos flow, without it becoming part of the product. Step by step (a check at every stage) or auto (uxos makes the calls and shows the mockups with a list of every choice it made). Its journeys, screen specs and mockups live in uxos/rough-ideas/<name>/, and what it adds to shared files is flagged with the idea's name. Edge cases, requirements and the dev handoff wait until, after seeing the mockups, the user decides to go ahead, park or discard.
---

# idea

Goal: a first thought can go all the way to a mockup the same day, and it becomes part of
the product only when someone decides so after seeing it.

**No light path.** An idea runs through the same procedures as any other work, each in full,
with its gates and show-before-saving. Skipping grounding steps is where drift starts, so
nothing up to the mockup is skipped. What differs is only **where the work is saved** and
**what may read it**. Three steps wait until the user chooses to go ahead: edge cases,
requirements (Units), and the dev handoff.

**Template is the contract.** Read `${CLAUDE_PLUGIN_ROOT}/templates/idea.md` before writing the idea record
and keep its frontmatter keys and headings exactly. If it can't be read, stop and say so.

## How it starts
- `/uxos:idea`, or the designer floats an idea in plain words ("what if…", "I have an idea",
  "just a thought"). Go straight to **Start a new idea** with what they said.
- Another step was about to change something approved, asked "Change it now, or try it as
  an idea first?", and they chose idea. Start a new idea from the requested change, and
  say which approved file it would have changed: that's the idea's starting point (a change
  to an existing journey, or a blueprint node).

## Ask what they want

If the request doesn't already say, ask, as numbered choices:
1. Start a new idea
2. Carry on with an idea
3. Decide on an idea: go ahead, park, or discard
4. List ideas

## 1. Start a new idea

1. **Ask for the idea in their own words.** Never fill it in from a name or a title. If they
   can only give a few words, ask who it's for and what problem it solves. If they can't say
   yet, offer to save just their words as a parked idea and stop.
2. **Say back** what you understood, in one or two sentences, and whether it reads as a
   **new feature** or **a change to an existing journey** (name the journey). Confirm.
3. **Suggest a short folder name** (lowercase, hyphens, e.g. `owner-phone-blocking`) and
   confirm it. Refuse a name already used in `uxos/rough-ideas/`.
4. **Ask how to work on it**, always, after the read-back is confirmed and never before:

   > How do you want to work on this idea?
   > 1. Step by step: you check each stage before it's saved (recommended)
   > 2. Auto: I make the calls, design the screens, and show you everything at the end
   >    with the choices I made

   Step by step stays the recommendation for every role. If they asked for speed in plain
   words ("just show me", "don't ask me every step"), say auto fits that, but still ask.
   Never pick auto for them. If they choose auto, also ask where the mockups go, offering a
   standalone `mockup.html` in the idea's folder (recommended, fastest), then only the tools
   in `design_tools` (Claude Design, Figma, a design prompt). Never the code path.
5. Draft `uxos/rough-ideas/<name>/idea.md`: their words, verbatim, in §1; `started_by` (ask
   if unknown); `started_at`; `state: exploring`; `mode`; `base_commit` from
   `git rev-parse HEAD` (or `none` outside git). **Step by step:** show it and save only on
   a yes. **Auto:** save it (its content was just confirmed) and say where.
6. Carry on with the route below: step by step as written, or under **Auto mode**.

## 2. The route: the normal flow, saved in the idea's place

Run each step's own procedure, in full, in this order. Tell each one where to save, as
below. Log each step in the idea record (§2 and §7) when it is saved.

| Step | Procedure | Saved |
|---|---|---|
| Why, what, where, conflicts | **New feature on brownfield:** `new-feature-mapping`, with its prerequisites. **A change to an existing journey, or greenfield:** add a row to `to-be-solved.md` through `to-be-solved`'s own G2 questions (decision, response type, driver; `driver: stakeholder-unvalidated` is allowed) | brownfield new feature: `rough-ideas/<name>/feature-mapping.md`; otherwise the row in `to-be-solved.md`, flagged |
| Blueprint | `build-blueprint`, update mode | the nodes in `blueprint.md`, flagged |
| Journey(s) | `journey-design`: create for a new journey; update for a change to an existing one | `rough-ideas/<name>/journeys/` |
| Screen specs | `screen-specification` | `rough-ideas/<name>/screen-specs/` |
| Mockups | `design-handoff`, within the limits below | `rough-ideas/<name>/design-records/` (and `design-prompts/` for a prompt) |

Notes on the route:
- **Greenfield with no `to-be-solved.md` yet:** the idea has nothing to sit against. Say
  so and suggest the normal start (`/uxos:to-be-solved`). Don't make the base inside an
  idea.
- **No `blueprint.md` yet:** skip the blueprint step, note it in the record, and carry on.
  The node is added at go ahead.
- **Journey ids:** a new journey gets `id: <name>-J1` (then `-J2`…), so it can't collide
  with real ids. Screen specs use the same id. Real ids are given at go ahead.
- **A change to an existing journey:** never edit the real file. `journey-design` update
  mode writes the idea's version of the whole journey into the idea's folder, keeping the
  real journey's id, with `based_on: journeys/<file>` in its frontmatter.
- **Reading is fine, writing isn't.** Every step reads the real model (domain, personas,
  business rules, patterns, the design system) so the idea fits the product. Nothing outside
  `rough-ideas/<name>/` is written, apart from the flagged entries in `blueprint.md` and
  `to-be-solved.md`. If a step's prerequisite is missing (for example `new-feature-mapping`
  needs `patterns.md`), that prerequisite is ordinary work on the product: say so and run it
  only with a yes, as its own step, not as part of the idea.

### Limits on mockups for an idea
- **Nothing is added to the design system or `patterns.md`**, in Figma, Claude Design, or
  code. A component the idea needs is drawn in the mockup and listed in the idea record §5
  as "new, not in the design system".
- **The product's code isn't touched.** `design-handoff`'s code path (Path C, real routes in
  the repo) isn't used for an idea, whatever `design_master` says. Offer Claude Design,
  Figma, a design prompt, or a standalone `mockup.html` inside the idea's folder. A
  standalone mockup uses the design system's tokens and components read-only.
- **The mockup's name says it's an idea:** prefix the canvas, Figma page, or file title with
  `idea: <name>`.

## Auto mode

Auto skips the waiting, not the work. Every step of the route runs its own procedure in full,
in the same order, with the same templates and the same limits. What changes is only what
happens at each point where the procedure would stop for the user:

| Where the procedure would stop | In auto mode |
|---|---|
| "Save this?" for a file inside `rough-ideas/<name>/` | save it with `status: draft` and add `decided_by: claude` to its frontmatter, even though the step's own template has no such key |
| A choice between options (journey shape, how screens split, a layout, a component) | take your recommended option; add it to the decision list with the options not taken |
| A gap you'd ask about (a missing fact, an unclear rule) | make a reasonable guess, mark it `Assumption` in the file, add it to the decision list as a guess |
| Open layout questions in a screen spec | answer each with your recommendation, as choices on the list |
| An entry in `blueprint.md` or `to-be-solved.md` | **don't write it.** Draft it, use it in later steps as if saved, record it in §3 as `held, not written`, and offer it at the end |
| A prerequisite outside the idea (e.g. `patterns.md` missing) | stop and ask, as in step by step. It's work on the product, not the idea |

Mockups go to the target chosen at the start; don't ask again.

Keep the **decision list** in the idea record §8 as you go: one row per choice or guess,
with the step, what you chose, the options not taken, and whether it's a choice or a guess.

Give **one short line per step** as it finishes ("journey done, starting screen specs"), and
nothing else until the end.

### When auto mode stops and asks anyway
Stop at that point, ask, then carry on in auto:
- the idea would **contradict** something approved (a journey, screen spec, blueprint node,
  or to-be-solved item), not just add to it;
- another idea flags the same entry and the two **pull in opposite directions** (ideas that
  just sit side by side are flagged as usual);
- the mockup needs a component you **can't draw sensibly** from the design system.

Everything else you're unsure of becomes a guess on the list, not a question mid-run.

### The end of an auto run
Show, in this order:
1. **The mockups**, or where they are.
2. **The decision list**, step by step, guesses first within each step, since that's where
   drift hides.
3. **The files written**, as links.
4. **Held shared-file entries**, each with its flag, then ask:
   1. Add them
   2. Not yet (keep the idea, leave shared files alone)

   On add, write them flagged as in §3 and change §3 to `added`. "Not yet" is fine: the idea's
   own files and mockups still work.
5. **What next**, as numbered choices:
   1. Looks right: decide (go ahead, park, discard)
   2. Change a choice: they pick one from the list
   3. Switch to step by step from a step they pick
   4. Leave it for now

**Changing a choice** redoes that step with their choice (set `decided_by: <who>` on that
step's file and mark the row on the list as theirs), then redoes every later step, still in
auto, and ends with this same summary. **Switching** sets `mode: step-by-step` and carries on
from the chosen step with the normal checks. The user can also stop an auto run at any time
and switch; never pause mid-run to offer it.

## 3. The flag

Plain text, `idea: <name>`, on every entry the idea adds or changes in a shared file.

- **Blueprint (mermaid):** in the node label.
  - Added: `C7["Block dates from phone (idea: owner-phone-blocking)"]`
  - Changed: keep the old label: `B2["Calendar and phone blocking (idea: owner-phone-blocking, was: Calendar)"]`
  - Add a row to the Confidence table: `<ids> | idea: <name>, not decided`.
- **to-be-solved.md:** start the row's item text with `idea: <name> —`.
- **Record every flagged entry** in the idea record §3, with the old text for changed
  entries, so a discard can restore it exactly.

**Overlaps: flag, never block.** Before flagging an entry, look for another `idea:` on it.
If there is one:
- tell the user which idea already touches it;
- record the overlap in both ideas' §4;
- add the new flag beside the existing one, e.g. `(idea: a, idea: b, was: Calendar)`. Keep
  the **first** `was:`, because it's the real original.

## 4. Carry on with an idea

List the ideas whose `state` is `exploring` or `going-ahead`. For the chosen one, read its
record, say which step is next, and continue the route. Before continuing, compare the real
files the idea is based on with `base_commit` (`git diff <base_commit> -- <files>`). If any
changed, say what changed first. The user decides whether the idea needs adjusting.

Carry on in the record's `mode`, and say which it is. Carrying on step by step with entries
still `held, not written` in §3: offer them at the next step that touches a shared file.

## 5. Decide

Offered once a mockup exists. The user can decide earlier if they want to. Ask, as numbered
choices: **go ahead**, **park**, or **discard**. Record their reason in their words,
`decided_by` and `decided_at`.

### Go ahead
0. **Review what uxos decided.** If the record says `mode: auto`, or was ever auto (its log
   or §8), or any file in the folder has `decided_by: claude`, first show each file uxos
   made, in route order, the normal way, starting with its guesses from the decision list.
   Each needs a yes, which sets `status: approved` and `decided_by: <who>`. Entries still
   `held, not written` must be added, and seen, before go ahead continues. Auto mode never
   shortens the way into the product.
1. **Check what moved.** Compare the real journeys, blueprint, to-be-solved and patterns the
   idea touches with `base_commit`. Show anything that changed and settle it first.
2. **Check overlaps.** If another idea flags the same entries, say so. Going ahead with this
   one doesn't decide the other, but the other may need adjusting later.
3. **Show the full move before doing it**, then do it only on a yes:
   - new journeys get real ids (the next free `J<n>`), with every reference updated: screen
     specs, design records, the feature mapping, journey `id` and file name;
   - files move with `git mv` into `journeys/`, `screen-specs/`, `design-records/`,
     `design-prompts/`, and `feature-mapping/<name>.md`;
   - a changed existing journey: show the diff between the real file and the idea's version,
     and replace the real file only on a yes;
   - the `idea: <name>` flags come off; a changed node keeps its new label, and the `was:`
     part is dropped;
   - the Confidence-table row becomes `proposed`;
   - for a blueprint step skipped earlier, run `build-blueprint` update mode now.
4. Set `state: going-ahead`. Then suggest, in this order, the steps that waited:
   - `edge-case-analysis` for each journey;
   - a library procedure for the new components in §5;
   - `requirements-drafting` once edge cases are done.
5. Once the files are in the real folders, set `state: adopted` and keep the idea record as
   history.

### Park
Set `state: parked`. Everything stays as it is, still flagged and still invisible to the
rest of the model.

### Discard
1. **List everything that will go:**
   - every file in the folder except `idea.md`;
   - every flagged entry: added entries removed, changed entries restored to their `was:`
     text;
   - the mockup canvas or Figma page, which the user deletes themselves; say where it is.
2. Remove it only on a yes. Entries still `held, not written` are simply dropped.
3. Where another idea also flags an entry, take off only this idea's flag. If this idea held
   the `was:`, pass it to the other idea.
4. Set `state: discarded`. The idea record stays, so the decision isn't lost. Git history
   keeps the work.

## 6. List ideas

A table: name, state, mode, started by and when, last activity (the record's last log date), next
step. Then flag:
- **Old ideas:** `exploring` or `parked` with no activity for 60 days or more. Ask whether to
  keep or discard each.
- **Overlaps:** ideas flagging the same entries.

Discarded and adopted ideas are left out unless asked for.

## Rules
- Show every file before saving it and save only on a yes, the same as everywhere in uxos.
  The one exception is auto mode, and only for files inside the idea's own folder.
- Auto mode is offered only when starting an idea, and never chosen for the user.
- Only the main conversation writes. A helper may research or read, never write.
- **Ideas are one-way.** They read the real model; nothing in the real model reads them.
  One exception: `feedback-triage` may say a point matches an open idea, and on a yes adds a
  line to the idea's log (§7). It never changes anything else in the idea.
  Other procedures skip anything flagged `idea:` and everything in `uxos/rough-ideas/`
  unless they are running for this procedure.
- Never decide for the user. Go ahead, park and discard are theirs.
- Run `next-steps` on exit.
