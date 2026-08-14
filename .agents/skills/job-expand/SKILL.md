---
name: job-expand
description: >
  Discover additional competencies from candidate documents, public profiles,
  projects, and references and propose additive profile updates. Trigger for
  expanding a profile or finding hidden skills.
---

# Profile expansion workflow

**Codex output rule:** Apply the mandatory command mapping in `AGENTS.md` to
every user-facing next step, example, error, and handoff. Never tell the user to
run a canonical `/...` command; preserve its arguments in the mapped `$job-*` form.

Read and follow `.claude/commands/expand.md` in full. This workflow is additive:
it must not overwrite existing profile facts or invent competencies. Use the
repository's source folders and the available web tool exactly as specified by
the canonical workflow, then ask for confirmation before writing proposed data.
