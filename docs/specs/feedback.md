# Spec: `/uxos:feedback` — triage user feedback against the model

Status: **built** on this branch (see CHANGELOG, Unreleased).
Branch: `spec/feedback-triage`.

## Why

A client collects user feedback and wants to run it through uxos. Some of it asks for new
features, some for improvements, and some is irrelevant. They want uxos to read it, give a
verdict on each point, and, for whatever they approve, carry on with the normal uxos process.

Sorting feedback into categories is easy anywhere. What uxos adds is the model: it can check
each point against the blueprint, journeys, problems, to-be-solved, ideas and business rules.
That turns "a new feature request" into "this already exists, they couldn't find it", or
"you decided against this on 3 October".

Feedback arrives regularly, so uxos has to remember what it has already seen. Approved items
are **queued** in the model, not started straight away.

## The idea in one paragraph

`/uxos:feedback` takes a batch of feedback in any format, keeps the original untouched,
removes personal data, splits it into single points (`FB-<n>`), matches each point against
the model and the earlier feedback, and proposes a verdict with the reason. Repeats are
grouped and counted. The user approves or changes each verdict. Approved items go into the
model's existing queues (the problems register, to-be-solved, a feature mapping or an idea)
with their `FB` ids, and wait there like any other work. A running register keeps every point
ever received and what happened to it, so the next batch can say "already reported, now 14
times".

## How it starts

1. **The command.** `/uxos:feedback <file, folder, or pasted text>`. With nothing after it,
   ask for the feedback, or offer to carry on with a batch whose verdict gate isn't finished.
2. **Plain words.** No command needed when someone hands over feedback: "here's some user
   feedback", "analyse these reviews", "we got these support tickets", "NPS comments from
   Q4". A line in the hook (`skill-first.sh`) and the orchestration routing table send these
   to `feedback-triage`, the same way "what if…" starts an idea.
3. **A file that looks like feedback.** When `/uxos:import` (or any step that is handed a
   document) meets a file that reads like user feedback (many short comments from different
   people, ratings, review or ticket text), ask once before classifying it:

   > This looks like user feedback (about 120 comments). Triage it against the model, or
   > keep it as a reference document?

   Triage runs `feedback-triage` on it; reference imports it as today. Without this,
   feedback would be filed as an ordinary source and never looked at. Ask once per file.
4. **Reminders.** `/uxos:status` shows a feedback line: batches so far, points queued, unclear
   points waiting. `next-steps` mentions open unclear points and queued items not yet picked
   up. It never asks whether there is new feedback: uxos can't know until it's given some.


```
uxos/feedback/
  register.md                     every FB point ever received, its verdict, where it went
  <date>-<source>/triage.md       one batch: intake, verdicts, decisions
  bugs.md                         bugs for developers (not design work)
```

Raw files (with names and contact details) stay **outside `uxos/`**, or in
`uxos/feedback/raw/` only if it's git-ignored. Same rule as `user-validation`: offer to add
the `.gitignore` line, add it only on a yes. The cleaned copy goes to `uxos/sources/` and is
listed in `sources/INDEX.md`.

## The flow

### 1. Intake

1. **Take the file or text.** Any format: md, doc, pdf, csv, a spreadsheet export, pasted
   text, or a folder of them. Ask for the source in a few words (e.g. "app store reviews",
   "support inbox", "NPS survey, Q4") and the date range if it isn't in the file.
2. **Read the columns, don't guess them.** For a table, show which column uxos thinks is the
   feedback text, the date, the user type, the channel, the rating, and confirm. Columns it
   can't place are kept as-is.
3. **Remove personal data** before anything is written under `uxos/`: names, emails, phone
   numbers, account or order ids, addresses, employers. People become codes (`U1`, `U2`…)
   per batch. If a raw file is already inside `uxos/` and not git-ignored, warn first.
4. **Split into single points.** One message with three requests becomes `FB-41`, `FB-42`,
   `FB-43`, each with the same user code and the exact words of its part. Show the splits.
   Never reword the text; the verdict sits beside it, not instead of it.
5. **Volume.** Up to about 50 points: go through them one by one. More than that: group
   them into themes first, show the themes with counts and two or three example quotes each,
   and triage theme by theme. Every point still gets an id and a verdict in the batch file.

The batch's numbering continues from `register.md`, so ids are unique across batches.

### 2. Match against the model and earlier feedback

For each point, find what it touches, reading only (nothing is written in this step):

- `blueprint.md` nodes and `journeys/` steps: does the thing exist? Which journey?
- `problems.md`: is it a known problem?
- `to-be-solved.md`: is it already queued, or was it decided `no` / `defer`?
- `uxos/rough-ideas/`: is there an open idea about it? (Read only, never changed.)
- `business-rules.md`: does a rule block it?
- `requirements/`: what should the built product do here?
- `user-groups.md` and `personas/`: who is this user, and is their group in scope?
- `feedback/register.md`: has it been reported before?

Ideas are read here, which is the one exception to "nothing reads ideas": the verdict may say
"matches the open idea X". Feedback never changes an idea; it can only be noted in the
idea's log on a yes.

### 3. Verdicts

Each point gets one proposed verdict, a one-line reason that names what it matched, and a
confidence (`clear` / `likely` / `unsure`):

| Verdict | Means | Where it goes if approved |
|---|---|---|
| **New feature** | not in the blueprint, and not blocked | brownfield: queued for `new-feature-mapping`; greenfield: a to-be-solved row. Or "try it as an idea first" |
| **Improvement** | an existing journey or screen falls short | brownfield: a row in `problems.md`; greenfield: a to-be-solved row |
| **Already known** | matches an existing problem, to-be-solved item or open idea | no new item; the `FB` ids and count are added to that item as evidence |
| **Already exists** | the thing they ask for is there; they didn't find it or didn't understand it | an improvement (findability or wording), not dismissed |
| **Bug** | the product doesn't do what its journey, screen spec or Units say | `feedback/bugs.md` for developers. Not design work |
| **Goes against a decision** | something decided `no`, or blocked by a business rule | shows the earlier decision and its date; the user chooses: keep the decision, or reopen it through the normal to-be-solved gate |
| **Not for us** | about something else (pricing complaint, praise only, off-topic), or from a user group out of scope | recorded with the reason, never deleted |
| **Unclear** | can't tell what they mean | a follow-up question in the batch file; it stays open until answered or closed |

Rules for verdicts:
- **"Already exists" before "Not for us" or "New feature".** A request for something the
  product has is a signal about the product, not noise.
- **Bug only with a source to compare against.** Without a journey, screen spec or Unit
  saying what should happen, it's `Unclear` or `Improvement`, with the reason.
- **Praise is kept.** "Not for us" with reason "praise", and it counts as evidence that
  something works, attached to the journey it's about.
- **Feedback is evidence, not a decision.** A hundred requests don't make something
  approved. They raise the count and the priority suggestion; the user decides.

### 4. Group and order

- Points with the same meaning are grouped under one entry with all their `FB` ids and a
  count. Show the grouping; the user can split a group.
- Order the triage by verdict (new features, improvements, already known, already exists,
  bugs, against a decision, unclear, not for us), and inside each by count, then by the
  severity of the journey step it touches.
- For each **Improvement**, propose a severity using the problems register's rubric. Mark it
  `estimated from feedback`.

### 5. The verdict gate

Show the triage. The user goes through it and, for each entry, can **accept**, **change the
verdict**, **split**, **merge** or **skip for now**. Bulk actions are allowed for the obvious
ones ("accept all 'Not for us'", "accept all 'Already known'"). Nothing is written until the
user confirms the whole batch, then:

- `feedback/<date>-<source>/triage.md` is shown and saved on a yes;
- `register.md` gets one row per point, shown as what changes and saved on a yes.

### 6. Queue the approved items

Shown as a list of changes to existing files, saved only on a yes. Nothing is started.

| Approved verdict | What's written |
|---|---|
| New feature, brownfield | a row in to-be-solved with `response_type: new-feature`, `driver: user-feedback` and the `FB` ids; `new-feature-mapping` is suggested by `next-steps` |
| New feature, greenfield | a to-be-solved row, same fields |
| New feature, as an idea | nothing in the model; the `idea` procedure starts only if the user says so now, with the feedback's words as the idea's words |
| Improvement, brownfield | a `problems.md` row: evidence `User-reported`, source `FB-<ids>` (count), severity `estimated from feedback`. It goes through `problem-discussion` and the to-be-solved gate like any other problem |
| Improvement, greenfield | a to-be-solved row under the theme it fits |
| Already known | the `FB` ids and new count added to the existing row's source; nothing else changes |
| Already exists | an Improvement (findability / wording), as above |
| Bug | a row in `bugs.md`: what the user said, what the spec says should happen, the journey and Unit ids |
| Goes against a decision, reopened | the to-be-solved row goes back to `needs-verification` with the new `FB` ids; its old decision and date are kept beside it |
| Not for us | only in the register, with the reason |
| Unclear | only in the register and the batch's follow-up list |

New to-be-solved rows are **candidates**: decision `needs-verification` until the user
decides them at the normal G2 gate. Approving a verdict says "this belongs in the queue",
not "build it".

Then `next-steps` runs and suggests what to pick up first, e.g. "3 new improvements in
problems.md, run problem-discussion", "1 new feature queued, run /uxos:feature-mapping".

## The register

`uxos/feedback/register.md`, one row per point, kept across batches:

| FB | Batch | User | Said (short) | Verdict | Went to | State |
|---|---|---|---|---|---|---|
| FB-42 | 2026-12-10-app-store | U7 | can't find where to change dates | Already exists | PRB-31 | queued |

`State`: `queued` (in the model, not started), `in progress` (its item is past G2), `done`
(its item is built, set by `code-sync`), `closed` (not for us, or the decision was kept),
`open` (unclear, waiting).

The register is what lets the next batch say "already reported 14 times since October", and
lets the client tell a user "your feedback became this journey".

## Traceability

- `FB` ids travel with the item: problems row source, to-be-solved row, feature mapping
  `source_problem`, then the journey's `source_driver`. Nothing new is needed past that:
  existing links carry it to Units.
- `driver: user-feedback` is a new driver value for to-be-solved rows (beside
  `stakeholder-unvalidated` and the others).
- `User-reported` is a new evidence label in the problems register. It sits between
  `Observed` and `Assumption`: real users said it, but nobody watched it happen. It counts
  as evidence-backed (qualitative, self-reported) for severity, and `user-validation` can
  pick it up as a bet to check.

## What it never does

- Start building. Approved items are queued; the normal procedures run when the user picks
  them up.
- Change approved work directly. A point that would change an approved journey becomes a
  problem or a to-be-solved candidate, which goes through the normal gates (and the
  "change it now, or try it as an idea first?" question when someone acts on it).
- Rewrite what users said, or keep their names in `uxos/`.
- Simulate users or invent feedback to fill a theme.
- Change an idea, or treat an idea as real.

## Who it's for

The client's product owner or designer, whoever is set as `user_role`. Verdicts and reasons
are in plain words; ids are shown but not required to follow along.

## Changes to make

- `method/procedures/feedback-triage.md` (new) and `plugin/commands/feedback.md` (new).
- `method/templates/feedback-triage.md` (new): one batch.
- `method/templates/feedback-register.md` (new) and `method/templates/feedback-bugs.md` (new).
- `method/templates/SCHEMA.md`: `feedback-triage`, `feedback-register`, `feedback-bugs`
  artifacts; `FB-<n>` ids; `driver: user-feedback`; the `User-reported` evidence label.
- `method/templates/problems.md`: `User-reported` in the Evidence legend; source may be
  `FB-<ids>` instead of a matrix cell.
- `method/templates/to-be-solved.md`: `user-feedback` driver; `FB-<ids>` allowed as source.
- `method/orchestration.md`: routing row ("user feedback, reviews, support tickets, NPS
  comments" → `feedback-triage`); the data handling rule shared with `user-validation`.
- `plugin/hooks/skill-first.sh`: a line sending feedback handed over in plain words to the
  feedback skill.
- `import-artifacts` and `plugin/commands/import.md`: the "triage it, or keep it as a
  reference?" question for files that read like user feedback.
- `next-steps` and `/uxos:status`: a feedback line (batches, queued, open unclear points).
- `code-sync`: when an item with `FB` ids is built, set those register rows to `done`.
- `user-validation`: may offer `User-reported` problems as bets.
- `idea`: note in its log when feedback matched it (on a yes).
- `scripts/check.sh`: nothing new expected.
- `tests/smoke.py`, with a new made-up fixture `brownfield-with-feedback` (a small model
  plus a feedback csv with fake names and emails):
  - feedback handed over in plain words starts triage without the command;
  - `/uxos:import` on a feedback file asks "triage or reference" before importing;
  - names and emails never reach `uxos/`;
  - nothing is written before the verdict gate;
  - a request for something that exists is called "Already exists", not "New feature";
  - a point matching an existing problem is "Already known" and adds to its count;
  - approving a new feature queues a to-be-solved candidate and starts nothing.
- README, quick start (new section), CHANGELOG.

## Not in scope

- Pulling feedback straight from tools (Zendesk, Intercom, app stores, Jira). Exports only,
  for now.
- Replying to users.
- Sentiment scores or dashboards. The register can feed one later.
- Sending bugs to Jira or GitHub. `bugs.md` is a plain list developers can copy from.

## Open questions

1. **Volume threshold.** About 50 points before grouping into themes first. Right number?
2. **Feedback format.** We haven't seen the client's format yet. A made-up sample in their
   layout would let us test the column mapping.
3. **Bugs.** A plain `bugs.md` for now. Do they want it in their tracker later?
4. **Who approves.** One person per batch, recorded in the batch file. Do they need more
   than one approver (e.g. a product owner and a designer)?
