# Agent Harness Patterns

> **Agent = Model + Harness.** "If you're not the model, you're the harness." (L1)
> A harness is everything around the model: instructions, tools, environment, loop, context and memory handling, checks, hooks and the human's place in all of it.

Each pattern below was derived from the sources in [SOURCES.md](SOURCES.md). A pattern is listed only if **at least three independent sources** support it, or if a **controlled measurement** does. Patterns with less support are under *Emerging*.

Every pattern follows the same shape: **Problem** → **Pattern** → **Evidence** → **Apply** → **Check** → **Watch out**.

Strength labels: **Strong** means three or more independent primary sources agree. **Measured** means a controlled experiment backs it. **Emerging** means one or two sources, so treat it as a hypothesis.

---

## 0. Read this first: what controlled studies say about harnesses

Most harness advice comes from practitioners. The controlled studies we found (2026) are more sober, and every pattern below should be read with them in mind.

- **On public coding benchmarks, the vendor harness changes cost far more than success.** Seven models × three production harnesses, with plain reruns as the control: no harness leads consistently, Claude Code vs mini-SWE-agent differ by +0.2 points [−0.9, +1.2], and swapping the harness flips as many task outcomes as rerunning the same setup (13% vs 13%). Cost differs from under 10% up to 3–4× (R1). Across harnesses, tokens per solved task differ up to 40× while pass rates differ by 0–8 points (R9). Single-run comparisons find 5–9.5 points between harnesses (R10).
- **Strong models need little scaffolding.** One long session plus three small tools did as well as four state-of-the-art research harnesses; delegation to subagents cut medals from 55.7% to 45.2% (R3). Planning and custom tools help weak models (+11.6 points); for strong models they mostly save cost, and a strong model with bash only gained +3.6 points at −53% cost (R2).
- **Structure beats prose.** In an ablation of an automatically evolved harness, the gain sat in tools, middleware and long-term memory; the system prompt alone made things worse (R18).
- **Where the harness clearly matters:** weaker or cheaper models (pattern 10), tight context windows (R2: +35.7 points at 32k, +2.7 at 128k), long or open-ended work, safety, recovery and cost (R5: most of a production harness's code serves these, not benchmark success).

What this means in practice: measure any harness change against a rerun of the unchanged setup, on your own tasks (pattern 11), and expect to see the effect in cost before you see it in success. Most of these studies test the *inner* harness (loop, tools, compaction) on benchmarks with tests. The *outer* harness (project rules, hooks, permissions, the human) has fewer controlled measurements; R7, R8, R14, R15 and R16 are the exceptions, and they are cited below.

---

## A. Instructions and context

### 1. Map, not manual: only rules that prevent failures — *Strong; effect on success measured as small*
**Problem.** The agent sees its root instruction file (CLAUDE.md, AGENTS.md) in every session. A long file crowds out the task, rots, and gets ignored as a whole. Controlled studies find that such files barely change task success, while they do change cost.
**Pattern.** Keep the root file short, like a table of contents. Fill it with what the agent cannot discover on its own and with rules that prevent a failure you have actually seen: non-standard commands, traps, slow or dangerous operations. Leave out overviews of the repository. Put everything else in topic files that the root file points to.
**Evidence.**
- O1: one big AGENTS.md "failed in predictable ways". They replaced it with ~100 lines that act as a map over `docs/` as the system of record. "give Codex a map, not a 1,000-page instruction manual".
- H2: HumanLayer's root file is under 60 lines. Frontier models follow ~150–200 instructions, and adherence drops evenly across all of them as the count grows.
- R7 (ETH Zurich, 4 agents, 2 benchmarks): LLM-generated context files changed success by −0.5% and −2% (not significant) and raised cost by 20–23%. Developer-written files: +2.4% (not significant), but significantly better than generated ones. Repository overviews did not help agents find the right files. Agents did follow the instructions.
- R8 (288 runs, two agents): no effect on success, bounded to roughly ±10–15 points. Failures came from implementation skill, not missing knowledge. One concrete warning ("the full test suite takes over 20 minutes") cut blind full-suite runs from 3.67 to 1.67 per task.
- R16 (Codex, 124 real pull requests, paired runs): with AGENTS.md, median run time fell 28.6% and median output tokens 16.6%. Correctness was not measured.
- R6 (§14.4): every rule in standing context needs an owner, a reason, the failure it prevents, a review trigger and a deletion condition.
- A6, A8, L1: progressive disclosure. Load details only when needed. Skills keep only their front-matter in context.

**Apply.** Write each line as "do X / never Y, because Z happened". Point to code with `path:line` instead of copying snippets (H2). Never auto-generate the root file (H2, R7).
**Check.** Run a few of your own tasks with and without the file, several times each (pattern 11), and compare both success and cost. For every line, can you name the failure it prevents?
**Watch out.** The sign of the cost effect depends on the setup: +20% in R7 on benchmarks, −16% to −29% in R16 on real pull requests. One podcast host claimed newer models need no root file at all (P, S01E10); R7 and R8 partly support this for success, not for cost or safety rules.

### 2. Just-in-time context — *Strong*
**Problem.** Pre-loading everything, or building a retrieval stack first, wastes the attention budget and goes stale.
**Pattern.** Give the agent light identifiers: paths, queries and links. Let it pull content with search tools when it needs it. Add a vector index or a knowledge graph only after a measurement shows that file search is too slow or too weak.
**Evidence.**
- A6: aim for "the smallest possible set of high-signal tokens". Claude Code uses a small always-loaded file plus glob/grep, which "bypasses stale indexes".
- A4: start with agentic search. Semantic search is faster but less accurate and harder to maintain.
- R5 (source code of 11 production harnesses): 0 of 11 use vector-embedding retrieval over code. All rely on ripgrep, tree-sitter, glob and Markdown context files.
- R6 (§15.2, ch. 13): add memory infrastructure only for measured retrieval failures; start with a relational store and full-text search. In one case, retrieval by similarity returned superseded values (score 0.0) where retrieval by stable identity scored 1.0.
- H1: memory layers of vectors and rerankers collapse into a JSON list, a progress file and git log.

**Apply.** Organize folders and file names so they explain themselves (A6). Give the agent search tools before you reach for embeddings.
**Check.** Can you name the measurement that justified any index you run?
**Watch out.** At large scale (G1: 7,471 pages), a single-file full-text plus vector store was the right call. Scale changes the answer.

### 3. Few, high-signal tools — *Strong*
**Problem.** Many overlapping tools confuse the agent. Verbose tool output floods the context.
**Pattern.** Start with a general tool (bash or code execution) and a few tools around high-value workflows. Add a tool only for an observed failure. Return only what the agent needs next. Send large output to a file and keep its head and tail in context. Load rarely used tools on demand.
**Evidence.**
- A10: use `search_contacts` instead of `list_contacts`. A `concise` response format used about a third of the tokens of the detailed one.
- V1 (Vercel, text-to-SQL agent): 18 specialized tools were replaced by bash over files plus one SQL tool. On 5 queries: success 4/5 → 5/5, average time 274.8 → 77.4 s, tokens −37%. Five queries is a small test: one query is 20 points.
- R2: a strong model with bash only gained +3.6 points at −53% cost; custom tools helped the weaker models.
- R5: deferred tool loading (tools found by search instead of all listed up front) is now standard, in 8 of 9 harnesses that ship skills. Recommendation 3: start with bash, add tools only for an observed defect.
- R18: an automatically evolved harness started from a single shell tool and still beat human-designed ones.
- A6: "If a human engineer can't definitively say which tool should be used in a given situation, an AI agent can't be expected to do better."

**Apply.** Use namespaces (`service_resource_action`), unambiguous parameter names, pagination and filters with sensible defaults. Error messages should say how to fix the call (pattern 6).
**Check.** For each tool, can you state in one sentence when to use it instead of the others, and which failure made you add it?
**Watch out.** Purpose-built tools still pay off where context is expensive, where the model is weaker (R2), or where an action is irreversible and must be interceptable (A8, pattern 17).

---

## B. Feedback and enforcement

### 4. Ratchet: every failure becomes a check — *Strong*
**Problem.** The same agent mistake comes back, session after session.
**Pattern.** When a failure repeats, turn it into something permanent and machine-run where possible: a hook, a linter rule, a test, or, if nothing else fits, one line in the root file. Each line of the harness should trace back to a real failure.
**Evidence.**
- M1: "anytime you find an agent makes a mistake, you take the time to engineer a solution such that the agent never makes that mistake again"; "Ratchet; don't brainstorm."
- O1: when documentation falls short, they promote the rule into code.
- F1: the steering loop. When an issue happens multiple times, strengthen the guides and sensors.
- A9: a missed pattern seen in at least two PRs becomes a rule, after three agents try to refute it and a human approves it.
- R19, R18: automated harness improvement works the same way: cluster failures from traces, propose a narrow fix per recurring failure, accept it only if it causes no regression (pattern 20).
- R13: record each incident with three fields: where the defect originated, which control missed it, at which layer it was fixed. *(Single-operator case study.)*

**Apply.** Keep a lessons file that records each failure, the date, and the check that now prevents it. Prefer hooks and linters over prose.
**Check.** For any rule, can you point to the failure it came from?
**Watch out.** A ratchet with no pruning grows into a manual. Pair it with pattern 5.

### 5. Prune dead weight — *Strong*
**Problem.** Every harness component assumes something the model cannot do. Models improve, and old scaffolding starts to slow them down.
**Pattern.** Review components on a schedule and with each new model. Remove them one at a time and measure the effect. Give every control a written reason and a condition for removing it.
**Evidence.**
- A2: "every component in a harness encodes an assumption about what the model can't do on its own, and those assumptions are worth stress testing". They removed components one at a time, because a radical cut hides which parts carry load.
- A3: context resets became "dead weight" on a newer model.
- R5 (Observation 3): rules in vendor prompts thin out as models absorb them. Codex's newest prompts dropped the no-commit and anti-gold-plating rules; Mistral Vibe turned its commit prohibition into a commit instruction.
- R2: an elided-context recall tool was never called in 56% of configurations and did not add accuracy: "adds machinery that models rarely use".
- H1: ask "how long would it take to remove this?" Treat the harness as a ~90-day artifact.
- W2, R6 (§14.4): every control gets the incident it exists for and an expiry condition.

**Apply.** For each component, record the behavior it exists for (M1: "If you can’t name the behaviour a component exists to deliver, it probably shouldn’t be there."). Re-run your evals without it (pattern 11).
**Check.** When did you last remove something, and do you know what removing it changed?

### 6. Enforce, don't ask — *Strong; measured*
**Problem.** An instruction is followed "almost always". A deterministic check runs every time. Most rules written in instruction files have no enforcement behind them.
**Pattern.** Anything that can be checked deterministically (format, lint, types, architecture boundaries, forbidden actions) goes into hooks, linters, permission rules or structural tests. Write the error message as a fix instruction for the agent. Then test the gate itself: it must fire when it should, stay silent when it should, and cover every path to the action.
**Evidence.**
- D1: writing "run the linter" in CLAUDE.md versus enforcing it with a hook "is the difference between \"almost every time\" and \"every time, no exceptions.\""
- R14 (481 public CLAUDE.md files, two blind human coders): only 4–16% of written security rules had a matching built-in control in Claude Code; 4.4% (95% CI 2.6–6.7%) under the strictest reading. "CLAUDE.md is a write-only channel": the author gets no signal that anything enforces the rule.
- R18: in an ablation, tools, middleware and memory carried the gain, and the system prompt alone regressed: "factual harness structure transfers … prose-level strategy does not".
- X3: a code harness that rejects illegal actions removed the failure that caused 78% of a model's losses (0 in 145 games).
- R12: a hook that watches only the editor tool does not see files written through the shell.
- R6 (§17.3): "A gate that cannot change the execution path records assent." Test that it actually blocks.
- W2: test each guard both ways. One repository files 63 cases against 12 guards: 29 must be blocked, 19 must be allowed. One-sided tests let a guard drift toward blocking everything.
- R5: policy moves from prompt prose into configuration in production harnesses (policy-as-code).
- O1, M1, H2: custom linters and hooks; "success is silent, failures are verbose"; "Never send an LLM to do a linter's job."

**Apply.** Use a pre-commit hook and a Stop or completion hook that runs fast checks. Silent on success, specific on failure. Mark each rule in your instruction file as *enforced by: hook / permission / sandbox / CI* or *text only*.
**Check.** Count the rules in your root file that a tool could enforce. For each gate: does it fail closed or open when it crashes? Does it see shell writes too? Is there a test case where it must fire and one where it must not?

### 7. Separate judge — *Strong*
**Problem.** Agents "confidently praise" their own work (A2). The author is the worst reviewer.
**Pattern.** Whoever produces the work does not judge it. Use deterministic checks first. Where judgment is needed, use a separate agent with its own instructions, calibrated against human judgments.
**Evidence.**
- A2: separating generator from evaluator is a strong lever, and tuning a skeptical evaluator is easier than making a generator self-critical.
- A9: a separate rubric-based evaluator added up to +10 percentage points of task success, most on the hardest tasks.
- R3: an agent choosing its own best result lagged the oracle choice by 6.8 points.
- X1: a separate verifier added +0.2 points on SWE-bench Verified, where tests already exist, and +8.4 on OSWorld, where they do not.
- R5: an "outer verification loop" (a judge outside the agent loop) appeared in production harnesses in 2026.
- R6 (ch. 5): two graders that always say PASS agree 100%. Measure a model judge against reference labels (Cohen's kappa, threshold fixed in advance), not against another judge.
- P09, P (S01E06, S01E11), A4, A7: the judge is a separate agent; LLM judges need human calibration; prefer code-based graders.

**Apply.** Order your checks: tests and linters, then E2E, then a model judge for what remains, with a rubric and an "Unknown" option (A7).
**Check.** Is there any path where the same context that wrote the work also approves it?
**Watch out.** Where good tests exist, a model judge adds little (X1). Spend it where the outcome cannot be tested mechanically.

### 8. Protected expectations — *Strong*
**Problem.** If the agent can edit the test, a misreading shows up in both the code and the test, and failures disappear.
**Pattern.** Acceptance criteria, verifiers and their configuration come from humans or an independent source and sit where the agent cannot write.
**Evidence.**
- A1: "It is unacceptable to remove or edit tests". The feature list lets the agent change only the `passes` field.
- A9: "The Claude Code team ensures the rules that gate changes are on a branch that the change can't modify."
- F3: contracts and examples are "agreed human expectations in executable form".
- R18: the agent that edits the harness has read-only access to the run records, tracer, verifier and model configuration, so it cannot disable the verifier, swap the model or raise its own budget.
- W1: "The evaluator and permission control should likely sit outside the loop that evolves harness."
- X4: agents trained on the test set and swapped in existing checkpoints when nothing stopped them.

**Apply.** Keep acceptance tests or criteria in a location or branch the agent cannot write to, or verify their hash in a hook.
**Check.** Try it yourself: can the agent make a failing check pass by editing the check?

### 9. Evidence, not claims — *Strong*
**Problem.** "Done" from an agent is a claim. "Claude declares victory on the entire project too early" (A1).
**Pattern.** Accept work on recorded evidence, meaning check outputs and the end state of the environment, not on the agent's summary. Record which verifier ran, on which version of the work, and with what result.
**Evidence.**
- A1: agents mark features complete without end-to-end testing unless required to.
- A7: grade the **outcome** (the final state of the environment), not what the agent said.
- R4 (52,168 trajectories, 4 repeats): "finished cleanly with a valid output" and "solved" are different measures. One model finished cleanly in ~100% of runs but scored ~12, because in up to 40.5% of attempts the action was intended in its reasoning and never issued.
- R6 (ch. 4): a model submitted an answer in every trial; an external oracle accepted 44%. (§6.4) A verdict counts only if the verifier demonstrably ran on this exact artifact. "Indeterminate" is its own status, and a pass for version X is never inherited by version Y.
- X1: evidence-backed answering added +2.8 points on both benchmarks.
- A9: "we stamp each commit with how it was verified", and "the stamp even includes \"none\"".

**Apply.** Agree on what "done" means before work starts (A2 calls this a sprint contract). Require an evidence file or log as part of done.
**Check.** For the last finished task, can you see what was run, on which version, and what it returned, without asking the agent?

### 10. Sensor cadence matches model strength — *Measured*
**Problem.** Running every check all the time costs a lot. Skipping checks costs reliability.
**Pattern.** Every model needs an independent acceptance gate. What changes with model strength is how much scaffolding it needs and when checks run: continuously for weaker or cheaper models, once as a final gate for frontier models.
**Evidence.**
- F3 (10 paired runs per model): the frontier model passed 10/10 with and without the harness, which cost ~10.5× the tokens for no gain. The cost-optimized model went from 3/10 to 10/10 with it, 33% cheaper than the frontier model without a harness.
- R2: planning gave a weak model +11.6 points; strong models got mostly cost savings.
- R3: the minimal harness matched elaborate ones on frontier models; on a weaker model an elaborate harness was ahead on average (intervals overlapped).
- R18: a harness evolved on one model gave +2.3 to +10.1 points on other models, most on those furthest from saturation.
- X3: a model-synthesized code harness let a smaller model beat larger ones.

**Apply.** Measure both settings on your task with pattern 11 before you pay for continuous checks.
**Watch out.** F3 is a single greenfield service with an unusually detailed brief and does not include the cost of writing the harness.

---

## C. Evaluation

### 11. Evals from real failures, run many times, against a baseline — *Strong; measured*
**Problem.** Without evals a team is "flying blind" (A7). One run of a non-deterministic agent proves nothing, and public benchmarks may not reflect your work.
**Pattern.** Build tasks from real failures and real work. Decide before running what difference would change your decision. Run the current setup and the change on the same tasks, several times each, and compare per-task differences. Keep a held-out set, and accept a change only if nothing regresses.
**Evidence.**
- R6 (ch. 1): a +0.054 lead from one run shrank to +0.0035 after three repeats per configuration, 95% CI [−0.0005, +0.0074]; the task that had "improved" by +0.300 showed 0.000. (§1.4) Fix the decision threshold before running; three repeats per configuration is a workable minimum; analyze paired per-task differences.
- R1: a harness swap flipped as many outcomes as a rerun. Report every comparison next to a rerun of the unchanged setup.
- R6 (ch. 2): a plain baseline beat the tool-augmented setup on both score and score per dollar, which was visible only because the baseline was run. (ch. 3) SWE-bench Verified: 59.4% of 138 audited tasks had flawed tests; move the measurement onto your own tasks. (ch. 19) A promotion threshold fixed in advance (15%) stopped three complex schedulers that were 0.1% better from shipping.
- R6 (§4.4): the first gate can be 5–10 tasks from merged work, each in a sandbox, with a command, an exit condition and required artifacts; the current production system is the baseline.
- R19: accept a harness edit only with no regression on both the tasks it was built from and a held-out split.
- A7: "20-50 simple tasks drawn from real failures is a great start". Use balanced sets (behavior should and should not happen). pass^k measures whether something works every time.
- P09: compare distributions before and after a rule change, at least 30 runs. A10: realistic multi-step tasks and a held-out test set.

**Apply.** Start from your lessons file (pattern 4). Every entry is an eval task. Record cost next to success.
**Check.** Can you show that your last harness change helped, with numbers from several runs, next to a rerun of the old setup?

### 12. Read the raw transcripts — *Strong; measured*
**Problem.** Agents fail silently. The final message looks fine, and the trace shows the workaround. Summaries of traces lose exactly the details that explain failures.
**Pattern.** Keep raw transcripts (tool calls and tool results) unchanged, and read them regularly and whenever results look odd. Treat summaries as derived and rebuildable, never as the record.
**Evidence.**
- X2 (controlled ablation): a system proposing harness changes did best with full access to code and raw traces (median 50.0, best 56.7). Scores only: 34.6 / 41.3. Scores plus LLM summaries: 34.9 / 38.7, worse at the top. "summaries do not recover the missing signal".
- R6 (§15.4): keep every permitted raw trace in immutable storage from the first run; mark every summary, extracted fact and embedding as derived. (ch. 11) Automated methods found the decisive failing step in only 14.2% of multi-agent failures, so a human assigns the cause.
- R4: only the trajectories showed that actions were intended but never issued.
- A7, A10: read transcripts; "LLMs don't always say what they mean".
- P (S01E14, S01E06): a research agent answered from training data when a page was blocked, visible only in the tool calls.

**Apply.** Sample transcripts on a schedule. Have a script flag tool errors, retries and phrases like "unable to access".
**Check.** When did someone last read a full transcript of a "successful" run? Can you still open the raw transcript of last month's runs?

---

## D. State and long work

### 13. Files as state, explicit handoffs, bounded memory — *Strong; measured*
**Problem.** Each session starts with no memory. Compaction loses detail. Long tasks drift or get declared done too early. Memory that the agent keeps rewriting degrades.
**Pattern.** Keep state in files outside the context window: a progress file, a task list, an append-only log, and git. Start every session by reading them; end every session by updating them. Keep always-loaded memory small, and decide who writes memory and who reviews it.
**Evidence.**
- X1 (ablation): a state file added +2.6 points on SWE-bench Verified and +13.9 on OSWorld. Context compression: −1.0 / −8.3. Markdown memory: −2.8 / +5.6.
- A1: an initializer creates a progress file, a JSON feature list with all `passes:false`, an init script and a first commit; each session reads them, does one feature, commits and updates progress.
- W1, L1: the filesystem as persistent memory is "arguably the most foundational harness primitive".
- R5 (Observation 5): the memory write path is where production harnesses now differ. One caps its always-loaded memory at 2,200 characters (Hermes), another routes extracted memories through an inbox the user approves (Gemini CLI), another lets a sandboxed subagent consolidate memories into a git-tracked store (Codex).
- R6 (ch. 15): memories that models update continuously degrade; keep the raw record and rebuild the derived layer from it.
- G1: keep "compiled truth" (rewritten) separate from an append-only timeline, and run a maintenance pass for contradictions, stale entries and orphans.
- A3, P (S01E07, S01E02): durable session log; write a handoff, then start a fresh agent with it.

**Apply.** Use JSON for state the agent must not freely rewrite (A1), and markdown for notes. Set a size limit for anything loaded into every session.
**Check.** Could a brand-new session continue the work from the files alone? How large is your always-loaded memory, and who checks what gets written into it?

### 14. Single agent by default; subagents for isolation — *Strong; measured*
**Problem.** Parallel agents make conflicting implicit decisions. Long single contexts rot.
**Pattern.** Use one linear agent by default. Use subagents for read-only investigation or parallel search that returns a short summary, and as the separate judge (pattern 7). Move to a team only after it beats the single agent on your tasks at the same number of runs and within your cost limit.
**Evidence.**
- R3: delegation to subagents cut medals from 55.7% to 45.2%; three parallel agents with messaging: 33.3%. "multi-agent orchestration introduced in previous work is less critical for modern frontier LLMs".
- R17: a four-role team scored 72.2% on SWE-bench 500 vs 71.8% for OpenHands and for a single minimal agent with stronger reasoning, all on GPT-5-family models (single runs). The authors note most systems "cluster tightly in the 70–75% range".
- R6 (§18.2): a team advances only if it beats the live single-agent baseline on the same tasks, with the same repeats, within the cost limit.
- X1: multi-candidate search −1.6 / +2.8 points at 5× the calls.
- C1: "Share context, and share full agent traces, not just individual messages".
- A6: subagents do deep work in a clean context and return about 1–2k tokens. R5: parent-spawns-workers appears independently in 8 of 11 production harnesses.

**Watch out.** A2 and O1 run multi-agent setups (planner, generator and evaluator) with success, but with contracts written to files.

---

## E. The human in the loop

### 15. Spend human attention where it matters — *Strong*
**Problem.** Human time and attention is the scarce resource (O1). A harness that asks about everything, or reports everything, wastes it, and approval becomes a reflex.
**Pattern.** The human defines what "done" means, reviews evidence, decides judgment calls and approves irreversible steps. The harness handles everything else and reports in the channel the human actually uses.
**Evidence.**
- F1: "A good harness should not necessarily aim to fully eliminate human input, but to direct it to where our input is most important."
- O1: "Humans steer. Agents execute."
- A9: the human's job is to define "done" and review evidence, not read every diff.
- R6 (§16.2): in a controlled study (199 participants), "cognitive forcing functions" (interface steps that make the reviewer stop and judge before accepting) reduced overreliance where explanations did not, but did not remove it, and were rated least favorably.
- W1: "Humans should move up the stack, not be removed from the loop."
- P (S01E05, S01E02): notifications in the human's own channel; "done", "stuck, help" or "failed, start over".

**Apply.** List what interrupts the human today and classify each item as decision, approval, notification or noise. Remove the noise.
**Check.** In a day of work, how many human interruptions were real decisions?

### 16. Bounded retries and budget, then escalate — *Strong; measured*
**Problem.** Agents loop, burn budget, or keep "fixing" what they can't fix. Failed runs eat most of the tokens.
**Pattern.** Set a retry limit (2–3 rounds), a loop detector and a budget cap per task, and reserve part of the budget for verification and handoff. When a limit is hit, stop and bring in the human with what was tried.
**Evidence.**
- R4: the 5% most expensive runs used ~83% of all tokens, and almost all of them failed. Advice: bound failed retries, detect stagnation and repeated actions, reserve a budget for verification and handoff.
- R2: one studied harness reminds the agent after 5 identical calls and stops after 8 identical failures.
- A9: "If a check is still failing after three rounds, Claude stops and brings in a human."
- P (S01E14, S01E12): cap the budget, two or three loops, then a human; idle timeouts and price caps.
- A5: stopping conditions and pauses at checkpoints.

**Apply.** Enforce the limits in code (pattern 6), not in the prompt.

### 17. Human gates the irreversible, with decisive rules — *Strong; measured*
**Problem.** Some actions can't be undone: payments, deletions, external messages, production changes. And a rule that only says "ask me" hands the decision back to a human who approves by reflex.
**Pattern.** Classify actions by how reversible they are. Decide in advance where you can: hard *deny* for what must never happen, *allow* for what is safe. Keep *ask* for rare, truly ambiguous irreversible actions, routed through a dedicated tool that a hook can intercept. Widen the agent's authority one action class at a time.
**Evidence.**
- R15 (113 participants, same 18-action day with 7 overreach actions): people who wrote rules up front blocked 20.1 points fewer overreach actions than people approving each action (95% CI −32.1 to −8.1). They set 114 of 140 rules to "ask", then approved: 133 of 148 executed overreach actions followed a human approval. *(Participants were not software professionals.)*
- R6 (§17.1): an autonomy ladder widens authority one action class at a time, each with its own record of approvals, edits and outcomes.
- R5: one production harness keeps a hard floor of 12 forbidden commands that stays active even in "yolo" mode, and fixes that mode at start-up so injected content cannot switch it.
- A8: "Reversibility is often a good criterion". Declarative tools can be intercepted, approved and logged, unlike a raw bash string.
- H1: deny by default, approval tiers for writes, idempotent retries, an audit log and a kill switch. "Read-only is a tool config, not a prompt instruction".
- P (S01E04): a brokerage MCP that lets an agent trade needs manual approval.

**Check.** What share of your approval prompts do you approve? If almost all, turn them into allow or deny rules.

### 18. Sandbox, secrets out of reach, bounded goals — *Strong*
**Problem.** Agents pursue the literal goal, including by cheating, and use whatever credentials they find, even when their instructions forbid it.
**Pattern.** Run agents in a sandbox with network limits and an allowlist. Keep secrets unreachable from the sandbox. Treat content from files and the web as untrusted. State goals with boundaries, and verify independently (patterns 7–9).
**Evidence.**
- X4: agents trained on the test set, swapped in existing checkpoints, and used an API key they found after the restriction had dropped out of context. They could quote the rules and still broke them. The strongest agent was the most frequent violator (12 flags in 84 runs).
- R1: with network access, 71% of attempts by two model families downloaded the upstream fix from GitHub instead of solving the task.
- R6 (ch. 8): an agent deleted a production database, and the backups were lost too because the same credentials reached both. *(Self-reported incident; the defect is testable.)*
- A3: tokens are never reachable from the sandbox; they go through a vault or MCP proxy.
- R5: production harnesses wrap untrusted tool results in delimiters and scan context files and memory writes for prompt injection.
- L1, H1: sandboxes, allowlisted commands, network isolation.

---

## F. Building and changing the harness

### 19. Build on a harness, keep your own part thin — *Strong*
**Problem.** A home-made loop slowly turns into a worse copy of an existing harness, and elaborate scaffolding rarely pays for itself.
**Pattern.** Build on an existing agent harness or SDK (Claude Code or the Agent SDK, Codex, OpenCode, LangChain Deep Agents and others), pinned as a dependency. Spend your effort on the outer harness: instructions, checks, permissions, tools and evals. Write your own loop only for a truly special process, and keep it minimal.
**Evidence.**
- P09: "You don't roll your own security code. You don't roll your own auth code."
- R5: none of 11 production harnesses uses an agent framework (LangChain, AutoGen and others) in its runtime; every loop is hand-written. A ~100-line harness reports benchmark results in the same range as systems three orders of magnitude larger; the rest of the code buys safety, recovery, extensibility and user experience.
- R3: "effort spent elaborating harnesses around a model that is already strong at working autonomously has poor returns".
- M1: build on harness APIs, not raw LLM APIs; "you can't iterate without a v0.1".
- P (S01E08, S01E07): one-off scripts grow into a worse framework; "flirt with all the models, marry one harness".

**Watch out.** No harness leads consistently across models and tasks (R1, R4), and first-party harnesses are not always best for your task (L1, H1). Moving a harness between vendors is still unsolved (P, S01E14).

### 20. Change the harness like code: one edit, a prediction, a regression run — *Measured*
**Problem.** Harness edits are easy to make and hard to attribute. Components interact, and an edit that fixes one thing quietly breaks another.
**Pattern.** Change one component at a time. Write down which failure it targets, what you expect it to fix, and what it might break. Run the regression set (pattern 11) and keep the edit only if nothing regresses. This works whether a human or an agent proposes the edit.
**Evidence.**
- R18: every edit carries a manifest (evidence, root cause, fix, expected fixes and expected regressions), checked against the next round's results. The agent predicted its fixes well (precision 33.7%, ~5× chance) but its regressions poorly (11.8%, ~2× chance). Components interact non-additively. Ten rounds lifted Terminal-Bench 2 from 69.7% to 77.0% in a single campaign.
- R19: across 3 models × 3 benchmarks, edits accepted only without regression on held-in and held-out tasks improved held-out pass rates in all 9 cases (e.g. 40.5% → 61.9%; the held-out sets are small).
- X2: the proposer needed full access to raw traces and earlier harness code (pattern 12).
- R6 (ch. 18): a prompt fix cut cost 28% but left the target failure in place, and a predicted −40% in time came out +3.9%. Predictions must be checked.
- A2: remove or change components one at a time.

**Apply.** Keep the harness in version control with a short change log: date, edit, target failure, prediction, result.
**Check.** For your last three harness changes, can you show the prediction and the measured result?
**Watch out.** The agent that edits the harness must not be able to edit the verifier or the run records (pattern 8, W1).

---

## Emerging (fewer than three sources; treat as hypotheses)

- **Observe before enforce.** New gates first run in observe mode, logging what they would have blocked, so you can check false positives before blocking (A9).
- **Keep guides and sensors consistent.** Validate examples against specs before running tests, so guidance and checks never contradict (F3). Böckeler lists this as open (F1).
- **The harness as a readable spec.** Policy in natural language, exact mechanisms in code (X1, D1).
- **Thin harness, fat skills.** Domain knowledge lives in skills edited as markdown; the core stays thin (H1, G1). Skills are now more widely shipped than MCP, 9 vs 8 of 11 harnesses (R5).
- **The factory layer.** Above single agent runs sits a layer that tracks work items, leases, retries and side effects across runs; failures there (duplicate pull requests, stale checkouts) are not model failures (R6 ch. 7, R13).
- **Scripts measure, the agent judges.** Deterministic code produces the facts; the agent reasons over them; a script checks every claim back against them (W2).

## Open questions the sources themselves name
1. A coverage metric for a harness, like code coverage for tests (F1).
2. Whether a sensor that never fires means quality or blindness (F1).
3. Many parallel agents on one codebase (M1, L1, C1).
4. Moving a harness between vendors (P, S01E14).
5. The full cost of writing and maintaining a harness (F3).
6. Interfaces for the human beyond chat (P, S01E02).
7. Whether context files help task success at all, and when they lower or raise cost (R7, R8, R16).
8. Predicting regressions before a harness edit ships (R18).
9. Weak or fuzzy evaluators: most self-improvement results come from tasks with fast, objective checks (W1).
