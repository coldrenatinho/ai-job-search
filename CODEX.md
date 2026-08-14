# Using this project with Codex

This is the Codex quick-start guide for the AI Job Search project.

Codex reads [`AGENTS.md`](AGENTS.md) automatically when it starts in the
repository. The workflow skills live under `.agents/skills/`; their detailed
methodology remains linked to the canonical specifications under `.claude/`.
This follows the Codex conventions for project instructions and reusable skills:
[AGENTS.md documentation](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
and [skills documentation](https://developers.openai.com/plugins/build/skills).

## Start Codex

Run it from the repository root:

```bash
cd ai-job-search
codex
```

If Codex was already open before the skills were added or changed, close it and
start a new session so it rebuilds the project instruction chain.

## Codex workflow skills

Use a `$skill-name` directly in the Codex prompt, optionally followed by the
request details:

| Skill | Use it for |
|-------|------------|
| `$job-setup` | Candidate profile setup and updates |
| `$job-scraper` | Job search, scraping, and deduplication |
| `$job-rank` | Batch ranking and shortlisting |
| `$job-application-assistant` | Fit evaluation, CV, cover letter, and application |
| `$job-interview` | Interview preparation and mock interview |
| `$job-outcome` | Results, status changes, and follow-ups |
| `$job-upskill` | Skill-gap analysis and learning plans |
| `$job-expand` | Discovering additional profile competencies |
| `$job-add-portal` | Adding a new job portal |
| `$job-add-template` | Registering a CV or cover-letter template |
| `$job-html-report` | Generating the offline HTML report |
| `$job-gmail-sync` | Reading and proposing Gmail status updates |
| `$job-notion-sync` | Synchronizing the pipeline to Notion |
| `$job-reset` | Resetting profile or personal documents, with confirmation |

Examples:

```text
$job-setup Configure meu perfil usando os documentos disponíveis.
```

```text
$job-scraper Busque vagas remotas de Python no Brasil.
```

```text
$job-rank Ranqueie as vagas novas e mostre as cinco melhores.
```

```text
$job-application-assistant Avalie esta vaga e prepare minha candidatura:
<URL DA VAGA>
```

Natural-language requests also work:

```text
Prepare meu currículo e minha carta para esta vaga, mas avalie a compatibilidade primeiro:
<URL DA VAGA>
```

## Claude Code versus Codex

The slash commands `/setup`, `/scrape`, `/rank`, `/apply`, `/interview`,
`/outcome`, `/expand`, `/upskill`, `/add-portal`, `/add-template`,
`/html-report`, `/gmail-sync`, `/notion-sync`, and `/reset` belong to Claude
Code. They are documented under `.claude/commands/` and should be used only
inside Claude Code.

In Codex, use the `$job-*` skills above. Do not create a second tracker or
profile format: both runtimes use the same `CLAUDE.md`, profile files,
`job_search_tracker.csv`, `job_scraper/seen_jobs.json`, and application archives.

### Commands suggested by the agent

Every next step shown by the agent must use the Codex form. For example, after
searching it should suggest `$job-rank` or `$job-application-assistant`, after an
interview it should suggest `$job-outcome`, and after a reset it should suggest
`$job-setup`. The `/...` names in canonical files are internal Claude Code
identifiers and must not be presented as executable Codex instructions.

Arguments are preserved during translation: `/setup --section search` becomes
`$job-setup --section search`, and `/outcome Acme` becomes `$job-outcome Acme`.
The complete mandatory mapping is in `AGENTS.md`.

## First-time setup

Before running `$job-setup`, place source material in the appropriate folders:

```text
documents/cv/
documents/linkedin/
documents/diplomas/
documents/references/
```

Then ask Codex to configure the profile. If you have no documents, use:

```text
$job-setup Faça o setup do meu perfil em modo entrevista.
```

## Validation

From the repository root:

```bash
python3 tools/check_codex_compatibility.py
python3 tools/lint_skills.py
python3 -m unittest discover -s tests -t .
```

The first command verifies all Codex adapters; the second validates skills and
Claude Code commands; the last runs the full test suite.
