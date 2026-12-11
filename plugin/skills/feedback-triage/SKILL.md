---
name: feedback-triage
description: Triage a batch of user feedback (reviews, support tickets, survey or NPS comments, any format) against the uxos model. Removes personal data, splits it into single points, checks each against the blueprint, journeys, problems, to-be-solved, ideas, business rules and earlier feedback, and proposes a verdict with the reason. The user approves or changes each verdict, and approved items are queued in the model, never started. Keeps a running register across batches.
---

# feedback-triage

Goal: feedback comes in regularly. Each point gets an honest verdict grounded in what the
model already knows, and the ones the user approves join the model's existing queues with
their source attached, so nobody has to re-read the pile and nothing is built straight from
a comment.

**Templates are the contract.** Read `${CLAUDE_PLUGIN_ROOT}/templates/feedback-triage.md`,
`${CLAUDE_PLUGIN_ROOT}/templates/feedback-register.md` and `${CLAUDE_PLUGIN_ROOT}/templates/feedback-bugs.md` before writing, and
keep their frontmatter keys and headings exactly. If a template can't be read, stop and say
so.

**Feedback is evidence, not a decision.** A hundred requests raise a count and a priority
suggestion. They never approve anything, start anything, or change approved work.

**Never invent feedback.** Never write, predict or fill in what users said, and never
"round out" a theme with made-up points. Only what is in the batch.

## How it starts
- `/uxos:feedback <file, folder, or pasted text>`.
- Someone hands over feedback in plain words ("here's some user feedback", "analyse these
  reviews", "support tickets", "NPS comments"). Go straight to intake.
- `import-artifacts` met a file that reads like user feedback and the user chose "triage".
- With nothing given: if a batch in `uxos/feedback/` has `status: draft` (its verdict gate
  isn't finished), offer to carry on with it; otherwise ask for the feedback.

Prerequisite: a `uxos/` model. Without one, say so and suggest `/uxos:init`. The richer the
model, the better the verdicts; with only a product context, say that most verdicts will be
`unsure` and carry on if they want to.

## Step 1 — Intake

1. **Source.** Ask for it in a few words ("app store reviews", "support inbox", "NPS survey,
   Q4") and the date range if the file doesn't show it. The batch folder is
   `uxos/feedback/<date>-<source-slug>/`.
2. **Personal data first.** Before anything is written under `uxos/`:
   - raw files stay **outside `uxos/`**, or in `uxos/feedback/raw/` only if it's
     git-ignored. If a raw file is inside `uxos/` and not ignored, warn, and offer to add
     `uxos/feedback/raw/` to `.gitignore` (add it only on a yes);
   - names, emails, phone numbers, account, order or ticket ids, addresses and employers
     are replaced: each person becomes a code `U1`, `U2`… for this batch. Ticket ids that
     the team needs to look things up are kept only if the user says so;
   - the cleaned copy is what goes into `uxos/sources/feedback/<batch>.<ext>`, listed in
     `sources/INDEX.md` as `feedback batch`. The raw file is never copied there.
3. **Columns, confirmed.** For a table, say which column you take as the feedback text,
   date, user type or group, channel, and rating, and confirm. Keep any other column as is.
   Don't guess a column you can't place; ask.
4. **Split into single points.** One message asking for three things becomes three points.
   Each point keeps the user's **exact words** for its part (trimmed, never reworded) and
   the user code. Show where you split.
5. **Number them.** `FB-<n>`, continuing from the highest id in
   `uxos/feedback/register.md` (start at `FB-1` if there's none), so ids are unique across
   batches.
6. **Volume.** Up to about 50 points: triage them one by one. More than that: first group
   them into themes, show each theme with its count and two or three example quotes, and
   triage theme by theme. Every point still gets its own id and verdict.

Show the intake summary (source, dates, how many messages, how many points, what was
removed as personal data, the column mapping) and confirm before matching.

## Step 2 — Match (read only)

For each point, find what it touches. Write nothing in this step.

| Read | To answer |
|---|---|
| `blueprint.md`, `journeys/`, `screen-specs/` | does the thing exist? which journey and step? |
| `problems.md` | is it a known problem? |
| `to-be-solved.md` | already queued? decided `no` or `defer`, and when? |
| `business-rules.md` | does a rule block it? |
| `requirements/` | what should the built product do here? (for bugs) |
| `user-groups.md`, `personas/` | who is this user? is their group in scope or excluded? |
| `uxos/rough-ideas/` | is there an open idea about it? read only |
| `feedback/register.md` | reported before? how many times? |

Ignore entries flagged `idea:` everywhere except to say "matches the open idea `<name>`".
Feedback never changes an idea.

## Step 3 — Verdicts

Give each point one proposed verdict, a one-line reason naming what it matched (file and
id), and a confidence: `clear`, `likely` or `unsure`.

| Verdict | When |
|---|---|
| `new-feature` | nothing in the blueprint does it, and nothing blocks it |
| `improvement` | an existing journey, screen or wording falls short |
| `already-known` | it matches an existing problem, to-be-solved item, or open idea |
| `already-exists` | the product already does what they ask; they didn't find or understand it |
| `bug` | the product doesn't do what its journey, screen spec or Unit says it should |
| `against-decision` | it asks for something decided `no` in to-be-solved, or a business rule blocks it |
| `not-for-us` | off-topic, a pure pricing or policy complaint outside the product, praise only, or from a user group out of scope |
| `unclear` | you can't tell what they mean |

Rules:
- **Check `already-exists` before `new-feature` or `not-for-us`.** A request for something
  the product has is a signal about the product (findability, wording), not noise.
- **`bug` needs a source to compare against.** Name the journey step, screen spec state, or
  Unit AC that says what should happen. Without one, it's `improvement` or `unclear`.
- **Praise is kept**, as `not-for-us` with reason "praise", attached to the journey it's
  about. It's evidence that something works.
- **`against-decision` shows the decision**: which row, what was decided, and the date.
- **`unsure` is fine.** Say what would settle it. Don't push a point into a verdict to look
  decisive.

## Step 4 — Group and order

- Group points that mean the same thing into one entry, with all their `FB` ids and the
  count. Show the grouping; the user can split a group.
- Order by verdict (`new-feature`, `improvement`, `already-known`, `already-exists`, `bug`,
  `against-decision`, `unclear`, `not-for-us`), then by count, then by how central the
  journey step is.
- For each `improvement` and `already-exists`, propose a severity with the problems
  register's rubric, marked `estimated from feedback`.

## Step 5 — The verdict gate

Show the triage: one row per entry with the verdict, reason, confidence, count, and a short
quote. The user can **accept**, **change the verdict**, **split**, **merge**, or **skip for
now** for each entry, and bulk-accept a whole verdict ("accept all not-for-us"). Answering
these is not approval to save.

When they've been through it, show the batch file `feedback/<batch>/triage.md` and save it
on a yes, then the new `register.md` rows (as what changes) and save on a yes. Skipped
entries stay `open` in the register and the batch stays `status: draft` until they're
settled.

## Step 6 — Queue the approved items

Show every change to existing model files as a list of what changes, and save only on a yes.
Start nothing.

| Approved verdict | What's written |
|---|---|
| `new-feature` | a to-be-solved row: decision `needs-verification`, `response_type: new-feature`, `driver: user-feedback`, source `FB-<ids>` (count). Or, if the user says so now, start the `idea` procedure with the feedback's words as the idea's words, and write no row |
| `improvement`, brownfield | a `problems.md` row in its severity table: location = the journey step, evidence `User-reported`, source `FB-<ids>` (count), recommended direction as usual. It goes through `problem-discussion` and the to-be-solved gate like any other problem |
| `improvement`, greenfield | a to-be-solved row under the theme it fits, decision `needs-verification`, `driver: user-feedback` |
| `already-known` | add the `FB` ids and the new count to the existing row's source; nothing else changes |
| `already-exists` | as `improvement`, described as a findability or wording problem |
| `bug` | a row in `feedback/bugs.md` |
| `against-decision`, kept | register only |
| `against-decision`, reopened | the to-be-solved row goes back to `needs-verification`, with the new `FB` ids and its old decision and date kept beside it |
| `not-for-us` | register only, with the reason |
| `unclear` | register (`open`) and the batch's follow-up list |
| matches an open idea | on a yes, a line in that idea's log: "feedback FB-<ids> matches this idea". Nothing else |

New to-be-solved rows are **candidates**: the user decides them at the normal G2 gate. A
new `problems.md` row with no matrix behind it is fine; its source is the feedback.

Set each register row's `Went to` and `State: queued` (or `closed` / `open`), and the batch
to `status: approved` once no entry is skipped.

## The register

`uxos/feedback/register.md` holds every point ever received. `State`:
- `queued`: in the model, not started;
- `in progress`: its to-be-solved item has been decided `yes`;
- `done`: its item is built (set by `code-sync`);
- `closed`: `not-for-us`, a kept decision, or a to-be-solved `no`;
- `open`: `unclear` or skipped, waiting.

Update states when you notice them (a later batch, `next-steps`), always shown first.

## Rules
- Nothing under `uxos/` is written before the user has seen it and said yes.
- Never reword what users said, and never keep their personal data in `uxos/`.
- Only the main conversation writes. A helper may read and group a large batch, never write.
- Never start a procedure from feedback, and never change approved work directly. Approved
  items wait in the model until the user picks them up.
- Run `next-steps` on exit.
