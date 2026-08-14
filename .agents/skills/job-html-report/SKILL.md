---
name: job-html-report
description: >
  Generate or update the HTML job-search report from this repository's tracker,
  archives, and application data. Trigger for HTML reports, dashboards, or job
  search summaries.
---

# HTML report workflow

**Codex output rule:** Apply the mandatory command mapping in `AGENTS.md` to
every user-facing next step, example, error, and handoff. Never tell the user to
run a canonical `/...` command; preserve its arguments in the mapped `$job-*` form.

Read and follow `.claude/commands/html-report.md` in full. Preserve the report
schema, privacy rules, output location, and any required validation. Do not
expose personal tracker or application data outside the repository.
