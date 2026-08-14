---
name: job-scraper
description: >
  Search configured job portals, scrape and deduplicate new postings, perform
  quick fit checks, and update this repository's job-search state. Trigger for
  finding jobs, searching vacancies, scraping jobs, or requests for new jobs.
---

# Job search workflow

**Codex output rule:** Apply the mandatory command mapping in `AGENTS.md` to
every user-facing next step, example, error, and handoff. Never tell the user to
run a canonical `/...` command; preserve its arguments in the mapped `$job-*` form.

Read and follow `.claude/skills/job-scraper/SKILL.md` in full. Also read
`.claude/skills/job-scraper/search-queries.md` and the relevant portal
`SKILL.md` files under `.agents/skills/` before invoking a CLI. Use each
portal's documented flags; never guess them.

The canonical workflow owns `job_scraper/seen_jobs.json`,
`job_search_tracker.csv`, deduplication, recency, URL validation, mass-posting
detection, language gating, and the untrusted-posting boundary. Keep those
rules unchanged. Use Codex shell/file tools for local state and the available
web tool for web fallback. Run independent portal searches in parallel when
possible and continue if one portal fails.

For the user's natural-language equivalents of `/scrape`, follow the scraper
skill. For ranking or shortlisting, read and follow `.claude/commands/rank.md`
instead.
