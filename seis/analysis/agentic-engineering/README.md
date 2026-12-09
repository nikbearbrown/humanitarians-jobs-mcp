# Agentic engineering hiring evidence for CSYE 7374

**October 24 archive: 327 title candidates across 97 employer IDs**, out of 84,282 unique postings marked open in that snapshot. Six titles explicitly included Agentic Engineer / Agentic Engineering variants across four employers; 321 other technical titles mentioned agents or agentic systems. This was a title-only snapshot with **zero** saved descriptions. These aren't current openings, a U.S. estimate, or a validated precision/recall result.

**December 9 description pilot: 5,276 postings across 14 selected Greenhouse boards.** There were 68 title candidates (one exact and 67 broader). Of the remaining postings, 138 were matched from descriptions alone: two explicit agentic-engineering phrase hits and 136 hits with a nearby build/test/deploy/evaluate verb and agent-system language. All 14 boards returned descriptions on every row. Title matches take precedence, so the numbers are disjoint. The 138 are review candidates, not confirmed ownership of agent work; a description can mention an adjacent team or the product rather than the job's duties. These selected boards are intentionally relevant, not a representative sample. Do not add the two snapshots or extrapolate the subset.

## Organizations from the archive

| Organization | Title candidates | Example work in an archived listing |
| --- | ---: | --- |
| ServiceNow | 34 | [Staff Software Engineer, Agentic Systems (Moveworks)](https://jobs.smartrecruiters.com/servicenow/744000130259399) |
| Sierra | 32 | [Software Engineer, Agent Runtime](https://jobs.ashbyhq.com/sierra/0cb4da3e-3c67-4f14-a84d-956042669275) |
| Nebius | 18 | Agent-related technical titles; verify specific duties before using as a recommendation |
| Cresta | 13 | Agent-related technical titles; verify specific duties before using as a recommendation |
| Klaviyo | 13 | [Senior Software Engineer, Customer Agent](https://www.klaviyo.com/careers/jobs/7780009003?gh_jid=7780009003) |
| Extreme Networks | 11 | Agent-related technical titles; verify specific duties before using as a recommendation |
| Databricks | 10 | [Sr Software Engineer, Agentic Applications](https://databricks.com/company/careers/open-positions/job?gh_jid=8220814002) |
| Elastic | 8 | [Agentic AI Engineer](https://jobs.elastic.co/jobs?gh_jid=8079636) |
| Anthropic | 4 | Included in the cohort rather than hand-picked as the only example |

[All 97 employer IDs and counts](historical-employers.csv) · [Description pilot by employer](description-sample-employers.csv) · [Run manifest](run-manifest.json). Counts are by collector employer ID and unique board posting ID, not legal entity or distinct hires. Historical links can expire.

## How to reproduce and extend

- Archived source: [AI Jobs October 24 snapshot summary](https://github.com/nikbearbrown/ai-jobs/blob/main/data/jobs/2026-10-24/summary.json). The full facts-only archive is stored on Explorer, not published in this folder.
- Pinned public description-sample roster comes from the [December 9 board inventory](https://github.com/nikbearbrown/ai-jobs/blob/main/data/jobs/2026-12-09/boards.json). Later live reruns will return different listings. Neither raw ads nor full descriptions are included here.
- `python3 count-agentic.py snapshot.jsonl` accepts title-only or description-bearing JSONL. It applies five basic matcher assertions on startup and returns employer aggregates, source hash, coverage, and evidence pointers. Stream the archived file to a worker, or use compute-node scheduling for full runs rather than processing on an Explorer login node. No Slurm job was submitted for this pilot.
- `python3 fetch-description-sample.py "$(cat description-sample-boards.json)" | python3 count-agentic.py -` repeats the bounded source check and prints board success/failure separately. For a larger run, use only approved description-bearing feeds, record failures and deduplicate across provider IDs where possible. Human-review samples of hits and misses, especially agent-as-product-context mentions. Count employers from reviewed description evidence and keep ambiguous rows out of a served projection.
- Course fit: runtime/tool-use roles relate to bounded tool calls and plan/execution checkpoints; eval roles relate to harnesses and traces. Role fit, employer relevance, seniority and live openings are separate questions.
