---
name: deliver-task
description: Take an issue, feature, bug or existing candidate through implementation, review, verification and the requested delivery endpoint.
---

# Deliver a task

Determine the requested endpoint from the user's task. A local change ends with a tested handoff. A request for a merge-ready PR includes publishing and following the PR. Landing and deployment each need authorization covering that action. Preserve narrower requests such as review only.

Use the sibling skills below by opening their SKILL.md files relative to this file. Each stage consumes the prior stage's evidence. Keep the brief, findings and current revision in the existing task or session. Another model can take over from that record.

1. Use [scope-task](../scope-task/SKILL.md) to identify the acceptance criteria and affected entry point. On takeover, first inspect the issue, branch, current diff, existing checks and outstanding review. Carry forward evidence that still applies.
2. Use [verify-change](../verify-change/SKILL.md) to implement and exercise the change. For an existing candidate start by assessing it. Reuse the repo's own development tools and applicable local skills.
3. Use [review-loop](../review-loop/SKILL.md) on the candidate. Carry any requested tier and model override into that skill. Use its round budget, fix-and-confirm rules and final decision. When a complex review is missing a provider or has unresolved blockers, keep the task open with the next action and withhold readiness or landing. Honour a review-only request by returning findings without editing.
4. For a requested PR use [prepare-pr](../prepare-pr/SKILL.md), then [follow-pr](../follow-pr/SKILL.md). If the requested endpoint is a local handoff, return the review outcome and reproducible evidence here.
5. Where landing or rollout is requested, use [land-change](../land-change/SKILL.md) after the required checks and reviews. Report the last observed state.

When running unattended, report meaningful transitions in the authorised task record or session. Lead each update with task ID, state and who acts next. Include a link or command for the latest evidence. A resumed run should check the current revision and outstanding work before repeating any stage.
