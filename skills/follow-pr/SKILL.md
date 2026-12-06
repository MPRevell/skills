---
name: follow-pr
description: Monitor an open pull request through CI and review, fix confirmed findings when authorised, and report readiness against the current head.
---

# Follow a pull request

Read the PR's base, head SHA, draft state, mergeability, required reviews, open threads and required checks using the project's forge. On GitHub, gh pr view, gh pr checks and the review threads view are useful entry points. Check branch rules or the merge UI when required gates are unclear. Missing checks and pending approvals need their own status.

Watch pending checks using the forge's native watcher or bounded polling with backoff. On failure read the failing step and distinguish a product regression from infrastructure trouble. Investigate a flaky check before retrying. Track new comments and changed heads as well as CI. For actionable feedback use [review-loop](../review-loop/SKILL.md). Carry forward the tier and findings ledger. On an unchanged head, reuse completed rounds and investigate the new feedback. On a changed head, recheck the affected findings and identify the final reviewed revision. With edit authority, verify the fix and update the same PR normally. Reconcile open threads with evidence and rerun affected checks on the updated head.

Before declaring readiness, re-read the latest head and gates. Include any open skill-review gate, such as a missing provider on a complex change, even when the forge permits merging. Report the PR URL, revision, actual review and check states, unresolved findings and next actor. If the remaining step belongs to a human, give them the exact decision. Continue waiting when the user explicitly requested monitoring through that decision. End a ready-for-review assignment at its requested boundary.
