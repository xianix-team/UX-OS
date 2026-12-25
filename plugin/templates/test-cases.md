---
artifact: test-cases
project: <slug>
journey: J<n> — <journey name>
requirements: requirements/J<n>.md
status: draft
cases: <n>
---

# Test cases — J<n> <journey name>

Part of the development handoff, with `requirements/J<n>.md`. Each case tests one
acceptance criterion as the user sees it: who they are, what they do, with which data, and
what they should see. Written in the same step as the Units and approved with them.
Behaviour only: no selectors, API calls, or code. Developers decide how to test each case,
and add their own technical cases with their own ids.

**Ids:** `TC-<unit id>.<n><letter>` tests `AC-<unit id>.<n>` — `TC-U-J<n>-1.1a`,
`TC-U-J<n>-1.1b` are two cases of `AC-U-J<n>-1.1`. Put the case id in the test's name
so uxos can see which cases are covered.

## Case index

| Unit | Acceptance criteria | Cases | Ready |
|---|---|---|---|
| U-J<n>-1 | <n> | <n> | ready / not-ready |

---

<!-- One section per unit, in the same order as requirements/J<n>.md -->

## U-J<n>-1 — <short capability title>

### TC-U-J<n>-1.1a — <short case title>

| Field | Value |
|---|---|
| Tests | `AC-U-J<n>-1.1` · <happy path / state: <name> / edge case `E-<id>` / resolves `PRB-<id>` / NFR> |
| Type | happy path / state / edge case / problem fix / NFR |
| Preconditions | <who the user is (persona) and what is already true> |
| Steps | 1. <action as the user takes it> 2. <…> |
| Test data | <made-up example values; a value the model doesn't give is `needs decision`> |
| Expected result | <what the user sees or can do — observable on screen> |
| Rules | <`BR-<n>` — the value this case expects — or none> |
| Covered | not yet <!-- set by code-sync: <test file>:<line> --> |

---

## Summary
- **Cases:** <total> across <n> acceptance criteria · **criteria with no case:** <list — should be none>
- **Cases with `needs decision`:** <list, each also under the unit's Open questions in requirements/J<n>.md — or none>

## Sources
`requirements/J<n>.md` · `screen-specs/<id>.md` <or "not yet written"> ·
`edge-cases/<id>.md` <or "not yet written"> · `business-rules.md`
