# Personal engineering skills

Start with **deliver-task** for a complete engineering task. Each stage is also a skill you can invoke on its own. The workflow uses the current agent and the project's existing test runner, review tools, forge and release pipeline.

> Use deliver-task for issue 42. Fix the export dropping empty rows, open a PR, and follow CI and review until it is ready for me to merge.

## Skill dictionary

| Skill | When to invoke it | What the next stage receives |
| --- | --- | --- |
| [deliver-task](skills/deliver-task/SKILL.md) | Take a task from issue or existing branch to a specified endpoint | Local handoff, ready PR, merged commit or verified rollout, as requested |
| [scope-task](skills/scope-task/SKILL.md) | Turn a request into a small testable change | Acceptance examples, entry point, scope and proof plan |
| [verify-change](skills/verify-change/SKILL.md) | Implement a change and prove its behaviour, or verify an existing candidate | Candidate revision or delta, observed outcomes, checks and gaps |
| [review-loop](skills/review-loop/SKILL.md) | Review a diff, fix confirmed findings when authorised, then re-review | Findings with dispositions, review method and reviewed revision |
| [prepare-pr](skills/prepare-pr/SKILL.md) | Draft, open or update the task's PR | Reviewer brief, base and head, PR link when published |
| [follow-pr](skills/follow-pr/SKILL.md) | Watch CI, review threads and approvals on an open PR | Current merge readiness or blocker tied to the latest head |
| [land-change](skills/land-change/SKILL.md) | Land a reviewed PR or confirm a requested rollout | Merged commit, and deployed revision and smoke result when requested |

**Typical routes**

- **Fix locally.** Scope → implement and verify → review → fix and re-verify any findings → handoff.
- **Prepare for my merge.** Run the local route → open or update PR → follow required checks and review. New findings return to the review loop. Finish with the PR link and its current gates.
- **Take over a PR.** Recover its brief, head and outstanding threads → review and verify the existing candidate → update the same PR → follow it to the requested endpoint.
- **Land and confirm.** Once the specified PR is ready, use the normal merge or merge queue. Follow the existing deployment pipeline and check the released behaviour when rollout is in scope.

For a review-only request, invoke **review-loop** directly. For a model handoff, give the next agent the task brief, base and candidate revision, open findings and evidence. Small, CI-gated edits can skip formal review ceremony unless requested; standard tasks can use a single pass or labelled self-review; complex tasks require paired independent OpenAI and Anthropic reviews and stop early once clean. The composition pattern draws on [tstack](https://github.com/t3dotgg/tstack).

## Use it on either laptop

Clone this repository to a stable location. Any agent with file access can start by reading `skills/deliver-task/SKILL.md` and following its relative links. For discovery in Codex and Claude Code, run this from the repo root. It links each missing skill and reports an existing destination that points elsewhere.

```sh
for destination in "$HOME/.agents/skills" "$HOME/.claude/skills"; do
  mkdir -p "$destination"
  for skill in "$PWD"/skills/*; do
    link="$destination/${skill##*/}"
    if [ -e "$link" ] || [ -L "$link" ]; then
      [ "$skill" -ef "$link" ] || echo "Existing skill at $link; inspect before using"
    else
      ln -s "$skill" "$link"
    fi
  done
done
```

Start a new agent session after installation. On a managed laptop, use its approved client and installation scope. Keep project commands, credentials, evidence and issue links in the corresponding project.

## Supervise from a phone

Use the existing issue or PR as the record for each task. To get an overview on GitHub, assign your active issues to yourself and bookmark the [assigned issues view](https://github.com/issues/assigned). Use the project's existing status field or labels for **running**, **blocked** and **ready for review**, and close the issue when the project considers it done. For a project using another tracker, use its equivalent view. When authorising an agent to update the tracker, specify the issue and ask for updates at these transitions. A short update should tell you what happened and who acts next.

For live steering on an iPhone, use one Rex session per task. From the project checkout, start the agent with a recognisable task identifier:

```sh
rex new export-42 --cwd "$PWD" -- codex
```

Substitute your chosen agent command. On a personal Mac, Rex's Tailscale controls include `rex server tailscale on` and `rex server tailscale pair`. Complete sign-in and scan the pairing QR locally. Open the same session on the phone to ask a question or change direction. On Android, an SSH client over Tailscale can attach to an existing `tmux` session on an SSH-enabled host. Use the work laptop's approved remote access method. A PR comment reaches a running terminal agent only if an integration delivers it or the agent reads it.

**Phone acceptance check.** Start a disposable task on the laptop, disconnect the phone from Wi-Fi, find the task, ask the running agent to repeat a unique phrase, and confirm the reply in the same laptop session. Open the task's evidence from the phone. This tests live input and review access independently. [Rex](https://www.superlogical.com/rex) · [SSH over Tailscale](https://tailscale.com/docs/features/tailscale-ssh) · [GitHub Mobile](https://docs.github.com/en/get-started/using-github/github-mobile)

## Choose a model using evidence

The review loop uses two tiers and stops early as soon as a pass returns no blocking findings: **Standard** runs one pass (plus one focused confirmation only if blockers were fixed), and **Complex** runs one paired pass across OpenAI and Anthropic in parallel (plus one paired confirmation only if blockers were fixed). A clean complex review costs two reviewer calls instead of six, and a fix-and-confirm cycle caps at four calls before escalating to the owner. Edit the [reviewer profiles](skills/review-loop/references/reviewer-profiles.md) to change named models and reasoning settings for either client. For example, ask "Use review-loop at the complex tier for this migration, then report the findings and fixes." The [CLI defect trial](evals/cli-lines/README.md) gives you a reproducible first comparison. For an actual routing decision, add representative tasks from that stage, repeat them on fresh checkouts, and compare correctness, diff restraint, unsupported claims, reviewer time, latency and cost where available. Keep each work project's cases and results in its approved environment.
