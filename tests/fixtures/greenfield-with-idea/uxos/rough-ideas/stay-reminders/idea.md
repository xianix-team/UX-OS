---
artifact: idea
project: cabinly
name: stay-reminders
started_by: designer
started_at: 2026-11-20
state: exploring
mode: auto
base_commit: none
status: draft
---

# Idea — stay-reminders

## 1. The idea, in their words
> what if the group got a reminder a few days before the stay with the door code and what to bring

**Understood as:** a few days before the stay, every guest in the group gets one reminder with the check-in details and a short packing list.
**What kind of idea:** new feature

## 2. Route through the normal flow
| Step | Procedure | Where it lives | Done |
|---|---|---|---|
| Why, what, where, conflicts | a to-be-solved row | `to-be-solved.md` row (idea: stay-reminders) | 2026-11-20 (held) |
| Blueprint | `build-blueprint` (update) | `blueprint.md` nodes (idea: stay-reminders) | 2026-11-20 (held) |
| Journey(s) | `journey-design` | `rough-ideas/stay-reminders/journeys/` | 2026-11-20 |
| Screen specs | `screen-specification` | `rough-ideas/stay-reminders/screen-specs/` | 2026-11-20 |
| Mockups | `design-handoff` (not the code path) | `rough-ideas/stay-reminders/design-records/` | 2026-11-20 |

Not run while this is an idea: edge cases, requirements (Units), the dev handoff.

## 3. Flags in shared files
In auto mode an entry is `held, not written` until the user says yes at the end of the run.

| File | Entry | Added or changed | Was (for changed entries) | Written? |
|---|---|---|---|---|
| `blueprint.md` | Guests › Stay › Reminder before the stay | added | — | held, not written |
| `to-be-solved.md` | Theme 2, new row: a reminder with check-in details before the stay | added | — | held, not written |

## 4. Overlaps
| Other idea | Shared entry | Noted |
|---|---|---|
| none | — | — |

## 5. New components drawn, not added
| Component | Level | Used on | Why the existing ones don't fit |
|---|---|---|---|

## 6. Decision
**Decision:** not yet
**Why:** —
**Decided by / on:** —

## 7. Log
| Date | What happened | By |
|---|---|---|
| 2026-11-20 | started, auto mode | designer |
| 2026-11-20 | auto run finished, mockup made | claude |

## 8. Decision list
| Step | Choice made | Options not taken | Choice or guess | Decided by |
|---|---|---|---|---|
| Journey | the reminder goes out 3 days before check-in | 1 day before; the organiser picks | guess | claude |
| Journey | one journey, 3 steps, from the guest's side | from the organiser's side | choice | claude |
| Screen specs | the door code shows only on the day of arrival | show it in the reminder | guess | claude |
| Mockups | one reminder screen with a packing list | separate packing list screen | choice | claude |
