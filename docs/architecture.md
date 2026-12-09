# Architecture: free-tier pilot

## The boundary

[Organization discovery](product-priorities.md#1-organization-discovery) is the first pilot. Serve verified work and careers-board context, not a daily posting feed. Occupation/role context and course discovery come later; the companion performs gap analysis and live listing collection using the user's own tools and compute.

```
Existing collectors and Jobs Map
   -> release approval + versioned, allowlisted public snapshot
   -> indexed Cloudflare D1 projection
   -> stateless Worker /mcp
   -> user's MCP client

jobs.humanitarians.ai -> connector instructions + interactive maps
                     -> optional browser demo backed by the same query layer
```

Use a new Cloudflare Worker with the documented stateless MCP handler and Streamable HTTP at `/mcp`. Start at a preview `workers.dev` URL; don't move DNS or replace the current Jobs site. Add `GET /health` for a cheap process/version check and a deployment smoke test that actually queries D1. No LLM calls, user accounts, cookies, OAuth, Redis, Durable Objects, applicant profiles, employer-site fetches on demand, or write tools. Only build a browser demo once the real MCP query works.

## Data and provenance

Inspect [AI Jobs](https://github.com/nikbearbrown/ai-jobs) and the [Jobs Map pipeline](https://github.com/nikbearbrown/ai-jobs-map) for candidate inputs; neither is blanket permission to redistribute everything upstream. Use synthetic records for development and start the live pilot with a small, separately approved tech/STEM slice. Review release rights by source and field; exclude scraped descriptions, personal contact information, restricted inputs, and unapproved snapshots by default. Do not write applicant data to the service. Nothing in this repo copies private correspondence or raw job data.

A release manifest should record snapshot ID, generation timestamp, checksum, public source/field approvals, coverage and row counts. The release is the reproducible source of truth; D1 is a replaceable serving index. Load and validate the new snapshot out of band; only switch the active snapshot after verification and retain enough state for rollback. Cap batches within measured free quotas, including index writes. Dedupe using stable source/external IDs and explicit canonical mappings. Keep recruiting route verification and evidence dates distinct from any local posting observation. Historical employer filings are neither current posting evidence nor proof of sponsorship for a target role. No sponsorship eligibility filter in the pilot.

## Budget and safeguards

- Workers Free: 100,000 requests/day, 10 ms CPU/request. D1 Free: 5 million rows read/day, 100,000 written/day, 500 MB per database and 5 GB per account. These are account constraints, not the pilot's target; measure available headroom. Count initialization and tool discovery, not just searches.
- Use exact filters and indexes, snapshot-bound keyset cursors, precomputed facets, and a maximum 25 rows/page. No arbitrary SQL, broad text scans, or unbounded exports. Measure D1 rows scanned as well as rows returned. At 1,000 rows read per search, about 5,000 such queries alone would exhaust 5 million daily reads.
- Public-only endpoints may omit auth, not input validation. Limit payload size, rate-limit the public route with a mechanism actually supported by the pilot account, and follow MCP Origin validation guidance. Treat listing text as data rather than instructions. Use vetted HTTPS source links and omit raw posting bodies.
- Log tool name, counts, duration, snapshot ID, errors and quota signals, not raw prompts, identity, tokens, or request bodies. Distinguish unavailable/quota errors from a successful zero-match search. Stay on Free; don't activate R2 or paid services for the pilot.
- For now callers can save compact structured results locally. Consider static releases of approved datasets later; postpone on-demand R2 exports, market stats and authenticated features. R2 is metered beyond included usage even though it has free egress.

## What to borrow from Splitwise

At [Chethan Gowda's Splitwise reference revision](https://github.com/chethangowda-git/splitwise-mcp-server/tree/4b5e97ff6ebf340b2bdb57e40b909635a6b502bd), the [server](https://github.com/chethangowda-git/splitwise-mcp-server/blob/4b5e97ff6ebf340b2bdb57e40b909635a6b502bd/src/splitwise_mcp_server/server.py) separates model conversation from deterministic work, declares typed tools and read-only hints, supports stateless Streamable HTTP, and logs the tool rather than its arguments. The [tool tests](https://github.com/chethangowda-git/splitwise-mcp-server/blob/4b5e97ff6ebf340b2bdb57e40b909635a6b502bd/tests/test_server.py) check discovery, a failure case, and valid results. Borrow those patterns and the client demo format, not the Python/Lambda deployment, OAuth, Redis, or previews and confirmation codes designed for private records and writes. No source code copied.

## First implementation milestone

1. Implement the three contracts over a synthetic D1 fixture: a company, an independently discoverable research lab, a nonprofit, a sourced supported board, a careers-only lead, and an ambiguous or unknown board match. Verify pagination, stale/unknown evidence, zero vs unavailable, the same URL on distinct organizations, and redaction. No fresh postings or capability scores in this pilot.
2. Test local initialize, tools/list and tools/call with MCP Inspector; test the preview deployment through one client that actually supports custom connectors. Record actual client/version and don't claim institutional Claude support without a working test.
3. Measure preview CPU and D1 reads/writes on a representative, permission-cleared slice before launch. Proposed targets: p95 CPU under 8 ms and indexed common searches under 100 rows scanned. Confirm search results and the health/error paths. Persist versioned benchmark output, including misses.
4. After the connector works and the release is approved, update the Jobs site as the MCP product page: connect URL, copyable prompts, tested client paths, dataset freshness/coverage and interactive maps. Keep maps working independently. A small connection-free demo is useful to reviewers but cannot substitute for a working MCP test. Don't represent grants as approved or the server as live before it is verified.

References: [Cloudflare remote MCP](https://developers.cloudflare.com/agents/model-context-protocol/guides/remote-mcp-server/), [Worker limits](https://developers.cloudflare.com/workers/platform/limits/), [D1 pricing](https://developers.cloudflare.com/d1/platform/pricing/), [D1 limits](https://developers.cloudflare.com/d1/platform/limits/), [R2 pricing](https://developers.cloudflare.com/r2/pricing/).
