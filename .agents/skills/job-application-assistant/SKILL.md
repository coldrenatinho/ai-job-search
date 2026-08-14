---
name: job-application-assistant
description: >
  Evaluate a job posting against the candidate profile, tailor a CV, write a
  cover letter, record an application, or prepare interview material. Trigger
  for job applications, resumes, CVs, cover letters, job fit, career strategy,
  or interview preparation in this repository.
---

# Job application workflow

**Codex output rule:** Apply the mandatory command mapping in `AGENTS.md` to
every user-facing next step, example, error, and handoff. Never tell the user to
run a canonical `/...` command; preserve its arguments in the mapped `$job-*` form.

This is the Codex-native entrypoint for the repository's application workflow.
The detailed methodology is kept in the canonical files under `.claude/` so
Claude Code and Codex cannot silently diverge.

Before acting:

1. Read `CLAUDE.md` and the relevant profile files under
   `.claude/skills/job-application-assistant/`.
2. Read `.claude/skills/job-application-assistant/SKILL.md`.
3. For a specific operation, read the matching file under `.claude/commands/`:
   `.claude/commands/apply.md`, `.claude/commands/interview.md`,
   `.claude/commands/setup.md`, `.claude/commands/expand.md`, or another command named
   by the request.

Translate the canonical workflow's tool names to the tools available in the
current Codex session: use repository file search/read tools or shell commands
for `Read`, `Glob`, and `Grep`; use the available web tool for `WebFetch` and
`WebSearch`; and use `apply_patch` for file edits. Preserve every ordering,
confirmation, factual-grounding, untrusted-posting, PDF, and ATS requirement.

The user may express the request in Portuguese or English. Do not require a
Claude Code slash command. Ask for missing job input or confirmation exactly
where the canonical workflow requires it.
