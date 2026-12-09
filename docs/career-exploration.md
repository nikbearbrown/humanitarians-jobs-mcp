# Career exploration: from occupations to roles to openings

The Jobs MCP serves data to the caller's AI assistant. The user should be able to start with a career direction such as “I want to be a software developer” without knowing what to search for on a job board. Their broad training may prepare them for several roles. The service should make those paths visible and help them see which skills carry across roles and which ones they would need to learn.

## What the user can ask

1. **What does this occupation involve?** Explain typical work and return its official title, code and classification version. Include the O*NET baseline for tasks, knowledge, skills, and abilities with source and release.
2. **What roles could I pursue, and what titles should I search?** A Software Developer might explore backend software development or mobile app development. Return common titles and what distinguishes those specialties. For example, a backend role may emphasize API design and data modeling, while a mobile role may emphasize on-device behavior and mobile platform development. These are illustrative, not universal requirements.
3. **How do those roles differ in requirements and AI exposure?** Show role-specific evidence from postings or other documented sources separately from inherited occupation baselines. If role-level exposure has not been measured or estimated with a documented method, report it as unknown. An occupational estimate may be shown alongside it, clearly labeled. AI exposure describes tasks and a particular measure, not a forecast of replacement.
4. **Which employers have listings for that role?** Link to specific postings and return what each employer actually states. Required, preferred, and unstated must remain distinct.

## What each result needs to carry

| Record | Fields to return |
| --- | --- |
| Occupation | `occupation_id`, classification system and version, occupation code, title, description, source-linked capability and task records, and occupation-level AI exposure where available |
| Role | `role_id`, canonical title, aliases, specialty description, candidate occupation links with evidence, role-specific capability evidence, and role-level AI exposure or an explicit unknown |
| Job posting | `posting_id`, posted title, company and legal employer when known, matched role and basis, location, employment arrangement, stated requirements, source link, last verified date, and posting status |
| Capability evidence | Lexicon concept ID, kind (skill, knowledge, or ability), scope (occupation, role, or posting), source and locator, release or observation date, and measurement or requirement type |
| AI exposure evidence | Scope, source release, metric and method, value and units, period, and coverage or missingness where available |

Reuse the [Irreducibly Human Work Lexicon](https://github.com/nikbearbrown/irreducibly-human-work-lexicon) for concept IDs, aliases, and its sourced O*NET baseline. The Jobs MCP serves those records alongside the role and posting evidence. It does not create another capability vocabulary or treat an inherited baseline as a posting requirement.

## How filing evidence helps map roles

A [public Department of Labor case record](https://www.dol.gov/agencies/eta/foreign-labor/performance) can link an employer's title as filed to an occupational code. Across usable releases, count distinct H-1B labor cases by normalized role and occupation. Return the count, share, distinct resolved legal employers, years covered, and unresolved cases. Show multiple candidate occupations when the evidence splits. Keep the raw code, classification version where known, title, and case reference so the mapping can be checked. Filing counts describe the available filing records, not all jobs, hires, or visa approvals.

Keep an employer's historical occupation match, any stronger role match, and a current posting's sponsorship statement separate.

## Implementation status

This is a target data contract, not a list of live tools. The [pilot contract](tool-contracts.md) covers posting search and lookup. The [schema prototype](../prototype/jobs-schema/) is a tested SQLite design; it is not wired to a hosted MCP endpoint.
