# Agent Harness Patterns

**English** · [Українська](README.uk.md)

**Agent = Model + Harness.** The harness is everything around the model: instruction files, tools, hooks, checks, memory, state files, permissions, and where the human fits in. This repository collects the **harness patterns that the industry's own sources agree on**, each with its evidence and a way to check it, so you can apply them to any project and any agent (Claude Code, Codex, Cursor, OpenCode, Gemini CLI and others).

## What's inside

| File | What it is | Use it to |
|---|---|---|
| [PATTERNS.md](PATTERNS.md) | 19 patterns plus emerging ones. Each has Problem, Pattern, Evidence, Apply, Check and Watch out. | Understand what to do and why |
| [CHECKLIST.md](CHECKLIST.md) | One audit question per pattern, with the evidence to look for | Review your own setup in 15 minutes |
| [skills/harness-audit/](skills/harness-audit/SKILL.md) | An Agent Skill that audits the current project against the checklist and writes a report | Let your agent do the audit |
| [templates/AGENTS.md](templates/AGENTS.md) | A short root instruction file (under 60 lines) that follows the patterns | Start a new project right |
| [SOURCES.md](SOURCES.md) | All sources with dates, links and quality labels | Check any claim yourself |

## The patterns at a glance

| # | Pattern | Strength |
|---|---|---|
| 1 | Map, not manual: short root file, details on demand | Strong |
| 2 | Just-in-time context; file search before vector indexes | Strong |
| 3 | Few, high-signal tools; large outputs to files | Strong |
| 4 | Ratchet: every repeated failure becomes a check | Strong |
| 5 | Prune dead weight, one component at a time | Strong |
| 6 | Enforce, don't ask: hooks and linters over prose | Strong |
| 7 | Separate judge: the author doesn't approve its own work | Strong |
| 8 | Protected expectations: the agent can't edit its checks | Strong |
| 9 | Evidence, not claims | Strong |
| 10 | Sensor cadence matches model strength | Measured |
| 11 | Evals from real failures, run many times | Strong |
| 12 | Read the transcripts | Strong |
| 13 | Files as state, explicit handoffs | Strong |
| 14 | Single agent by default; subagents for isolation | Strong |
| 15 | Spend human attention where it matters | Strong |
| 16 | Bounded retries and budget, then escalate | Strong |
| 17 | Human gates the irreversible | Strong |
| 18 | Sandbox, secrets out of reach, bounded goals | Strong |
| 19 | Build on a harness, don't roll your own | Strong |

**Strong** means three or more independent primary sources agree. **Measured** means a controlled experiment backs it. Patterns with less support are listed as *Emerging* at the end of PATTERNS.md.

## Use it in your project

**Option 1: let your agent audit the project.** Copy `skills/harness-audit/` into your agent's skills folder (for Claude Code that is `.claude/skills/harness-audit/`), then ask: *"audit our harness"*. The skill only reads files and writes one report. It changes nothing else.

**Option 2: audit by hand.** Go through [CHECKLIST.md](CHECKLIST.md). Answer each question with yes, partly or no, plus evidence. Fix the most costly "no" first.

**Option 3: start fresh.** Copy [templates/AGENTS.md](templates/AGENTS.md) to your project root, or to `CLAUDE.md`, and fill it in. Keep it short.

## How the patterns were derived

- We read 22 articles and documents (21 in full, plus one long spec in part): Anthropic, OpenAI, LangChain, Thoughtworks / martinfowler.com, Addy Osmani, HumanLayer, Cognition, Browser Use, Hanchung Lee and others. We also read 4 arXiv abstracts and all 14 audio episodes of the *Extract Data* podcast, including the interview with Ian Johnson, author of *Harness Engineering*. The reading date was 2026-12-05.
- We wrote notes for each source first, then built a map of agreements and disagreements, and only then the patterns.
- A pattern is listed only if at least three independent sources support it, or a controlled measurement does. A repost of the same article counts once.
- Quotes are verbatim and were checked against the saved source texts.

**Limits.** Most sources are from 2025–2026, in English, and written by vendors or consultants. Controlled measurements are rare, and no source measures the full cost of building and maintaining a harness. Patterns 5 and 10 say outright that the right harness changes with every new model, so re-check them.

## Contributing

- **Translations.** Add `README.<lang>.md`, and optionally `PATTERNS.<lang>.md`. English stays the reference.
- **Evidence.** A new pattern, or a change to an existing one, needs a source with a link, a date and a verbatim quote. A measurement is better than an opinion.
- **Counter-evidence is welcome.** If your measurements contradict a pattern, open an issue with the numbers.

## License

Text: [CC BY 4.0](LICENSE). Quotes belong to their authors and are used for commentary with attribution.
