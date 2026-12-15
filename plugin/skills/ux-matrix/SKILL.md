---
name: ux-matrix
description: Build a UX Matrix for one journey — journey phases as columns, evidence lenses as rows. Fill the usability-heuristics row by walking the 22 checkpoints under Nielsen's 10 heuristics on every reachable phase (pass, issue, n/a, not evaluable, plus anything else under each heuristic), with a coverage table, and the Other (IxD/IA) row from what is observable; leave analytics / business-data / interview rows empty; mark gated phases not-evaluable. Writes uxos/ux-matrix/<journey>.md.
---

# ux-matrix

Goal: a structured, per-journey grid that pins every finding to a **phase** and a **lens**,
so problems are traceable and evidence tiers are explicit.

## Columns — phases
Collapse the journey's micro-steps into ~5–7 **interface-level phases** (heuristics are
evaluated per screen, not per click). Confirm the split with the designer.

## Rows — lenses (fixed)
| Row | Who fills it | Tier |
|---|---|---|
| Channel | context | — |
| Behaviour / analytics data | **designer** (paste) | evidence, quantitative |
| Existing business data | **designer** | evidence, fact/constraint |
| User tests & interviews | **designer** | evidence, qualitative |
| Usability heuristics (Nielsen 10) | **this skill** | reasonable inference |
| Other — IxD / IA | **this skill** | expert opinion |

Leave the three designer rows empty (`—`) unless the designer provides data. **Never
fabricate them.**

## The heuristics checklist
**The checklist is the contract.** Read `${CLAUDE_PLUGIN_ROOT}/templates/heuristics.md` before evaluating: the
10 heuristics, each with its definition and its checkpoints (`HEU-<n>.<k>`, 22 in all, from
the Nielsen Norman Group workbook). If it can't be read, stop and say so.

For **each phase you can reach**:
1. Walk **every** checkpoint and give it one result:
   - `pass`: checked, no problem;
   - `issue`: a problem, recorded as a finding;
   - `n/a`: doesn't apply here (undo on a read-only screen), with a few words why;
   - `not evaluable`: couldn't be checked (a state that wasn't reached, only one screenshot,
     behind a login), with what's needed to check it.
2. Use the checklist's **Applies** column. Platform-specific checkpoints follow `platform` in
   `product-context.md`: one that doesn't fit is `n/a (platform)`.
3. **`pass` only on what was seen.** If a checkpoint can only be judged in a state you didn't
   see (an error, a slow response, an empty list), it's `not evaluable`, not `pass`. Never
   assume something is fine.
4. Then, for each heuristic, ask **"anything else under this heuristic?"** against its
   definition in the checklist. A problem found that way is tagged with the heuristic alone
   (`HEU-9`).

A phase that is gated as a whole stays `⚠ not evaluable — needs access`; don't walk its
checkpoints one by one.

For a journey with many phases, do them one at a time and say which phase is done, rather
than all at once.

## Filling the two AI rows
- **Heuristics row:** every `issue` becomes a finding, numbered `H1, H2…`, with the
  checkpoint it fails, an estimated severity (`low`/`medium`/`high`) and an evidence note
  (`observed` / `DOM` / `policy` / `assumption`):
  `**H3** (HEU-3.4 Undo and redo) — Deleting a task removes it at once, with no undo. Sev:
  **high**. observed`. A finding that fails several checkpoints names them all
  (`HEU-3.4, HEU-5.2`); one from "anything else" names the heuristic (`HEU-9`). The same
  checkpoint failing on several phases gives one finding per phase.
- `Other` row: your IxD and IA read, tagged `[IxD]` / `[IA]`, numbered `O1, O2…`.
- Mark gated phases `⚠ not evaluable — needs access` in both rows. If test credentials
  exist, the designer signs in and you continue.
- Persona differential: if a finding hits one linked persona much harder, say so in the
  finding.
- `General issues` footer: cross-cutting items, empty-evidence-row caveat, data-quality.

## Output
`uxos/ux-matrix/<id>-<slug>.md` from the template, with:
- the **Heuristic coverage** table (heuristics × phases, counts per cell, a "Checked" row);
- the findings;
- the **Appendix: checkpoint results**: per phase, only the `issue`, `n/a` and
  `not evaluable` checkpoints with their short reason, then "all others pass".

Coverage gaps (what would let the `not evaluable` checkpoints be checked) → `General issues`
and `open-questions.md`.

## Older matrices
A matrix with no Heuristic coverage table was made before the checklist. When updating one,
offer once: "This matrix was made before the checkpoint list. Re-check it against the 22
checkpoints?" On yes, keep the existing findings, add their checkpoint ids, add any new
findings and the coverage table, and show the change before saving. On no, update it as it
is.
