---
name: job-reset
description: >
  Reset candidate profile or personal documents in this job-search repository.
  Trigger only when the user explicitly asks to reset, clear, or start over.
---

# Reset workflow

**Codex output rule:** Apply the mandatory command mapping in `AGENTS.md` to
every user-facing next step, example, error, and handoff. Never tell the user to
run a canonical `/...` command; preserve its arguments in the mapped `$job-*` form.

Read and follow `.claude/commands/reset.md` in full. This operation is
destructive: resolve the requested scope, show exactly what would be cleared,
and obtain explicit confirmation before deleting or replacing anything. Use
recoverable operations where practical and never broaden the requested scope.
