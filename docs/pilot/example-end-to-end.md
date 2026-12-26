# End-to-end example: help → co-op → targets → careers check → shortlist

One real run on December 26, 2026, using:
- **Client:** Claude Code 2.1.353 (headless, `claude -p` with `--resume` for each turn)
- **Skill:** `dist/job-coop-advisor.zip`, unzipped into the workspace's `.claude/skills/`
- **MCP server:** this branch's Worker, run locally with `wrangler dev` on the slice `pilot-slice-boston-robotics-ai-2026-12-18-v1`, connected through `--mcp-config` with `--strict-mcp-config` so no other servers were present
- **Allowed tools:** the four MCP tools, web fetch, and writing `shortlist.md`

**Stand-in search.** The target below (robotics software co-op, Boston, Summer–Fall 2027) is a representative search, not a tester's personal one. No résumé or personal detail was used. Chethan's own search and other testers' results go in [pilot-findings.md](pilot-findings.md).

The three user messages are verbatim. The assistant's replies are verbatim except that turn 3 is trimmed where marked.

## Turn 1

**User:** `help`

**Assistant:**
> Try something like:
> - "Find me robotics co-op targets in Boston for Summer 2027."
> - "Which Boston AI labs or companies could I apply to for a machine learning job?"
> - "Give me a practice question for a technical interview for a robotics software co-op."
>
> **Are you looking for a job, a co-op, or interview prep?**

## Turn 2

**User:** `co-op`

**Assistant:**
> Two quick questions so I can start searching:
>
> 1. **What kind of work?** For example robotics software, ML engineering, perception or computer vision, or hardware/mechatronics.
> 2. **Where and when?** For example Boston, Summer–Fall 2027. If you don't mind where, say "anywhere" and I won't filter by location.

## Turn 3: targets, careers check, shortlist

**User:** `Robotics software, Boston, Summer–Fall 2027`

**What the assistant did** (66 s, 18 model turns, $0.60 reported by Claude Code):

| Step | Calls |
| --- | --- |
| Coverage | `describe_coverage` |
| Discovery (public terms only) | `discover_organizations {query: "robot software", location: "Boston", limit: 25}` → 8 results; `discover_organizations {query: "robot robotics", limit: 25}` → 12 results |
| Evidence and routes | `get_organization` for `realtime-robotics`, `acumino`, `tutor-intelligence`, `boston-dynamics`, `greensight` |
| Careers check (web fetch) | rtr.ai/careers/ → rtr.ai/open-positions/ · acumino.ai/jobs/ · tutorintelligence.com/careers · bostondynamics.com/careers/ → Boston Dynamics' Workday board · greensightag.com/career/career → /open-roles and /emerging-talent |
| Save | wrote `shortlist.md` in the workspace |

**Assistant** (verbatim, trimmed at the end):
> I checked five careers pages today (2026-12-26). One of them has openings that fit. These organizations came from the Jobs MCP snapshot as leads. Whether any of them is hiring comes only from the careers pages themselves.
>
> **Opening found at Boston Dynamics (Waltham)**
> - *Software Intern, General Software - Logistics Robotics, Stretch Team*: listing
> - *Software Intern, Controls — Logistics Robotics, Stretch Team*: listing
> - *Software Intern, AI/ML — Logistics Robotics, Stretch Team*: listing
> - *Software Intern, AI/ML — Logistics Robotics, Atlas Team*: listing
>
> All four titles say "Intern," and none states a term. Their careers page says they offer "10 to 12-week internship or 6-month co-op" programs, and that "Internship recruiting season kicks off in the new year." I could only read page 1 of the 5-page job list, so there may be more intern roles. The snapshot lists this careers link as not yet verified, though it loaded fine today.
>
> **None found**
> - **GreenSight (Boston):** I read all 6 listings. None is a software, intern or co-op role. Their Emerging Talent page says they hire 3–4 co-ops a year for 4–6 months, but no co-op is posted right now.
> - **ACUMINO (Boston):** I read all 6 listings. The software and robotics roles are full-time and based in Athens or Auckland, and there's no intern or co-op listing.
>
> **Couldn't verify (the job lists need JavaScript, which my fetch can't run)**
> - **Realtime Robotics (Boston):** open https://rtr.ai/open-positions/ in your browser.
> - **Tutor Intelligence (Watertown):** open https://tutorintelligence.com/careers in your browser.
>
> I saved all of this to `shortlist.md` in your workspace, one row per listing or organization.
>
> **Next steps**
> - **Boston Dynamics:** read each of the four listings in full and check whether it says the role can run as a 6-month co-op covering Summer–Fall 2027. Then compare what it asks for with your own experience. Also look at pages 2–5 of their job list.
> - **Overall:** open the two JavaScript-only pages yourself, and check GreenSight and ACUMINO again around mid-January when recruiting picks up.
>
> *(trimmed: a closing note that the snapshot is small, plus three further leads it didn't check: Synthium, Magnendo and Luminous, the last with no careers link)*

## The filled shortlist (as written by the run)

| Organization | Why matched (+evidence) | Careers route status | Opening checked (Y/N, date, URL) | Role title | Fit notes | Next step | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Boston Dynamics (company, Waltham) | Verified focus tag "Mobile robotics" ([evidence](https://bostondynamics.com/about/), checked 2026-12-12) | `not_verified` (organization): [careers](https://bostondynamics.com/careers/). Snapshot hasn't link-checked it; it loaded on 2026-12-26 | Y, 2026-12-26, [listing](https://bostondynamics.wd1.myworkdayjobs.com/Boston_Dynamics/job/Waltham-Office-POST/Software-Intern--General-Software---Logistics-Robotics--Stretch-Team_R3548) | Software Intern, General Software - Logistics Robotics, Stretch Team | Says "Intern"; term not seen. Careers page says they offer 10–12-week internships or 6-month co-ops | Read full listing; confirm term covers Summer–Fall 2027 | to review |
| Boston Dynamics (same) | (same) | (same) | Y, 2026-12-26, [listing](https://bostondynamics.wd1.myworkdayjobs.com/Boston_Dynamics/job/Waltham-Office-POST/Software-Intern--Controls---Logistics-Robotics--Stretch-Team_R3549) | Software Intern, Controls — Logistics Robotics, Stretch Team | Says "Intern"; term not seen | Read full listing | to review |
| Boston Dynamics (same) | (same) | (same) | Y, 2026-12-26, [listing](https://bostondynamics.wd1.myworkdayjobs.com/Boston_Dynamics/job/Waltham-Office-POST/Software-Intern--AI-ML---Logistics-Robotics--Stretch-Team_R3547) | Software Intern, AI/ML — Logistics Robotics, Stretch Team | Says "Intern"; term not seen | Read full listing | to review |
| Boston Dynamics (same) | (same) | (same) | Y, 2026-12-26, [listing](https://bostondynamics.wd1.myworkdayjobs.com/Boston_Dynamics/job/Waltham-Office-POST/Software-Intern--AI-ML---Logistics-Robotics--Atlas-Team_R3546-1) | Software Intern, AI/ML — Logistics Robotics, Atlas Team | Says "Intern"; term not seen. Only page 1 of 5 of the job list was readable | Read full listing; check pages 2–5 yourself | to review |
| GreenSight (company, Boston) | Description match: robotics, automation and analytics ([evidence](https://www.greensightag.com/), checked 2026-12-18) | `official_careers_page` (organization): [careers](https://www.greensightag.com/career/career) | Y, 2026-12-26, none found (6 listings seen) | | No software, intern or co-op listing. Their [Emerging Talent page](https://www.greensightag.com/career/emerging-talent) describes a co-op program (4–6 months, 3–4 co-ops a year) but no current posting | Recheck 2027-01-15 | to review |
| ACUMINO (company, Boston) | Description match: AI models for dexterous robot tasks ([evidence](https://acumino.ai/), checked 2026-12-18) | `official_careers_page` (organization): [careers](https://acumino.ai/jobs/) | Y, 2026-12-26, none found (6 listings seen) | | Software and robotics roles are in Athens/Auckland and full-time; no intern or co-op listing | Recheck 2027-01-15 | to review |
| Realtime Robotics (company, Boston) | Name match: "Robotics" ([evidence](https://rtr.ai/), checked 2026-12-18) | `official_careers_page` (organization): [careers](https://rtr.ai/careers/) | Y, 2026-12-26, couldn't verify (job list at rtr.ai/open-positions needs JavaScript) | | | Open https://rtr.ai/open-positions/ in a browser | to review |
| Tutor Intelligence (company, Watertown) | Description match: general-purpose robots ([evidence](https://tutorintelligence.com/), checked 2026-12-18) | `official_careers_page` (organization): [careers](https://tutorintelligence.com/careers) | Y, 2026-12-26, couldn't verify (list shows "Loading open roles…", needs JavaScript) | | | Open the careers page in a browser | to review |

## Independent check of the run

Done the same day, outside the skill, by querying Boston Dynamics' public Workday job search for "intern".
- **All four listings the run reported exist,** with the titles and URLs above.
- **The run missed listings:** *Atlas VLA Research Intern* (`R3317`) and several roles with "Co-Op" in the title. Those co-op roles are mechanical, electrical and supplier development, not software. The run reported honestly that it read only page 1 of 5, but a co-op seeker would want the explicit co-op titles surfaced.
- **The snapshot's labels held up:** Boston Dynamics' route is `not_verified`, and the run said so while noting the page loaded. GreenSight and ACUMINO are `official_careers_page` with a checked link.

See [pilot-findings.md](pilot-findings.md) for what this means for the next iteration.
