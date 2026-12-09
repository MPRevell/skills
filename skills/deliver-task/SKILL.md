---
name: deliver-task
description: Take an issue, feature, bug or existing candidate through implementation, review, verification and the requested delivery endpoint.
---

# Deliver a task

Determine the requested endpoint from the user's task. A local change ends with a tested handoff. A request for a merge-ready PR includes publishing and following the PR. Landing and deployment each need authorization covering that action. Preserve narrower requests such as review only.

Match workflow weight to risk and to what the repository's own deterministic gates already prove. Do not run extra handoffs or review passes when automated checks already settle the contract.

- **Small, clear, CI-gated tasks** (local copy edits, narrow test fixes, single-path bug fixes with deterministic checks): inspect the nearest code and repo rules, make the smallest change, run the project's gates (types, lint, tests, CI), and deliver to the requested endpoint. Skip formal multi-skill ceremony unless the user asked for it.
- **Ambiguous, multi-file or behaviour-changing tasks:** use the sibling skills below by opening their `SKILL.md` files relative to this file, with `review-loop` at the **Standard** tier.
- **High-risk or irreversible tasks** (data migrations, auth or permissions, concurrent writes, public security boundaries, coordinated rollouts): run the full sequence below with `review-loop` at the **Complex** tier.

When running the staged workflow, each stage consumes the prior stage's evidence. Keep the brief, findings and current revision in the existing task or session so another model can take over from that record.

1. Use [scope-task](../scope-task/SKILL.md) to identify the acceptance criteria and affected entry point. On takeover, first inspect the issue, branch, current diff, existing checks and outstanding review. Carry forward evidence that still applies.
2. Use [verify-change](../verify-change/SKILL.md) to implement and exercise the change. For an existing candidate start by assessing it. Reuse the repo's own development tools and applicable local skills. Prefer fixing a class of defect in the codebase (types, static rules, property or regression tests, removing dead patterns) over adding prose rules or manual checklists.
3. Use [review-loop](../review-loop/SKILL.md) on the candidate. Carry any requested tier and model override into that skill. Stop early when a round is clean. When a complex review is missing a provider or has unresolved blockers, keep the task open with the next action and withhold readiness or landing. Honour a review-only request by returning findings without editing.
4. For a requested PR use [prepare-pr](../prepare-pr/SKILL.md), then [follow-pr](../follow-pr/SKILL.md). If the requested endpoint is a local handoff, return the review outcome and reproducible evidence here.
5. Where landing or rollout is requested, use [land-change](../land-change/SKILL.md) after the required checks and reviews. Report the last observed state.

When running unattended, report meaningful transitions in the authorised task record or session. Lead each update with task ID, state and who acts next. Include a link or command for the latest evidence. A resumed run should check the current revision and outstanding work before repeating any stage.
