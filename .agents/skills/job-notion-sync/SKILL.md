---
name: job-notion-sync
description: >
  Synchronize job-search tracker or application information with Notion when
  the user asks for Notion sync or a Notion-based job-search update.
---

# Notion synchronization workflow

**Codex output rule:** Apply the mandatory command mapping in `AGENTS.md` to
every user-facing next step, example, error, and handoff. Never tell the user to
run a canonical `/...` command; preserve its arguments in the mapped `$job-*` form.

Read and follow `.claude/commands/notion-sync.md` in full. Use an available
Notion connector when present; if it is unavailable, explain the limitation and
do not claim that a sync occurred. Preserve matching, deduplication, write
confirmation, and privacy rules from the canonical command.
