# Humanitarians Jobs MCP

A read-only connector for finding tech and STEM jobs through your own AI assistant. Humanitarians AI supplies source-linked job data. Your assistant handles the conversation; this server does not call a model or pay for anyone's tokens.

**Status:** Architecture and tool contracts only. There is no hosted MCP endpoint yet.

- [Architecture and pilot acceptance checklist](docs/architecture.md)
- [Tool contracts and example exchange](docs/tool-contracts.md)
- [Claude Code research prompt: what the MCP should return](docs/prompts/claude-code-jobs-data-research.md)
- [Cloudflare support after the MVP](docs/cloudflare-funding.md): programs that could cover hosting, and what to have ready
- [Jobs at Humanitarians AI](https://jobs.humanitarians.ai/) is the public front door. The interactive maps are for exploring the landscape; MCP is the main product for querying and taking data into your own workflow.

## Optional companion: ai-jobs

[ai-jobs](https://github.com/nikbearbrown/ai-jobs) is the downloadable toolkit for running a personal search with Codex, Claude Code, or Python. Use Jobs MCP as a read-only source of leads and evidence, or bring your own list. Use the companion to review employer boards, collect dated posting facts into your own private GitHub repo, and optionally send a count-only Slack, Discord, or email digest. The MCP never reads that private repo, collects on your behalf, or sends alerts.

The first MCP pilot covers posting search and lookup. Employer discovery by organization type and role-specific H-1B filing evidence are follow-on capabilities, not live tools. See the [personal search guide](https://github.com/nikbearbrown/ai-jobs/blob/main/docs/personal-job-search.md) for the handoff and how to keep a past filing separate from the current posting's sponsorship language.

For résumé tailoring and gap analysis, the MCP supplies source-linked job and employer requirements. The [private résumé-to-JSON and gap workflow](https://github.com/nikbearbrown/ai-jobs/blob/main/docs/career-evidence.md) runs in the companion. The candidate record never goes to the Jobs MCP. Requirement contracts are planned, not live.

## Data model prototype

[Database Designer source trial](prototype/data-model/README.md): real jobs, employer rows, O*NET role traits and occupational AI exposure; SQLite only, not deployed.

## Jobs and companies schema

![One archetypal job role can classify many individual ads.](prototype/jobs-schema/01-jobs-and-postings.svg)

[See all three schema diagrams](prototype/jobs-schema/), including [companies and hiring evidence](prototype/jobs-schema/02-companies-and-hiring.svg) and [AI exposure](prototype/jobs-schema/03-ai-exposure.svg). [Read the SQL](prototype/jobs-schema/schema.sql). This is a tested SQLite design, not a live D1 deployment.
