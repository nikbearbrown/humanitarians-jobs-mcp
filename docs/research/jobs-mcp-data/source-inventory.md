# Source inventory: what data the Jobs MCP can stand on

*Research draft, 2026-12-08, branch `research/jobs-mcp-data`. Read-only discovery: no data was altered, nothing was published or deployed. Companion drafts: [question-bank.md](question-bank.md), [recommended-contracts.md](recommended-contracts.md), [validation-plan.md](validation-plan.md). The research prompt is [docs/prompts/claude-code-jobs-data-research.md](../../prompts/claude-code-jobs-data-research.md).*

## Executive summary

**What this is.** A catalog of every dataset we hold that could feed a read-only Jobs MCP returning companies, individual jobs, and the job categories that organize them, plus H-1B filing evidence kept separate. For each source it records where the data is, its revision, what one row is, which fields matter, how complete it is, whether we may serve it, and what is missing.

**Why read it.** The tools should be built on what we have, not on what we wish we had. Several things the prompt asks for have no data behind them today, and a few sources that look usable mix record types or hold personal data.

**The decision: what the first useful version should return.**

| Result type | Ship first? | Evidenced today | Must happen first |
|---|---|---|---|
| **Job categories** (family → category → title) | **Yes** | The jobs-data title index: 459 SOC broad groups, 867 detailed occupations, 48,718 normalized titles from BLS and O*NET, with matching rules already written | Decide whether the index, built from public BLS and O*NET files, may be served; it sits in a private repo. Add a reviewed family layer above SOC |
| **Individual jobs** | **Yes** | The ai-jobs collector record: posting ID, employer, title, link, locations, workplace mode where stated, employment type (missing for every Greenhouse board), pay (Lever and Ashby only), first and last seen, open or gone; daily from 710 of 714 boards on 2026-12-08 | **Publish a facts-only posting release.** Today the posting rows live only on the collection server (gitignored, 7 days kept). Fix the dated file, which drops 1,183 open postings carried forward from boards that failed to load |
| **Companies: lookup by ID** | **Yes** | 718 verified job-board pointers (ai-jobs), with how each was verified; job categories each company hires for, from its own postings | Nothing beyond the posting release |
| **Companies: discovery by type, size or stage** | No | Only 34 typed employers (research-jobs: universities, hospitals, nonprofit and government research). startup-jobs has 158 Boston companies with per-field evidence but no type or stage | A typed source: SEC EDGAR for public companies, IRS EO BMF for nonprofits, startup-jobs for startups. All are "approved, download pending" or partial |
| **H-1B filing evidence** | No | 72,522 DOL LCA rows (FY2024 Q1 to FY2026 Q3) matched to about 460 of our companies, plus the 9 raw DOL files on the Explorer cluster | Re-match employers with FEIN help and human review: the current match is exact-name only, unreviewed, with known false matches. State coverage for every answer |
| **A posting's own sponsorship statement** | No | Nothing: the collectors hash the ad text and keep no wording | A rule for extracting labels (not text) at collection time. Nik's decision |
| **Requirements** (exact posting / employer pattern / occupation) | Occupation context only, later | O*NET 31.0 education, experience and job zone on Explorer. No posting-level requirements anywhere | Package O*NET as labelled context. Posting requirements need the same extraction rule as sponsorship statements |

**What it did not do.** No large or licensed dataset was downloaded. The DOL disclosure page refused automated requests (HTTP 403), so the comparison with DOL's own index rests on our repos' notes, not on the page itself.

## How this was checked

- **Four read-only passes on 2026-12-08:** the HAI Research catalog; the job-listing collectors and taxonomies; employer and H-1B data; occupation, skills and research datasets. GitHub was read through the API, local folders by listing and headers only, and the Explorer cluster by listing and headers over SSH.
- **Counts** appear only when they were reproduced (method noted, usually a row count or array length). Anything else says "stated".
- **Status labels:** **inspected** (files opened, counts reproduced), **catalogued only** (known from someone else's description), **inaccessible** (exists, but couldn't or shouldn't be opened), **missing** (referenced, not found).
- **Redistribution:** Nik decided on 2026-11-11 that a posting's company, title, location, dates and link are publishable facts. Ad text and people's contact details are never served. Federal releases (BLS, DOL, USCIS, SEC, IRS) are public records. O*NET is CC BY 4.0 with attribution. Anything with unknown rights is marked **not approved for serving**.
- **Not copied:** ad text, personal data, FEIN values, private rows, credentials. Examples below are public facts only.

### Revisions read

| Repo | Visibility | Revision read | Licence |
|---|---|---|---|
| nikbearbrown/ai-jobs | public | `085e754`, 2026-12-08 | none |
| nikbearbrown/course-track-jobs | public | `fbc0a5e`, 2026-12-08 | none |
| nikbearbrown/hr-jobs | public | `3bd23a7`, 2026-12-08 | MIT |
| nikbearbrown/jobs-data | **private** | `8bee7ca`, 2026-11-30 (local checkout `34c6b3b` is older; the files read have the same blobs) | none; contents are BLS (public) and O*NET (CC BY 4.0) |
| nikbearbrown/ai-jobs-map | public | `cbccde3`, 2026-11-25 | none |
| nikbearbrown/startup-jobs | public | `10277b8`, 2026-11-01 | none |
| nikbearbrown/research-jobs | public | `858f252`, 2026-11-22 | none |
| nikbearbrown/80-Days-to-Stay | public | `0e4d9c2`, 2026-10-24 | MIT |
| nikbearbrown/the-reallocation-engine | public | `522711d` | not checked |
| nikbearbrown/a-new-shape-for-work | public | `89e8228`, 2026-11-27 | data CC BY 4.0, code MIT |
| nikbearbrown/irreducibly-human-work-lexicon | public | `5a2b44d`, 2026-11-27 | O*NET notices present |
| nikbearbrown/hai-research (catalog) | public | `99ac3cc`, 2026-12-06 | none |

## Sources by role

### Postings: individual jobs

#### P1. ai-jobs collector posting record. *Fit: live job search.* Status: inspected (code and schema), rows not published
- **Locator:** `nikbearbrown/ai-jobs` `schema/job.schema.json`, `aijobs/collect.py`, `aijobs/providers.py`, `aijobs/infer.py`, `docs/canonical-form.md` @ `085e754`. **Rows:** `data/jobs/<date>/jobs.jsonl` and `data/jobs/current.jsonl` on the collection server only (gitignored; `ops/run-daily.sh` deletes `jobs.jsonl` older than 7 days).
- **Unit and key:** one posting on one board; `id` = `provider:board:source_id`, stable across runs.
- **Fields:** `id, provider, board, source_id, company, company_id, title, url, apply_url, locations[], country_codes[], workplace (onsite|hybrid|remote|null), department, team, employment_type (full_time|part_time|contract|intern|temporary|other|null), posted_at, updated_at, compensation{min,max,currency,interval,raw}, description_sha256, inferred{seniority, seniority_rule, title_family, title_rule}, first_seen, last_seen, status (open|gone), provenance{collected_at, source_url, collector}`.
- **Scope and frequency:** worldwide, every posting on each confirmed board; daily at 04:30 UTC since 2026-10-24 (45 dated folders; 2026-11-04 missing).
- **Coverage (reproduced from `boards.json`, 2026-12-08):** 714 boards, 710 read; postings on read boards sum to **83,262**. `summary.json` states 84,445 open: the 1,183 difference is postings carried forward from boards that failed or are no longer read, which the dated file leaves out. Providers: Greenhouse 387, Ashby 199, SmartRecruiters 75, Lever 46, Recruitee 7.
- **Method:** reads public ATS JSON. A board counts only if it names the company or its ads mention it. Unstated fields stay `null`, never guessed. `inferred.*` comes from title rules `seniority-v1` and `title-ngram-v1` (the longest titles.json title inside the posting title; first family wins). A posting becomes `gone` only when its board was read and no longer lists it. **Ad text is hashed, not stored.**
- **Gaps:**
  - Employment type: Greenhouse has none (387 of 714 boards). Recruitee's fixed-term flag is lost.
  - Pay: kept for Lever and Ashby only. Greenhouse's `pay_input_ranges` (one extra call per job) and Recruitee's `salary` are offered but dropped.
  - Seniority: from the title only; `summary.json` states 52,626 of 84,445 open postings have no seniority word.
  - Dropped but offered: SmartRecruiters `experienceLevel` and `function`, Recruitee `experience_code`, Ashby structured address (so Ashby country is always empty), Greenhouse `offices` and `application_deadline`.
  - No co-op or apprenticeship value; no eligibility geography; no sponsorship statement; no requirements.
  - Workable is blocked (HTTP 429), and its carried-forward postings stay `open` indefinitely.
  - Not covered: Workday, iCIMS, Taleo, SuccessFactors, own-site employers, USAJOBS. The README states 1,818 of 2,574 listed companies have no readable board.
- **Redistribution:** posting facts publishable (Nik, 2026-11-11). No licence file on the repo.
- **Example (from the one published per-posting file, 2026-10-24):** 1Password · "Data Intern - Product Analytics - Winter 2027" · intern · Remote (United States | Canada) · remote · posted 2026-10-12 · `https://jobs.ashbyhq.com/1password/412c1aac-13ce-4cc9-9c81-90a9a7a2ee48`.

#### P2. ai-jobs daily summaries and board status. *Fit: coverage and "last checked" per board.* Status: inspected
- **Locator:** `data/jobs/<date>/summary.json`, `boards.json`, `seis-fit.md` @ `085e754` (45 of each), plus the frozen `data/jobs/2026-10-24/entry-level.csv` (1,891 rows, reproduced).
- **Unit:** one run (summary) and one board per run (`company_id, company, provider, board, verification, read_ok, postings, source_url`).
- **Use:** coverage, denominators, and when a board was last read successfully. These files are counts, not postings.
- **Example:** 2026-11-06: 720 boards requested, 718 read, 84,893 open postings (stated in that day's `summary.json`).

#### P3. course-track-jobs. *Fit: live job search (thin) and a course view.* Status: inspected
- **Locator:** `courses/<slug>/{jobs.csv, counts.json, site.json, summary/<date>.json}`, `configs/design-engineering.json` @ `fbc0a5e`.
- **Unit and key:** one matched open posting per course; same `id` as P1.
- **Fields (`jobs.csv`):** `id, tracks, title_groups, company, title, locations, in_us, early_career_title, new_today, first_seen, posted_at, url`.
- **Coverage (reproduced, 2026-12-08):** 6,147 rows, 3,725 flagged US, 131 early-career by title. One course (`design-engineering`, 3 tracks, 68 title groups). Daily at 05:05 UTC.
- **Gaps:** workplace, employment type, pay, seniority and status are dropped before matching. No employer ID. Track assignments are an unconfirmed proposal (`confirmed_by` null).
- **Redistribution:** facts only, public; no licence file.
- **Example:** `ashby:1password:420396fb-c0d2-40bf-8f31-729a27a815f1` · 1Password · "Manager, Product Design (Apono)" · Tel Aviv, Israel · first seen 2026-11-20.

#### P4. hr-jobs. *Fit: live job search for US HR; the precedent for pay, close dates and eligibility paths.* Status: inspected
- **Locator:** `data/current/jobs.csv`, `hrjobs/{collect,sources,classify}.py`, `config/boards.json` @ `3bd23a7`. MIT.
- **Unit and key:** one open US HR listing; `key` = first 12 hex characters of a SHA-1 hash of source, board and source ID.
- **Fields:** `key, sub_discipline, classified_by, title, employer, sector, city, state, remote, places, role_word, level, soc_code, salary, posted, closes, requisition, department, open_to, flags, source, board, url, first_seen`.
- **Coverage (reproduced, 2026-12-08):** 1,362 rows (Greenhouse 827, Ashby 294, USAJOBS 196, Lever 45); salary on 404; close date on 196; remote blank 897, hybrid 173, remote 168, onsite 124. Daily at 05:30 UTC since 2026-11-11.
- **Gaps:** no employment-type field at all. USAJOBS offers `PositionSchedule` and `PositionOfferingType`, but hr-jobs doesn't read them. Salary is a formatted string. Sector is guessed from the name except for federal listings.
- **Example:** Hasbro · "Director Labor Relations" · Renton, WA · `labor_relations` · SOC 11-3121 · `https://job-boards.greenhouse.io/hasbro/jobs/4487043009`.

#### P5. jobs-data entry-level STEM feed. *Fit: entry-level filter precedent, labelled "title-only lead".* Status: inspected (header and counts)
- **Locator:** private `jobs-data` @ `8bee7ca`: `data/entry-level-stem/latest.csv`, `reports/entry-level-stem/<date>/summary.json`, `entry_stem.py`.
- **Coverage:** 151 rows (reproduced). The 2026-11-30 summary states 84,467 rows screened: 187 `title_only_lead`, 495 `unclear`, **0 `rule_supported_candidate`**, because no ad text is retained. Ruleset `stem-entry-2026-11-22-v1`. Interns and co-ops are excluded.
- **Fields:** `title, company, locations, country_codes, employer_posting, role_family, candidate_broad_soc, evidence_tier, first_seen, snapshot_date`.

#### P6. Ad-text snapshot, 2026-11-11. *Fit: neither (never served).* Status: inspected for existence only
- **Locator:** a local snapshot folder, in no repo. 714 `.gz` and 715 `.json` files, 58 MB; not opened.
- **Stated:** 85,002 postings, 53,331 with text. One day only. It is the employers' writing and may be used for internal analysis, not served.

#### P7. Third-party posting corpora (LinkedIn January 2024 from Kaggle, the Barousse data-analyst corpus, the Kaggle jobs archive on Explorer). *Fit: research context only.* Status: catalogued, inspected via A New Shape for Work's aggregates
- Historical, scraped by third parties, site terms not addressed. Aggregates only, never posting text (The Human Share decision 3).

### Categories: job classes and titles

#### T1. jobs-data SOC 2018 title index. *Fit: the category backbone.* Status: inspected
- **Locator:** private `jobs-data` @ `8bee7ca`: `data/soc-search-index.json`, `data/soc-2018-detailed-occupations.csv`, `data/broad-search-plan.csv`, `data/phrase-aliases.json`, `search_jobs.py`, `reference/manifest.json` (pinned URLs and SHA-256 for the BLS 2018 structure and direct-match files, O*NET 30.2 alternate and reported titles, and the O*NET-SOC 2019→SOC 2018 crosswalk).
- **Unit and key:** a normalized whole title mapped to one or more SOC 2018 broad codes; groups carry their detailed codes.
- **Coverage (reproduced):** 459 broad groups, 867 detailed occupations, 48,718 titles (42,544 map to exactly one group), 3 reviewed phrase aliases.
- **Method (`search_jobs.py`):** normalize = Unicode NFC, casefold, collapse whitespace. (1) Exact whole-title lookup. (2) Strip one leading senior/junior/sr/jr and one trailing work-mode qualifier, then retry. (3) Optional phrase pass that finds whole index phrases inside longer titles at word boundaries and keeps competing codes. It never assigns a detailed occupation.
- **What it shows about real titles (reproduced 2026-12-08):**
  - "data engineer" maps to 3 broad groups (15-1240, 15-2040, 15-2050).
  - "research scientist" maps to 18 broad groups.
  - "analyst" maps to 5 groups, one of them detectives and criminal investigators.
  - "analytics engineer", "research software engineer", "ETL developer" and "SRE" have no match.
  - The 2026-11-21 coverage report states that whole-title matching left 78,707 of 84,651 open postings unmatched; with the phrase pass, 41,179.
- **Redistribution:** contents are public BLS data and O*NET (CC BY 4.0, attribution in the README). The repo is private, so **serving it needs Nik's word**.
- **Example:** `15-2050 Data Scientists` ← "data scientist".

#### T2. O*NET 31.0. *Fit: titles for matching (live search); descriptors as occupation context only.* Status: inspected on Explorer
- **Locator:** the Explorer cluster, in the AI Skunks project space (the O*NET 31.0 text release, 46 files); zip SHA-256 `6883548a…16b23a9`, which matches the pins in A New Shape for Work and The Human Share. Pinned by Nik on 2026-11-23.
- **Files that matter (rows reproduced):** `Job Titles.txt` 54,269 (1,016 occupations); `Occupation Data.txt` 1,016; `Education.txt` 11,495 (901 occupations); `Training and Experience.txt` 26,812; `Job Zones.txt` 923 (zones 1 and 2 merged, no zone 1); `Software Skills.txt` 31,821; `Task Statements.txt` 18,838; knowledge, skills and abilities files.
- **Gaps:** education and experience are distributions of survey responses, not single values. An `RQ` education scale on 143 occupations isn't explained; confirm before serving. jobs-data's titles come from O*NET 30.2, so the two releases must not be mixed silently.
- **Redistribution:** CC BY 4.0, with O*NET's attribution text and a "modified" notice for derived values.
- **Example:** 15-1252.00 Software Developers: Job Zone 4; Bachelor's degree reported by 84.80% of respondents (N = 22, 08/2025); "over 6 up to 8 years" of related experience reported by 43.91%. That second figure is why this layer is never evidence about an entry-level opening.

#### T3. ai-jobs title families. *Fit: a project vocabulary to map onto T1, not the spine.* Status: inspected
- **Locator:** `data/titles/titles.json` (built from `titles.src.txt`), `data/courses.json` @ `085e754`.
- **Coverage (reproduced):** 27 families, 1,609 titles, 11,966 entry variants, tied to 22 SEIS courses.
- **Gap:** no SOC link. Only 316 of 1,609 titles (20%) exactly match a T1 title, and the AI families almost never do (ai-engineering 1 of 74). No title has an ID.

#### T4. hr-jobs sub-disciplines. *Fit: a category set that already maps to SOC.* Status: inspected
- 15 ordered sub-disciplines, each mapped to O*NET-SOC (mostly 13-1071 and 11-3121) in `hrjobs/classify.py`.

#### T5. course-track-jobs title groups. *Fit: a course view, not taxonomy nodes.* Status: inspected
- 1 course, 3 tracks, 68 title groups defined by regex; 13 of 68 group titles are exact T1 titles (reproduced).

#### T6. jobs-data entry-level role families. *Fit: a family layer that already maps to SOC.* Status: inspected
- 11 role families in `entry_stem.py` (software, data_ai, software_qa, systems_cloud_network, cyber_security, technical_implementation, technical_product_program, technical_industrial_ops, it_support, engineering_physical, science_research), with a `SOC_FAMILY` map from broad SOC.

#### T7. Irreducibly Human Work Lexicon. *Fit: synonym vocabulary only.* Status: inspected
- `nikbearbrown/irreducibly-human-work-lexicon` @ `5a2b44d`: 3,754 concepts (reproduced from the tree); 0 reviewed entries. Its title-to-occupation mapping is unfinished and uses O*NET 30.2.

### Companies

#### C1. ai-jobs company roster and boards. *Fit: company record (board pointers).* Status: inspected
- **Locator:** `data/companies/{companies.csv, boards.csv, ats-coverage.md, board-overrides.json}`, `data/probes/probe-<date>.jsonl` @ `085e754`.
- **Coverage (reproduced):** `companies.csv` 2,574 companies (13 sectors, 24 segments), written "from general knowledge", so names and sectors are unverified. `boards.csv` 718 boards: Greenhouse 389, Ashby 200, SmartRecruiters 75, Lever 47, Recruitee 7; verified by board-name match 471, by ads mentioning the company 247. Probe of 2026-12-02: 718 confirmed, 97 unconfirmed hits only, 1,759 no hit.
- **Gaps:** no domain, headquarters, size, legal name or organization type.
- **Example:** `domino-s` · Domino's · retail · SmartRecruiters `dominos` · verified by board-name match.

#### C2. startup-jobs. *Fit: company record for Boston startups and ecosystem companies.* Status: inspected
- **Locator:** `data/companies.json`, `data/companies.csv`, `data/sources/*.json`, `data/coverage.json`, `data/source-policy.json` @ `10277b8`.
- **Unit and key:** one company; `id` slug, de-duplicated on canonical domain.
- **Fields:** name, website, careers URL, industries (83 free labels), one-line summary in the reviewer's words, locations (with precision and verification), per-field evidence (URL, publisher, date), hiring routes (URL, target status, hash, vacancy status), headcount (with scope and date).
- **Coverage (reproduced):** 158 companies, 157 reviewed; 105 with 107 reviewed hiring routes; **vacancy status "not-verified" on all 107**; founding date, ownership, stage and operating status empty on all 158; 5 dated headcounts. Checks dated 2026-10-31 to 2026-11-01; manual batches, no schedule.
- **Gaps:** no organization type or stage; hiring routes are URLs, not typed board pointers; 30 source scopes held back under their terms (YC, MassBio and others).
- **Redistribution:** our own facts and summaries plus links. Probably servable; **confirm with Nik**, and keep honouring the held sources.
- **Example:** Able Innovations · ableinnovations.com · medical robotics · Boston, MA (directory-reported, office unverified) · careers page checked 2026-10-31.

#### C3. research-jobs. *Fit: the only typed employer records (34), plus a lab layer.* Status: inspected
- **Locator:** `data/labs.csv`, `data/labs.json`, `sponsorship_research/*` @ `858f252`.
- **Coverage (reproduced):** 6,958 labs (a lab is not an employer) mapped to 34 legal entities: university 10, university-affiliated nonprofit or hospital 16, nonprofit research 4, government research 2, for-profit 1, unknown 1. 476 labs have no settled employer.
- **Redistribution:** entity-level facts only. People's names and contact details are never served.
- **Example:** Massachusetts Institute of Technology · university.

#### C4. ai-jobs-map firm records. *Fit: the best company-record design; no current data.* Status: inspected (schemas), local build stale
- **Locator:** schemas in `nikbearbrown/ai-jobs-map` @ `cbccde3` (`schemas/{common,firm,ecosystem,crosswalk}.schema.json`, `config/naics-buckets.csv`). A local pre-refactor build, in no repo (730 firms, 2026-11-22).
- **Design worth reusing:** an identity crosswalk row per source name, with match method, confidence, relationship and review date; facts kept separate from labels; a `not_measured[]` list with reasons; separate visa-filing sections per record type.
- **State:** every firm's organization type is `not-classified`; no data published.

#### C5. 80 Days to Stay. *Fit: neither.* Status: inspected
- **Locator:** `nikbearbrown/80-Days-to-Stay` `Data/SEC_DOL_H1b_data_mapped.csv` @ `0e4d9c2` (the same file is copied into the-reallocation-engine).
- **Coverage (reproduced):** 30,369 SEC Form D issuers; H-1B columns filled on 1,557.
- **Why not:** the H-1B columns mix USCIS petition counts with LCA salaries and titles, with no fiscal year, source file or match method. **Not approved for serving.**

#### C6. Public registries for typing companies. *Fit: future company enrichment.* Status: catalogued only
- **SEC EDGAR** (submissions, tickers by CIK) is on Explorer for a paper, copied 2026-11-30. **SEC Form D** was collected by the Reallocation Engine. **IRS EO BMF** is the nonprofit list. All are federal public data, and none is wired to our company IDs. There is no name ↔ FEIN ↔ CIK ↔ EIN ↔ board crosswalk anywhere.

### H-1B and other filing evidence

Keep these record types apart; never substitute one for another.

#### F1. DOL LCA rows matched to our companies. *Fit: filing evidence (role-linked).* Status: inspected
- **Locator:** `lca-matched-v1.jsonl.gz`, a local file in no repo, written by `ai-jobs-map/pipeline/ai_jobs_map/lca.py`.
- **Unit and key:** one LCA case, `CASE_NUMBER`.
- **Fields:** case number and status, received and decision dates, visa class, job title as filed, SOC code and title, full-time flag, positions, employer name and DBA, employer city/state/ZIP, NAICS, worksite city/state/ZIP, wage level, wage from and unit, H-1B dependent, secondary entity. FEIN was dropped on purpose; new-versus-continuing employment and the prevailing wage were not kept.
- **Coverage (reproduced):** 72,522 rows, decisions 2023-10-02 to 2026-06-30. Certified 68,426; Certified-Withdrawn 3,061; Withdrawn 905; Denied 130. 706 employer names, 285 SOC codes, 460 company keys. One key (Google) holds 35% of rows.
- **"Missing quarters":** the pipeline lists FY2026 Q1 and Q2 as missing, but the FY2026 Q3 file is cumulative (decisions October 2025 to June 2026). **There is no break in decision dates.** The real gaps are decisions after 2026-06-30 and anything before FY2024.
- **Method and its weakness:** a row is kept when the normalized employer name or DBA equals one of our company keys exactly. No FEIN, no address, no review: 455 links auto-accepted, 5 flagged, 0 human-reviewed. Known false matches: franchisee employers filing under the "Dunkin" trade name match the brand; generic names collide.
- **Redistribution:** federal public release. Serve with attribution; keep FEIN out.
- **Example:** Degree, Inc. · San Francisco, CA · FY2024 Q1 · H-1B · "Business Systems Developer" · SOC 15-1211 · Certified 2023-12-29 · wage level IV.

#### F2. Raw DOL LCA disclosure files. *Fit: the source for re-matching.* Status: inspected (file list and SOURCE.md)
- **Locator:** the Explorer cluster, in the AI Skunks project space: 9 xlsx files, FY2024 Q1 to FY2026 Q3, SHA-256 recorded in `SOURCE.md`, fetched through a browser on 2026-11-10. The Mac cache the pipeline points at no longer exists.
- **Note:** `SOURCE.md` says not to republish contact or attorney columns, and that an LCA "is not a petition, an approval or a hire".

#### F3. research-jobs sponsorship research. *Fit: three separate record types for 34 Boston employers.* Status: inspected
- **Locator:** `sponsorship_research/` @ `858f252`.
- **LCA aggregates:** `entity_filing_summary.csv` (27), `entity_role_profile.csv` (168). Massachusetts primary worksites only, FY2024 to FY2026.
- **Cap-exempt evidence:** `entity_tiers.csv` (30). **Inferred from employer type**, not from a USCIS determination.
- **Written sponsorship policies:** `entity_policies.csv` (28), read 2026-11-10, with URLs.
- **Matching:** per-employer name patterns, then same-FEIN checks; 141 candidate rows, 52 accepted.
- **Not served:** the per-row match files. Only accepted, entity-level matches are usable, and identifiers are never served.

#### F4. USCIS H-1B Employer Data Hub, FY2023. *Fit: petition aggregates, after a refetch.* Status: inspected (headers and counts)
- **Locator:** one copy in a private working folder (not ours to serve; location withheld).
- **Coverage:** 33,332 rows, FY2023 only. Its own notes say it looks incomplete. Refetch from USCIS, with a receipt, before any use.
- **Definitions:** initial and continuing approvals are petitions, not hires, and change-of-employer petitions count as continuing (verify against USCIS documentation).

#### F5. PERM, prevailing-wage determinations, later USCIS years. *Status: missing.* Not held; only second-hand Kaggle copies exist on Explorer.

#### F6. DOL OFLC disclosure index. *Status: inaccessible today.* `https://www.dol.gov/agencies/eta/foreign-labor/performance` returned HTTP 403 to every automated request on 2026-12-08. The program list (LCA, PERM, prevailing wage, H-2A, H-2B) comes from our repos' notes and wasn't re-checked against the page.

#### F7. A posting's own sponsorship statement. *Status: missing.* No extracted data anywhere. The SEIS first-job map holds 12 hand-written notes as design input only.

### Occupation context and research data (never posting or employer evidence)

| ID | Source | Locator | Fit | Redistribution |
|---|---|---|---|---|
| O1 | O*NET 31.0 descriptors (T2) | Explorer cluster, AI Skunks project space | Occupation context, labelled with release, scale, N and date | CC BY 4.0 |
| O2 | A New Shape for Work aggregates | `a-new-shape-for-work` @ `89e8228` `research-data/`, `page/data/by-occupation.json` | Research context: a dated (January 2024) category pattern with denominators; 915 occupations, 429 with at least 50 ads | CC BY 4.0 data, aggregates only |
| O3 | Anthropic Economic Index task penetration; Microsoft Working with AI; GPTs-are-GPTs | Catalog and A New Shape for Work sources | Exposure overlays, context only | AEI card says MIT in metadata and CC BY in text (inconsistent); Microsoft CC BY 4.0; GPTs-are-GPTs MIT |
| O4 | AIOE, DAIOE | Research copies | Neither | Research use only, never redistributed (Nik's decision) |
| O5 | Revelio, Lightcast, WRDS products, CRSP, Compustat | WRDS, Explorer | Neither | Licensed; the WRDS AI policy bars rows from AI chats |
| O6 | BLS OEWS May 2025, Projections 2025–35, BLS AI exposure categories | Not held | Future context (wages) | Federal public; bls.gov blocks scripted downloads |

## Data dictionary: where each MCP field would come from

**Job fields.** S = stored, D = derivable, X = the source offers it but our collector drops it, — = absent.

| MCP field | ai-jobs record (P1) | course-track-jobs (P3) | hr-jobs (P4) | Offered by ATS APIs |
|---|---|---|---|---|
| Posting ID | S `id` | S `id` | S `key` (hash) | all |
| Employer ID | S `company_id`, `board` | D (inside `id`) | D (`board`) | slug; SmartRecruiters has a company identifier |
| Original title | S | S | S | all |
| Normalized title | D (matched title not kept) | S (`title_groups`) | D | none |
| Category | S `inferred.title_family` (27) | S `tracks` | S `sub_discipline`, `soc_code` | SmartRecruiters function (X), Recruitee category (X) |
| Location | S `locations`, `country_codes` | S | S `city`, `state`, `places` | all; structured fields partly dropped (X) |
| Eligibility geography | — | D `in_us` (not eligibility) | D (US only) | none, except USAJOBS hiring paths |
| Arrangement | S `employment_type` (not Greenhouse) | X | — | Lever (free text), Ashby, SmartRecruiters, Recruitee, Workable, USAJOBS |
| Co-op, apprenticeship | D (title rule maps to intern) | D | — | none (USAJOBS offering type, partly) |
| Workplace mode | S `workplace` (as stated) | X | S `remote` | Lever, Ashby, SmartRecruiters, Recruitee; Greenhouse only via custom metadata |
| Seniority | S inferred from title | S early-career flag | S `role_word`, `level` (GS grade) | SmartRecruiters, Recruitee (both X) |
| Pay and unit | S Lever, Ashby only | X | S string | Lever, Ashby, Recruitee (X), Greenhouse per-job (X), USAJOBS |
| Link | S `url`, `apply_url` | S | S | all |
| Status | S `open`/`gone` (box only) | D | D, `closes` | Greenhouse deadline (X), Recruitee close date (X), USAJOBS close date |
| First, last observed | S | S first only | S first only | posted date in all |
| Last checked | D per board per day (`boards.json`) | D snapshot date | D run date | none |
| Sponsorship statement | X (ad text hashed) | — | X (read, not stored) | in ad text only |
| Requirements | X (hashed) | — | X | Lever `lists[]`, Recruitee `requirements`, USAJOBS `QualificationSummary` (all text) |

**Company fields.**

| MCP field | ai-jobs (C1) | startup-jobs (C2) | research-jobs entities (C3) | LCA match (F1) |
|---|---|---|---|---|
| Stable ID | S slug | S slug | S `entity_key` | D (company key) |
| Display name | S | S | S | — |
| Legal names, aliases | — | — | S legal entity name | S name and DBA as filed |
| Website, careers URL | D board URL | S (158; 88 careers URLs) | S (partly) | — |
| What it does | — | S one-line summary | S research summaries (labs) | — |
| Industry | S sector, segment (unverified) | S 83 free labels | — | S NAICS as filed |
| Organization type | D weak (sector "nonprofit" 92) | — | **S (34)** | — |
| Size or stage, with date | — | S 5 headcounts | lab member bands only | D positions as a proxy |
| Geography | — | S city with precision | S city | S employer and worksite |
| Verified board pointer | **S (718)** | D (19 vendor-hosted routes) | — | — |

## Restrictions on access and redistribution

| Data | Rule |
|---|---|
| Posting facts (company, title, location, dates, link) | Publishable (Nik, 2026-11-11) |
| Ad text, wherever held | Never served |
| People's names and contact details | Never served |
| FEIN values | Never served, even though DOL publishes them |
| jobs-data index | Public sources in a private repo: Nik decides |
| startup-jobs facts and summaries | Probably servable; confirm with Nik; keep held sources held |
| DOL LCA, USCIS hub, SEC, IRS, BLS | Public records; attribute; label record type |
| O*NET 31.0 | CC BY 4.0 with attribution and a "modified" notice |
| 80 Days mapped H-1B columns | Not approved: mixed record types, no provenance |
| AIOE, DAIOE | Never redistributed |
| Licensed (Revelio, Lightcast, WRDS, CRSP, Compustat) | Never served, never in an AI chat |
| Anything with unknown rights | Not approved for serving |

## Gaps

**Access**
- The DOL, SEC and BLS sites refused scripted requests on 2026-12-08, so their indexes couldn't be re-checked.
- The Mac paths recorded in several manifests (the raw LCA cache, an O*NET subset) no longer exist. The Explorer copies do.
- The USCIS FY2023 export exists only in a private working folder.

**Coverage**
- **Postings:**
  - Tech-heavy ATS boards only. No Workday-class employers, no universities' own systems, no state or local government, and nearly no healthcare.
  - USAJOBS is read only for the HR series, in hr-jobs.
- **Companies:**
  - Organization type exists for 34 employers.
  - Size exists for 5. No company is marked public.
  - Nothing links names to FEIN, CIK, EIN and board.
- **Filings:**
  - Matched LCA only, for about 460 companies.
  - No PERM, no prevailing-wage determinations, no USCIS data after FY2023, and no decisions after 2026-06-30.
- **Requirements:** none at the posting level. Employer patterns exist only in stale research builds.
- **Taxonomy:**
  - No reviewed family layer.
  - ai-jobs families aren't linked to SOC.
  - Releases are mixed: O*NET 30.2 in jobs-data and the lexicon, 31.0 elsewhere.

**Catalog**
- The HAI Research catalog leaves out course-track-jobs, hr-jobs, startup-jobs and jobs-data.
- It never mentions PERM or the USCIS hub.
- Its "Skills Lexicon" link redirects to the renamed Work Lexicon.
- An `ai-jobs-map#repository-layout` anchor doesn't exist.
