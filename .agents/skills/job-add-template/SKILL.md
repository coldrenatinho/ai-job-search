---
name: job-add-template
description: >
  Register and validate a custom CV or cover-letter template for this job-search
  repository. Trigger when the user asks to add or configure a document template.
---

# Add template workflow

**Codex output rule:** Apply the mandatory command mapping in `AGENTS.md` to
every user-facing next step, example, error, and handoff. Never tell the user to
run a canonical `/...` command; preserve its arguments in the mapped `$job-*` form.

Read and follow `.claude/commands/add-template.md` in full. Capture the
template's compile engine, fonts, page limits, style rules, and verification
requirements. Do not mark a template active before the canonical test compile
and registration steps succeed.
