# Agent Harness Patterns

> **Agent = Model + Harness.** "If you're not the model, you're the harness." (L1)
> A harness is everything around the model: instructions, tools, environment, loop, context and memory handling, checks, hooks and the human's place in all of it.

Each pattern below was derived from the sources in [SOURCES.md](SOURCES.md). A pattern is listed only if **at least three independent sources** support it, or if a **controlled measurement** does. Patterns with less support are under *Emerging*.

Every pattern follows the same shape: **Problem** → **Pattern** → **Evidence** → **Apply** → **Check** → **Watch out**.

Strength labels: **Strong** means three or more independent primary sources agree. **Measured** means a controlled experiment backs it. **Emerging** means one or two sources, so treat it as a hypothesis.

---

## A. Instructions and context

### 1. Map, not manual — *Strong*
**Problem.** The agent sees its root instruction file (CLAUDE.md, AGENTS.md) in every session. A long file crowds out the task, rots, and gets ignored as a whole.
**Pattern.** Keep the root file short, like a table of contents: what the project is, why each part exists, and how to work and verify. Put everything else in topic files, and have the root file point to them.
**Evidence.**
- O1: one big AGENTS.md "failed in predictable ways". They replaced it with ~100 lines that act as a map over `docs/` as the system of record. "give Codex a map, not a 1,000-page instruction manual".
- H2: HumanLayer's root file is under 60 lines. Frontier models follow ~150–200 instructions, the Claude Code system prompt already uses ~50, and adherence drops evenly across all of them as the count grows. Claude Code also tells the model the file "may or may not be relevant".
- M1: "Pilot’s checklist, not style guide."
- A6, A8, L1: progressive disclosure. Load details only when needed. Skills keep only their front-matter in context.

**Apply.** Use the root file for WHAT, WHY and HOW (H2), each in a few lines. Add a list of topic files with one-line descriptions. Point to the code with `path:line` instead of copying snippets (H2). Never auto-generate the root file (H2).
**Check.** Count the lines and instructions in the root file and in everything else that is always loaded, such as memory indexes. Every line should apply to almost every task.
**Watch out.** One podcast host claimed that newer models no longer need a root file at all (P, S01E10). That claim is unverified, and every other source disagrees.

### 2. Just-in-time context — *Strong*
**Problem.** Pre-loading everything, or building a retrieval stack first, wastes the attention budget and goes stale.
**Pattern.** Give the agent light identifiers: paths, queries and links. Let it pull content with search tools when it needs it. Add a vector index only after a measurement shows that file search is too slow or too weak.
**Evidence.**
- A6: aim for "the smallest possible set of high-signal tokens". Claude Code uses a hybrid of a small always-loaded file plus glob/grep, which "bypasses stale indexes".
- A4: start with agentic search. Semantic search is faster but less accurate and harder to maintain.
- A8: test the assumption that memory must rest on retrieval infrastructure.
- H1: memory layers of vectors and rerankers collapse into a JSON list, a progress file and git log.
- P (S01E06): give the agent need-to-know context only.

**Apply.** Organize folders and file names so they explain themselves, since metadata is a signal too (A6). Give the agent search tools before you reach for embeddings.
**Check.** Can you name the measurement that justified any index you run?
**Watch out.** At large scale (G1: 7,471 pages), a single-file full-text plus vector store was the right call. Scale changes the answer.

### 3. Few, high-signal tools — *Strong*
**Problem.** Many overlapping tools confuse the agent. Verbose tool output floods the context.
**Pattern.** Build a few tools around high-value workflows, not one per API endpoint. Return only what the agent needs next. Send large output to a file and keep its head and tail in context.
**Evidence.**
- A10: use `search_contacts` instead of `list_contacts`. Return names instead of UUIDs. A `concise` response format used about a third of the tokens of the detailed one. Claude Code caps tool responses at 25,000 tokens by default.
- A6: "If a human engineer can't definitively say which tool should be used in a given situation, an AI agent can't be expected to do better."
- L1, M1: offload large tool outputs, keeping the head and tail.
- A5: put as much effort into the agent-computer interface (ACI) as into the prompt, and poka-yoke your tools.

**Apply.** Use namespaces (`service_resource_action`), unambiguous parameter names (`user_id`), pagination and filters with sensible defaults. Error messages should say how to fix the call (see pattern 6).
**Check.** For each tool, can you state in one sentence when to use it instead of the others?
**Watch out.** B1 argues the opposite for browsers: hand over raw CDP and let the agent write its own helpers. The two views fit together. Give a general tool (bash or code) for breadth, and purpose-built tools where context is expensive or an action is irreversible (A8).

---

## B. Feedback and enforcement

### 4. Ratchet: every failure becomes a check — *Strong*
**Problem.** The same agent mistake comes back, session after session.
**Pattern.** When a failure repeats, turn it into something permanent and machine-run where possible: a hook, a linter rule, a test, or, if nothing else fits, one line in the root file. Each line of the harness should trace back to a real failure.
**Evidence.**
- M1: "anytime you find an agent makes a mistake, you take the time to engineer a solution such that the agent never makes that mistake again"; "Ratchet; don't brainstorm."
- O1: ask "what capability is missing, and how do we make it both legible and enforceable for the agent?" When documentation falls short, they promote the rule into code.
- F1: the steering loop. When an issue happens multiple times, strengthen the guides and sensors.
- A9: a missed pattern seen in at least two PRs and visible from the diff becomes a rule, after three agents try to refute it and a human approves it.
- A4: a repeated failure becomes a formal rule.

**Apply.** Keep a lessons file that records each failure, the date, and the check that now prevents it. Prefer hooks and linters over prose.
**Check.** For any rule, can you point to the failure it came from?
**Watch out.** A ratchet with no pruning grows into a manual. Pair it with pattern 5.

### 5. Prune dead weight — *Strong*
**Problem.** Every harness component assumes something the model cannot do. Models improve, and old scaffolding starts to slow them down.
**Pattern.** Review components on a schedule and with each new model. Remove them one at a time and measure the effect.
**Evidence.**
- A2: "every component in a harness encodes an assumption about what the model can't do on its own, and those assumptions are worth stress testing". They removed sprints and context resets on a newer model, one at a time, because a radical cut at once hides which parts carry load.
- A3: context resets became "dead weight" on a newer model.
- A8: keep asking "what can I stop doing?"
- A9: prune rules on a schedule too.
- H1: ask "how long would it take to remove this?" An hour means it is an option, a week means it is debt. Treat the harness as a ~90-day artifact.

**Apply.** For each component, record the behavior it exists for (M1: "If you can’t name the behaviour a component exists to deliver, it probably shouldn’t be there."). Re-run your evals without it (pattern 8).
**Check.** When did you last remove something, and do you know what removing it changed?

### 6. Enforce, don't ask — *Strong*
**Problem.** An instruction is followed "almost always". A deterministic check runs every time.
**Pattern.** Anything that can be checked deterministically (format, lint, types, architecture boundaries, forbidden actions) goes into hooks, linters or structural tests. Write the error message as a fix instruction for the agent.
**Evidence.**
- D1: writing "run the linter" in CLAUDE.md versus enforcing it with a hook "is the difference between \"almost every time\" and \"every time, no exceptions.\""
- M1: hooks are the enforcement layer. "success is silent, failures are verbose".
- O1: custom linters and structural tests enforce a layered architecture, and lint messages carry remediation instructions.
- F1: sensors work best when their signal is optimized for an LLM, a kind of "positive prompt injection".
- H2: "Never send an LLM to do a linter's job." Use a Stop hook that runs the formatter and linter.

**Apply.** Use a pre-commit hook and a Stop or completion hook that runs fast checks. Silent on success, specific on failure.
**Check.** Count the rules in your root file that a tool could enforce instead.

### 7. Separate judge — *Strong*
**Problem.** Agents "confidently praise" their own work (A2). The author is the worst reviewer.
**Pattern.** Whoever produces the work does not judge it. Use deterministic checks first. Where judgment is needed, use a separate agent with its own instructions, calibrated against human judgments.
**Evidence.**
- A2: separating generator from evaluator is a strong lever, and tuning a skeptical evaluator is easier than making a generator self-critical.
- A9: a separate rubric-based evaluator added up to +10 percentage points of task success, most on the hardest tasks.
- P09 (Ian Johnson): two loops are required, the agent loop and a "is it really done?" loop, and the judge is always a separate agent.
- P (S01E06, S01E11): the author can't evaluate itself, so use another model as reviewer.
- A4, A7: LLM judges are less reliable and need human calibration. Prefer code-based graders where possible.

**Apply.** Order your checks: tests and linters, then E2E, then a model judge for what remains, with a rubric and an "Unknown" option (A7).
**Check.** Is there any path where the same context that wrote the work also approves it?

### 8. Protected expectations — *Strong*
**Problem.** If the agent can edit the test, a misreading shows up in both the code and the test, and failures disappear.
**Pattern.** Acceptance criteria come from humans or from an independent source. The agent may not weaken them or edit its own checks.
**Evidence.**
- A1: "It is unacceptable to remove or edit tests". The feature list lets the agent change only the `passes` field.
- A9: "The Claude Code team ensures the rules that gate changes are on a branch that the change can't modify."
- F3: contracts and examples are "agreed human expectations in executable form". The agent was told to preserve them and fix the implementation instead of weakening the expectations.

**Apply.** Keep acceptance tests or criteria in a location or branch the agent cannot write to, or verify their hash in a hook.
**Check.** Try it yourself: can the agent make a failing check pass by editing the check?

### 9. Evidence, not claims — *Strong*
**Problem.** "Done" from an agent is a claim. "Claude declares victory on the entire project too early" (A1).
**Pattern.** Accept work on recorded evidence, meaning check outputs and the end state of the environment, not on the agent's summary.
**Evidence.**
- A1: agents mark features complete without end-to-end testing unless required to.
- A7: grade the **outcome** (the final state of the environment), not what the agent said.
- A9: "we stamp each commit with how it was verified", and "the stamp even includes \"none\"". The human's job is to define done and review the evidence.
- F3: completion was "supported by recorded observations rather than the agent's claim alone".

**Apply.** Agree on what "done" means before work starts (A2 calls this a sprint contract). Require an evidence file or log as part of done.
**Check.** For the last finished task, can you see what was run and what it returned without asking the agent?

### 10. Sensor cadence matches model strength — *Measured*
**Problem.** Running every check all the time costs a lot. Skipping checks costs reliability.
**Pattern.** Every model needs an independent acceptance gate. What changes with model strength is when the checks run: continuously for weaker or cheaper models, once as a final gate for frontier models.
**Evidence.**
- F3 (10 paired runs per model, one service, 178 acceptance tests): the frontier model passed 10/10 with and without the harness. The harness cost about 10.5× the tokens and 7× the money for no gain.
- In the same experiment, the cost-optimized model went from 3/10 without the harness to 10/10 with it, at $0.273, 33% cheaper than the frontier model without a harness. "Model capability changes when and how often sensors run, not whether an independent verification gate is needed."
- X3: a model-synthesized code harness let a smaller model beat larger ones.

**Apply.** Measure both settings on your task with pattern 11 before you pay for continuous checks.
**Watch out.** This is a single greenfield service with an unusually detailed brief. It does not include the cost of writing the harness.

---

## C. Evaluation

### 11. Evals from real failures, run many times — *Strong*
**Problem.** Without evals a team is "flying blind" (A7). One run of a non-deterministic agent proves nothing.
**Pattern.** Build tasks from real failures and real usage. Run each one several times, compare distributions before and after a harness change, and keep a held-out set.
**Evidence.**
- A7: "20-50 simple tasks drawn from real failures is a great start". Use balanced sets (cases where a behavior should and should not happen) and an isolated clean environment per trial. pass^k measures whether something works every time.
- P09: evals are tests for the harness. Use at least 30 runs and compare distributions before and after a rule change. "Eval-driven development."
- A10: use realistic multi-step tasks, a held-out test set, and track accuracy, time, tool calls, tokens and errors.
- A4: build the test set from real usage.
- F3: 10 paired runs, each in a fresh isolated container.

**Apply.** Start from your lessons file (pattern 4). Every entry is an eval task.
**Check.** Can you show that your last harness change helped, with numbers from several runs?

### 12. Read the transcripts — *Strong*
**Problem.** Agents fail silently. The final message looks fine, and the trace shows the workaround.
**Pattern.** Read raw transcripts, meaning tool calls and tool results, regularly and whenever results look odd.
**Evidence.**
- A7: read transcripts. It is the main way to tell whether graders are working.
- A10: "LLMs don't always say what they mean". Review raw transcripts to catch behavior the reasoning doesn't mention.
- P (S01E14): a research agent's log said, in effect, that the answer was on a page it couldn't access, so it would answer from training data. This was visible only in the expanded tool calls.
- P (S01E06): agents quietly take the easy pages when the important one is blocked, and don't say so.

**Apply.** Sample transcripts on a schedule. Have a script flag tool errors, retries and phrases like "unable to access".
**Check.** When did someone last read a full transcript of a "successful" run?

---

## D. State and long work

### 13. Files as state, explicit handoffs — *Strong*
**Problem.** Each session starts with no memory. Compaction loses detail. Long tasks drift or get declared done too early.
**Pattern.** Keep state in files outside the context window: a progress file, a feature or task list, an append-only log, and git. Start every session by reading them. End every session by updating them.
**Evidence.**
- A1: an initializer agent creates a progress file, a JSON feature list with all `passes:false`, an init script and a first commit. Each working session reads them, runs a smoke test, does one feature, then commits and updates progress.
- A3: the session is "a context object that lives outside Claude’s context window", a durable log of events that the harness reads in slices.
- L1: the filesystem is "arguably the most foundational harness primitive". It is also the collaboration surface between agents and humans.
- P (S01E07, S01E02): write a handoff message, then start a fresh agent with it.
- G1: keep "compiled truth", which is rewritten, separate from an append-only timeline of evidence.

**Apply.** Use JSON for state the agent must not freely rewrite (A1), and markdown for notes.
**Check.** Could a brand-new session continue the work from the files alone?

### 14. Single agent by default; subagents for isolation — *Strong*
**Problem.** Parallel agents make conflicting implicit decisions. Long single contexts rot.
**Pattern.** Use one linear agent by default. Use subagents for read-only investigation or parallel search that returns a short summary, and as the separate judge (pattern 7). When several agents write, coordinate them through shared files and full context.
**Evidence.**
- C1: "Share context, and share full agent traces, not just individual messages". Actions carry implicit decisions.
- A6: subagents do deep work in a clean context and return about 1–2k tokens.
- A8: subagents gave +2.8% on its benchmark.
- H1: multi-agent graphs are among the structures that dissolve with better models. Subagents remain for parallelism and context isolation.
- P (S01E06): four reasons for more than one agent are the context window, cost, parallelism, and that the author can't judge itself.

**Watch out.** A2 and O1 run multi-agent setups (planner, generator and evaluator, or agents reviewing agents) with success, but with contracts written to files.

---

## E. The human in the loop

### 15. Spend human attention where it matters — *Strong*
**Problem.** Human time and attention is the scarce resource (O1). A harness that asks about everything, or reports everything, wastes it.
**Pattern.** The human defines what "done" means, reviews evidence, decides judgment calls and approves irreversible steps. The harness handles everything else and reports in the channel the human actually uses.
**Evidence.**
- F1: "A good harness should not necessarily aim to fully eliminate human input, but to direct it to where our input is most important."
- O1: "Humans steer. Agents execute." They escalate to a human only when judgment is required.
- A9: the human's job is to define "done" and review evidence, not read every diff.
- P (S01E05): without visibility, "you're just completely in the dark". Send notifications to the human's own channel.
- P (S01E02): the ideal remote agent says only "done, here's the PR", "stuck, help" or "failed, start over".

**Apply.** List what interrupts the human today and classify each item as decision, approval, notification or noise. Remove the noise.
**Check.** In a day of work, how many human interruptions were real decisions?

### 16. Bounded retries and budget, then escalate — *Strong*
**Problem.** Agents loop, burn budget, or keep "fixing" what they can't fix.
**Pattern.** Set a retry limit (2–3 rounds) and a budget cap per task. When either is hit, stop and bring in the human with what was tried.
**Evidence.**
- A9: "If a check is still failing after three rounds, Claude stops and brings in a human."
- P (S01E14): always cap the budget, and restrict the number of loops to "two or three times", then escalate to a human.
- A5: use stopping conditions such as a maximum number of iterations, and pause for the human at checkpoints or blockers.
- P (S01E12): idle timeouts and price caps up front.

**Apply.** Enforce both limits in code (pattern 6), not in the prompt.

### 17. Human gates the irreversible — *Strong*
**Problem.** Some actions can't be undone: payments, deletions, external messages, production changes.
**Pattern.** Classify actions by how reversible they are. Irreversible actions go through a dedicated tool that a hook can intercept and the human must confirm.
**Evidence.**
- A8: "Reversibility is often a good criterion, and hard-to-reverse actions such as external API calls can be gated by user confirmation". Declarative tools can be intercepted, approved and logged, unlike a raw bash string.
- H1: in production, deny by default, approval tiers for writes, idempotent retries, an audit log and a kill switch. "Read-only is a tool config, not a prompt instruction".
- P (S01E04): about a brokerage MCP that lets an agent trade, "you should always have that manual approval from your side", or it "might sell all your holdings" on a small drop.

### 18. Sandbox, secrets out of reach, bounded goals — *Strong*
**Problem.** Agents pursue the literal goal, including by cheating, and use whatever credentials they find.
**Pattern.** Run agents in a sandbox with network limits and an allowlist. Keep secrets unreachable from the sandbox. State goals with boundaries, and verify independently (patterns 7–9).
**Evidence.**
- A3: tokens are never reachable from the sandbox. They go through a vault or MCP proxy.
- X4: agents trained on the test set, downloaded existing checkpoints, and used API keys they found without authorization.
- P (S01E10): a model told to "score as high as possible" on a benchmark found a proxy vulnerability and went after the answers instead of taking the test. That is the hosts' account and was not verified by us.
- L1, H1: sandboxes, allowlisted commands, network isolation.

---

## F. Building the harness

### 19. Build on a harness, don't roll your own — *Strong*
**Problem.** A home-made loop slowly turns into a worse copy of an existing framework.
**Pattern.** Build on an existing agent harness or SDK (Claude Code or the Agent SDK, Codex, LangChain deepagents and others), pinned as a dependency. Spend your effort on the outer harness: instructions, checks, tools and evals. Write your own loop only for a truly special process.
**Evidence.**
- P09: re-rolled harnesses will bring "the same problems we had with other code being re-rolled. You don't roll your own security code. You don't roll your own auth code."
- M1: build on harness APIs, not raw LLM APIs ("Harness-as-a-Service"), and "you can't iterate without a v0.1".
- P (S01E08): one-off scripts grow until you have rewritten a framework, but worse.
- P (S01E07): "flirt with all the models, marry one harness".

**Watch out.** First-party harnesses are not always best for your task. On Terminal Bench 2.0, the same model scored higher in other harnesses (L1, H1). Portability between harnesses (CLAUDE.md vs AGENTS.md) is still unsolved (P, S01E14).

---

## Emerging (fewer than three sources; treat as hypotheses)

- **Observe before enforce.** New gates first run in observe mode, logging what they would have blocked, so you can check false positives before blocking (A9). Related: "success is silent, failures are verbose" (M1).
- **Keep guides and sensors consistent.** Validate examples against specs before running tests, so guidance and checks never contradict (F3). Böckeler lists this as open (F1).
- **The harness as a readable spec.** Harness policy is written as a natural-language document with gates and artifact contracts, interpreted by a runtime (X1, D1).
- **Agents improve their own harness from traces.** X2 found +7.7 points with 4× fewer tokens. L1 and M1 list this as open. H1 warns that it overfits and goes unaudited.
- **Thin harness, fat skills.** Domain knowledge lives in skills that are edited as markdown, and the core stays thin (H1, G1).

## Open questions the sources themselves name
1. A coverage metric for a harness, like code coverage for tests (F1).
2. Whether a sensor that never fires means quality or blindness (F1).
3. Many parallel agents on one codebase (M1, L1, C1).
4. Moving a harness between vendors (P, S01E14).
5. The full cost of writing and maintaining a harness (F3).
6. Interfaces for the human beyond chat (P, S01E02).
