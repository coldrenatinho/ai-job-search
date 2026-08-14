---
name: job-gmail-sync
description: >
  Synchronize job-application email context into this repository when the user
  asks for Gmail synchronization or mailbox-based application updates.
---

# Gmail synchronization workflow

**Codex output rule:** Apply the mandatory command mapping in `AGENTS.md` to
every user-facing next step, example, error, and handoff. Never tell the user to
run a canonical `/...` command; preserve its arguments in the mapped `$job-*` form.

Read and follow `.claude/commands/gmail-sync.md` in full. Use an available Gmail
connector when present; if it is unavailable, explain the limitation and do not
pretend that messages were read or synchronized. Preserve the command's
privacy, matching, confirmation, and local-state rules.
