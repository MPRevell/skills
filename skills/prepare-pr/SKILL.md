---
name: prepare-pr
description: Prepare, open or update a pull request with a reproducible review handoff for the current candidate.
---

# Prepare the pull request

Inspect the remote, target branch, candidate branch, intended commits and working tree. Identify an existing PR for that head and base before opening one. Include only the task's intended changes. Follow the repository's template and contribution rules.

Lead the description with the user-visible problem and outcome. Map acceptance criteria to observed results and reproduction commands or CI links. Record the reviewed revision, deployment considerations where relevant, and checks that still need to run. Link the existing issue when available.

When publication is in scope, push normally, open or update the PR, then read back its URL, base and head SHA. If the remote moved, inspect the divergence and preserve other authors' changes. When the user asked for a draft description only, return the text locally.
