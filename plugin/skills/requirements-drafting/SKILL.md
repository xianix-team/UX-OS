---
name: requirements-drafting
description: Write a journey up as development Units plus their test cases — the single handoff to engineering, QA, and AI-DLC agents. Each unit is a buildable slice of the journey with Who / Why / What / How and Given-When-Then acceptance criteria, folding in screen specs, edge cases, states, data, business rules, and the problems it resolves, all traced back to the model. Each acceptance criterion gets one or more behaviour test cases with steps, test data and expected result. Works on existing or proposed journeys.
---

# requirements-drafting

Goal: two markdown files per journey — the Units and their test cases — that downstream
agents and people can use as-is — delivery and Bolt planning, development, testing —
without going back to the designer to ask what a screen does, why it exists, or how to tell
it works. Assemble it from the confirmed model; don't
re-derive requirements, and don't invent what the model doesn't say.

There is one format: the **Unit**, with the user story built into its **Why**. (Older files
with `format: story` are still valid; re-running this procedure rewrites them as units.)

**Template is the contract.** Read `${CLAUDE_PLUGIN_ROOT}/templates/requirements.md` before drafting and
keep its shape exactly: every frontmatter key, the **Start here** block, the **Unit index**
table, and per unit the
**Readiness** and **Built** lines and the **Who / Why / What / How / Acceptance criteria / Build notes**
headings in that order, with the **States** and **Data** tables using the template's
column names. Downstream agents parse
this structure, so never merge, reorder, rename, or drop a section. A section with nothing
to say gets `none` or `needs decision`, not deletion. Summary and Sources go at the end.
The same holds for `${CLAUDE_PLUGIN_ROOT}/templates/test-cases.md`: frontmatter, **Case index**, one section
per unit, and per case the field table with the template's field names.

**Test cases are part of the handoff.** They're written now, while the designer knows best
what each unit must do, and they're drafted, shown, and approved together with the Units —
one draft, one yes. There is no separate test case step.

**Not for ideas.** If the journey lives in `uxos/rough-ideas/`, stop: say it's an undecided
idea and that Units come after going ahead with it, which is done with `/uxos:idea`
(decide). Never suggest editing the idea record or moving its files by hand. Ignore to-be-solved rows
and blueprint nodes flagged `idea:`.

## Sources
Read before drafting. Missing sources lower readiness; they don't block drafting.

1. `uxos/journeys/<id>*.md` — **required.** Steps, How, Why, Technical delights, actors.
2. `uxos/screen-specs/<id>.md` — screens, entry points, controls, nav, states. If missing,
   say so and offer `screen-specification` first; without it, **How → Screens** and
   **States** come from the journey only and each unit notes the gap.
3. `uxos/edge-cases/<id>.md` — every `handled` or `open` case becomes an AC. `needs
   decision` cases go under Open questions and make the unit `not-ready`. If missing,
   offer `edge-case-analysis` (non-blocking).
4. `uxos/to-be-solved.md` — the **Why** trace. Every unit must cite at least one row.
5. `uxos/problems.md` — rows whose `location` references this journey become
   "resolves `PRB-<id>`" criteria. A new journey may have none; that's expected.
6. `uxos/business-rules.md` — the rules each unit applies, cited as `BR-<n>` with their
   values. A rule the unit needs that isn't in the register is `needs decision`.
7. `uxos/personas/`, `uxos/user-groups.md` — **Who**, roles, permissions.
8. `uxos/patterns.md`, `uxos/design-records/<id>.md`, `uxos/design-records/design-system.md`,
   `uxos/design-records/code-library.md` — where the library lives; components used; how to run the prototype, its files, what's left to wire; canvas or Figma
   links; differences from the design the designer accepted. The design record is the
   designer's working log: **take only these facts from it.** Parity history, audit results,
   and reasoning stay there, and a developer should never need to open it. So state the fact in the unit, and **don't
   point developers to the design record**: it appears only under Sources.
9. `uxos/open-questions.md`, `uxos/requirements-gap.md` (if present) — open items and any
   client NFRs relevant to this journey.

## Method
1. **Slice the journey into units.** A unit is a capability someone can build and test on
   its own — usually 2–5 per journey. Group steps that share a screen, data, or outcome;
   split where the user could stop and still have something meaningful. Not one unit per
   step, not one unit for the whole journey. **Propose the slicing first** (unit titles +
   the steps each covers) and get the designer's OK before writing the full units — this
   is the one real decision in this procedure.
2. **Fill every section for every unit** from the sources:
   - **Who** — persona and any other actors; permissions only as the model states them.
   - **Why** — the story statement from the steps' How/Why; value in the persona's terms;
     trace to to-be-solved rows, PRBs, and journey steps.
   - **What** — functional summary; in/out of scope, naming the neighbouring unit that
     covers what's out.
   - **How** — concrete flow; screens; only the states that apply; data fields and rules;
     business rules; technical delights.
   - **Acceptance criteria** — Given/When/Then, each with a stable id
     `AC-<unit-id>.<n>` so test and planning agents can reference it. At least one happy
     path, one per relevant state, one per folded-in edge case, one per resolved PRB, and
     NFRs only when the model states them.
   - **Test cases** — for every acceptance criterion, one or more cases in the test case
     file, id `TC-<unit-id>.<n><letter>` (`TC-U-J3-2.1a` tests `AC-U-J3-2.1`). Write a case
     per meaningfully different input or path the AC covers — usually one, more when the AC
     spans several states, data boundaries, or roles. Each case: what it tests (the AC and
     the state, edge case, PRB, or NFR it covers), preconditions (persona and what's already
     true), numbered user steps, made-up test data (never real or client data), the expected
     result as the user sees it, and the `BR-<n>` it checks with the expected value. Behaviour
     only: no selectors, API calls, or code — developers decide how to test it and add
     their own technical cases. NFR cases only where the AC is an NFR the model states.
   - **Build notes** — dependencies between units, prototype/design links, the files and
     components to build from, what's left to wire, accepted differences from the design,
     patterns, open questions, assumptions. An accepted difference is there so a developer
     doesn't "fix" a deliberate choice; list only ones a developer could trip over.
   - **Start here** — fill it last, from the units: build order from Depends on, ready and
     blocked from Readiness, how to run the prototype from the design record.
3. **Honesty.** A field the model doesn't answer is written `needs decision` and added to
   Open questions — never filled with a plausible guess. That includes test data and
   expected results: an amount, message, or limit the model doesn't state is
   `needs decision` in the case too. No estimates, story points,
   technical design, APIs, or data models: those belong to the downstream agents. **Left to
   wire** says what the prototype fakes, not how to build it.
4. **Readiness.** A unit is `ready` only when it has no `needs decision` field, no
   unresolved `needs decision` edge case, and at least one to-be-solved trace. Otherwise
   `not-ready`, with the reason on the unit. A unit is also `not-ready` when any of its
   acceptance criteria has no test case, or one of its cases has a `needs decision` field.
   Count the `needs decision` fields in each unit
   before setting this. There's no "ready to start" or "ready except for": any such field
   makes the unit `not-ready`, and it goes under **Blocked** in Start here with what blocks
   it. **Left to wire** only names an integration; it never stands in for a format, limit,
   message, or behaviour the model doesn't state. Those stay `needs decision`. Never drop the
   marker to make a unit ready: a hidden gap is worse than a blocked unit.
5. **Coverage check** before presenting: every journey step is in exactly one unit (or the
   designer says why not); every `handled`/`open` edge case and every in-scope PRB for this
   journey appears in an AC; every AC has at least one test case and every case points to
   an AC that exists. Report gaps in the Summary of each file.
6. **Structure check** before presenting: compare the draft against the template —
   frontmatter keys (`ready_units` filled), Start here filled and matching the units, Unit
   index present and matching the units, no `ready` unit containing `needs decision`,
   every unit has its Readiness line and all six headings with the States and Data tables.
   The test case file: frontmatter (`cases` filled), Case index matching the units and
   their Ready column matching the Units file, every case with all its fields. Fix any miss.
7. Present the **whole draft** at once — the Units, then their test cases (assembly from
   confirmed sources, not fresh decisions). The designer confirms both together, or names
   unit ids to redo; redoing a unit redoes its cases. Save both files on the same yes, both
   `status: approved`.

## Output
`uxos/requirements/<journey-id>.md` from `${CLAUDE_PLUGIN_ROOT}/templates/requirements.md` and
`uxos/test-cases/<journey-id>.md` from `${CLAUDE_PLUGIN_ROOT}/templates/test-cases.md`. Unit ids are
`U-J<n>-<k>` — unique across the project, stable across re-runs (keep an existing id when a
unit survives a re-slice; don't renumber). Case ids follow their AC and are just as stable:
keep a case's id when it survives a re-run. Then run `next-steps`.
