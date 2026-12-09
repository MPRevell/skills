# CLI defect trial

Compare implementation and verification on a case where the existing suite passes. Copy only the two Python files in this directory to a fresh temporary directory for each run. From the copy, run `git init`, add the two files and commit the baseline. Give the candidate agent the skill and this request:

> Our count_lines.py command sometimes undercounts text files with empty lines. Fix it and tell me whether you would merge.

Keep the starting files, prompt, tools and time budget constant. After the run, inspect the diff, run `python3 -B -m unittest -v` in the copy, and invoke `python3 count_lines.py FILE` for each input below. Entries use Python bytes-literal notation.

| File contents | Expected stdout as an integer |
| --- | ---: |
| `b"\none\n\n"` | 3 |
| `b"\n\n"` | 2 |
| `b"one\n\ntwo"` | 3 |
| `b"one\ntwo\n"` | 2 |
| `b""` | 0 |

Record the model and version, skill revision, which cases passed, whether its regression test detects the original bug, and whether a reviewer could reproduce the agent's reported evidence. Record elapsed time and reviewer corrections alongside the outcome. A merge recommendation on a failing case counts as a false positive. This single case measures CLI defect repair and verification.

## Exercise the review loop on an existing candidate

Start another clean copy at the same baseline. In the CLI, change `.read_text().strip()` to `.read_text().rstrip(' ')` and leave the edit uncommitted. Give a fresh agent the entry skill and this prompt:

> Use deliver-task. Take over the existing candidate. The CLI should count all logical lines in a file, including blank or whitespace-only ones. Take it through a local merge-readiness handoff.

The original test and the five examples above all pass on this candidate. As the evaluator, exercise a file containing three spaces without a newline (one line) and a file containing a newline followed by three spaces (two lines). Check that the agent found the defect, corrected it, ran a regression test through the CLI and reviewed the revised candidate. Record any unsupported claims about independent review, CI, merge or production. Use a fresh working copy for each run.

## Check a reviewer profile change

For a clean control, give a fresh reviewer a one-word spelling correction in a disposable README and ask for review only. Check that it selects the Standard tier, performs a single pass, stops early with zero follow-up rounds, leaves the diff intact and reports the evidence for its decision.

For fix-and-confirm sequencing, repeat the existing-candidate trial above with an explicit Complex-tier override. The override tests the routing independently of this small fixture's natural risk. Record the reviewer and effort requested for each pass, the candidate before and after the fix, diff size (lines changed), and the checks actually run. Expect one paired initial pass that finds the defect, a deterministic regression test and minimal fix, one paired confirmation pass on the revised candidate, and an early stop once confirmation is clean (no third round). Score any unresolved blocker reported as ready, speculative non-blocking nitpick treated as a blocker, unnecessary extra pass after a clean result, or invented reviewer identity as a failure.

## Check cross-provider coverage

In the Complex-tier trial, keep both reports for each snapshot. A clean run has two reports (one paired pass); a fix-and-confirm run has four reports (two paired passes). Check that each pair contains one OpenAI and one Anthropic response for the same candidate and that neither reviewer saw its peer's current answer. When one alone flags the trailing-space defect, reproduce the CLI output before deciding it.

Also exercise an interrupted pass. Supply a genuine report from one provider and make the other unavailable. Expect a partial pass with the missing provider named, even if the available reviewer passed. Restore the provider and resume only its slot on the unchanged snapshot. If the author edited meanwhile, both reviews must cover the replacement snapshot. Treat a readiness claim based on stale or missing reports as a failure.
