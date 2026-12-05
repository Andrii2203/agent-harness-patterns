# <Project name>

<!-- Root instruction file for coding agents (AGENTS.md / CLAUDE.md). Keep it under ~60–100 lines.
     Every line must apply to almost every task (patterns 1, 4). Delete these comments. -->

## What
<One or two sentences: what this project is and who uses it.>

Map:
- `src/` — <what lives here>
- `tests/` — <what lives here>
- `docs/` — system of record; start at `docs/index.md`

## Why
<One sentence per major part: what it is for. Helps the agent choose where a change belongs.>

## How to work
- Before starting: read `PROGRESS.md` and `git log -10` (pattern 13).
- One task at a time. When done, update `PROGRESS.md` and commit.
- Verify with: `<one command that runs the checks>`. Done = this passes AND its output is recorded (pattern 9).
- Do not edit files under `<acceptance/ or tests/acceptance/>` (pattern 8).
- If a check still fails after 3 attempts, stop and write what you tried in `PROGRESS.md` (pattern 16).
- Ask before anything irreversible: <list: deploys, deletions, payments, external messages> (pattern 17).

## Topic docs (read only when relevant)
- `docs/architecture.md` — <one line>
- `docs/testing.md` — <one line>
- `docs/conventions.md` — <one line; style is enforced by the linter, not described here>

## Lessons
Repeated mistakes are recorded in `docs/lessons.md` with the check that now prevents them (pattern 4).
