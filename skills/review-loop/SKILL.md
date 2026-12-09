---
name: review-loop
description: Review a candidate using named reviewers and reasoning levels matched to risk. Run tiered review and fix rounds or provide a standalone read-only review.
---

# Review and close findings

Read the brief, repository instructions, base and complete candidate diff, including relevant uncommitted files. Choose the tier by the consequences of a defect. State the tier and one concrete reason. Honour an explicit tier request and surface any higher risk you discover.

- **Standard** covers ordinary behaviour changes with multiple paths or callers, such as an API option, UI logic change or multi-file fix. (Skip independent review for trivial, reversible edits already proved by automated gates unless review was explicitly requested.)
- **Complex** covers changes where a missed interaction can cause lasting or broad harm, such as a data migration, permission change, concurrent writes, public security boundary or coordinated rollout. A one-line change can qualify.

Read the [reviewer profiles](references/reviewer-profiles.md) for the named model, reasoning effort, round budget and overrides. Record the selection before starting. The implementation model owns fixes. Use a separate read-only reviewer context when available and authorised. Give it the brief, repository guidance, base and candidate. The coordinator records whether the reviewer worked independently of the author. For standard changes a single-agent host can perform labelled self-review. On resume, recover the tier, round state and ledger from the task record.

## Run the review

A pass covers one identifiable candidate and ends with the author's disposition of the findings. **Stop early as soon as a pass returns zero blocking findings.** Never run extra rounds just to fill a quota.

1. **Initial pass (Standard: 1 pass; Complex: 1 paired pass).** Trace the actual user or system entry point. Check which acceptance criterion, invariant, neighbouring caller, boundary or failure path could still fail. For Complex changes, also exercise the highest-impact failure scenario and assess detection and recovery.
2. **Confirmation pass (only if the initial pass fixed blockers).** Recheck the fixes and affected callers on the revised candidate. If confirmation still finds a blocker, stop and hand off to the owner for a decision rather than looping further.

**Complex paired pass.** Freeze the candidate at a commit or capture a digest of the complete working-tree delta, including relevant new files. Send both reviewers (one OpenAI, one Anthropic) the same brief, base, candidate and prior dispositions in fresh read-only contexts. Dispatch in parallel where available, keeping each reviewer blind to the other's current verdict until both reports arrive. A host that can dispatch only its own models can use the other approved client or hand off the same packet for review there.

Track each report by pass, candidate identifier, provider, requested model and effort, reported model when available, and verdict. Merge duplicate findings while preserving attribution. Investigate a finding raised by either reviewer even if the other passed the change. Settle disagreement with a failing case, observed behaviour or code trace. Carry unresolved material uncertainty forward as a blocker.

If one provider is unavailable or the project restricts sending it the candidate, retain the completed report and mark the pass partial. Resume the missing review against that same snapshot. If the candidate changes first, get both reviews on the replacement candidate. A second same-provider model or self-review can offer useful evidence but cannot fill the missing provider slot. Report the missing review and withhold a complex-tier readiness recommendation until coverage is complete.

**Blocking evidence bar.** A finding blocks only when it cites location, trigger, impact and concrete evidence (a failing case, broken invariant or verified code trace), never speculative "what ifs". Keep a short ledger of accepted, dismissed and unresolved findings with reasons. With edit authority, fix confirmed defects by tightening a deterministic check (type, static rule, property or regression test) whenever possible, and use [verify-change](../verify-change/SKILL.md) on the revised behaviour. For a review-only request leave the candidate intact and return findings to its owner.

A material change of scope during review warrants reclassification and renewed coverage of affected areas. Preserve prior findings and identify which evidence remains applicable.

## Handoff

Lead with the decision and current revision. Include the tier, passes completed, actual reviewer or self-review method, model and effort as observable, and outstanding findings or checks. Mark review complete only when the current candidate has passed review after the last edit and supported blockers are closed with evidence. When the task ends early, report the coverage still outstanding. Project CI and required human approvals retain their own status.
