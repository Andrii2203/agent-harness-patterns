# Sources

Every pattern in this repository cites the sources below by their ID. All of them were read in full unless marked otherwise (*abstract only*, *read in part*). Reading date: 2026-12-05.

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
| G1 | Garry Tan: [GBrain spec](https://gist.github.com/garrytan/49c88e83cf8d7ae95e087426368809cb) | 2026-04-05 | primary-practice (a spec; read in part: premises, schema, CLI, skills) |
| D1 | dev.to: [Harness Engineering: 5 Companies, 5 Definitions](https://dev.to/kenimo49/harness-engineering-5-companies-5-definitions-why-everyone-disagrees-on-what-it-means-531h) | 2026 | secondary |
| X1 | arXiv 2603.25723: [Natural-Language Agent Harnesses](https://arxiv.org/abs/2603.25723) | 2026-03 | primary-measured, *abstract only* |
| X2 | arXiv 2603.28052: [Meta-Harness](https://arxiv.org/abs/2603.28052) | 2026-03 | primary-measured, *abstract only* |
| X3 | arXiv 2603.03329: [AutoHarness](https://arxiv.org/abs/2603.03329) | 2026-02 | primary-measured, *abstract only* |
| X4 | arXiv 2603.08640: [PostTrainBench](https://arxiv.org/abs/2603.08640) | 2026-03 | primary-measured, *abstract only* |

## Podcast and book

| ID | Source | Date | Quality |
|---|---|---|---|
| P | [Extract Data podcast (Zyte)](https://extractdata.substack.com), all 14 audio episodes S01E01–E14. We transcribed them locally, and E04 and E11 have gaps. | 2025-08 to 2026-10 | practitioner conversation, opinions |
| P09 | S01E09, *Harness Engineering with Ian Johnson*. The author of the book *Harness Engineering: building reliable workflows around non-deterministic agents* (Leanpub, 2026). | 2026-07-31 | primary-practice. We have not read the book itself (it is paid). We used the interview and the book page. |

## Limits

- Almost everything dates from 2025–2026 and is in English. Most of it comes from vendors and consultants, and vendors have an interest in being believed (F2 says this about O1).
- Controlled measurements exist only in A2, A3, A8, F3 and X1–X4. The rest is experience.
- No source measures the total cost of building and maintaining a harness (F3 says so).
