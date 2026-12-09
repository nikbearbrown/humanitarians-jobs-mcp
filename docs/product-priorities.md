# Product priorities and boundaries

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
