---
name: harness-audit
description: Audit the current project's agent harness (instruction files, hooks, tools, checks, evals, state files, permissions) against the Agent Harness Patterns checklist and write a short evidence-based report. Use when the user asks to review, audit or improve how coding agents are set up in this project.
---

# Harness audit

You are auditing the *harness* of this project, meaning everything around the model: instruction files, memory, skills, hooks, tools and MCP servers, checks, evals, state files and permissions. You are not auditing the application code.

## Steps

1. **Inventory (read only).** Find and list, with paths and sizes:
   - root instruction files (`AGENTS.md`, `CLAUDE.md`, `.cursorrules`, `GEMINI.md` and similar) and anything else loaded on every session (memory indexes, imported files);
   - agent settings and hooks (for example `.claude/settings*.json`, `.codex/`, pre-commit config, CI workflows);
   - skills, subagent definitions, MCP server configs;
   - test, lint and type-check commands; acceptance tests; eval sets;
   - state and handoff files (progress, task lists, logs, lessons or incident files).
2. **Measure.** Count the lines in always-loaded instruction text. Count the rules that a tool could enforce instead. Note retry and budget limits if they exist in config.
3. **Answer the checklist.** For each of the 19 questions in the `CHECKLIST.md` bundled next to this file, answer **yes**, **partly** or **no**, and give the evidence: a path, a line or a number. With no evidence, the answer is **no**. Do not guess.
4. **Report.** Write `harness-audit-<YYYY-MM-DD>.md` in the project root:
   - a table: pattern, answer, evidence;
   - the top 3 gaps, ordered by the human attention or risk they cost, each with one concrete next step and the pattern it comes from;
   - what you could not check and why.
5. **Do not change anything else.** This skill only reads and writes the report. Fixes are separate tasks for the human to approve.

## Rules
- Quote paths and numbers. Avoid adjectives.
- If a file is too large to read fully, say so in the report instead of summarizing parts you did not read.
- Never print secrets that you find. Report only that a secret is reachable and where.
