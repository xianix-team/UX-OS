# Spec: checkpoints under the 10 heuristics in the UX Matrix

Status: **proposed**, not built.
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

uxos gets a checklist of about 50 checkpoints, 4 to 6 under each of the 10 heuristics, with
ids like `HEU-3.4`. `ux-matrix` walks every checkpoint on every phase it can reach and gives
each a result: pass, issue, n/a, or not evaluable. Issues become findings as today, tagged
with the checkpoint. The matrix shows a coverage table (heuristics × phases, with counts) and
the issues; the full results go in an appendix. The problems register types problems by
checkpoint, so "undo is missing on four screens" shows up as one pattern with one fix.

## The checklist

A new file, `method/templates/heuristics.md` (built into `plugin/templates/` like the other
templates), holds the checkpoints. They're written in our own words. The 10 heuristics are
Jakob Nielsen's, and the base questions come from the Nielsen Norman Group *Heuristic
Evaluation Workbook*; the file credits both and links nngroup.com. Where a checkpoint only
applies on some platforms or products, it says so.

### 1. Visibility of system status
| Id | Checkpoint |
|---|---|
| HEU-1.1 | The screen shows what state things are in: selected, saved, active, empty, loading, offline |
| HEU-1.2 | Every action gets visible feedback straight away (within about a second) |
| HEU-1.3 | Anything slower shows progress or what's happening, and how long if it's known |
| HEU-1.4 | Users can tell where they are: the current section is marked, and multi-step flows show the step |
| HEU-1.5 | Results that matter are confirmed (sent, paid, deleted), and changes made by the system or other people are signalled |

### 2. Match between the system and the real world
| Id | Checkpoint |
|---|---|
| HEU-2.1 | Words are the users' words: no internal jargon, codes or system terms |
| HEU-2.2 | Icons, metaphors and controls follow conventions users know from the real world |
| HEU-2.3 | Information comes in the order users expect for their task |
| HEU-2.4 | Dates, money, units and names are in the user's local and domain formats |
| HEU-2.5 | Things are organised the way users think about the task, not the way the system is built |

### 3. User control and freedom
| Id | Checkpoint |
|---|---|
| HEU-3.1 | Users can go back a step without losing what they entered |
| HEU-3.2 | A way out (cancel, close, back) is easy to find on every step, dialogs included |
| HEU-3.3 | An action in progress can be cancelled |
| HEU-3.4 | Destructive or significant actions can be undone, or reversed within a grace period |
| HEU-3.5 | Users can leave a flow and come back to where they were; drafts are kept |

### 4. Consistency and standards
| Id | Checkpoint |
|---|---|
| HEU-4.1 | The same thing has the same name everywhere |
| HEU-4.2 | Things that look the same behave the same: buttons, links and states across screens |
| HEU-4.3 | Recurring elements stay in the same place: the main action, navigation, help |
| HEU-4.4 | Platform conventions are followed (web, iOS, Android, desktop): controls, gestures, navigation. *Platform-specific* |
| HEU-4.5 | The domain's familiar conventions are followed (e.g. basket and checkout, calendars) |
| HEU-4.6 | Screens match the product's own patterns and design system (`patterns.md`) |

### 5. Error prevention
| Id | Checkpoint |
|---|---|
| HEU-5.1 | Constraints prevent slips: impossible options disabled, pickers instead of free text, formats guided |
| HEU-5.2 | Sensible defaults and suggestions reduce mistakes |
| HEU-5.3 | Risky or irreversible actions ask for confirmation and say exactly what will happen |
| HEU-5.4 | Input is checked as it's entered, not only after submitting |
| HEU-5.5 | Options that are easy to confuse aren't next to each other or look-alikes; destructive actions stand apart |
| HEU-5.6 | Users are warned before leaving with unsaved changes |

### 6. Recognition rather than recall
| Id | Checkpoint |
|---|---|
| HEU-6.1 | Options and actions are visible, or easy to reveal; nothing must be remembered to find them |
| HEU-6.2 | Information needed on a step is shown on that step, not left on an earlier screen |
| HEU-6.3 | Field labels stay visible while typing (not placeholder-only); instructions are there when needed |
| HEU-6.4 | Recent items, history and suggestions let users pick rather than retype |
| HEU-6.5 | Explanations are offered in context, next to where they're needed |

### 7. Flexibility and efficiency of use
| Id | Checkpoint |
|---|---|
| HEU-7.1 | Frequent users have accelerators: keyboard shortcuts (web, desktop), gestures (mobile), bulk actions. *Platform-specific* |
| HEU-7.2 | Frequent tasks take few steps |
| HEU-7.3 | Users can tailor what they use often: saved filters, favourites, remembered choices |
| HEU-7.4 | Important things can be reached more than one way (navigation, search, links) |
| HEU-7.5 | Accelerators stay out of beginners' way but can be discovered |

### 8. Aesthetic and minimalist design
| Id | Checkpoint |
|---|---|
| HEU-8.1 | Each screen focuses on what the task needs; rarely needed information is out of the way |
| HEU-8.2 | The visual hierarchy makes the most important thing stand out first; the main action is clear |
| HEU-8.3 | No decorative or repeated elements compete for attention |
| HEU-8.4 | Text is short and easy to scan |
| HEU-8.5 | Grouping and spacing make the structure clear |

### 9. Help users recognise, diagnose and recover from errors
| Id | Checkpoint |
|---|---|
| HEU-9.1 | Error messages are in plain language: no codes or technical text |
| HEU-9.2 | They say exactly what went wrong and where (next to the field) |
| HEU-9.3 | They suggest a fix or a way forward, one step if possible |
| HEU-9.4 | Errors are easy to notice and don't rely on colour alone |
| HEU-9.5 | What the user entered is kept after an error; they don't start over |

### 10. Help and documentation
| Id | Checkpoint |
|---|---|
| HEU-10.1 | Help is available in context, at the moment it's needed |
| HEU-10.2 | Help is easy to find and to search |
| HEU-10.3 | Help is about tasks: concrete steps for what the user is trying to do |
| HEU-10.4 | Empty states and first use explain what to do first |
| HEU-10.5 | There's a way to reach a person when self-help isn't enough. *Where the product offers support* |

52 checkpoints. Ids never change once released: a checkpoint that's dropped later is marked
`retired`, never renumbered, so older matrices and problems still point at the right thing.

## How `ux-matrix` uses it

For each phase it can reach:

1. Read the checklist (it's the contract, like a template; stop if it can't be read).
2. Walk **every** checkpoint and give it one result:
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

One finding can name more than one checkpoint when one problem fails several
(`HEU-3.4, HEU-5.3`). One checkpoint failing on several phases gives one finding per phase,
so each stays pinned to where it happens.

## What the matrix file shows

The `ux-matrix` template gets two new parts. The grid and the findings stay as they are.

**Heuristic coverage**, after the grid: heuristics down, phases across, counts in each cell.

| Heuristic | P1 Browse | P2 Open task | P3 Assign | P4 Confirm |
|---|---|---|---|---|
| 1 Visibility of status | 4 pass · 1 issue | 5 pass | 3 pass · 2 n.e. | ⚠ not evaluable |
| 3 User control | 3 pass · 2 n/a | 4 pass · 1 issue | … | |
| … | | | | |
| **Checked** | 46 of 52 | … | | |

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
"This matrix was made before the checkpoint list. Re-check it against the 52 checkpoints?"
Re-checking keeps the existing findings (adding their checkpoint ids) and adds any new
ones, shown before saving like any other change.

## Cost

About 50 checks per phase, so a matrix takes longer to produce. The file stays readable
because only the coverage table and the issues are in the main part. For a journey with
seven phases, uxos may do the phases one at a time and show progress, rather than all at
once.

## Changes to make

- `method/templates/heuristics.md` (new): the checklist above, with the credit and the
  platform notes.
- `method/procedures/ux-matrix.md`: walk every checkpoint; the four results; platform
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
  planted problems, e.g. delete with no undo or confirmation, an error message with a code,
  a placeholder-only field) so the matrix has something real to check:
  - the matrix has a coverage table covering all 10 heuristics;
  - the planted problems are found and tagged with the right checkpoints (`HEU-3.4`,
    `HEU-9.1`, `HEU-6.3`);
  - states that weren't shown (e.g. slow loading) are `not evaluable`, not `pass`.

## Not in scope

- Project checkpoints (a team's own additions: accessibility basics, domain rules). Later;
  the ids and file layout leave room for them (`P-<n>`).
- Changing severity rules. Severity stays as it is.
- A full accessibility audit (WCAG). Some checkpoints touch it (9.4, 6.3); a proper
  accessibility pass is a separate piece of work.

## Open questions

1. **The list itself.** Are there checkpoints you'd add, drop or reword before it's
   released? After release, ids are fixed.
2. **Older matrices.** The spec offers a re-check when an older matrix is next updated.
   Is that enough, or should `/uxos:status` also list matrices without a coverage table?
