---
name: review-loop
description: Review a candidate diff, validate findings, and iterate fixes and re-review when edits are in scope. Also handles standalone read-only code review.
---

# Review and close findings

Read the task brief, base revision and complete candidate diff, including relevant uncommitted files. Review the actual caller path, changed assumptions, test coverage and plausible regressions. Choose cases that could fail even with the reported checks green.

Use an independent reviewer when available and authorised. Give it the brief, base, candidate and repository guidance. Ask for a concrete failing case and evidence. When using one agent, run a separate review pass and label it self-review. Keep provider and model choices in the session or project settings.

For each finding, record the affected location, triggering condition, impact and evidence. Try to reproduce it or trace the relevant code. Treat a suggestion as blocking only when it can affect correctness, the acceptance criteria or a project requirement. Document why a disputed finding is dismissed or why the owner must decide.

On review-only work, return prioritised findings and coverage gaps. With edit authority, fix confirmed findings, add the smallest check that catches the failure where warranted, and use [verify-change](../verify-change/SKILL.md) to exercise the revised behaviour. Re-read the revised diff for side effects and revisit outstanding findings. Continue until there are no supported blocking findings and the affected checks pass, or until progress requires a specific missing decision, permission or environment. If the same finding recurs without new evidence, surface it with the evidence needed to settle it.

Hand off the reviewed revision or working-tree delta, review method, closed and outstanding findings, and remaining uncertainty. A clean review is one input to the merge decision.
