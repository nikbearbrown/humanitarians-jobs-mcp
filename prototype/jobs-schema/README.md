# Jobs, companies and AI exposure schema

This archetype-first schema is a tested SQLite design. The [earlier source trial](../data-model/README.md) is a separate record of the data that was actually sampled. This revision is not loaded in D1 or wired to an MCP endpoint.

**Terminology:** This prototype uses `jobs` and `job_occupations` for role archetypes and their occupation links. In user-facing documentation, these are **roles**, such as Backend Software Developer. A **job posting** is a specific employer's ad. The [career exploration data contract](../../docs/career-exploration.md) describes what the service should return. This terminology note does not rename SQL tables.

## 01 · Jobs and postings

![One archetypal job has versioned titles, aliases and typical skills. A separate match table links posting revisions to job revisions.](01-jobs-and-postings.svg)

## 02 · Companies, legal employers and hiring

![Organization profiles and financials are separate from legal entities, historical filings, and current ads.](02-companies-and-hiring.svg)

## 03 · AI exposure

![AI data retains source release and measure. Task and occupation estimates, firm estimates, actual company observations, and specific posting signals are separate.](03-ai-exposure.svg)

| Source | Native grain and destination |
| --- | --- |
| [O*NET](https://www.onetcenter.org/db_releases.html) | Versioned SOC, task and activity IDs; link role archetypes via reviewed `job_occupations`. |
| [Anthropic](https://www.anthropic.com/research/labor-market-impacts) | Source task and observed evidence go in `work_unit_exposure`; unmatched is different from verified zero. |
| [A New Shape for Work](https://github.com/nikbearbrown/a-new-shape-for-work) | Occupation, weights, phase, exposure, and unknown weight go in `occupation_ai_estimates`. Modeled shares are not measured hours. |
| [Microsoft Working with AI](https://arxiv.org/abs/2507.07935) | Separate metric for Copilot applicability; preserve its work-activity or occupation grain and taxonomy version. |
| [Firm exposure data](https://github.com/gschubert/website/blob/gh-pages/genaiexp_estz_firmscores.csv) | GVKEY and vintage go in `firm_ai_estimates`; verify identity before joining to a legal employer. Exposure is not adoption. |
| [AI Jobs Map](https://github.com/nikbearbrown/ai-jobs-map) and employer evidence | Job-ad evidence goes in `posting_ai_signals`; company disclosures and reviewed classifications stay in `company_ai_observations`. |
| [DOL](https://www.dol.gov/agencies/eta/foreign-labor/performance) and [USCIS](https://www.uscis.gov/h-1b-data-hub) | DOL case records, USCIS employer-year decision counts, and current posting sponsorship statements remain separate. |

Before ingestion, pin release, checksum, source row identity, method, and coverage; confirm the source's reuse terms before exposing data. Never infer exact ad requirements from the typical role or turn an absent signal into a zero.

## Reproduce

```sh
python3 prototype/jobs-schema/make_diagrams.py
python3 prototype/jobs-schema/check_schema.py
```

[Executable SQL](schema.sql) defines all fields and constraints. The [Mermaid diagrams](mermaid/) give additional relationship detail. The checked-in SVGs follow [Jung AI’s architecture documentation](https://github.com/nikbearbrown/jung-ai/tree/main/docs/architecture).
