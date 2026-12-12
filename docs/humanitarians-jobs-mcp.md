# Humanitarians Jobs MCP

## Executive summary

**Humanitarians Jobs MCP hands your AI a vetted slice of data so you can decide what work to pursue, where to look, and what to learn next.** It helps you:

1. **[Discover organizations](humanitarians-jobs-mcp.md#1-organization-discovery).** Find companies, research labs, universities, nonprofits, and other potential employers you didn't know about. See what they do, why they match, what historical H‑1B evidence is available, and where they recruit.
2. **[Discover occupations and roles](humanitarians-jobs-mcp.md#2-occupation-and-role-discovery).** Start with a career such as Software Developer, then explore roles such as React Developer. See what people actually do, the skills involved, and the breakdown of work from [A New Shape for Work](https://github.com/nikbearbrown/a-new-shape-for-work/tree/main/research-data) where the evidence supports it.
3. **[Discover courses](humanitarians-jobs-mcp.md#3-course-discovery).** Find courses that teach or assess the skills you want, including options at your institution where coverage exists.
4. **[Run a private gap analysis](humanitarians-jobs-mcp.md#4-gap-analysis).** Use the public work and skill evidence to compare a target role with your own history. Your AI does the comparison; the MCP never gets your résumé or gap report.

<a name="what-skills-abilities-knowledge-experience-and-degrees-mean"></a>

### How to use it: résumé → targets → gap analysis

![Three steps: reviewed résumé JSON, a separate target profile, and a private gap analysis that leads to an action plan.](images/career-workflow.svg)

[Read the workflow and worked example](career-workflow.md). The MCP provides public reference evidence; the personal comparison happens outside the server.

### What knowledge, abilities, skills, experience, and credentials mean

These answer different questions. Here's how they might show up for a **React Developer**:

| Kind | What it means | Example |
| --- | --- | --- |
| **Knowledge** | Facts, principles, or concepts you understand and can explain. | Explain how browser events propagate and why that matters to an interface. |
| **Ability** | A broader capacity you can use across different tasks and tools. | Use deductive reasoning to trace a bug from symptoms to its cause, even in an unfamiliar framework. |
| **Skill** | Something you have learned to do through instruction or practice. | Build and test a React component. |
| **Experience** | Work you have actually done in a specific setting, with a record of your contribution. | Maintained an accessibility feature during a four-month co-op; a shipped change and its tests show what you did. |
| **Credential** | A qualification or attainment formally awarded by an identifiable issuer. Degrees, professional certifications, licenses, and some certificates are different types of credentials. | A BS in Computer Science awarded by a university, or an industry certification with an issuer verification link. |
| **Degree** | A formal academic qualification awarded after completing a program. | A BS in Computer Science. An individual course or an unfinished degree is a separate education record. |

The first three distinctions follow the [O*NET Content Model](https://www.onetcenter.org/content.html). Check a credential against the issuer where possible. An awarded degree documents an academic qualification; it does not by itself establish any particular skill. A course can teach or assess a skill, but a catalog description does not prove that you took it or mastered it. A role profile describes the work generally; only a specific listing can tell you what that employer says is required, preferred, or unspecified.

The **MCP supplies public context** about the role and relevant education. **AI Jobs Skills compares it privately** with your evidence and the requirements in live listings. If your portfolio shows React work but no accessibility testing, that means the testing skill is **not yet evidenced**, not necessarily absent. You could link a test you already wrote or choose a course or project that lets you demonstrate it.

### Occupation → role → job listing

| Term | Example | Where you find it |
| --- | --- | --- |
| **Occupation:** a broad career category | **Software Developer** | Jobs MCP |
| **Role:** a specialization or kind of work within an occupation | **React Developer** | Jobs MCP |
| **Job (job listing):** one specific opening advertised by an employer | **React Developer at a particular employer**, with its own location, requirements, and application link | AI Jobs Skills, fetched from the live board |

One occupation can lead to many roles, and many employers can advertise openings for the same role. The MCP gives you the occupation and role profiles, common title variants, and sourced leads on where employers recruit. It does **not** list current openings. **AI Jobs Skills takes the occupations or roles you choose and searches live job boards for the actual listings.** For example, if you choose React Developer, it can look for titles such as React Developer and Frontend Engineer on your chosen boards; check the ad itself for React and the stated requirements before calling it a match.

![Jobs MCP lets you explore an occupation such as Software Developer and a role such as React Developer. AI Jobs Skills checks live boards for specific openings.](images/discovery-and-personal-search.svg)

**AI Jobs does the day-to-day search.** In your own Claude, Codex, or other AI workspace, turn approved recruiting links into a private watchlist. Fetch fresh listings from supported boards for the occupations or roles you picked, then narrow them by stated requirements and your preferences. Your AI can explain which postings look like a fit and why, or flag what it still can't verify. Save the shortlist in your workspace or private repository and opt into a digest to Slack, Discord, or email. Use your own assistant and compute; the MCP is not the collector and does not send alerts.

![A robotics search goes from an evidence-backed lab lead and a role profile to a private skill check, checked job listings, and an optional digest.](images/from-discovery-to-digest.svg)

**What the skill already does:** [Personal Job Search](https://github.com/nikbearbrown/ai-jobs/blob/329fbcf73cb7b07fd64f7b9f6d90a981454aac0f/docs/personal-job-search.md) can collect approved Greenhouse, Lever and Ashby boards, keep dated private results, filter by title terms, and send an opt-in counts-and-coverage digest. [CV to JSON](https://github.com/nikbearbrown/ai-jobs/blob/329fbcf73cb7b07fd64f7b9f6d90a981454aac0f/docs/career-evidence.md) supports a private, evidence-linked career record, a basic comparison with supplied requirements, and selecting confirmed facts for a tailored résumé. Richer fit filtering and a dedicated cover-letter workflow are planned; your assistant can already help draft a letter from reviewed facts. You review what it writes. Nothing applies on your behalf.

**Build status:** The organization-discovery MCP is a proposed first release, not a hosted service. The companion can run with hand-picked board leads today.

_Generated from the individual files by `python3 docs/build_master.py`._

## Contents

- [1. Organization discovery](#1-organization-discovery)
- [2. Occupation and role discovery](#2-occupation-and-role-discovery)
- [3. Course discovery](#3-course-discovery)
- [4. Gap analysis](#4-gap-analysis)

**Reference material**

- [Project overview](#project-overview)
- [Build plan and data rights](#build-plan-and-data-rights)
- [What the data can serve](#what-the-data-can-serve)
- [Architecture and tool contracts](#architecture-and-tool-contracts)
- [Diagrams and worked examples](#diagrams-and-worked-examples)
- [Field dictionary and private workspace](#field-dictionary-and-private-workspace)
- [Prior trial and current review gates](#prior-trial-and-current-review-gates)
- [Prompts for independent review](#prompts-for-independent-review)

## Product priorities and boundaries

The **Jobs MCP is a discovery service**, not a role server or a live job board. Its first job is to show people organizations they didn't know existed or didn't know did the work they care about. It serves vetted, dated context from multiple sources. The optional [AI Jobs skill](https://github.com/nikbearbrown/ai-jobs/blob/main/docs/personal-job-search.md) uses that context on the person's side.

The numbered sections below are the product order, not a claim that all four features are implemented. In the first three, the MCP supplies shared evidence and the user's AI helps explore it. The fourth belongs to the user's AI and local skill. Listings change quickly: searching live postings, maintaining watchlists, and sending digests are the companion's work, using the person's Claude, Codex or other setup and compute.

## 1. Organization discovery

![How organizations connect to legal employers, recruiting sources, and historical H‑1B filings.](../prototype/jobs-schema/02-companies-and-hiring.svg)

**Question:** “What organizations around Boston do robotics perception or applied AI? I only know the big ones.”

An organization can be a company, nonprofit, government group, university, research institute or lab. Let the user discover a lab in its own right even if a parent university is the legal employer. Offices and legal entities don't become organizations or hiring routes by sharing an address or website. Use `organization_id` at the service boundary; the prototype's legacy `company_id` name does not restrict the directory to companies.

| Return | Evidence and limits |
| --- | --- |
| Name, organization type, focus and a reason it matched | Dated evidence about what it does, including AI **and** other work. Cite an official lab project, organization publication, audited classification, or another specific source. Label self-description, inferred match and independent evidence distinctly. |
| Groups, locations, and kinds of roles | Show related labs/legal entities and the evidence for links; show observed or well-sourced role families as examples of work, not claims of current openings. Don't silently attribute a university's activity to every lab. |
| H‑1B history where mapped and covered | Show the reviewed legal entity, period, role/occupation scope, and status-specific case counts. “No record in the covered releases,” “unmapped entity,” and “no coverage” are different. Historical filings aren't current sponsorship. |
| Where the organization lists jobs | Official careers URL, supported public board identifier such as provider and board key, match evidence and date, or a manual careers/recruiting route when no supported board is verified. A research lab may route hiring through its parent, but only when sourced. |

The [Dec. 9 AI Jobs probe](https://github.com/nikbearbrown/ai-jobs/blob/329fbcf73cb7b07fd64f7b9f6d90a981454aac0f/data/companies/ats-coverage.md) found readable boards for 713 of 2,574 company seeds. Use the board data as a starting point, not as the definition of who exists or hires. Labs, universities and nonprofits need additional curated sources.

**Worked example (fictional):** A search for “sensor fusion for mobile robots” surfaces a robotics lab the user has never heard of. The MCP cites its published navigation project, explains what part is AI and what part is controls, and links to the university's recruiting route with evidence. A historical H‑1B filing under the university remains university-level context unless the lab and type of work can be linked. No live vacancy or sponsorship promise is implied.

## 2. Occupation and role discovery

![How an occupation connects to specialized roles and individual job listings.](../prototype/jobs-schema/01-jobs-and-postings.svg)

**Question:** “I want to work as a software developer. What roles could I pursue, and what would I actually do in each?”

Use three distinct levels: **occupation** (Software Developer), **role** (React Developer), and **job listing** (one employer’s specific React Developer opening). A role can map to more than one occupation, and employers use different titles for similar work. Preserve alternate titles and uncertain mappings. The MCP returns only occupation and role profiles, plus supporting public context. The [AI Jobs Skills companion](https://github.com/nikbearbrown/ai-jobs/blob/main/docs/personal-job-search.md) uses the chosen profiles and recruiting routes to search live boards, inspect the current postings, and return matching job listings.

Return a plain-language breakdown of duties, tasks, work activities, knowledge, skills and abilities. Use [A New Shape for Work](https://github.com/nikbearbrown/a-new-shape-for-work/tree/main/research-data) to show how work differs across activities such as building, deliberating, verifying or sustaining, where the source and method support it. Return source, method, unit, scope, release and coverage. A weighted task share is not measured time spent. A source at occupation level stays an occupation benchmark. A role breakdown requires role-specific evidence; AI exposure for a role is derived from evidence about the capabilities its work requires. Unknown and measured zero are different.

**Worked example (illustrative):** Start at Software Developer. Discover React Developer as a role that can involve building components, managing state, and testing interfaces. Compare it with Backend Developer. Choose React Developer and pass it to AI Jobs Skills along with your approved boards. The skill can search for React Developer and Frontend Engineer titles and check whether the live ad actually calls for React. Its output is a link to a specific listing; the MCP’s output is a description of the work and the evidence behind it.

## 3. Course discovery

![How a subject connects to catalog courses, term sections, syllabi, and assessed skills.](../prototype/jobs-schema/05-courses-and-syllabi.svg)

**Question:** “Where can I learn feedback control or sensor fusion, ideally at my college?”

Allow discovery by subject, provider or institution/college, capability and target role. Distinguish a catalog course from a particular term section and distinguish a syllabus revision from both. Return course, prerequisites, delivery/access details when sourced, the current offering status if verified, and the specific module or assessment supporting a claimed capability. Mark the evidence as **mentioned, taught, or assessed**. Link relevant degree paths as preparation, not as hiring requirements. Course suggestions remain useful even when a current section can't be confirmed, provided the uncertainty is visible.

**Worked example (fictional):** A catalog lists Feedback Control I. A dated syllabus for one section has a lab measuring overshoot and tuning a controller. That supports an assessed feedback-control learning lead for that section. It does not say every section teaches it the same way or that the user has mastered it.

## 4. Gap analysis

![How public role evidence is compared with résumé evidence and career targets in the private workspace.](../prototype/jobs-schema/10-private-career-objects.svg)

**Question:** “Given what I've actually done, which of these occupations and roles make sense to pursue, and what would I need to learn or show?”

The user's AI compares their local résumé evidence with the public occupation/role capability context they selected. It records demonstrated evidence, claims needing review, and capabilities not documented. It can suggest coursework, practice or a portfolio artifact to close a gap. This exploratory role comparison doesn't tell someone they qualify or don't qualify for a specific ad. Once the AI Jobs skill fetches a real posting locally, compare the exact advertised requirements separately, preserving required/preferred and alternatives rather than treating a typical role skill as mandatory.

The companion then uses the selected organization/board leads and chosen role/title filters to fetch fresh ads through allowed sources. Use the person's own Claude, Codex or other assistant, compute and credentials. Keep their résumé, targets, jobs and comparison in their workspace, with an optional private repository and user-configured Discord, Slack or email digest. Public search arguments are visible to the service while it answers; do not retain them as a profile. No private histories, posting lists or gap reports go to Jobs MCP.

**Worked example (fictional):** A local résumé cites a Python sensor-data lab, but has no evidence for real-time C++ control. The AI suggests a course and a portfolio project, then watches the approved lab and company recruiting sources for Robotics Controls Engineer, Robotics Software Engineer and related titles. An ad asking for “degree or equivalent experience” is evaluated as alternatives, not as two mandatory requirements.

---

## Project overview

<!-- source: README.md -->
### Humanitarians Jobs MCP

[Browse the Jobs Map profile atlas: organizations, roles, occupations, and dictionary](../profiles/README.md)

**[Read the complete documentation](humanitarians-jobs-mcp.md)** for the architecture, datasets, diagrams, examples, and exact fields.

#### Executive summary

The **Jobs MCP hands your AI vetted discovery data** about organizations, occupations and roles, courses, and capabilities you can check against your own experience. The **AI Jobs skill uses that context on your side** to run a personal search: fetch fresh postings from the boards you choose, narrow the results, prepare application materials from your own evidence, and send the updates you opt into.

**Occupation → role → job listing:** Software Developer is an occupation. React Developer is a role. One employer’s advertised React Developer opening is a job listing. **Jobs MCP helps you discover occupations and roles. AI Jobs Skills searches live boards for actual listings that match those targets.** The MCP does not list current openings.

![Jobs MCP helps you discover occupations and roles. Your AI Jobs skill checks live boards for specific openings.](images/discovery-and-personal-search.svg)

See the [full executive summary, example, and current skill capabilities](humanitarians-jobs-mcp.md#executive-summary). The organization-first MCP is proposed, not deployed; the companion works with manually chosen board leads today.

- [Build plan: first vetted release](build-plan.md)
- [Data rights and attribution](data-rights.md)
- [Architecture and pilot acceptance checklist](architecture.md)
- [Tool contracts and example exchange](tool-contracts.md)
- [Claude Code research prompt: what the MCP should return](prompts/claude-code-jobs-data-research.md)
- [Cloudflare support after the MVP](cloudflare-funding.md): programs that could cover hosting, and what to have ready
- [Jobs at Humanitarians AI](https://jobs.humanitarians.ai/) is the public front door. The interactive maps are for exploring the landscape; MCP is the main product for querying and taking data into your own workflow.

#### How to use it: résumé → targets → gap analysis

![Three steps: turn your résumé into reviewed JSON facts, choose target organizations, occupations and roles, and compare the two to decide what to document or develop.](images/career-workflow.svg)

[Follow the three-step workflow and see a worked example](career-workflow.md).

#### Jobs MCP supplies context; AI Jobs runs your search

**Jobs MCP** supplies public discovery context. **[AI Jobs](https://github.com/nikbearbrown/ai-jobs)** uses your Claude, Codex or other setup and compute to collect fresh postings from the boards you choose, filter them, compare exact qualifications locally and optionally send a digest to Slack, Discord or email. Use AI Jobs with or without the MCP.

Your résumé, desired targets, watchlists, results and gap analysis stay in your workspace by default. You can choose a private repository or an alert destination. The MCP sees public lookup parameters only; it does not fetch jobs on demand or receive personal files.

#### Data model prototype

[Database Designer source trial](../prototype/data-model/README.md): historical job-posting snapshots, employer rows, O*NET occupation traits and occupational AI exposure; SQLite only, not deployed.

#### Jobs and companies schema

![One role can classify many individual job listings.](../prototype/jobs-schema/01-jobs-and-postings.svg)

[See all ten diagrams and their worked examples](../prototype/jobs-schema). Some diagrams document the tested [SQLite schema](../prototype/jobs-schema/schema.sql); the rest show the planned education and course map, skills-gap analysis, private workflow, and end-to-end career discovery. This is not a live D1 deployment.

#### Field dictionary

[Jobs Map data dictionary](../prototype/jobs-schema/data-dictionary) separates the existing SQLite fields from the proposed map and local AI Jobs records. It includes the source crosswalk and an independent reviewer prompt.

---

## Build plan and data rights

<!-- source: docs/build-plan.md -->
### Build plan: ship the smallest vetted Jobs MCP

**Start with organization discovery.** Build a small version that answers: “Who does the kind of work I’m interested in, why did they match, and where can I look for their jobs?” Open that slice to a small pilot as soon as the sources and behavior check out. We do not need a complete labor-market database, a perfect schema, or all four features to start.

The MCP serves **our reviewed derived records** and **approved public facts or published measurements** when useful. It does not expose raw upstream datasets. A value can be public yet still inappropriate for this product, and a derived value can still be subject to the source’s terms. See [data rights and attribution](data-rights.md) for exact license decisions and [the source audit](data-analysis/README.md) for evidence about coverage.

#### Release 0: one useful organization lookup

**Scope:** Greater Boston robotics and applied AI. Start with a few hand-verified records, then grow to roughly 15–25 if it is quick to substantiate them. Include commercial employers, representative research labs, and nonprofits. This is an initial geography/topic, not a promise of coverage or a minimum head count for shipping.

##### What we can produce now

| Response field | Use the data we already have | Evidence required before it appears |
| --- | --- | --- |
| Organization name, type and geography | Existing company/board data and startup leads; supplement with official lab/institution and nonprofit pages. Deduplicate by reviewed identity, not domain/string alone. | Source and checked date for each identity, place or classification. A lab’s affiliate relationship is distinct from the legal employer. |
| What it does and why it matched | Write short, factual descriptions and topic tags from official project pages, research outputs, product evidence or dated public reports. Derive match reasons from reviewed tags, not marketing text copied into the MCP. | At least one specific source for each reason. Distinguish products, research, internal use, and hiring signals. If an AI activity is not evidenced, leave it absent. |
| Where to look for jobs | Start with the existing [AI Jobs company and board data](https://github.com/nikbearbrown/ai-jobs/tree/main/data/companies), then verify the official recruiting link and optional provider/board key. Return a manual lead when the platform is unsupported. | `official_careers_page`, `verified_board`, `shared_or_parent_route` or `not_verified`; source URL, observation date, scope. Don't strip a lab’s identity just because its route is the university’s careers page. |
| Historical H‑1B evidence | Only include when reviewed exact-entity history is already available with defined years, record type and status. Otherwise return unknown or omit this field with a coverage reason. | Scoped legal-employer match and filing coverage. Certified, denied and withdrawn are separate. Neither “no matching records” nor “unknown” means “never sponsored.” **This is not a launch dependency.** |

Three **source-backed starter candidates**, not populated MCP records: [Boston Dynamics](https://bostondynamics.com/faq/) demonstrates autonomous inspection workflows, with a separate [official careers page](https://bostondynamics.com/careers/); [MIT CSAIL’s Robust Robotics Group](https://www.csail.mit.edu/research/robust-robotics-group) describes robot perception and planning research, with [MIT's institutional job route](https://hr.mit.edu/jobs) kept separate from the lab; [MassRobotics' resident-jobs board](https://www.massrobotics.org/massrobotics-resident-startups/) helps find resident organizations, but those ads are **not** MassRobotics jobs. No claims about hiring now or H‑1B were verified for these examples.

##### Build and release steps

1. **Make one vetted snapshot.** Use a small manifest with stable IDs and a reviewed `organization → evidence → recruiting routes` projection. Keep raw capture and third-party text out of the projection. Record who checked the fact, when, source scope and release, derivation version, and the permitted output fields. Join public facts (e.g., an official business office address) only if helpful and scoped to the right site; an address is never required to browse.
2. **Build the thinnest serving layer.** Implement [three read-only tools](tool-contracts.md): discover organizations, get organization detail, and list bounded facets. Begin with a synthetic D1 fixture and then load the vetted slice. Don't migrate all 38 prototype tables: use a small projection and keep candidate or unapproved fields out of it. Don't make website URL unique. A failed board check doesn't establish absence or closure.
3. **Prove the boundary and the results.** Fail fixture builds with unapproved fields, missing evidence, or ambiguous identity promoted to confirmed. Checkbox tests: real organization types including a lab; shared domain does not merge entities; parent recruiting route is labeled; missing and empty coverage differ; exact source/checked dates appear; allowlisted public-only arguments; private keys and unknown fields rejected; argument values not written to logs or exported. Verify rollback with two small snapshots.
4. **Run a small preview.** Test tool discovery and each call in MCP Inspector and in one actual client. Verify health with a real D1 read and user-visible error behavior on an unavailable projection. Measure p95 CPU, D1 reads/query count, payload size and total runtime with predictable queries and misses. Put only the small vetted snapshot behind the preview and capture corrections. Don't change production DNS or build a daily job feed. Source claims can be added or fixed with the next reviewed release.

**Release gate:** Every served match reason and recruiting route has independently checkable evidence, every unknown is labeled, and closed input/logging/rollback tests pass. For the first slice, have a second reviewer verify the small set and hold any ambiguous record rather than delaying the whole slice. No UI redesign or complete taxonomy is required.

#### What we get next, in product order

| Increment | What to collect or derive | Minimum useful release |
| --- | --- | --- |
| **1b. Organization evidence depth** | Verified legal entities/affiliations and physical sites; official recruiting-route coverage beyond common ATS providers; DOL main and additional-worksite rows with release windows, statuses and reviewed entity resolution. Separate board data, historical hiring evidence, and direct signs of AI activity. | A few organizations with defensible, date-bounded H‑1B summaries. Add employer and topic coverage gradually; no assumptions about the uncovered employers or “never sponsors.” |
| **2. Occupation and role discovery** | Load official SOC/O*NET classification and rated work/capabilities. Start with one reviewed role family and ambiguous title fixtures. Add published AI/Shape of Work context at the source grain, and build role-specific task distributions and capability links independently. | A short list of roles and a legible breakdown of actual work. No generic role exposure score until task/capability evidence, weights, comparable units and uncertainty are sound. |
| **3. Course discovery** | One current institution catalog and a permitted sample of term sections/syllabi with source locators. Create reviewed course→capability links marked mentioned/taught/assessed. Keep catalog vs availability separate. | A handful of verified courses for one topic or role family, with prerequisites and term only where confirmed. No private PDFs or claim of mastery. |
| **4. Private gap analysis and fresh jobs** | Local career-evidence JSON and target IDs; grouped qualifiers from a locally fetched, permitted ad. Use reviewed capability joins and alternative handling. The user brings Claude/Codex, their compute and digest destination. | Show one indexed example of evidenced vs not documented, one degree-or-equivalent alternative, and a course or portfolio next step. Job fetching, freshness checks, watchlists, personal qualifications and Discord/Slack/email remain the user's side. |

Do not wait for releases 1b–4 to deliver release 0. Refresh only what changed, keep the last known good snapshot, and review new source/field licenses as coverage grows. This plan does not authorize deployment, spending, forwarding data, or collecting from sources that disallow it.

---

<!-- source: docs/data-rights.md -->
### Data rights: published facts, licensed scores, and Jobs Map derivations

**Policy:** default to a compact derived projection. Serve an unchanged data point only when it is a relevant, approved public fact or explicitly reusable published measurement. Do not serve a source feed, raw ad or syllabus text, commercial data, private data, or a dump of an open dataset simply because it is accessible. Transforming data does not bypass source terms. This is a conservative release policy, not permission to make a new restricted extraction.

#### Can we attach an Economic Index score?

**Yes, at its original scope and with attribution**, when the exact release is cleared in our manifest. The pinned [Anthropic Economic Index readme](https://huggingface.co/datasets/Anthropic/EconomicIndex/raw/4e5f69fab13a9c3f7d0dcc31a6f893a9818738f6/README.md#license) says data are CC BY and code MIT. Its machine-readable front matter says MIT; do not use that tag as the data license. The pinned human-readable notice does not specify a CC BY version, so preserve the exact wording and verify any release-specific license/version link before issuing a final public data manifest. Do not treat separate releases as covered automatically. Attribution should identify Anthropic, the release, source file/link, license notice, and whether we changed or joined the data.

I checked the pinned [occupation file](https://huggingface.co/datasets/Anthropic/EconomicIndex/resolve/4e5f69fab13a9c3f7d0dcc31a6f893a9818738f6/labor_market_impacts/job_exposure.csv): it has 756 rows, and the row for detailed SOC **15‑1252, Software Developers**, reports **0.288** in `observed_exposure`. We may attach that published occupational benchmark to the matching occupation as **Anthropic observed exposure**. It is an index informed by theoretical capability and observed Claude usage under Anthropic’s method, not a percent of employees replaced, a measurement of current employer behavior, or a Backend Developer role score. [Method](https://www.anthropic.com/research/labor-market-impacts)

A capability or role result is a **new Jobs Map derivation**, not a pasted Anthropic number. Use the separate [task penetration file](https://huggingface.co/datasets/Anthropic/EconomicIndex/resolve/4e5f69fab13a9c3f7d0dcc31a6f893a9818738f6/labor_market_impacts/task_penetration.csv), versioned O*NET task/activity links, reviewed capability edges, and role-specific evidence. Keep the original values and links separate from the result, report coverage, and mark unknown where evidence is missing. Company/organization AI activity comes from separate evidence; no copying of occupation or role scores onto companies.

#### Source-by-source license and output decision

| Source | License/terms evidence checked or remaining | What to share; what to derive |
| --- | --- | --- |
| **Anthropic Economic Index** | Pinned README: data CC BY; code MIT; exact CC BY version not stated in that notice. Verify file/release terms at promotion. | Approved task/occupation measurements at their original scope, with attribution, source and method. Derive capability links and role summaries ourselves; no raw release mirror or proxy promoted to role. |
| **O*NET 31.0** | [CC BY 4.0, with published exceptions and trademark guidance](https://www.onetcenter.org/license_db.html). Check selected tables against exceptions and retain USDOL/ETA credit, license link, and modification disclosure. | Approved codes, activity links and published ratings; derive readable occupation profiles, taxonomy alignment, and proposed KSA links. Preserve scale and release. No endorsement claim. |
| **Microsoft Working with AI v1.1** | [Repository CC BY 4.0 notice](https://github.com/microsoft/working-with-ai/blob/550c00c9d1b054ac78b87da3a26165bace334779/LICENSE.txt); use the citation specified in its README. | Selected published occupation and work-activity values after versioned joins; distinguish user and AI measures. Not interchangeable with Anthropic penetration or observed exposure. |
| **OpenAI GPTs are GPTs** | [Repository MIT license](https://github.com/openai/GPTs-are-GPTs/blob/0471612fef3cc22b74fb884d27bff9dbd3770582/LICENSE); retain required notice; apply separately bundled source terms when relevant. | Published potential-exposure labels split by rubric and annotator; derive cautious comparisons using versioned task IDs. Not real-world deployment evidence. |
| **A New Shape for Work** | [HAI CC BY 4.0 data/documentation + MIT code](https://github.com/nikbearbrown/a-new-shape-for-work/blob/89e8228d89c0069a65c547fbb2e445482ab9264d/LICENSE-CC-BY.md). Upstream O*NET, Anthropic, posting corpora and Lexicon credits/terms still apply. | Approved published phase breakdowns and counts with their method and source coverage. Derive role-specific breakdowns only from role evidence; do not reinterpret weighted tasks as measured time. |
| **Irreducibly Human Work Lexicon** | [MIT repository license](https://github.com/nikbearbrown/irreducibly-human-work-lexicon/blob/main/LICENSE). Retain third-party credits and per-record provenance. | Stable IDs, approved short definitions and reviewed KSA links; don't expose unrelated restricted source excerpts or treat draft labels as validated. |
| **BLS and official public data: DOL, USCIS, IPEDS/CIP, SEC** | [BLS](https://www.bls.gov/bls/linksite.htm) and [DOL](https://beta.dol.gov/about/notices/website-content-and-publication-practices) say their own content is generally public domain with third-party exceptions. [USCIS](https://www.uscis.gov/tools/reports-and-studies/h-1b-employer-data-hub), [IPEDS](https://nces.ed.gov/ipeds/datacenter/DataFiles.aspx), and [SEC datasets](https://www.sec.gov/data-research/sec-markets-data) are official public sources; review terms/fields release by release, especially supplied third-party material. | Serve selected official codes, relevant public business-address facts, scoped public wage statistics or registry IDs where approved. Derive case counts and histories, reviewed identity/location links, CIP→SOC pathways, and dated financial context. No filing workbook, contacts/FEINs, confidential fields, or unsupported cleared status. |
| **AI Jobs, AI Jobs Map, Startup Jobs; ATS feeds, employer sites** | Public code and collections are not blanket downstream permission; no standard GitHub license was returned for those three repo checks. Review explicit data notices, original employer/provider terms, and HAI authority to redistribute selected records. | Prefer verified public careers links, approved board references, short original topic summaries, source dates, and aggregate role signals where cleared. Derive organization discovery. No full ad text, board mirroring through the MCP or personal trackers. |
| **Course catalogs and Human Share syllabi** | A publicly readable catalog or syllabus is not an open license. The Human Share manifest restricts reuse to metadata and source pointers unless permission is established. | Serve approved catalog facts, official links and original reviewed capability summaries. Do not publish syllabus/assignment files or private LMS paths. A course→capability link is ours and requires a source locator. |
| **Historical job-ad archives** | Shape of Work documents ODC-By for the LinkedIn snapshot and Apache 2.0 for the separate analyst corpus. Collection/metadata licenses do not necessarily clear the individual third-party ad text. Verify each release and row’s intended use. | At most approved aggregate title/role evidence and methodology. No raw ad bodies, live listing claims, or company-wide conclusions from a convenience sample. |
| **Felten AIOE / DAIOE, Yale Budget Lab, Eisfeldt firm scores, Webb** | No redistribution permission confirmed for the specific files reviewed/catalogued. Public download or a citation request is not an explicit release license. Keep documented cite-only decisions. | Link/cite research in documentation. Do not serve scores or underlying rows until cleared. Use a properly licensed alternative at its own scope. |
| **WRDS / CRSP / Compustat / Revelio / Lightcast** | Contract- or vendor-restricted; access does not confer permission to redistribute. [WRDS policy](https://wrds-www.wharton.upenn.edu/pages/about/data-download-and-analysis-policy/). No new access or extraction in this review. | Keep out of MCP and public releases by default, including disclosive derivatives. Obtain agreement-specific permission before even considering an aggregate. Prefer official public issuer and workforce statistics where adequate. |

#### What we need to create, rather than copy

1. **Organization discovery:** from public identity and official descriptions/projects, create reviewed summaries, topic tags, affiliations and “why this matched.” Link recruiting routes and site purpose. Store originals only in authorized staging, not in the MCP.
2. **H‑1B history:** from OFLC releases and reviewed employer identities, create case counts by entity, period, status and occupation/role scope. Deduplicate overlapping releases and label missing coverage. USCIS employer-year counts stay in their own series.
3. **Occupation, role and exposure:** from taxonomy, task ratings, role evidence and approved AI releases, create reviewed role mappings, work breakdowns and capability evidence. Exact published values can travel alongside our derivations, with separate labels and scope. Don't silently combine independent measures.
4. **Course discovery:** from official catalogs and allowed syllabus pointers, create the institution/course/section links and reviewed mentioned/taught/assessed statements. Never turn course completion into proof of skill.
5. **Gap analysis and fresh postings:** these are local personal derivatives, not hosted data. The user's chosen assistant gets public context and fetches approved posting sources using their own compute.

Every release record needs `source_url`, exact `release_id` or observation date, locator, `license_basis` and link/notice, attribution, change summary, scope, allowed output fields and `rights_status`. Only approved facts or derivations may enter the serving projection. Test that an extra raw-data field and any unknown or restricted source fail promotion. Keep revocation possible by recording which served records depend on a source. Terms and data rights in this document should be revisited against the exact releases before production.

---

## What the data can serve

<!-- source: docs/data-analysis/README.md -->
### From HAI research data to the Jobs MCP

**Current decision:** the first release is organization discovery and recruiting-route handoff, not a live posting service. Next comes occupation and role discovery, then course discovery; gap analysis and fresh posting collection run on the user's side. The source families below remain useful, but daily postings are local inputs or dated research context, not an initial MCP feed. See the [four features](product-priorities.md).

**Status:** this is a source audit and build plan, not an ingest or deployment. A source can be accessible, joinable, and still not cleared to serve. In the tables below, *buildable* means we inspected enough to define a pilot; *review first* means the source or joins cannot yet support the advertised feature; *research only* means do not put those records in the service. See the [source register](data-analysis/source-register.md) for all catalog entries and the expanded Human Share manifest, [observed counts](data-analysis/audit-results.json), and the [SQL and target field dictionary](../prototype/jobs-schema/data-dictionary).

For the sequence of deliverables and release gates, see the [build plan](build-plan.md). For release-specific licenses, approved public facts, and scores, see [data rights](data-rights.md).

#### How data reaches the MCP

```mermaid
flowchart LR
  S[Approved source releases] --> L[Offline staging and source IDs]
  L --> M[Versioned joins and evidence]
  M --> V[Rights checks and held-out validation]
  V --> P[Immutable public-field snapshot]
  P --> D[D1 indexed read projection]
  D --> W[Read-only MCP Worker]
  W --> C[AI Jobs client]
  R[Local résumé, saved targets, personal postings] --> G[Local gap analysis]
  C --> G
```

**Example:** A request for engineering roles returns the reviewed role IDs, matched occupation codes, relevant checked postings and evidence links. If the matching job board failed its latest check, the response can show the previous observation as stale, with `coverage_status: partial`. If exact requirements were not reviewed, it returns `requirements_status: uninspected`, not an empty list that implies no requirements. The user's private facts and gap results do not enter the diagram's serving path. The source checks here did not run the Worker, D1 or the projection.

#### What we can derive now

| Layer and source | What we have and how to map it | What the MCP can serve | What not to claim |
| --- | --- | --- | --- |
| Occupation taxonomy and context: [O*NET](https://www.onetcenter.org/database.html), [BLS SOC](https://www.bls.gov/soc/2018/home.htm) | Use the official code hierarchy. Keep `taxonomy=ONET-SOC-2019` or `SOC-2018` distinct from O*NET release `31.0`. Join on versioned codes, not label strings. Occupation → KSA ratings join at release/code/element/scale, preserving N, suppression, missingness and rating dates. Add Job Zone, tasks and education distribution separately. | **Buildable:** occupation names, descriptions, related occupations, official codes and level, typical KSA/task context. Attribute O*NET and identify derived fields. | Software Developers SOC 15-1252 is *detailed* in BLS nomenclature; it is broader than a role in the product sense. Typical context is not a posting requirement. |
| Roles, aliases and titles: [AI Jobs](https://github.com/nikbearbrown/ai-jobs/tree/584f2c8640d2e5b603b4ca9db2947c759d6826be/data/titles), [Jobs Data reference](https://www.onetcenter.org/db_releases.html), [Work Lexicon](https://github.com/nikbearbrown/irreducibly-human-work-lexicon) | Seed role archetypes from our title families and reviewed occupational examples. Normalize without losing the original string. BLS direct matches and O*NET title rows give candidate SOCs, not role identities. Link aliases and roles to occupations many-to-many with basis and scope. Use job duties for confirmation where the ad is available; keep title-only candidates separate. Preserve Lexicon concept IDs, kinds, source namespace and release. | **Buildable:** search exact titles, aliases and a small reviewed role catalog. Return candidate branches for ambiguous searches. | Do not auto-map every title, label a candidate posting confirmed, or conflate a source's skill alias with proof of ability. |
| Employers and live boards: [AI Jobs Dec. 9 snapshot](https://github.com/nikbearbrown/ai-jobs/tree/329fbcf73cb7b07fd64f7b9f6d90a981454aac0f/data/jobs/2026-12-09), [collector schema](https://github.com/nikbearbrown/ai-jobs/blob/329fbcf73cb7b07fd64f7b9f6d90a981454aac0f/schema/job.schema.json) | `provider + board + source_id` identifies a posting; use dated observations for source status and checks. Map company/brand separately. Exact advertisement fields: title, URL, observed dates, stated location, workplace mode, schedule/engagement where available, structured compensation where stated. Keep source-inferred seniority and track distinct. Resolve duplicates across boards only with explicit evidence. | **Buildable:** “observed on a successfully checked board on [date],” with ready-to-open links, stated filters and coverage. Distinguish unlisted, unavailable, redirected and explicitly closed. | An open count is not a census; `gone` in the collector is absence from a successful board check, not confirmed closure. An old carried-forward listing is not newly verified. |
| Company type and hiring routes: [Startup Jobs](https://github.com/nikbearbrown/startup-jobs/tree/10277b848a951c7cf48cac1508a5b7435bfffdab/data), [AI Jobs Map](https://github.com/nikbearbrown/ai-jobs-map/tree/cbccde3c928139ef6f71f939bffc60e6b6d9fd61/pipeline/ai_jobs_map), [Reallocation Engine data](https://github.com/nikbearbrown/the-reallocation-engine/blob/522711db1cd433461f40a360e6483bbb970ff612/DATA.md) | Company candidates from approved directory/board sources; roll up only verified same-identity links. Website and careers site anchoring before matching name/domain/registry. Separate organization type, industry, ownership, size and stage. Company → physical site → address observations; legal employer → operates site; mailing and registered address are address uses. Posting city/eligibility and filing worksites attach to their own records. | **Buildable:** reviewed company names, scoped industry/type where sourced, known careers links, cities with their evidence. **Review first:** legal-entity and multi-site address history, size/stage at wider scale. | Startup list membership, funding event and live vacancy answer different questions. No headquarters or posting office inferred from an issuer/mailing address. |
| Job requirements: checked official ad, approved description collection, capability vocabulary | Extract structured, sourced requirement groups offline after rights review. Key by posting revision → group → item. Store required/preferred/unknown, `all_of/any_of`, numbers with units and exclusions, and exact source locator or approved paraphrase. Keep posting clauses separate from role-level prevalence and company patterns. Review clauses on representative boards and source dates. | **Review first:** small manually adjudicated requirement subset. Return null/uninspected when only title metadata exists. | The current collector's description hash is not a requirement source. The old trial loaded **zero** posting requirement rows. Neither a title nor the occupation baseline can supply requirements for the exact ad. |
| Education: [Northeastern catalog](https://catalog.northeastern.edu/), [Human Share manifest](https://github.com/nikbearbrown/the-human-share/blob/8392fe117349c0d1a602275892879ac4122db174/data/manifest.yaml), [IPEDS](https://nces.ed.gov/ipeds/datacenter/DataFiles.aspx), [CIP–SOC](https://nces.ed.gov/ipeds/cipcode/post3.aspx?y=56), [course-track-jobs](https://github.com/nikbearbrown/course-track-jobs/tree/53a71b0d8d4a961cafc79296213fede5aec4bd43) | Build institution and college/program/concentration from a dated catalog, join IPEDS UNITID and CIP only where supported. Catalog course → section (institution, term, CRN) → syllabus revision. Link course/syllabus to Lexicon capability with a taught/assessed locator. Program's CIP ↔ SOC is a preparation edge, not a direct role mapping. Track-to-job data is title-matched and reviewer-unconfirmed. | **Review first:** one campus/program’s pathways and actual term offerings, reviewed skills from a small syllabus sample. **Buildable as separately labeled context:** course-track title analytics, not curriculum outcomes. | No complete degree or course coverage today. IPEDS completions ≠ current program availability, CRN ≠ permanent global ID, syllabus ≠ mastery, title match ≠ demonstrated career pathway. |
| Wage and labor-market context: [BLS OEWS](https://www.bls.gov/oes/tables.htm), [Employment Projections](https://www.bls.gov/emp/tables/occupational-projections-and-characteristics.htm), [OFLC wage files](https://flag.dol.gov/wage-data/wage-data-downloads) | Join wage/employment by SOC release + geography + data vintage + statistic, carrying PRSE/suppression and units. Reallocation compact government-backed extract has 1,016 rows including occupational context, not 1,016 confirmed unique usable wage observations. FY2026–27 OFLC compact provenance reports 684 MA/NH SOC 15/17 rows across 12 areas. Keep BLS typical-entry education and OFLC wage levels separate from employer-stated evidence. | **Review first:** contextual wages and typical education after vintage/coverage checks. | No salary prediction, wage compliance determination, immigration eligibility, or wage substitution for an exact ad. |

##### Reproduced checks and the gaps they exposed

- **Board footprint:** December 9 collector receipt reports **714 attempted boards, 710 read successfully, 84,375 records labeled open**. It does not prove all 84,375 were checked that day. Older November 22 SQLite trial: 85,463 labeled open, **84,660 on successfully observed boards** and **803 unverified**; 39 exact Data Engineer vs 484 in the data-engineering family; **60,308** open records without a family assigned. Use the current receipt and the old row-level trial for different claims. The December 9 course-track report covers 83,192 searched and 6,135 title matches for a specific course; it is not the collector's denominator.
- **Ambiguity is not rare:** O*NET 30.2 Alternate Titles has **57,543 rows**. With Unicode NFKC, case-folding and token normalization, **7,125 of 46,567 normalized title keys** map to more than one occupational code. The worst key maps to 43. Store and expose candidate ambiguity instead of forcing a title-only join.
- **Places and profiles:** The inspected seed lists have 2,574 companies and 718 board rows. The separate 158-company startup pilot records 156 with cities, **zero verified street locations**, 105 with reviewed hiring-route leads, and **zero verified current vacancies** in that directory receipt. That is evidence to complement with source-backed addresses and daily boards, not enough to populate either.
- **Education:** The local pinned syllabus TSV has 20 indexed corpus units across categories, not 20 verified live sections. The catalog and newer term manifest are separate. I inspected metadata only, not graded work or unpublished syllabus content. Use only approved public pointers and paraphrased, reviewed capability claims.
- **Correction:** The older trial's `role_exposure: 16398` was loaded from `activity-profiles.csv` keyed by O*NET-SOC, weighting model and phase. Those are **occupation profile rows**, not 16,398 roles or role exposure estimates.

#### Deriving filing history without fabricating sponsorship

| Source | Map and derive | Boundary |
| --- | --- | --- |
| [DOL OFLC LCA main and additional-worksites files](https://www.dol.gov/agencies/eta/foreign-labor/performance) | Pin quarter/release, store raw filing title/code/visa class/status alongside normalized fields, case key, dated employer observation and covered years. Load the first worksite from the main LCA row **and** additional worksites from the separate layout; reconcile case totals against `TOTAL_WORKSITE_LOCATIONS` before trusting completeness. Verify duplicate versus supplemental rows per release. Resolve legal employer with reviewed stable ID/current evidence, not name or postal code alone. | Existing extractor keeps selected fields and matches candidate names/DBAs. It does not establish legal identity, retain street history, or license redistribution. Do not collect/expose FEIN in the serving product. Public quarterly/yearly artifacts can overlap. Do not add their counts together. |
| [USCIS H-1B Employer Data Hub](https://www.uscis.gov/tools/reports-and-studies/h-1b-employer-data-hub/understanding-our-h-1b-employer-data-hub) | Import agency-reported counts per employer grouping, fiscal year, geography and other source keys. Join only reviewed employer IDs; show aggregate rows as a separate series. | Employer-year counts cannot be assigned to a role, posting, person, DOL case or worksite. A tax ID suffix does not identify a legal entity on its own. |
| SEC [Form D](https://www.sec.gov/data-research/sec-markets-data/form-d-data-sets), Form C, [EDGAR APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces), [IRS EO BMF](https://www.irs.gov/charities-non-profits/exempt-organizations-business-master-file-extract-eo-bmf) | Form D issuer keyed by accession plus issuer sequence, with reviewed CIK crosswalk; link issuer contact address only as observed. Keep offering filings separate from dated XBRL facts (period, unit, concept, filing/amendment, entity scope). For a small pilot, join official legal names, alternate names and registry identities; verify corporate status and site purpose independently. | Form D says a filing was made, not how many people a firm employs, current funding, profitability, or a verified site. A Form C offering and charitable registration are separate facts. SEC first financial build's reported 396,837 rows are not a cleaned company-level serving dataset. |

**Two distinct outputs:**
1. **Role ↔ occupation ambiguity.** Over a stated usable H-1B window, deduplicate cases by agency/program/case identity across cumulative files. Group by normalized filed title, role candidate, SOC vintage/code, fiscal year and status. Report distinct cases and resolved legal employers, unresolved counts and covered releases. For each normalized title, show the share by SOC among cases with a mappable SOC, and flag original-code conflicts and duplicate employer concentration. Do not call those shares probability of a role, hires, or a live sponsorship signal.
2. **Historical employer evidence.** For a specific posting, return separate `current_statement`, `occupational_history`, and `reviewed_role_history` buckets. Keep certified, certified-withdrawn, denied and withdrawn counts distinct. A denied or withdrawn case can document filing activity, but must not inflate a certified-history widget. No name-only joining, family-to-role promotion, parent-to-subsidiary inheritance or role matching from SOC alone. A local gap in collected periods is not proof the agency omitted them. The existing SQL has no geography or status filtering in this historic match view; fix before serving.

**Acceptance fixture:** Stripe's [posting 8118929](https://stripe.com/careers/listing/full-stack-engineer-enterprise-ecosystem/8118929), observed December 9, lists New York and separately US remote with its 35-mile policy. Two named legal entities share a [Wilmington registered address](https://stripe.com/legal/legal-process-guide); one has a [South San Francisco mailing address](https://stripe.com/legal/spc). Do not infer the employing entity, add another office option, or geocode remote eligibility. Pair with a synthetic confirmed subsidiary with two operating sites and a historical third worksite. Reproduce expected rows independently of extraction.

#### Deriving AI evidence bottom-up

| Source | Native meaning and route | Serving decision |
| --- | --- | --- |
| [Anthropic pinned task penetration](https://huggingface.co/datasets/Anthropic/EconomicIndex/resolve/4e5f69fab13a9c3f7d0dcc31a6f893a9818738f6/labor_market_impacts/task_penetration.csv) | Fields `task,penetration`. Literal task-text match first; reviewed cross-release identity only when needed. The research run reproduced **18,263 / 18,420** rated occupation-task pairs matched exactly, leaving **157** unresolved by that method. Of those exact matches, **16,585** have a numeric source value of zero, not a general claim that the work is immune to AI. Preserve source estimation/definition, values, denominators, and unknowns. | **Buildable:** task-level observations with source definitions after release-specific attribution/rights check. Do not average across release formats or impute zero. |
| **O*NET 31.0 task/activity/capability bridges** | `Tasks to DWAs` links `(O*NET-SOC Code,Task ID) → DWA Element ID`; `GWAs to IWAs to DWAs` resolves DWA→IWA→GWA; Abilities, Essential Skills, and Transferable Skills to Work Activities give official activity→capability links. This audit found **24,087 task-to-DWA rows**, **2,087 hierarchy rows**, and **603 capability-to-activity edges** (381+110+122). All 18,263 exact-scored pairs had at least one candidate path to the 82 distinct abilities/skills reached. The path is broad by construction and can fan out. **No equivalent knowledge-to-work-activity file in this inspected release.** | **Buildable as a candidate evidence graph:** surface links for review with path specificity and original task observation. **Not a measured KSA score.** Knowledge requires independently reviewed mapping or a valid direct measure. Lexicon 30.2 vs O*NET 31.0 requires an element crosswalk, not blind joins by names or IDs. |
| [Microsoft Working with AI v1.1](https://github.com/microsoft/working-with-ai/tree/550c00c9d1b054ac78b87da3a26165bace334779) | Occupation summary keyed by `SOC Code`; `iwa_metrics.csv` includes `IWA,share_user,share_ai,completion_user,completion_ai,impact_scope_user,impact_scope_ai` and related variants. Lookup separate user goals and AI actions, plus metric definitions and O*NET 29.0 links. CC BY 4.0 license checked. | **Review first:** independent context alongside Anthropic, not conversion to a shared score. IWA applicability is not capability competence, employer adoption, or displacement. |
| [GPTs are GPTs MIT release](https://github.com/openai/GPTs-are-GPTs/tree/0471612fef3cc22b74fb884d27bff9dbd3770582) | Task labels include source SOC/Task ID/Text, human and model labels, variants `alpha,beta,gamma`, and automation-related fields. Occupation summaries are distinct source measures. Map only across explicit versioned task code releases. | **Review first:** independent potential-exposure evidence, not actual activity or replacements. Preserve human/model rubric differences. |
| [Shape of Work](https://github.com/nikbearbrown/a-new-shape-for-work/tree/89e8228d89c0069a65c547fbb2e445482ab9264d/research-data), Seven Facets | Occupational build/deliberate/verify/sustain or facets context with named methods, phased denominators and unknowns. Historical posting emphasis is a different distribution than work ratings. If only unmatched counts are released, do not manufacture unmatched weight share. Machine-coded facet edges need human corroboration. | **Review first:** occupation context as a separate section, not a role score, normative grading metric, or precise time estimate. |
| AIOE/Felten, Yale, Webb, DAIOE, Eisfeldt firm files; alternate AEI releases and robot exposure | Use catalogued/vended files only per their scope: ability-weighted occupation measures, patent exposure, task/work-activity samples, or firm GVKEY estimates. Form a matched comparison only when concept, time, universe and rights permit; keep firm identifiers out of direct role joins. | **Research only until cleared:** AIOE/Yale/DAIOE/Eisfeldt redistribution is unverified or limited by catalogued decisions. Missing/partial releases stay out. Isolate company described adoption, AI-related hiring terms, modeled workforce mix, and research firm exposure as distinct measures. |

**Proposed computation.** Build a versioned sparse mapping path from source measurement → original task/activity → candidate KSA → reviewed, context-specific capability observation. Retain the path, basis and review status. Deduplicate repeated task/capability edges and prevent list inflation from high-degree GWAs; do not treat a provider's aggregate and its component tasks as independent evidence. Then join to reviewed role capability requirements by role revision and capability ID. Show its capability rows first. If role weights are reviewed and observations are comparable, compute `sum(w × value) / sum(w for known values)` and report `sum(w for known values) / sum(all known role weights)`, plus which capabilities lack evidence, the number missing weights and the weighting method. No headline if the weight universe is undefined or exceeds a pre-agreed missingness threshold. Keep unknown, measured zero, incompatible and under-review distinct. A date-tagged occupation benchmark stays beside the role, never inside its derived profile.

#### Research sources to keep outside the server

- **Historical and scraped postings**: January 2024 LinkedIn snapshot, separate Google-search analyst corpus, wider Kaggle archive, Web Data Commons and Lectern samples. Use permitted reviewed aggregates for title normalization and drift, not a current job inventory. Audit each specific archive version, rights, geography, dates, duplicate rates and descriptions. USAJOBS or verified institutional/nonprofit boards could fill a coverage gap; access/terms must be checked. Commercial Lightcast/Revelio stay out.
- **Macro and securities**: FRED, factor returns, macro shocks and event calendars may explain a research figure, not select a person's jobs. Do not copy CRSP, Compustat, linked securities, Revelio or derived rows that expose licensed observations into the MCP. Secured access is not authorization to process new WRDS extractions or redistribute licensed data; this audit used no WRDS rows.
- **Layoffs**: AI Layoffs Index, Layoffs.fyi, SEC Item 2.05 and WARN notices may support dated event context after provenance and reuse checks. Don't use employer/press attribution as causal truth, an employee outcome, or current hiring willingness.
- **Research protocols, other lexica and publications**: First Rung, Junior's Curve, Creative Engineer, Human Share, Who Gets an Interview? and facet research inform validation. Consent-based traces, survey or applicant records are not MCP inputs. Several cataloged studies are plans rather than datasets. Other clinical, imaging, educational-audit and model-data projects are out of scope; see the register for explicit dispositions.

#### Proposed serving projection and build order

| Release product and key | Derived fields for tools | Acceptance gate |
| --- | --- | --- |
| `occupation_search(snapshot_id, taxonomy, taxonomy_version, code)` and `role_alias_lookup(snapshot_id, normalized_alias, role_id)` | Official level/parent, definitions, taxonomy and data release, related roles, match basis/review tiers, common capabilities and distinct source IDs. | Check 30.2⇄31.0 version joins, 15-1250 → 15-1252 SOC hierarchy, ambiguous title retrieval and 30 hand-reviewed role pathways. |
| `board_snapshot(snapshot_id, board_id)` and `posting_search(snapshot_id, posting_id, revision)` | Latest checked/last seen, status and coverage, allowed public ad facts, title-match class, company ID, locations and arrangements, canonical URL. | Stage one comparable snapshot, reconcile 100% of board-check receipts and source counts, test observed/absent/failed/redirect separately. Inspect a stratified sample per provider; report divisions with little coverage. |
| `company_search(snapshot_id, company_id)` and `company_location_edges(snapshot_id, company_id, location_id)` | Sourced company descriptors plus distinct legal employers, operating sites, address uses and hiring route. | Pass two-site/subsidiary + Stripe negative-control cases; do not require board owner equal advertiser for verified shared boards, agencies or franchises; require a reviewed relationship. |
| `filing_role_summary(snapshot_id, employer_id, role_or_occ_key, window_id, status)` | Distinct case and employer counts, period/coverage, scope and returnable evidence pointers. | Compare main + additional worksites per case, verify legal employer links, deduplicate repeat releases/status changes, keep USCIS aggregate and current statement separate. |
| `posting_requirements(snapshot_id, posting_id, revision, group_no, item_no)` | Stable group and item IDs, nested logic if source requires it, priority including unknown, normalized capability/tools/credentials, scoped durations/exclusions, evidence locator and reviewed data rights. | New shared public→local v2 contract. Test alternatives at group level, required-first display, explicit years-of-skill predicates, and coursework-only claim handling. Only a reviewed matching artifact supports a demonstrated capability. |
| `course_paths(snapshot_id, course_id, section_id, capability_id)` and `role_capability_context(snapshot_id, role_id, revision, capability_id, metric_id)` | Separate sourced course path and capability evidence, reviewer status, comparable observations, coverage and null reasons. | One permission-cleared institution/program pilot and one reviewed role family. No generic GWA, null or occupation benchmark masquerading as measured skill exposure. |

Publish one immutable snapshot with source release checksums, allowed columns, coverage, schema/model versions, and checks. Atomically select it for reads while retaining the last good version. Use indexed and bounded lookup paths, with query/result limits and pagination pinned to the snapshot. Hold a failing or partial update rather than changing denominators silently. Return evidence references, as-of dates, native units, and a coverage record on every result. A query for zero matches and a missing dataset must not return the same status. D1 sizing, latency, CPU and rows-read still need measurement.

Keep personal data and personalized inference local. Public lookup parameters are visible transiently to the service and can be revealing in aggregate; do not retain their raw values with a durable client identity. Closed request schemas, allowlisted projections, safe logging, short retention and log/export tests are part of the serving contract, not inferred from the v1 local CLI. For users who need to conceal saved targets, resolve them against an approved snapshot locally.

##### The largest missing inputs

1. **Reviewed organization ↔ legal entity ↔ site ↔ address links** across a diverse sample, and first/additional LCA worksite reconciliation.
2. **A reconciled role vocabulary and role-specific capabilities**, with adjudicated ambiguous titles and posting→role matches. Official occupational ratings do not substitute.
3. **Current catalog/degree/section inventory and approved course→capability labels**, not a pile of syllabi or course-track title statistics.
4. **A rights-reviewed, representative capture of exact ad requirements and sponsorship wording** across platforms. Need a common requirement-group contract with local comparison.
5. **Direct or reviewed indirect capability evidence and role weights**, especially knowledge and ambiguous generic activities. Pilot candidate paths before publishing role aggregates.
6. **Visibility and holdout checks:** exact IDs/addresses, dataset release rights, honest coverage for sectors/geographies not on the boards, human adjudication samples, provider failures, privacy boundary, and measured serving cost. Existing tests do not prove any deployed endpoint.

**First useful pilot:** one robotics/engineering topic and one different topic, with companies, labs and nonprofits, dated evidence of what they do, identity/affiliation checks, and verified careers/board leads or explicit uncertainty. Add occupation and role explanations, then course discovery. Keep gap analysis and collection of fresh postings local. No role-level exposure scores or live posting feed in the first release.


#### Reproduce the count audit

[The standard-library checker](data-analysis/check_source_counts.py) consumes local files only, prints aggregate counts only, and writes no input files. It does not download data or run an ingest. Use the O*NET 31.0 text archive and the pinned Anthropic CSV identified by the SHA-256 values in [the receipt](data-analysis/audit-results.json). For the other inputs use:

- `--alternate-titles`: the O*NET 30.2 Alternate Titles TSV from the [official archived release](https://www.onetcenter.org/db_releases.html).
- `--syllabus-index`: the [Human Share index](https://github.com/nikbearbrown/the-human-share/blob/80b86a5ad71cd82adb500001c3e7ad2402260f86/data/course-corpus.tsv), pinned separately from the later manifest.
- `--ai-jobs-root`: [AI Jobs snapshot checkout](https://github.com/nikbearbrown/ai-jobs/tree/584f2c8640d2e5b603b4ca9db2947c759d6826be) for the board and company inventory and the December 1–8 receipts; `--latest-board-summary` points to the separately pinned [December 9 receipt](https://github.com/nikbearbrown/ai-jobs/blob/329fbcf73cb7b07fd64f7b9f6d90a981454aac0f/data/jobs/2026-12-09/summary.json).
- `--startup-coverage`: [the startup pilot receipt](https://github.com/nikbearbrown/startup-jobs/blob/10277b848a951c7cf48cac1508a5b7435bfffdab/data/coverage.json).

```sh
python3 docs/data-analysis/check_source_counts.py \
  --onet31 onet31.zip --task-penetration anthropic-task-penetration.csv \
  --alternate-titles onet-alternate-titles-30.2.tsv \
  --syllabus-index course-corpus.tsv --ai-jobs-root ./ai-jobs \
  --startup-coverage coverage.json --latest-board-summary summary-dec09.json
```

Implementation note: the O*NET denominator is distinct occupation/Task ID pairs with an importance rating, not all task statements. Exact text joins require a unique source score value for the literal task string. The DWA/GWA links establish graph connectivity only. The board and directory counts above are receipt and support-set counts, not an independent repeat collection. No fresh cluster/WRDS reads, full quarterly LCA join, individual course content processing, or production serving test was performed.

---

<!-- source: docs/data-analysis/source-register.md -->
### Source register

**52 top-level catalog rows + 67 entries in the expanded Human Share manifest.** These are entries, not unique datasets: the portfolios repeat sources and the expanded manifest includes umbrella entries.

Pinned sources: [HAI Research dataset catalog](https://github.com/nikbearbrown/hai-research/blob/99ac3ccab18e1db1df458e5a525a015189330ece/datasets/README.md) and [Human Share manifest](https://github.com/nikbearbrown/the-human-share/blob/8392fe117349c0d1a602275892879ac4122db174/data/manifest.yaml). Catalog status is not independently verified access. See the [analysis](data-analysis/README.md) and [field crosswalk](../prototype/jobs-schema/data-dictionary/source-crosswalk.md) for inspected fields, counts and serving gates.

#### AI exposure, jobs, skills, and curricula

| Catalog entry | Disposition for this MCP |
| --- | --- |
| O*NET occupation tasks, ratings, titles and work descriptors | Buildable official occupation/task/capability context. Archive headers and path counts checked. |
| Anthropic Economic Index task penetration | Buildable pinned task evidence after terms and definition check; matched counts reproduced. |
| Microsoft Working with AI work-activity scores | Independent IWA/occupation context; pinned headers and license checked. |
| LinkedIn job-ad snapshot, January 2024 | Historical title research only; no raw ads or current vacancy claims. |
| Humanitarians AI employer-board snapshots | Buildable public posting facts and dated board receipts; pinned Dec 9 receipt read. |
| Employer filings and organization evidence | Registry/company enrichment and scoped historical filing evidence after identity and coverage checks. |
| Seven-facet mapping and fixed study snapshots | Research-grade derived labels; hold pending adjudication. |
| Northeastern SEIS/MGEN syllabus corpus ([Newton term indexes](data-analysis/source-register.md#northeastern-seismgen-syllabus-portal)) | Only approved catalog/section links and reviewed capability claims; no PDF, private path or student work. |
| Irreducibly Human Work Lexicon and Skills Lexicon | Vocabulary concept IDs and versioned edges; independently review labels and reuse. |

#### AI-Attributed Layoffs

| Catalog entry | Disposition for this MCP |
| --- | --- |
| AI Layoffs register (AI Layoffs Index) | Research-only event context; licensed or unverified inputs excluded. |
| Layoffs.fyi AI tracker | Research-only event context; licensed or unverified inputs excluded. |
| Revelio Labs on WRDS: Individual, WARN Layoffs, Workforce Dynamics, Job Postings | Research-only event context; licensed or unverified inputs excluded. |
| Layoff disclosures: SEC 8-K Item 2.05, 10-K text, state WARN notices, earnings calls | Research-only event context; licensed or unverified inputs excluded. |

#### The Creative Engineer

| Catalog entry | Disposition for this MCP |
| --- | --- |
| Revelio Labs on WRDS: Job Postings (with text), Individual, Workforce Dynamics | Research only or unavailable; do not serve. |
| Lightcast (formerly Burning Glass) historical job postings | Research only or unavailable; do not serve. |
| O*NET release from before November 2022 | Separate earlier release for research comparison; not live enrichment. |
| Eloundou et al. task-level exposure labels ("GPTs are GPTs") | Pinned independent task-label dataset; stage separate rubric after mapping checks. |
| Occupational slack: CPS monthly microdata | Research only or unavailable; do not serve. |
| SEC Form D filings | Issuer and offering evidence candidate, not employer/site identity without review. |
| Effort survey of co-op supervisors or alumni | Research only or unavailable; do not serve. |

#### Treating AI as a Macro Shock

| Catalog entry | Disposition for this MCP |
| --- | --- |
| SEC Financial Statement Data Sets and EDGAR bulk | Reviewed public issuer identity and dated financial facts candidate; do not ship the research panel. |
| FRED, published macro shocks and French factor returns | Research-only context; no listing, skills or company serving projection. |
| CRSP daily stock file, CIZ | Restricted research only; no reads or exports in this audit. |
| Compustat North America quarterly fundamentals | Restricted research only; no reads or exports in this audit. |
| CRSP–Compustat Merged historical links | Restricted research only; no reads or exports in this audit. |
| Pre-2020 exposure and later comparison measures | Research-only context; no listing, skills or company serving projection. |
| Dated AI events, prices, and capability measures | Research-only context; no listing, skills or company serving projection. |

#### Paper-by-paper crosswalk

| Catalog entry | Disposition for this MCP |
| --- | --- |
| A New Shape for Work | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| The Human Share | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| The Shape of the First Rung | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| The Junior's Curve: Employer Demand | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| The Junior's Curve: Coding Agents | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| AI Jobs Map / Shape of Company | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| Reading Work Through Seven Facets | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| Treating AI as a Macro Shock | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| AI-Attributed Layoffs | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| The Creative Engineer | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| Who Gets an Interview? | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| Irreducibly Human Work Lexicon | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| NanoLex | Out of scope for this MCP; no derivation. |
| Clinical Treatments and Procedures Lexicon | Out of scope for this MCP; no derivation. |
| Disease, Syndromes and Symptoms Lexicon | Out of scope for this MCP; no derivation. |
| Drugs and Recreational Drug Use Lexicon | Out of scope for this MCP; no derivation. |
| Computational Skepticism for AI Pilot Assurance | Out of scope for this MCP; no derivation. |
| AI+1 | Out of scope for this MCP; no derivation. |
| Frictional: Measuring the Struggle | Out of scope for this MCP; no derivation. |
| Auditing the Making | Out of scope for this MCP; no derivation. |
| Process Evidence in Practice | Out of scope for this MCP; no derivation. |
| Medhavy oncology glossary ensemble | Out of scope for this MCP; no derivation. |
| Residual connections in Raman spectroscopy | Out of scope for this MCP; no derivation. |
| SERS machine-learning review | Out of scope for this MCP; no derivation. |
| MoE Causal Atlas; Teaching a CNN to Know When It Is Wrong; HEP streaming fraud series | Out of scope for this MCP; no derivation. |

#### Human Share source manifest (expanded)

Status is the manifest's own label (`have`, `partial`, `missing`, `needs_human`), not a fresh verification of the copy or rights. The audit supplement identifies what was inspected in this pass.

| Dataset ID | Manifest status | Serving disposition |
| --- | --- | --- |
| `onet_31_0_full_text` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_abilities` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_essential_skills` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_transferable_skills` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_knowledge` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_work_activities` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_iwas` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_dwas` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_task_statements` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_tasks_to_dwas` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_work_context` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_work_styles` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_occupation_data` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_job_zones` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_content_model_reference` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_30_2_full_text` | have | Catalogued only; do not assume live access or serving readiness. |
| `explorer_neon_onet_bls` | missing | Catalogued only; do not assume live access or serving readiness. |
| `bls_oews_national_may2024` | partial | Context for wages, occupation or education only; no current ad claims. |
| `bls_oews_may2025` | needs_human | Context for wages, occupation or education only; no current ad claims. |
| `bls_employment_projections` | needs_human | Context for wages, occupation or education only; no current ad claims. |
| `bls_ai_exposure_categories` | have | Context for wages, occupation or education only; no current ad claims. |
| `yale_budget_lab_exposure` | have | Research only or missing. No serving rights assumed. |
| `felten_aioe` | have | Research only or missing. No serving rights assumed. |
| `eloundou_gpts_are_gpts` | have | Official header/license verified here; separate research measure pending crosswalk. |
| `eisfeldt_genai_exposure` | partial | Research only or missing. No serving rights assumed. |
| `webb_patents` | missing | Research only or missing. No serving rights assumed. |
| `microsoft_ai_applicability` | have | Official header/license verified here; separate research measure pending crosswalk. |
| `daioe_dynamic_aioe` | missing | Research only or missing. No serving rights assumed. |
| `aei_labor_market_impacts_task_penetration` | partial | Keep native scope and release; only the pinned penetration file was measured here. Missing releases are not ready. |
| `aei_release_2025_02_10` | missing | Keep native scope and release; only the pinned penetration file was measured here. Missing releases are not ready. |
| `aei_release_2025_03_27` | have | Keep native scope and release; only the pinned penetration file was measured here. Missing releases are not ready. |
| `aei_release_2025_09_15` | missing | Keep native scope and release; only the pinned penetration file was measured here. Missing releases are not ready. |
| `aei_release_2026_01_15` | missing | Keep native scope and release; only the pinned penetration file was measured here. Missing releases are not ready. |
| `aei_release_2026_03_24` | missing | Keep native scope and release; only the pinned penetration file was measured here. Missing releases are not ready. |
| `aei_release_2026_06_26` | have | Keep native scope and release; only the pinned penetration file was measured here. Missing releases are not ready. |
| `aei_robot_exposure` | missing | Keep native scope and release; only the pinned penetration file was measured here. Missing releases are not ready. |
| `ai_jobs_open_postings_daily` | have | Pilot input; inspected dated receipts. Approved fields only. |
| `ats_descriptions_2026_11_11` | have | Historical or candidate coverage only; provenance and rights gate. No bulk ad text. |
| `lectern_runs` | partial | Historical or candidate coverage only; provenance and rights gate. No bulk ad text. |
| `reallocation_engine_listings` | missing | Historical or candidate coverage only; provenance and rights gate. No bulk ad text. |
| `kaggle_linkedin_2024_asaniczka` | have | Historical or candidate coverage only; provenance and rights gate. No bulk ad text. |
| `kaggle_jobs_archive` | partial | Historical or candidate coverage only; provenance and rights gate. No bulk ad text. |
| `web_data_commons_jobposting` | partial | Historical or candidate coverage only; provenance and rights gate. No bulk ad text. |
| `usajobs_api` | needs_human | Historical or candidate coverage only; provenance and rights gate. No bulk ad text. |
| `lightcast_postings` | needs_human | Historical or candidate coverage only; provenance and rights gate. No bulk ad text. |
| `seis_fall_2026_syllabi` | partial | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `seis_newton_syllabus_snapshots` | partial | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `course_info7375_prompt_engineering` | have | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `course_info7375_computational_skepticism` | have | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `course_info7375_branding_and_ai` | have | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `course_info7375_conducting_ai` | have | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `course_info7375_irreducibly_human` | have | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `course_csye7270` | have | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `course_info6205_algorithms` | have | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `course_design_engineering` | partial | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `neu_course_catalog` | missing | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `mit_ocw_problem_sets` | missing | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `irreducibly_human_work_lexicon` | partial | Concept vocabulary and reviewed mapping input, not independent proficiency evidence. |
| `onet_abilities_facet_crosswalk` | partial | Versioned candidate mapping. Check scope, ambiguity and usage rights before promoting. |
| `onet_soc_2010_to_2019` | have | Versioned candidate mapping. Check scope, ambiguity and usage rights before promoting. |
| `onet_soc_2019_to_soc_2018` | have | Versioned candidate mapping. Check scope, ambiguity and usage rights before promoting. |
| `bls_soc_2010_to_2018` | needs_human | Versioned candidate mapping. Check scope, ambiguity and usage rights before promoting. |
| `bls_nem_onet_to_soc` | partial | Context for wages, occupation or education only; no current ad claims. |
| `bls_soc_2018_structure_and_titles` | have | Versioned candidate mapping. Check scope, ambiguity and usage rights before promoting. |
| `title_to_occupation_maps` | partial | Versioned candidate mapping. Check scope, ambiguity and usage rights before promoting. |
| `isco08_onet_crosswalk_kaggle` | partial | Versioned candidate mapping. Check scope, ambiguity and usage rights before promoting. |
| `yale_documented_crosswalks` | missing | Versioned candidate mapping. Check scope, ambiguity and usage rights before promoting. |

#### Northeastern SEIS/MGEN syllabus portal

Use Newton as a term-specific syllabus source. The reported URL pattern is `http://newton.neu.edu/<term><year>/`, with a lowercase term and four-digit year (for example, `fall2026`).

| Term | Source URL | Coverage note |
| --- | --- | --- |
| Fall 2026 | [Fall 2026 syllabus index](http://newton.neu.edu/fall2026/) | Recorded source pointer; current contents not independently verified. |
| Spring 2027 | [Spring 2027 syllabus index](http://newton.neu.edu/spring2027/) | Reported unpopulated on November 21, 2026. Current population is unverified. |
| Spring 2024 | [Spring 2024 syllabus index](http://newton.neu.edu/spring2024) | Historical reference; current accessibility unverified. |

A term URL is a lead, not proof that the index is populated or that a course is offered. Before using a syllabus as evidence, record the access date and verify the term, course, section, and syllabus version. Serve only approved links and reviewed capability claims; do not redistribute syllabus files.

---

<!-- source: docs/data-analysis/audit-results.json -->
### audit-results.json

```json
{
  "board_receipts": {
    "2026-12-01": {
      "boards_read_ok": 718,
      "boards_requested": 720,
      "gone_this_run": 2537,
      "new_this_run": 2413,
      "postings_open": 85325
    },
    "2026-12-02": {
      "boards_read_ok": 714,
      "boards_requested": 714,
      "gone_this_run": 3073,
      "new_this_run": 2925,
      "postings_open": 85330
    },
    "2026-12-03": {
      "boards_read_ok": 714,
      "boards_requested": 714,
      "gone_this_run": 2182,
      "new_this_run": 2075,
      "postings_open": 85373
    },
    "2026-12-04": {
      "boards_read_ok": 713,
      "boards_requested": 714,
      "gone_this_run": 2756,
      "new_this_run": 1758,
      "postings_open": 84526
    },
    "2026-12-05": {
      "boards_read_ok": 712,
      "boards_requested": 714,
      "gone_this_run": 2123,
      "new_this_run": 2016,
      "postings_open": 84553
    },
    "2026-12-06": {
      "boards_read_ok": 712,
      "boards_requested": 714,
      "gone_this_run": 4151,
      "new_this_run": 4067,
      "postings_open": 84477
    },
    "2026-12-07": {
      "boards_read_ok": 712,
      "boards_requested": 714,
      "gone_this_run": 4412,
      "new_this_run": 4420,
      "postings_open": 84507
    },
    "2026-12-08": {
      "boards_read_ok": 710,
      "boards_requested": 714,
      "gone_this_run": 2773,
      "new_this_run": 2567,
      "postings_open": 84445
    },
    "2026-12-09": {
      "boards_read_ok": 710,
      "boards_requested": 714,
      "gone_this_run": 2554,
      "new_this_run": 2338,
      "postings_open": 84375
    }
  },
  "company_board": {
    "board_rows": 718,
    "companies": 2574
  },
  "company_startup_pilot": {
    "estimated_size_observations": 2,
    "live_vacancies_verified": 0,
    "needs_review": 1,
    "reviewed": 157,
    "street_verified": 0,
    "total": 158,
    "with_city": 156,
    "with_reviewed_hiring_route": 105,
    "with_scoped_size_observation": 5
  },
  "education_metadata": [
    {
      "evidence": "graded work and syllabus",
      "has_source_url": true,
      "kind": "bear_course",
      "rows": 8
    },
    {
      "evidence": "syllabus only",
      "has_source_url": true,
      "kind": "seis_section_syllabus",
      "rows": 11
    },
    {
      "evidence": "syllabus; separately indexed assessment material",
      "has_source_url": true,
      "kind": "seis_section_syllabus",
      "rows": 1
    }
  ],
  "onet": {
    "ability_activity_edges": 381,
    "candidate_concepts": {
      "ability": 50,
      "essential_skill": 9,
      "transferable_skill": 23
    },
    "essential_skill_activity_edges": 110,
    "exact_numeric_zero": 16585,
    "hierarchy_rows": 2087,
    "known_exact": 18263,
    "occupation_rows": 1016,
    "rated_occupations": 911,
    "rated_pairs": 18420,
    "score_rows": 17998,
    "task_dwa_rows": 24087,
    "task_rows": 18838,
    "transferable_skill_activity_edges": 122,
    "with_candidate_capability_path": 18263
  },
  "source_sha256": {
    "onet31": "6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9",
    "task_penetration": "85bee872db1d55d3e9a7f4e89da5ae4a5d59aa8ec875d728fbf4b7d820984616"
  },
  "titles": {
    "ambiguous_keys": 7125,
    "maximum_codes_per_key": 43,
    "normalized_keys": 46567,
    "rows": 57543
  }
}
```

---

## Architecture and tool contracts

<!-- source: docs/architecture.md -->
### Architecture: free-tier pilot

#### The boundary

[Organization discovery](product-priorities.md#1-organization-discovery) is the first pilot. Serve verified work and careers-board context, not a daily posting feed. Occupation/role context and course discovery come later; the companion performs gap analysis and live listing collection using the user's own tools and compute.

```
Existing collectors and Jobs Map
   -> release approval + versioned, allowlisted public snapshot
   -> indexed Cloudflare D1 projection
   -> stateless Worker /mcp
   -> user's MCP client

jobs.humanitarians.ai -> connector instructions + interactive maps
                     -> optional browser demo backed by the same query layer
```

Use a new Cloudflare Worker with the documented stateless MCP handler and Streamable HTTP at `/mcp`. Start at a preview `workers.dev` URL; don't move DNS or replace the current Jobs site. Add `GET /health` for a cheap process/version check and a deployment smoke test that actually queries D1. No LLM calls, user accounts, cookies, OAuth, Redis, Durable Objects, applicant profiles, employer-site fetches on demand, or write tools. Only build a browser demo once the real MCP query works.

#### Data and provenance

Inspect [AI Jobs](https://github.com/nikbearbrown/ai-jobs) and the [Jobs Map pipeline](https://github.com/nikbearbrown/ai-jobs-map) for candidate inputs; neither is blanket permission to redistribute everything upstream. Use synthetic records for development and start the live pilot with a small, separately approved tech/STEM slice. Review release rights by source and field; exclude scraped descriptions, personal contact information, restricted inputs, and unapproved snapshots by default. Do not write applicant data to the service. Nothing in this repo copies private correspondence or raw job data.

A release manifest should record snapshot ID, generation timestamp, checksum, public source/field approvals, coverage and row counts. The release is the reproducible source of truth; D1 is a replaceable serving index. Load and validate the new snapshot out of band; only switch the active snapshot after verification and retain enough state for rollback. Cap batches within measured free quotas, including index writes. Dedupe using stable source/external IDs and explicit canonical mappings. Keep recruiting route verification and evidence dates distinct from any local posting observation. Historical employer filings are neither current posting evidence nor proof of sponsorship for a target role. No sponsorship eligibility filter in the pilot.

#### Budget and safeguards

- Workers Free: 100,000 requests/day, 10 ms CPU/request. D1 Free: 5 million rows read/day, 100,000 written/day, 500 MB per database and 5 GB per account. These are account constraints, not the pilot's target; measure available headroom. Count initialization and tool discovery, not just searches.
- Use exact filters and indexes, snapshot-bound keyset cursors, precomputed facets, and a maximum 25 rows/page. No arbitrary SQL, broad text scans, or unbounded exports. Measure D1 rows scanned as well as rows returned. At 1,000 rows read per search, about 5,000 such queries alone would exhaust 5 million daily reads.
- Public-only endpoints may omit auth, not input validation. Limit payload size, rate-limit the public route with a mechanism actually supported by the pilot account, and follow MCP Origin validation guidance. Treat listing text as data rather than instructions. Use vetted HTTPS source links and omit raw posting bodies.
- Log tool name, counts, duration, snapshot ID, errors and quota signals, not raw prompts, identity, tokens, or request bodies. Distinguish unavailable/quota errors from a successful zero-match search. Stay on Free; don't activate R2 or paid services for the pilot.
- For now callers can save compact structured results locally. Consider static releases of approved datasets later; postpone on-demand R2 exports, market stats and authenticated features. R2 is metered beyond included usage even though it has free egress.

#### What to borrow from Splitwise

At [Chethan Gowda's Splitwise reference revision](https://github.com/chethangowda-git/splitwise-mcp-server/tree/4b5e97ff6ebf340b2bdb57e40b909635a6b502bd), the [server](https://github.com/chethangowda-git/splitwise-mcp-server/blob/4b5e97ff6ebf340b2bdb57e40b909635a6b502bd/src/splitwise_mcp_server/server.py) separates model conversation from deterministic work, declares typed tools and read-only hints, supports stateless Streamable HTTP, and logs the tool rather than its arguments. The [tool tests](https://github.com/chethangowda-git/splitwise-mcp-server/blob/4b5e97ff6ebf340b2bdb57e40b909635a6b502bd/tests/test_server.py) check discovery, a failure case, and valid results. Borrow those patterns and the client demo format, not the Python/Lambda deployment, OAuth, Redis, or previews and confirmation codes designed for private records and writes. No source code copied.

#### First implementation milestone

1. Implement the three contracts over a synthetic D1 fixture: a company, an independently discoverable research lab, a nonprofit, a sourced supported board, a careers-only lead, and an ambiguous or unknown board match. Verify pagination, stale/unknown evidence, zero vs unavailable, the same URL on distinct organizations, and redaction. No fresh postings or capability scores in this pilot.
2. Test local initialize, tools/list and tools/call with MCP Inspector; test the preview deployment through one client that actually supports custom connectors. Record actual client/version and don't claim institutional Claude support without a working test.
3. Measure preview CPU and D1 reads/writes on a representative, permission-cleared slice before launch. Proposed targets: p95 CPU under 8 ms and indexed common searches under 100 rows scanned. Confirm search results and the health/error paths. Persist versioned benchmark output, including misses.
4. After the connector works and the release is approved, update the Jobs site as the MCP product page: connect URL, copyable prompts, tested client paths, dataset freshness/coverage and interactive maps. Keep maps working independently. A small connection-free demo is useful to reviewers but cannot substitute for a working MCP test. Don't represent grants as approved or the server as live before it is verified.

References: [Cloudflare remote MCP](https://developers.cloudflare.com/agents/model-context-protocol/guides/remote-mcp-server/), [Worker limits](https://developers.cloudflare.com/workers/platform/limits/), [D1 pricing](https://developers.cloudflare.com/d1/platform/pricing/), [D1 limits](https://developers.cloudflare.com/d1/platform/limits/), [R2 pricing](https://developers.cloudflare.com/r2/pricing/).

---

<!-- source: docs/tool-contracts.md -->
### Organization discovery pilot: proposed tool contracts

The pilot answers **“Who might do the work I care about, and where can I find their careers or job board?”** It does not publish a live inventory of postings. See the [four product features](product-priorities.md) and the [historical posting-search draft](historical/posting-search-pilot.md) for the earlier, superseded scope.

| Proposed read-only tool | Input | Output |
| --- | --- | --- |
| `list_organization_facets` | No personal inputs | Snapshot ID and bounded topics, organization types and geographies present in the approved snapshot, with coverage. |
| `discover_organizations` | Optional public organization name, topic, organization type and location; page size 1–25 and snapshot-bound cursor | Compact organization IDs and names, type, matched topic and **why** it matched, evidence references and next cursor. Separate no matches from incomplete or missing coverage. |
| `get_organization` | Stable `organization_id`; optional snapshot ID from discovery | Dated activities, affiliations and sites where verified, kinds of work or roles supported by evidence, historical H‑1B summary only where verified, and supported careers/board routes or manual leads. No posting feed. |

Use allowlisted fields, exact normalized filters and a deterministic tie-breaker. Bounded result counts apply to the detail sections as well as search pages. Keep an old snapshot readable during rollback and reject mismatched or expired cursors explicitly. Closed tool inputs, no raw arguments in logs, and no caller URL fetches. This is a proposed contract, not a deployed endpoint.

**Illustrative result (synthetic):**
```json
{
  "snapshot_id": "synthetic-demo",
  "organization_id": "demo-robotics-lab",
  "name": "Harbor Robotics Lab",
  "organization_type": "research_lab",
  "match": {
    "topic": "robotics perception",
    "reason": "The lab publishes work on sensor fusion for mobile navigation.",
    "evidence_url": "https://example.org/lab/navigation"
  },
  "hiring_route": {
    "status": "official_careers_page",
    "careers_url": "https://example.org/university/careers",
    "board_status": "unverified"
  },
  "h1b_history": {
    "status": "legal_employer_not_verified_for_lab"
  }
}
```

Occupation/role and course tools are later layers. The gap analysis is a **local workflow**, not a server tool. The local AI Jobs skill follows an approved recruiting route to verify present-day openings.

---

<!-- source: docs/cloudflare-funding.md -->
### Cloudflare support for the Jobs MCP

The pilot runs on Cloudflare: a stateless Worker at `/mcp` reading a D1 index (see [architecture](architecture.md)). It is designed to stay on the free plan. This page records Cloudflare programs that could cover hosting **after the MVP works**, so we know where to go when free quotas get tight. Checked December 8, 2026 on Cloudflare's own pages. Nothing has been applied for.

**When to use this:** only after the first implementation milestone is met. That means the three tools work over D1, the preview deployment has passed a real client test, and CPU and D1 reads have been measured on an approved data slice. Every program below asks for a live site, and the measurements tell us what we actually need.

#### Programs

| Program | Fit for Humanitarians AI | What it would cover for the Jobs MCP |
| --- | --- | --- |
| [Project Galileo](https://www.cloudflare.com/galileo/) | **Possible.** For public-interest organizations working in the arts, human rights, civil society, journalism or democracy. It is unclear whether a nonprofit building public jobs data counts as civil society. | Free Business-plan features: DDoS protection, web application firewall, CDN, SSL, Workers, Zero Trust Access. Protects the public `/mcp` route and jobs.humanitarians.ai. It is not usage credits, so it may not lift Workers or D1 quotas. Confirm what "Workers" includes before relying on it. |
| [Cloudflare for Startups: nonprofit track](https://blog.cloudflare.com/expanding-startups-for-nonprofits/) | **Closed.** Offered registered 501(c)(3)s up to $250,000 in credits for usage-based services. The window closed December 1, 2025, and the current startups page does not mention it. | Would cover Workers, D1, R2 and similar usage. Ask startups@cloudflare.com whether it will reopen. |
| [Cloudflare for Startups](https://www.cloudflare.com/startups/) | **Not eligible.** For-profit companies only, funded within the last 12 months. Do not apply as Humanitarians AI. | Credits for Workers, D1, KV, Queues, Vectorize, Pages and capped R2: $10,000 if bootstrapped; $100,000 or $350,000 only with funding from a Cloudflare partner investor. Credits last one year, then Cloudflare bills the card on file. Workers AI and AI Gateway are not covered. |

#### What to have ready

- The live preview URL and a working connector test, with the client and version recorded.
- Measured Worker requests, CPU per request, and D1 rows read and written per day, against the free limits in the [architecture](architecture.md#budget-and-safeguards).
- A plain description of who uses the service and why it serves the public: free, read-only, source-linked tech and STEM job data that people query through their own AI assistant.
- For Galileo: the live domain, mission, nonprofit status, and why the site could be a target.

The [Humanitarians AI grants list](https://github.com/nikbearbrown/hai-grants/blob/main/watchlist/rolling-funders.md) tracks the same programs.

---

<!-- source: docs/career-exploration.md -->
### Career exploration: from occupations to roles to openings

This is the second product feature, followed by course discovery. See the [organization-first product order](product-priorities.md). The MCP supplies context; live fetching and personal comparison stay in the AI Jobs companion.

The Jobs MCP serves data to the caller's AI assistant. The user should be able to start with a career direction such as “I want to be a software developer” without knowing what to search for on a job board. Their broad training may prepare them for several roles. The service should make those paths visible and help them see which skills carry across roles and which ones they would need to learn.

#### Where the personal work happens

The MCP returns source-linked context chosen by search criteria, such as a target role and college. The [AI Jobs companion](https://github.com/nikbearbrown/ai-jobs) combines that context with the user's own résumé JSON and saved postings on their machine. It records demonstrated skills and skills not yet evidenced, and can suggest roles to explore and courses to investigate. A missing résumé item is not proof that the person lacks the skill. None of the résumé, personal job list or gap analysis is sent to Jobs MCP.

#### Explore paths in both directions

The Jobs MCP serves a map of education and work, so a person can start with what they know and discover the next options. These are example paths, not claims about a specific college's offerings:

- **From a college:** “I’m in the College of Engineering. What degrees does my school offer, and where could they take me?” Start with the institution and college, list their actual degree programs and concentrations, then show related occupations and roles.
- **From a desired job title:** “I want a robotics job. What should I study?” Resolve the title into plausible roles and occupations, show typical entry education and relevant programs, and filter to the student's college when requested. Compare what specific postings require with what a degree could help prepare someone to do.
- **From a degree or occupation:** “What could I do with mechanical engineering?” Show several occupations or roles, including adjacent options, then follow a role to employers and verified postings.

The two paths meet at **degree program ↔ occupation** and, where supported, **concentration ↔ role**. Both links are many-to-many. One degree can open several career paths, one role can be reached through several educational paths, and a role can map to more than one occupation. There is no guarantee of employment or single required degree inferred from a pathway.

Keep three kinds of evidence distinct: a **college catalog** documents what a specific institution offers; [IPEDS completion records](https://nces.ed.gov/ipeds/datacenter/DataFiles.aspx?gotoReportId=7&surveyNumber=3&year=-1) describe reported awards by institution, award level, and field; and the [CIP–SOC crosswalk](https://nces.ed.gov/ipeds/cipcode/post3.aspx?y=56) relates fields of study to occupations as potential preparation. The crosswalk does not establish hiring outcomes, current offerings, or degree requirements. Each path should return its evidence and date, and say when a step is inferred or unknown.

Education records in the target map include institution, college, degree level, program title, CIP code and version where available, and concentration. Links carry source, date, and relationship type: offered by, typical entry education, prepares for, or a requirement of a particular posting. This is planned data, not an education catalog already loaded into the prototype.

#### What the user can ask

1. **What does this occupation involve?** Explain typical work and return its official title, code and classification version. Include the O*NET baseline for tasks, knowledge, skills, and abilities with source and release.
2. **What roles could I pursue, and what titles should I search?** A Software Developer might explore backend software development or mobile app development. Return common titles and what distinguishes those specialties. For example, a backend role may emphasize API design and data modeling, while a mobile role may emphasize on-device behavior and mobile platform development. These are illustrative, not universal requirements.
3. **How do those roles differ in requirements and AI exposure?** Show the knowledge, skills, and abilities the role requires. Use direct capability observations or explicitly reviewed links from measured work to each capability. Derive a role profile only from comparable evidence at that level; show coverage and unknowns. An occupational benchmark may be shown separately, but it is not a role score or a forecast of replacement.
4. **Which employers have listings for that role?** Link to specific postings and return what each employer actually states. Required, preferred, and unstated must remain distinct.

#### What each result needs to carry

| Record | Fields to return |
| --- | --- |
| Occupation | `occupation_id`, classification system and version, occupation code, title, description, source-linked capability and task records, and occupation-level AI exposure where available |
| Role | `role_id`, canonical title, aliases, specialty description, candidate occupation links with evidence, role-specific capability evidence, and capability-derived exposure profile with coverage, or an explicit unknown |
| Job posting | `posting_id`, posted title, company and legal employer when known, matched role and basis, location, employment arrangement, stated requirements, source link, last verified date, and posting status |
| Capability evidence | Lexicon concept ID, kind (skill, knowledge, or ability), scope (occupation, role, or posting), source and locator, release or observation date, and measurement or requirement type |
| AI exposure evidence | Scope, source release, metric and method, value and units, period, and coverage or missingness where available |

Reuse the [Irreducibly Human Work Lexicon](https://github.com/nikbearbrown/irreducibly-human-work-lexicon) for concept IDs, aliases, and its sourced O*NET baseline. The Jobs MCP serves those records alongside the role and posting evidence. It does not create another capability vocabulary or treat an inherited baseline as a posting requirement.

#### How filing evidence helps map roles

A [public Department of Labor case record](https://www.dol.gov/agencies/eta/foreign-labor/performance) can link an employer's title as filed to an occupational code. Across usable releases, count distinct H-1B labor cases by normalized role and occupation. Return the count, share, distinct resolved legal employers, years covered, and unresolved cases. Show multiple candidate occupations when the evidence splits. Keep the raw code, classification version where known, title, and case reference so the mapping can be checked. Filing counts describe the available filing records, not all jobs, hires, or visa approvals.

Keep an employer's historical occupation match, any stronger role match, and a current posting's sponsorship statement separate.

#### Implementation status

This is a target data contract, not a list of live tools. The [pilot contract](tool-contracts.md) covers organization discovery and recruiting-route lookup. The [schema prototype](../prototype/jobs-schema) is a tested SQLite design; it is not wired to a hosted MCP endpoint.

See the [field dictionary](../prototype/jobs-schema/data-dictionary) for implemented fields, proposed locations and capability exposure, and the private companion data contract.

---

## Diagrams and worked examples

<!-- source: prototype/jobs-schema/README.md -->
### Jobs, companies and AI exposure schema

This archetype-first schema is a tested SQLite design. The [earlier source trial](../prototype/data-model/README.md) is a separate record of the data that was actually sampled. This revision is not loaded in D1 or wired to an MCP endpoint.

**Terminology:** This prototype uses `jobs` and `job_occupations` for role archetypes and their occupation links. In user-facing documentation, these are **roles**, such as Backend Software Developer. A **job posting** is a specific employer's ad. The [career exploration data contract](career-exploration.md) describes what the service should return. This terminology note does not rename SQL tables.

The examples below use one fictional robotics career search. They illustrate what the records mean; no employer, course section, sponsorship statement, or exposure score in the examples is asserted as real. Plates 03–10 include planned relationships or workflow, labeled as such. [Read the field-by-field dictionary](../prototype/jobs-schema/data-dictionary/README.md) for exact SQL and proposed additions.

#### 01 · Occupations, roles, and postings

![Versioned occupation codes, reusable roles, and individual postings.](../prototype/jobs-schema/01-jobs-and-postings.svg)

**Worked example.** The broad occupation *Software Developers* (2018 SOC 15-1252) includes roles such as *Robotics Software Developer* and *Mobile Software Developer*. Two companies can advertise distinct postings for the robotics role. A posting titled “Robotics Software Engineer II” is mapped by its duties. “ROS 2 required” belongs to this ad only unless other evidence supports a role-level association.

#### 02 · Companies, legal employers, and hiring

![Organization profiles, legal entities, historical filings, and current postings.](../prototype/jobs-schema/02-companies-and-hiring.svg)

**Worked example.** In the fictional data, Harbor Robotics advertises the role under its brand; Harbor Robotics Labs LLC is the legal employer. A past H-1B labor filing under that legal entity and SOC 15-1252 supports occupation-level history. If the old title was only “Software Engineer,” the robotics role is unverified. If today's ad says nothing about sponsorship, current sponsorship is unknown.

#### 03 · AI exposure

![Source evidence leads to capability evidence, which informs the role profile.](../prototype/jobs-schema/03-ai-exposure.svg)

**Worked example.** A backend developer role requires SQL query writing and judgment about safe migrations. Evidence about AI drafting SQL informs query writing through a reviewed mapping. If there is no corresponding evidence for migration judgment, it stays unknown. The role profile derives from those capability records. The old occupation join remains in SQL as legacy context, not a role score.

#### 04 · Degrees and career pathways

![College and degree records linked to occupations and roles through sourced pathways.](../prototype/jobs-schema/04-degrees-and-careers.svg)

**Worked example.** A fictional College of Engineering offers a B.S. in Mechanical Engineering with a Robotics concentration. A student can explore mechanical engineering and related roles such as Robotics Mechanical Design Engineer. Searching backward from that role can reveal electrical or computer engineering alternatives. The college catalog confirms what is offered; the pathway says what can prepare someone; only the ad tells us what an employer asks for.

#### 05 · Courses, sections, and syllabi

![Subject, catalog course, term section, syllabus, and assessment evidence.](../prototype/jobs-schema/05-courses-and-syllabi.svg)

**Worked example.** Search the subject *Control Systems* and find *Feedback Control I*. A fictional fall section's syllabus includes a motor-speed lab where students tune a controller and explain overshoot. Another section lists feedback control but supplies no assessment evidence. Both can be relevant; only the first syllabus shows how that skill is assessed.

#### 06 · Capabilities and the private gap analysis

![Shared capability vocabulary and separate occupational, role, posting, and résumé evidence.](../prototype/jobs-schema/06-capabilities-and-gaps.svg)

**Worked example.** The student's local résumé JSON links a capstone to Python and sensor integration. A target role calls for feedback control; the résumé has no evidence of it yet. AI Jobs can surface the motor-speed lab from the course data as a chance to practice and demonstrate it. The MCP never gets the résumé or the gap report.

#### 07 · What the MCP serves and what stays private

![Vetted source data passes through the read-only MCP into the local AI Jobs workflow.](../prototype/jobs-schema/07-service-and-private-workspace.svg)

**Worked example.** AI Jobs sends “robotics, Boston, College of Engineering” as search criteria. The MCP returns a relevant subset with role sources, dated employer-board observations, and course evidence where available. The user's assistant checks fresh leads, saves the personal job list, and compares the results with local résumé evidence. Those personal records stay on the user's side.

#### 08 · End-to-end: follow the map

![Current students and graduates explore occupation, role, skills, employers and sponsorship evidence.](../prototype/jobs-schema/08-end-to-end-discovery.svg)

**Worked example.** “I'm interested in robotics. What should I take, and where could I work?” The map starts from Mechanical Engineering, shows both design and software roles, and points to *Feedback Control I* for the skill gap. On the job side it finds Harbor Robotics' example ad and shows its historical legal-employer filing separately from the ad's unknown sponsorship status. A graduate can start at the same role and go straight to openings without the course detour.

#### 09 · Organizations, locations, and addresses

![Organization, site, address history, and hiring geography are separate records.](../prototype/jobs-schema/09-organization-locations.svg)

**Worked example.** Harbor Robotics has an office in Boston and a lab in Lowell. Each site has its own address. The Lowell posting can point to the lab, but a separate posting accepting US-remote applicants specifies a region without a site. A Boston mailing address on the employer’s filing does not make Boston the worksite.

#### 10 · Private career targets and gaps

![The private résumé and targets are compared with a cached public reference snapshot.](../prototype/jobs-schema/10-private-career-objects.svg)

**Worked example.** The person saves Robotics Engineers as a career target and Robotics Controls Engineer as a specific role target. The MCP returns the public role's capability context. Their local résumé documents Python, but not production C++. The gap report records “C++ not documented” and can link a relevant course. The résumé, targets, and report are not transmitted.

#### Sources and measurement scope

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

#### Reproduce

```sh
python3 prototype/jobs-schema/make_diagrams.py
python3 prototype/jobs-schema/check_schema.py
python3 prototype/jobs-schema/make_dictionary.py --check
```

[Executable SQL](../prototype/jobs-schema/schema.sql) defines all fields and constraints. The [Mermaid diagrams](../prototype/jobs-schema/mermaid) give additional relationship detail. The checked-in SVGs follow [Jung AI’s architecture documentation](https://github.com/nikbearbrown/jung-ai/tree/main/docs/architecture).

---

<!-- source: prototype/jobs-schema/mermaid/01-roles-and-skills.mmd -->
### 01-roles-and-skills.mmd

```mermaid
erDiagram
 direction LR
 jobFamilies["job_families"] {
  text family_id PK
  text name UK
 }
 jobs["jobs · archetypal roles"] {
  text job_id PK
  text family_id FK
  text slug UK
 }
 jobRevisions["job_revisions"] {
  text job_id PK, FK
  integer revision PK
  text canonical_title
  text typical_responsibilities
  integer evidence_id FK
 }
 aliases["job_title_aliases"] {
  text job_id PK, FK
  integer revision PK, FK
  text alias_key PK
  text locale PK
  text display_title
  text alias_kind
 }
 jobSkills["job_skills"] {
  text job_id PK, FK
  integer revision PK, FK
  text skill_id PK, FK
  text importance
  text proficiency
 }
 skills["skills"] {
  text skill_id PK
  text label
  text kind
  text vocabulary_version
 }
 postingMatch["posting_job_matches"] {
  text posting_id PK, FK
  integer posting_revision PK, FK
  text job_id PK, FK
  integer job_revision PK, FK
  text match_method
  text review_status
 }
 postingVersions["job_posting_revisions"] {
  text posting_id PK, FK
  integer revision PK
  text advertised_title
  text company_id FK
  text employer_id FK
 }
 jobFamilies ||--o{ jobs : "groups"
 jobs ||--o{ jobRevisions : "versions"
 jobRevisions ||--o{ aliases : "has aliases"
 jobRevisions ||--o{ jobSkills : "has typical skills"
 skills ||--o{ jobSkills : "describes"
 jobRevisions ||--o{ postingMatch : "classifies postings"
 postingVersions ||--o{ postingMatch : "has candidates"
```

---

<!-- source: prototype/jobs-schema/mermaid/02-companies-and-postings.mmd -->
### 02-companies-and-postings.mmd

```mermaid
erDiagram
 direction LR
 companies["companies"] {
  text company_id PK
  text name
  text website_url UK
 }
 profiles["company_profiles"] {
  text company_id PK, FK
  text as_of_date PK
  text description
  text industry
  text org_type
  text business_stage
  int employee_count
  int evidence_id FK
 }
 financials["company_financials"] {
  text company_id PK, FK
  text metric_key PK
  text period_start PK
  text period_end PK
  text period_kind PK
  int evidence_id PK, FK
  text currency
  int amount_minor_units
 }
 employers["legal_employers"] {
  text employer_id PK
  text legal_name
  text registry_namespace
  text registry_id
 }
 links["employer_company_links"] {
  text employer_id PK, FK
  text company_id PK, FK
  text valid_from PK
  text valid_until
 }
 boards["boards"] {
  text board_id PK
  text company_id FK
  text provider
  text provider_board_key
 }
 postings["job_postings"] {
  text posting_id PK
  text board_id FK
  text external_posting_id
  text canonical_url
 }
 revisions["job_posting_revisions"] {
  text posting_id PK, FK
  int revision PK
  text advertised_title
  text company_id FK
  text employer_id FK
  text sponsorship_statement
 }
 requirements["posting_requirement_groups"] {
  text posting_id PK, FK
  int revision PK, FK
  int group_no PK
  text priority
  text logic
 }
 items["posting_requirement_items"] {
  text posting_id PK, FK
  int revision PK, FK
  int group_no PK, FK
  int item_no PK
  text normalized_label
  text skill_id FK
 }
 companies ||--o{ profiles : "has dated profiles"
 companies ||--o{ financials : "reports period metrics"
 companies ||--o{ links : "links legal entities"
 employers ||--o{ links : "links company"
 companies o|--o{ boards : "uses boards"
 boards ||--o{ postings : "lists ads"
 postings ||--o{ revisions : "versions ads"
 employers o|--o{ revisions : "employs when verified"
 revisions ||--o{ requirements : "states groups"
 requirements ||--o{ items : "states exact items"
```

---

<!-- source: prototype/jobs-schema/mermaid/03-ai-exposure.mmd -->
### 03-ai-exposure.mmd

```mermaid
erDiagram
 direction LR
 releases["ai_dataset_releases"] {
  text release_id PK
  text dataset_key
  text version
  text source_url
  text rights_status
 }
 metrics["ai_release_metrics"] {
  text release_id PK, FK
  text metric_id PK, FK
  text native_grain PK
  text measure_concept
 }
 unitScores["work_unit_exposure"] {
  text release_id PK, FK
  text source_row_key PK
  text metric_id PK, FK
  text work_unit_id FK
  text match_status
  real score
  text score_status
 }
 occ["occupation_ai_estimates"] {
  text release_id PK, FK
  text metric_id PK, FK
  text taxonomy PK, FK
  text taxonomy_version PK, FK
  text occupation_code PK, FK
  text weighting_model PK
  text phase PK
  real estimate
  real unknown_weight_share
 }
 role["legacy occupation context view"] {
  text job_id
  int job_revision
  text mapping_relation
  int mapping_evidence_id
  text metric_id
  text weighting_model
  text phase
  real estimate
 }
 firm["firm_ai_estimates"] {
  text release_id PK, FK
  text metric_id PK, FK
  text identifier_namespace PK
  text external_firm_id PK
  text as_of_date PK
  text employer_id FK
  int match_evidence_id FK
  real estimate
 }
 company["company_ai_observations"] {
  text company_id PK, FK
  text as_of_date PK
  text measure_kind PK
  text metric_id PK, FK
  int evidence_id PK, FK
  text observation_text
 }
 postingSignals["posting_ai_signals"] {
  text posting_id PK, FK
  int revision PK, FK
  int signal_no PK
  text signal_kind
  text normalized_label
  int evidence_id FK
 }
 roleJobs["job_revisions"] {
  text job_id PK, FK
  int revision PK
 }
 employers["legal_employers"] {
  text employer_id PK
 }
 companies["companies"] {
  text company_id PK
 }
 ads["job_posting_revisions"] {
  text posting_id PK, FK
  int revision PK
 }
 releases ||--o{ metrics : "defines native measurements"
 metrics ||--o{ unitScores : "sources tasks and activities"
 metrics ||--o{ occ : "sources occupation estimates"
 metrics ||--o{ firm : "sources employer proxy"
 occ ||..o{ role : "joins benchmark context only"
 roleJobs ||..o{ role : "retains role revision"
 employers o|--o{ firm : "links when verified"
 companies ||--o{ company : "has separate observations"
 ads ||--o{ postingSignals : "states or suggests signals"
```

---

## Field dictionary and private workspace

<!-- source: prototype/jobs-schema/data-dictionary/README.md -->
### Jobs Map data dictionary

| Reference | What it answers |
| --- | --- |
| [Implemented SQLite fields](../prototype/jobs-schema/data-dictionary/implemented-sql.md) | Exact column names, types, null policy, defaults, keys, constraints and row grain for the tested prototype. |
| [Target fields and worked examples](../prototype/jobs-schema/data-dictionary/target-fields.md) | Proposed records for locations, addresses, capability-based exposure, education, provenance and remaining jobs/company fields. |
| [Dataset-to-field crosswalk](../prototype/jobs-schema/data-dictionary/source-crosswalk.md) | Exact inspected headers, target destinations, source gaps, and restrictions. |
| [Private workspace](../prototype/jobs-schema/data-dictionary/private-workspace.md) | The implemented résumé and gap fields plus proposed target occupations, roles, snapshots and local reports. |
| [Independent model review prompt](prompts/review-jobs-map-data-dictionary.md) | A read-only prompt to compare the dictionary against schemas, source fields and counterexamples. |
| [Schema diagrams](../prototype/jobs-schema/README.md) | Visual relationships with one worked example under each diagram. |

The source-of-truth baseline for implemented fields is [schema.sql](../prototype/jobs-schema/schema.sql). There is no migration, dataset ingestion, or MCP deployment in this update. Never treat a proposed field or a catalogued dataset as loaded or approved for serving.

---

<!-- source: prototype/jobs-schema/data-dictionary/implemented-sql.md -->
### Implemented SQLite fields

Generated from [schema.sql](../prototype/jobs-schema/schema.sql), not served by a live endpoint. This is the existing storage contract, including legacy names. See the [target dictionary](../prototype/jobs-schema/data-dictionary/target-fields.md) for missing fields.

**38 tables, 5 views, 328 field entries (including view outputs).**

TEXT dates are strings in SQLite; format and semantics are not necessarily validated by the DDL. For views, keys and nullability below are not asserted by introspection. An INTEGER PRIMARY KEY can receive a row ID automatically.

#### `evidence` (table)

One dated assertion about a source locator.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `evidence_id` | INTEGER | row ID | PK 1 | — |
| `source_url` | TEXT | no | — | — |
| `source_kind` | TEXT | no | — | — |
| `source_revision` | TEXT | no | — | — |
| `locator` | TEXT | no | — | — |
| `observed_at` | TEXT | no | — | — |
| `assertion_type` | TEXT | no | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE evidence (
  evidence_id INTEGER PRIMARY KEY,
  source_url TEXT NOT NULL, source_kind TEXT NOT NULL CHECK(source_kind IN
    ('official_registry','employer_site','job_board','occupational_dataset','research_dataset','review')),
  source_revision TEXT NOT NULL, locator TEXT NOT NULL, observed_at TEXT NOT NULL,
  assertion_type TEXT NOT NULL CHECK(assertion_type IN ('source_stated','verified','inferred')),
  UNIQUE(source_url, source_revision, locator, observed_at, assertion_type)
);
```

</details>

#### `job_families` (table)

One internal grouping of related role archetypes; not an SOC occupation.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `family_id` | TEXT | no | PK 1 | — |
| `name` | TEXT | no | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE job_families (
  family_id TEXT PRIMARY KEY NOT NULL, name TEXT NOT NULL UNIQUE
);
```

</details>

#### `jobs` (table)

One role archetype (legacy table name), never an advertisement.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `job_id` | TEXT | no | PK 1 | — |
| `family_id` | TEXT | no | FK → job_families.family_id | — |
| `slug` | TEXT | no | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE jobs (
  job_id TEXT PRIMARY KEY NOT NULL,
  family_id TEXT NOT NULL REFERENCES job_families(family_id),
  slug TEXT NOT NULL UNIQUE
);
```

</details>

#### `job_revisions` (table)

One reviewed version of a role archetype.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `job_id` | TEXT | no | PK 1; FK → jobs.job_id | — |
| `revision` | INTEGER | no | PK 2 | — |
| `canonical_title` | TEXT | no | — | — |
| `summary` | TEXT | no | — | — |
| `typical_responsibilities` | TEXT | no | — | — |
| `reviewed_at` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE job_revisions (
  job_id TEXT NOT NULL REFERENCES jobs(job_id), revision INTEGER NOT NULL CHECK(revision > 0),
  canonical_title TEXT NOT NULL, summary TEXT NOT NULL, typical_responsibilities TEXT NOT NULL,
  reviewed_at TEXT NOT NULL, evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(job_id, revision)
);
```

</details>

#### `job_title_aliases` (table)

One alias, per role revision and locale.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `job_id` | TEXT | no | PK 1; FK → job_revisions.job_id | — |
| `revision` | INTEGER | no | PK 2; FK → job_revisions.revision | — |
| `alias_key` | TEXT | no | PK 3 | — |
| `display_title` | TEXT | no | — | — |
| `locale` | TEXT | no | PK 4 | 'en-US' |
| `alias_kind` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE job_title_aliases (
  job_id TEXT NOT NULL, revision INTEGER NOT NULL, alias_key TEXT NOT NULL, display_title TEXT NOT NULL,
  locale TEXT NOT NULL DEFAULT 'en-US', alias_kind TEXT NOT NULL CHECK(alias_kind IN ('synonym','search_variant','ambiguous')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(job_id, revision, alias_key, locale),
  FOREIGN KEY(job_id, revision) REFERENCES job_revisions(job_id, revision)
);
CREATE INDEX job_alias_lookup ON job_title_aliases(alias_key,locale);
```

</details>

#### `skills` (table)

One vocabulary concept (skill, knowledge, ability, tool, or credential).

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `skill_id` | TEXT | no | PK 1 | — |
| `label` | TEXT | no | — | — |
| `description` | TEXT | no | — | — |
| `kind` | TEXT | no | — | — |
| `vocabulary` | TEXT | no | — | — |
| `vocabulary_version` | TEXT | no | — | — |
| `source_key` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE skills (
  skill_id TEXT PRIMARY KEY NOT NULL, label TEXT NOT NULL, description TEXT NOT NULL,
  kind TEXT NOT NULL CHECK(kind IN ('knowledge','skill','ability','tool','credential')),
  vocabulary TEXT NOT NULL, vocabulary_version TEXT NOT NULL, source_key TEXT NOT NULL,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  UNIQUE(vocabulary, vocabulary_version, source_key)
);
```

</details>

#### `job_skills` (table)

One capability linked to a role revision.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `job_id` | TEXT | no | PK 1; FK → job_revisions.job_id | — |
| `revision` | INTEGER | no | PK 2; FK → job_revisions.revision | — |
| `skill_id` | TEXT | no | PK 3; FK → skills.skill_id | — |
| `importance` | TEXT | no | — | — |
| `proficiency` | TEXT | yes | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE job_skills (
  job_id TEXT NOT NULL, revision INTEGER NOT NULL, skill_id TEXT NOT NULL REFERENCES skills(skill_id),
  importance TEXT NOT NULL CHECK(importance IN ('core','common','specialized')),
  proficiency TEXT CHECK(proficiency IN ('foundational','working','advanced')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(job_id, revision, skill_id),
  FOREIGN KEY(job_id, revision) REFERENCES job_revisions(job_id, revision)
);
```

</details>

#### `occupation_codes` (table)

One occupation code in one version of a classification.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `taxonomy` | TEXT | no | PK 1 | — |
| `taxonomy_version` | TEXT | no | PK 2 | — |
| `occupation_code` | TEXT | no | PK 3 | — |
| `title` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE occupation_codes (
  taxonomy TEXT NOT NULL, taxonomy_version TEXT NOT NULL, occupation_code TEXT NOT NULL,
  title TEXT NOT NULL, evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(taxonomy,taxonomy_version,occupation_code)
);
```

</details>

#### `job_occupations` (table)

One evidenced occupation mapping for one role revision.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `job_id` | TEXT | no | PK 1; FK → job_revisions.job_id | — |
| `revision` | INTEGER | no | PK 2; FK → job_revisions.revision | — |
| `taxonomy` | TEXT | no | PK 3; FK → occupation_codes (PK) | — |
| `taxonomy_version` | TEXT | no | PK 4; FK → occupation_codes (PK) | — |
| `occupation_code` | TEXT | no | PK 5; FK → occupation_codes (PK) | — |
| `relation` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE job_occupations (
  job_id TEXT NOT NULL, revision INTEGER NOT NULL,
  taxonomy TEXT NOT NULL, taxonomy_version TEXT NOT NULL, occupation_code TEXT NOT NULL,
  relation TEXT NOT NULL CHECK(relation IN ('exact','broader','narrower','candidate')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(job_id,revision,taxonomy,taxonomy_version,occupation_code),
  FOREIGN KEY(job_id,revision) REFERENCES job_revisions(job_id,revision),
  FOREIGN KEY(taxonomy,taxonomy_version,occupation_code) REFERENCES occupation_codes
);
```

</details>

#### `ai_metrics` (table)

One exposure or other AI metric definition per method version.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `metric_id` | TEXT | no | PK 1 | — |
| `method_version` | TEXT | no | — | — |
| `metric_key` | TEXT | no | — | — |
| `description` | TEXT | no | — | — |
| `unit` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE ai_metrics (
  metric_id TEXT PRIMARY KEY NOT NULL, method_version TEXT NOT NULL, metric_key TEXT NOT NULL,
  description TEXT NOT NULL, unit TEXT NOT NULL, evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  UNIQUE(method_version,metric_key)
);
```

</details>

#### `job_ai_exposure` (table)

Legacy role/proxy score; not a capability-derived profile.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `job_id` | TEXT | no | PK 1; FK → job_revisions.job_id | — |
| `revision` | INTEGER | no | PK 2; FK → job_revisions.revision | — |
| `metric_id` | TEXT | no | PK 3; FK → ai_metrics.metric_id | — |
| `as_of_date` | TEXT | no | PK 4 | — |
| `score` | REAL | yes | — | — |
| `unknown_task_weight_share` | REAL | yes | — | — |
| `measurement_basis` | TEXT | no | — | — |
| `status` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE job_ai_exposure (
  job_id TEXT NOT NULL, revision INTEGER NOT NULL, metric_id TEXT NOT NULL REFERENCES ai_metrics(metric_id),
  as_of_date TEXT NOT NULL, score REAL CHECK(score BETWEEN 0 AND 1),
  unknown_task_weight_share REAL CHECK(unknown_task_weight_share BETWEEN 0 AND 1),
  measurement_basis TEXT NOT NULL CHECK(measurement_basis IN ('occupation_proxy','direct_role_estimate')),
  status TEXT NOT NULL CHECK(status IN ('estimated','not_measured')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK((status='estimated' AND score IS NOT NULL) OR (status='not_measured' AND score IS NULL)),
  PRIMARY KEY(job_id,revision,metric_id,as_of_date),
  FOREIGN KEY(job_id,revision) REFERENCES job_revisions(job_id,revision)
);
```

</details>

#### `companies` (table)

One organization or brand record, not necessarily the legal employer.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `company_id` | TEXT | no | PK 1 | — |
| `name` | TEXT | no | — | — |
| `website_url` | TEXT | yes | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE companies (
  company_id TEXT PRIMARY KEY NOT NULL, name TEXT NOT NULL, website_url TEXT UNIQUE
);
```

</details>

#### `company_profiles` (table)

One dated descriptive profile of an organization.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `company_id` | TEXT | no | PK 1; FK → companies.company_id | — |
| `as_of_date` | TEXT | no | PK 2 | — |
| `description` | TEXT | no | — | — |
| `industry` | TEXT | yes | — | — |
| `org_type` | TEXT | yes | — | — |
| `business_stage` | TEXT | yes | — | — |
| `ownership_type` | TEXT | yes | — | — |
| `employee_count` | INTEGER | yes | — | — |
| `headquarters_country` | TEXT | yes | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE company_profiles (
  company_id TEXT NOT NULL REFERENCES companies(company_id),
  as_of_date TEXT NOT NULL, description TEXT NOT NULL, industry TEXT,
  org_type TEXT CHECK(org_type IN ('for_profit','nonprofit','government','university','other')),
  business_stage TEXT CHECK(business_stage IN ('startup','scaleup','established')),
  ownership_type TEXT CHECK(ownership_type IN ('public','private','government')),
  employee_count INTEGER CHECK(employee_count>=0), headquarters_country TEXT,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(company_id,as_of_date)
);
```

</details>

#### `legal_employers` (table)

One resolved legal employing entity.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `employer_id` | TEXT | no | PK 1 | — |
| `legal_name` | TEXT | no | — | — |
| `country_code` | TEXT | no | — | — |
| `registry_namespace` | TEXT | yes | — | — |
| `registry_id` | TEXT | yes | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE legal_employers (
  employer_id TEXT PRIMARY KEY NOT NULL, legal_name TEXT NOT NULL,
  country_code TEXT NOT NULL, registry_namespace TEXT, registry_id TEXT,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK((registry_namespace IS NULL)=(registry_id IS NULL)),
  UNIQUE(country_code,registry_namespace,registry_id)
);
```

</details>

#### `employer_company_links` (table)

One dated organization/legal-entity relationship.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `employer_id` | TEXT | no | PK 1; FK → legal_employers.employer_id | — |
| `company_id` | TEXT | no | PK 2; FK → companies.company_id | — |
| `valid_from` | TEXT | no | PK 3 | — |
| `valid_until` | TEXT | yes | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE employer_company_links (
  employer_id TEXT NOT NULL REFERENCES legal_employers(employer_id),
  company_id TEXT NOT NULL REFERENCES companies(company_id),
  valid_from TEXT NOT NULL, valid_until TEXT, evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK(valid_until IS NULL OR valid_until>=valid_from),
  PRIMARY KEY(employer_id,company_id,valid_from)
);
```

</details>

#### `company_financials` (table)

One sourced company financial observation per metric, period and source.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `company_id` | TEXT | no | PK 1; FK → companies.company_id | — |
| `metric_key` | TEXT | no | PK 2 | — |
| `period_start` | TEXT | no | PK 3 | — |
| `period_end` | TEXT | no | PK 4 | — |
| `period_kind` | TEXT | no | PK 5 | — |
| `currency` | TEXT | no | — | — |
| `amount_minor_units` | INTEGER | no | — | — |
| `evidence_id` | INTEGER | no | PK 6; FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE company_financials (
  company_id TEXT NOT NULL REFERENCES companies(company_id),
  metric_key TEXT NOT NULL, period_start TEXT NOT NULL, period_end TEXT NOT NULL,
  period_kind TEXT NOT NULL CHECK(period_kind IN ('quarter','fiscal_year','year_to_date','point_in_time')),
  currency TEXT NOT NULL CHECK(length(currency)=3), amount_minor_units INTEGER NOT NULL,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK(period_end>=period_start),
  PRIMARY KEY(company_id,metric_key,period_start,period_end,period_kind,evidence_id)
);
```

</details>

#### `company_ai_observations` (table)

One dated and sourced company AI observation; not a role measure.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `company_id` | TEXT | no | PK 1; FK → companies.company_id | — |
| `as_of_date` | TEXT | no | PK 2 | — |
| `measure_kind` | TEXT | no | PK 3 | — |
| `metric_id` | TEXT | no | PK 4; FK → ai_metrics.metric_id | — |
| `metric_value` | REAL | yes | — | — |
| `observation_text` | TEXT | yes | — | — |
| `evidence_id` | INTEGER | no | PK 5; FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE company_ai_observations (
  company_id TEXT NOT NULL REFERENCES companies(company_id),
  as_of_date TEXT NOT NULL, measure_kind TEXT NOT NULL CHECK(measure_kind IN ('workforce_exposure','reported_adoption','product_use','investment_plan','hiring_signal')),
  metric_id TEXT NOT NULL REFERENCES ai_metrics(metric_id), metric_value REAL, observation_text TEXT,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK(metric_value IS NOT NULL OR observation_text IS NOT NULL),
  PRIMARY KEY(company_id,as_of_date,measure_kind,metric_id,evidence_id)
);
```

</details>

#### `boards` (table)

One provider-specific careers board.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `board_id` | TEXT | no | PK 1 | — |
| `provider` | TEXT | no | — | — |
| `provider_board_key` | TEXT | no | — | — |
| `company_id` | TEXT | yes | FK → companies.company_id | — |
| `board_url` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE boards (
  board_id TEXT PRIMARY KEY NOT NULL, provider TEXT NOT NULL, provider_board_key TEXT NOT NULL,
  company_id TEXT REFERENCES companies(company_id), board_url TEXT NOT NULL,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  UNIQUE(provider,provider_board_key)
);
```

</details>

#### `board_checks` (table)

One attempted check of one source board.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `check_id` | INTEGER | row ID | PK 1 | — |
| `board_id` | TEXT | no | FK → boards.board_id | — |
| `checked_at` | TEXT | no | — | — |
| `result` | TEXT | no | — | — |
| `returned_count` | INTEGER | yes | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE board_checks (
  check_id INTEGER PRIMARY KEY, board_id TEXT NOT NULL REFERENCES boards(board_id), checked_at TEXT NOT NULL,
  result TEXT NOT NULL CHECK(result IN ('complete','partial','unavailable','redirect')),
  returned_count INTEGER CHECK(returned_count>=0), evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK(result!='complete' OR returned_count IS NOT NULL),
  UNIQUE(board_id,check_id)
);
CREATE INDEX board_checks_recent ON board_checks(board_id,checked_at DESC);
```

</details>

#### `job_postings` (table)

One exact ad identified by board and external ID.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1 | — |
| `board_id` | TEXT | no | FK → boards.board_id | — |
| `external_posting_id` | TEXT | no | — | — |
| `canonical_url` | TEXT | no | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE job_postings (
  posting_id TEXT PRIMARY KEY NOT NULL, board_id TEXT NOT NULL REFERENCES boards(board_id),
  external_posting_id TEXT NOT NULL, canonical_url TEXT NOT NULL,
  UNIQUE(board_id,external_posting_id), UNIQUE(posting_id,board_id)
);
```

</details>

#### `job_posting_revisions` (table)

One version of an exact ad.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1; FK → job_postings.posting_id | — |
| `revision` | INTEGER | no | PK 2 | — |
| `advertised_title` | TEXT | no | — | — |
| `company_id` | TEXT | yes | FK → companies.company_id | — |
| `employer_id` | TEXT | yes | FK → legal_employers.employer_id | — |
| `employer_evidence_id` | INTEGER | yes | FK → evidence.evidence_id | — |
| `workplace_mode` | TEXT | yes | — | — |
| `first_observed_at` | TEXT | no | — | — |
| `source_posted_at` | TEXT | yes | — | — |
| `sponsorship_statement` | TEXT | no | — | — |
| `sponsorship_evidence_id` | INTEGER | yes | FK → evidence.evidence_id | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE job_posting_revisions (
  posting_id TEXT NOT NULL REFERENCES job_postings(posting_id),
  revision INTEGER NOT NULL CHECK(revision>0), advertised_title TEXT NOT NULL,
  company_id TEXT REFERENCES companies(company_id), employer_id TEXT REFERENCES legal_employers(employer_id),
  employer_evidence_id INTEGER REFERENCES evidence(evidence_id),
  workplace_mode TEXT CHECK(workplace_mode IN ('onsite','hybrid','remote')),
  first_observed_at TEXT NOT NULL, source_posted_at TEXT,
  sponsorship_statement TEXT NOT NULL CHECK(sponsorship_statement IN ('explicit_yes','explicit_no','conditional','not_stated','uninspected')),
  sponsorship_evidence_id INTEGER REFERENCES evidence(evidence_id),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK((employer_id IS NULL)=(employer_evidence_id IS NULL)),
  CHECK(sponsorship_statement IN ('not_stated','uninspected') OR sponsorship_evidence_id IS NOT NULL),
  PRIMARY KEY(posting_id,revision)
);
CREATE INDEX posting_by_company ON job_posting_revisions(company_id,posting_id,revision);
```

</details>

#### `posting_employment_types` (table)

One reported schedule/engagement combination for an ad revision.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1; FK → job_posting_revisions (PK) | — |
| `revision` | INTEGER | no | PK 2; FK → job_posting_revisions (PK) | — |
| `schedule` | TEXT | no | PK 3 | — |
| `engagement` | TEXT | no | PK 4 | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE posting_employment_types (
  posting_id TEXT NOT NULL, revision INTEGER NOT NULL,
  schedule TEXT NOT NULL CHECK(schedule IN ('full_time','part_time','other','unknown')),
  engagement TEXT NOT NULL CHECK(engagement IN ('employee','contract','internship','temporary','volunteer','other','unknown')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,revision,schedule,engagement),
  FOREIGN KEY(posting_id,revision) REFERENCES job_posting_revisions
);
```

</details>

#### `posting_locations` (table)

One advertised place label per ad revision; not a physical organization site.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1; FK → job_posting_revisions (PK) | — |
| `revision` | INTEGER | no | PK 2; FK → job_posting_revisions (PK) | — |
| `ordinal` | INTEGER | no | PK 3 | — |
| `raw_label` | TEXT | no | — | — |
| `country_code` | TEXT | yes | — | — |
| `region_code` | TEXT | yes | — | — |
| `city` | TEXT | yes | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE posting_locations (
  posting_id TEXT NOT NULL, revision INTEGER NOT NULL, ordinal INTEGER NOT NULL CHECK(ordinal>=1),
  raw_label TEXT NOT NULL, country_code TEXT, region_code TEXT, city TEXT,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,revision,ordinal), FOREIGN KEY(posting_id,revision) REFERENCES job_posting_revisions
);
```

</details>

#### `posting_observations` (table)

One recorded state for an ad in one board check.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1; FK → job_postings.posting_id | — |
| `board_id` | TEXT | no | FK → board_checks.board_id; FK → job_postings.board_id | — |
| `check_id` | INTEGER | no | PK 2; FK → board_checks.check_id | — |
| `state` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE posting_observations (
  posting_id TEXT NOT NULL, board_id TEXT NOT NULL, check_id INTEGER NOT NULL,
  state TEXT NOT NULL CHECK(state IN ('listed','explicitly_closed','not_listed','not_checked')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,check_id),
  FOREIGN KEY(posting_id,board_id) REFERENCES job_postings(posting_id,board_id),
  FOREIGN KEY(board_id,check_id) REFERENCES board_checks(board_id,check_id)
);
```

</details>

#### `posting_job_matches` (table)

One candidate/confirmed/rejected posting-to-role-revision mapping.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1; FK → job_posting_revisions (PK) | — |
| `posting_revision` | INTEGER | no | PK 2; FK → job_posting_revisions (PK) | — |
| `job_id` | TEXT | no | PK 3; FK → job_revisions (PK) | — |
| `job_revision` | INTEGER | no | PK 4; FK → job_revisions (PK) | — |
| `match_method` | TEXT | no | — | — |
| `review_status` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE posting_job_matches (
  posting_id TEXT NOT NULL, posting_revision INTEGER NOT NULL, job_id TEXT NOT NULL, job_revision INTEGER NOT NULL,
  match_method TEXT NOT NULL CHECK(match_method IN ('exact_title','alias','duties','manual')),
  review_status TEXT NOT NULL CHECK(review_status IN ('candidate','confirmed','rejected')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,posting_revision,job_id,job_revision),
  FOREIGN KEY(posting_id,posting_revision) REFERENCES job_posting_revisions,
  FOREIGN KEY(job_id,job_revision) REFERENCES job_revisions
);
CREATE UNIQUE INDEX one_confirmed_job ON posting_job_matches(posting_id,posting_revision)
  WHERE review_status='confirmed';
CREATE INDEX posting_by_job ON posting_job_matches(job_id,job_revision,review_status,posting_id);
```

</details>

#### `posting_requirement_groups` (table)

One required/preferred/unknown logical group per ad revision.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1; FK → job_posting_revisions (PK) | — |
| `revision` | INTEGER | no | PK 2; FK → job_posting_revisions (PK) | — |
| `group_no` | INTEGER | no | PK 3 | — |
| `priority` | TEXT | no | — | — |
| `logic` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE posting_requirement_groups (
  posting_id TEXT NOT NULL, revision INTEGER NOT NULL, group_no INTEGER NOT NULL CHECK(group_no>=1),
  priority TEXT NOT NULL CHECK(priority IN ('required','preferred','unknown')),
  logic TEXT NOT NULL CHECK(logic IN ('any_of','all_of')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,revision,group_no), FOREIGN KEY(posting_id,revision) REFERENCES job_posting_revisions
);
```

</details>

#### `posting_requirement_items` (table)

One requirement inside a group.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1; FK → posting_requirement_groups (PK) | — |
| `revision` | INTEGER | no | PK 2; FK → posting_requirement_groups (PK) | — |
| `group_no` | INTEGER | no | PK 3; FK → posting_requirement_groups (PK) | — |
| `item_no` | INTEGER | no | PK 4 | — |
| `requirement_kind` | TEXT | no | — | — |
| `normalized_label` | TEXT | no | — | — |
| `skill_id` | TEXT | yes | FK → skills.skill_id | — |
| `minimum_months` | INTEGER | yes | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE posting_requirement_items (
  posting_id TEXT NOT NULL, revision INTEGER NOT NULL, group_no INTEGER NOT NULL, item_no INTEGER NOT NULL CHECK(item_no>=1),
  requirement_kind TEXT NOT NULL CHECK(requirement_kind IN ('knowledge','skill','ability','tool','credential','experience','education','other')),
  normalized_label TEXT NOT NULL, skill_id TEXT REFERENCES skills(skill_id),
  minimum_months INTEGER CHECK(minimum_months>=0), evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,revision,group_no,item_no),
  FOREIGN KEY(posting_id,revision,group_no) REFERENCES posting_requirement_groups
);
```

</details>

#### `immigration_filings` (table)

One DOL LCA case; not a USCIS petition or approval.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `filing_id` | TEXT | no | PK 1 | — |
| `employer_id` | TEXT | no | FK → legal_employers.employer_id | — |
| `source_program` | TEXT | no | — | — |
| `case_number` | TEXT | no | — | — |
| `visa_class` | TEXT | no | — | — |
| `decision_date` | TEXT | yes | — | — |
| `case_status` | TEXT | no | — | — |
| `filed_title` | TEXT | yes | — | — |
| `filed_soc` | TEXT | yes | — | — |
| `worksite_region` | TEXT | yes | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE immigration_filings (
  filing_id TEXT PRIMARY KEY NOT NULL, employer_id TEXT NOT NULL REFERENCES legal_employers(employer_id),
  source_program TEXT NOT NULL CHECK(source_program = 'dol_lca'),
  case_number TEXT NOT NULL, visa_class TEXT NOT NULL CHECK(visa_class IN ('H-1B','H-1B1','E-3')), decision_date TEXT, case_status TEXT NOT NULL,
  filed_title TEXT, filed_soc TEXT, worksite_region TEXT,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  UNIQUE(source_program,case_number), UNIQUE(filing_id,employer_id)
);
CREATE INDEX filings_by_employer ON immigration_filings(employer_id,visa_class,decision_date);
```

</details>

#### `filing_job_matches` (table)

One reviewed candidate role/family link per filing and role revision.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `filing_id` | TEXT | no | PK 1; FK → immigration_filings.filing_id | — |
| `job_id` | TEXT | no | PK 2; FK → job_revisions (PK) | — |
| `job_revision` | INTEGER | no | PK 3; FK → job_revisions (PK) | — |
| `match_scope` | TEXT | no | — | — |
| `review_status` | TEXT | no | — | — |
| `rationale` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE filing_job_matches (
  filing_id TEXT NOT NULL REFERENCES immigration_filings(filing_id), job_id TEXT NOT NULL, job_revision INTEGER NOT NULL,
  match_scope TEXT NOT NULL CHECK(match_scope IN ('role','family')),
  review_status TEXT NOT NULL CHECK(review_status IN ('candidate','confirmed','rejected')),
  rationale TEXT NOT NULL, evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(filing_id,job_id,job_revision), FOREIGN KEY(job_id,job_revision) REFERENCES job_revisions
);
```

</details>

#### `current_job_revisions` (view)

Latest stored revision per role archetype.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `job_id` | TEXT | via view | — | — |
| `revision` | INTEGER | via view | — | — |
| `canonical_title` | TEXT | via view | — | — |
| `summary` | TEXT | via view | — | — |
| `typical_responsibilities` | TEXT | via view | — | — |
| `reviewed_at` | TEXT | via view | — | — |
| `evidence_id` | INTEGER | via view | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE VIEW current_job_revisions AS
  SELECT r.* FROM job_revisions r
  WHERE r.revision=(SELECT max(r2.revision) FROM job_revisions r2 WHERE r2.job_id=r.job_id);
```

</details>

#### `current_posting_revisions` (view)

Latest stored revision per ad; not a claim that it is open.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | via view | — | — |
| `revision` | INTEGER | via view | — | — |
| `advertised_title` | TEXT | via view | — | — |
| `company_id` | TEXT | via view | — | — |
| `employer_id` | TEXT | via view | — | — |
| `employer_evidence_id` | INTEGER | via view | — | — |
| `workplace_mode` | TEXT | via view | — | — |
| `first_observed_at` | TEXT | via view | — | — |
| `source_posted_at` | TEXT | via view | — | — |
| `sponsorship_statement` | TEXT | via view | — | — |
| `sponsorship_evidence_id` | INTEGER | via view | — | — |
| `evidence_id` | INTEGER | via view | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE VIEW current_posting_revisions AS
  SELECT r.* FROM job_posting_revisions r
  WHERE r.revision=(SELECT max(r2.revision) FROM job_posting_revisions r2 WHERE r2.posting_id=r.posting_id);
```

</details>

#### `reviewed_posting_filing_evidence` (view)

Historical evidence for the current posting revision, exact employer and reviewed role.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | via view | — | — |
| `revision` | INTEGER | via view | — | — |
| `employer_id` | TEXT | via view | — | — |
| `job_id` | TEXT | via view | — | — |
| `job_revision` | INTEGER | via view | — | — |
| `filing_id` | TEXT | via view | — | — |
| `source_program` | TEXT | via view | — | — |
| `visa_class` | TEXT | via view | — | — |
| `case_status` | TEXT | via view | — | — |
| `decision_date` | TEXT | via view | — | — |
| `filing_evidence_id` | INTEGER | via view | — | — |
| `role_match_evidence_id` | INTEGER | via view | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE VIEW reviewed_posting_filing_evidence AS
  SELECT p.posting_id,p.revision,p.employer_id,m.job_id,m.job_revision,f.filing_id,f.source_program,
         f.visa_class,f.case_status,f.decision_date,f.evidence_id AS filing_evidence_id,
         m.evidence_id AS role_match_evidence_id
  FROM current_posting_revisions p
  JOIN posting_job_matches j ON j.posting_id=p.posting_id AND j.posting_revision=p.revision AND j.review_status='confirmed'
  JOIN filing_job_matches m ON m.job_id=j.job_id AND m.job_revision=j.job_revision AND m.match_scope='role' AND m.review_status='confirmed'
  JOIN immigration_filings f ON f.filing_id=m.filing_id AND f.employer_id=p.employer_id;
```

</details>

#### `uscis_employer_year_counts` (table)

One USCIS employer-group count row from a release.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `release_id` | TEXT | no | PK 1 | — |
| `row_locator` | TEXT | no | PK 2 | — |
| `fiscal_year` | INTEGER | no | — | — |
| `employer_name_as_reported` | TEXT | no | — | — |
| `tax_id_suffix` | TEXT | yes | — | — |
| `city` | TEXT | yes | — | — |
| `state` | TEXT | yes | — | — |
| `zip_code` | TEXT | yes | — | — |
| `naics_code` | TEXT | yes | — | — |
| `initial_approvals` | INTEGER | yes | — | — |
| `initial_denials` | INTEGER | yes | — | — |
| `continuing_approvals` | INTEGER | yes | — | — |
| `continuing_denials` | INTEGER | yes | — | — |
| `reviewed_employer_id` | TEXT | yes | FK → legal_employers.employer_id | — |
| `employer_match_evidence_id` | INTEGER | yes | FK → evidence.evidence_id | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE uscis_employer_year_counts (
  release_id TEXT NOT NULL, row_locator TEXT NOT NULL,
  fiscal_year INTEGER NOT NULL CHECK(fiscal_year>=1900),
  employer_name_as_reported TEXT NOT NULL, tax_id_suffix TEXT,
  city TEXT, state TEXT, zip_code TEXT, naics_code TEXT,
  initial_approvals INTEGER CHECK(initial_approvals>=0),
  initial_denials INTEGER CHECK(initial_denials>=0),
  continuing_approvals INTEGER CHECK(continuing_approvals>=0),
  continuing_denials INTEGER CHECK(continuing_denials>=0),
  reviewed_employer_id TEXT REFERENCES legal_employers(employer_id),
  employer_match_evidence_id INTEGER REFERENCES evidence(evidence_id),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK((reviewed_employer_id IS NULL)=(employer_match_evidence_id IS NULL)),
  PRIMARY KEY(release_id,row_locator)
);
CREATE INDEX uscis_employer_year ON uscis_employer_year_counts(reviewed_employer_id,fiscal_year);
```

</details>

#### `reviewed_posting_h1b_lca_evidence` (view)

Same as reviewed filing evidence, limited to H-1B LCA cases.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | via view | — | — |
| `revision` | INTEGER | via view | — | — |
| `employer_id` | TEXT | via view | — | — |
| `job_id` | TEXT | via view | — | — |
| `job_revision` | INTEGER | via view | — | — |
| `filing_id` | TEXT | via view | — | — |
| `source_program` | TEXT | via view | — | — |
| `visa_class` | TEXT | via view | — | — |
| `case_status` | TEXT | via view | — | — |
| `decision_date` | TEXT | via view | — | — |
| `filing_evidence_id` | INTEGER | via view | — | — |
| `role_match_evidence_id` | INTEGER | via view | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE VIEW reviewed_posting_h1b_lca_evidence AS
  SELECT * FROM reviewed_posting_filing_evidence
  WHERE source_program='dol_lca' AND visa_class='H-1B';
```

</details>

#### `ai_dataset_releases` (table)

One dated/versioned published dataset.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `release_id` | TEXT | no | PK 1 | — |
| `dataset_key` | TEXT | no | — | — |
| `version` | TEXT | no | — | — |
| `released_on` | TEXT | yes | — | — |
| `source_url` | TEXT | no | — | — |
| `source_sha256` | TEXT | yes | — | — |
| `rights_status` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence (PK) | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE ai_dataset_releases (
  release_id TEXT PRIMARY KEY NOT NULL,
  dataset_key TEXT NOT NULL, version TEXT NOT NULL, released_on TEXT,
  source_url TEXT NOT NULL, source_sha256 TEXT CHECK(length(source_sha256)=64),
  rights_status TEXT NOT NULL CHECK(rights_status IN ('cleared','restricted','unreviewed')),
  evidence_id INTEGER NOT NULL REFERENCES evidence,
  UNIQUE(dataset_key,version)
);
```

</details>

#### `ai_release_metrics` (table)

One metric at its original scope in a dataset release.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `release_id` | TEXT | no | PK 1; FK → ai_dataset_releases (PK) | — |
| `metric_id` | TEXT | no | PK 2; FK → ai_metrics (PK) | — |
| `native_grain` | TEXT | no | PK 3 | — |
| `measure_concept` | TEXT | no | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE ai_release_metrics (
  release_id TEXT NOT NULL REFERENCES ai_dataset_releases, metric_id TEXT NOT NULL REFERENCES ai_metrics,
  native_grain TEXT NOT NULL CHECK(native_grain IN ('task','work_activity','occupation','role','firm','posting')),
  measure_concept TEXT NOT NULL, PRIMARY KEY(release_id,metric_id,native_grain)
);
```

</details>

#### `work_units` (table)

One task or work activity in a source release.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `work_unit_id` | TEXT | no | PK 1 | — |
| `release_id` | TEXT | no | FK → ai_dataset_releases (PK) | — |
| `unit_kind` | TEXT | no | — | — |
| `source_record_key` | TEXT | no | — | — |
| `label` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence (PK) | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE work_units (
  work_unit_id TEXT PRIMARY KEY NOT NULL, release_id TEXT NOT NULL REFERENCES ai_dataset_releases,
  unit_kind TEXT NOT NULL CHECK(unit_kind IN ('task','work_activity')),
  source_record_key TEXT NOT NULL, label TEXT NOT NULL,
  evidence_id INTEGER NOT NULL REFERENCES evidence,
  UNIQUE(release_id,unit_kind,source_record_key)
);
```

</details>

#### `occupation_work_units` (table)

One occupation linked to one task or work activity.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `taxonomy` | TEXT | no | PK 1; FK → occupation_codes (PK) | — |
| `taxonomy_version` | TEXT | no | PK 2; FK → occupation_codes (PK) | — |
| `occupation_code` | TEXT | no | PK 3; FK → occupation_codes (PK) | — |
| `work_unit_id` | TEXT | no | PK 4; FK → work_units (PK) | — |
| `evidence_id` | INTEGER | no | FK → evidence (PK) | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE occupation_work_units (
  taxonomy TEXT NOT NULL, taxonomy_version TEXT NOT NULL, occupation_code TEXT NOT NULL,
  work_unit_id TEXT NOT NULL REFERENCES work_units, evidence_id INTEGER NOT NULL REFERENCES evidence,
  PRIMARY KEY(taxonomy,taxonomy_version,occupation_code,work_unit_id),
  FOREIGN KEY(taxonomy,taxonomy_version,occupation_code) REFERENCES occupation_codes
);
```

</details>

#### `work_unit_exposure` (table)

One source exposure observation per release, row and metric.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `release_id` | TEXT | no | PK 1; FK → ai_release_metrics (PK) | — |
| `source_row_key` | TEXT | no | PK 2 | — |
| `metric_id` | TEXT | no | PK 3; FK → ai_release_metrics (PK) | — |
| `native_grain` | TEXT | no | FK → ai_release_metrics (PK) | — |
| `work_unit_id` | TEXT | yes | FK → work_units (PK) | — |
| `match_status` | TEXT | no | — | — |
| `score` | REAL | yes | — | — |
| `score_status` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence (PK) | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE work_unit_exposure (
  release_id TEXT NOT NULL, source_row_key TEXT NOT NULL, metric_id TEXT NOT NULL,
  native_grain TEXT NOT NULL CHECK(native_grain IN ('task','work_activity')),
  work_unit_id TEXT REFERENCES work_units,
  match_status TEXT NOT NULL CHECK(match_status IN ('exact_text','reviewed_id','unmatched')),
  score REAL, score_status TEXT NOT NULL CHECK(score_status IN ('observed','unknown')),
  evidence_id INTEGER NOT NULL REFERENCES evidence,
  PRIMARY KEY(release_id,source_row_key,metric_id),
  FOREIGN KEY(release_id,metric_id,native_grain) REFERENCES ai_release_metrics,
  CHECK((match_status='unmatched')=(work_unit_id IS NULL)),
  CHECK((score_status='observed')=(score IS NOT NULL))
);
```

</details>

#### `occupation_ai_estimates` (table)

One occupation benchmark per release, metric, method and phase.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `release_id` | TEXT | no | PK 1; FK → ai_release_metrics (PK) | — |
| `metric_id` | TEXT | no | PK 2; FK → ai_release_metrics (PK) | — |
| `native_grain` | TEXT | no | FK → ai_release_metrics (PK) | 'occupation' |
| `taxonomy` | TEXT | no | PK 3; FK → occupation_codes (PK) | — |
| `taxonomy_version` | TEXT | no | PK 4; FK → occupation_codes (PK) | — |
| `occupation_code` | TEXT | no | PK 5; FK → occupation_codes (PK) | — |
| `weighting_model` | TEXT | no | PK 6 | — |
| `phase` | TEXT | no | PK 7 | — |
| `estimate` | REAL | yes | — | — |
| `unknown_weight_share` | REAL | yes | — | — |
| `status` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence (PK) | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE occupation_ai_estimates (
  release_id TEXT NOT NULL, metric_id TEXT NOT NULL, native_grain TEXT NOT NULL DEFAULT 'occupation' CHECK(native_grain='occupation'),
  taxonomy TEXT NOT NULL, taxonomy_version TEXT NOT NULL, occupation_code TEXT NOT NULL,
  weighting_model TEXT NOT NULL, phase TEXT NOT NULL,
  estimate REAL, unknown_weight_share REAL CHECK(unknown_weight_share BETWEEN 0 AND 1),
  status TEXT NOT NULL CHECK(status IN ('estimated','not_measured')),
  evidence_id INTEGER NOT NULL REFERENCES evidence,
  PRIMARY KEY(release_id,metric_id,taxonomy,taxonomy_version,occupation_code,weighting_model,phase),
  FOREIGN KEY(release_id,metric_id,native_grain) REFERENCES ai_release_metrics,
  FOREIGN KEY(taxonomy,taxonomy_version,occupation_code) REFERENCES occupation_codes,
  CHECK((status='estimated')=(estimate IS NOT NULL))
);
```

</details>

#### `firm_ai_estimates` (table)

One published firm estimate per release, metric, identifier and date.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `release_id` | TEXT | no | PK 1; FK → ai_release_metrics (PK) | — |
| `metric_id` | TEXT | no | PK 2; FK → ai_release_metrics (PK) | — |
| `native_grain` | TEXT | no | FK → ai_release_metrics (PK) | 'firm' |
| `identifier_namespace` | TEXT | no | PK 3 | — |
| `external_firm_id` | TEXT | no | PK 4 | — |
| `as_of_date` | TEXT | no | PK 5 | — |
| `employer_id` | TEXT | yes | FK → legal_employers (PK) | — |
| `match_evidence_id` | INTEGER | yes | FK → evidence (PK) | — |
| `estimate` | REAL | yes | — | — |
| `status` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence (PK) | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE firm_ai_estimates (
  release_id TEXT NOT NULL, metric_id TEXT NOT NULL, native_grain TEXT NOT NULL DEFAULT 'firm' CHECK(native_grain='firm'),
  identifier_namespace TEXT NOT NULL, external_firm_id TEXT NOT NULL, as_of_date TEXT NOT NULL,
  employer_id TEXT REFERENCES legal_employers, match_evidence_id INTEGER REFERENCES evidence,
  estimate REAL, status TEXT NOT NULL CHECK(status IN ('estimated','not_measured')),
  evidence_id INTEGER NOT NULL REFERENCES evidence,
  PRIMARY KEY(release_id,metric_id,identifier_namespace,external_firm_id,as_of_date),
  FOREIGN KEY(release_id,metric_id,native_grain) REFERENCES ai_release_metrics,
  CHECK((employer_id IS NULL)=(match_evidence_id IS NULL)),
  CHECK((status='estimated')=(estimate IS NOT NULL))
);
```

</details>

#### `posting_ai_signals` (table)

One reported or inferred AI term from a posting revision.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1; FK → job_posting_revisions (PK) | — |
| `revision` | INTEGER | no | PK 2; FK → job_posting_revisions (PK) | — |
| `signal_no` | INTEGER | no | PK 3 | — |
| `signal_kind` | TEXT | no | — | — |
| `normalized_label` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence (PK) | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE posting_ai_signals (
  posting_id TEXT NOT NULL, revision INTEGER NOT NULL, signal_no INTEGER NOT NULL,
  signal_kind TEXT NOT NULL CHECK(signal_kind IN ('ai_skill_stated','ai_duty_stated','ai_tool_stated','ai_language_inferred')),
  normalized_label TEXT NOT NULL, evidence_id INTEGER NOT NULL REFERENCES evidence,
  PRIMARY KEY(posting_id,revision,signal_no),
  FOREIGN KEY(posting_id,revision) REFERENCES job_posting_revisions
);
```

</details>

#### `role_occupation_exposure` (view)

Legacy context join to occupation benchmarks; never a role exposure measurement.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `job_id` | TEXT | via view | — | — |
| `job_revision` | INTEGER | via view | — | — |
| `mapping_relation` | TEXT | via view | — | — |
| `mapping_evidence_id` | INTEGER | via view | — | — |
| `release_id` | TEXT | via view | — | — |
| `metric_id` | TEXT | via view | — | — |
| `native_grain` | TEXT | via view | — | — |
| `taxonomy` | TEXT | via view | — | — |
| `taxonomy_version` | TEXT | via view | — | — |
| `occupation_code` | TEXT | via view | — | — |
| `weighting_model` | TEXT | via view | — | — |
| `phase` | TEXT | via view | — | — |
| `estimate` | REAL | via view | — | — |
| `unknown_weight_share` | REAL | via view | — | — |
| `status` | TEXT | via view | — | — |
| `evidence_id` | INTEGER | via view | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE VIEW role_occupation_exposure AS
  SELECT j.job_id,j.revision AS job_revision,j.relation AS mapping_relation,
         j.evidence_id AS mapping_evidence_id,e.*
  FROM job_occupations j JOIN occupation_ai_estimates e
   USING(taxonomy,taxonomy_version,occupation_code)
  WHERE j.relation IN ('exact','broader','narrower');
```

</details>

---

<!-- source: prototype/jobs-schema/data-dictionary/target-fields.md -->
### Target field dictionary: Jobs Map

**Design only.** See [implemented SQLite fields](../prototype/jobs-schema/data-dictionary/implemented-sql.md) for exact current storage and [source crosswalk](../prototype/jobs-schema/data-dictionary/source-crosswalk.md) for what can populate it. These additions are not loaded and are not an API claim. Use existing tables where adequate; the names here describe proposed additions or normalized interfaces, not an automatic migration.

Types: `id` = opaque stable UTF-8 string; `text` = UTF-8; `date` = ISO date; `instant` = UTC instant; `decimal` = number with explicit metric/unit; `int` = integer; `bool` = boolean; `url` = approved HTTPS URL; `?` = nullable; `[]` = zero or more. Fields without `?` are required (arrays may be empty). IDs are primary keys when listed first; references name the record they point to. Each association has its own evidence. Never use a display label or stringified address as a primary key.

#### Organization, legal employer, address and posting

| Record and grain | Exact proposed fields | Key rules |
| --- | --- | --- |
| Organization identity (extends `companies`) | `company_id:id`, `display_name:text`, `website_url:url?`, `careers_url:url?`; versioned profile: `company_id:id`, `as_of:date`, `description:text?`, `organization_type:text?`, `ownership_type:text?`, `business_stage:text?`, `employee_count:int?`, `employee_range_min:int?`, `employee_range_max:int?`, `evidence_id:id` | Org type, ownership, industry, stage and size are different facts. No street address here. Preserve source dates. |
| Organization alias/industry | Alias: `company_id:id`, `alias_text:text`, `normalized_alias:text`, `locale:text?`, `alias_kind:enum(brand,former,other)`, `evidence_id:id`; industry: `company_id:id`, `taxonomy:text`, `taxonomy_version:text`, `industry_code:text`, `as_of:date`, `primary_flag:bool?`, `evidence_id:id` | Multiple industries and aliases; neither proves legal identity. |
| Entity identifier | `entity_identifier_id:id`, `employer_id:id`, `namespace:text`, `identifier:text`, `jurisdiction:text?`, `valid_from:date?`, `valid_to:date?`, `status:enum(confirmed,candidate,rejected)`, `visibility:enum(serve,internal)`, `evidence_id:id` | Partial identifiers are research evidence, not primary keys; don't expose FEIN. CIK is an SEC filer ID; GVKEY belongs to its source namespace. |
| Organization location | `location_id:id`, `company_id:id`, `site_name:text?`, `site_type:enum(office,campus,plant,warehouse,lab,store,other,unknown)`, `site_status:enum(active,historical,unknown)`, `opened_on:date?`, `closed_on:date?`, `evidence_id:id` | One organization, zero or many sites. A site can exist without a precisely known street address. |
| Address observation | `address_id:id`, `line_1:text?`, `line_2:text?`, `locality:text?`, `county:text?`, `subdivision_code:text?`, `region_original:text?`, `postal_code:text?`, `country_code:text?`, `country_original:text?`, `raw_address:text?`, `latitude:decimal?`, `longitude:decimal?`, `precision:enum(street,postal,locality,region,country,unknown)`, `geocode_evidence_id:id?`, `observed_at:instant`, `evidence_id:id`, `visibility:enum(serve_approved,coarse_only,internal)` | Preserve observed strings, including ZIP leading zeros, and normalized values separately; no fabricated address components or coordinates; street/detail serving requires clearance. |
| Site address history | `location_id:id`, `address_id:id`, `use_kind:enum(physical,mailing,registered)`, `valid_from:date?`, `valid_to:date?`, `evidence_id:id` | One site can have several address roles and dated observations. |
| Employer site / contact address | Site: `employer_id:id`, `location_id:id`, `relationship:enum(operates,uses,unknown)`, `valid_from:date?`, `valid_to:date?`, `evidence_id:id`; contact: `employer_id:id`, `address_id:id`, `use_kind:enum(filing_contact,registered,mailing,unknown)`, `observed_at:instant`, `evidence_id:id` | A legal entity can operate multiple sites and a site can host multiple entities. A filing contact address does not create a verified worksite. |
| Posting geography | `posting_id:id`, `posting_revision:int`, `ordinal:int`, `kind:enum(physical_site,advertised_area,remote_eligibility)`, `location_id:id?`, `original_label:text`, `country_code:text?`, `subdivision_code:text?`, `locality:text?`, `postal_code:text?`, `evidence_id:id` | A US-remote ad can have a country eligibility row and no site. Don't geocode an eligibility region as an office. |
| Posting additional fields | `posting_id:id`, `posting_revision:int`, `apply_url:url?`, `department:text?`, `team:text?`, `seniority_label:text?`, `hours_min:decimal?`, `hours_max:decimal?`, `source_updated_at:instant?`, `description_sha256:text?`; wage: `posting_id:id`, `posting_revision:int`, `ordinal:int`, `minimum:decimal?`, `maximum:decimal?`, `currency:text?`, `pay_period:enum(hour,day,week,month,year,project,unknown)`, `pay_kind:text?`, `evidence_id:id` | Posting hours, schedule, engagement and workplace mode are independent. Don't equate inferred seniority with stated seniority. No raw job ad by default. |
| Filing worksite | `filing_id:id`, `source_worksite_key:text`, `address_id:id?`, `location_id:id?`, `source_county:text?`, `employee_count:int?`, `secondary_entity_name:text?`, `wage_from:decimal?`, `wage_to:decimal?`, `wage_unit:text?`, `evidence_id:id` | One filing can have multiple worksites. No corporate site match without evidence. Preserve source-grain wages and worker counts. |
| Filing detail and crosswalk | `filing_id:id`, `source_release_id:id`, `date_received:date?`, `work_begin_on:date?`, `work_end_on:date?`, `filed_soc_title:text?`, `filed_soc_version:text?`, `naics_code:text?`, `full_time_flag:bool?`, `total_worker_positions:int?`, `employer_contact_address_id:id?`, `evidence_id:id`; classification edge: `filing_id:id`, `role_id:id`, `role_revision:int`, `occupation_key:id`, `match_basis:enum(title_exact,alias,duties,soc_only)`, `review:enum(candidate,confirmed,rejected)`, `evidence_id:id` | Source case counts are not hires or approvals. Preserve H-1B, H-1B1 and E-3 separately, coverage and dedup by program/case. |
| Title-to-occupation distribution | `normalized_title:text`, `occupation_key:id`, `role_id:id?`, `start_fy:int`, `end_fy:int`, `program:text`, `distinct_cases:int`, `distinct_resolved_employers:int`, `mappable_cases:int`, `unresolved_cases:int`, `coverage_id:id`, `mapping_version:text` | Share = distinct cases at this code / mappable cases for that title and window; report unresolved separately, not as zero. |

**Worked example (fictional):** Harbor Robotics has a Boston headquarters site and a Lowell testing lab. Each has its own address record. Harbor Robotics Labs LLC operates the Lowell site and is the legal employer on one job ad. Its historical LCA lists a worksite in Lowell and a mailing/contact address in Boston; that does not make the Boston address this ad's worksite. A second ad accepting US-remote applicants has no street address. The first posting's current sponsorship remains unknown if not inspected.

#### Occupations, roles and capability-first exposure

| Record and grain | Exact proposed fields | Key rules |
| --- | --- | --- |
| Occupation detail | `occupation_key:id`, `taxonomy:text`, `taxonomy_version:text`, `occupation_code:text`, `title:text`, `description:text?`, `parent_occupation_key:id?`, `typical_entry_education:text?`, `evidence_id:id` | Unique taxonomy/version/code. SOC and O*NET-SOC not interchangeable. Role associations are evidenced many-to-many. |
| Capability identity and ratings | Identity: `capability_id:id` (Lexicon ID when matched), `kind:enum(knowledge,skill,ability)`, `label:text`, `definition:text?`, `vocabulary:text`, `release:text`, `source_element_id:text?`, `evidence_id:id`; occupation rating: `occupation_key:id`, `capability_id:id`, `release_id:id`, `scale_id:text`, `value:decimal?`, `sample_n:int?`, `standard_error:decimal?`, `lower_ci:decimal?`, `upper_ci:decimal?`, `suppressed:bool?`, `not_relevant:bool?`, `updated_on:date?`, `domain_source:text?`, `evidence_id:id` | Skills, abilities and knowledge stay distinct. Scale values are not exposure scores or time shares. |
| Role capability requirement | `role_id:id`, `role_revision:int`, `capability_id:id`, `importance:enum(core,common,specialized,unknown)`, `proficiency:text?`, `weight:decimal?`, `weight_method_version:text?`, `scope:enum(reviewed_role,derived_from_postings)`, `evidence_id:id` | Occupation baseline can be returned separately. No invented role weights or posting requirements. |
| Task-to-capability mapping | `mapping_id:id`, `work_unit_id:id`, `capability_id:id`, `relation:enum(uses,requires,partial)`, `mapping_version:text`, `review:enum(candidate,confirmed,rejected)`, `rationale:text`, `evidence_id:id` | Explicit linkage; don't turn a generic task mention into a direct measure. |
| Capability exposure observation | `observation_id:id`, `capability_id:id`, `release_id:id`, `metric_id:id`, `source_row_key:text`, `mapping_id:id?`, `basis:enum(direct_capability,reviewed_task_link)`, `context_label:text?`, `value:decimal?`, `unit:text`, `status:enum(observed,unknown,incomparable)`, `as_of:date?`, `evidence_id:id` | Null for unknown/incomparable; zero only when measured. Version and retain original source scope. No merging adoption, exposure and automation metrics. |
| Derived role profile | `role_id:id`, `role_revision:int`, `metric_id:id`, `derivation_version:text`, `observation_ids:id[]`, `covered_capability_count:int`, `required_capability_count:int`, `known_weight_share:decimal?`, `derived_value:decimal?`, `method_note:text`, `computed_at:instant` | Show capability evidence and coverage first. If weights, mapping or comparable metrics are missing, no overall score. Occupation benchmarks are contextual only. Company workforce exposure is an independent dated aggregate or published firm signal, not a per-role measurement. |

**Worked example (fictional):** Software Developers → Backend Developer → Harbor's individual backend posting. Backend Developer requires SQL query writing and judgment about safe data migrations. A reviewed task mapping can provide evidence about AI drafting SQL. It does not establish that AI can authorize a migration. Show the first item with its measurement link and the second as unknown; don't copy down an occupation score.

#### Education, courses and capability evidence

| Record and grain | Exact proposed fields | Key rules |
| --- | --- | --- |
| Institution and college | Institution: `institution_id:id`, `name:text`, `country_code:text`, `ipeds_unitid:text?`, `catalog_url:url?`, `evidence_id:id`; college: `college_id:id`, `institution_id:id`, `name:text`, `catalog_url:url?`, `evidence_id:id` | One institution may have many colleges. IPEDS UnitID is not a college ID. |
| Degree program and concentration | Program: `program_id:id`, `institution_id:id`, `catalog_program_code:text?`, `catalog_version:text`, `title:text`, `award_level:text`, `cip_version:text?`, `cip_code:text?`, `status:enum(active,retired,unknown)`, `evidence_id:id`; college link: `program_id:id`, `college_id:id`, `relationship:enum(offers,co_offers)`, `evidence_id:id`; concentration: `concentration_id:id`, `program_id:id`, `title:text`, `evidence_id:id` | Verify current offering in catalog. A completion count is not a catalog record. |
| Education/career pathway | `path_id:id`, `program_id:id`, `concentration_id:id?`, `occupation_key:id?`, `role_id:id?`, `relationship:enum(potential_preparation,catalog_stated_path,verified_outcome)`, `method_version:text`, `evidence_id:id` | At least one destination, many-to-many. CIP–SOC is a potential path, not a hiring prerequisite or outcome. |
| Subject and course | Subject: `subject_id:id`, `institution_id:id?`, `label:text`, `evidence_id:id`; course: `course_id:id`, `institution_id:id`, `course_code:text`, `catalog_version:text`, `title:text`, `description:text?`, `credits_min:decimal?`, `credits_max:decimal?`, `prerequisites_text:text?`, `evidence_id:id`; subject link: `subject_id:id`, `course_id:id`, `evidence_id:id` | Subject → catalog course → actual term section. Cross-listed courses require explicit aliases or links. |
| Section and syllabus | Section: `section_id:id`, `course_id:id`, `term_code:text`, `section_code:text`, `crn:text?`, `campus:text?`, `delivery_mode:text?`, `instructor_display:text?`, `evidence_id:id`; syllabus: `syllabus_id:id`, `section_id:id`, `revision:text`, `public_url:url?`, `content_sha256:text?`, `access:enum(public,restricted,missing)`, `observed_at:instant`, `evidence_id:id` | CRN only scoped to institution and term; no private syllabus paths in served output. Multiple syllabus revisions can exist. |
| Course capability claim | `mapping_id:id`, `course_id:id`, `syllabus_id:id?`, `capability_id:id`, `relationship:enum(mentioned,taught,assessed)`, `locator:text`, `review:enum(candidate,confirmed,rejected)`, `evidence_id:id` | A specific syllabus is evidence for that section, not all sections; assessment design isn't student mastery. |

**Worked example (fictional):** North Harbor Engineering offers an MS Robotics program. Its Mobile Robotics catalog course has a Fall section whose syllabus assesses sensor fusion in a lab. That makes the course a lead for a candidate lacking documented sensor-fusion evidence, not proof that the candidate already has it.

#### Evidence and coverage used across the map

| Record | Exact proposed fields |
| --- | --- |
| Dataset release | `release_id:id`, `provider:text`, `dataset_key:text`, `version:text`, `released_on:date?`, `retrieved_at:instant`, `source_url:url`, `checksum_sha256:text?`, `rights_status:enum(cleared,restricted,unreviewed)`, `permitted_fields:text[]`, `transformation_version:text?` |
| Assertion/evidence | `evidence_id:id`, `release_id:id?`, `source_url:url?`, `source_record_key:text?`, `locator:text`, `observed_at:instant`, `valid_from:date?`, `valid_until:date?`, `assertion_basis:enum(source_stated,verified,inferred)`, `review_status:enum(unreviewed,confirmed,rejected)`, `reviewed_at:instant?`, `visibility:enum(serve,internal)` |
| Coverage | `coverage_id:id`, `release_id:id`, `population:text`, `geographies:text[]`, `window_start:date?`, `window_end:date?`, `checked_at:instant`, `status:enum(complete,partial,unavailable,not_checked)`, `seen_count:int?`, `expected_count:int?`, `missingness_note:text?`, `evidence_id:id` |

**Release rule:** allowlist fields by source and projection. A linkable fact is not permission to republish its raw source. Never put personal trackers, private syllabi, licensed financial rows, or personal résumés in the hosted database.

See [private workspace fields](../prototype/jobs-schema/data-dictionary/private-workspace.md) for résumé, targets and comparisons.

---

<!-- source: prototype/jobs-schema/data-dictionary/source-crosswalk.md -->
### Jobs Map source-to-field crosswalk

Scope: jobs, employers, occupations and skills, education, sponsorship, and exposure. Start with the [HAI Research dataset catalog](https://github.com/nikbearbrown/hai-research/tree/main/datasets). This is a field audit, not a release authorization or inventory of unrelated HAI studies. **Header/schema checked** means the named file shape was read here. **Codebook checked** means the publisher's source documentation was inspected, not that every data row was checked. **Catalogued** means the exact version/headers or availability still need verification. Do not silently promote catalogued sources to production.

| Source, anchor and check | Source fields | Destination and limits |
| --- | --- | --- |
| [AI Jobs companies and boards](https://github.com/nikbearbrown/ai-jobs/tree/584f2c8640d2e5b603b4ca9db2947c759d6826be/data/companies), headers checked | companies: `company_id,name,sector,segment,hints,slug_candidates,source_file`; boards: `company_id,name,sector,provider,slug,postings_on_probe_day,verification,board_name` | Stable org and board lookup, type/industry candidates only. Source list has no physical-address fields. Candidate slug needs validation. Probe-day counts are not current counts. |
| [AI Jobs collector schema](https://github.com/nikbearbrown/ai-jobs/blob/584f2c8640d2e5b603b4ca9db2947c759d6826be/schema/job.schema.json), schema checked | `schema_version,id,provider,board,source_id,company,company_id,title,url,apply_url,locations,country_codes,workplace,department,team,employment_type,posted_at,updated_at,compensation,description_sha256,inferred,first_seen,last_seen,status,provenance` | Identity from provider/board/source_id; ad revisions for title/dates and terms; observations for seen/status. Exact ad access and a source check are distinct. `apply_url`, team, department, pay and hash have target fields but no dedicated current SQL columns. Location labels do not establish employer sites. |
| [AI Jobs Map crosswalk](https://github.com/nikbearbrown/ai-jobs-map/blob/main/pipeline/ai_jobs_map/schemas/crosswalk.schema.json) and [firm schema](https://github.com/nikbearbrown/ai-jobs-map/blob/main/pipeline/ai_jobs_map/schemas/firm.schema.json), schema checked | `firm_id,source_id,source_key,source_name,source_address,match_method,confidence,status,relationship,reviewed_on`; firm records distinguish measured/not_measured with provenance | `legal_employers` and entity links; raw address is observations/matching evidence until classified. Don't treat parent or affiliate matches as same legal entity. Firm/workforce record is not a site record. |
| [Jobs-data reference](https://www.onetcenter.org/db_releases.html), O*NET 30.2 headers and local detailed SOC export checked | Alternate Titles: `O*NET-SOC Code,Alternate Title,Short Title,Source(s)`; Reported Titles: `O*NET-SOC Code,Reported Job Title,Shown in My Next Move`; project SOC export: `detailed_soc,detailed_occupation,broad_soc,broad_occupation` | Occupation hierarchy and versioned title evidence. Candidate role aliases and role↔occupation links require review. Preserve source title history; do not assume alternate title is a unique role. |
| [Work Lexicon](https://github.com/nikbearbrown/irreducibly-human-work-lexicon/blob/main/schemas/entry.schema.json) and [O*NET skills exports](https://github.com/nikbearbrown/irreducibly-human-work-lexicon/tree/main/onet-skills), entries schema and ability/skill/knowledge CSV headers checked | Lexicon `id,former_ids,key,preferred_name,kind,identifiers,definition,variants,relations,status,provenance`; rating CSVs: `soc_code,element_id,element_name,category,subcategory,scale_id,data_value,n,standard_error,lower_ci,upper_ci,recommend_suppress,not_relevant,date_updated,domain_source` | Capability ID and kind plus separate occupation ratings with source scale and uncertainty. Role requirements need role evidence. Category/subcategory should remain on concept source record or a versioned taxonomy mapping. No automatic label-only join. |
| [Shape of Work source manifest](https://github.com/nikbearbrown/a-new-shape-for-work/blob/main/research-data/SOURCE-MANIFEST.json), manifest and output headers checked | Anthropic task file (pinned `4e5f69f…`): `task,penetration`; project profiles: `onet_soc,occupation,weighting_model,phase,activity_share,ai_penetration_weighted_share,task_count,unmatched_task_penetration_count` | Lexical task match or separately reviewed ID/source bridge → task observation. No source task ID in the penetration file; do not imply otherwise. Occupation profiles retain method/phase and unmatched counts. Role capability mapping is separate. Manifest records O*NET 31.0 input; not the same release as Lexicon 30.2. |
| [Microsoft Working with AI](https://www.microsoft.com/en-us/research/publication/working-with-ai-measuring-the-occupational-implications-of-generative-ai/), pinned v1.1 headers and CC BY checked in [source audit](data-analysis/README.md) | Work-activity and occupation applicability; keep user-side and AI-side measures separate | Keep user goals and AI actions, applicability and Anthropic penetration as separate constructs. No role scores or conversion without documented method. |
| [DOL FY2026 LCA disclosure and worksites layouts](https://www.dol.gov/agencies/eta/foreign-labor/performance), codebook checked | Case: `CASE_NUMBER,CASE_STATUS,RECEIVED_DATE,DECISION_DATE,VISA_CLASS,JOB_TITLE,SOC_CODE,SOC_TITLE,FULL_TIME_POSITION,BEGIN_DATE,END_DATE,TOTAL_WORKER_POSITIONS,EMPLOYER_NAME,EMPLOYER_ADDRESS1,EMPLOYER_ADDRESS2,EMPLOYER_CITY,EMPLOYER_STATE,EMPLOYER_POSTAL_CODE,EMPLOYER_COUNTRY,EMPLOYER_PROVINCE,NAICS_CODE`. First worksite in the main row and additional-worksite rows in the separate FY2026 layout: `CASE_NUMBER,WORKSITE_ADDRESS1,WORKSITE_ADDRESS2,WORKSITE_CITY,WORKSITE_COUNTY,WORKSITE_STATE,WORKSITE_POSTAL_CODE`. Reconcile additional rows against `TOTAL_WORKSITE_LOCATIONS`; version optional fields by quarter/year. | Case → filing; employer address → filing contact; worksite rows → multiple locations for the same filing, with row locator; classify independently. Form FEIN is not assumed available in public extracts; only use permitted identifier namespaces. Keep secondary entity, wages and worker counts scoped to their source rows; no contact-person PII. |
| [USCIS H-1B Employer Data Hub](https://www.uscis.gov/tools/reports-and-studies/h-1b-employer-data-hub), catalogued | Employer name, geography/ZIP, tax ID suffix where released, fiscal year, NAICS, initial/continuing approvals/denials; verify exact headings on chosen download | `uscis_employer_year_counts`, not a filing or an occupation/role link. Suffix isn't a unique employer ID. |
| [SEC Form D](https://www.sec.gov/files/Form_D.pdf#page=4), codebook checked | Issuer row keyed by `ACCESSIONNUMBER,ISSUER_SEQ_KEY`; issuer name/CIK and address components such as `STREET1,STREET2,CITY,STATEORCOUNTRY,ZIPCODE`; offering separate | Company/entity identifier + issuer address observation. Offering totals are not revenue, cash balance or confirmed startup classification. No automatic link to a posting or office type. |
| [Reallocation Engine data index](https://github.com/nikbearbrown/the-reallocation-engine/blob/main/DATA.md), catalogued | SEC filings, organization lists, prevailing-wage/area references, SOC and employer evidence; exact collector projections and pinned releases to check | Role, organization, geography, historical filing context. Don't serve private trackers, course submissions or sample personal rows. |
| [SEC EDGAR APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces), [IRS exempt organizations](https://www.irs.gov/charities-non-profits/exempt-organizations-business-master-file-extract-eo-bmf), catalogued | CIK/company submissions, business vs mailing address and source financial facts; IRS exempt org identifiers/addresses; SEC Form C and startup directories also candidates | Identity and address evidence only after source-specific scope check. An IRS address need not be an operational site. Official domain, duplicate/successor evidence and permissions must be verified. |
| [IPEDS Completions](https://nces.ed.gov/ipeds/datacenter/DataFiles.aspx?gotoReportId=7&rtid=1&year=2024) and [CIP–SOC](https://nces.ed.gov/ipeds/cipcode/post3.aspx?y=56), publisher documentation checked; file headers/selected release pending | Institution ID, CIP field, award level, reporting period and aggregate completions; versioned CIP↔SOC fields | Education-to-career exploration context. Actual college/program, concentration, prerequisite and available section come from dated institution catalogs, not IPEDS counts or CIP–SOC. |
| [Human Share course corpus](https://github.com/nikbearbrown/the-human-share/blob/main/data/manifest.yaml), local TSV header checked | `unit_id,kind,course,section,crn,title,evidence,text_id,source_url,source_version,local_path,note` | Course/section/syllabus evidence and missingness. `local_path` and restricted documents stay internal. Capability mappings require explicit passage/assessment review. |
| [AI Jobs course index](https://github.com/nikbearbrown/ai-jobs/blob/584f2c8640d2e5b603b4ca9db2947c759d6826be/data/courses.json), JSON top-level checked | `source,clusters,courses,foundation_courses_not_listed_on_page` plus explanatory `_comment` | Catalog leads only, not live sections, completed coursework or institution-wide coverage. |
| Historical [LinkedIn snapshot](https://www.kaggle.com/datasets/asaniczka/1-3m-linkedin-jobs-and-skills-2024), [analyst corpus](https://www.kaggle.com/datasets/lukebarousse/data-analyst-job-postings-google-search), and seven-facet/First Rung samples, catalogued | Dated posting content, coded work/skill signals or contextual labor research; raw release headers and redistribution scope not inspected | Keep historical role-demand profiles separate from live job postings and specific requirements. No raw ad copy from any corpus on the hosted MCP without clearance. |
| Published firm exposure / [WRDS and macro research](https://github.com/nikbearbrown/treating-ai-as-a-macro-shock/blob/main/docs/DATA.md), catalogued | GVKEY and related identifiers in their own namespace, method/date estimate; licensed firm financials and linked securities in separate research storage | Company-level context only if approved; no licensed source rows or unverified organization joins. Public SEC financial facts and licensed company financial extracts are different sources. |

Open items before ingestion: pin and audit the precise SEC Form C, IRS, startup directory, IPEDS completions and CIP–SOC extracts; compare actual DOL/USCIS quarter headers and archival gaps; inspect the approved Microsoft and firm exposure releases; verify local syllabus and historical ad rights; record source-to-target transformations and thresholds before resolving sites or publishing derived data.

---

<!-- source: prototype/jobs-schema/data-dictionary/private-workspace.md -->
### Private workspace dictionary: résumé evidence, career targets, gap analysis

The [AI Jobs companion](https://github.com/nikbearbrown/ai-jobs/blob/584f2c8640d2e5b603b4ca9db2947c759d6826be/docs/career-evidence.md) owns the private side. The MCP returns approved occupations, roles, exact postings, public requirement groups, and course/capability evidence. It does not accept or store a user's documents, identity, saved target collection, personal postings, profile or gap report. A client may choose to query a public role/occupation/posting ID or generic filters; that is not an upload of the person's saved target record. Do not attach private profile context to lookup requests, analytics, tool logs or exports. A hosted assistant/runtime may have its own separate data handling; keep comparisons on the machine when a local-only boundary is required.

#### Current implemented JSON (v1)

These are the keys validated or emitted by [aijobs/career.py](https://github.com/nikbearbrown/ai-jobs/blob/584f2c8640d2e5b603b4ca9db2947c759d6826be/aijobs/career.py). This is a Python validator, not a JSON Schema file. Unknown extra keys are not rejected by v1; do not use v1 validation as proof that a payload is safe to send.

| Object | Fields and types | Semantics |
| --- | --- | --- |
| Profile | `schema_version:int=1`, `sources:Source[1..]`, `claims:Claim[]` | User-owned source of truth for tailored résumé views. |
| Source | `id:string`, `basis:enum(cv,owner_attestation,project_artifact,issuer_record,third_party)`, `reference:string` | Unique ID within profile; reference may be private. |
| Claim | `id:string`, `kind:enum(knowledge,skill,ability,experience,education,credential)`, `key:string`, `fact:string`, `review:enum(pending,confirmed,rejected)`, `documented_months:int?`, `evidence:Evidence[1..]` | Unique claim ID; months only for experience. `role` is shown in the sample but not enforced. Confirmation isn't independent proof. |
| Evidence | `source_id:string`, `locator:string` | Must resolve to a profile source. |
| Job requirements input | `schema_version:int=1`, `source_url:https-url`, `checked_at:string`, `requirements:Requirement[]` | Public inputs only. Date format not enforced in v1. |
| Requirement | `id:string`, `kind` (same enum as claim), `key:string`, `text:string`, `scope:enum(posting_stated,company_pattern,occupation_context,inferred)`, `level:enum(required,preferred,not_specified)`, `locator:string`, `min_months:int?` | Unique ID; months only for experience. `alternatives` is explicitly rejected for manual review. |
| Gap output | `source_url:string`, `checked_at:string`, `results:Result[]`, `note:string` | Computed locally; not uploaded. |
| Result | `id:string`, `requirement:string`, `level`, `scope`, `locator:string`, `status:enum(documented_match,needs_duration_evidence,unreviewed_evidence,not_documented,context_only)`, `claim_ids:string[]` | Exact normalized kind/key comparison only. `not_documented` means no reviewed evidence in the profile, not that someone lacks the skill. |
| Selected facts | `facts:Claim[]`, `target:https-url`, `note:string` | Curated candidate facts, not new claims. Share only an owner-approved résumé. |

#### Proposed structured links (design, not v1 runtime)

IDs are internal stable strings unless marked public. `?` = optional/null. Arrays can be empty unless specified. Each saved result points to immutable profile and reference versions.

| Record and grain | Fields |
| --- | --- |
| Profile revision | `profile_id:id`, `profile_revision:int`, `schema_version:int`, `owner_label:text?`, `updated_at:instant`, `source_ids:id[]`, `activity_ids:id[]`, `claim_ids:id[]` |
| History activity | `activity_id:id`, `profile_id:id`, `kind:enum(employment,project,education,volunteering,other)`, `title:text`, `organization_label:text?`, `start:text?`, `end:text?`, `date_precision:enum(day,month,year,unknown)`, `ongoing:bool?`, `evidence_ids:id[]` |
| Claim normalization | `claim_id:id`, `activity_id:id?`, `kind:enum(knowledge,skill,ability,experience,education,credential)`, `public_capability_id:id?`, `vocabulary_release:text?`, `original_key:text`, `mapping_status:enum(unmapped,candidate,confirmed,rejected)`, `fact:text`, `documented_months:int?`, `review_status:enum(pending,confirmed,rejected)`, `evidence_ids:id[]` |
| Desired target | `target_id:id`, `kind:enum(occupation,role,posting)`, `occupation_key:id?` (public, versioned), `role_id:id?` (public), `role_revision:int?`, `posting_id:id?` (public), `posting_revision:int?`, `label:text`, `priority:int?`, `state:enum(exploring,active,paused,archived)`, `goal_date:date?`, `preferences_id:id?`, `notes:text?`, `created_at:instant`, `updated_at:instant` |
| Search preferences | `preferences_id:id`, `regions:text[]`, `workplace_modes:text[]`, `schedules:text[]`, `engagement_types:text[]`, `organization_types:text[]`, `sponsorship_filter:enum(any,explicit,history_only,unknown_ok)?`, `college_id:id?` (public) |
| Personal posting | `saved_posting_id:id`, `target_ids:id[]`, `posting_id:id?` (public), `posting_revision:int?`, `canonical_url:url`, `title:text`, `saved_at:instant`, `last_checked_at:instant?`, `application_status:enum(watching,applied,interview,offer,rejected,withdrawn,archived)`, `private_notes:text?` |
| Cached public comparison reference | `snapshot_id:id`, `subject_kind:enum(occupation,role,posting)`, `public_subject_id:id`, `public_subject_revision:text`, `retrieved_at:instant`, `coverage_status:enum(complete,partial,unavailable,unknown)`, `requirement_group_ids:id[]`, `source_evidence_ids:id[]` |
| Gap run | `gap_run_id:id`, `profile_id:id`, `profile_revision:int`, `target_id:id`, `snapshot_id:id`, `method_version:text`, `generated_at:instant`, `result_ids:id[]` |
| Gap line | `result_id:id`, `gap_run_id:id`, `requirement_group_id:id`, `requirement_item_id:id?`, `priority:enum(required,preferred,unknown)`, `logic:enum(all_of,any_of)`, `scope:enum(occupation_baseline,role_profile,posting_stated,company_pattern,inferred)`, `status:enum(documented,needs_review,needs_duration_evidence,not_documented,alternative_satisfied,context_only,source_unavailable)`, `claim_ids:id[]`, `rationale:text`, `course_option_ids:id[]` |
| Learning option | `option_id:id`, `result_id:id`, `course_id:id` (public), `section_id:id?` (public), `capability_id:id` (public), `coverage:enum(mentioned,taught,assessed)`, `source_evidence_id:id`, `next_evidence_to_collect:text?` |

The primary ID for a target depends on its kind; other public IDs may be saved as context, not substituted. A target can have many cached snapshots and gap runs. A requirement may be supported by many claims and vice versa. Evaluate `any_of` groups as groups; if one option is supported, do not count the unchosen option as a gap. Do not sum overlapping work experience or infer proficiency just from course enrollment. Compare occupational baselines and role profiles as preparation guidance, not as active posting requirements. Keep intended next evidence separate from factual current claims.

##### Worked example (fictional)

1. A person saves `target-robotics` (Robotics Engineers) and `target-controls` (Robotics Controls Engineer) as distinct local targets.
2. Their résumé is normalized to claim `claim-python-lab`: wrote Python to analyze robot sensor logs. The claim cites the user's local lab repository and is marked confirmed by the owner. It doesn't claim production C++.
3. The assistant fetches the public role record and requirement context by its public ID. It compares the local claim to the known expectations: Python is **documented**; production C++ is **not documented**; the occupation-level profile is separate context.
4. A course syllabus that assesses C++ control loops is a **learning option** with a syllabus locator, not a new résumé claim. The gap run and résumé stay local; only public lookup criteria crossed the service boundary.

**Build order:** preserve v1. Add a strict local target/snapshot schema and reject private keys at the MCP boundary before wiring richer comparisons. Then add versioned capability mappings and requirement group evaluation. Run synthetic tests for partial results, alternatives, unknowns and outbound data leakage.

[See the abridged fictional JSON](../prototype/jobs-schema/data-dictionary/examples/private-workspace-abridged.json) for the ID joins. This teaching example intentionally omits optional and operational metadata and is not a validated runtime input.

---

<!-- source: prototype/jobs-schema/data-dictionary/examples/private-workspace-abridged.json -->
### private-workspace-abridged.json

```json
{
  "schema_version": "career-workspace-draft-1",
  "profile": {
    "profile_id": "profile-demo",
    "profile_revision": 1,
    "claim_ids": [
      "claim-python-lab"
    ]
  },
  "claims": [
    {
      "claim_id": "claim-python-lab",
      "kind": "skill",
      "public_capability_id": "demo:python",
      "fact": "Wrote Python to analyze robot sensor logs.",
      "review_status": "confirmed",
      "evidence_ids": [
        "private:lab-readme"
      ]
    }
  ],
  "targets": [
    {
      "target_id": "target-robotics",
      "kind": "occupation",
      "occupation_key": "demo:robotics-engineers",
      "label": "Robotics Engineers",
      "state": "exploring"
    },
    {
      "target_id": "target-controls",
      "kind": "role",
      "role_id": "demo:robotics-controls-engineer",
      "role_revision": 1,
      "label": "Robotics Controls Engineer",
      "state": "active"
    }
  ],
  "public_snapshot": {
    "snapshot_id": "snapshot-controls-1",
    "subject_kind": "role",
    "public_subject_id": "demo:robotics-controls-engineer",
    "public_subject_revision": "1",
    "coverage_status": "partial",
    "requirement_group_ids": [
      "role-python",
      "role-realtime-cpp"
    ]
  },
  "gap_run": {
    "gap_run_id": "gap-1",
    "profile_id": "profile-demo",
    "profile_revision": 1,
    "target_id": "target-controls",
    "snapshot_id": "snapshot-controls-1",
    "method_version": "illustrative-only",
    "result_ids": [
      "gap-python",
      "gap-cpp"
    ]
  },
  "gap_lines": [
    {
      "result_id": "gap-python",
      "gap_run_id": "gap-1",
      "requirement_group_id": "role-python",
      "priority": "required",
      "logic": "all_of",
      "scope": "role_profile",
      "status": "documented",
      "claim_ids": [
        "claim-python-lab"
      ],
      "rationale": "The lab demonstrates Python for analyzing sensor logs.",
      "course_option_ids": []
    },
    {
      "result_id": "gap-cpp",
      "gap_run_id": "gap-1",
      "requirement_group_id": "role-realtime-cpp",
      "priority": "required",
      "logic": "all_of",
      "scope": "role_profile",
      "status": "not_documented",
      "claim_ids": [],
      "rationale": "No claim demonstrates real-time C++ work; this is a preparation gap, not a hiring decision.",
      "course_option_ids": [
        "learn-cpp-1"
      ]
    }
  ],
  "learning_options": [
    {
      "option_id": "learn-cpp-1",
      "result_id": "gap-cpp",
      "course_id": "demo:controls-lab",
      "capability_id": "demo:realtime-cpp",
      "coverage": "assessed",
      "source_evidence_id": "demo:syllabus-motor-lab",
      "next_evidence_to_collect": "A timed control-loop artifact and test log."
    }
  ]
}
```

---

## Prior trial and current review gates

<!-- source: prototype/data-model/README.md -->
### Jobs MCP: Database Designer trial

**Decision:** Companies, roles and postings are different records. Serve those three surfaces first; attach AI measures at the level they actually describe. This is a SQLite prototype and source audit, not a D1 migration.

| What the user asks | Record and evidence | What is not inferred |
| --- | --- | --- |
| What does the company do? Is it a startup, nonprofit, or established company? | Company profile plus dated, sourced facts for industry, activities, organization type, stage, size, location and careers links. Keep the legal entity distinct from a brand, parent or directory entry. Prefer the existing [Jobs Map firm and crosswalk schemas](https://github.com/nikbearbrown/ai-jobs-map/tree/cbccde3c928139ef6f71f939bffc60e6b6d9fd61/pipeline/ai_jobs_map/schemas) at the API boundary. | A careers route is not a vacancy. Do not match legal employers by name alone. |
| What are its financials? | Observations by verified legal entity, metric, period, unit and filing source. Use issuer filings for reported revenue, profit and similar facts; keep startup funding/award events separate, and distinguish an offering amount from capital raised. | No private financials, no substitution of parent revenue for a subsidiary, no treating unreported figures as zero. No financial observations loaded. |
| What is this role called and what does it involve? | Separate the curated title family from canonical occupations. Preserve the original title, versioned aliases/synonyms and candidate mappings, and O*NET knowledge, skills and abilities by code/version/scale. Use an explicitly reviewed mapping for occupation context. | “Data Analyst” returned eight candidate occupations in O*NET 31.0. No candidate was auto-selected. The Jobs Map `soc-title-v1` implementation has exact and suffix matches and an optional filing-title dictionary: preserve the actual match method. Do not treat a suffix or ambiguous alias as verified. |
| What does this exact opening require? Does it mention AI? | Keep posting revision, requirements and AI-related hiring signals with a source locator (e.g., builds AI, integrates AI, uses AI tools). Preserve full-time/part-time/contract separate from workplace mode. Preserve required/preferred and alternatives. | A description hash cannot supply a requirement. Do not fill posting requirements from the occupation profile. The companion consumes [its existing lead contract](https://github.com/nikbearbrown/ai-jobs/blob/085e7544b933883b599e4ed2210273f6a4ae3e96/docs/examples/lead.json); the private CV does not enter this database. |
| How exposed is a role or company to AI? | Role context: measured/model-derived task or phase exposures linked to a versioned occupation, separate from KBAs and posting facts. Company: company disclosures/direct evidence, a hiring-signal proxy from scored postings, or an occupational-mix model using an explicitly sourced workforce mix. Keep these separate. | Exposure is not displacement risk, a probability, or actual adoption. A company hiring proxy is not its workforce mix. Every aggregate needs a method, window, numerator, denominator and coverage. If unavailable, use the Jobs Map `not_measured` contract. |

#### What the trial actually checked

- [Canonical posting schema](https://github.com/nikbearbrown/ai-jobs/blob/085e7544b933883b599e4ed2210273f6a4ae3e96/schema/job.schema.json): posting identity, row fields, arrangements, locations and board reads. The saved November 22 canonical collector file is local and untracked; GitHub's [December 8 summary](https://github.com/nikbearbrown/ai-jobs/blob/085e7544b933883b599e4ed2210273f6a4ae3e96/data/jobs/2026-12-08/summary.json) reports 84,445 open and 710/714 successful reads but is **not** the posting-level file used in this trial.
- November 22 trial: 154,653 tracked posting records; 85,463 tagged open by the collector (exact agreement with its published summary), of which 84,660 were actually observed open on a successful read that day and 803 were unverified by the trial. Exact Data Engineer title: 39 collector-open; broader family: 484. 60,308 collector-open rows had no family; 5,867 had multiple locations. These are posting counts, not vacancy estimates.
- 2,574 company seed rows, 158 startup-directory rows kept separate (no shared identity claim); 27 title families and 1,609 curated titles. 199,784 O*NET 31.0 knowledge/skill/ability ratings after honoring source suppression/not-relevant flags. [Shape of Work](https://github.com/nikbearbrown/a-new-shape-for-work/tree/89e8228d89c0069a65c547fbb2e445482ab9264d/research-data) joined by O*NET version + code: 16,398 exposure rows for 911 occupations, 910 with at least one imported KBA score. The weighting-model and phase grain must not be summed blindly. Older penetration treatment can contribute zero for unmatched tasks; preserve the unmatched-task count and do not interpret that as verified zero exposure.
- Company AI: [Jobs Map's existing method](https://github.com/nikbearbrown/ai-jobs-map/blob/cbccde3c928139ef6f71f939bffc60e6b6d9fd61/pipeline/ai_jobs_map/build.py) already computes builds/integrates/uses from scored posting text and keeps unmeasured firms separate. Reuse the design; no company scores were loaded or claimed from the hash-only collector snapshot. No exact requirements, financials or case-level filings were imported.
- Historical sponsorship belongs in its own serviceable evidence layer using reviewed employer identity and actual preserved case fields. Do not upgrade undocumented historical aggregates to case-level LCA records. The [Jobs Map configuration](https://github.com/nikbearbrown/ai-jobs-map/blob/cbccde3c928139ef6f71f939bffc60e6b6d9fd61/pipeline/ai_jobs_map/config/config.json) records FY2026 Q1 and Q2 as missing. No posting-level sponsor assertions based on history.

#### Rerun and ship gate

Run `python3 prototype/data-model/trial.py --help` for paths to pinned checkouts, the local canonical postings file, the matching boards day, the [O*NET 31.0 archive](https://www.onetcenter.org/dl_files/database/db_31_0_text.zip) and O*NET 30.2 Alternate Titles reference. It emits counts only; no database bytes or raw rows are written by the trial. See [aggregate results](../prototype/data-model/trial-results-2026-11-22.json).

Before serving: verify data rights; export an allowlisted projection from the collector's private working state (not the public summary); verify source/day parity and employer IDs; cap and benchmark actual Cloudflare D1 rows read. Start company AI with a permission-cleared Jobs Map snapshot and visible text coverage. Add measured or not-measured company sections, and validate a narrow approved financial slice using reviewed legal-entity IDs. Do not publish source data, run live scraping, or deploy as part of this trial.

The historical result JSON uses the name `role_exposure` for 16,398 occupation × weighting-model × phase rows. Do not interpret it as role-level data; see the [source audit](data-analysis/README.md).

---

<!-- source: prototype/data-model/trial-results-2026-11-22.json -->
### trial-results-2026-11-22.json

```json
{
  "counts": {
    "board_checks": 718,
    "companies": 2574,
    "company_ai_observations": 0,
    "data_analyst_alias_30_2_candidate_socs": 9,
    "data_analyst_alias_31_candidate_socs": 8,
    "directory_companies": 158,
    "exposure_occupations": 911,
    "exposure_occupations_with_ksa": 910,
    "family_unassigned_open": 60308,
    "financial_observations": 0,
    "loaded": 154653,
    "observed_open": 84660,
    "occupation_knowledge_skill_ability_ratings": 199784,
    "onet_suppressed_or_not_relevant": 18616,
    "open_exact_data_engineer": 39,
    "open_family_data_engineering": 484,
    "open_multilocation": 5867,
    "open_source": 85463,
    "open_unverified": 803,
    "posting_requirements": 0,
    "role_exposure": 16398,
    "role_families": 27,
    "summary_open": 85463,
    "taxonomy_titles": 1609
  },
  "date": "2026-11-22",
  "revisions": {
    "a-new-shape-for-work": "89e8228d89c0069a65c547fbb2e445482ab9264d",
    "ai-jobs": "085e7544b933883b599e4ed2210273f6a4ae3e96",
    "startup-jobs": "10277b848a951c7cf48cac1508a5b7435bfffdab"
  },
  "sqlite": "3.53.2"
}
```

---

<!-- source: docs/review-findings.md -->
### Review findings and production gates

The reviews evaluated the earlier posting-search design. Its deployment, privacy and source-integrity findings carry forward, but the [first pilot now centers on organization discovery](product-priorities.md). See the [archived posting-search contract](historical/posting-search-pilot.md) for the tool names the reviewers saw.

Evidence sources: independent reviews of Jobs MCP `264dc99` and AI Jobs `584f2c8`/ `329fbcf`; see the reviewed repo files and exact test boundaries below. One attachment repeated the same full review and is not counted twice. Another review could read the public companion but not the private MCP repo: its access verdict is not an independent assessment of the MCP SQL. This records decisions and issues, not agreement to implement outside recommendations.

| Priority | Confirmed issue or review finding | Decision and acceptance test |
| --- | --- | --- |
| P0 · Requirement interoperability | [SQL groups](../prototype/jobs-schema/schema.sql) have `any_of/all_of`, tool/other kinds, unknown priority and scoped durations; [local v1 comparator](https://github.com/nikbearbrown/ai-jobs/blob/584f2c8640d2e5b603b4ca9db2947c759d6826be/aijobs/career.py) accepts flat lists only. Confirmed locally: an alternatives field aborts the complete report, and a preferred item preceding a required item remains first in `compare()`. The existing [tool contract](tool-contracts.md) does not return a requirement group on `get_job`. | Design a versioned, grouped public-to-local contract and rights-cleared proof of requirement extraction. A synthetic degree-or-24-months requirement must pass without listing the degree as unfulfilled when reviewed experience meets the other branch. Test scope, explicit skill durations/units, required-first order, and evidence adequacy. |
| P0 · Query privacy | Public role, school, posting and geography filters are visible to the service while evaluating a query; a history of those values can recreate parts of a person's saved list. There is no endpoint or telemetry in the checked prototype. | Closed input schemas; allowed response fields; no raw lookup arguments or durable identity alongside telemetry; short retention with tests across every sink. Confirm synthetic requests with extra profile fields are rejected and test IDs never appear in logs, exports or traces. |
| P0 · Filing and entity/location semantics | The review found that the prototype's current ad/employer links do not establish a dated board-company/legal-employer relationship, and worksite, city and remote are insufficiently typed. The [FY2026 Q4 DOL primary codebook](https://www.dol.gov/sites/dolgov/files/ETA/oflc/pdfs/FY26Q4/LCA_Record_Layout_FY2026_Q4.pdf#page=3) confirms a first worksite in the main record. Additional worksites need separate reconciliation. Existing H-1B view does not filter status. | Add purpose-bearing addresses, separate filing/advertised/remote geography, and adjudicated employer/board links (account for shared boards). Preserve denied/withdrawn evidence but never count it as certified history. Check counts with independent fixtures plus the dated Stripe negative control. Don't introduce FEIN collection just because a layout lists the field. |
| P0 if served · Exposure semantics | The legacy role view returns occupation estimates next to role IDs. No capability measurement model is live. Review separately observed that proxy and direct values collide on the same role/metric/date key. | Exclude legacy occupation proxy from the role projection. Use only capability evidence for roles; enforce matching metric/release, evidence path, basis, coverage and null reason. Occupation context stays labeled and separate; never average across alternate SOC matches. |
| P1 · Taxonomy and type integrity | BLS 15-1252 is a detailed occupation beneath 15-1250; distinguish BLS hierarchy from the product's occupation/role/posting levels. O*NET release and taxonomy are distinct, and pre/post-30.3 capabilities need explicit crosswalks. Confirmed in memory that a text revision `v2` can become current in the non-STRICT SQLite prototype. | Add versioned levels/parents and safe cross-release code links; validate normalizations and allowed types in staging and storage. A raw unknown filing code must stay inspectable without being mislabelled or discarded. Numeric revisions, date formats, and bounded metric ranges get dedicated fixtures. |
| P1 · Course evidence and scope | Review observed that v1 can trust a confirmed claim keyed as a skill even when its cited evidence only documents coursework. A role-profile example calls items “required,” which reads like an ad. | Keep evidence basis explicit: course completion differs from an assessed artifact and demonstrated ability. Separate role importance from employer requirements. Do not put coursework-only claims into a tailored résumé as demonstrated skills. |

**Readiness:** continue local prototype work. Do not load a broad live projection or deploy a private/public MCP until the corresponding gates pass. Existing 15 SQLite and 5 local career tests prove the current baseline only. This pass independently reproduced the alternatives abort, preferred-order mismatch and SQLite revision-affinity issue. The reviewer reports additional synthetic cases; no live requests or logs were inspected. Large-data rights, collection coverage and D1 cost remain separate decisions.

---

<!-- source: docs/historical/posting-search-pilot.md -->
### Superseded pilot: posting search

This pilot searches and retrieves individual **job postings**. See the [career exploration data contract](career-exploration.md) for the planned occupation and role data. The legacy `job_id` in this pilot means a posting ID, not a role or occupation ID.

All tools return structured objects and are declared read-only. Tools operate only on the published projection; they never browse a caller-supplied URL. Expose snapshot ID and timestamp so answers can be independently checked.

| Tool | Input | Output |
| --- | --- | --- |
| `list_facets` | None | Snapshot ID, bounded role-family/seniority/work-mode/location choices from the approved snapshot, not guessed by the model. |
| `search_jobs` | Optional normalized role, location, seniority and work mode; page size 1–25 (default 10); optional cursor | Snapshot, compact results, next cursor if any. Default excludes confirmed closed and unverified postings; explicitly requested unverified rows must remain labeled. |
| `get_job` | Stable job ID; optional snapshot ID from search | Structured record with canonical source URL, last observed, last verified (nullable), exact-posting status, and verification method. Distinguish missing job from expired snapshot. |

Use stable ordering by last exact-source verification time and stable job ID. Bind the opaque, validated cursor to snapshot and normalized filter values; reject a mismatched cursor or an unavailable snapshot. Parameterize filters. Distinguish invalid input, missing record, unavailable/limit reached, and successful empty results.

Illustrative result only (not an actual listing):

```json
{
  "snapshot_id": "synthetic-demo",
  "job_id": "demo-219",
  "title": "Data Engineer",
  "employer": "Example Employer",
  "location": "Boston, MA",
  "source_url": "https://example.org/jobs/219",
  "last_observed": "2026-12-06T16:00:00Z",
  "last_verified": null,
  "last_checked": "2026-12-08T16:00:00Z",
  "posting_status": "unverified",
  "verification_method": "exact_url_redirected_to_generic_board"
}
```

An assistant can report “I couldn't verify that exact listing” and point to the source. It cannot call it open, closed, sponsored, or evidence of a hire. In acceptance tests, the default search must omit this row even if an older collection included it.

---

## Prompts for independent review

<!-- source: docs/prompts/claude-code-jobs-data-research.md -->
### Historical research prompt: posting-search design

This prompt records the earlier design. For current scope see [the four product features](product-priorities.md); fresh job listings are collected locally.

Copy the prompt below into Claude Code from the root of the Humanitarians Jobs MCP repository.

---

Research what the **Humanitarians Jobs MCP** should return for real job searches. Work from our data and research, not an imagined API. This is a read-only discovery service with two first-class result types: **companies** and **individual jobs**. **Job classes and categories** organize discovery: a person should be able to start with a broad family, narrow to a category or title, and then see individual openings or companies that hire for that work. The server supplies facts and provenance; the user's AI interprets them. The optional `ai-jobs` companion takes approved company/board leads into a user's own private collection. Do not implement or deploy the server on this research pass.

#### 1. Inventory the data we actually have

Start with [HAI Research](https://github.com/nikbearbrown/hai-research) and its `datasets/` directory. Walk the catalog, follow its references, and record all relevant datasets and every access or coverage gap. Look at the repositories below, including manifests, schemas, sample rows, derived exports, ingestion and verification code. Start small; do not clone or download large or restricted datasets just to inspect them.

- [Jobs Map](https://github.com/nikbearbrown/ai-jobs-map), [ai-jobs](https://github.com/nikbearbrown/ai-jobs), [course-track-jobs](https://github.com/nikbearbrown/course-track-jobs), and [jobs-data](https://github.com/nikbearbrown/jobs-data) if authorized: listings, role/title taxonomies, coverage, canonical IDs and dates.
- [Startup jobs](https://github.com/nikbearbrown/startup-jobs), 80 Days to Stay, the [Reallocation Engine](https://github.com/nikbearbrown/the-reallocation-engine), and linked company/entity datasets: employer discovery, employer types, verified board links, hiring and visa evidence. Check nonprofit, university, government, public company, and other sources if present; don't assume uniform coverage.
- [A New Shape for Work](https://github.com/nikbearbrown/a-new-shape-for-work), [The Junior's Curve](https://github.com/nikbearbrown/the-juniors-curve), and any linked O*NET/SOC, skills, AI exposure, employer-demand, or research datasets. Decide whether each belongs in live search, a linked research context view, or neither. Occupation-level estimates are not evidence about an individual opening or employer.
- For H-1B, locate any already collected public filing data and compare its provenance, dates and gaps to the [DOL foreign labor disclosure index](https://www.dol.gov/agencies/eta/foreign-labor/performance). Check for USCIS petition aggregates and cap-exempt evidence if present, but label them separately. Never substitute one record type for another.

For each source record the exact locator and revision, table/file, unit and key, relevant fields, time and geographic scope, update frequency if observed, coverage, method, omissions, and redistribution status. Label sources as inspected, catalogued only, inaccessible, or missing. Show one permitted example and report counts only when reproduced. Internal access is not release permission; don't copy personal trackers, private rows, scraped job descriptions, or credentials into outputs. Mark unknown redistribution rights as not approved for serving.

#### 2. Build a question bank and map it to the data

Expand the list below into at least 30 realistic questions. For each give the primary result type (company, job list/job detail, or category), exact filters, fields needed, specific evidence sources, likely ambiguities and an honest fallback. Include questions the data cannot answer, examples with ambiguous titles and companies, and startup/nonprofit searches that must not silently fall back to large companies.

1. Which Boston companies have open postings for **Data Engineer** right now?
2. What counts as a **data engineering** job? Show me the broader class, categories, title variants, and related but distinct roles. Let me search exact title, normalized title, or category, and tell me which matched.
3. Show individual openings in that category that are entry-level, full-time, and hybrid. How do you know the work arrangement and level?
4. Show part-time research software roles at universities and nonprofits. Which are hourly, fixed-term, or contract?
5. Find remote contract data work. Does the posting allow applicants in the United States, and is “remote” stated or inferred?
6. Which startups work on health data or education technology, and what do they actually build? Which have relevant openings now versus only a careers board or past postings?
7. Which large companies hire people for this type of role? What does “large” mean here, and how old is the size evidence?
8. Find established private employers, public-sector employers, and nonprofits doing applied AI. Tell me why each company matched rather than just returning its name.
9. Show recent internships, co-ops, and apprenticeships in this category. Can I keep them separate from regular full-time offers?
10. Which employers have H-1B filing history for this **specific title or kind of work**, not just any H-1B history? Show the filing title, occupation, dates, scope and how you linked it.
11. Which individual positions explicitly say they offer sponsorship, explicitly do not, are conditional, or say nothing? Can I filter for full-time sponsored work without including employers that only have historical filings?
12. Which employers have both a current opening and same-role historical H-1B evidence? Can you show the posting statement separately even if it contradicts the history?
13. A parent company has filings but the job is with its subsidiary. Do we have a defensible match to the actual legal employer?
14. The job says **Research Scientist**. Which filings match the title, which match the duties or SOC, and which are for an unrelated research role?
15. This careers link redirects to a generic board. Can you verify the exact job still exists? If not, what was last checked and what remains unknown?
16. Return an evidence-backed shortlist and board links that the personal `ai-jobs` companion can use. Don't activate collection or transfer private data.

#### 3. Propose compact evidence-first response contracts

Propose versioned JSON contracts, example request/response pairs, pagination and errors. Keep these objects distinct even where they are joined:

- **Company:** stable ID, display and legal names and known aliases, website/careers URLs, plain-language description of what it does, industries/product domain, organization type (e.g. startup, established private, public company, nonprofit, university, government), size or stage with definitions and date, geography, validated ATS board pointer if known, and relevant job categories. Show whether a category is supported by a current posting, historical postings, filings only, or another source. Type, size, stage, ownership and industry are independent; allow overlapping labels or unknown.
- **Job class/category:** stable taxonomy and versioned IDs, parent/child links, definitions, title aliases, related-but-not-equivalent titles, SOC crosswalk if supported, and exact-title vs inferred-category match. Show counts only with snapshot, filters, scope and denominator. Don't infer an applicant's fit based on a title alone.
- **Individual job:** posting ID and employer ID, original and normalized title, category/class, location and eligibility geography if stated, arrangement (full-time, part-time, contract, temporary/fixed-term, internship, co-op, apprenticeship, or other/unknown; allow overlap where the source warrants it), workplace mode, seniority, pay and units where available, canonical source link, posting status, observed and checked dates, and reason for the match. Keep schedule/hours, contract type and work location separate wherever the source supports those distinctions.
- **Sponsorship evidence:** store the exact posting's sponsorship statement independently of historical evidence: explicitly offered, explicitly not offered, conditional, not stated, or unknown/unverified. Model employer-wide and role-linked filings separately. Include record type, legal employer and relationship, original filing title, SOC/duties where available, worksite, period, outcome as reported by the source, source pointer and coverage gaps. Define title-exact, normalized role match, SOC-only, related, and unmatched; don't equate an LCA record with a petition approval, hire, or current willingness to sponsor. Keep unmatched, no record in stated coverage, and no coverage distinct. Preserve differences in time and geography. Don't score someone's legal eligibility.

Prefer a small set of bounded tools. Compare extending the initial `list_facets`, `search_jobs`, and `get_job` with adding company discovery and detail (for example `search_companies` and `get_company`), category browsing, or an on-demand filing evidence lookup. Recommend what ships first and why. Propose indexed lookups and a small response budget for the stateless Cloudflare Worker with D1; no on-demand scraping, model, unbounded export, or free-tier claim without measurement. Separate exact, normalized and fuzzy matching. Each noteworthy field should say whether it is source-stated, independently verified, inferred, or unknown; return source URLs or IDs, snapshot/observation dates, and a short inspectable reason for matches. A successful zero-result query must not look like a failed source or a dataset coverage gap.

#### 4. Support a private, evidence-based career gap analysis

The user's private canonical career JSON lives in the [ai-jobs companion](https://github.com/nikbearbrown/ai-jobs/blob/main/docs/career-evidence.md). The Jobs MCP returns only the public employer/job side of the comparison. It never accepts a résumé, profile, applicant identity, or gap report. The user's assistant converts the CV, flags extracted claims for owner review, then compares that factual record with the public requirements locally. A tailored résumé selects and rephrases confirmed facts; it never writes unsupported claims back to the evidence record.

Add question-bank cases such as: “What knowledge, skills, abilities and experience does this exact opening require?”; “What's commonly requested across this employer's recent data engineering postings, and how many postings support that?”; “Do these requirements come from the posting or the occupation profile?”; and “What could I learn, build or document to close the gap for this role?” For the last question, specify that the assistant pulls requirements from MCP and compares them locally. Where possible include education, credentials, experience duration and acceptable equivalents. Capture AND/OR rules and alternatives as stated. Distinguish required, preferred and unspecified. Support typed items, canonical keys and taxonomy versions, original wording or permitted summaries, evidence location, snapshot/date, scope and stated vs inferred. Preserve unknown where text is missing or cannot be redistributed.

Compare three evidence layers separately:
- Exact posting: stated qualifications with provenance, time checked and whether it is still open.
- Company/category pattern: across a defined employer, role family and time window, list prevalent requirements, with sample size, numerator, denominator, and coverage. Never promote a pattern to a requirement for an individual vacancy.
- Occupational context: O*NET or other occupational signals for exploration only, not proof about what this employer wants.

Provide a worked synthetic example of the public requirement JSON handed to the companion, including one required documented match, one unproven duration requirement, one preferred item the person might be able to substantiate, and one company or occupation signal that must not count as a posting-level gap. Do not ask the server to predict qualifications, immigration eligibility, or hiring outcomes.

#### 5. Deliver the research

Write reviewable drafts under `docs/research/jobs-mcp-data/`:

1. `source-inventory.md`: catalog, data dictionary/crosswalk, known access and redistribution restrictions, snapshot IDs and evidence.
2. `question-bank.md`: 30+ practical, prioritized queries with question-to-data mapping, what is answerable now versus later, and limits.
3. `recommended-contracts.md`: suggested tools, compact JSON for company, category, individual job, role-specific filing evidence and partial/unknown results; include a documented handoff of approved lead data to `ai-jobs`.
4. `validation-plan.md`: a hand-checked, rerunnable pilot covering exact and broad title search, full-time vs part-time/contract, mismatched parent/subsidiary, same employer/wrong role filing, missing quarter, current posting explicitly excluding sponsorship despite history, generic board redirect, no matches vs unavailable data, and measured D1 rows read/CPU when implemented.

Lead with the decision: **what should the MCP return in the first useful version, what is evidenced today, and what must wait?** Don't claim the proposed tools exist. Don't alter data, publish externally, apply for jobs, email anyone, or enable a deployment. Report any access gaps instead of guessing.

---

<!-- source: docs/prompts/review-jobs-map-data-dictionary.md -->
### Independent Jobs Map schema review

Copy this prompt into each model separately. Provide the same pinned revision and do not share earlier reviews until each model has finished.

```text
Independently review the Jobs Map data dictionary and private AI Jobs workspace. This is a read-only review. Do not edit, publish, deploy, download restricted data, or contact anyone. Do not read real résumés or private job trackers. Use synthetic fixtures for personal records. Work from the actual repository and source metadata, not from another model’s conclusions.

Start in `humanitarians-jobs-mcp`: read `prototype/jobs-schema/schema.sql`, its diagrams and data dictionary, and `docs/career-exploration.md`. Then inspect the companion `ai-jobs` career-evidence schema and gap code, and follow the relevant HAI Research dataset manifests. State the commits and releases you reviewed and what you could not access.

1. Rebuild your own inventory. For every table/view and local JSON object, list exact fields, types, keys, nullability, allowed values, cardinality, row grain, source/version, and whether each field is implemented, proposed, or unmapped. For each relevant dataset, compare its actual header or official codebook with our mappings. Log both source fields we drop and dictionary fields with no usable source.
2. Check the joins with counterexamples. An occupation can have many roles; a role can have many postings; allow ambiguous crosswalks without collapsing those levels. A company may have many sites; separate the organization, legal employer, physical address, mailing address, filing worksite, and remote hiring geography. Test a company with two offices and a subsidiary that is the actual employer. Keep historical filings apart from a posting’s current sponsorship statement.
3. Check AI exposure in the right direction. The role requires knowledge, skills, and abilities. Exposure evidence attaches to those capabilities directly or through an explicit task-to-capability mapping. A role profile is derived from those links. Do not assign an occupation estimate to a role as if it were measured there. Show how unknown, measured zero, incomparable measures, and missing weights are represented.
4. Follow three paths end to end: degree/course → capability → occupation/role; company → exact posting → filing evidence; private résumé claims + desired occupation/role → public requirements pulled from MCP → local gap report. Show exact join keys and expected output for each. In the private path, test evidence missing from the résumé, required versus preferred rules, alternative qualifications, and one course that teaches a skill without proving mastery. Check that résumé text, claims, identity, saved targets, personal jobs, and gap results are never sent to or persisted by the MCP. Check logs and exports as well as request schemas.
5. Return a review, not a rewrite. Start with ship/block and your top three findings. For each finding give severity, exact file/line or source field, a concrete failing example, the smallest proposed fix, and a test that could disprove your finding. List uninspected datasets and checks separately. Do not claim a check passed unless you ran it. Use no real personal records in the report.
```

---

<!-- source: docs/prompts/review-jobs-mcp-architecture.md -->
### Independent review of the whole Jobs MCP architecture

Run this from an **authenticated local checkout of `nikbearbrown/humanitarians-jobs-mcp`**. The earlier ZIP was scoped to the schema review. For this pass, give each model the same full checkout and commit, and keep their reviews separate until they’re done.

```text
Independently review the entire Humanitarians Jobs MCP architecture. Start at the repository root. This is a read-only review, not an implementation task. Do not edit, publish, deploy, change permissions, access personal records, or run tests against a live service. You may run existing local tests on synthetic data after inspecting what they do. Do not try to bypass repository access.

1. Establish what exists.
Record the exact commit. Read README.md, docs/architecture.md, docs/tool-contracts.md, docs/career-exploration.md, and prototype/jobs-schema/. Walk the rest of the repository, including entry points, configuration, migrations, CI, tests, and data build scripts where present. Classify each component as implemented and tested, implemented but unverified, documented only, or missing. Do not infer a running Worker, MCP endpoint, D1 database, or implemented request validator from a diagram or contract. If the private repo is unavailable, state the access blocker instead of reviewing a different repo as a substitute.

2. Trace the architecture end to end.
Draw two diagrams grounded in files: (a) source → staging/validation → reviewed, versioned projection → D1 → Worker/MCP → client; (b) the trust boundary between the hosted read-only service and the private AI Jobs workspace. For each arrow, name the actual or proposed interface, record grain and keys, who owns it, and what happens when it fails. Review source and release provenance, entity resolution, redistribution permissions, reproducible builds, freshness, atomic promotion, and rollback. Distinguish the shared Jobs Map dataset, the serving layer, and the companion that performs personal search and analysis.

3. Walk three concrete queries.
A. “I’m in the College of Engineering and interested in robotics. What courses, occupations, and roles should I explore?” Trace catalog, section and syllabus evidence, capability mappings, and occupation → role → posting. Do not infer student mastery from a syllabus.
B. “Show current robotics controls openings with relevant H-1B history.” Use a synthetic company with two offices, a subsidiary that employs the worker, a US-remote ad, and a historical filing at a third site. Show what should be returned when a board is unavailable, a posting says nothing, or the only match is an occupation-level filing. Historical filings are not current sponsorship.
C. “Given what I’ve done, what’s missing for this role?” Keep résumé claims, saved targets, personal postings and gap reports in the companion. Show the public parameters that cross the MCP boundary and the source-linked requirements returned. Distinguish an undocumented skill from a missing skill, required from preferred, and alternatives from cumulative requirements.

For each query, show an example request and expected response, the read path and joins, what supports each decisive result, and what cannot work on this commit. Audit capability-first AI exposure: direct capability observations or explicit task-to-capability links feed role profiles; an occupation benchmark is context only. Preserve unknown, measured zero, and incompatible measures separately.

4. Review the MCP and operating design.
Check tool names and boundaries, discovery and transport, input/output validation, versioning, pagination and deterministic ordering, source links, result budgets, errors, and no-results versus no-coverage behavior. Review authorization and field allowlists, minimal logging, handling of untrusted source content, secrets separation, retries and rate limits, and what logs/exports can retain. Use synthetic negative cases only for privacy checks. Evaluate the proposed Cloudflare Worker/D1 free-tier fit using the official limits as of the review date. Identify likely expensive queries, useful indexes, and what must actually be measured (rows read, CPU, payload, and peak load). Do not claim the design fits the tier without workload evidence. Review deployment, health checks, observability, and rollback separately from application logic.

5. Give decisions, not a rewrite.
Start with separate go/no-go verdicts for local prototype, private pilot, and production. Then give:
- A component and trust-boundary map with repo evidence.
- The top five findings, ranked by impact. For each: exact file and line or missing artifact, failing scenario, consequence, smallest fix, and a test that could prove your finding wrong.
- A dependency-ordered implementation plan: what must exist before the first read-only pilot, and what can wait.
- Checks you actually ran, their results, and anything you could not verify.

Use precise citations to files or primary documentation. Distinguish an observed defect from a documented design gap or an untested assumption. Do not repeat other reviewers’ conclusions, grade the project on documentation alone, or claim a test passed unless you ran it.
```
