# Humanitarians Jobs MCP

**[Read the complete documentation](docs/humanitarians-jobs-mcp.md)** for the architecture, datasets, diagrams, examples, and exact fields.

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

## Jobs MCP supplies context; AI Jobs runs your search

**Jobs MCP** is the read-only data service for the AI Jobs Map. It returns a relevant slice of vetted, annotated records from multiple sources: occupations and their skills, roles and title aliases, companies, postings, historical filing evidence, and, as coverage grows, education and course pathways. Records should say where the information came from, when it was checked, and what was inferred or remains unknown.

**[AI Jobs](https://github.com/nikbearbrown/ai-jobs)** is the optional toolkit you run on your own machine with Codex, Claude Code, or Python. It uses that context to seed a job search, check employer boards, maintain your personal list of jobs, compare posting requirements with the evidence in your résumé JSON, and save a gap analysis you can act on. You can also start with your own leads and use the toolkit without the MCP.

Your résumé JSON, personal job list, saved searches, and gap analysis stay in your local workspace by default. You can explicitly choose to back up your own records in a private repo or send a digest. Jobs MCP does not receive those files, read your private repo, run the gap analysis, or send alerts. Query it with relevant search criteria, such as a role, location, or college, rather than sending your personal dossier. A model client has its own data settings; this boundary describes what goes to **Jobs MCP**.

See the [personal search guide](https://github.com/nikbearbrown/ai-jobs/blob/main/docs/personal-job-search.md) and the [résumé and gap workflow](https://github.com/nikbearbrown/ai-jobs/blob/main/docs/career-evidence.md). The first pilot covers posting search and lookup. Career and course exploration, employer discovery, requirements, and role-specific H-1B evidence are planned capabilities, not live tools.

## Data model prototype

[Database Designer source trial](prototype/data-model/README.md): real jobs, employer rows, O*NET role traits and occupational AI exposure; SQLite only, not deployed.

## Jobs and companies schema

![One archetypal job role can classify many individual ads.](prototype/jobs-schema/01-jobs-and-postings.svg)

[See all eight diagrams and their worked examples](prototype/jobs-schema/). The first three document the tested [SQLite schema](prototype/jobs-schema/schema.sql); the rest show the planned education and course map, skills-gap analysis, private workflow, and end-to-end career discovery. This is not a live D1 deployment.

## Field dictionary

[Jobs Map data dictionary](prototype/jobs-schema/data-dictionary/) separates the existing SQLite fields from the proposed map and local AI Jobs records. It includes the source crosswalk and an independent reviewer prompt.
