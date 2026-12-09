# Superseded pilot: posting search

This pilot searches and retrieves individual **job postings**. See the [career exploration data contract](../career-exploration.md) for the planned occupation and role data. The legacy `job_id` in this pilot means a posting ID, not a role or occupation ID.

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
