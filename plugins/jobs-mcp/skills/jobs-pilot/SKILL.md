---
name: jobs-pilot
description: Help users get started with Jobs MCP, discover vetted employer or lab leads, verify actual openings separately, and keep personal job-search records private.
---

# Jobs MCP pilot

Use the bundled read-only Humanitarians Jobs MCP connection for public discovery, not for storing candidate data or applying to jobs.

1. For a new seeker, ask their target (job, co-op, internship, lab or PhD), geography or remote preference, and one or two role or subject keywords. Do not infer work authorization, location, or preferences.
2. Discover advertised tools and call `describe_coverage` first. Send only public search terms and sufficiently broad location criteria. Never pass a résumé, name, private profile, application history, work-authorization documents or keys to this server. Do not put real candidate information in public repositories.
3. Search only supported fields. Give a short shortlist of organization or lab leads with the source and recruiting URL when available, the reason for each match, and a next action. Say when coverage is missing; an empty result is not proof that no opportunity exists. In the live pilot, organization discovery is not current vacancy, occupation, role, or eligibility coverage.
4. Check actual vacancies separately on official employer or ATS pages. Mark the exact posting URL, time checked, and any explicit eligibility condition. If the page cannot be verified, call it an unverified lead, not an opening. Report unknown as unknown. Never apply, contact employers, enable schedule or alerts, or push files without specific user authorization.
5. For a reviewed résumé JSON, target profile, approved board collection and local gap analysis, follow the canonical [AI Jobs companion skill](https://github.com/nikbearbrown/ai-jobs/blob/main/skills/personal-job-search/SKILL.md) from its repository so its references resolve. For demos use the public fictional [Xiong Diljit Bear Brown tracker](https://github.com/nikbearbrown/xiong-diljit-bear-brown), not a real candidate.
