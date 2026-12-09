# Jobs, companies and AI exposure schema

This archetype-first schema is a tested SQLite design. The [earlier source trial](../data-model/README.md) is a separate record of the data that was actually sampled. This revision is not loaded in D1 or wired to an MCP endpoint.

**Terminology:** This prototype uses `jobs` and `job_occupations` for role archetypes and their occupation links. In user-facing documentation, these are **roles**, such as Backend Software Developer. A **job posting** is a specific employer's ad. The [career exploration data contract](../../docs/career-exploration.md) describes what the service should return. This terminology note does not rename SQL tables.

The examples below use one fictional robotics career search. They illustrate what the records mean; no employer, course section, sponsorship statement, or exposure score in the examples is asserted as real. Plates 03–10 include planned relationships or workflow, labeled as such. [Read the field-by-field dictionary](data-dictionary/README.md) for exact SQL and proposed additions.

## 01 · Occupations, roles, and postings

![Versioned occupation codes, reusable roles, and individual postings.](01-jobs-and-postings.svg)

**Worked example.** The broad occupation *Software Developers* (2018 SOC 15-1252) includes roles such as *Robotics Software Developer* and *Mobile Software Developer*. Two companies can advertise distinct postings for the robotics role. A posting titled “Robotics Software Engineer II” is mapped by its duties. “ROS 2 required” belongs to this ad only unless other evidence supports a role-level association.

## 02 · Companies, legal employers, and hiring

![Organization profiles, legal entities, historical filings, and current postings.](02-companies-and-hiring.svg)

**Worked example.** In the fictional data, Harbor Robotics advertises the role under its brand; Harbor Robotics Labs LLC is the legal employer. A past H-1B labor filing under that legal entity and SOC 15-1252 supports occupation-level history. If the old title was only “Software Engineer,” the robotics role is unverified. If today's ad says nothing about sponsorship, current sponsorship is unknown.

## 03 · AI exposure

![Source evidence leads to capability evidence, which informs the role profile.](03-ai-exposure.svg)

**Worked example.** A backend developer role requires SQL query writing and judgment about safe migrations. Evidence about AI drafting SQL informs query writing through a reviewed mapping. If there is no corresponding evidence for migration judgment, it stays unknown. The role profile derives from those capability records. The old occupation join remains in SQL as legacy context, not a role score.

## 04 · Degrees and career pathways

![College and degree records linked to occupations and roles through sourced pathways.](04-degrees-and-careers.svg)

**Worked example.** A fictional College of Engineering offers a B.S. in Mechanical Engineering with a Robotics concentration. A student can explore mechanical engineering and related roles such as Robotics Mechanical Design Engineer. Searching backward from that role can reveal electrical or computer engineering alternatives. The college catalog confirms what is offered; the pathway says what can prepare someone; only the ad tells us what an employer asks for.

## 05 · Courses, sections, and syllabi

![Subject, catalog course, term section, syllabus, and assessment evidence.](05-courses-and-syllabi.svg)

**Worked example.** Search the subject *Control Systems* and find *Feedback Control I*. A fictional fall section's syllabus includes a motor-speed lab where students tune a controller and explain overshoot. Another section lists feedback control but supplies no assessment evidence. Both can be relevant; only the first syllabus shows how that skill is assessed.

## 06 · Capabilities and the private gap analysis

![Shared capability vocabulary and separate occupational, role, posting, and résumé evidence.](06-capabilities-and-gaps.svg)

**Worked example.** The student's local résumé JSON links a capstone to Python and sensor integration. A target role calls for feedback control; the résumé has no evidence of it yet. AI Jobs can surface the motor-speed lab from the course data as a chance to practice and demonstrate it. The MCP never gets the résumé or the gap report.

## 07 · What the MCP serves and what stays private

![Vetted source data passes through the read-only MCP into the local AI Jobs workflow.](07-service-and-private-workspace.svg)

**Worked example.** AI Jobs sends “robotics, Boston, College of Engineering” as search criteria. The MCP returns a relevant subset with role sources, dated employer-board observations, and course evidence where available. The user's assistant checks fresh leads, saves the personal job list, and compares the results with local résumé evidence. Those personal records stay on the user's side.

## 08 · End-to-end: follow the map

![Current students and graduates explore occupation, role, skills, employers and sponsorship evidence.](08-end-to-end-discovery.svg)

**Worked example.** “I'm interested in robotics. What should I take, and where could I work?” The map starts from Mechanical Engineering, shows both design and software roles, and points to *Feedback Control I* for the skill gap. On the job side it finds Harbor Robotics' example ad and shows its historical legal-employer filing separately from the ad's unknown sponsorship status. A graduate can start at the same role and go straight to openings without the course detour.

## 09 · Organizations, locations, and addresses

![Organization, site, address history, and hiring geography are separate records.](09-organization-locations.svg)

**Worked example.** Harbor Robotics has an office in Boston and a lab in Lowell. Each site has its own address. The Lowell posting can point to the lab, but a separate posting accepting US-remote applicants specifies a region without a site. A Boston mailing address on the employer’s filing does not make Boston the worksite.

## 10 · Private career targets and gaps

![The private résumé and targets are compared with a cached public reference snapshot.](10-private-career-objects.svg)

**Worked example.** The person saves Robotics Engineers as a career target and Robotics Controls Engineer as a specific role target. The MCP returns the public role's capability context. Their local résumé documents Python, but not production C++. The gap report records “C++ not documented” and can link a relevant course. The résumé, targets, and report are not transmitted.

## Sources and measurement scope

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
python3 prototype/jobs-schema/make_dictionary.py --check
```

[Executable SQL](schema.sql) defines all fields and constraints. The [Mermaid diagrams](mermaid/) give additional relationship detail. The checked-in SVGs follow [Jung AI’s architecture documentation](https://github.com/nikbearbrown/jung-ai/tree/main/docs/architecture).
