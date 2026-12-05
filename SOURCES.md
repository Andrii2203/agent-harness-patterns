# Sources

Every pattern in this repository cites the sources below by their ID. Articles were read in full unless marked *read in part*; for papers, see the note above their table. Reading date: 2026-12-05.

Quality key: **primary-measured** means the source reports its own experiment with numbers. **Primary-practice** means first-hand experience from the team that built the system, with no controlled measurement. **Secondary** means a review or a repost.

## Articles and documentation

| ID | Source | Date | Quality |
|---|---|---|---|
| A1 | Anthropic: [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) | 2025-11-26 | primary-practice |
| A2 | Anthropic Labs: [Harness design for long-running apps](https://www.anthropic.com/research/harness-design-long-running-apps) | 2026-03-24 | primary-measured (cost and time per run) |
| A3 | Anthropic: [Scaling Managed Agents](https://www.anthropic.com/research/managed-agents) | 2026-04-08 | primary-measured (TTFT p50/p95) |
| A4 | Anthropic: [Building agents with the Claude Agent SDK](https://claude.com/resources/articles/building-agents-with-the-claude-agent-sdk) | 2025-09-29 | primary-practice |
| A5 | Anthropic: [Building effective agents](https://www.anthropic.com/research/building-effective-agents) | 2024-12-19 | primary-practice |
| A6 | Anthropic: [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) | 2025-09-29 | primary-practice |
| A7 | Anthropic: [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | 2026-01-09 | primary-practice |
| A8 | Anthropic: [Agent harness design: 3 patterns](https://claude.com/resources/articles/harnessing-claudes-intelligence) | 2026-04-02 | primary-measured (benchmark deltas) |
| A9 | Claude Code team: [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) | 2026-11-16 | primary-practice |
| A10 | Anthropic: [Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents) | 2025-09-11 | primary-practice |
| O1 | OpenAI: [Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/) | 2026-02-11 | primary-practice |
| L1 | LangChain, Vivek Trivedy: [The Anatomy of an Agent Harness](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness) | 2026-03-10 | primary-practice; origin of "Agent = Model + Harness" |
| F1 | Birgitta Böckeler: [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html) | 2026-04-02 | primary-practice (consultant) |
| F2 | Birgitta Böckeler: [Harness Engineering — first thoughts](https://martinfowler.com/articles/exploring-gen-ai/harness-engineering-memo.html) | 2026-02-17 | primary-practice |
| F3 | Naresh Jain: [Are Harnesses Worth the Cost?](https://martinfowler.com/articles/are-harnesses-worth-the-cost.html) | 2026-10-13 | primary-measured (10 paired runs per model, one service) |
| M1 | Addy Osmani: [Agent Harness Engineering](https://addyosmani.com/blog/agent-harness-engineering/) (reposted by [O'Reilly Radar](https://www.oreilly.com/radar/agent-harness-engineering/), counted once) | 2026 | primary-practice |
| H1 | Hanchung Lee: [Hidden Technical Debt of AI Systems: Agent Harness](https://leehanchung.github.io/blogs/2026/05/08/hidden-technical-debt-agent-harness/) | 2026-05-08 | primary-practice, cites benchmarks |
| H2 | HumanLayer: [Writing a good CLAUDE.md](https://www.humanlayer.dev/blog/writing-a-good-claude-md) | 2025-11-25 | primary-practice |
| C1 | Cognition, Walden Yan: [Don't Build Multi-Agents](https://cognition.com/blog/dont-build-multi-agents) | 2025-06-12 | primary-practice |
| B1 | Browser Use, Gregor Zunic: [The Bitter Lesson of Agent Harnesses](https://browser-use.com/posts/bitter-lesson-agent-harnesses) | 2026-04-19 | primary-practice |
| G1 | Garry Tan: [GBrain spec](https://gist.github.com/garrytan/49c88e83cf8d7ae95e087426368809cb) | 2026-04-05 | primary-practice (a spec) |
| D1 | dev.to: [Harness Engineering: 5 Companies, 5 Definitions](https://dev.to/kenimo49/harness-engineering-5-companies-5-definitions-why-everyone-disagrees-on-what-it-means-531h) | 2026 | secondary |
| W1 | Lilian Weng: [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/) | 2026-07-04 | secondary (research review) |
| W2 | marmelab, François Zaninotto: [The State Of AI Harness Engineering 2026](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html) | 2026-09-24 | secondary (246 repositories, 57 publications; the author ships his own harness). Two of its figures did not match the primary papers (R7, X1), so we cite its figures only after checking them. |
| V1 | Vercel, Andrew Qu: [We removed 80% of our agent's tools](https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools) | 2025-12-22 | primary-measured (5 queries, no repeats) |

## Research papers

All arXiv, read in their main text unless marked. "Runs" says how many times each setting was run, which is the main limit on how far a number can be trusted.

| ID | Paper | Date | Quality |
|---|---|---|---|
| X1 | Pan et al.: [Natural-Language Agent Harnesses](https://arxiv.org/abs/2603.25723) | 2026-05 (v2) | primary-measured, module ablation; *read in part*: introduction, ablation, conclusion |
| X2 | Lee et al.: [Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052) | 2026-03-30 | primary-measured, interface ablation; *read in part*: introduction, ablation, discussion, appendix A |
| X3 | Lou et al. (Google DeepMind): [AutoHarness](https://arxiv.org/abs/2603.03329) | 2026-02-10 | primary-measured; *read in part*: abstract, results, conclusion |
| X4 | Rank et al.: [PostTrainBench](https://arxiv.org/abs/2603.08640) | 2026-03 (v2) | primary-measured, 3 runs per frontier agent; *read in part*: introduction, §5.3–5.5, discussion |
| R1 | Liu, Han: [What Does a Harness Buy? Tokens, Mostly.](https://arxiv.org/abs/2610.04433) | 2026-11-18 (v2) | primary-measured, 7 models × 3 harnesses, reruns as the control |
| R2 | Fan et al.: [An Empirical Study of Harness Design for Coding Agents](https://arxiv.org/abs/2609.20804) | 2026-09-17 | primary-measured, 176 settings, 1 run each |
| R3 | Brilliantov et al. (EPFL, Apple): [How Much of a Harness Does a Strong Agent Need for Autonomous ML Engineering?](https://arxiv.org/abs/2609.40303) | 2026-09-30 | primary-measured, confidence intervals, several backbones |
| R4 | Zhang et al. (Shanghai AI Lab): [When Agents Fail: Model or Harness — Who's to Blame?](https://arxiv.org/abs/2610.32483) | 2026-10-23 | primary-measured, 52,168 trajectories, 4 repeats |
| R5 | [Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents — A Source-Code Study of Eleven Systems](https://arxiv.org/abs/2609.00006) | 2026-07-15 | primary, source-code study (not a benchmark); *read in part*: §2, 6.5, 8.1–8.3, 9, 10.7–10.10, 13, 15–17 and all 12 observations |
| R6 | Stephanie Jarmak: [Engineering Reliable Coding Agents](https://arxiv.org/abs/2608.13867) | 2026-08-14 | monograph reviewing 164 works, each chapter labelled with its evidence strength; *read in part* (~35%): method, all chapter introductions, §1.4, 4.4, 6.4, 14.4, 15.2–15.4, 16.2, 17.1, 17.3, 18.2, ch. 20 |
| R7 | Gloaguen et al. (ETH Zurich): [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) | 2026-09-29 (v3) | primary-measured, 4 agents, 1 run per task |
| R8 | Khatri: [Do Context Files Help Coding Agents? A Two-Agent Ablation Study on Real Repositories](https://arxiv.org/abs/2607.27250) | 2026-07-28 | primary-measured, 288 runs |
| R9 | Vats, Golev: [The Scaffold Effect in Coding Agents](https://arxiv.org/abs/2607.22585) | 2026-06-08 | primary-measured |
| R10 | Yao et al.: [Harness-Bench](https://arxiv.org/abs/2605.27922) | 2026-10-15 (v2) | primary-measured, 10 models × 7 harnesses, 1 run each |
| R11 | Huang et al.: [MemoHarness](https://arxiv.org/abs/2607.14159) | 2026-07-14 | primary-measured by the system's authors, run count not stated; *read in part*. Not cited in the patterns: too weak on its own. |
| R12 | Varun: [Before the First Edit? Measuring When Coding-Agent Guidance Actually Arrives](https://arxiv.org/abs/2610.35992) | 2026-10-26 | primary-measured; *read in part* |
| R13 | Hua: [Beyond the Agent Harness: Boundary Criteria for Software-Factory Orchestration](https://arxiv.org/abs/2611.06946) | 2026-11-03 | single-operator case study, no blinding; *read in part* |
| R14 | Ting Yan: [When "Do Not" Is Not deny: Security Rules in CLAUDE.md vs. Built-In Controls](https://arxiv.org/abs/2608.23550) | 2026-08-24 | primary-measured, 481 files, two blind coders; *read in part*: abstract, introduction, limitations |
| R15 | Ting Yan: [Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach?](https://arxiv.org/abs/2608.27443) | 2026-10-30 (v2) | primary-measured, user study with 113 non-developers; *read in part*: abstract, introduction, limitations |
| R16 | Lulla et al.: [On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents](https://arxiv.org/abs/2601.20404) | 2026-03-30 (v2) | primary-measured, Codex, 124 PRs, 1 run per condition, correctness not measured |
| R17 | Benkovich, Valkov: [Agyn: A Multi-Agent System for Team-Based Autonomous Software Engineering](https://arxiv.org/abs/2602.01465) | 2026-02-07 (v2) | primary, single run compared with published tables; *read in part* |
| R18 | Lin et al.: [Agentic Harness Engineering](https://arxiv.org/abs/2604.25850) | 2026 | primary-measured, ≥2 runs per task, ablation, one campaign; *read in part*: introduction, method, main tables, prediction analysis |
| R19 | Zhang et al.: [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) | 2026 | primary-measured, 9 model–benchmark pairs, 2 attempts, small held-out sets; *read in part* |

## Podcast and book

| ID | Source | Date | Quality |
|---|---|---|---|
| P | [Extract Data podcast (Zyte)](https://extractdata.substack.com), all 14 audio episodes S01E01–E14. We transcribed them locally, and E04 and E11 have gaps. | 2025-08 to 2026-10 | practitioner conversation, opinions |
| P09 | S01E09, *Harness Engineering with Ian Johnson*. The author of the book *Harness Engineering: building reliable workflows around non-deterministic agents* (Leanpub, 2026). | 2026-07-31 | primary-practice. We have not read the book itself (it is paid). We used the interview and the book page. |

## Limits

- Almost everything dates from 2025–2026 and is in English. Most of it comes from vendors and consultants, and vendors have an interest in being believed (F2 says this about O1).
- Controlled measurements: A2, A3, A8, F3, V1, X1–X4 and R1–R19. Many of them run each setting once, and most measure the inner harness on public benchmarks with tests. The practitioner articles are experience, not measurement.
- Not read: Ian Johnson's book and kenimoto's book (both paid).
- No source measures the total cost of building and maintaining a harness (F3 says so).
