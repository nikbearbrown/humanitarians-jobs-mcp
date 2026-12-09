# Historical research prompt: posting-search design

This prompt records the earlier design. For current scope see [the four product features](../product-priorities.md); fresh job listings are collected locally.

Copy the prompt below into Claude Code from the root of the Humanitarians Jobs MCP repository.

---

Research what the **Humanitarians Jobs MCP** should return for real job searches. Work from our data and research, not an imagined API. This is a read-only discovery service with two first-class result types: **companies** and **individual jobs**. **Job classes and categories** organize discovery: a person should be able to start with a broad family, narrow to a category or title, and then see individual openings or companies that hire for that work. The server supplies facts and provenance; the user's AI interprets them. The optional `ai-jobs` companion takes approved company/board leads into a user's own private collection. Do not implement or deploy the server on this research pass.

## 1. Inventory the data we actually have

Start with [HAI Research](https://github.com/nikbearbrown/hai-research) and its `datasets/` directory. Walk the catalog, follow its references, and record all relevant datasets and every access or coverage gap. Look at the repositories below, including manifests, schemas, sample rows, derived exports, ingestion and verification code. Start small; do not clone or download large or restricted datasets just to inspect them.

- [Jobs Map](https://github.com/nikbearbrown/ai-jobs-map), [ai-jobs](https://github.com/nikbearbrown/ai-jobs), [course-track-jobs](https://github.com/nikbearbrown/course-track-jobs), and [jobs-data](https://github.com/nikbearbrown/jobs-data) if authorized: listings, role/title taxonomies, coverage, canonical IDs and dates.
- [Startup jobs](https://github.com/nikbearbrown/startup-jobs), 80 Days to Stay, the [Reallocation Engine](https://github.com/nikbearbrown/the-reallocation-engine), and linked company/entity datasets: employer discovery, employer types, verified board links, hiring and visa evidence. Check nonprofit, university, government, public company, and other sources if present; don't assume uniform coverage.
- [A New Shape for Work](https://github.com/nikbearbrown/a-new-shape-for-work), [The Junior's Curve](https://github.com/nikbearbrown/the-juniors-curve), and any linked O*NET/SOC, skills, AI exposure, employer-demand, or research datasets. Decide whether each belongs in live search, a linked research context view, or neither. Occupation-level estimates are not evidence about an individual opening or employer.
- For H-1B, locate any already collected public filing data and compare its provenance, dates and gaps to the [DOL foreign labor disclosure index](https://www.dol.gov/agencies/eta/foreign-labor/performance). Check for USCIS petition aggregates and cap-exempt evidence if present, but label them separately. Never substitute one record type for another.

For each source record the exact locator and revision, table/file, unit and key, relevant fields, time and geographic scope, update frequency if observed, coverage, method, omissions, and redistribution status. Label sources as inspected, catalogued only, inaccessible, or missing. Show one permitted example and report counts only when reproduced. Internal access is not release permission; don't copy personal trackers, private rows, scraped job descriptions, or credentials into outputs. Mark unknown redistribution rights as not approved for serving.

## 2. Build a question bank and map it to the data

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

## 3. Propose compact evidence-first response contracts

Propose versioned JSON contracts, example request/response pairs, pagination and errors. Keep these objects distinct even where they are joined:

- **Company:** stable ID, display and legal names and known aliases, website/careers URLs, plain-language description of what it does, industries/product domain, organization type (e.g. startup, established private, public company, nonprofit, university, government), size or stage with definitions and date, geography, validated ATS board pointer if known, and relevant job categories. Show whether a category is supported by a current posting, historical postings, filings only, or another source. Type, size, stage, ownership and industry are independent; allow overlapping labels or unknown.
- **Job class/category:** stable taxonomy and versioned IDs, parent/child links, definitions, title aliases, related-but-not-equivalent titles, SOC crosswalk if supported, and exact-title vs inferred-category match. Show counts only with snapshot, filters, scope and denominator. Don't infer an applicant's fit based on a title alone.
- **Individual job:** posting ID and employer ID, original and normalized title, category/class, location and eligibility geography if stated, arrangement (full-time, part-time, contract, temporary/fixed-term, internship, co-op, apprenticeship, or other/unknown; allow overlap where the source warrants it), workplace mode, seniority, pay and units where available, canonical source link, posting status, observed and checked dates, and reason for the match. Keep schedule/hours, contract type and work location separate wherever the source supports those distinctions.
- **Sponsorship evidence:** store the exact posting's sponsorship statement independently of historical evidence: explicitly offered, explicitly not offered, conditional, not stated, or unknown/unverified. Model employer-wide and role-linked filings separately. Include record type, legal employer and relationship, original filing title, SOC/duties where available, worksite, period, outcome as reported by the source, source pointer and coverage gaps. Define title-exact, normalized role match, SOC-only, related, and unmatched; don't equate an LCA record with a petition approval, hire, or current willingness to sponsor. Keep unmatched, no record in stated coverage, and no coverage distinct. Preserve differences in time and geography. Don't score someone's legal eligibility.

Prefer a small set of bounded tools. Compare extending the initial `list_facets`, `search_jobs`, and `get_job` with adding company discovery and detail (for example `search_companies` and `get_company`), category browsing, or an on-demand filing evidence lookup. Recommend what ships first and why. Propose indexed lookups and a small response budget for the stateless Cloudflare Worker with D1; no on-demand scraping, model, unbounded export, or free-tier claim without measurement. Separate exact, normalized and fuzzy matching. Each noteworthy field should say whether it is source-stated, independently verified, inferred, or unknown; return source URLs or IDs, snapshot/observation dates, and a short inspectable reason for matches. A successful zero-result query must not look like a failed source or a dataset coverage gap.

## 4. Support a private, evidence-based career gap analysis

The user's private canonical career JSON lives in the [ai-jobs companion](https://github.com/nikbearbrown/ai-jobs/blob/main/docs/career-evidence.md). The Jobs MCP returns only the public employer/job side of the comparison. It never accepts a résumé, profile, applicant identity, or gap report. The user's assistant converts the CV, flags extracted claims for owner review, then compares that factual record with the public requirements locally. A tailored résumé selects and rephrases confirmed facts; it never writes unsupported claims back to the evidence record.

Add question-bank cases such as: “What knowledge, skills, abilities and experience does this exact opening require?”; “What's commonly requested across this employer's recent data engineering postings, and how many postings support that?”; “Do these requirements come from the posting or the occupation profile?”; and “What could I learn, build or document to close the gap for this role?” For the last question, specify that the assistant pulls requirements from MCP and compares them locally. Where possible include education, credentials, experience duration and acceptable equivalents. Capture AND/OR rules and alternatives as stated. Distinguish required, preferred and unspecified. Support typed items, canonical keys and taxonomy versions, original wording or permitted summaries, evidence location, snapshot/date, scope and stated vs inferred. Preserve unknown where text is missing or cannot be redistributed.

Compare three evidence layers separately:
- Exact posting: stated qualifications with provenance, time checked and whether it is still open.
- Company/category pattern: across a defined employer, role family and time window, list prevalent requirements, with sample size, numerator, denominator, and coverage. Never promote a pattern to a requirement for an individual vacancy.
- Occupational context: O*NET or other occupational signals for exploration only, not proof about what this employer wants.

Provide a worked synthetic example of the public requirement JSON handed to the companion, including one required documented match, one unproven duration requirement, one preferred item the person might be able to substantiate, and one company or occupation signal that must not count as a posting-level gap. Do not ask the server to predict qualifications, immigration eligibility, or hiring outcomes.

## 5. Deliver the research

Write reviewable drafts under `docs/research/jobs-mcp-data/`:

1. `source-inventory.md`: catalog, data dictionary/crosswalk, known access and redistribution restrictions, snapshot IDs and evidence.
2. `question-bank.md`: 30+ practical, prioritized queries with question-to-data mapping, what is answerable now versus later, and limits.
3. `recommended-contracts.md`: suggested tools, compact JSON for company, category, individual job, role-specific filing evidence and partial/unknown results; include a documented handoff of approved lead data to `ai-jobs`.
4. `validation-plan.md`: a hand-checked, rerunnable pilot covering exact and broad title search, full-time vs part-time/contract, mismatched parent/subsidiary, same employer/wrong role filing, missing quarter, current posting explicitly excluding sponsorship despite history, generic board redirect, no matches vs unavailable data, and measured D1 rows read/CPU when implemented.

Lead with the decision: **what should the MCP return in the first useful version, what is evidenced today, and what must wait?** Don't claim the proposed tools exist. Don't alter data, publish externally, apply for jobs, email anyone, or enable a deployment. Report any access gaps instead of guessing.
