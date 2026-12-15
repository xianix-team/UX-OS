---
artifact: ux-matrix
project: <slug>
journey: J<n> — <journey name>
personas: [<persona-slug>, ...]
channel: <e.g. Web app>
evidence_available: [usability-heuristics, expert-opinion]
evidence_missing: [analytics, business-data, user-interviews]
coverage: <mostly-observed | front-observed / spine-inferred>
heuristics_checklist: <version of templates/heuristics.md used, e.g. 1>
status: draft
---

# UX Matrix — J<n> <journey name>

**User group & persona:** <...> · **Journey ID:** J<n>

## Matrix

| Lens \ Phase | P1 <phase> | P2 <phase> | P3 <phase> ⚠ |
|---|---|---|---|
| Channel | <ch> | <ch> | <ch> |
| Behaviour / analytics data | — | — | — |
| Existing business data | — | — | — |
| User tests & interviews | — | — | — |
| Usability heuristics (Nielsen) | H1 | H2 | H3 (not evaluable) |
| Other — IxD / IA | O1 [IA] | O2 [IxD] | O3 (not evaluable) |

`⚠` = phase not directly evaluable (gated). `—` = evidence not available; leave empty, do
not fabricate.

## Heuristic coverage
Every checkpoint in `heuristics.md`, on every phase. Counts per cell; `n.e.` = not evaluable.

| Heuristic | P1 <phase> | P2 <phase> | P3 <phase> ⚠ |
|---|---|---|---|
| HEU-1 Visibility of system status | <n> pass · <n> issue | … | ⚠ not evaluable |
| HEU-2 Match with the real world | … | … | … |
| HEU-3 User control and freedom | … | … | … |
| HEU-4 Consistency and standards | … | … | … |
| HEU-5 Error prevention | … | … | … |
| HEU-6 Recognition rather than recall | … | … | … |
| HEU-7 Flexibility and efficiency | … | … | … |
| HEU-8 Aesthetic and minimalist design | … | … | … |
| HEU-9 Recognise and recover from errors | … | … | … |
| HEU-10 Help and documentation | … | … | … |
| **Checked** (pass + issue + n/a, of 22) | <n> of 22 | <n> of 22 | — |

## Findings

### Usability heuristics
- **H1** (<HEU-n.k checkpoint name, or HEU-n heuristic name>) — <finding>. Sev: **<low|medium|high>**. <evidence note>

### Other — IxD / IA
- **O1 [IA]** — <finding>. Sev: **<...>**.

## General issues (cross-cutting)
- <notes on empty evidence rows, coverage gaps, data-quality issues>
- Heuristic coverage: <n> of <n> checkpoint checks done; what would let the not-evaluable
  ones be checked (a test account, an error state, a slow network, more screenshots)

## Appendix: checkpoint results
Per phase, only what isn't `pass`. Everything not listed passed.

### P1 <phase>
| Checkpoint | Result | Why |
|---|---|---|
| HEU-<n>.<k> | <issue (H<n>) / n/a / not evaluable> | <a few words> |

All others pass.
