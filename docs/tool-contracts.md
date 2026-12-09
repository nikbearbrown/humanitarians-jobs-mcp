# Organization discovery pilot: proposed tool contracts

The pilot answers **“Who might do the work I care about, and where can I find their careers or job board?”** It does not publish a live inventory of postings. See the [four product features](product-priorities.md) and the [historical posting-search draft](historical/posting-search-pilot.md) for the earlier, superseded scope.

| Proposed read-only tool | Input | Output |
| --- | --- | --- |
| `list_organization_facets` | No personal inputs | Snapshot ID and bounded topics, organization types and geographies present in the approved snapshot, with coverage. |
| `discover_organizations` | Optional public organization name, topic, organization type and location; page size 1–25 and snapshot-bound cursor | Compact organization IDs and names, type, matched topic and **why** it matched, evidence references and next cursor. Separate no matches from incomplete or missing coverage. |
| `get_organization` | Stable `organization_id`; optional snapshot ID from discovery | Dated activities, affiliations and sites where verified, kinds of work or roles supported by evidence, historical H‑1B summary only where verified, and supported careers/board routes or manual leads. No posting feed. |

Use allowlisted fields, exact normalized filters and a deterministic tie-breaker. Bounded result counts apply to the detail sections as well as search pages. Keep an old snapshot readable during rollback and reject mismatched or expired cursors explicitly. Closed tool inputs, no raw arguments in logs, and no caller URL fetches. This is a proposed contract, not a deployed endpoint.

**Illustrative result (synthetic):**
```json
{
  "snapshot_id": "synthetic-demo",
  "organization_id": "demo-robotics-lab",
  "name": "Harbor Robotics Lab",
  "organization_type": "research_lab",
  "match": {
    "topic": "robotics perception",
    "reason": "The lab publishes work on sensor fusion for mobile navigation.",
    "evidence_url": "https://example.org/lab/navigation"
  },
  "hiring_route": {
    "status": "official_careers_page",
    "careers_url": "https://example.org/university/careers",
    "board_status": "unverified"
  },
  "h1b_history": {
    "status": "legal_employer_not_verified_for_lab"
  }
}
```

Occupation/role and course tools are later layers. The gap analysis is a **local workflow**, not a server tool. The local AI Jobs skill follows an approved recruiting route to verify present-day openings.
