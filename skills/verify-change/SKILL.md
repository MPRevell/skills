---
name: verify-change
description: Deliver or assess a software change against observable acceptance criteria and give the reviewer reproducible evidence for a merge decision. Use for implementation or review tasks that need end-to-end verification.
---

# Verify a change

1. Translate the request into observable outcomes. Identify the entry point the user or calling system actually uses. Inspect the nearest implementation, repo instructions and existing checks. Resolve ambiguity from those sources where possible. Ask when two plausible interpretations would change the outcome.
2. Choose the smallest change that meets those outcomes. For a defect, try the failing case before editing and capture the observed result. For a review-only request, exercise the candidate as supplied and report findings. Identify a neighbouring behaviour worth preserving.
3. Exercise the same entry point on the candidate. Use representative input and assert the output or side effect a caller sees. Run relevant existing checks. Add a regression test when the suite could stay green with the original defect. For a change spanning services, identify which dependencies were real, substituted or unavailable.
4. Read the final diff for unintended effects. For a change that affects stored data, permissions, rollout order or external side effects, check the relevant failure path and explain how an operator could detect or recover from a bad rollout. Use existing project review and CI requirements. After a fix or rebase, check which evidence still applies to the final revision.
5. Give a merge recommendation with evidence someone else can reproduce. Lead with the decision or blocker. Include the tested revision (or describe uncommitted changes), each outcome and its observed result, the command or check link, and any material uncertainty. Call out pending required CI or reviews. Distinguish local proof, merge readiness and observed production behaviour. Merge or deploy only within the user's authorization.

For a longer task, use its existing issue, PR or agent session for updates. At a state change, give the task identifier, current state, latest evidence and next action or decision needed. When a handoff is needed, include the revision and the next command so another model can resume. Use the project's authorised communication channels. Keep work evidence with the work project.
