---
name: job-upskill
description: >
  Analyze target or tracked jobs for skill gaps and produce a prioritized
  learning plan with current resources. Trigger for skill gaps, what to learn,
  upskilling, career learning plans, or closing gaps for a target role.
---

# Upskill workflow

**Codex output rule:** Apply the mandatory command mapping in `AGENTS.md` to
every user-facing next step, example, error, and handoff. Never tell the user to
run a canonical `/...` command; preserve its arguments in the mapped `$job-*` form.

Read and follow `.claude/skills/upskill/SKILL.md` in full. Use the candidate
profile, tracker, ranked job state, and report paths defined there. Use the
available web search tool for current learning resources and cite the resulting
sources when the workflow requires it.

Do not create a second report format or infer skills that the canonical workflow
explicitly says to skip. Preserve the hard-skill diff, synthesis tags, heatmap,
study order, and estimated time requirements.
