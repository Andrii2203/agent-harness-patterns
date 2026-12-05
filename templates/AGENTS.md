# <Project name>

<!-- Root instruction file for coding agents (AGENTS.md / CLAUDE.md). Keep it under ~60 lines.
     Put here only what the agent cannot find out by itself, and rules that prevent a failure you have seen (pattern 1).
     Do not describe the folder structure: agents find files on their own, and overviews did not help them (R7).
     Anything a tool can enforce belongs in hooks, permissions or CI, not here (pattern 6). Delete these comments. -->

## What
<One or two sentences: what this project is and who uses it.>
System of record for decisions: `docs/` (start at `docs/index.md`).

## Non-obvious commands and traps
- Verify with: `<one command that runs the checks>`. Done = this passes AND its output is recorded (pattern 9).
- <Non-standard tool or command, e.g. "use uv, not pip" — because <failure it caused>.>
- <Slow or dangerous operation, e.g. "the full test suite takes 20+ min: run `<targeted command>` first" — because <failure>.>

## How to work
- Before starting: read `PROGRESS.md` and `git log -10` (pattern 13).
- One task at a time. When done, update `PROGRESS.md` and commit.
- Do not edit files under `<acceptance/ or tests/acceptance/>` (pattern 8; also blocked by <hook or permission>).
- If a check still fails after 3 attempts, stop and write what you tried in `PROGRESS.md` (pattern 16; limit enforced by <hook or setting>).
- Irreversible actions (<deploys, deletions, payments, external messages>) are denied or gated in <settings file> (pattern 17). This line is a reminder, not the control.

## Topic docs (read only when relevant)
- `docs/testing.md` — <one line>
- `docs/conventions.md` — <one line; style is enforced by the linter, not described here>

## Lessons
Repeated mistakes are recorded in `docs/lessons.md`: date, failure, the check that now prevents it, and when to remove it (patterns 4, 5).
