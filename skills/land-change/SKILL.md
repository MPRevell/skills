---
name: land-change
description: Land an authorised and verified PR through the repository's normal merge controls and confirm the requested post-merge or rollout outcome.
---

# Land and confirm

Identify the PR, expected base and reviewed head. Use [follow-pr](../follow-pr/SKILL.md) if the head or required evidence changed. Respect project approvals, checks and queue rules. Use the repository's normal merge or queue action with an expected-head constraint when supported. On GitHub, gh pr merge --match-head-commit can bind the operation to the reviewed SHA. Leave branches in place.

If queued, observe the queue until the requested landing completes or a concrete blocker occurs. Verify the merged state and resulting commit on the intended base. Report the PR, merged commit and observed checks.

When the task includes deployment, use the existing release pipeline, verify the deployed revision or artifact and exercise the agreed smoke check in the target environment. If a rollout check fails, follow the project's incident or recovery procedure within the available authority and record the observed state. State which environment was checked.
