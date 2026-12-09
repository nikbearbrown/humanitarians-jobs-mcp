# Independent review of the whole Jobs MCP architecture

Run this from an **authenticated local checkout of `nikbearbrown/humanitarians-jobs-mcp`**. The earlier ZIP was scoped to the schema review. For this pass, give each model the same full checkout and commit, and keep their reviews separate until they’re done.

```text
Independently review the entire Humanitarians Jobs MCP architecture. Start at the repository root. This is a read-only review, not an implementation task. Do not edit, publish, deploy, change permissions, access personal records, or run tests against a live service. You may run existing local tests on synthetic data after inspecting what they do. Do not try to bypass repository access.

1. Establish what exists.
Record the exact commit. Read README.md, docs/architecture.md, docs/tool-contracts.md, docs/career-exploration.md, and prototype/jobs-schema/. Walk the rest of the repository, including entry points, configuration, migrations, CI, tests, and data build scripts where present. Classify each component as implemented and tested, implemented but unverified, documented only, or missing. Do not infer a running Worker, MCP endpoint, D1 database, or implemented request validator from a diagram or contract. If the private repo is unavailable, state the access blocker instead of reviewing a different repo as a substitute.

2. Trace the architecture end to end.
Draw two diagrams grounded in files: (a) source → staging/validation → reviewed, versioned projection → D1 → Worker/MCP → client; (b) the trust boundary between the hosted read-only service and the private AI Jobs workspace. For each arrow, name the actual or proposed interface, record grain and keys, who owns it, and what happens when it fails. Review source and release provenance, entity resolution, redistribution permissions, reproducible builds, freshness, atomic promotion, and rollback. Distinguish the shared Jobs Map dataset, the serving layer, and the companion that performs personal search and analysis.

3. Walk three concrete queries.
A. “I’m in the College of Engineering and interested in robotics. What courses, occupations, and roles should I explore?” Trace catalog, section and syllabus evidence, capability mappings, and occupation → role → posting. Do not infer student mastery from a syllabus.
B. “Show current robotics controls openings with relevant H-1B history.” Use a synthetic company with two offices, a subsidiary that employs the worker, a US-remote ad, and a historical filing at a third site. Show what should be returned when a board is unavailable, a posting says nothing, or the only match is an occupation-level filing. Historical filings are not current sponsorship.
C. “Given what I’ve done, what’s missing for this role?” Keep résumé claims, saved targets, personal postings and gap reports in the companion. Show the public parameters that cross the MCP boundary and the source-linked requirements returned. Distinguish an undocumented skill from a missing skill, required from preferred, and alternatives from cumulative requirements.

For each query, show an example request and expected response, the read path and joins, what supports each decisive result, and what cannot work on this commit. Audit capability-first AI exposure: direct capability observations or explicit task-to-capability links feed role profiles; an occupation benchmark is context only. Preserve unknown, measured zero, and incompatible measures separately.

4. Review the MCP and operating design.
Check tool names and boundaries, discovery and transport, input/output validation, versioning, pagination and deterministic ordering, source links, result budgets, errors, and no-results versus no-coverage behavior. Review authorization and field allowlists, minimal logging, handling of untrusted source content, secrets separation, retries and rate limits, and what logs/exports can retain. Use synthetic negative cases only for privacy checks. Evaluate the proposed Cloudflare Worker/D1 free-tier fit using the official limits as of the review date. Identify likely expensive queries, useful indexes, and what must actually be measured (rows read, CPU, payload, and peak load). Do not claim the design fits the tier without workload evidence. Review deployment, health checks, observability, and rollback separately from application logic.

5. Give decisions, not a rewrite.
Start with separate go/no-go verdicts for local prototype, private pilot, and production. Then give:
- A component and trust-boundary map with repo evidence.
- The top five findings, ranked by impact. For each: exact file and line or missing artifact, failing scenario, consequence, smallest fix, and a test that could prove your finding wrong.
- A dependency-ordered implementation plan: what must exist before the first read-only pilot, and what can wait.
- Checks you actually ran, their results, and anything you could not verify.

Use precise citations to files or primary documentation. Distinguish an observed defect from a documented design gap or an untested assumption. Do not repeat other reviewers’ conclusions, grade the project on documentation alone, or claim a test passed unless you ran it.
```
