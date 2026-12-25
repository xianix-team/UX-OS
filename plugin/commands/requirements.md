---
description: Write a journey up as development Units — Who / Why / What / How with Given-When-Then acceptance criteria — plus a test case for every criterion; together the single handoff to engineering, QA, and AI-DLC agents.
argument-hint: "<journey id>"
---

Write the development Units and their test cases for journey `$ARGUMENTS`.

## Steps

0. Run the `code-sync` skill in **check** mode — silent unless the repo has new commits
   since the last sync; then it offers to sync first.

1. Read `uxos/journeys/<id>*.md`. If the journey is in `uxos/rough-ideas/` instead, it's an
   undecided idea: write nothing, and say Units come after going ahead with it, which is
   done with `/uxos:idea` (decide). Don't suggest editing the idea record or moving files by
   hand. If it doesn't exist at all, tell the designer to run `/uxos:journeys` or
   `/uxos:journey-design` first.

2. Check the other sources and say which are missing: `screen-specs/<id>.md` (offer
   `/uxos:screen-spec`), `edge-cases/<id>.md` (offer `/uxos:edge-cases`). Both are
   non-blocking; missing ones are noted on the units and lower readiness.

3. Run the `requirements-drafting` skill:
   - Propose the slicing (unit titles + steps each covers) and wait for the designer's OK.
   - Then draft every unit in full, with the test cases for each of its acceptance
     criteria, and present both files at once; take corrections by unit id. They're
     approved together: one yes saves both.

4. Before presenting and before writing, check the draft:
   - **Readiness:** go through each unit. Any `needs decision` in it means `Readiness:
     not-ready`, whatever the reason, and the unit goes under **Blocked** in Start here with
     what blocks it. Update `ready_units`, the Unit index, and the Summary to match. Saying
     "ready to start" or "non-blocking" about a unit with one of these is wrong.
   - **Gaps stay visible:** never drop a `needs decision` to make a unit ready. Before setting
     readiness, check every Data row, state message, and rule against its source. A format,
     limit, message, or behaviour the model doesn't state is `needs decision` and is listed
     under Open questions, not `—`, not "see Left to wire", and not a plausible statement such
     as "validated by the payment provider". Left to wire only names the integration.
   - **Design system line:** read `uxos/design-records/design-system.md` and `code-library.md`
     if they exist, and state where the library lives. Say "no code library yet" only if they
     don't record one.
   - **Start here** has only the template's lines; other notes go in the Summary.
   - **Developers:** the design record appears only under Sources.
   - **Test cases:** every acceptance criterion has at least one case and every case names
     an AC that exists. A missing case, or a case with `needs decision` in its test data or
     expected result, makes its unit `not-ready`. Test data is made up, never real or client
     data. Behaviour only: no selectors, API calls, or code.

5. Write `uxos/requirements/<id>.md` and `uxos/test-cases/<id>.md`, both `status: approved`.

6. Run the `next-steps` skill and present its block.

Templates: `${CLAUDE_PLUGIN_ROOT}/templates/requirements.md`, `${CLAUDE_PLUGIN_ROOT}/templates/test-cases.md`.
