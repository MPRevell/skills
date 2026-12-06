---
name: scope-task
description: Turn an engineering request into testable acceptance criteria and a proportionate implementation plan, or reconstruct the brief from an existing change.
---

# Scope the task

Read the issue, repository guidance and nearest existing implementation. Trace the entry point a caller actually uses and one neighbouring behaviour that must survive the change. For a bug, write down an input, the observed result and the expected result. For a feature, use a concrete example. For a refactor, identify a behaviour comparison.

Check whether existing code, configuration or a smaller edit already meets the need. Capture the chosen approach and the check that would disprove it. If an unresolved decision changes user-visible behaviour, ask the owner. Keep a small task's brief in the session. For a larger task, split into independently verifiable slices and start with the first usable path.

Hand off the goal, scope, acceptance examples, relevant entry points, available checks and any outstanding decision. Reuse an existing issue or plan when it already contains these.
