---
name: job-add-portal
description: >
  Add a new job portal search skill and CLI to this repository. Trigger when the
  user asks to add, scaffold, or integrate a job board or portal.
---

# Add portal workflow

**Codex output rule:** Apply the mandatory command mapping in `AGENTS.md` to
every user-facing next step, example, error, and handoff. Never tell the user to
run a canonical `/...` command; preserve its arguments in the mapped `$job-*` form.

Read and follow `.claude/commands/add-portal.md` in full. Preserve the portable
Agent Skills contract, CLI output schema, robots and user-agent requirements,
tests, documentation, and `/scrape` discovery behavior. Use `apply_patch` for
edits and validate the generated skill with `python3 tools/lint_skills.py`.
