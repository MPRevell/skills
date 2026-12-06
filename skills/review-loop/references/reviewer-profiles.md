# Reviewer profiles

Choose the column for the host running the review. These are library defaults. An explicit task override takes precedence over a project's review profile, which takes precedence over this table, within the host's allowed models. An override can specify one reviewer or a sequence by round. Keep project-specific selections in existing project instructions.

| Tier | Codex reviewer and reasoning effort | Claude Code reviewer and effort | Planned rounds |
| --- | --- | --- | --- |
| Routine | `gpt-6.2-sol` medium | `sonnet` medium | 1 |
| Standard | `gpt-6.2-sol` high | `sonnet` high | 2 |
| Complex | `gpt-6.2-astra` xhigh | `opus` high | 3 |

Select the named reviewer and effort explicitly with the host's model and effort controls on each dispatch. Claude Code's Sonnet and Opus aliases follow the installed host's mapping. Pin the resolved model ID in a project override for repeatable comparisons. When the runtime reports only the requested alias or effort, label it requested. An unreported setting is unknown.

For another host use its configured reviewer and supported reasoning settings. If the preferred combination is unavailable, use an authorised project fallback or a labelled self-review to keep gathering evidence. Report the substitution. If an explicit reviewer or independent approval is required and unavailable, keep that requirement outstanding. Use a second provider only where the task data may be sent to it.
