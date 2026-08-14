---
name: job-rank
description: >
  Batch-score and shortlist jobs already collected by this repository's scraper.
  Trigger for rank jobs, shortlist vacancies, triage scraped jobs, or compare
  new postings against the candidate profile.
---

# Job ranking workflow

**Codex output rule:** Apply the mandatory command mapping in `AGENTS.md` to
every user-facing next step, example, error, and handoff. Never tell the user to
run a canonical `/...` command; preserve its arguments in the mapped `$job-*` form.

Read and follow `.claude/commands/rank.md` in full. Read the profile and scoring
files it names before scoring. Use Codex's available web and shell tools in
place of Claude-specific tool names, but preserve the escalation order for
failed posting retrieval, the language gate, tracker exclusion, JSON output
schema, and status updates.

Ranking is triage only. Do not substitute it for the full `/apply` evaluation,
do company research during ranking, or invent scores from a title when the
posting cannot be retrieved.
