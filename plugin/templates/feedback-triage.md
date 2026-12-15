---
artifact: feedback-triage
project: <slug>
batch: <date>-<source-slug>
source: <where it came from, in a few words>
period: <date range the feedback covers>
received_at: <date>
triaged_by: <who approved the verdicts — name or role>
messages: <number of messages received>
points: <number of FB points after splitting>
ids: FB-<first>–FB-<last>
status: draft
---

# Feedback triage — <source>, <period>

## 1. Intake
**Raw file kept at:** <path outside uxos/, or uxos/feedback/raw/ (git-ignored)>
**Cleaned copy:** `uxos/sources/feedback/<batch>.<ext>`
**Personal data removed:** <names → U-codes, emails, phone numbers, account / order ids, … — or none found>

| Column | Used as |
|---|---|
| <column name> | <feedback text / date / user type / channel / rating / kept as is> |

**Split:** <n> messages → <n> points. <where messages were split, e.g. "U4's message → FB-12, FB-13">

## 2. Themes
<!-- Only for a large batch (more than about 50 points); otherwise "none". -->
| Theme | Points | Example quotes |
|---|---|---|

## 3. Verdicts
Ordered by verdict, then count. Confidence: clear / likely / unsure.

| Entry | FB ids | Count | What they said (one quote) | Verdict | Reason (what it matched) | Confidence | Decision |
|---|---|---|---|---|---|---|---|
| 1 | FB-<ids> | <n> | "<exact words>" | <new-feature / improvement / already-known / already-exists / bug / against-decision / not-for-us / unclear> | <file and id it matched, in one line> | <clear / likely / unsure> | <accepted / changed to … / skipped> |

## 4. Queued
What the approved entries became. Nothing here has been started.

| Entry | Went to | Change |
|---|---|---|
| <n> | <problems.md PRB-<id> / to-be-solved.md row / bugs.md BUG-<n> / idea <name> / register only> | <added / evidence added (now <n>) / reopened> |

## 5. Follow-up
Unclear or skipped entries, and what would settle each.

| Entry | FB ids | Question | Ask whom |
|---|---|---|---|

## 6. All points
Every point in this batch, exact words, so nothing is lost when entries are grouped.

| FB | User | Date | Channel | Rating | Said | Entry |
|---|---|---|---|---|---|---|
| FB-<n> | U<n> | <date> | <channel> | <rating or —> | "<exact words>" | <entry n> |
