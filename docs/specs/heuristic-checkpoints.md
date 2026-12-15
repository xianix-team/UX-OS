# Spec: checkpoints under the 10 heuristics in the UX Matrix

Status: **built** on this branch (see CHANGELOG, Unreleased).
Branch: `spec/heuristic-checkpoints`.

## Why

`ux-matrix` asks for "the 10 Nielsen heuristics" on each phase of a journey and records only
the problems it finds. Two things are weak about that:

- **No proof of coverage.** A heuristic with no finding could mean "checked, fine" or "never
  looked at". Nobody reading the matrix can tell.
- **Findings are too broad to act on.** A problem typed `HEU-3` (user control and freedom)
  could be about a missing back button, a hidden cancel, or no undo. Each needs a different
  fix.

Breaking each heuristic into checkpoints fixes both: every checkpoint gets a result on every
phase, and every finding names the exact checkpoint it fails.

## The idea in one paragraph

uxos gets a checklist of 22 checkpoints, the questions from the Nielsen Norman Group
workbook, with ids like `HEU-3.4`. `ux-matrix` walks every checkpoint on every phase it can reach and gives
each a result: pass, issue, n/a, or not evaluable, then asks "anything else?" under each
heuristic. Issues become findings as today, tagged
with the checkpoint. The matrix shows a coverage table (heuristics × phases, with counts) and
the issues; the full results go in an appendix. The problems register types problems by
checkpoint, so "undo is missing on four screens" shows up as one pattern with one fix.

## The checklist

A new file, `method/templates/heuristics.md` (built into `plugin/templates/` like the other
templates), holds the checkpoints. They are the questions from the Nielsen Norman Group
*Heuristic Evaluation Workbook*, one checkpoint per question, reworded as statements in our
own words (the repo is public). The file credits the workbook and Jakob Nielsen's 10
heuristics and links nngroup.com. Where a checkpoint only applies on some platforms, it says
so.

### 1. Visibility of system status
| Id | Checkpoint |
|---|---|
| HEU-1.1 | The design makes clear what state it is in |
| HEU-1.2 | Feedback comes quickly after each user action |

### 2. Match between the system and the real world
| Id | Checkpoint |
|---|---|
| HEU-2.1 | Users will know the words and terms the design uses |
| HEU-2.2 | Controls follow real-world conventions |

### 3. User control and freedom
| Id | Checkpoint |
|---|---|
| HEU-3.1 | Users can go back a step in a process |
| HEU-3.2 | Ways out are easy to find |
| HEU-3.3 | Users can easily cancel an action |
| HEU-3.4 | Undo and redo are supported |

### 4. Consistency and standards
| Id | Checkpoint |
|---|---|
| HEU-4.1 | The design follows the conventions of its industry and platform |
| HEU-4.2 | Visual treatments are used consistently across the design |

### 5. Error prevention
| Id | Checkpoint |
|---|---|
| HEU-5.1 | Helpful constraints prevent slips |
| HEU-5.2 | Users are warned before risky actions |

### 6. Recognition rather than recall
| Id | Checkpoint |
|---|---|
| HEU-6.1 | Important information stays visible, so users don't have to remember it |
| HEU-6.2 | Help is offered in context |

### 7. Flexibility and efficiency of use
| Id | Checkpoint |
|---|---|
| HEU-7.1 | Accelerators exist for experienced users, such as keyboard shortcuts or touch gestures. *Platform-specific: shortcuts on web and desktop, gestures on touch* |
| HEU-7.2 | Content and features can be personalised or tailored by the user |

### 8. Aesthetic and minimalist design
| Id | Checkpoint |
|---|---|
| HEU-8.1 | The visual design and content focus on the essentials |
| HEU-8.2 | Distracting, unnecessary elements have been removed |

### 9. Help users recognise, diagnose and recover from errors
| Id | Checkpoint |
|---|---|
| HEU-9.1 | Error messages look like errors and are easy to notice |
| HEU-9.2 | Error messages offer a way to fix the problem straight away |

### 10. Help and documentation
| Id | Checkpoint |
|---|---|
| HEU-10.1 | Help documentation is easy to search |
| HEU-10.2 | Help is given in context, at the moment the user needs it |

22 checkpoints. Ids never change once released: a checkpoint dropped later is marked
`retired`, never renumbered, so older matrices and problems still point at the right thing.

### Anything else under the heuristic

The workbook's questions are a starting point, not the whole heuristic. After the
checkpoints for a heuristic, one more question: **"anything else under this heuristic?"**,
judged against the heuristic's own definition (e.g. heuristic 9 also asks for plain language
and no error codes; heuristic 1 also covers knowing where you are). A problem found there is
tagged with the heuristic alone, `HEU-9`. If the same kind of `HEU-<n>`-only problem keeps
coming up across projects, that's the signal to add a checkpoint later.

## How `ux-matrix` uses it

For each phase it can reach:

1. Read the checklist (it's the contract, like a template; stop if it can't be read).
2. Walk **every** checkpoint and give it one result, then ask "anything else under this
   heuristic?" for each of the 10:
   - `pass`: checked, no problem;
   - `issue`: a problem, recorded as a finding;
   - `n/a`: doesn't apply here (undo on a read-only screen; gestures on web). Say why in a
     few words;
   - `not evaluable`: couldn't be checked (behind a login, a state that can't be reached,
     only screenshots of one state). Say what's needed.
3. Platform-specific checkpoints use `product-context.md`'s `platform`. Ones that don't fit
   the platform are `n/a (platform)` without further checking.
4. A `pass` must rest on what was actually seen. If a checkpoint can only be judged from a
   state that wasn't seen (an error, a slow response), it's `not evaluable`, not `pass`.
   No guessing that things are fine.

Findings stay numbered `H1, H2…` and gain the checkpoint:

```
- **H3** (HEU-3.4 Undo) — Deleting a task removes it at once, with no undo or confirmation.
  Sev: **high**. observed
```

A finding from the "anything else" question names only the heuristic: `(HEU-9)`.

One finding can name more than one checkpoint when one problem fails several
(`HEU-3.4, HEU-5.3`). One checkpoint failing on several phases gives one finding per phase,
so each stays pinned to where it happens.

## What the matrix file shows

The `ux-matrix` template gets two new parts. The grid and the findings stay as they are.

**Heuristic coverage**, after the grid: heuristics down, phases across, counts in each cell.

| Heuristic | P1 Browse | P2 Open task | P3 Assign | P4 Confirm |
|---|---|---|---|---|
| 1 Visibility of status | 1 pass · 1 issue | 2 pass | 1 pass · 1 n.e. | ⚠ not evaluable |
| 3 User control | 2 pass · 2 n/a | 3 pass · 1 issue | … | |
| … | | | | |
| **Checked** | 20 of 22 | … | | |

`n.e.` = not evaluable. A phase gated as a whole stays `⚠ not evaluable — needs access`.

**Appendix: all checkpoint results**, at the end of the file: one compact block per phase
listing only the `issue`, `n/a` and `not evaluable` checkpoints with their short reason, and
"all others pass". Long lists of passes add nothing for a reader.

`General issues` gets a coverage line: how many checkpoints were checked overall, and what
would let the `not evaluable` ones be checked (a test account, an error state, a slow
network).

## Downstream

- **`problems-register`:** `type` uses the checkpoint, `HEU-3.4` (`HEU-3` still allowed for
  a problem that's genuinely about the whole heuristic). The **candidate routing** table
  gains a rule: the same checkpoint failing on three or more phases or journeys is offered
  as one cluster, because it usually has one root cause and one fix (often a pattern change).
- **`problems.md` template and `SCHEMA.md`:** the type vocabulary becomes `HEU-<n>.<k>`
  (checkpoint) or `HEU-<n>` (heuristic).
- **`problem-discussion` / `ux-critic`:** the critic also checks the checkpoint fits the
  problem, and merges problems that are the same checkpoint with the same cause.
- **`competitor-analysis`:** keeps its light read against the 10 heuristics. It's a quick
  comparison, not an audit; no change.
- **`plugin/commands/matrix.md`:** mentions the checklist and the coverage table.

## Older matrices

Left as they are. They stay valid; they just have no coverage table. When someone updates
an older matrix (`/uxos:matrix <journey>` on a journey that has one), uxos offers once:
"This matrix was made before the checkpoint list. Re-check it against the 22 checkpoints?"
Re-checking keeps the existing findings (adding their checkpoint ids) and adds any new
ones, shown before saving like any other change.

## Cost

22 checks plus 10 "anything else?" questions per phase, so a matrix takes a little longer
to produce. The file stays readable
because only the coverage table and the issues are in the main part. For a journey with
seven phases, uxos may do the phases one at a time and show progress, rather than all at
once.

## Changes to make

- `method/templates/heuristics.md` (new): the checklist above, with the credit, the
  platform notes, and each heuristic's definition for the "anything else?" question.
- `method/procedures/ux-matrix.md`: walk every checkpoint; the four results; "anything
  else?" per heuristic; platform
  filtering; `pass` only on what was seen; findings tagged with checkpoints; the coverage
  table and appendix; the older-matrix offer.
- `method/templates/ux-matrix.md`: the coverage table, the appendix, the finding format.
- `method/procedures/problems-register.md`, `method/templates/problems.md`,
  `method/templates/SCHEMA.md`: `HEU-<n>.<k>`; the same-checkpoint cluster rule.
- `method/procedures/problem-discussion.md` and the `ux-critic` agent: check the checkpoint
  fits; merge same-checkpoint, same-cause problems.
- `plugin/commands/matrix.md`, README, quick start §4, CHANGELOG.
- `scripts/check.sh`: checkpoint ids in `heuristics.md` are unique and follow `HEU-<n>.<k>`;
  every `HEU-<n>.<k>` mentioned in `method/` exists in the list.
- `tests/smoke.py`, with a small made-up page in a fixture (a local HTML file with a few
  planted problems, e.g. delete with no undo and no warning, an error that gives no way to
  fix it, an error message with a code) so the matrix has something real to check:
  - the matrix has a coverage table covering all 10 heuristics;
  - the planted problems are found and tagged with the right checkpoints (`HEU-3.4`,
    `HEU-5.2`, `HEU-9.2`), and the error code under the heuristic alone (`HEU-9`);
  - states that weren't shown (e.g. slow loading) are `not evaluable`, not `pass`.

## Not in scope

- More checkpoints than the workbook's 22. Later, based on which `HEU-<n>`-only findings
  keep coming up.
- Project checkpoints (a team's own additions: accessibility basics, domain rules). Later;
  the ids and file layout leave room for them (`P-<n>`).
- Changing severity rules. Severity stays as it is.
- A full accessibility audit (WCAG). A separate piece of work.

## Open questions

1. **The wording.** Each checkpoint is one workbook question in our words. Any you'd
   reword before release? After release, ids are fixed.
2. **Older matrices.** The spec offers a re-check when an older matrix is next updated.
   Is that enough, or should `/uxos:status` also list matrices without a coverage table?
