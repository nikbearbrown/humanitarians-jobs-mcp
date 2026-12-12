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
