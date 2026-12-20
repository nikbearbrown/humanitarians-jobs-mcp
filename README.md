# Humanitarians Jobs MCP

[Browse the Jobs Map profile atlas: organizations, roles, occupations, and dictionary](profiles/README.md)

**[Read the complete documentation](docs/humanitarians-jobs-mcp.md)** for the architecture, datasets, diagrams, examples, and exact fields.

## Live pilot and dataset coverage

Verified December 20, 2026 · snapshot `jobs-mcp-pilot-2026-12-20-v4` · [MCP endpoint](https://jobs-mcp-pilot.humanitarians-jobs-worker.workers.dev/mcp) · [health](https://jobs-mcp-pilot.humanitarians-jobs-worker.workers.dev/health)

| Measure | Count |
| --- | ---: |
| Organizations served by the pilot | 1,066 |
| Organizations with searchable, source-checked descriptions | 888 |
| Organizations with recorded locations | 645 |
| Organizations with a recruiting route | 230 |
| Organizations with a verified focus tag | 2 |
| Accepted records across all entity types in the [pinned dataset](https://github.com/nikbearbrown/jobs-mcp-dataset/blob/088f51f87241ea76c0d3d93e52452fb4e0b4eaf0/dataset/manifest.json) | 3,420 |

**What changed in v4:** The same 1,066 organizations, rebuilt from the current dataset. 47 more organizations (25 labs and 22 academic units) now have a source-checked city from reviewed headquarters batches.

**What changed in v3:** The same 1,066 organizations are easier to search: queries can match the 888 checked descriptions, and results return compact pointers with evidence links. Call `describe_coverage` for the current snapshot and filters. Recruiting routes are places to look, not live vacancies. The pilot does not serve current openings, sponsorship eligibility, or role and occupation details.

**December 19 overnight review:** [28 proposals and four recruiting leads](https://github.com/nikbearbrown/jobs-mcp-dataset/tree/dataset/claude-2026-12-19/review/to-review/2026-12-19) were staged for review. None were promoted into the accepted dataset or deployed.

## Executive summary

The **live Jobs MCP gives your AI vetted organization data**, including employers and labs. Occupation, role, and learning data are in the broader dataset or planned for future releases. The **AI Jobs skill uses that context on your side** to run a personal search: fetch fresh postings from the boards you choose, narrow the results, prepare application materials from your own evidence, and send the updates you opt into.

**Occupation → role → job listing:** Software Developer is an occupation. React Developer is a role. One employer’s advertised React Developer opening is a job listing. **The live Jobs MCP helps you discover organizations. AI Jobs Skills searches live boards for actual listings that match your targets.** The MCP does not list current openings.

![Jobs MCP helps you discover occupations and roles. Your AI Jobs skill checks live boards for specific openings.](docs/images/discovery-and-personal-search.svg)

See the [full executive summary, example, and current skill capabilities](docs/humanitarians-jobs-mcp.md#executive-summary). The organization-first pilot is live. See the verified coverage below.

- [Build plan: first vetted release](docs/build-plan.md)
- [Data rights and attribution](docs/data-rights.md)
- [Architecture and pilot acceptance checklist](docs/architecture.md)
- [Tool contracts and example exchange](docs/tool-contracts.md)
- [Claude Code research prompt: what the MCP should return](docs/prompts/claude-code-jobs-data-research.md)
- [Cloudflare support after the MVP](docs/cloudflare-funding.md): programs that could cover hosting, and what to have ready
- [Jobs at Humanitarians AI](https://jobs.humanitarians.ai/) is the public front door. The interactive maps are for exploring the landscape; MCP is the main product for querying and taking data into your own workflow.

## How to use it: résumé → targets → gap analysis

![Three steps: turn your résumé into reviewed JSON facts, choose target organizations, occupations and roles, and compare the two to decide what to document or develop.](docs/images/career-workflow.svg)

[Follow the three-step workflow and see a worked example](docs/career-workflow.md).

## Jobs MCP supplies context; AI Jobs runs your search

**Jobs MCP** supplies public discovery context. **[AI Jobs](https://github.com/nikbearbrown/ai-jobs)** uses your Claude, Codex or other setup and compute to collect fresh postings from the boards you choose, filter them, compare exact qualifications locally and optionally send a digest to Slack, Discord or email. Use AI Jobs with or without the MCP.

Your résumé, desired targets, watchlists, results and gap analysis stay in your workspace by default. You can choose a private repository or an alert destination. The MCP sees public lookup parameters only; it does not fetch jobs on demand or receive personal files.

## Data model prototype

[Database Designer source trial](prototype/data-model/README.md): historical job-posting snapshots, employer rows, O*NET occupation traits and occupational AI exposure; SQLite only, not deployed.

## Jobs and companies schema

![One role can classify many individual job listings.](prototype/jobs-schema/01-jobs-and-postings.svg)

[See all ten diagrams and their worked examples](prototype/jobs-schema/). Some diagrams document the tested [SQLite schema](prototype/jobs-schema/schema.sql); the rest show the planned education and course map, skills-gap analysis, private workflow, and end-to-end career discovery. This is not a live D1 deployment.

## Field dictionary

[Jobs Map data dictionary](prototype/jobs-schema/data-dictionary/) separates the existing SQLite fields from the proposed map and local AI Jobs records. It includes the source crosswalk and an independent reviewer prompt.
