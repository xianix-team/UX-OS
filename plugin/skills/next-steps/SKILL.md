---
name: next-steps
description: Read the current uxos/ model state and produce a ranked, non-binding list of possible next steps — the usual next step, a gap worth closing now, an independent step, and free choice. Every uxos command calls this on exit; it also backs /uxos:status. Writes nothing.
---

# next-steps

Goal: the OS offers direction; it never enforces sequence. This is the "what are you working
on?" interaction model.

## Method
1. Scan `uxos/`: `project_type` (brownfield/greenfield — changes which suggestions even
   apply), which artifacts exist, which key journeys lack a matrix, whether `patterns.md`
   exists, how many problems and of what evidence tier, whether `to-be-solved` exists and
   whether every `yes` item has a response type, how many open questions are unresolved,
   when the model was last touched, and **which journeys have no `uxos/edge-cases/<id>.md`**,
   **no `uxos/requirements/<id>.md`**, or **no `uxos/screen-specs/<id>.md`** — surface these
   as gap-worth-closing candidates (never forced) right after a journey is drafted, updated,
   or its edge cases are analysed. A journey with no screen-spec heading toward
   `design-handoff` is the strongest of these — that's the gap that causes
   only-the-best-case designs.

   **Code path:** before the first code-path `design-handoff`, check a component library
   exists in the repo (and covers the journey's tokens and atoms); if not, suggest
   `/uxos:code-library` first — it's the usual case on greenfield. **Claude Design path:** before the first `claude-design` handoff, suggest
   `/uxos:claude-design-library` if `design-records/design-system.md` has no Claude Design System.
   When a canvas exists, suggest re-running `/uxos:design <journey> claude-design` to work
   through its comments. After a code handoff,
   report the audit result and any recorded overrides.

   **Units:** the Units in `uxos/requirements/` are the dev handoff. If a journey's design
   record has changed since its Units file (compare git dates), or the file has no **Start
   here** block, suggest re-running `/uxos:requirements <id>` so developers aren't working
   from stale build notes. A journey with a Units file but **no `uxos/test-cases/<id>.md`**
   (made before test cases were part of the handoff) gets the same suggestion: re-running
   writes the test cases and keeps the unit ids. When a journey's Units are ready, say to
   give developers `uxos/requirements/` and `uxos/test-cases/`, not `uxos/design-records/`.

   **Code sync:** if `product-context.md` has a `repo`, report commits on `repo_branch` since
   `synced_commit`; any → suggest `/uxos:sync` as a gap worth closing (first, before new
   ideation). After a sync, a newly built journey with no matrix and any `New` item
   (→ `/uxos:feature-mapping`) are natural suggestions. On greenfield, once development has
   started and there's no `repo` yet, suggest adding it with `/uxos:sync <repo>`. On
   brownfield with no `repo`, keep one line in the gap slot: "got code access now?
   `/uxos:sync <repo>` enriches the existing documents with business logic from the code".

   **Stale files:** compare dates — a file whose `status: approved` predates a later approved
   change to something it was built from (its personas, journey, screen spec, or to-be-solved
   item) is out of date: mark it `status: stale` and suggest revisiting it in the gap slot.

   **Design master:** read `design_tools` and `design_master` from `product-context.md`.
   `design_tools` unset → suggest recording it. `design_master` applies only when Claude
   Design is in `design_tools` — otherwise skip the promote and mirror suggestions below. `claude-design` with at least one design record
   `status: approved` and a stack in `design-direction.md` → suggest `/uxos:promote` as the
   usual next step. `code` and the code library or prototype changed since
   `design-records/design-system.md` → `mirrored_commit` → suggest `/uxos:mirror` (push, via
   `/design-sync`) in the gap slot. A canvas with comments or edits newer than its design record
   revision log → suggest `/uxos:mirror` pull-back. Prefer suggesting the Claude Design +
   code path over Figma when `design_tools` says so.

   **Competitor analysis (optional — suggest, never push):** no `competitors.md` and
   (greenfield) `to-be-solved.md` exists but `blueprint.md` doesn't — "optional — see what
   people already use before solving" — or (brownfield) journeys exist but `to-be-solved.md`
   doesn't — "optional — see what users already get elsewhere before scoping" → offer
   `/uxos:competitors` in the independent slot, one line. The designer
   cites a competitor as the reason for a feature → suggest it in the gap slot.
   `competitors.md` dated more than six months ago → suggest a refresh. Mention it at most
   once per session if the designer passes on it.

   **User validation (optional — suggest, never push):** `to-be-solved.md` exists, no study
   in `uxos/research/` yet, and either it's greenfield or add-feature, or rows are
   `needs-verification`, or personas are `inferred`/`assumption` → offer `/uxos:validate` in
   the independent slot, one line: "optional — check the riskiest needs (and personas) with
   real users before designing, or validate later with the prototype". A study with
   `plan.md` and no `findings.md` → one line in the independent slot: bring findings in when
   the sessions are done. Findings with model updates still `pending` → gap slot. Mention it
   at most once per session if the designer passes on it.

   **Crazy 8 (optional):** the designer says a screen isn't working, or a canvas has had
   repeated revisions or comments on the same screen → offer `/uxos:crazy8 <journey>
   <screen>` in the independent slot. A Crazy 8 session with `status: chosen` but not yet
   applied → gap slot: apply it. After one is applied → usual slot: `/uxos:design` for that
   screen.

   **Ideas:** if `uxos/rough-ideas/` has ideas, report them in their own line, never as
   build work: open ideas by state; one with a mockup but no decision → gap slot: decide on it
   with `/uxos:idea`; `exploring` or `parked` with no activity for 60 days or more → gap slot:
   keep or discard; ideas flagging the same entries → say they overlap. Ignore flagged entries
   and `rough-ideas/` in every other check above and below (missing screen specs, Units,
   stale files, competitor rows).

   **Feedback:** if `uxos/feedback/` exists: a batch still `status: draft` → gap slot: finish
   its verdicts with `/uxos:feedback`; `open` points (unclear or skipped) → mention the
   count; queued items not yet decided at G2 → usual slot: `/uxos:to-be-solved`, and new
   `User-reported` problems with no discussion → `problem-discussion`. Never ask whether
   there is new feedback; uxos can't know until it's given some. Feedback rows are
   evidence: when ranking queued work, an item's count may raise it, never decide it.

   **Change impact:** if the designer mentions a client-requested visual change (a colour,
   font, spacing, a component), suggest `/uxos:impact "<change>"` before any library or
   design edit. If an impact report has `decision: pending`, list it in the gap slot.

   **Business rules:** if `product-context.md` still lists product rules and there is no
   `business-rules.md`, suggest moving them into the register (`/uxos:sync <repo>` does it
   when code is available; otherwise offer to move them as-is). Flag journeys or units
   that state a rule in prose instead of citing a `BR` id.

   **Imported material:** tell imported artifacts (`confidence: designer-supplied`,
   `imported_from` set) apart from generated ones. If the designer mentions documents they
   already have and nothing is imported yet, suggest `/uxos:import` before anything gets
   generated. After an import, say exactly which artifacts are still missing, and on
   brownfield suggest the drift check if it wasn't done — an adopted feature map is only as
   current as its author's last look.

   **Greenfield-specific checks:** after `/uxos:init`, point straight at `/uxos:to-be-solved`
   (there's no product to map journeys from yet). Then follow the greenfield order:
   to-be-solved → feature map → journeys → screen specs → design direction → patterns →
   design system → design. After `to-be-solved` is confirmed, the usual next step is
   `/uxos:blueprint`; offer `/uxos:competitors` as optional and `/uxos:requirements-gap` if
   the designer mentioned a client requirements document. **Never suggest
   `/uxos:design-direction` before key journeys have screen specs** — suggest it once they
   do, and before the first design system or `design-handoff` (a greenfield journey with no
   `design-direction.md` will hit `pattern-study`'s hard stop). On a brownfield **revamp**,
   suggest it once to-be-solved exists and before any redesign.
2. Produce **up to four** suggestions, ranked, in this shape:
   1. **the usual next step** on the canonical path
   2. **a gap worth closing now** — a flagged conflict, an inferred artifact that will drive
      later analysis, a cluster of assumption-tier problems, unresolved blocking questions
   3. **something independent** that can be done anytime (e.g. `patterns` needs no journeys)
   4. **free choice** — always implied; state it explicitly
3. Each line: the command (or the manual action) + a terse reason tied to real state
   (counts, ids).

## Rules
- Non-binding. Never say "you must". The designer picks.
- Base every suggestion on actual model state, not a fixed script.
- If the model looks complete for Part A (to-be-solved decided), point at Part B — on
  add-feature `/uxos:feature-mapping`, otherwise `/uxos:journey-design` for the first scoped
  item — and at sharing `problems.md` / `to-be-solved.md` with stakeholders.
- Output only — never modify the model.

## Format
```
Next:
  1. <command>        <reason>            ← usual next
  2. <command/action> <reason>
  3. <command/action> <reason>
  4. or do your own thing
```
