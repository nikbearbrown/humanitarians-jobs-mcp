# Recommended contracts: the tools and the JSON they return

*Research draft, 2026-12-08, branch `research/jobs-mcp-data`. **None of these tools exists.** They are proposals, to be checked against [question-bank.md](question-bank.md) and tested with [validation-plan.md](validation-plan.md). Source IDs (P1, T1, C1, F1, …) refer to [source-inventory.md](source-inventory.md). Every example uses fictional employers on `example.org`. Real SOC codes and labels appear where the federal taxonomy is the point. **All counts in examples are illustrative, not measured.***

## Executive summary

**What this is.** The proposed MCP tools, the JSON each one returns, and the rules every response follows. That covers:

- companies, job categories and individual jobs;
- H-1B filing evidence, which is kept separate from everything else;
- requirements;
- handing leads to the ai-jobs companion.

It extends the three pilot tools in [tool-contracts.md](../../tool-contracts.md) rather than replacing them.

**The decision: ship six small tools first.**

| Ships first | Why |
|---|---|
| `list_facets` | Filter choices and coverage, so the assistant never guesses valid values |
| `get_category` | Discovery starts with a category. Ambiguous titles ("analyst", "research scientist") need choices, not merged lists |
| `search_jobs` | Individual openings, with the match mode, each field's basis, and counts of postings excluded because a field is unknown. Can group results by company |
| `get_job` | One posting, with an honest status and dates |
| `get_company` | A company by ID, or by exact name returning candidates. Gives verified board pointers and the categories it hires for |
| `get_leads` | Returns leads and draft watchlist entries in the ai-jobs format. Writes nothing anywhere |

**What waits, and on what.**

| Later tool | Blocked on |
|---|---|
| `search_companies` (by type, size, stage) | Typed company sources wired to company IDs. Only 34 employers are typed today |
| `get_filing_evidence` | Employer matching redone with FEIN help and human review; per-answer coverage |
| `get_occupation_context` | Packaging O*NET 31.0 with attribution. The data is held, so this is the nearest |
| `get_requirements` (posting and employer-pattern layers) | Nik's decision on extracting labels, not text, from ad text at collection time |

**Three rules hold everywhere.**

1. Every response says which snapshot it came from, how it matched, and what it covers.
2. Every noteworthy field says whether it was stated by the source, verified, inferred by a named rule, or unknown.
3. "Found nothing", "outside what we collect" and "something failed" are three different answers.

**One limit found while writing this.** The collector sees about 2,300 to 2,600 new postings and 2,500 to 2,800 removals a day (2026-12-08 and 12-09 summaries). Reloading all 84,000 open postings into D1 every day would exceed the free plan's 100,000 rows written per day once places, categories and index writes are counted. Section 11 proposes weekly snapshots with small daily status updates, measured before anything is claimed.

## 1. Tools, and what ships first

### Options compared

| Option | Tools | For | Against |
|---|---|---|---|
| A. Extend the pilot's three | `list_facets`, `search_jobs`, `get_job` | Smallest surface | Categories and companies get squeezed into job search. "What counts as data engineering?" and "what does this company hire for?" have no natural home. Ambiguous titles can't return choices |
| **B. Pilot + category + company (recommended)** | A, plus `get_category`, `get_company`, `get_leads` | Matches the prompt's two result types and the category-first discovery path. Every tool is backed by data held today | Three more tools to test |
| C. Everything at once | B, plus `search_companies`, `get_filing_evidence`, `get_requirements`, `get_occupation_context` | Answers more questions | Four tools would launch on unreviewed or missing data. Filing answers built on an unreviewed name match could mislead someone making a visa decision |

Option B answers the 18 first-priority questions in the question bank. Option C's extra tools are designed below so the first version doesn't box them in, but they don't ship until their blockers clear.

### Tool list

| Tool | Input (all optional unless marked) | Returns | Ships |
|---|---|---|---|
| `list_facets` | none | Snapshot, coverage, valid filter values with counts, the uncategorized share | First |
| `get_category` | `id` or `query` (≤ 120 characters); none returns the top level | One category with its parent, children, titles and related categories; or a list of choices | First |
| `search_jobs` | `title`, `match`, `category`, `company_id`, `location`, `arrangement`, `workplace`, `seniority`, `first_seen_after`, `posted_after`, `pay_min`, `include_status`, `url`, `group_by`, `page_size`, `cursor` | Job summaries or company groups, with a cursor | First |
| `get_job` | `id` (required), `snapshot_id` | One job record | First |
| `get_company` | `id` or `name` (one of them required) | One company, or candidates when a name matches several | First |
| `get_leads` | `company_ids` (1–10, required), `job_ids` (≤ 10) | `lead.json` objects plus draft `watchlist.json` board entries, always unapproved | First |
| `search_companies` | `organization_type`, `ownership`, `stage`, `size_min`, `industry`, `category`, `location` | Company summaries with a match reason | Later |
| `get_filing_evidence` | `company_id` (required), `role` {`title`, `category`}, `program`, `period` | Filing records by role link, with coverage | Later |
| `get_occupation_context` | `soc` (required) | O*NET context, labelled | Second release |
| `get_requirements` | `job_id`, or `company_id` + `category`; `layer` (required) | Requirements in the ai-jobs format | Later |

**MCP declarations, for every tool:**

- `readOnlyHint: true`, `idempotentHint: true`, `openWorldHint: false`. Tools read the published snapshot only; they never fetch a URL the caller supplies.
- An `outputSchema` per tool. The JSON below goes in `structuredContent`, with a one-line text summary for clients that ignore structured output.
- Inputs are validated against a schema. Unknown fields are rejected; strings are capped at 120 characters and arrays at 10 items.
- No tool has a field for a résumé, profile, applicant identity or gap report.

## 2. The shared envelope

Every successful response has the same top level:

```json
{
  "contract": "jobs-mcp/0.1",
  "snapshot": {
    "id": "2026-12-14",
    "generated_at": "2026-12-14T06:10:00Z",
    "manifest_sha256": "3f9c…(64 hex)"
  },
  "query": {
    "tool": "search_jobs",
    "title": "Senior Data Engineer",
    "match": "normalized",
    "location": { "city": "Boston", "region": "MA", "country": "US" },
    "arrangement": ["full_time"],
    "page_size": 10
  },
  "status": "ok",
  "match": {
    "requested": "normalized",
    "used": "normalized",
    "input": "Senior Data Engineer",
    "normalized": "data engineer",
    "removed": ["senior"],
    "rule": "title-normalize-v1"
  },
  "coverage": {
    "postings": "Open postings on 714 job boards (Greenhouse, Ashby, SmartRecruiters, Lever, Recruitee); 710 read at the last run",
    "not_collected": ["Workday", "iCIMS", "Taleo", "SuccessFactors", "employers' own sites", "USAJOBS outside HR", "Workable (blocked)"],
    "as_of": "2026-12-14T04:41:00Z"
  },
  "excluded": { "arrangement_unknown": 214 },
  "results": [],
  "page": { "size": 10, "returned": 0, "next_cursor": null },
  "notes": []
}
```

| Field | Rule |
|---|---|
| `contract` | `jobs-mcp/<major>.<minor>`. Additive changes bump the minor version; anything that changes meaning bumps the major |
| `snapshot` | Always present. Answers can be checked against the published release with that ID |
| `query` | The validated, normalized request, so the assistant can see how its words were read |
| `match` | Present on title and name searches. `used` can differ from `requested` only by becoming narrower; it never silently widens |
| `coverage` | Present whenever an empty or partial answer could otherwise be misread |
| `excluded` | Counts of rows left out because a filtered field was unknown, one count per filter |
| `notes` | Short, plain cautions, such as "Seniority is inferred from the title" |

**`status` values:**

| Status | Meaning | Example |
|---|---|---|
| `ok` | Results returned | Data engineer jobs in Boston |
| `ok_empty` | Searched everything we hold for this question; nothing matched. `excluded` may show rows left out as unknown | Exact title "Chief Data Plumber" |
| `partial` | Results returned, but part of the request falls outside coverage. `coverage.gaps[]` names the part | Filings for 2022 to 2025, when we hold decisions from 2023-10-02 |
| `out_of_coverage` | Nothing searched: the request falls entirely outside what we collect | Federal data science jobs (USAJOBS is read for HR roles only) |

**Basis of a field.** Each result carries a compact `basis` object for its noteworthy fields. Each value has the form `<basis>[:<rule or source>]`, where the basis is one of:

- `source_stated`: the source said it;
- `verified`: independently checked, with the method named;
- `inferred`: derived by a named, versioned rule;
- `unknown`: not held. The field's value is `null`.

Example: `{"arrangement": "source_stated:ashby", "seniority": "inferred:seniority-v1", "place": "inferred:place-parse-v1", "category": "inferred:soc-index-exact@8bee7ca"}`.

**Match modes:**

| Mode | What it does | Default |
|---|---|---|
| `exact` | The original title, normalized only by Unicode NFC, casefolding and collapsed whitespace, equals the input | |
| `normalized` | Also removes one leading level word (senior, junior, sr, jr) and one trailing work-mode qualifier, as jobs-data's `search_jobs.py` does | Yes |
| `category` | Every posting placed in the category, whatever its title. Each result says how it was placed | |
| `fuzzy` | Opt-in only. Never mixed into an exact or normalized list; every fuzzy result says `match: fuzzy`. Not in the first version | |

## 3. Errors

Errors use MCP's `isError: true` with a structured body, and never include `results`:

```json
{
  "contract": "jobs-mcp/0.1",
  "error": {
    "code": "invalid_input",
    "message": "Unsupported value for 'seniority'.",
    "field": "seniority",
    "allowed": ["intern", "entry", "mid", "senior", "staff", "manager", "director", "exec"],
    "retryable": false
  }
}
```

| Code | When | Retryable |
|---|---|---|
| `invalid_input` | Bad value, unsupported filter (named in `field`), oversized input, or a forbidden field | No |
| `not_found` | A job or company ID that isn't in the snapshot. The current snapshot ID is included | No |
| `snapshot_unavailable` | The snapshot the caller asked for is no longer loaded | No; repeat without `snapshot_id` |
| `cursor_mismatch` | The cursor belongs to another snapshot or other filters | No; restart the search |
| `source_unavailable` | D1 couldn't be reached or timed out | Yes |
| `quota_exceeded` | A rate limit or daily allowance was reached | Yes, later; `retry_after` when known |
| `internal` | Anything unexpected. Logged with the tool name, never the arguments | Yes, once |

An unsupported filter is `invalid_input`, not an empty result. For example, asking for `organization_type` before company typing ships makes the gap visible instead of returning large companies.

## 4. Job category

`get_category { "id": "soc2018:15-1240" }`

```json
{
  "contract": "jobs-mcp/0.1",
  "snapshot": { "id": "2026-12-14" },
  "status": "ok",
  "category": {
    "id": "soc2018:15-1240",
    "level": "soc_broad",
    "label": "Database and Network Administrators and Architects",
    "taxonomy": {
      "name": "SOC",
      "version": "2018",
      "titles_from": ["BLS SOC 2018 direct-match titles", "O*NET 30.2 alternate and reported titles"],
      "index_revision": "jobs-data@8bee7ca"
    },
    "parent": { "id": "soc2018:15-1200", "label": "Computer Occupations" },
    "children": [
      { "id": "soc2018:15-1241", "label": "Computer Network Architects" },
      { "id": "soc2018:15-1242", "label": "Database Administrators" },
      { "id": "soc2018:15-1243", "label": "Database Architects" },
      { "id": "soc2018:15-1244", "label": "Network and Computer Systems Administrators" }
    ],
    "families": [
      { "id": "hai-family:data_ai", "label": "Data and AI", "reviewed": false, "source": "jobs-data entry_stem.py SOC_FAMILY" }
    ],
    "titles": [
      { "title": "data engineer", "source": "O*NET 30.2", "also_in": ["soc2018:15-2040", "soc2018:15-2050"] }
    ],
    "titles_total": 212,
    "related_not_equivalent": [
      { "id": "soc2018:15-2050", "label": "Data Scientists", "reason": "Shares the title 'data engineer' in the index; a different occupation" }
    ],
    "counts": {
      "open_postings": 318,
      "placed_by": { "title_exact": 201, "title_phrase": 117 },
      "denominator": { "open_postings": 84651, "with_any_category": 43472 },
      "filters": {}
    }
  },
  "notes": ["The family layer above SOC hasn't been reviewed."]
}
```

- **IDs.** `soc2018:<code>` for SOC levels and `hai-family:<slug>` for the family layer. IDs never change meaning; a new taxonomy version gets new IDs.
- **Titles.** Each has its source. A title in several categories lists the others in `also_in`, so ambiguity stays visible. Long lists are paged (`titles_total`, `titles_cursor`).
- **Counts.** Always shown with the snapshot, the filters, the denominator and how postings were placed. Never a bare number.
- **Fit.** No field says anything about an applicant's fit.

**Choices for an ambiguous query.** `get_category { "query": "analyst" }`:

```json
{
  "status": "ok",
  "match": { "used": "exact", "input": "analyst" },
  "choices": [
    { "id": "soc2018:33-3020", "label": "Detectives and Criminal Investigators", "via": "title 'analyst' in index" },
    { "id": "…", "label": "…", "via": "…" }
  ],
  "choices_total": 5,
  "notes": ["'Analyst' maps to 5 occupation groups. Pick one, or search the exact title."]
}
```

## 5. Individual job

### `search_jobs`

Request:

```json
{
  "title": "Senior Data Engineer",
  "match": "normalized",
  "location": { "city": "Boston", "region": "MA", "country": "US" },
  "arrangement": ["full_time"],
  "workplace": ["hybrid"],
  "page_size": 10
}
```

One result (the envelope is in section 2):

```json
{
  "id": "ashby:example-health-data:7f3c2a90",
  "company": { "id": "example-health-data", "name": "Example Health Data (fictional)" },
  "title": "Senior Data Engineer",
  "title_normalized": "data engineer",
  "match_reason": "Normalized title equals 'data engineer' after removing 'senior'",
  "categories": [
    { "id": "soc2018:15-1240", "via": "title_exact" },
    { "id": "soc2018:15-2040", "via": "title_exact" },
    { "id": "soc2018:15-2050", "via": "title_exact" }
  ],
  "locations": ["Boston, MA, United States"],
  "place": [{ "city": "Boston", "region": "MA", "country": "US" }],
  "eligibility_geography": null,
  "workplace": "hybrid",
  "arrangement": { "schedule": "full_time", "contract_type": null, "program": null },
  "seniority": "senior",
  "pay": { "min": 150000, "max": 175000, "currency": "USD", "interval": "year" },
  "url": "https://example.org/jobs/7f3c2a90",
  "posting_status": "open_as_of_check",
  "verification_method": "board_api_listing",
  "first_seen": "2026-11-30",
  "last_observed": "2026-12-14T04:41:00Z",
  "last_checked": "2026-12-14T04:41:00Z",
  "basis": {
    "workplace": "source_stated:ashby",
    "arrangement": "source_stated:ashby",
    "seniority": "inferred:seniority-v1",
    "place": "inferred:place-parse-v1",
    "pay": "source_stated:ashby",
    "eligibility_geography": "unknown",
    "categories": "inferred:soc-index-exact@8bee7ca"
  }
}
```

**Grouped by company.** With `"group_by": "company"` (question 8), `results` holds company groups instead of jobs:

```json
{ "company": { "id": "example-health-data", "name": "Example Health Data (fictional)" }, "matching_jobs": 3, "sample_job_ids": ["ashby:example-health-data:7f3c2a90"] }
```

The page then counts companies, ordered by number of matching jobs, then company ID.

### Field rules

| Field | Rule |
|---|---|
| `id` | `provider:board:source_id`, as in ai-jobs. Stable across runs |
| `title`, `title_normalized` | Original as stated; normalized by the named rule |
| `categories` | Every placement, each with `via`: `title_exact`, `title_phrase` or `family_rule`. Several placements stay visible |
| `place` | Parsed from the stated locations at release time. Unparsed text gives `place: []` and `basis.place: unknown`. Ashby gives no country, so it comes from parsing |
| `eligibility_geography` | Who may apply from where. `null` / `unknown` until a source states it. A US location doesn't mean US applicants are accepted |
| `workplace` | `onsite`, `hybrid`, `remote` or `null`. Stated by Lever, Ashby, SmartRecruiters and Recruitee. For Greenhouse it can only be inferred from location text, and the basis says so |
| `arrangement` | Three separate parts, so schedule, contract type and program never blur: `schedule` (`full_time`, `part_time`), `contract_type` (`permanent`, `contract`, `temporary`, `fixed_term`) and `program` (`internship`, `co_op`, `apprenticeship`). Each is `null` when unknown. The ai-jobs `employment_type` maps as follows: `full_time` and `part_time` → schedule; `contract` and `temporary` → contract type; `intern` → program `internship`; `other` → all `null`, with a note. Co-op and apprenticeship are only ever inferred from the title, and labelled that way |
| `arrangement` filter | Flat labels: `full_time`, `part_time`, `contract`, `temporary`, `fixed_term`, `internship`, `co_op`, `apprenticeship`. Several labels match any of them. A row whose matching part is unknown is excluded and counted |
| `seniority` | Inferred from the title (rule `seniority-v1`) unless the source states a level. The rule's values are `intern`, `entry`, `mid`, `senior`, `staff`, `manager`, `director` and `exec`, or `null` when the title doesn't say. It files co-op and apprentice titles under `intern`, so `seniority` is never used to tell those apart. SmartRecruiters' `experienceLevel` is dropped by the collector today |
| `pay` | Lever and Ashby only today. Units are never converted. `pay_min` compares the range maximum against the floor, in the same currency and interval only |
| `posting_status` | See the next table |

### Posting status

| Value | Meaning | Default search |
|---|---|---|
| `open_as_of_check` | The board's API listed this posting at the last successful read of that board (`last_checked`) | Included |
| `not_rechecked` | Last listed at `last_observed`, but the board hasn't loaded since. This covers boards that failed or were dropped: 1,183 postings on 2026-12-08, plus every Workable posting while it's blocked | Only with `include_status` |
| `removed_from_board` | The board loaded at `last_checked` and no longer lists the posting. This doesn't confirm the role closed: it may be reposted under a new ID | No |
| `unverified` | Reserved for an exact-URL check that couldn't confirm the posting, for example a redirect to the generic careers board (`verification_method: exact_url_redirected_to_generic_board`, as in the pilot contract). The collector doesn't check URLs today, so the first version never produces it | Only with `include_status` |

- **`last_checked`** is stored per board, once a day. Only new postings and status changes are written per posting (see section 11).
- **`last_verified`** in the pilot contract equals `last_observed` here, because the board's API is the exact source for the posting ID. It's kept as a field name for compatibility.

### `get_job`

`get_job` returns the same fields as a search result, plus:

```json
{
  "apply_url": "https://example.org/jobs/7f3c2a90/apply",
  "department": "Data Platform",
  "posted_at": "2026-11-28",
  "posting_sponsorship": { "statement": "unknown", "basis": "unknown", "reason": "Ad text isn't held" },
  "requirements": { "status": "not_held" },
  "duplicate_group": null,
  "provenance": { "collector": "ai-jobs 0.1.0", "source_url": "https://api.ashbyhq.com/posting-api/job-board/example-health-data", "board_verified_by": "board_name_match" }
}
```

An ID absent from the current snapshot returns `not_found` with the snapshot ID. A `snapshot_id` that's no longer loaded returns `snapshot_unavailable`. The two are never merged.

## 6. Company

`get_company { "id": "example-health-data" }`

```json
{
  "contract": "jobs-mcp/0.1",
  "snapshot": { "id": "2026-12-14" },
  "status": "ok",
  "company": {
    "id": "example-health-data",
    "name": "Example Health Data (fictional)",
    "legal_names": [],
    "aliases": [],
    "website": null,
    "careers_url": "https://example.org/careers",
    "description": { "text": null, "basis": "unknown" },
    "industries": [],
    "organization_type": [],
    "ownership": null,
    "stage": null,
    "size": null,
    "geography": [],
    "boards": [
      {
        "provider": "ashby",
        "board": "example-health-data",
        "verified_by": "board_name_match",
        "last_read": "2026-12-14T04:41:00Z",
        "read_ok": true,
        "open_postings": 12
      }
    ],
    "categories": [
      { "id": "soc2018:15-1240", "support": "current_postings", "count": 3, "as_of": "2026-12-14" },
      { "id": "soc2018:15-2050", "support": "current_postings", "count": 2, "as_of": "2026-12-14" }
    ],
    "basis": {
      "description": "unknown",
      "organization_type": "unknown",
      "ownership": "unknown",
      "stage": "unknown",
      "size": "unknown"
    }
  }
}
```

**Labels are independent and may overlap.** Organization type, ownership, stage, size and industry are separate fields. Each list item has its own basis, source and date:

```json
"organization_type": [
  { "label": "nonprofit", "basis": "verified:irs-eo-bmf", "source_url": "https://www.irs.gov/…", "as_of": "2026-11-01" },
  { "label": "hospital", "basis": "source_stated:research-jobs", "as_of": "2026-11-22" }
],
"size": { "employees_min": 1000, "employees_max": 4999, "scope": "worldwide", "as_of": "2025-12-31", "source": "…", "basis": "source_stated" }
```

| Field | Values | Today |
|---|---|---|
| `organization_type` | `for_profit`, `nonprofit`, `university`, `hospital`, `government`, `research_institute` | 34 employers (C3) |
| `ownership` | `public_company`, `private`, `subsidiary`, `government` | None |
| `stage` | `startup`, `growth`, `established`, with a written definition Nik approves | None |
| `size` | Employee range with scope and date | 5 headcounts (C2) |
| `industries` | Labels with their source; free labels stay marked as free | C2 labels (158 companies), C1 sectors (unverified, not served) |
| `description` | A reviewed one-line summary with its source | C2 (158 companies) |
| `categories[].support` | `current_postings`, `historical_postings`, `filings_only`, `other_source` | Current postings |
| `boards[].verified_by` | `board_name_match`, `ads_mention_company` | 718 boards (C1) |

**Name lookup.** `get_company { "name": "Dunkin'" }` matches the exact normalized display name and reviewed aliases only. When several companies match, it returns candidates and no company:

```json
{
  "status": "ok",
  "match": { "used": "exact", "input": "Dunkin'", "normalized": "dunkin" },
  "candidates": [
    { "id": "…", "name": "…", "matched_on": "display_name", "board": "smartrecruiters/…" },
    { "id": "…", "name": "…", "matched_on": "alias" }
  ],
  "notes": ["More than one company matches. Call again with an id."]
}
```

Zero matches returns `not_found`, never a fuzzy guess.

## 7. Requirements and the handoff to the private gap analysis

**The boundary.** The server returns the public side only: what a posting, an employer's recent postings, or an occupation asks for. The person's assistant:

1. turns their CV into a private career record with the ai-jobs `cv-to-json` skill, and has the person review it;
2. calls `get_requirements`;
3. compares the two on the person's own machine with `python3 -m aijobs.career gap`.

The server never receives the profile or the gap report.

**The format is the ai-jobs format.** `get_requirements` returns a document that the ai-jobs checker (`aijobs/career.py` at `085e754`; unchanged at `329fbcf`) loads as is:

- `schema_version: 1`.
- A public HTTPS `source_url`.
- `checked_at`.
- `requirements[]`, each with:
  - `id`;
  - `kind`: `knowledge`, `skill`, `ability`, `experience`, `education` or `credential`;
  - a canonical `key`;
  - `text`: a permitted summary, never the ad's wording;
  - `scope`: `posting_stated`, `company_pattern`, `occupation_context` or `inferred`;
  - `level`: `required`, `preferred` or `not_specified`;
  - `locator`;
  - `min_months`, for experience only.

The checker ignores extra fields, so the MCP adds `contract`, `snapshot_id`, `job_id`, `posting_status`, `key_set`, `basis` and, for patterns, a `pattern` object.

**Alternatives are kept, on purpose.** When a posting states "a degree **or** equivalent experience", the item carries an `alternatives` array exactly as stated. The checker then refuses the document ("review alternative requirements manually before comparison"). That refusal is the design: a person decides how the alternatives apply before any comparison. The MCP never flattens alternatives to make the checker accept them.

**Layers never mix.** Each call returns one `layer`. Items outside `posting_stated` are reported by the checker as `context_only` and never counted as gaps.

- **Company patterns** carry the numerator, the denominator, the window, the filters, and the count of postings without requirement data.
- **Small samples are withheld.** A pattern with fewer than 5 postings behind it is withheld, with the reason given (the threshold is proposed).

**Keys must be shared.** Exact keys only match when the MCP and the career record use the same vocabulary. The proposal is a published, versioned key list (`key_set: "jobs-mcp-keys/0.1"`) that `cv-to-json` also uses. Until it exists, the checker's exact matching will under-match. Its own note already says "Not documented does not mean absent".

### Worked synthetic example

This is what the person's assistant would hand to the checker: one exact posting's stated items, plus one employer-pattern item and one occupation item, merged by the assistant and labelled by scope. All of it is fictional. It was run through `career.py gap` on 2026-12-08 with a fictional career record; the results follow.

```json
{
  "schema_version": 1,
  "contract": "jobs-mcp/requirements-0.1",
  "snapshot_id": "synthetic-demo",
  "job_id": "synthetic:example-health-data:1001",
  "source_url": "https://example.org/jobs/1001",
  "checked_at": "2026-12-08",
  "posting_status": "open_as_of_check",
  "key_set": "jobs-mcp-keys/0.1",
  "requirements": [
    {
      "id": "r1", "kind": "skill", "key": "sql",
      "text": "SQL (required; permitted summary, not the ad's wording).",
      "scope": "posting_stated", "level": "required", "basis": "source_stated",
      "locator": "Requirements, item 1"
    },
    {
      "id": "r2", "kind": "experience", "key": "data pipelines",
      "text": "Two years building data pipelines (required).",
      "scope": "posting_stated", "level": "required", "basis": "source_stated",
      "locator": "Requirements, item 2", "min_months": 24
    },
    {
      "id": "r3", "kind": "skill", "key": "workflow orchestration",
      "text": "Workflow orchestration tools (preferred).",
      "scope": "posting_stated", "level": "preferred", "basis": "source_stated",
      "locator": "Preferred, item 1"
    },
    {
      "id": "r4", "kind": "skill", "key": "cloud data warehouse",
      "text": "Named in 14 of 22 of this employer's data engineering postings, last 90 days.",
      "scope": "company_pattern", "level": "not_specified", "basis": "inferred",
      "locator": "Employer pattern, 2026-09-09 to 2026-12-08",
      "pattern": { "numerator": 14, "denominator": 22, "window_days": 90,
                   "filters": { "company_id": "example-health-data", "category": "soc2018:15-1240" },
                   "postings_without_requirement_data": 3 }
    },
    {
      "id": "r5", "kind": "education", "key": "bachelor's degree",
      "text": "Most incumbents in the occupation report a bachelor's degree (O*NET 31.0, survey distribution).",
      "scope": "occupation_context", "level": "not_specified", "basis": "source_stated",
      "locator": "O*NET 31.0 Education, 15-1243.00",
      "source": { "name": "O*NET 31.0", "licence": "CC BY 4.0", "modified": true }
    }
  ]
}
```

The fictional career record has three claims:

- SQL, confirmed;
- 4 documented months of pipeline work, confirmed;
- workflow orchestration, still pending the owner's review.

The checker returned (abridged):

| Item | What it tests | Checker status | What the assistant says |
|---|---|---|---|
| r1 SQL, required | A required, documented match | `documented_match` (claim c1) | Documented. Use the confirmed fact in the résumé |
| r2 two years, required | An unproven duration | `needs_duration_evidence` (c2 shows 4 months) | The record shows 4 months. Is there more pipeline work not yet captured? If not, it's a real shortfall: name a project that would add evidence |
| r3 orchestration, preferred | A preferred item the person might substantiate | `unreviewed_evidence` (c3 pending) | There's a claim waiting for your review. Confirm it with its evidence, or drop it |
| r4 employer pattern | A company signal, not a posting requirement | `context_only` | Common at this employer (14 of 22 postings), but this posting doesn't ask for it. Not a gap |
| r5 occupation context | An occupation signal | `context_only` | Typical in the occupation, but not evidence about this employer or opening. Not a gap |

Adding a sixth item with `"alternatives"` ("a bachelor's degree **or** equivalent experience") made the checker refuse the whole document with "review alternative requirements manually before comparison", as intended. The files used are in the session scratchpad, not the repo. Copying them into `docs/examples/` is one of the decisions below.

## 8. Filing evidence and sponsorship statements (later)

Four things stay apart. They're never merged into a single "sponsors" flag:

1. **The posting's own statement**, on the job record:

   ```json
   "posting_sponsorship": {
     "statement": "unknown",
     "basis": "unknown",
     "locator": null,
     "checked_at": null,
     "reason": "Ad text isn't held"
   }
   ```

   `statement` takes one of five values: `offered`, `not_offered`, `conditional`, `not_stated` or `unknown`. In the first version every posting is `unknown`, never `not_stated`, because nobody read the text.

2. **DOL LCA records**, from `get_filing_evidence`.
3. **USCIS petition aggregates**: a separate `record_type`, with its own fiscal year and definitions.
4. **Cap-exempt evidence**: a company field with its own basis. Inferred from employer type unless a determination is cited.

`get_filing_evidence { "company_id": "example-health-data", "role": { "title": "data engineer", "category": "soc2018:15-1240" } }`:

```json
{
  "contract": "jobs-mcp/0.1",
  "snapshot": { "id": "2026-12-14" },
  "status": "ok",
  "result": "records_found",
  "employer": {
    "company_id": "example-health-data",
    "filer_names": [{ "name": "EXAMPLE HEALTH DATA INC", "as_filed": true }],
    "match": { "method": "exact_normalized_name", "relationship": "same_entity", "reviewed": false, "reviewed_on": null }
  },
  "coverage": {
    "record_types": ["dol_lca"],
    "programs_as_filed": ["H-1B"],
    "decision_dates": { "from": "2023-10-02", "to": "2026-06-30" },
    "source_files": "DOL OFLC LCA disclosure, FY2024 Q1 to FY2026 Q3 (FY2026 Q3 is cumulative from October 2025)",
    "not_held": ["PERM", "prevailing-wage determinations", "USCIS petitions", "LCA decisions after 2026-06-30", "LCA decisions before 2023-10-02"]
  },
  "summary": {
    "employer_wide": { "records": 41, "certified": 37, "certified_withdrawn": 2, "withdrawn": 1, "denied": 1 },
    "role_linked": { "title_exact": 3, "normalized_role": 2, "soc_match": 6, "related": 4 }
  },
  "records": [
    {
      "record_type": "dol_lca",
      "case_number": "I-200-00000-000000 (synthetic)",
      "program_as_filed": "H-1B",
      "filing_title": "Data Engineer II",
      "soc": { "code": "15-1243", "title": "Database Architects" },
      "role_link": "normalized_role",
      "role_link_reason": "Filing title normalizes to 'data engineer'; SOC 15-1243 is in the posting's category",
      "warnings": [],
      "worksite": { "city": "Boston", "state": "MA" },
      "received": "2025-03-03",
      "decision": "2025-03-10",
      "outcome_as_reported": "Certified",
      "wage_level": "II",
      "source": { "file": "LCA_Disclosure_Data_FY2025_Q2", "row_key": "case_number" }
    }
  ],
  "page": { "size": 10, "returned": 1, "next_cursor": null },
  "cautions": [
    "An LCA is a labour-condition filing with DOL. It is not a petition, an approval or a hire.",
    "Filing history doesn't show whether this employer will sponsor for this opening. The posting's own statement is reported separately.",
    "Employer matched by exact name, not yet reviewed."
  ]
}
```

**`role_link`, from strongest to weakest:**

| Value | Rule |
|---|---|
| `title_exact` | The filing title equals the posting title under exact normalization. If the filing's SOC differs from the posting's categories, the record carries the warning `soc_differs` and is **not** upgraded |
| `normalized_role` | The titles are equal after the shared title normalization |
| `soc_match` | The titles differ, but the filing's SOC is inside the posting's category |
| `related` | The filing's SOC is in a category listed as related-but-not-equivalent |
| `unmatched` | None of the above. Counted employer-wide only |

Duties aren't in LCA data, so no link claims to match duties.

**`result` values:**

| Value | Meaning |
|---|---|
| `records_found` | At least one record for the matched employer within coverage |
| `no_record_in_coverage` | The employer is matched to a filer, and nothing falls within the stated coverage |
| `no_coverage` | The question is about a program or period we don't hold, such as PERM, or decisions after 2026-06-30 |
| `unmatched` | The company isn't linked to any filer, or the only candidate is a relationship we haven't verified (parent, subsidiary, franchisee). The reason is stated |

Parent filings are never attached to a subsidiary's job. Matched names that are franchisees of a brand (the "Dunkin" case in F1) are `unmatched` until reviewed.

**Fields deliberately left out:** FEIN, employer contact and attorney columns, and the wage as a filter. FEIN is used inside the matching process only and never returned.

## 9. Handing leads to the ai-jobs companion

`get_leads { "company_ids": ["example-health-data"], "job_ids": ["ashby:example-health-data:7f3c2a90"] }` returns two things for the person's own private repository:

- `lead.json` objects in the shape of ai-jobs' `docs/examples/lead.json`;
- draft board entries in the shape of `docs/examples/watchlist.json`.

The server writes nothing, starts no collection and keeps no record of the request.

```json
{
  "contract": "jobs-mcp/0.1",
  "snapshot": { "id": "2026-12-14" },
  "status": "ok",
  "leads": [
    {
      "schema_version": 1,
      "snapshot_id": "2026-12-14",
      "observed_at": "2026-12-14T04:41:00Z",
      "company": {
        "id": "example-health-data",
        "name": "Example Health Data (fictional)",
        "employer_type": "unknown",
        "type_evidence_url": null,
        "careers_url": "https://example.org/careers"
      },
      "posting": {
        "title": "Senior Data Engineer",
        "url": "https://example.org/jobs/7f3c2a90",
        "status": "open_as_of_check",
        "current_sponsorship_statement": null
      },
      "filing_evidence": {
        "program": "H-1B",
        "source_url": "https://www.dol.gov/agencies/eta/foreign-labor/performance",
        "legal_employer_match": "unknown",
        "role_match": "unknown",
        "coverage": "Filing evidence isn't served yet"
      },
      "notes": "Board verified by board-name match. Employer type unknown. Sponsorship statement not held."
    }
  ],
  "watchlist_boards": [
    {
      "company_id": "example-health-data",
      "company": "Example Health Data (fictional)",
      "provider": "ashby",
      "slug": "example-health-data",
      "evidence_url": "https://example.org/careers",
      "approved": false
    }
  ],
  "unsupported_boards": [],
  "notes": [
    "Approve a board only after checking it against the employer's own careers page.",
    "The personal collector reads Greenhouse, Lever and Ashby only; other providers are listed in unsupported_boards."
  ]
}
```

- **Approval stays with the person.** `approved` is always `false`. The ai-jobs skill says never to let a model-suggested slug start collection.
- **Unsupported providers.** The personal collector supports Greenhouse, Lever and Ashby (`aijobs/personal.py`). SmartRecruiters and Recruitee boards go in `unsupported_boards`, with the reason.
- **Unknowns stay visible.** Fields the server can't evidence keep the example's `null` / `"unknown"` values, never a guess.
- **`employer_type`** is filled only when exactly one organization type is known, with its evidence URL.
- **Field names on our side.** The lead's `posting.status` uses this contract's status values, because ai-jobs doesn't fix them. If ai-jobs later fixes a vocabulary, map to it there.

## 10. Partial and unknown results

| Situation | Response |
|---|---|
| Search ran; nothing matched | `status: ok_empty`, with `coverage`. `excluded` counts if a filter dropped unknowns |
| Everything matching was excluded as unknown | `status: ok_empty` with, for example, `excluded: { "arrangement_unknown": 214 }` and a note. It's not the same as "no jobs" |
| The request is outside collection | `status: out_of_coverage`, with `coverage.gaps` naming the gap |
| Part of the request is outside collection | `status: partial`; results for the covered part; `coverage.gaps` for the rest |
| A filter isn't offered yet | `invalid_input`, with `field` naming it |
| A field isn't held for a record | The field is `null`, with `basis: unknown`, plus `reason` where useful ("Ad text isn't held") |
| Requirements not held | `requirements: { "status": "not_held" }`. Never an empty list |
| Filing question outside the programs or dates held | `result: no_coverage`. Never `no_record_in_coverage` |
| The source failed | `source_unavailable` error. Never an empty result |

## 11. Serving on D1: indexes, pagination and budget

All of this is a proposal. Nothing is claimed about fitting the free plan until the validation pilot measures it.

**Tables (sketch).**

```sql
CREATE TABLE snapshot (id TEXT PRIMARY KEY, generated_at TEXT, manifest_sha256 TEXT, state TEXT);  -- loading | active | retired
CREATE TABLE board (snapshot_id TEXT, provider TEXT, board TEXT, company_id TEXT, verified_by TEXT,
                    last_read TEXT, read_ok INTEGER, PRIMARY KEY (snapshot_id, provider, board)) WITHOUT ROWID;
CREATE TABLE job (snapshot_id TEXT, job_id TEXT, company_id TEXT, provider TEXT, board TEXT,
                  title TEXT, title_key TEXT, title_norm TEXT,
                  schedule TEXT, contract_type TEXT, program TEXT, workplace TEXT, seniority TEXT,
                  pay_min REAL, pay_max REAL, pay_currency TEXT, pay_interval TEXT,
                  url TEXT, posting_status TEXT, first_seen TEXT, last_observed TEXT, basis TEXT,
                  PRIMARY KEY (snapshot_id, job_id)) WITHOUT ROWID;
CREATE TABLE job_place (snapshot_id TEXT, job_id TEXT, country TEXT, region TEXT, city TEXT);
CREATE TABLE job_category (snapshot_id TEXT, job_id TEXT, category_id TEXT, via TEXT);
CREATE TABLE company (snapshot_id TEXT, company_id TEXT, record TEXT, PRIMARY KEY (snapshot_id, company_id)) WITHOUT ROWID;
CREATE TABLE company_name (snapshot_id TEXT, name_norm TEXT, company_id TEXT, kind TEXT);
CREATE TABLE category (taxonomy TEXT, category_id TEXT, record TEXT, PRIMARY KEY (taxonomy, category_id)) WITHOUT ROWID;
CREATE TABLE category_title (title_norm TEXT, category_id TEXT, source TEXT);
CREATE TABLE facet_count (snapshot_id TEXT, facet TEXT, value TEXT, n INTEGER);

CREATE INDEX job_by_title_key ON job (snapshot_id, title_key, posting_status, last_observed DESC, job_id);
CREATE INDEX job_by_title_norm ON job (snapshot_id, title_norm, posting_status, last_observed DESC, job_id);
CREATE INDEX job_by_company ON job (snapshot_id, company_id, posting_status, last_observed DESC, job_id);
CREATE INDEX job_by_url ON job (snapshot_id, url);
CREATE INDEX place_lookup ON job_place (snapshot_id, country, region, city, job_id);
CREATE INDEX category_jobs ON job_category (snapshot_id, category_id, job_id);
CREATE INDEX company_by_name ON company_name (snapshot_id, name_norm);
CREATE INDEX title_lookup ON category_title (title_norm);
```

**Queries.**

- Every query is parameterized and starts from an index. No query runs without at least one of title, category, company, URL or place.
- A bare `list_facets` reads `facet_count` only.
- `rows_read` is taken from D1's `meta` on every call and logged with the tool name.

**A broad title plus a city may scan many rows.** "Software engineer" in Boston means reading all software engineer rows before the place filter. Measure first. If it's too many, the fix is a denormalized primary-place column in the job index, not a cap that silently truncates.

**Pagination.**

- Keyset order: `last_observed DESC, job_id ASC`. Company groups use match count, then company ID.
- Page size: 1 to 25, default 10.
- The cursor is opaque. It encodes the snapshot ID, a hash of the normalized filters, and the last sort key, and is signed with a Worker secret.
- A cursor from another snapshot or other filters gets `cursor_mismatch`.

**Response budget.** Ten job summaries are about 6 to 8 KB at the field list above. That's an estimate to replace with the measured size per tool in the pilot's benchmark file. Long lists inside a record (category titles, filing records) are paged, never inlined whole.

**The write budget, which sets the refresh plan.**

- The daily collector run sees about 2,300 to 2,600 new postings and 2,500 to 2,800 removals (2026-12-08: 2,567 and 2,773; 2026-12-09: 2,338 and 2,554).
- A full reload writes at least 84,000 job rows, plus places, categories and index entries, against a free allowance of 100,000 rows written a day. It doesn't fit.
- **Proposal:**
  - Publish a weekly full snapshot, loaded in batches over several days into a `loading` snapshot, then switched to `active`. The previous snapshot is kept for rollback while the database stays under 500 MB.
  - Between snapshots, apply small daily updates to the active snapshot:
    - insert new postings;
    - change status for removals and boards that failed;
    - update one `board.last_read` row per board.
  - That's roughly 5,000 posting writes plus 714 board writes, plus index entries. **Measure it.**
- `snapshot.id` then names the weekly base, and `as_of` gives the latest daily update. A cursor stays valid across daily updates within one base, because keyset ordering tolerates inserts.
- **Smaller fallback:** the pilot can start with a smaller approved slice, as [architecture.md](../../architecture.md) already suggests, for example US postings with a category.

## 12. Decisions needed

| Decision | Who | Unblocks |
|---|---|---|
| Publish a facts-only posting release, and fix the dated file that leaves out 1,183 carried-forward postings | Nik | All first-version tools |
| Serve the jobs-data title index, which holds public BLS and O*NET content but sits in a private repo | Nik | `get_category`, category search |
| Approve the family layer above SOC, starting from the 11 `entry_stem` families | Nik | Family browsing |
| Weekly snapshots plus daily updates, or a smaller slice first | Nik, after measurement | Refresh plan |
| A rule for extracting labels (not text) from ads at collection time: sponsorship statement, arrangement, requirements | Nik | Questions 29, 36, 37 and the requirements layers |
| A definition of "startup" and "established", and which size source to use | Nik | `search_companies` stage and size |
| Re-matching employers with FEIN help, and who reviews matches | Nik and a reviewer | `get_filing_evidence` |
| A shared requirement key list with the ai-jobs `cv-to-json` skill | Nik and ai-jobs | Exact matching in the gap check |
| Copy the worked example files into `docs/examples/` here, or into ai-jobs | Nik | A reusable test fixture |
