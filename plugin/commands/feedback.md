---
description: Triage a batch of user feedback (reviews, tickets, survey comments, any format) against the uxos model. Gives each point a verdict with the reason; what you approve is queued in the model, never started.
argument-hint: "[file, folder, or pasted feedback]"
---

Triage user feedback: `$ARGUMENTS`.

## Steps

1. If there is no `uxos/` here, say so and suggest `/uxos:init`.

2. Run the `feedback-triage` skill. If `$ARGUMENTS` is empty and a batch in
   `uxos/feedback/` is still `status: draft`, offer to carry on with it; otherwise ask for
   the feedback (a file, a folder, or pasted text).

3. Remove personal data before anything is written under `uxos/`, and confirm the intake
   (source, column mapping, how messages were split) before matching.

4. Show every verdict with its reason, and let the user accept, change, split, merge or skip
   each one. Save the batch and the register only on a yes.

5. Queue what was approved (problems register, to-be-solved candidates, bugs list). Show
   each change first. Start no other procedure.

6. Run the `next-steps` skill.

Templates: `${CLAUDE_PLUGIN_ROOT}/templates/feedback-triage.md`,
`${CLAUDE_PLUGIN_ROOT}/templates/feedback-register.md`,
`${CLAUDE_PLUGIN_ROOT}/templates/feedback-bugs.md`.
