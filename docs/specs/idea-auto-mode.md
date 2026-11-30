# Spec: auto mode for `/uxos:idea`

Status: **proposed**, not built.
Branch: `spec/idea-auto-mode`.
Builds on: [`idea.md`](idea.md) (released in 0.36.0).

## Why

Taking an idea to a mockup goes through every step of the normal flow, and each step stops
for a yes. That's right when the idea matters. But for a quick "would this even work?",
stopping five or six times before seeing a screen slows people down. Often they'd rather
see a first version and then judge it.

The risk is the one the idea flow was built to avoid: when Claude makes every call with no
one checking, it fills gaps and drifts. Auto mode has to be faster without hiding that
drift. That works only because an idea is cut off from the real model: nothing outside
`rough-ideas/` reads it, and nothing becomes real without going ahead.

## The idea in one paragraph

At the start of a new idea, uxos asks whether to work **step by step** (today's flow, with
a check at every step, recommended) or **auto**. In auto, uxos still runs every step of the
normal flow in the background (feature mapping or to-be-solved entry, blueprint, journeys,
screen specs, mockups) and writes every document. At each point where it would normally
ask, it takes its own recommendation and records the choice. At the end it shows the
mockups, the documents, and a **decision list**: every call it made and every guess. The
user can redo any step from there. Nothing auto-made counts as approved, and going ahead
brings the checks back.

## The opening question

Asked once, right after the read-back is confirmed (see "What auto mode never skips"):

> How do you want to work on this idea?
> 1. Step by step: you check each stage before it's saved (recommended)
> 2. Auto: I make the calls, design the screens, and show you everything at the end with
>    the choices I made

If they choose auto, ask one more question, because the answer changes where work goes:

> Where should the mockups go?
> 1. A mockup file in the idea's folder (recommended, fastest)
> 2. Claude Design
> 3. Figma
> 4. A design prompt for Stitch or another AI design tool

Only the tools in `design_tools` are offered, plus the mockup file. The code path is never
offered for an idea (same as today).

Plain words that ask for speed ("just show me", "go ahead and design it", "don't ask me
every step") make auto the suggested answer, but uxos still asks the question. It never
switches to auto on its own.

## What auto mode never skips

1. **The read-back.** uxos says back what it understood and the user confirms it, before
   the mode question. A misread idea is the most expensive drift, and the hardest to see
   in a finished mockup.
2. **The idea's name.** Suggested and confirmed, as today.
3. **Every step of the route.** Same procedures, same templates, same order. Auto skips
   the waiting, not the work.
4. **The idea limits.** No edge cases, requirements or dev handoff. Nothing added to the
   design system, `patterns.md`, or the product's code.

## What auto mode does at each gate

| Gate in the normal flow | In auto mode |
|---|---|
| "Save this?" on any idea-folder file | saves it with `status: draft`, `decided_by: claude` |
| A choice between options (journey shape, screen split, layout, component) | takes uxos's recommended option, records it on the decision list with the options it didn't take |
| A gap uxos would ask about (missing fact, unclear rule) | makes a reasonable guess marked `Assumption`, records it on the decision list as a guess |
| Open layout questions in screen specs | answers them with its recommendation, recorded as choices |
| Changes to **shared files** (`blueprint.md` nodes, `to-be-solved.md` rows) | **not written.** Drafted and held for the end (see below) |

### Shared files wait

The blueprint and to-be-solved are read by the whole team's work. Even with an `idea:` flag
the entry is visible to everyone, so auto mode doesn't write there on its own. It drafts
the flagged entries, uses them for the later steps as if saved, and lists them at the end:

> These would go into shared files, flagged `idea: <name>`:
> - `blueprint.md`: add C7 "Block dates from phone"
> - `to-be-solved.md`: Theme 2, new row
>
> 1. Add them
> 2. Not yet (keep the idea, leave shared files alone)

"Not yet" is fine: the idea's own files and mockups still work. `idea.md` §3 lists the
entries as "held, not written".

## When auto mode stops and asks anyway

Auto never pushes through these. It stops at that point, asks, and carries on in auto after
the answer:

- **A clash with approved work.** The idea would change an approved journey, screen spec,
  blueprint node or to-be-solved item in a way that contradicts it, not just add to it.
- **An overlap with another idea** on the same entry, when the two ideas pull in opposite
  directions. (Overlaps that just sit side by side are flagged, as today.)
- **A component it can't draw sensibly** from the design system.
- **A read-back it can't make.** If the idea is too unclear to say back in two sentences,
  it asks before the mode question, as today.

Everything else it's unsure about becomes a guess on the decision list, not a question
mid-run.

## The end of an auto run

uxos shows, in this order:

1. **The mockups** (or where they are).
2. **The decision list**, step by step:

   | Step | Choice made | Options not taken | Choice or guess |
   |---|---|---|---|
   | Journey | one journey, 5 steps, starts from the calendar | starting from notifications | choice |
   | Screen specs | owner confirms each blocked date | bulk confirm | guess (no rule found) |

   Guesses come first within each step, because they're where drift hides.
3. **The documents written**, as links.
4. **Held shared-file entries**, with the "Add them / Not yet" question.
5. **What next:**
   1. Looks right: decide (go ahead, park, discard)
   2. Change a choice: pick one from the list. uxos redoes that step and everything after
      it, still in auto unless they switch
   3. Switch to step by step from a chosen step
   4. Leave it for now (stays `exploring`)

## Nothing auto-made counts as approved

- Every file auto mode writes has `status: draft` and `decided_by: claude`.
- `idea.md` gets `mode: auto` and a new **§8 Decision list** (the table above), kept up to
  date when a step is redone.
- When the user changes a choice, that step's files get `decided_by: <user>` for the
  choice they made. The rest stay `claude`.

## Going ahead from an auto idea

Going ahead brings the checks back, so auto mode never shortens the way into the product:

1. Before edge cases and requirements, every auto-made file is shown for review in route
   order, the normal way, starting with its guesses. Each needs a yes. A yes sets
   `status: approved` and `decided_by: <user>`.
2. Held shared-file entries must be added (and seen) before go ahead continues.
3. Then the normal go ahead steps run (edge cases, requirements, move files, remove flags).

Park and discard work as today. Discard also drops any held, unwritten entries.

## Who it's for

Everyone, and it's worth saying in plain words for non-designers (`user_role` other than
designer). For them, auto may be the easier start, but step by step stays the
recommendation for every role. Auto mode never asks a non-designer a visual choice anyway,
because it asks no choices at all.

## Changes to make

- `method/procedures/idea.md`:
  - the mode question after the read-back, and the mockup-target question;
  - an "Auto mode" section (the gate table, held shared entries, stop conditions, the end
    of an auto run, redo from a step, switch mode);
  - go ahead: review auto-made files first.
- `method/templates/idea.md`: `mode: step-by-step | auto` in frontmatter; §3 gets a
  "held, not written" value; new §8 Decision list.
- `method/templates/SCHEMA.md`: `decided_by` on idea-folder files (`claude` or a person),
  `mode` on `idea`.
- The route procedures (`new-feature-mapping`, `to-be-solved`, `build-blueprint`,
  `journey-design`, `screen-specification`, `design-handoff`): one line each, "when the
  `idea` procedure runs you in auto mode, follow its gate table instead of asking".
  No other change to them.
- `plugin/commands/idea.md`: mention the two modes.
- `docs/guides/quick-start.md` §10, README, CHANGELOG.
- `tests/smoke.py`:
  - a new idea asks the mode question after the read-back, never before;
  - auto never writes `blueprint.md` or `to-be-solved.md` without asking;
  - an auto run ends with a decision list;
  - go ahead on an auto idea shows the auto-made files for review first.

  The fixture `greenfield-with-idea` can take a second idea with `mode: auto`.

## Not in scope

- Auto mode outside ideas. Real work keeps its checks.
- Auto mode for the go ahead steps (edge cases, requirements).
- Running several ideas in auto at once.
- A setting that makes auto the default. It's asked every time.

## Open questions

1. **Long runs.** An auto run is many steps in one go. Should uxos give short progress
   lines ("journey done, starting screen specs") or stay quiet until the end?
   Suggestion: one short line per step.
2. **Switching mid-run.** Should the user be able to interrupt an auto run to switch to
   step by step, or only switch at the end? Suggestion: at the end, plus any time they
   stop the run themselves.
3. **Shared entries for "carry on".** If an auto idea is carried on later in step by step
   mode, are held entries offered at the next shared-file step, or only at decide?
   Suggestion: at the next shared-file step.
