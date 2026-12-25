# `uxos/` model — schema contract

Every artifact is a markdown file with YAML frontmatter. Frontmatter carries the
cross-reference links and the flags that make the model machine-checkable. Prose/tables
below the frontmatter follow each template.

## Common frontmatter keys

| key | on | meaning |
|---|---|---|
| `artifact` | all | the artifact type (see list below) |
| `project` | all | project slug |
| `project_type` | product-context | `brownfield` \| `greenfield` — set at `/uxos:init`, shapes which procedures apply |
| `status` | all | `draft` (not yet approved) \| `approved` (the designer said yes to saving it — set on save; for a design record, the design itself was approved) \| `stale` (something it was built from has changed since it was approved — set by `next-steps` when it notices) |
| `confidence` | most | `observed` \| `inferred` \| `mixed` \| `assumption` \| `designer-supplied` (imported — adopted, not validated) |
| `imported_from` | any imported artifact | the original file(s) it was built from, as listed in `sources/INDEX.md` |
| `state` | journeys, screens, patterns | `existing` \| `proposed` |
| `platform` | product-context | `web` \| `iOS` \| `Android` \| `desktop` \| `other` |
| `source` | domain, context, patterns | what backed it — url / repo / simulator walk / screenshots / figma / docs / reference material / designer's description |
| `repo`, `repo_branch`, `synced_commit`, `synced_at` | product-context | the code-sync baseline — which repo and branch count as built, and the commit the model last matched |
| `design_tools`, `design_master`, `design_master_since` | product-context (`design_master` only when Claude Design is in `design_tools`) | where the project designs, and which side — Claude Design or code — is the design system's source of truth (see design-mirror) |
| `mode` | idea | `step-by-step` (a check at every stage) \| `auto` (uxos takes its own recommendations inside the idea's folder and lists every choice in §8) |
| `decided_by` | files in `rough-ideas/<name>/` | `claude` when saved by an auto run without the user seeing it; a person's name or role once they've reviewed it. Going ahead requires none left as `claude` |
| `user_role` | product-context | who set the project up (designer, product owner, founder, developer, other); steps use plain words and never ask a non-designer an unseen visual choice |
| `design_records_path` | product-context | only when the designer kept an older project's `uxos/handoff/` folder; omitted otherwise |
| `mirrored_commit`, `mirrored_at` | design-records/design-system | the code commit Claude Design last mirrored via /design-sync |
| `built` | requirements units | `not yet` \| `partial` (AC ids met) \| `<commit sha>` — set by code-sync |
| `cases`, `requirements` | test-cases | number of cases in the file; the requirements file it belongs to |
| `covered` | test cases | `not yet` \| `<test file>:<line>` — set by code-sync when it finds the case id in a test |
| `grouping` | to-be-solved | `user-group` (improve/revamp, from a problems register) \| `theme` (greenfield, from `problem-validation`) |

## Artifact types & key links

| artifact | file | links out |
|---|---|---|
| `domain` | `domain.md` | — |
| `product-context` | `product-context.md` | — |
| `user-groups` | `user-groups.md` | candidates proposed, designer selects; excluded ones recorded, not dropped |
| `persona` | `personas/<slug>.md` | `user_group`; optional Demographics/Usage-profile when research-backed |
| `blueprint` | `blueprint.md` | surfaces ↔ user groups (1:1, brownfield); built from approved `to-be-solved` items (greenfield create) |
| `journey` | `journeys/<id>--<slug>.md` | `feature` (blueprint node) + `personas[]`; `surfaces[]` when it crosses actors |
| `edge-cases` | `edge-cases/<journey-id>.md` | `journey`; `open` items → `problems-register` (existing) or `open-questions` (proposed) |
| `requirements` | `requirements/<journey-id>.md` | `journey` + `edge-cases` (if present) + `problems-register` rows scoped to the journey, + `screen-specs`, `to-be-solved`, `personas`; units `U-J<n>-<k>`, criteria `AC-<unit>.<n>`, each unit `ready`/`not-ready` |
| `test-cases` | `test-cases/<journey-id>.md` | `requirements` (same journey) — written and approved with it; cases `TC-<unit>.<n><letter>`, each testing one `AC-<unit>.<n>`; fields Tests, Type, Preconditions, Steps, Test data, Expected result, Rules, Covered |
| `screen-spec` | `screen-specs/<journey-id>.md` | `journey`; per screen: blueprint node, entry points, sub-actions, controls, nav updates, states (cross-refs `edge-cases`) |
| `ux-matrix` | `ux-matrix/<journey-id>.md` | `journey` + `personas[]`; columns = journey phases; heuristic coverage table (22 checkpoints × phases) and findings tagged `HEU-<n>.<k>` |
| `problems-register` | `problems.md` | each row → matrix cell ref; → affected personas |
| `product-pattern-study` | `patterns.md` | brownfield: inconsistency rows → PRB ids; greenfield: §6 populated from `design-direction` |
| `design-direction` | `design-direction.md` | greenfield, and brownfield revamp; feeds `patterns.md` §6 directly |
| `design-prompt` | `design-prompts/<journey-id>.md` | one prompt block per step or screen, for Stitch or another AI design tool (`design-handoff` Path B) |
| `to-be-solved` | `to-be-solved.md` | items → PRB ids (improve/revamp) or theme consolidation (greenfield) + `response_type` |
| `requirements-gap` | `requirements-gap.md` | `to-be-solved`; cross-checks a client-supplied FR/NFR document, both directions + an NFR sweep |
| `sources-index` | `sources/INDEX.md` | every imported document → where it was copied, what it was classified as, which artifact(s) it produced; originals are never modified |
| `sync-log` | `sync-log.md` | each code-sync run → commit range, findings by kind, accepted/rejected, artifacts changed |
| `competitors` | `competitors.md` | dated landscape by type, coverage matrix vs blueprint/themes, table stakes / differentiators / whitespace, review themes, `CMP-<n>` implications linked to model artifacts |
| `competitor` | `competitors/<slug>.md` | one deep dive: our journeys walked on their product, UX read, terminology, trust, review themes, patterns to borrow/avoid |
| `validation-plan` | `research/<date>-<slug>/plan.md` | scope, bets ranked by risk, what would prove each wrong, method, screener and guide per user group, notes template, data handling |
| `validation-findings` | `research/<date>-<slug>/findings.md` | participants by group (codes only), each bet's result with counts and quotes, persona outcomes, proposed model updates in order |
| `crazy8` | `crazy8/<date>-<journey>-<screen>/session.md` + `sketches.html` | the brief, eight or more grey-box directions (workshop and/or AI), the designer's choice; applied to the screen spec only after the choice is confirmed |
| `impact` | `impact/<date>-<slug>.md` | one requested design change → target kind, alias chain, uses per level and source, look-alikes, scope options with blast radius, contrast/state checks, decision |
| `business-rules` | `business-rules.md` | rules `BR-<n>` grouped by object; `state` existing/proposed; evidence; `Used by` → journey steps + units; kept current by code-sync |
| `design-record` | `design-records/<journey-id>.md`, `design-records/design-system.md`, `design-records/code-library.md` | the designer's working record, not for developers (their handoff is `requirements`);  `target`: figma \| code \| claude-design; links out to the Figma file, branch, or `claude_design_url`; revision log for canvases |
| `open-questions` | `open-questions.md` | — |
| `new-feature-mapping` | `feature-mapping/<slug>.md` | `driver` + `source_problem` + touchpoints → journey steps |
| `feedback-triage` | `feedback/<date>-<source>/triage.md` | one batch of user feedback: intake (personal data removed, column mapping, splits), verdict per entry with reason and confidence, what each approved entry was queued as, follow-ups, and every point's exact words |
| `feedback-register` | `feedback/register.md` | every `FB-<n>` point across batches → verdict, where it went (PRB, to-be-solved row, BUG, idea), state queued / in progress / done / closed / open |
| `feedback-bugs` | `feedback/bugs.md` | `BUG-<n>` rows for developers: what users said, what should happen and the journey step, screen spec or AC that says so |
| `idea` | `rough-ideas/<name>/idea.md` (+ `feature-mapping.md`, `journeys/`, `screen-specs/`, `design-records/`, `design-prompts/`, `mockup.html` in the same folder) | the person's own words; `state` exploring / parked / going-ahead / adopted / discarded; every entry it flagged in shared files (with the old text), overlaps with other ideas, components drawn but not added, and in auto mode the decision list (§8). Its journeys use ids `<name>-J<n>` until go ahead. Read by nothing outside the `idea` procedure |

## Feedback ids and labels

- `FB-<n>`: one point of user feedback, unique across batches (numbering continues from
  `feedback/register.md`). Travels as a source on problems rows, to-be-solved rows, feature
  mappings and bugs.
- `driver: user-feedback`: a to-be-solved item or feature mapping that exists because users
  asked for it. Beside `user-pain`, `business-requirement`, `compliance`,
  `stakeholder-unvalidated`.
- Evidence `User-reported` (problems register): real users said it, nobody watched it
  happen. Stronger than `Assumption`, weaker than `Observed`; counts as qualitative,
  self-reported evidence for severity.

## The `idea:` flag

An entry in a shared file that an undecided idea added or changed carries plain text
`idea: <name>`: in a blueprint node label (changed nodes also keep `was: <old label>`), and
at the start of a to-be-solved row's item text. Several ideas on one entry are listed
side by side; the first `was:` is the real original. **Every procedure except `idea` treats
a flagged entry as not there** and ignores `uxos/rough-ideas/`. The flag comes off only
when the user goes ahead with the idea.

## Traceability spine

```
domain / business objectives / compliances
  user groups (candidates proposed, designer selects) ──1:1── blueprint surfaces
  personas (→ user_group)
        │
  ┌─────┴─────────────────────────────────────┐
  │ BROWNFIELD                    GREENFIELD   │
  │ blueprint: surface→area→cap.  (built later, from approved to-be-solved) │
  │ journey (existing) ── steps ─┐             problem-validation           │
  │ ux-matrix ◄───────────────────┘             (consolidate by theme)      │
  │   cell → evidence tier (by row)             │                          │
  │ problems register                           │                          │
  └─────┬────────────────────────────────┬──────┘
        │                                │
  to-be-solved (item: decision + response_type)   ← PART A ends
        │
  (optional) requirements-gap-analysis — cross-check a client FR/NFR doc both ways
        │
  (greenfield) design-direction → pattern-study §6 → blueprint (create, from to-be-solved)
```

## Evidence tiers (UX Matrix row → confidence)

| matrix row | tier |
|---|---|
| Analytics / behaviour data | evidence-backed (quantitative) |
| Existing business data | evidence-backed (fact / constraint) |
| User tests & interviews | evidence-backed (qualitative) |
| Usability heuristics | reasonable inference |
| Other (IxD / IA) | expert opinion |
| *(unfillable / gated)* | `assumption` — mark "needs verification" |

## Problem `type` vocabulary

`HEU-<n>.<k>` (a checkpoint under Nielsen heuristic n, from `templates/heuristics.md`) or `HEU-<n>` (the heuristic as a whole) · `IA` · `IXD` · `CONTENT` · `DATA` · `PROCESS` · `A11Y`

## Response types (set at the to-be-solved gate; drives Part B)

`content-fix` · `pattern-adjustment` · `journey-improvement` · `journey-redesign` ·
`new-feature` · `escalate`
