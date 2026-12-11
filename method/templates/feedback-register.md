---
artifact: feedback-register
project: <slug>
last_id: FB-<n>
updated_at: <date>
status: draft
---

# Feedback register — <product name>

Every feedback point uxos has received, across all batches, and what became of it. Personal
data is never kept here; users are codes per batch.

**State:** `queued` (in the model, not started) · `in progress` (its item was decided yes) ·
`done` (built) · `closed` (not for us, decision kept, or decided no) · `open` (unclear or
skipped, waiting)

## Batches
| Batch | Source | Period | Points | Triaged by | Status |
|---|---|---|---|---|---|
| `<date>-<source-slug>` | <source> | <period> | <n> | <who> | <draft / approved> |

## Points
| FB | Batch | User | Said (short) | Verdict | Went to | State |
|---|---|---|---|---|---|---|
| FB-<n> | <batch> | U<n> | <a few words> | <verdict> | <PRB-<id> / to-be-solved row / BUG-<n> / idea <name> / —> | <queued / in progress / done / closed / open> |

## Most reported
Open or queued items with the most points behind them, across batches.

| Item | FB ids | Count | First reported | Latest |
|---|---|---|---|---|
