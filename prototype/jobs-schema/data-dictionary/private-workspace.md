# Private workspace dictionary: résumé evidence, career targets, gap analysis

The [AI Jobs companion](https://github.com/nikbearbrown/ai-jobs/blob/584f2c8640d2e5b603b4ca9db2947c759d6826be/docs/career-evidence.md) owns the private side. The MCP returns approved occupations, roles, exact postings, public requirement groups, and course/capability evidence. It does not accept or store a user's documents, identity, saved target collection, personal postings, profile or gap report. A client may choose to query a public role/occupation/posting ID or generic filters; that is not an upload of the person's saved target record. Do not attach private profile context to lookup requests, analytics, tool logs or exports. A hosted assistant/runtime may have its own separate data handling; keep comparisons on the machine when a local-only boundary is required.

## Current implemented JSON (v1)

These are the keys validated or emitted by [aijobs/career.py](https://github.com/nikbearbrown/ai-jobs/blob/584f2c8640d2e5b603b4ca9db2947c759d6826be/aijobs/career.py). This is a Python validator, not a JSON Schema file. Unknown extra keys are not rejected by v1; do not use v1 validation as proof that a payload is safe to send.

| Object | Fields and types | Semantics |
| --- | --- | --- |
| Profile | `schema_version:int=1`, `sources:Source[1..]`, `claims:Claim[]` | User-owned source of truth for tailored résumé views. |
| Source | `id:string`, `basis:enum(cv,owner_attestation,project_artifact,issuer_record,third_party)`, `reference:string` | Unique ID within profile; reference may be private. |
| Claim | `id:string`, `kind:enum(knowledge,skill,ability,experience,education,credential)`, `key:string`, `fact:string`, `review:enum(pending,confirmed,rejected)`, `documented_months:int?`, `evidence:Evidence[1..]` | Unique claim ID; months only for experience. `role` is shown in the sample but not enforced. Confirmation isn't independent proof. |
| Evidence | `source_id:string`, `locator:string` | Must resolve to a profile source. |
| Job requirements input | `schema_version:int=1`, `source_url:https-url`, `checked_at:string`, `requirements:Requirement[]` | Public inputs only. Date format not enforced in v1. |
| Requirement | `id:string`, `kind` (same enum as claim), `key:string`, `text:string`, `scope:enum(posting_stated,company_pattern,occupation_context,inferred)`, `level:enum(required,preferred,not_specified)`, `locator:string`, `min_months:int?` | Unique ID; months only for experience. `alternatives` is explicitly rejected for manual review. |
| Gap output | `source_url:string`, `checked_at:string`, `results:Result[]`, `note:string` | Computed locally; not uploaded. |
| Result | `id:string`, `requirement:string`, `level`, `scope`, `locator:string`, `status:enum(documented_match,needs_duration_evidence,unreviewed_evidence,not_documented,context_only)`, `claim_ids:string[]` | Exact normalized kind/key comparison only. `not_documented` means no reviewed evidence in the profile, not that someone lacks the skill. |
| Selected facts | `facts:Claim[]`, `target:https-url`, `note:string` | Curated candidate facts, not new claims. Share only an owner-approved résumé. |

## Proposed structured links (design, not v1 runtime)

IDs are internal stable strings unless marked public. `?` = optional/null. Arrays can be empty unless specified. Each saved result points to immutable profile and reference versions.

| Record and grain | Fields |
| --- | --- |
| Profile revision | `profile_id:id`, `profile_revision:int`, `schema_version:int`, `owner_label:text?`, `updated_at:instant`, `source_ids:id[]`, `activity_ids:id[]`, `claim_ids:id[]` |
| History activity | `activity_id:id`, `profile_id:id`, `kind:enum(employment,project,education,volunteering,other)`, `title:text`, `organization_label:text?`, `start:text?`, `end:text?`, `date_precision:enum(day,month,year,unknown)`, `ongoing:bool?`, `evidence_ids:id[]` |
| Claim normalization | `claim_id:id`, `activity_id:id?`, `kind:enum(knowledge,skill,ability,experience,education,credential)`, `public_capability_id:id?`, `vocabulary_release:text?`, `original_key:text`, `mapping_status:enum(unmapped,candidate,confirmed,rejected)`, `fact:text`, `documented_months:int?`, `review_status:enum(pending,confirmed,rejected)`, `evidence_ids:id[]` |
| Desired target | `target_id:id`, `kind:enum(occupation,role,posting)`, `occupation_key:id?` (public, versioned), `role_id:id?` (public), `role_revision:int?`, `posting_id:id?` (public), `posting_revision:int?`, `label:text`, `priority:int?`, `state:enum(exploring,active,paused,archived)`, `goal_date:date?`, `preferences_id:id?`, `notes:text?`, `created_at:instant`, `updated_at:instant` |
| Search preferences | `preferences_id:id`, `regions:text[]`, `workplace_modes:text[]`, `schedules:text[]`, `engagement_types:text[]`, `organization_types:text[]`, `sponsorship_filter:enum(any,explicit,history_only,unknown_ok)?`, `college_id:id?` (public) |
| Personal posting | `saved_posting_id:id`, `target_ids:id[]`, `posting_id:id?` (public), `posting_revision:int?`, `canonical_url:url`, `title:text`, `saved_at:instant`, `last_checked_at:instant?`, `application_status:enum(watching,applied,interview,offer,rejected,withdrawn,archived)`, `private_notes:text?` |
| Cached public comparison reference | `snapshot_id:id`, `subject_kind:enum(occupation,role,posting)`, `public_subject_id:id`, `public_subject_revision:text`, `retrieved_at:instant`, `coverage_status:enum(complete,partial,unavailable,unknown)`, `requirement_group_ids:id[]`, `source_evidence_ids:id[]` |
| Gap run | `gap_run_id:id`, `profile_id:id`, `profile_revision:int`, `target_id:id`, `snapshot_id:id`, `method_version:text`, `generated_at:instant`, `result_ids:id[]` |
| Gap line | `result_id:id`, `gap_run_id:id`, `requirement_group_id:id`, `requirement_item_id:id?`, `priority:enum(required,preferred,unknown)`, `logic:enum(all_of,any_of)`, `scope:enum(occupation_baseline,role_profile,posting_stated,company_pattern,inferred)`, `status:enum(documented,needs_review,needs_duration_evidence,not_documented,alternative_satisfied,context_only,source_unavailable)`, `claim_ids:id[]`, `rationale:text`, `course_option_ids:id[]` |
| Learning option | `option_id:id`, `result_id:id`, `course_id:id` (public), `section_id:id?` (public), `capability_id:id` (public), `coverage:enum(mentioned,taught,assessed)`, `source_evidence_id:id`, `next_evidence_to_collect:text?` |

The primary ID for a target depends on its kind; other public IDs may be saved as context, not substituted. A target can have many cached snapshots and gap runs. A requirement may be supported by many claims and vice versa. Evaluate `any_of` groups as groups; if one option is supported, do not count the unchosen option as a gap. Do not sum overlapping work experience or infer proficiency just from course enrollment. Compare occupational baselines and role profiles as preparation guidance, not as active posting requirements. Keep intended next evidence separate from factual current claims.

### Worked example (fictional)

1. A person saves `target-robotics` (Robotics Engineers) and `target-controls` (Robotics Controls Engineer) as distinct local targets.
2. Their résumé is normalized to claim `claim-python-lab`: wrote Python to analyze robot sensor logs. The claim cites the user's local lab repository and is marked confirmed by the owner. It doesn't claim production C++.
3. The assistant fetches the public role record and requirement context by its public ID. It compares the local claim to the known expectations: Python is **documented**; production C++ is **not documented**; the occupation-level profile is separate context.
4. A course syllabus that assesses C++ control loops is a **learning option** with a syllabus locator, not a new résumé claim. The gap run and résumé stay local; only public lookup criteria crossed the service boundary.

**Build order:** preserve v1. Add a strict local target/snapshot schema and reject private keys at the MCP boundary before wiring richer comparisons. Then add versioned capability mappings and requirement group evaluation. Run synthetic tests for partial results, alternatives, unknowns and outbound data leakage.

[See the abridged fictional JSON](examples/private-workspace-abridged.json) for the ID joins. This teaching example intentionally omits optional and operational metadata and is not a validated runtime input.
