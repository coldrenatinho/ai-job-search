---
name: job-setup
description: >
  Set up or update the candidate profile for this AI job-search repository from
  documents, a CV, or an interview. Trigger for profile setup, onboarding,
  importing a resume, or updating candidate preferences.
---

# Profile setup workflow

**Codex output rule:** Apply the mandatory command mapping in `AGENTS.md` to
every user-facing next step, example, error, and handoff. Never tell the user to
run a canonical `/...` command; preserve its arguments in the mapped `$job-*` form.

Read and follow `.claude/commands/setup.md` in full. Read `CLAUDE.md` and the
profile methodology files before proposing changes. Preserve the three setup
paths, idempotence, language handling, search configuration, and confirmation
steps. Use Codex file inspection and patching tools in place of Claude Code's
file tools.

Never fabricate missing profile data. Keep personal source documents and
generated state in the paths specified by the canonical workflow.
