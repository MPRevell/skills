---
name: review-loop
description: Review a candidate using named reviewers and reasoning levels matched to risk. Run tiered review and fix rounds or provide a standalone read-only review.
---

# Review and close findings

Read the brief, repository instructions, base and complete candidate diff, including relevant uncommitted files. Choose the tier by the consequences of a defect. State the tier and one concrete reason. Honour an explicit tier request and surface any higher risk you discover.

- **Routine** covers local, reversible changes with a well-understood contract, such as a copy edit or narrow test correction.
- **Standard** covers ordinary behaviour changes with multiple paths or callers, such as an API option with a compatibility requirement.
- **Complex** covers changes where a missed interaction can cause lasting or broad harm, such as a data migration, permission change, concurrent writes or a coordinated rollout. A one-line change can qualify.

Read the [reviewer profiles](references/reviewer-profiles.md) for the named model, reasoning effort, round count and overrides. Record the selection before starting. The implementation model owns fixes. Use a separate reviewer context when available and authorised. Give it the brief, repository guidance, base and candidate, and keep review read-only. The coordinator records whether the reviewer worked independently of the author. A single-agent host can perform labelled self-review. On resume, recover the tier, remaining rounds and ledger from the task record.

## Run the rounds

A round is one review of an identifiable candidate followed by the author's disposition of its findings. Use the planned number of rounds even if the first pass is clean. Give each pass a different question.

1. **Every tier.** Trace the actual user or system entry point. Which acceptance criterion, existing caller or regression case could still fail?
2. **Standard and complex.** Recheck fixes from round one against the changed code. Challenge neighbouring callers, compatibility, boundaries and failure handling. Where round one was clean, probe the least-tested assumption.
3. **Complex.** Review the final integrated diff. Exercise the highest-impact failure scenario and assess detection and recovery where relevant. A fresh reviewer context can challenge assumptions shared by the author and earlier reviews.

For each finding, cite the location, trigger, impact and evidence. Validate it through a reproducer or code trace. Keep a short ledger of accepted, dismissed and unresolved findings with reasons. With edit authority, fix confirmed defects, add a targeted regression check where warranted and use [verify-change](../verify-change/SKILL.md) on the revised behaviour. Pass the new revision or exact working-tree delta, evidence and open findings to the next round. For a review-only request leave the candidate intact and return findings to its owner.

If the last planned round produces a fix, run one focused confirmation on the revised candidate. If that confirmation finds another blocker, report it and hand off for a further decision. A material change of scope during review warrants reclassification and renewed coverage of affected areas. Preserve prior findings and identify which evidence remains applicable.

## Handoff

Lead with the decision and current revision. Include the tier, rounds completed, actual reviewer or self-review method, model and effort as observable, and outstanding findings or checks. Mark review complete only when all planned rounds covered their questions, the current candidate has been reviewed after the last edit, and supported blockers are closed with evidence. When the task ends early, report the rounds and coverage still outstanding. Project CI and required human approvals retain their own status.
