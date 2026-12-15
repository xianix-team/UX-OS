---
artifact: heuristics-checklist
version: 1
source: "Jakob Nielsen's 10 usability heuristics (nngroup.com/articles/ten-usability-heuristics/) and the Nielsen Norman Group Heuristic Evaluation Workbook. Checkpoints are the workbook's questions, reworded in our own words."
---

# Heuristics checklist

Used by `ux-matrix` on every phase it can reach. Each checkpoint gets one result:
`pass` · `issue` · `n/a` · `not evaluable`. After a heuristic's checkpoints, ask **"anything
else under this heuristic?"** against its definition below; a problem found that way is
tagged with the heuristic alone (`HEU-<n>`).

Ids never change. A checkpoint dropped later is marked `retired`, never renumbered.

## HEU-1 Visibility of system status
**Definition:** keep users informed about what is going on, through suitable feedback within
a reasonable time. Also covers knowing where you are, progress on slow or multi-step work,
and confirmation of results that matter.

| Id | Checkpoint | Applies |
|---|---|---|
| HEU-1.1 | The design makes clear what state it is in | all |
| HEU-1.2 | Feedback comes quickly after each user action | all |

## HEU-2 Match between the system and the real world
**Definition:** speak the users' language, with words, phrases and concepts they know rather
than internal jargon; follow real-world conventions so information appears in a natural,
logical order. Also covers local formats (dates, money, units) and organising things the way
users think about the task.

| Id | Checkpoint | Applies |
|---|---|---|
| HEU-2.1 | Users will know the words and terms the design uses | all |
| HEU-2.2 | Controls follow real-world conventions | all |

## HEU-3 User control and freedom
**Definition:** users often act by mistake and need a clearly marked way out of an unwanted
action, without a long process. Also covers keeping what they entered when they go back, and
being able to leave a flow and return to it.

| Id | Checkpoint | Applies |
|---|---|---|
| HEU-3.1 | Users can go back a step in a process | all |
| HEU-3.2 | Ways out are easy to find | all |
| HEU-3.3 | Users can easily cancel an action | all |
| HEU-3.4 | Undo and redo are supported | where users change or delete things |

## HEU-4 Consistency and standards
**Definition:** users shouldn't have to wonder whether different words, situations or actions
mean the same thing; follow platform and industry conventions. Also covers the same name for
the same thing everywhere, recurring elements in the same place, and matching the product's
own patterns (`patterns.md`).

| Id | Checkpoint | Applies |
|---|---|---|
| HEU-4.1 | The design follows the conventions of its industry and platform | all |
| HEU-4.2 | Visual treatments are used consistently across the design | all |

## HEU-5 Error prevention
**Definition:** good error messages matter, but it's better to prevent problems in the first
place: remove error-prone conditions, or check for them and ask users to confirm before they
commit. Also covers checking input as it's entered, keeping easily confused options apart,
and warning about unsaved changes.

| Id | Checkpoint | Applies |
|---|---|---|
| HEU-5.1 | Helpful constraints prevent slips | where users enter or choose things |
| HEU-5.2 | Users are warned before risky actions | where an action is risky or can't be undone |

## HEU-6 Recognition rather than recall
**Definition:** keep the user's memory load low by making elements, actions and options
visible. Users shouldn't have to remember information from one part of the interface to
another; what they need (field labels, menu items) is visible or easy to get when needed.
Also covers labels that stay visible while typing, and recent items or suggestions to pick
from.

| Id | Checkpoint | Applies |
|---|---|---|
| HEU-6.1 | Important information stays visible, so users don't have to remember it | all |
| HEU-6.2 | Help is offered in context | all |

## HEU-7 Flexibility and efficiency of use
**Definition:** shortcuts, hidden from beginners, can speed up experienced users, so the
design serves both; let users tailor frequent actions. Also covers short paths for frequent
tasks and more than one way to reach important things.

| Id | Checkpoint | Applies |
|---|---|---|
| HEU-7.1 | Accelerators exist for experienced users, such as keyboard shortcuts or touch gestures | platform-specific: shortcuts on web and desktop, gestures on touch (`platform` in `product-context.md`) |
| HEU-7.2 | Content and features can be personalised or tailored by the user | where users come back often |

## HEU-8 Aesthetic and minimalist design
**Definition:** interfaces shouldn't contain information that is irrelevant or rarely needed;
every extra piece competes with what matters and makes it less visible. Also covers a clear
visual hierarchy, short scannable text, and grouping that shows the structure.

| Id | Checkpoint | Applies |
|---|---|---|
| HEU-8.1 | The visual design and content focus on the essentials | all |
| HEU-8.2 | Distracting, unnecessary elements have been removed | all |

## HEU-9 Help users recognise, diagnose and recover from errors
**Definition:** error messages use plain language (no error codes), say precisely what the
problem is, and constructively suggest a solution. Also covers keeping what the user entered
after an error, and not relying on colour alone.

| Id | Checkpoint | Applies |
|---|---|---|
| HEU-9.1 | Error messages look like errors and are easy to notice | where errors can happen |
| HEU-9.2 | Error messages offer a way to fix the problem straight away | where errors can happen |

## HEU-10 Help and documentation
**Definition:** it's best if the design needs no extra explanation, but documentation may be
needed to help users complete their tasks. Also covers help that is about tasks, empty states
and first use that explain what to do, and a way to reach a person where support is offered.

| Id | Checkpoint | Applies |
|---|---|---|
| HEU-10.1 | Help documentation is easy to search | where the product has help documentation |
| HEU-10.2 | Help is given in context, at the moment the user needs it | all |
