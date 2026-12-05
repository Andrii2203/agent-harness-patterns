# Harness audit checklist

One question per pattern. Answer each with **yes**, **partly** or **no**, plus the evidence: a file, a hook or a number. A "yes" with no evidence counts as "no" (pattern 9).

| # | Pattern | Question | Evidence to look for |
|---|---|---|---|
| 1 | Map, not manual | Is the always-loaded instruction text short, around 100 lines or less in total? Does every line prevent a failure the agent would otherwise make? Has the file been compared against running without it? | Line count of the root file plus memory indexes. The failure behind each line. A with/without run on your own tasks (success and cost). |
| 2 | Just-in-time context | Does the agent pull details through search and links instead of getting them pre-loaded? Is every index justified by a measurement? | Root file points to files. Any vector or RAG index has a recorded reason. |
| 3 | Few, high-signal tools | Can you say in one sentence when to use each tool? Are large outputs capped or offloaded to files? | Tool list, response limits, file offload. |
| 4 | Ratchet | Does every rule trace back to a real failure? Is there a place where failures are recorded? | Lessons or incident file with dates and the check that was added. |
| 5 | Prune | Has any component been removed or re-tested since the last model change? | Date of last removal and its measured effect. |
| 6 | Enforce, don't ask | Are deterministic rules (format, lint, types, forbidden actions) enforced by hooks, permissions or CI, not by prose? Is each gate tested both ways (must fire / must not fire)? Does it cover shell writes, and does it fail closed when it crashes? | Hook and permission config. Each rule marked "enforced by …" or "text only". Gate test cases. Behavior when the hook script errors. |
| 7 | Separate judge | Is work approved by something other than the context that produced it? | Tests or CI, a reviewer agent with a rubric, or a human. |
| 8 | Protected expectations | Can the agent make a failing check pass by editing the check? | Checks on a protected branch or path, or a hash verified by a hook. |
| 9 | Evidence, not claims | For the last finished task, can you see what was run, on which version of the work, and what it returned? | Verification log, "how verified" stamp, test report tied to a commit. |
| 10 | Sensor cadence | Do you know whether your model needs checks during the work or only at the end? | Runs measured both ways. |
| 11 | Evals from real failures | Is there a task set built from real failures? Is each task run several times (3+), and is every change compared with a rerun of the unchanged setup against a threshold set in advance? | Eval set, run counts, the pre-set threshold, before/after numbers with cost. |
| 12 | Read the transcripts | Are raw transcripts kept unchanged? Has someone read full transcripts of "successful" runs recently? Does a script flag errors and "unable to access"? | Transcript storage and retention, review log or a transcript scanner. |
| 13 | Files as state | Could a fresh session continue the work from files alone? Is always-loaded memory size-limited, and does someone review what gets written into it? | Progress file, task list, append-only log, git history. Memory file size and its write/review path. |
| 14 | Single agent by default | Does each subagent have a clear reason: context isolation, parallel read-only work, or judging? Did any multi-agent setup beat a single agent on your tasks? | Subagent definitions and what they return. A single-vs-team comparison. |
| 15 | Human attention | Is every interruption of the human a real decision, approval, or a notification they asked for? Are notifications in their own channel? | Count of interruptions per day, by type. |
| 16 | Retries and budget | Is there a hard retry limit (2–3) and a budget cap per task, enforced in code? | Config or hook with the limits. |
| 17 | Irreversible actions | Do payments, deletions, external messages and production changes go through a gate the agent can't skip? Are most rules decisive (allow / deny) rather than "ask"? | Permission rules, a confirmation tool, an audit log. Share of prompts that get approved. |
| 18 | Sandbox and secrets | Does the agent run with least privilege? Are secrets out of its reach? Are goals stated with limits? | Sandbox or permission config, secret storage, task wording. |
| 19 | Don't roll your own | Is the agent loop an existing harness or SDK, pinned as a dependency? | Dependency file, or a written reason for a custom loop. |
| 20 | Change like code | Is every harness change one edit with a written target failure and prediction, kept only if the regression set shows no regression? | Harness change log in version control: date, edit, target, prediction, result. |

## Scoring

Do not add up a score. The useful output is the list of **no** and **partly** answers, ordered by how much human attention or risk each one costs you. Fix one, measure it (pattern 11), then move to the next.
