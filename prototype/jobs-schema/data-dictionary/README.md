# Jobs Map data dictionary

| Reference | What it answers |
| --- | --- |
| [Implemented SQLite fields](implemented-sql.md) | Exact column names, types, null policy, defaults, keys, constraints and row grain for the tested prototype. |
| [Target fields and worked examples](target-fields.md) | Proposed records for locations, addresses, capability-based exposure, education, provenance and remaining jobs/company fields. |
| [Dataset-to-field crosswalk](source-crosswalk.md) | Exact inspected headers, target destinations, source gaps, and restrictions. |
| [Private workspace](private-workspace.md) | The implemented résumé and gap fields plus proposed target occupations, roles, snapshots and local reports. |
| [Independent model review prompt](../../../docs/prompts/review-jobs-map-data-dictionary.md) | A read-only prompt to compare the dictionary against schemas, source fields and counterexamples. |
| [Schema diagrams](../README.md) | Visual relationships with one worked example under each diagram. |

The source-of-truth baseline for implemented fields is [schema.sql](../schema.sql). There is no migration, dataset ingestion, or MCP deployment in this update. Never treat a proposed field or a catalogued dataset as loaded or approved for serving.
