---
name: job-outcome
description: >
  Record interview progress, offers, rejections, no-response outcomes, or
  follow-ups for an application in this repository. Trigger for application
  status updates, follow-up drafts, offers, or interview results.
---

# Application outcome workflow

**Codex output rule:** Apply the mandatory command mapping in `AGENTS.md` to
every user-facing next step, example, error, and handoff. Never tell the user to
run a canonical `/...` command; preserve its arguments in the mapped `$job-*` form.

Read and follow `.claude/commands/outcome.md` in full. Preserve the canonical
tracker status vocabulary, legacy read compatibility, application archive
format, follow-up rules, and explicit confirmation before sending or recording
external actions. Use Codex file tools for tracker/archive edits.
