# Humanitarians Jobs MCP

A read-only data service for exploring tech and STEM careers through your own AI assistant. Start with “I want to be a software developer.” The Jobs MCP is designed to explain what that occupation involves, show the roles and titles you could pursue within it, and help you compare them before looking at individual openings. The assistant handles the conversation; the MCP serves source-linked data and does not call a model.

**Status:** The posting-search pilot is not hosted. Career exploration is the product direction, not a live tool.

## Explore education and career paths

Start with your college, a degree, an occupation, or a title you saw in a job ad. Follow those links in either direction: **“What could I do with this degree?”** or **“What could I study at my college to get into this kind of work?”** The [career map design](docs/career-exploration.md#explore-paths-in-both-directions) separates programs a college offers, pathways that can prepare you, and requirements an employer actually states.

## Occupations, roles, and job postings

| Level | Example | What the Jobs MCP should serve |
| --- | --- | --- |
| **Occupation** | Software Developers (2018 SOC `15-1252`) | The broad career area: typical duties and the [Lexicon's O*NET baseline](https://github.com/nikbearbrown/irreducibly-human-work-lexicon) for knowledge, skills, and abilities. Show occupational AI exposure with its source and date. |
| **Role** | Backend Software Developer or Mobile App Developer | A specialty someone could pursue within that career. Show common titles, distinct duties, skills and requirements, and role-specific AI exposure where evidence supports it. |
| **Job posting** | Senior Backend Engineer at a particular employer | A dated listing: employer, location, employment arrangement, stated requirements, and the source link and verification status. |

One occupation can lead to many roles, and many postings can describe the same role. Job titles are the words employers use; they are clues to roles, not standardized identifiers. [See the career exploration data contract](docs/career-exploration.md).

- [Architecture and pilot acceptance checklist](docs/architecture.md)
- [Tool contracts and example exchange](docs/tool-contracts.md)
- [Claude Code research prompt: what the MCP should return](docs/prompts/claude-code-jobs-data-research.md)
- [Cloudflare support after the MVP](docs/cloudflare-funding.md): programs that could cover hosting, and what to have ready
- [Jobs at Humanitarians AI](https://jobs.humanitarians.ai/) is the public front door. The interactive maps are for exploring the landscape; MCP is the main product for querying and taking data into your own workflow.

## Optional companion: ai-jobs

[ai-jobs](https://github.com/nikbearbrown/ai-jobs) is the downloadable toolkit for running a personal search with Codex, Claude Code, or Python. Use Jobs MCP as a read-only source of leads and evidence, or bring your own list. Use the companion to review employer boards, collect dated posting facts into your own private GitHub repo, and optionally send a count-only Slack, Discord, or email digest. The MCP never reads that private repo, collects on your behalf, or sends alerts.

The first MCP pilot covers posting search and lookup. Career exploration, employer discovery by organization type, and role-specific H-1B filing evidence are follow-on capabilities, not live tools. See the [personal search guide](https://github.com/nikbearbrown/ai-jobs/blob/main/docs/personal-job-search.md) for the handoff and how to keep a past filing separate from the current posting's sponsorship language.

For résumé tailoring and gap analysis, the MCP supplies source-linked job and employer requirements. The [private résumé-to-JSON and gap workflow](https://github.com/nikbearbrown/ai-jobs/blob/main/docs/career-evidence.md) runs in the companion. The candidate record never goes to the Jobs MCP. Requirement contracts are planned, not live.

## Data model prototype

[Database Designer source trial](prototype/data-model/README.md): real jobs, employer rows, O*NET role traits and occupational AI exposure; SQLite only, not deployed.

## Jobs and companies schema

![One archetypal job role can classify many individual ads.](prototype/jobs-schema/01-jobs-and-postings.svg)

[See all three schema diagrams](prototype/jobs-schema/), including [companies and hiring evidence](prototype/jobs-schema/02-companies-and-hiring.svg) and [AI exposure](prototype/jobs-schema/03-ai-exposure.svg). [Read the SQL](prototype/jobs-schema/schema.sql). This is a tested SQLite design, not a live D1 deployment.
