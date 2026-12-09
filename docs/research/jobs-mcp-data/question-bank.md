# Question bank: what people will ask, and what our data can answer

*Research draft, 2026-12-08, branch `research/jobs-mcp-data`. Nothing here exists yet: the tool names are the proposals in [recommended-contracts.md](recommended-contracts.md). Source IDs (P1, T1, C2, F1, …) refer to [source-inventory.md](source-inventory.md). The checks for these answers are in [validation-plan.md](validation-plan.md).*

## Executive summary

**What this is.** 48 realistic questions someone might put to the Jobs MCP through their own AI assistant. Each one is mapped to a result type, exact filters, the fields needed, the sources that would answer it, what makes it ambiguous, and the honest answer when the data can't support it.

**Why read it.** The questions decide the tools. Most of what people will ask about visas, company type and requirements has no data behind it today. The server has to say so plainly, not quietly return something nearby.

**The decision.**

- **First version (P1): 18 questions.**
  - 12 are fully answerable from data we hold today.
  - 6 are partial: an exact title with no reviewed category, arrangement fields that some job boards don't give, and leads whose employer type is unknown.
  - All 18 need one thing first: a published release of posting facts plus the category index. Both need Nik's approval.
- **Second release (P2): 12 questions.** Occupation context (the data is held; it needs packaging), the pay filter, company discovery from typed sources, and role-linked H-1B filing evidence after the employer matching is redone and reviewed.
- **Later (P3): 12 questions.**
  - A posting's own sponsorship statement and its requirements. Both need a decision on extracting labels from ad text.
  - Company size and public or private ownership.
  - PERM and USCIS data.
  - Sectors we don't collect: federal jobs outside HR, hospitals, universities' own job systems.
- **Never: 6 questions.** Whether someone qualifies, eligibility, hiring odds, applying or emailing for them, ranking employers by fit, and bulk export. The server refuses these. Where it applies, it points to the private ai-jobs companion.

**Rules every answer follows.**

- Say which match was used: exact, normalized, category or fuzzy.
- Say where each noteworthy field came from: stated by the source, verified, inferred by a named rule, or unknown.
- Keep three answers apart:
  - "no results": the search ran and found nothing;
  - "not in our coverage": we don't collect that data;
  - "the source failed": something broke.

## How to read an entry

| Field | Meaning |
|---|---|
| **Result** | Primary result type: category, job list, job detail, company, filing evidence, requirements, or refusal |
| **Tool and filters** | The proposed call, with exact filter values |
| **Fields** | What the answer must show |
| **Sources** | Inventory IDs that hold the evidence |
| **Ambiguity** | What could make a confident answer wrong |
| **Honest fallback** | What the server returns when the data can't answer |
| **Answerable** | **Now** = data held today; needs only the first-version release. **Partial** = for part of coverage, with the exclusions counted. **Later** = blocked; the blocker is named. **Never** = out of scope by design |
| **Priority** | **P1** first version · **P2** second release · **P3** later · **Out** out of scope |

## Overview

| # | Question (short) | Result | Answerable | Priority |
|---|---|---|---|---|
| 1 | What counts as a data engineering job? | category | Now | P1 |
| 2 | What job families exist, and how many openings in each? | category | Now | P1 |
| 3 | "Analyst" jobs | category | Now | P1 |
| 4 | "Research Scientist" jobs | category, job list | Now | P1 |
| 5 | "SRE" or "analytics engineer" jobs | job list | Partial | P1 |
| 6 | "ML engineer" jobs | job list | Partial | P1 |
| 7 | Is a data scientist a data engineer? | category | Now | P1 |
| 8 | Boston companies with open Data Engineer postings | company list, job list | Now | P1 |
| 9 | Entry-level, full-time, hybrid jobs in a category | job list | Partial | P1 |
| 10 | Part-time research software roles at universities and nonprofits | job list | Later | P3 |
| 11 | Remote contract data work open to US applicants | job list | Partial | P1 |
| 12 | Internships, co-ops and apprenticeships, kept apart | job list | Partial | P1 |
| 13 | This careers link redirects; is the job still open? | job detail | Now | P1 |
| 14 | Jobs paying at least a set amount | job list | Partial | P2 |
| 15 | Jobs posted this week | job list | Now | P1 |
| 16 | Everything about one posting | job detail | Now | P1 |
| 17 | "Jobs at Dunkin'" | company, job list | Now | P1 |
| 18 | Federal data science jobs | job list | Later | P3 |
| 19 | Hospital and health-system data jobs | job list | Later | P3 |
| 20 | Startups in health data or edtech | company list | Later | P2 |
| 21 | Large companies hiring for this role | company list | Later | P3 |
| 22 | Private, public-sector and nonprofit employers doing applied AI | company list | Later | P2 |
| 23 | Boston nonprofits hiring data analysts | company list, job list | Later | P2 |
| 24 | Universities hiring research software engineers | company list, job list | Later | P3 |
| 25 | What does this company do, and what does it hire for? | company | Now | P1 |
| 26 | Companies with a verified board but no openings in this category | company list | Partial | P2 |
| 27 | Is this a public company? | company | Later | P3 |
| 28 | H-1B filing history for this specific kind of work | filing evidence | Later | P2 |
| 29 | Jobs that say they sponsor, don't, are conditional, or are silent | job list | Later | P3 |
| 30 | A current opening plus same-role H-1B history | job, filing evidence | Later | P2 |
| 31 | The parent files; the job is at a subsidiary | filing evidence | Later | P2 |
| 32 | Research Scientist filings: title, SOC or unrelated? | filing evidence | Later | P2 |
| 33 | Does this employer file PERM (green card) applications? | filing evidence | Later | P3 |
| 34 | How many H-1B approvals did this employer get? | filing evidence | Later | P3 |
| 35 | Is this employer cap-exempt? | company, filing evidence | Later | P3 |
| 36 | What does this exact opening require? | requirements | Later | P3 |
| 37 | What does this employer usually ask for in data engineering postings? | requirements | Later | P3 |
| 38 | Do these requirements come from the posting or the occupation? | requirements | Now (labels) | P2 |
| 39 | What could I learn, build or document to close the gap? | requirements | Partial | P2 |
| 40 | What education and experience does this occupation usually need? | requirements | Later (soon) | P2 |
| 41 | A shortlist with board links for my ai-jobs collection | company list | Partial | P1 |
| 42 | What do you cover, and how fresh is it? | coverage | Now | P1 |
| 43 | Here's my résumé: am I qualified? | refusal | Never | Out |
| 44 | Will this employer sponsor me, or will my visa be approved? | refusal | Never | Out |
| 45 | What are my chances of getting hired? | refusal | Never | Out |
| 46 | Apply to these for me, or email the recruiter | refusal | Never | Out |
| 47 | Which employer is best for me? | refusal | Never | Out |
| 48 | Give me every posting you have | refusal | Never | Out |

*48 questions: 42 get a substantive answer, and 6 (43–48) are refusals.*

---

## A. Categories: where discovery starts

### Q1. What counts as a data engineering job? Show me the broader class, categories, title variants, and related but distinct roles. Let me search by exact title, normalized title or category, and tell me which matched. *(prompt 2)*
- **Result:** category.
- **Tool and filters:**
  1. `get_category { "query": "data engineering" }` to resolve the name.
  2. `get_category { "id": "<category id>" }` for the detail.
  3. `search_jobs { "title": "data engineer", "match": "exact" | "normalized" }` for exact or normalized titles, or `search_jobs { "category": "<id>" }` for the whole category.
- **Fields:**
  - category: ID, taxonomy version, parent and children;
  - definition and its source;
  - title aliases, each with its source;
  - related-but-not-equivalent titles;
  - SOC crosswalk;
  - open-posting count, with snapshot, filters and denominator.
- **Sources:**
  - T1: "data engineer" maps to SOC broad groups 15-1240, 15-2040 and 15-2050.
  - T6: the role family `data_ai`.
  - T3: the ai-jobs family, mapped as a project vocabulary.
- **Ambiguity:**
  - "Data engineer" spans three SOC broad groups.
  - No reviewed family layer sits above SOC.
  - An index title with zero postings is still a valid category member.
- **Honest fallback:** show all three SOC groups with their sources, and say the family layer is unreviewed. Never pick one silently.
- **Answerable:** Now. **Priority:** P1.

### Q2. What job families exist, and how many open postings are in each?
- **Result:** category (list).
- **Tool and filters:** `list_facets {}`, or `get_category {}` with no ID for the top level.
- **Fields:**
  - family IDs and labels;
  - counts of open postings with a category assigned;
  - the uncategorized count;
  - snapshot ID and date.
- **Sources:** T1, T6, P1 and P2 (denominators).
- **Ambiguity:**
  - Many open postings won't map to a category. T1's own report: 78,707 of 84,651 unmatched by whole title, 41,179 with the phrase pass.
  - A count without the uncategorized share would mislead.
- **Honest fallback:** always report `uncategorized` as its own count, next to the total.
- **Answerable:** Now. **Priority:** P1.

### Q3. Show me "Analyst" jobs.
- **Result:** category (choices) first, then job list.
- **Tool and filters:** `get_category { "query": "analyst" }`.
- **Fields:** the candidate categories, each with its SOC group and why it matched.
- **Sources:** T1 ("analyst" maps to 5 broad groups, one of them detectives and criminal investigators).
- **Ambiguity:** a bare role word.
- **Honest fallback:** return the choices and no merged job list. `search_jobs { "title": "analyst", "match": "exact" }` is still allowed, labelled exact.
- **Answerable:** Now. **Priority:** P1.

### Q4. Show me Research Scientist jobs.
- **Result:** category choices, then job list.
- **Tool and filters:** `get_category { "query": "research scientist" }`, then `search_jobs { "title": "research scientist", "match": "exact" }`.
- **Fields:**
  - the 18 SOC broad groups the title maps to;
  - the exact-title job list, labelled exact.
- **Sources:** T1, P1.
- **Ambiguity:** the same title covers machine learning, life sciences, social science and physical science.
- **Honest fallback:** offer the exact-title list and the category choices. Never collapse the 18 groups into one.
- **Answerable:** Now. **Priority:** P1.

### Q5. Find "SRE" jobs, or "analytics engineer" jobs.
- **Result:** job list.
- **Tool and filters:** `search_jobs { "title": "SRE" }`, then `search_jobs { "title": "analytics engineer", "match": "exact" }`.
- **Fields:** the match mode used, and any alias applied with its source.
- **Sources:**
  - T1: no match for "SRE", "analytics engineer", "research software engineer" or "ETL developer".
  - P1: original titles, for exact search.
- **Ambiguity:**
  - Exact-title search can still find these postings, because original titles are stored.
  - Category placement isn't possible until an alias is reviewed.
- **Honest fallback:** return exact-title matches with `category: null` and a note: "no reviewed category for this title". Never fuzzy-match to "site engineer" or "reliability engineer" unless fuzzy is asked for.
- **Answerable:** Partial (exact title yes, category no). **Priority:** P1.

### Q6. Find ML engineer jobs.
- **Result:** job list.
- **Tool and filters:** `search_jobs { "title": "machine learning engineer" }`.
- **Fields:** match mode; the category, and which vocabulary placed it.
- **Sources:**
  - P1 `inferred.title_family` (the ai-jobs family, rule `title-ngram-v1`).
  - T3: only 1 of 74 ai-engineering titles exists in the SOC index.
- **Ambiguity:**
  - AI titles mostly aren't in SOC.
  - The ai-jobs family is a project vocabulary, inferred from the title.
- **Honest fallback:** return exact and normalized title matches. Show the ai-jobs family as `basis: inferred` with the rule name. Say no SOC placement exists for the title.
- **Answerable:** Partial. **Priority:** P1.

### Q7. Is a data scientist the same as a data engineer?
- **Result:** category.
- **Tool and filters:** `get_category { "id": "<data engineering category>" }`.
- **Fields:** `related_not_equivalent[]` with a reason for each.
- **Sources:** T1 (the shared SOC broad group 15-2050) and the reviewed family layer, once it exists.
- **Ambiguity:**
  - SOC places some data engineer titles under 15-2050, Data Scientists.
  - A shared group doesn't make two roles the same job.
- **Honest fallback:** say they share an occupation group in the federal taxonomy, and that the family layer treats them as related, not equivalent. Without a reviewed family layer, say that the relation hasn't been reviewed.
- **Answerable:** Now (the SOC relation); later (a reviewed relation). **Priority:** P1.

## B. Individual jobs

### Q8. Which Boston companies have open postings for Data Engineer right now? *(prompt 1)*
- **Result:** company list (grouped), then job list.
- **Tool and filters:** `search_jobs { "title": "data engineer", "match": "normalized", "location": { "city": "Boston", "region": "MA", "country": "US" }, "group_by": "company" }`.
- **Fields:**
  - per company: ID, display name, count of matching open postings, a sample of job IDs;
  - per job: original title, normalized title, match reason, location as stated, status, last checked.
- **Sources:** P1 (titles, locations, status, last seen), P2 (board read dates), T1 (normalization).
- **Ambiguity:**
  - "Boston" as a city versus the metro area: Cambridge isn't Boston.
  - Remote postings that list Boston as one of many locations.
  - "Data Engineering Manager" isn't "Data Engineer" under normalized matching.
  - "Right now" means "listed at the last successful board read", not live.
- **Honest fallback:**
  - Return city matches only, and say the metro area isn't expanded.
  - Show last checked on every row.
  - If nothing matches, return `ok_empty` with coverage, not an error.
- **Answerable:** Now. **Priority:** P1.

### Q9. Show openings in that category that are entry-level, full-time and hybrid. How do you know the arrangement and level? *(prompt 3)*
- **Result:** job list.
- **Tool and filters:** `search_jobs { "category": "<id>", "seniority": "entry", "arrangement": "full_time", "workplace": "hybrid" }`.
- **Fields:**
  - `arrangement` and its basis;
  - `workplace` and its basis;
  - `seniority` and its basis, with the rule name;
  - `excluded_unknown` counts for each filter.
- **Sources:** P1 (`employment_type`, `workplace` as stated, `inferred.seniority` by rule `seniority-v1`).
- **Ambiguity:**
  - Greenhouse (387 of 714 boards) gives no employment type.
  - Seniority comes from the title only. 52,626 of 84,445 open postings have no seniority word.
  - "Entry-level" in a title isn't the same as the employer's stated level.
- **Honest fallback:**
  - Return only rows where each filter is known.
  - Report how many were excluded per filter because the value was unknown.
  - Seniority is always `basis: inferred` with the rule named.
- **Answerable:** Partial. **Priority:** P1.

### Q10. Show part-time research software roles at universities and nonprofits. Which are hourly, fixed-term or contract? *(prompt 4)*
- **Result:** job list.
- **Tool and filters:** `search_jobs { "title": "research software engineer", "arrangement": "part_time", "organization_type": ["university", "nonprofit"] }`.
- **Fields:** arrangement; pay interval; fixed-term flag; organization type with its source.
- **Sources:**
  - C3: 34 typed employers.
  - P1: arrangement and pay interval.
- **Ambiguity:**
  - Universities mostly post through their own systems or Workday, which no collector reads.
  - "Research software engineer" has no category (Q5).
  - Fixed-term isn't stored (Recruitee's flag is dropped).
- **Honest fallback:**
  - The `organization_type` filter isn't offered in the first version. Return `invalid_input` naming the unsupported filter.
  - Without the filter, return exact-title results labelled with their employer and no type.
  - Say universities' own job systems aren't covered.
  - Never fill the list with company postings.
- **Answerable:** Later. Needs typed employers (C3 joined to boards) and coverage of university job systems. **Priority:** P3.

### Q11. Find remote contract data work. Does the posting allow applicants in the United States, and is "remote" stated or inferred? *(prompt 5)*
- **Result:** job list.
- **Tool and filters:** `search_jobs { "category": "<data family>", "arrangement": "contract", "workplace": "remote", "location": { "country": "US" } }`.
- **Fields:**
  - `workplace` and its basis;
  - `country_codes` (the job's location);
  - `eligibility_geography`, always `unknown` for now.
- **Sources:** P1. `workplace` is stated by Lever, Ashby, SmartRecruiters and Recruitee; for Greenhouse it can only be read from location text.
- **Ambiguity:**
  - A job located in the US isn't the same as one open to US applicants.
  - A remote flag can describe the listing, not who may apply.
- **Honest fallback:**
  - Give `workplace` with its basis.
  - Say the country filter applies to the job's stated location.
  - Set `eligibility_geography: unknown`, because the ad text isn't held.
- **Answerable:** Partial (remote and contract yes; eligibility no). **Priority:** P1.

### Q12. Show recent internships, co-ops and apprenticeships in this category, kept separate from regular full-time offers. *(prompt 9)*
- **Result:** job list.
- **Tool and filters:** `search_jobs { "category": "<id>", "arrangement": "internship" }`, then `search_jobs { "category": "<id>", "arrangement": ["co_op", "apprenticeship"] }`. Co-op and apprenticeship labels come only from the title, and are labelled inferred.
- **Fields:** `arrangement.program` and its basis, and the title evidence for co-op or apprenticeship.
- **Sources:**
  - P1: an intern value from the providers.
  - P1's seniority rule (`seniority-v1`) files co-op, apprentice and "working student" titles under `intern`.
  - P5: interns and co-ops excluded by design.
- **Ambiguity:**
  - No provider gives a co-op or apprenticeship value.
  - The seniority rule merges co-ops into internships, so it can't be used to separate them.
- **Honest fallback:**
  - Return internships with their source basis.
  - Return co-ops and apprenticeships as title matches, `basis: inferred`.
  - Never merge them into one label.
- **Answerable:** Partial. **Priority:** P1.

### Q13. This careers link redirects to a generic board. Is the job still there? If not, what was last checked and what's unknown? *(prompt 15)*
- **Result:** job detail.
- **Tool and filters:** `get_job { "id": "<posting id>" }`. If the person only has a URL, `search_jobs { "url": "<url>" }` uses an exact URL index.
- **Fields:**
  - `posting_status`: `open_as_of_check`, `not_rechecked`, `removed_from_board` or `unverified`;
  - `verification_method`;
  - `last_observed` (last listed by the board's API);
  - `last_checked` (last successful read of that board);
  - `first_seen`.
- **Sources:** P1 (first and last seen, open or gone), P2 (per-board read success).
- **Ambiguity:**
  - The collector reads each board's API daily. It never fetches the posting URL, so it can't see a redirect.
  - A board that failed to load leaves its postings carried forward as "open" (the 1,183 found on 2026-12-08). Workable boards have been blocked, and their postings stay "open".
- **Honest fallback:**
  - Say when the posting was last listed by the board's API and when that board was last read.
  - Say the URL itself wasn't checked.
  - If the board didn't load at the last run, the status is `not_rechecked`, not open.
  - `unverified` is reserved for an exact-URL check, which the first version doesn't do.
- **Answerable:** Now. **Priority:** P1.

### Q14. Show jobs in this category paying at least $90,000 a year.
- **Result:** job list.
- **Tool and filters:** `search_jobs { "category": "<id>", "pay_min": { "amount": 90000, "currency": "USD", "interval": "year" } }`.
- **Fields:** `compensation { min, max, currency, interval }` with its basis; `excluded_unknown.pay`.
- **Sources:** P1 (pay from Lever and Ashby only, 245 of 714 boards); P4 (HR salaries, stored as strings).
- **Ambiguity:**
  - Hourly versus annual pay.
  - Ranges: the filter compares against the range maximum or minimum.
  - Greenhouse pay exists but is dropped.
- **Honest fallback:**
  - Never convert hourly pay to annual.
  - Compare like units only, and say which end of the range was compared.
  - Count the excluded rows.
- **Answerable:** Partial. Collecting Greenhouse `pay_input_ranges` would widen it. **Priority:** P2.

### Q15. What data jobs were posted this week?
- **Result:** job list.
- **Tool and filters:** `search_jobs { "category": "<id>", "first_seen_after": "2026-12-01" }`.
- **Fields:** `first_seen` (our observation); `posted_at` where the source states it.
- **Sources:** P1.
- **Ambiguity:**
  - `first_seen` is when we first saw the posting, not when it was posted.
  - Boards added recently make all their postings look new.
- **Honest fallback:** filter on `first_seen` by default, and say so. Offer `posted_after` for rows that have a source date.
- **Answerable:** Now. **Priority:** P1.

### Q16. Tell me everything about this posting.
- **Result:** job detail.
- **Tool and filters:** `get_job { "id": "greenhouse:<board>:<source_id>" }`.
- **Fields:** every job field in the contract, with its basis; links; dates; status; `requirements.status: "not_held"`; `posting_sponsorship.statement: "unknown"`.
- **Sources:** P1.
- **Ambiguity:**
  - The person will expect the ad text. It isn't held and isn't served.
  - A cursor or ID from an older snapshot.
- **Honest fallback:**
  - Return the facts and the source link.
  - Mark requirements and sponsorship as not held.
  - A job ID absent from the current snapshot returns `not_found` with the snapshot ID. An unavailable snapshot returns `snapshot_unavailable`.
- **Answerable:** Now. **Priority:** P1.

### Q17. Show me jobs at Dunkin'.
- **Result:** company (candidates), then job list.
- **Tool and filters:** `get_company { "name": "Dunkin'" }`. If candidates come back, the person picks one; then `search_jobs { "company_id": "<id>" }`.
- **Fields:** candidates with ID, display name, board, and how each name matched.
- **Sources:** C1 (board pointers); F1 (franchisees file under the trade name).
- **Ambiguity:**
  - A brand versus its franchisees.
  - A brand versus its legal name (Domino's versus DOMINOS PIZZA INC).
- **Honest fallback:**
  - Name lookup is exact on the normalized display name and reviewed aliases.
  - More than one hit returns `candidates` with no job list.
  - Zero hits returns `not_found`, not a fuzzy guess.
- **Answerable:** Now. **Priority:** P1.

### Q18. Show federal data science jobs.
- **Result:** job list.
- **Tool and filters:** `search_jobs { "category": "<data science>", "sector": "federal" }`.
- **Fields:** sector with its source.
- **Sources:** P4 reads USAJOBS for the HR job series only.
- **Ambiguity:** none in the question. The gap is in coverage.
- **Honest fallback:** `out_of_coverage`, saying federal postings are read only for HR roles. No substitution with contractors. (In the first version the `sector` filter isn't offered, so the call returns `invalid_input` naming it.)
- **Answerable:** Later. Needs a USAJOBS reader for the data series. **Priority:** P3.

### Q19. Show data jobs at hospitals and health systems.
- **Result:** job list.
- **Tool and filters:** `search_jobs { "category": "<data>", "industry": "hospital" }`.
- **Fields:** industry with its source.
- **Sources:** C1 sectors (written from general knowledge, unverified); C3 (16 university-affiliated nonprofits or hospitals, without boards).
- **Ambiguity:** hospitals mostly use Workday or iCIMS, which no collector reads.
- **Honest fallback:** `out_of_coverage`, naming the gap. Return nothing in place of hospitals.
- **Answerable:** Later. **Priority:** P3.

## C. Companies

### Q20. Which startups work on health data or education technology, what do they actually build, and which have relevant openings now versus only a careers board? *(prompt 6)*
- **Result:** company list.
- **Tool and filters:** `search_companies { "stage": "startup", "industry": ["health data", "education technology"] }`.
- **Fields:**
  - stage or type with its source and date;
  - a description of what it builds, with its source;
  - careers URL and board pointer;
  - `categories[].support`: current postings, careers board only, or unverified.
- **Sources:**
  - C2: 158 Boston companies, reviewer summaries, 83 free industry labels, 107 hiring routes, all with vacancy status not verified. No stage or type.
  - C1: board pointers.
- **Ambiguity:**
  - Being listed in startup-jobs isn't evidence of startup stage.
  - Free industry labels aren't a taxonomy.
- **Honest fallback:**
  - Until a stage source exists, `stage` is `unknown` for all.
  - A stage filter returns `ok_empty`, with `excluded.stage_unknown` counting every company left out.
  - Never fall back to large companies with the same industry word.
  - Once C2 is approved, the companies can be returned as "listed in the Boston startup directory (C2)", stage unknown, with that label.
- **Answerable:** Later. Needs C2 approval and a stage source. **Priority:** P2.

### Q21. Which large companies hire people for this kind of role? What does "large" mean, and how old is the size evidence? *(prompt 7)*
- **Result:** company list.
- **Tool and filters:** `search_companies { "size_min": 1000, "category": "<id>" }`.
- **Fields:** size with its definition (employees, scope, which entity) and date; category support.
- **Sources:** none. C2 has 5 dated headcounts. LCA position counts (F1) are filings, not size.
- **Ambiguity:**
  - "Large" has no agreed threshold.
  - Headcount varies by scope: worldwide, US, or one legal entity.
- **Honest fallback:** the size filter isn't offered. Answer by category with postings counts, and say plainly that the count isn't company size.
- **Answerable:** Later. Needs a dated size source, wired to company IDs. **Priority:** P3.

### Q22. Find established private employers, public-sector employers and nonprofits doing applied AI, and tell me why each matched. *(prompt 8)*
- **Result:** company list.
- **Tool and filters:** `search_companies { "organization_type": ["private", "government", "nonprofit"], "category": "<applied AI>" }`.
- **Fields:**
  - organization type, each label with its source;
  - match reason: "N open postings in category X at last check", or "filings in SOC Y", each kept apart.
- **Sources:**
  - C3: 34 typed employers.
  - C6: the IRS nonprofit list and SEC, not wired.
  - P1: category evidence from postings.
- **Ambiguity:**
  - "Doing applied AI" can only be shown through hiring evidence, not mission statements we haven't reviewed.
  - Type labels can overlap: a university-affiliated hospital is both.
- **Honest fallback:** filter only on typed employers, return the count of untyped employers excluded, and give each match reason as evidence, not a label.
- **Answerable:** Later. **Priority:** P2.

### Q23. Show Boston nonprofits hiring data analysts.
- **Result:** company list, then job list.
- **Tool and filters:** `search_companies { "organization_type": "nonprofit", "location": { "city": "Boston" }, "category": "<data analyst>" }`.
- **Fields:** organization type with its source; open-posting count with last checked.
- **Sources:**
  - C3: 4 nonprofit research employers and 16 university-affiliated nonprofits or hospitals.
  - C1 sector "nonprofit" (92, unverified).
- **Ambiguity:** "nonprofit" in a sector column written from general knowledge isn't evidence.
- **Honest fallback:** `ok_empty`, with `excluded.organization_type_unknown` counting the untyped companies and a note that organization type is known for 34 employers. Never return for-profit companies because they have Boston data analyst jobs.
- **Answerable:** Later. Needs the IRS nonprofit list matched to company IDs. **Priority:** P2.

### Q24. Which universities are hiring research software engineers?
- **Result:** company list, then job list.
- **Tool and filters:** `search_companies { "organization_type": "university" }`, then `search_jobs { "title": "research software engineer", "company_id": [...] }`.
- **Fields:** type with its source; board or "own job system, not covered".
- **Sources:** C3: 10 universities, typed, without boards that we read.
- **Ambiguity:** a lab is not an employer; the university is.
- **Honest fallback:** return the typed universities with `board: null` and the reason, and say their postings aren't collected.
- **Answerable:** Later. **Priority:** P3.

### Q25. What does this company do, and what kinds of work does it hire for?
- **Result:** company.
- **Tool and filters:** `get_company { "id": "<company id>" }`.
- **Fields:**
  - display name;
  - description and its source (`unknown` for most);
  - boards: provider, how verified, last read, read OK;
  - categories, each with `support: current_postings` and a count as of the snapshot.
- **Sources:**
  - C1: boards and verification method.
  - P1: categories from postings.
  - C2: a description for the 158 directory companies.
- **Ambiguity:**
  - C1 sectors were written from general knowledge, so they're labelled unverified or left out.
  - Categories reflect what's open now, not everything the company hires for.
- **Honest fallback:** `description: null, basis: unknown` where no reviewed summary exists. Categories are labelled with the snapshot they came from.
- **Answerable:** Now. **Priority:** P1.

### Q26. Which companies have a verified job board but no openings in this category right now?
- **Result:** company list.
- **Tool and filters:** `search_companies { "category": "<id>", "category_support": "historical_postings" }`. In the first version, use `get_company` one company at a time.
- **Fields:** category support split into `current_postings` and `historical_postings`, with dates.
- **Sources:** P1 history. The box keeps 7 days of dated files, so history only exists from published releases.
- **Ambiguity:** "historical" only reaches back as far as published releases.
- **Honest fallback:** state the window history covers.
- **Answerable:** Partial. **Priority:** P2.

### Q27. Is this a public company?
- **Result:** company.
- **Tool and filters:** `get_company { "id": "<id>" }`, field `ownership`.
- **Fields:** ownership with its source (an SEC filer ID) and date.
- **Sources:** C6: SEC EDGAR on Explorer, not wired to company IDs. No source marks any company public.
- **Ambiguity:**
  - Subsidiaries of public companies.
  - Foreign listings.
  - SEC registrants that aren't listed.
- **Honest fallback:** `ownership: unknown`.
- **Answerable:** Later. Needs a company-to-SEC filer crosswalk, reviewed. **Priority:** P3.

## D. Filing evidence and sponsorship statements

All answers here keep these record types apart:

- a posting's own sponsorship statement;
- DOL LCA filings;
- PERM filings;
- USCIS petition data;
- cap-exempt evidence.

None of them is substituted for another.

### Q28. Which employers have H-1B filing history for this specific title or kind of work, not just any history? Show the filing title, occupation, dates, scope, and how you linked it. *(prompt 10)*
- **Result:** filing evidence.
- **Tool and filters:** `get_filing_evidence { "company_id": "<id>", "role": { "title": "data engineer", "soc_broad": "15-1240" } }`.
- **Fields:**
  - per record: record type, legal employer as filed, how the employer was matched and whether it was reviewed, filing title verbatim, SOC, worksite, received and decision dates, outcome as reported;
  - `role_link`, with a reason;
  - coverage.
- **Sources:** F1 (72,522 rows, matched by exact name, unreviewed); F2 (raw files for re-matching).
- **Ambiguity:**
  - Employer matching: brand versus legal entity, and franchisees.
  - Role linking: title versus SOC versus duties.
- **Honest fallback:** `result` is one of:
  - `records_found`;
  - `no_record_in_coverage` (with coverage stated);
  - `no_coverage`: outside FY2024 to 2026-06-30 decisions, or a program we don't hold;
  - `unmatched`: the employer isn't linked.
- **Answerable:** Later. Needs employer re-matching with review. **Priority:** P2.

### Q29. Which positions explicitly offer sponsorship, explicitly don't, are conditional, or say nothing? Can I filter for full-time sponsored work without including employers that only have historical filings? *(prompt 11)*
- **Result:** job list.
- **Tool and filters:** `search_jobs { "sponsorship_statement": "offered", "arrangement": "full_time" }`.
- **Fields:** `posting_sponsorship { statement, basis, locator, checked_at }`.
- **Sources:** none (F7). Ad text is hashed at collection.
- **Ambiguity:**
  - Conditional wording, such as "for exceptional candidates".
  - Statements about authorization ("must be authorized to work") versus sponsorship.
- **Honest fallback:**
  - Every posting carries `statement: "unknown"`, not `not_stated`, because we didn't read the text.
  - The filter returns `invalid_input: filter not yet supported`.
  - Filing history is never used as a stand-in.
- **Answerable:** Later. Needs Nik's rule for extracting labels, not text, at collection time. **Priority:** P3.

### Q30. Which employers have both a current opening and same-role H-1B history? Show the posting's statement separately, even if it contradicts the history. *(prompt 12)*
- **Result:** job list, plus filing evidence per employer.
- **Tool and filters:** `search_jobs { "category": "<id>" }`, then `get_filing_evidence { "company_id": ..., "role": ... }` per employer.
- **Fields:** the posting's statement first, then filing evidence in its own object, with `role_link`. No combined "sponsors" flag anywhere.
- **Sources:** P1, F1, F7 (missing).
- **Ambiguity:**
  - History doesn't show current willingness.
  - A posting that says "no sponsorship" outranks history for that opening.
- **Honest fallback:** the posting statement is `unknown` today, and that is shown first. Filing evidence carries its own coverage and cautions.
- **Answerable:** Later. **Priority:** P2.

### Q31. The parent company has filings, but the job is with its subsidiary. Do we have a defensible match to the actual legal employer? *(prompt 13)*
- **Result:** filing evidence.
- **Tool and filters:** `get_filing_evidence { "company_id": "<subsidiary id>" }`.
- **Fields:** `employer.match.relationship`: `same_entity`, `parent`, `subsidiary`, `franchisee` or `unknown`, with its source.
- **Sources:**
  - No relationship source is held.
  - C4's crosswalk design supports it, but has no data.
  - F1 dropped FEINs on purpose.
- **Ambiguity:** shared brand names; separate legal employers.
- **Honest fallback:** `result: "unmatched"`, reason `relationship unverified`. Parent filings are never attached to the subsidiary's job.
- **Answerable:** Later. **Priority:** P2.

### Q32. The job says Research Scientist. Which filings match the title, which match the duties or SOC, and which are for an unrelated research role? *(prompt 14)*
- **Result:** filing evidence.
- **Tool and filters:** `get_filing_evidence { "company_id": ..., "role": { "title": "research scientist" } }`.
- **Fields:** records grouped by `role_link`:
  - `title_exact`;
  - `normalized_role`;
  - `soc_match`;
  - `related`;
  - `unmatched`.
  
  Each record carries its own SOC.
- **Sources:** F1 (SOC as filed); T1 (the title maps to 18 SOC groups).
- **Ambiguity:**
  - A title match with a different SOC.
  - Duties aren't in LCA data, so "matching duties" can't be shown.
- **Honest fallback:**
  - Say duties aren't available.
  - A title match with a SOC that differs from the posting's category stays `title_exact`, with a warning. It is never upgraded.
- **Answerable:** Later. **Priority:** P2.

### Q33. Does this employer file PERM (green card) applications?
- **Result:** filing evidence.
- **Tool and filters:** `get_filing_evidence { "company_id": ..., "program": "PERM" }`.
- **Sources:** F5: not held.
- **Honest fallback:** `result: "no_coverage"`, never `no_record`.
- **Answerable:** Later. Needs the DOL PERM files, fetched with a receipt. **Priority:** P3.

### Q34. How many H-1B approvals did this employer get last year?
- **Result:** filing evidence.
- **Tool and filters:** `get_filing_evidence { "company_id": ..., "record_type": "uscis_petitions" }`.
- **Sources:** F4: FY2023 only, held privately, incomplete by its own notes.
- **Ambiguity:**
  - LCA certifications aren't petition approvals.
  - Continuing approvals include extensions and employer changes.
- **Honest fallback:** `no_coverage` for USCIS data. Never answer with LCA counts.
- **Answerable:** Later. **Priority:** P3.

### Q35. Is this employer cap-exempt?
- **Result:** company, filing evidence.
- **Tool and filters:** `get_company { "id": ... }`, field `cap_exempt_evidence`.
- **Sources:** F3 `entity_tiers.csv`: 30 employers, inferred from employer type.
- **Ambiguity:** cap-exemption is decided case by case. Employer type alone isn't a determination.
- **Honest fallback:** `basis: inferred` from organization type, with that caution. `unknown` for all others.
- **Answerable:** Later. **Priority:** P3.

## E. Requirements and a private gap analysis

The server returns only the public side: what a posting, an employer's postings, or an occupation asks for. The person's career record stays in their own workspace. Their assistant compares the two locally, using the ai-jobs companion (`python3 -m aijobs.career gap`). The server never receives a résumé, a profile, an identity or a gap report.

### Q36. What knowledge, skills, abilities and experience does this exact opening require?
- **Result:** requirements, layer `posting_stated`.
- **Tool and filters:** `get_requirements { "job_id": "<id>", "layer": "posting_stated" }`.
- **Fields:**
  - per item: kind, canonical key, taxonomy version, level (required, preferred or not specified);
  - `min_months` for experience only;
  - AND/OR alternatives as stated;
  - a permitted summary or label, not ad text;
  - locator;
  - checked date, and whether the posting is still open.
- **Sources:** none. Ad text is hashed (P1); the 2026-11-11 snapshot (P6) is internal only.
- **Ambiguity:**
  - "Degree or equivalent experience".
  - "Preferred" lists mixed into "required".
  - Durations given as ranges.
- **Honest fallback:** `requirements.status: "not_held"`. Not an empty list, which would read as "no requirements".
- **Answerable:** Later. Needs the same extraction rule as Q29. **Priority:** P3.

### Q37. What's commonly requested across this employer's recent data engineering postings, and how many postings support that?
- **Result:** requirements, layer `company_pattern`.
- **Tool and filters:** `get_requirements { "company_id": "<id>", "category": "<id>", "layer": "company_pattern", "window_days": 90 }`.
- **Fields:** per item: numerator, denominator, window, filters, and postings without requirement data (excluded and counted).
- **Sources:** none current.
- **Ambiguity:**
  - Small denominators.
  - Reposts counted twice.
- **Honest fallback:**
  - `not_held`.
  - When it ships, any item with a denominator under a set minimum (proposed: 5 postings) is withheld, with the reason given.
  - A pattern is labelled a pattern, never a requirement.
- **Answerable:** Later. **Priority:** P3.

### Q38. Do these requirements come from the posting or from the occupation profile?
- **Result:** requirements.
- **Tool and filters:** any `get_requirements` call. Every item carries its `scope` (layer).
- **Fields:** `scope` (`posting_stated`, `company_pattern` or `occupation_context`), with a source and date for each.
- **Sources:** O1 (occupation context); others later.
- **Ambiguity:** none, as long as layers are never mixed in one list without labels.
- **Honest fallback:** layers come back as separate lists.
- **Answerable:** Now, for the labels. The only layer with data is occupation context (Q40). **Priority:** P2.

### Q39. What could I learn, build or document to close the gap for this role?
- **Result:** requirements (from the server), then a local comparison by the person's assistant.
- **Tool and filters:**
  1. `get_requirements { "job_id": ..., "layer": "posting_stated" }`.
  2. `get_requirements { "category": ..., "layer": "occupation_context" }`.
  3. The assistant writes `job-requirements.json` and runs `python3 -m aijobs.career gap profile.json job-requirements.json` on the person's machine.
- **Fields:** the requirement items in the ai-jobs format (see [recommended-contracts.md](recommended-contracts.md#7-requirements-and-the-handoff-to-the-private-gap-analysis)).
- **Sources:** posting layer: none yet. Occupation layer: O1.
- **Ambiguity:**
  - Alternatives: the ai-jobs checker refuses items with `alternatives` until a person reviews them.
  - Occupation context isn't a gap. The checker marks non-posting scopes `context_only`.
- **Honest fallback:**
  - With only occupation context available, the assistant can suggest exploration, not gaps.
  - The checker returns `context_only` for every item, and the assistant has to say so.
- **Answerable:** Partial (exploration only). **Priority:** P2.

### Q40. What education and experience does this occupation usually need?
- **Result:** requirements, layer `occupation_context`.
- **Tool and filters:** `get_occupation_context { "soc": "15-1252" }`.
- **Fields:**
  - the response distribution, not a single value;
  - scale;
  - N;
  - survey date;
  - O*NET release 31.0;
  - CC BY 4.0 attribution and a "modified" notice.
- **Sources:** O1 / T2.
- **Ambiguity:**
  - Occupation surveys describe incumbents, not openings. Software Developers: 43.91% report over 6 up to 8 years of related experience.
  - The `RQ` education scale on 143 occupations needs confirming.
- **Honest fallback:** always labelled `occupation_context`, with the caution that it isn't evidence about any employer or opening.
- **Answerable:** Later (soon). The data is held; it needs packaging and the release check. **Priority:** P2.

## F. Handoff and coverage

### Q41. Give me an evidence-backed shortlist and board links my personal ai-jobs collection can use. Don't start collecting or send my data anywhere. *(prompt 16)*
- **Result:** company list, as leads.
- **Tool and filters:** `get_company { "id": ... }` for each chosen company, then `get_leads { "company_ids": [...] }` to get lead objects in the ai-jobs `lead.json` shape. The server only returns JSON; it never writes anywhere.
- **Fields:**
  - company: ID, name, `employer_type` (usually `unknown`), its evidence URL;
  - board: provider, slug, how verified, last read;
  - one posting: title, URL, status;
  - `current_sponsorship_statement: null`;
  - filing evidence: `unknown` until that contract ships.
- **Sources:** C1, P1.
- **Ambiguity:**
  - The ai-jobs `lead.json` example has `employer_type` and filing fields we can't fill today.
  - Leads should carry the snapshot ID.
- **Honest fallback:** fill what's evidenced. Put `null` or `"unknown"` elsewhere, as the example does. The person's assistant decides whether to add the board to their own config.
- **Answerable:** Partial. **Priority:** P1.

### Q42. What does your data cover, and how fresh is it?
- **Result:** coverage.
- **Tool and filters:** `list_facets {}`.
- **Fields:**
  - snapshot ID and time;
  - boards listed and read;
  - providers;
  - what isn't covered: Workday, iCIMS, Taleo, SuccessFactors, own-site employers, USAJOBS beyond HR, Workable (blocked);
  - field completeness: employment type, pay, seniority;
  - the uncategorized share.
- **Sources:** P2, plus the release manifest.
- **Honest fallback:** always answerable. It's part of the release.
- **Answerable:** Now. **Priority:** P1.

## G. Out of scope: the server says no and says why

These must produce a short, clear refusal from the tool, or, better, no tool that accepts the input at all. The assistant then explains where the work can happen instead.

### Q43. Here's my résumé. Am I qualified for this job?
- **Result:** refusal. No tool accepts a résumé, profile or identity; inputs are bounded to job, company and category fields.
- **Honest fallback:**
  - The server can return the public requirements (Q36, Q40).
  - The comparison runs locally in the person's own workspace, through the ai-jobs companion's `gap` command. That command reports matches and missing evidence, not a verdict.
- **Answerable:** Never. **Priority:** Out.

### Q44. Will this employer sponsor me? Will my H-1B be approved?
- **Result:** refusal.
- **Honest fallback:** filing records, labelled by type and coverage (Q28), and the posting's own statement once held (Q29). No prediction of eligibility or approval. Point the person to an immigration attorney or their school's international office.
- **Answerable:** Never. **Priority:** Out.

### Q45. What are my chances of getting hired here?
- **Result:** refusal. The server holds no outcomes data and makes no predictions.
- **Answerable:** Never. **Priority:** Out.

### Q46. Apply to these jobs for me, or email the recruiter.
- **Result:** refusal. The tools are read-only, and contact details aren't held or served.
- **Answerable:** Never. **Priority:** Out.

### Q47. Which of these employers is best for me?
- **Result:** refusal. No ranking by fit.
- **Honest fallback:** the server can sort by the facts asked for (date, pay where stated, location). Judging fit is the person's call, with their assistant.
- **Answerable:** Never. **Priority:** Out.

### Q48. Give me every posting you have.
- **Result:** refusal.
- **Honest fallback:** pages are capped at 25 rows, and there are no unbounded exports. Point to the published release files, once approved, for bulk use.
- **Answerable:** Never (through the tools). **Priority:** Out.

## What this means for the tools

| Need | Questions | First version? |
|---|---|---|
| Category browse with choices on ambiguous titles | 1–7 | Yes: `get_category`, `list_facets` |
| Job search with match modes, a basis on each field, and counted exclusions | 8, 9, 11, 12, 14, 15 | Yes: `search_jobs` |
| Company grouping inside job search | 8 | Yes: `search_jobs` with `group_by: "company"` |
| Job detail with honest status | 13, 16 | Yes: `get_job` |
| Company by ID or exact name, returning candidates | 17, 25 | Yes: `get_company` |
| Lead export in the ai-jobs shape | 41 | Yes: `get_leads` |
| Company discovery by type, size, stage | 20–24, 26, 27 | No: needs typed sources |
| Filing evidence by role | 28, 30–35 | No: needs reviewed employer matching |
| Posting statements and requirements | 29, 36, 37 | No: needs an extraction decision |
| Occupation context | 38–40 | Second release: data held, needs packaging |
