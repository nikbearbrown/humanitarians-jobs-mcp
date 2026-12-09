# Humanitarians Jobs MCP

**[Read the complete documentation](docs/humanitarians-jobs-mcp.md)** for the architecture, datasets, diagrams, examples, and exact fields.

Discover organizations that do work you're interested in, understand the occupations and roles behind that work, and find courses that teach the capabilities you want to build. The Jobs MCP serves vetted, dated context. It is not a live job board.

**Status:** the organization-first pilot is proposed, not deployed. The existing SQLite schema is a local prototype, not a hosted endpoint.

## Four features, in order

1. **Organization discovery:** find companies, labs, universities, nonprofits and other organizations. See what they do, what work or roles the evidence supports, their historical H‑1B records where reviewed, and where they list jobs.
2. **Occupation and role discovery:** explore real career categories, specialties, title variants, and what people actually do. Use Shape of Work to explain the breakdown when scope and evidence permit.
3. **Course discovery:** find learning options and see what they teach or assess, including courses at your institution where coverage exists.
4. **Gap analysis:** your AI compares public role requirements with your local evidence, then uses selected roles and approved organization leads to find actual postings.

See [product priorities and worked examples](docs/product-priorities.md).

- [Build plan: first vetted release](docs/build-plan.md)
- [Data rights and attribution](docs/data-rights.md)
- [Architecture and pilot acceptance checklist](docs/architecture.md)
- [Tool contracts and example exchange](docs/tool-contracts.md)
- [Claude Code research prompt: what the MCP should return](docs/prompts/claude-code-jobs-data-research.md)
- [Cloudflare support after the MVP](docs/cloudflare-funding.md): programs that could cover hosting, and what to have ready
- [Jobs at Humanitarians AI](https://jobs.humanitarians.ai/) is the public front door. The interactive maps are for exploring the landscape; MCP is the main product for querying and taking data into your own workflow.

## Jobs MCP supplies context; AI Jobs runs your search

**Jobs MCP** supplies public discovery context. **[AI Jobs](https://github.com/nikbearbrown/ai-jobs)** uses your Claude, Codex or other setup and compute to collect fresh postings from the boards you choose, filter them, compare exact qualifications locally and optionally send a digest to Slack, Discord or email. Use AI Jobs with or without the MCP.

Your résumé, desired targets, watchlists, results and gap analysis stay in your workspace by default. You can choose a private repository or an alert destination. The MCP sees public lookup parameters only; it does not fetch jobs on demand or receive personal files.

## Data model prototype

[Database Designer source trial](prototype/data-model/README.md): real jobs, employer rows, O*NET role traits and occupational AI exposure; SQLite only, not deployed.

## Jobs and companies schema

![One archetypal job role can classify many individual ads.](prototype/jobs-schema/01-jobs-and-postings.svg)

[See all ten diagrams and their worked examples](prototype/jobs-schema/). Some diagrams document the tested [SQLite schema](prototype/jobs-schema/schema.sql); the rest show the planned education and course map, skills-gap analysis, private workflow, and end-to-end career discovery. This is not a live D1 deployment.

## Field dictionary

[Jobs Map data dictionary](prototype/jobs-schema/data-dictionary/) separates the existing SQLite fields from the proposed map and local AI Jobs records. It includes the source crosswalk and an independent reviewer prompt.
