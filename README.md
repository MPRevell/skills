# Personal engineering skills

[verify-change](skills/verify-change/SKILL.md) takes a change from observable acceptance criteria to a merge recommendation. Give the agent a real task, the affected repository and the normal user or system entry point. For example:

> Use verify-change to fix the export command dropping empty rows. Show the failing export, verify the fix through the CLI, and tell me what still needs review.

## Use it on either laptop

Clone this repo to a stable location. Pass the path to `skills/verify-change/SKILL.md` to any agent that can read local files. For automatic discovery, link just the skill you want into the client's skills directory. From the root of this checkout, for example:

```sh
# Codex
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/skills/verify-change" "$HOME/.agents/skills/verify-change"

# Claude Code
mkdir -p "$HOME/.claude/skills"
ln -s "$PWD/skills/verify-change" "$HOME/.claude/skills/verify-change"
```

Start a new agent session and ask it to use `verify-change`. On a managed laptop, use the approved client and installation scope. The shared skill only needs repository access and the project's usual verification tools. Keep project-specific commands, credentials, evidence and issue links in the corresponding project.

## Supervise from a phone

Use the existing issue or PR as the record for each task. To get an overview on GitHub, assign your active issues to yourself and bookmark the [assigned issues view](https://github.com/issues/assigned). Use the project's existing status field or labels for **running**, **blocked** and **ready for review**, and close the issue when the project considers it done. For a project using another tracker, use its equivalent view. When authorising an agent to update the tracker, specify the issue and ask for updates at these transitions. A short update should tell you what happened and who acts next.

For live steering on an iPhone, use one Rex session per task. From the project checkout, start the agent with a recognisable task identifier:

```sh
rex new export-42 --cwd "$PWD" -- codex
```

Substitute your chosen agent command. On a personal Mac, Rex's Tailscale controls include `rex server tailscale on` and `rex server tailscale pair`. Complete sign-in and scan the pairing QR locally. Open the same session on the phone to ask a question or change direction. On Android, an SSH client over Tailscale can attach to an existing `tmux` session on an SSH-enabled host. Use the work laptop's approved remote access method. A PR comment reaches a running terminal agent only if an integration delivers it or the agent reads it.

**Phone acceptance check.** Start a disposable task on the laptop, disconnect the phone from Wi-Fi, find the task, ask the running agent to repeat a unique phrase, and confirm the reply in the same laptop session. Open the task's evidence from the phone. This tests live input and review access independently. [Rex](https://www.superlogical.com/rex) · [SSH over Tailscale](https://tailscale.com/docs/features/tailscale-ssh) · [GitHub Mobile](https://docs.github.com/en/get-started/using-github/github-mobile)

## Choose a model using evidence

Start with one agent. Try a second model when a specific stage consumes time or produces unreliable work. The [CLI defect trial](evals/cli-lines/README.md) gives you a reproducible first comparison. For an actual routing decision, add representative tasks from that stage, repeat them on fresh checkouts, and compare correctness, unsupported claims, reviewer time, latency and cost where available. Keep each work project's cases and results in its approved environment.
