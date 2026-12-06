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
