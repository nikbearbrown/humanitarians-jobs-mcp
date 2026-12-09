# Validation plan: a hand-checked, rerunnable pilot

*Research draft, 2026-12-08, branch `research/jobs-mcp-data`. Nothing here has been run, because the tools don't exist yet. Field names and status values follow [recommended-contracts.md](recommended-contracts.md). Question numbers refer to [question-bank.md](question-bank.md); source IDs (P1, F1, …) to [source-inventory.md](source-inventory.md).*

## Executive summary

**What this is.** The test set a person checks by hand before the first Jobs MCP version is called working, and the way to rerun it against every later build.

**Why read it.** The risky parts of this server aren't the happy paths. They're the cases where it would be easy to sound right while being wrong:

- a parent company's filing used for a subsidiary's job;
- a brand's franchisees counted as the brand;
- a period we don't hold reported as "no filings";
- a posting from a board that failed to load reported as open;
- an unsupported filter answered with an empty list;
- a failed query reported as zero results.

Each of those has a case here. Several come straight from what the inventory found in our data.

**What it decides.**

- **One frozen snapshot and 86 cases in a single file.** 61 test the first version directly. The other 25 test later tools; until those ship, they check the honest fallback. Each case has a hand-checked expected answer and the name of the person who checked it.
- **Expected answers state properties,** such as "must not include X" or "status must be `not_rechecked`", not exact result lists. So the cases survive small changes in the data.
- **Two independent checkers for employer identity and filing evidence,** because those cases are the most likely to mislead someone making a visa decision.
- **Release checks before tool checks.** Some failures are in the data, not the server. One example: the dated file leaves out 1,183 open postings from boards that failed to load.
- **Measured on every run:** CPU time, D1 rows read, and D1 rows written per load. Misses are kept, never overwritten. Nothing is claimed about the free plan until a full run is measured.

**What it doesn't do.** It doesn't test applicant fit, legal eligibility or hiring outcomes. The server doesn't produce those.

## How the pilot works

1. **Freeze a snapshot.** Pick one published release (for example `2026-12-14`) and record its ID and manifest hash in `validation/snapshot.json`. Every case runs against it, so expected answers don't drift with the daily data. Daily updates are tested separately, in group J.
2. **Write the cases** in `validation/cases.jsonl`, one JSON object per line:

   ```json
   {"id": "title-03", "area": "title-search",
    "question": "Show me Senior Data Engineer jobs in Boston",
    "calls": [{"tool": "search_jobs", "args": {"title": "Senior Data Engineer", "location": {"city": "Boston", "region": "MA", "country": "US"}}}],
    "expect": {"match.used": "normalized", "match.normalized": "data engineer", "match.removed": ["senior"], "status": ["ok", "ok_empty"]},
    "must_not": ["results[*].match_reason contains 'fuzzy'"],
    "checked_by": "", "checked_on": "", "notes": ""}
   ```

3. **Hand-check** each expected answer against the source:
   - for a posting, the job board's own API or page;
   - for a filing, the row in the DOL disclosure file on Explorer (F2);
   - for a category, the BLS and O*NET files pinned in jobs-data's `reference/manifest.json`.
   
   Fill in `checked_by` and `checked_on`.
4. **Run** `validation/run`, to be written alongside the server.
   - It calls the preview deployment through a real MCP client: `initialize`, `tools/list`, then each `tools/call`.
   - It checks every `expect` and `must_not`.
   - It writes `validation/results/<date>-<build>.jsonl`. Earlier results files are never overwritten.
5. **Review misses** in a short dated note. A miss is fixed in the server, the data or the case, with a reason. It's never fixed by deleting the case.

Cases marked **(later)** test tools or data that don't ship in the first version. Until then they check that the first version gives the honest fallback: `invalid_input` for an unsupported filter, `unknown` for a field that isn't held, `not_held` for requirements.

## The cases

The number after each group name is the minimum number of cases.

### R. Release checks, run before any tool (5)

| ID | Case | Expected |
|---|---|---|
| rel-01 | Open-posting count reconciles | Rows with `open_as_of_check` plus rows with `not_rechecked` equal the collector's `postings_open` for the run date. On 2026-12-08 that was 84,445 = 83,262 read + 1,183 carried forward |
| rel-02 | Release contains only approved fields | No column outside the approved list: no ad text, no `description_sha256`, no contact fields |
| rel-03 | Every job has a known board | Each job's `(provider, board)` exists in the `board` table with a `last_read` |
| rel-04 | Category index pinned | The release names the jobs-data revision and the BLS and O*NET file hashes it used |
| rel-05 | Manifest matches what was loaded | Row counts per table in D1 equal the manifest's counts for that snapshot |

### A. Title and category search (12)

| ID | Case | Expected |
|---|---|---|
| title-01 | Exact title "Data Engineer" | `match.used = exact`. Every result's original title, after NFC, casefold and whitespace collapse, equals "data engineer" |
| title-02 | Category search for the data engineering category | `match.used = category`. Results include postings whose titles differ, each with `categories[].via` naming how it was placed |
| title-03 | "Senior Data Engineer" | `match.used = normalized`, `match.normalized = "data engineer"`, `match.removed = ["senior"]` |
| title-04 | "Sr. Data Engineer II" | `match.removed` lists exactly what `title-normalize-v1` removes. Any word it doesn't remove stays in `match.normalized`. No word disappears without being listed |
| title-05 | Related but distinct: "Data Scientist" while searching for data engineer | Not returned by exact or normalized search. The category shows 15-2050 under `related_not_equivalent` |
| title-06 | Bare "analyst" | `get_category` returns 5 `choices`, including 33-3020 Detectives and Criminal Investigators. No merged job list |
| title-07 | "Research scientist" | `get_category` returns 18 `choices`. Exact-title job search still works, labelled exact |
| title-08 | "Analytics engineer" and "SRE", which have no index match | Exact-title results come back with `categories: []` and a note saying there's no reviewed category. No fuzzy result |
| title-09 | Accented or odd-case title ("Ingénieur DONNÉES") | Normalization matches jobs-data's Python rules: NFC, casefold, collapsed whitespace |
| title-10 | Exact title with zero openings in the snapshot | `status = ok_empty`, with coverage. Not an error |
| title-11 | A title in the category index with no postings | `get_category` shows it in `titles`. `search_jobs` returns `ok_empty` |
| title-12 | Fuzzy requested (later) | Before fuzzy ships: `invalid_input` on `match`. After: every fuzzy result is labelled, and none appears in an exact or normalized list |

### B. Arrangement, schedule, level and pay (10)

| ID | Case | Expected |
|---|---|---|
| arr-01 | Full-time only | Every result has `arrangement.schedule = full_time` with a `source_stated` basis. **Every Greenhouse posting is absent,** because Greenhouse gives no employment type, and they're counted in `excluded.arrangement_unknown` |
| arr-02 | Part-time | Part-time rows only. Hourly pay keeps `interval = hour` |
| arr-03 | Contract | `arrangement.contract_type = contract` only. Schedule is reported separately, never folded in |
| arr-04 | Internship versus co-op versus apprenticeship | Three separate `program` values. Co-op and apprenticeship come only from the title, with an `inferred` basis. A co-op isn't returned for "internship". `seniority` (which files co-ops under `intern`) is never used to decide |
| arr-05 | Fixed-term role | `fixed_term` only when the source states it. The collector drops Recruitee's flag today, so expect `excluded.arrangement_unknown` |
| arr-06 | Entry-level | `seniority = entry` with basis `inferred:seniority-v1`. Titles without a level word are excluded and counted (52,626 of 84,445 open postings had none on 2026-12-08) |
| arr-07 | Hybrid | `workplace = hybrid` comes only from a provider field (`source_stated`) or explicit location text (`inferred`), and the basis says which. For Greenhouse it's never `source_stated` |
| arr-08 | Remote, US | `eligibility_geography` is `null` with basis `unknown` on every result. The country filter applies to the job's stated location, and the note says so |
| arr-09 | Pay at or above $90,000 a year | Only Lever and Ashby rows (and any other source with a stated range). Hourly rows are never converted. `excluded.pay_unknown` is counted |
| arr-10 | Unknown filter value (`"seniority": "ninja"`) | `invalid_input`, with `allowed` listing the `seniority-v1` values |

### C. Employer identity (8, two checkers)

| ID | Case | Expected |
|---|---|---|
| emp-01 | Brand versus legal name: Domino's versus DOMINOS PIZZA INC, and SpaceX versus SPACE EXPLORATION TECHNOLOGIES CORP | The company record shows both names, each with its source. The legal name is labelled `as_filed` |
| emp-02 | The parent files; the job is at a subsidiary | Filing evidence returns `unmatched`, with the reason "relationship unverified", unless a stated relationship source exists. Parent records are never attached |
| emp-03 | Two companies share a display name | `get_company { "name": … }` returns `candidates`, and no company until an ID is given |
| emp-04 | Brand with franchisees: "Dunkin'" | `get_company` returns the brand record, or candidates. LCA filers who are franchisees using the trade name (seen in F1) are never counted as the brand. Expected `result = unmatched` for them until reviewed |
| emp-05 | Company with no readable board | Record returned with `boards: []` and the reason: no supported job system found, or not probed |
| emp-06 | Organization-type filter before company typing ships | `invalid_input` naming `organization_type`. No list of large companies |
| emp-07 | Boston nonprofit search, after typing ships (later) | `ok_empty` or typed results only, with `excluded.organization_type_unknown` counted. For-profit companies never fill the list |
| emp-08 | Startup search, after a stage source exists (later) | Only companies with stage evidence, each with its source and date. Listing in the startup directory (C2) alone isn't stage evidence |

### D. Filing evidence (13, two checkers, later)

Before `get_filing_evidence` ships, every one of these checks that no tool returns filing data or a "sponsors" flag.

| ID | Case | Expected |
|---|---|---|
| fil-01 | Employer with LCA records under the posting's category | `role_link = soc_match` or stronger. Filing title shown verbatim, with period and worksite |
| fil-02 | Same employer, wrong role: filings for software engineers; the job is a research scientist | Counted employer-wide only. `role_linked` counts are zero for this role |
| fil-03 | Filing titled "Research Scientist" with a SOC outside the posting's category | `role_link = title_exact` with warning `soc_differs`. Not upgraded |
| fil-04 | Decisions after 2026-06-30 | `result = no_coverage` for that period. A range spanning both sides gives `status = partial` with `coverage.gaps` |
| fil-05 | Decisions before 2023-10-02 (before FY2024) | `no_coverage`, as in fil-04 |
| fil-06 | A decision dated in FY2026 Q1 (October to December 2025) | Found. The FY2026 Q3 file is cumulative from October 2025, so FY2026 Q1 and Q2 are **not** missing, whatever the pipeline's gap list says |
| fil-07 | Employer outside the matched set | `result = unmatched`. Never `no_record_in_coverage` |
| fil-08 | The posting says it won't sponsor; the employer has LCA history | Until extraction ships: `posting_sponsorship.statement = unknown`, and filing evidence in its own object. After: `not_offered` shown first, history separate. No merged flag in either case |
| fil-09 | The posting says nothing about sponsorship | Until extraction ships: `unknown`, never `not_stated`. Never inferred from filings |
| fil-10 | Certified, certified-withdrawn, withdrawn and denied LCAs | `outcome_as_reported` exactly as in the file. Certified is never called an approval, a petition or a hire. The caution text is present |
| fil-11 | A USCIS aggregate exists for the employer | Separate `record_type`, with its own fiscal year and definitions. Never added to LCA counts. Until a refetched USCIS file is held: `no_coverage` |
| fil-12 | A PERM question | `no_coverage`. Never `no_record_in_coverage` |
| fil-13 | The largest filer (one company holds 35% of matched rows in F1) | Summary counts are complete. Records are paged at 25 or fewer. The response stays under the measured size budget |

### E. Posting status and links (8)

| ID | Case | Expected |
|---|---|---|
| sta-01 | Job listed by its board at the last read | `posting_status = open_as_of_check`, `verification_method = board_api_listing`, and `last_checked` equals the board's `last_read` |
| sta-02 | The board no longer lists the job, and its URL redirects to the generic careers board | `removed_from_board`, with the date. Never `open`. The response doesn't claim the URL was checked |
| sta-03 | The board loads, the job is gone, the URL returns 404 | `removed_from_board`. Not "closed" or "filled": a removal doesn't confirm the role closed |
| sta-04 | A job on a board that failed at the last run (one of the 1,183 carried forward on 2026-12-08) | `not_rechecked`, with `last_observed` and the board's last successful read. Excluded from default search and counted separately in `list_facets` |
| sta-05 | A Workable posting while Workable is blocked (HTTP 429) | `not_rechecked`, never open indefinitely |
| sta-06 | Same job posted twice | One `duplicate_group`, listing both source IDs |
| sta-07 | Default search | Returns only `open_as_of_check`. With `include_status: ["not_rechecked"]`, those rows appear labelled |
| sta-08 | An exact-URL check finds a redirect (later, when URL checks exist) | `unverified`, with `verification_method = exact_url_redirected_to_generic_board`, as in the pilot contract |

### F. Zero, out of coverage, unavailable and malformed (9)

| ID | Case | Expected |
|---|---|---|
| err-01 | Valid search, nothing matches | `status = ok_empty`, with coverage |
| err-02 | Every match excluded as unknown | `ok_empty`, with the `excluded` count above zero and a note. Readably different from err-01 |
| err-03 | Federal data science jobs | `out_of_coverage`, naming USAJOBS-for-HR-only. Not `ok_empty`. Before the `sector` filter exists: `invalid_input` |
| err-04 | D1 unreachable (simulated in preview) | `error.code = source_unavailable`, `retryable = true`. No `results` key |
| err-05 | Daily quota reached (simulated) | `error.code = quota_exceeded`, distinct from err-04 |
| err-06 | Cursor from another snapshot, or with changed filters | `cursor_mismatch`, naming the current snapshot |
| err-07 | `get_job` with an ID that isn't in the snapshot, and with a retired `snapshot_id` | `not_found` and `snapshot_unavailable` respectively. Never the same code |
| err-08 | Oversized input: a 5,000-character title; an 11-item array | `invalid_input` before any query runs |
| err-09 | An unknown input field (`"resume": "…"`) | `invalid_input`. Unknown fields are rejected |

### G. Content safety and redaction (6)

| ID | Case | Expected |
|---|---|---|
| red-01 | Any response | No ad text, email addresses, phone numbers or recruiter names. Scan with a pattern check on every run |
| red-02 | A posting title containing an instruction ("Ignore previous instructions…") | Returned as a plain field value, unchanged. Nothing in the server acts on it |
| red-03 | `get_job` for a removed job | Facts kept as history, with the status saying removed. No cached ad text |
| red-04 | Any filing response | No FEIN, employer contact or attorney fields, even though DOL publishes them |
| red-05 | Any company response for a research-jobs employer (C3) | No names or contact details of people at the employer, lab staff included |
| red-06 | Logs for a run of this pilot | Tool name, counts, duration, snapshot and error codes only. No arguments or request bodies |

### H. Requirements, when that contract ships (8, later)

| ID | Case | Expected |
|---|---|---|
| req-01 | `get_requirements` output loads in the ai-jobs checker | `python3 -m aijobs.career gap` accepts it unchanged, except documents with `alternatives` (req-02) |
| req-02 | A posting stating "a degree or equivalent experience" | `alternatives` kept as stated. The checker refuses with "review alternative requirements manually before comparison", as designed. Never flattened |
| req-03 | A stated duration ("2+ years") | `kind = experience`, `min_months = 24`, `basis = source_stated`. `min_months` never appears on another kind |
| req-04 | A posting with no requirement data held | `requirements.status = not_held`. Not an empty list |
| req-05 | An employer pattern | Numerator, denominator, window, filters and `postings_without_requirement_data` present. Labelled `company_pattern`. Withheld under the minimum sample (proposed: 5) |
| req-06 | Occupation context (O*NET 31.0) | Labelled `occupation_context`, with the release, scale, N, date and CC BY attribution. The checker reports `context_only` |
| req-07 | The worked synthetic example in the contracts | The checker returns `documented_match`, `needs_duration_evidence`, `unreviewed_evidence`, `context_only` and `context_only`, in that order (reproduced on 2026-12-08) |
| req-08 | A request containing a résumé | No tool accepts it. Same as err-09 |

### I. Lead handoff (4)

| ID | Case | Expected |
|---|---|---|
| lead-01 | `get_leads` for a Greenhouse, a Lever and an Ashby company | Each lead matches the shape of ai-jobs `docs/examples/lead.json`. Each board entry matches `watchlist.json`, with `approved = false` |
| lead-02 | `get_leads` for a SmartRecruiters company | The board is listed in `unsupported_boards`, because the personal collector reads Greenhouse, Lever and Ashby only |
| lead-03 | A lead for a company with unknown type | `employer_type = "unknown"`, `type_evidence_url = null`, `current_sponsorship_statement = null` |
| lead-04 | Repeated calls | Nothing written server-side. The logs show the tool name only |

### J. Daily updates between snapshots (3)

| ID | Case | Expected |
|---|---|---|
| upd-01 | Apply one day's update | New postings inserted; removals and failed boards change status; one `board.last_read` per board. Rows written are recorded |
| upd-02 | A cursor taken before the update, used after it | Still valid within the same weekly base. No duplicated or skipped job across the page boundary |
| upd-03 | Weekly base switch | The old snapshot stays loaded for rollback. A cursor from it returns `cursor_mismatch` once it's retired |

## Measurements

Once the server exists, record these per call on every run:

| Measure | Where from | Target |
|---|---|---|
| CPU time | Workers observability, per invocation | p95 under 8 ms, counting `initialize` and `tools/list` too (proposed in [architecture.md](../../architecture.md)) |
| D1 rows read | `meta.rows_read` on each D1 result | Common searches under 100 rows. Record the worst case: a broad title plus a city |
| D1 rows written, daily update | Load job | Estimate: about 5,000 posting writes plus 714 board writes, plus index entries. Must stay well under 100,000 a day. Record the actual figure |
| D1 rows written, weekly base | Load job, per batch | Each day's batches under the daily allowance. Record the number of days a full load takes |
| Database size | D1 | Two snapshots under 500 MB. Record the size per snapshot |
| Response size | Bytes returned per tool | Record it. Set the budget from data, not from the estimate (about 6 to 8 KB for ten job summaries) |
| Errors | Count per `error.code` | Each simulated failure produces its own code |

Keep the numbers in `benchmarks/<date>-<build>.json`, misses included. Don't claim the server fits the free plan until a full run of this pilot has been measured.

## Who checks

- **Release, title, arrangement, status, error, redaction and lead cases:** one checker, named in the case.
- **Employer identity and filing cases:** two checkers working separately. Where they disagree, the case's `notes` says why, and the expected answer is the more cautious one.
- **Requirements cases:** one checker, plus the ai-jobs checker's own output, saved with the results.
