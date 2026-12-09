# Career exploration: from occupations to roles to openings

This is the second product feature, followed by course discovery. See the [organization-first product order](product-priorities.md). The MCP supplies context; live fetching and personal comparison stay in the AI Jobs companion.

The Jobs MCP serves data to the caller's AI assistant. The user should be able to start with a career direction such as “I want to be a software developer” without knowing what to search for on a job board. Their broad training may prepare them for several roles. The service should make those paths visible and help them see which skills carry across roles and which ones they would need to learn.

## Where the personal work happens

The MCP returns source-linked context chosen by search criteria, such as a target role and college. The [AI Jobs companion](https://github.com/nikbearbrown/ai-jobs) combines that context with the user's own résumé JSON and saved postings on their machine. It records demonstrated skills and skills not yet evidenced, and can suggest roles to explore and courses to investigate. A missing résumé item is not proof that the person lacks the skill. None of the résumé, personal job list or gap analysis is sent to Jobs MCP.

## Explore paths in both directions

The Jobs MCP serves a map of education and work, so a person can start with what they know and discover the next options. These are example paths, not claims about a specific college's offerings:

- **From a college:** “I’m in the College of Engineering. What degrees does my school offer, and where could they take me?” Start with the institution and college, list their actual degree programs and concentrations, then show related occupations and roles.
- **From a desired job title:** “I want a robotics job. What should I study?” Resolve the title into plausible roles and occupations, show typical entry education and relevant programs, and filter to the student's college when requested. Compare what specific postings require with what a degree could help prepare someone to do.
- **From a degree or occupation:** “What could I do with mechanical engineering?” Show several occupations or roles, including adjacent options, then follow a role to employers and verified postings.

The two paths meet at **degree program ↔ occupation** and, where supported, **concentration ↔ role**. Both links are many-to-many. One degree can open several career paths, one role can be reached through several educational paths, and a role can map to more than one occupation. There is no guarantee of employment or single required degree inferred from a pathway.

Keep three kinds of evidence distinct: a **college catalog** documents what a specific institution offers; [IPEDS completion records](https://nces.ed.gov/ipeds/datacenter/DataFiles.aspx?gotoReportId=7&surveyNumber=3&year=-1) describe reported awards by institution, award level, and field; and the [CIP–SOC crosswalk](https://nces.ed.gov/ipeds/cipcode/post3.aspx?y=56) relates fields of study to occupations as potential preparation. The crosswalk does not establish hiring outcomes, current offerings, or degree requirements. Each path should return its evidence and date, and say when a step is inferred or unknown.

Education records in the target map include institution, college, degree level, program title, CIP code and version where available, and concentration. Links carry source, date, and relationship type: offered by, typical entry education, prepares for, or a requirement of a particular posting. This is planned data, not an education catalog already loaded into the prototype.

## What the user can ask

1. **What does this occupation involve?** Explain typical work and return its official title, code and classification version. Include the O*NET baseline for tasks, knowledge, skills, and abilities with source and release.
2. **What roles could I pursue, and what titles should I search?** A Software Developer might explore backend software development or mobile app development. Return common titles and what distinguishes those specialties. For example, a backend role may emphasize API design and data modeling, while a mobile role may emphasize on-device behavior and mobile platform development. These are illustrative, not universal requirements.
3. **How do those roles differ in requirements and AI exposure?** Show the knowledge, skills, and abilities the role requires. Use direct capability observations or explicitly reviewed links from measured work to each capability. Derive a role profile only from comparable evidence at that level; show coverage and unknowns. An occupational benchmark may be shown separately, but it is not a role score or a forecast of replacement.
4. **Which employers have listings for that role?** Link to specific postings and return what each employer actually states. Required, preferred, and unstated must remain distinct.

## What each result needs to carry

| Record | Fields to return |
| --- | --- |
| Occupation | `occupation_id`, classification system and version, occupation code, title, description, source-linked capability and task records, and occupation-level AI exposure where available |
| Role | `role_id`, canonical title, aliases, specialty description, candidate occupation links with evidence, role-specific capability evidence, and capability-derived exposure profile with coverage, or an explicit unknown |
| Job posting | `posting_id`, posted title, company and legal employer when known, matched role and basis, location, employment arrangement, stated requirements, source link, last verified date, and posting status |
| Capability evidence | Lexicon concept ID, kind (skill, knowledge, or ability), scope (occupation, role, or posting), source and locator, release or observation date, and measurement or requirement type |
| AI exposure evidence | Scope, source release, metric and method, value and units, period, and coverage or missingness where available |

Reuse the [Irreducibly Human Work Lexicon](https://github.com/nikbearbrown/irreducibly-human-work-lexicon) for concept IDs, aliases, and its sourced O*NET baseline. The Jobs MCP serves those records alongside the role and posting evidence. It does not create another capability vocabulary or treat an inherited baseline as a posting requirement.

## How filing evidence helps map roles

A [public Department of Labor case record](https://www.dol.gov/agencies/eta/foreign-labor/performance) can link an employer's title as filed to an occupational code. Across usable releases, count distinct H-1B labor cases by normalized role and occupation. Return the count, share, distinct resolved legal employers, years covered, and unresolved cases. Show multiple candidate occupations when the evidence splits. Keep the raw code, classification version where known, title, and case reference so the mapping can be checked. Filing counts describe the available filing records, not all jobs, hires, or visa approvals.

Keep an employer's historical occupation match, any stronger role match, and a current posting's sponsorship statement separate.

## Implementation status

This is a target data contract, not a list of live tools. The [pilot contract](tool-contracts.md) covers organization discovery and recruiting-route lookup. The [schema prototype](../prototype/jobs-schema/) is a tested SQLite design; it is not wired to a hosted MCP endpoint.

See the [field dictionary](../prototype/jobs-schema/data-dictionary/) for implemented fields, proposed locations and capability exposure, and the private companion data contract.
