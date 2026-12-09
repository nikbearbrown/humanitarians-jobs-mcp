# Posting-to-capability pilot · December 9, 2026

This batch ran a qualification-section screen over **5,277 distinct posting IDs** from **14 selected public Greenhouse boards**. It found **157 distinct postings** matching at least one of six technical title families, and **208 posting-role-capability evidence edges**. Roles can overlap, so the rows below do not add up to the distinct posting total. This is a narrower title screen and a different retrieval from the earlier [agentic demand pass](../agentic-engineering/README.md). Do not add the counts.

| Role candidate | Posting IDs | Employer IDs | Posting IDs with a detected qualification signal |
| --- | ---: | ---: | ---: |
| agentic-engineering | 52 | 11 | 32 |
| ai-evaluations | 1 | 1 | 1 |
| data-engineering | 27 | 12 | 18 |
| ml-engineering | 60 | 9 | 15 |
| knowledge-graph-engineering | 0 | 0 | 0 |
| interface-engineering | 19 | 8 | 10 |

## Follow a count back to a posting

Filter `summary.counts` in [proofs-and-counts.json](proofs-and-counts.json) by role, capability, and requirement status. Filter `evidence` on the same fields, join on `observation_id` to `observations`, then count distinct `posting_id`. Every aggregate was reconciled to its contributor set. For example, the rule marked Python as required in three Agentic Engineering candidate ads. The cited contributor set is two Anthropic posting IDs (5505956008, 5505465008) and one Databricks posting ID (8679982002); [Databricks' description](https://databricks.com/company/careers/open-positions/job?gh_jid=8679982002) explicitly asks for Python expertise. The observation records preserve retrieval timestamps, employer IDs, URLs and description hashes. The evidence stores only a normalized block index and hash, not copies or excerpts. A hash supports matching a retained or re-fetched version; it cannot recreate an expired ad.

## Limits and next batch

- Role matches are title-derived candidates, not vetted SOC assignments. Skill, knowledge and ability labels use a small pilot vocabulary, not a completed O*NET/Lexicon crosswalk.
- Required, preferred, and unspecified qualifications are separate. A recognized heading is evidence of how the text was organized, not a guarantee that every detected term is independently mandatory. For example, Python **or** Java does not require Python specifically; preserve such alternatives in the next version. No detection is not proof a capability was absent. The zero knowledge-graph result is for these boards and title rules only.
- The matcher has six startup fixture assertions and count-to-contributor checks. Next: independently sample hits and misses, then add role/occupation and capability crosswalks and scale to permission-cleared descriptions on compute nodes. Do not infer market share, sponsorship, or job availability from this pilot.
- [Run code](screen.py) takes the [frozen board roster](boards.json) as JSON text and records each response hash and retrieval time. Re-running live boards makes a new batch. Do not overwrite prior observations or submit Slurm work without approval. Raw descriptions are not in the repo or staged output.
