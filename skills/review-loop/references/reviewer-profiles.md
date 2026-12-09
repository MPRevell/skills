# Reviewer profiles

For standard reviews, choose the column for the host. For complex reviews, use both columns in parallel, regardless of which host coordinates the task. Stop as soon as a pass has no blocking findings; run a confirmation pass only after fixing blockers. These are library defaults. An explicit task override takes precedence over a project's review profile, which takes precedence over this table, within the host's allowed models. An override can select different models or efforts within either provider. The complex tier requires both providers even when one model is overridden. Keep project-specific selections in existing project instructions.

| Tier | Codex reviewer and reasoning effort | Claude Code reviewer and effort | Round budget |
| --- | --- | --- | --- |
| Standard | `gpt-6.2-sol` high | `sonnet` high | 1 pass (+1 confirmation if blockers fixed) |
| Complex | `gpt-6.2-astra` xhigh | `opus` high | 1 paired pass (+1 paired confirmation if blockers fixed) |

Select the named reviewer and effort explicitly with the host's model and effort controls on each dispatch. Claude Code's Sonnet and Opus aliases follow the installed host's mapping. Pin the resolved model ID in a project override for repeatable comparisons. When the runtime reports only the requested alias or effort, label it requested. An unreported setting is unknown.

For another host use its configured reviewer and supported reasoning settings. For standard reviews, an authorised fallback or labelled self-review can keep the review moving. For complex reviews, any model substitution must retain its provider, and each slot needs an actual review response. Report the substitution. If an explicit reviewer or independent approval is required and unavailable, keep that requirement outstanding. Use a second provider only where the task data may be sent to it.

## Dispatch from either laptop

Prefer native reviewer dispatch when it can select the required provider and reasoning level. With both authenticated CLIs available, a coordinator can also run these from the project checkout with the same input file. The packet contains the round question, revision, brief and relevant code or diff. Use the model and effort from the active profile.

```sh
codex exec --ephemeral --sandbox read-only --model gpt-6.2-astra -c 'model_reasoning_effort="xhigh"' - < review-packet.txt
claude -p --model opus --effort high --no-session-persistence --tools '' --strict-mcp-config --output-format json < review-packet.txt
```

Check the exit status and returned review content. For Claude JSON check `is_error` and inspect the model usage metadata when present. A login error, empty response or tool acknowledgement leaves the slot pending. For a packet-only review, independently run the proposed reproducer before treating a claimed result as observed.
