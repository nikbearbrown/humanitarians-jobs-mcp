# Implemented SQLite fields

Generated from [schema.sql](../schema.sql), not served by a live endpoint. This is the existing storage contract, including legacy names. See the [target dictionary](target-fields.md) for missing fields.

**38 tables, 5 views, 328 field entries (including view outputs).**

TEXT dates are strings in SQLite; format and semantics are not necessarily validated by the DDL. For views, keys and nullability below are not asserted by introspection. An INTEGER PRIMARY KEY can receive a row ID automatically.

## `evidence` (table)

One dated assertion about a source locator.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `evidence_id` | INTEGER | row ID | PK 1 | — |
| `source_url` | TEXT | no | — | — |
| `source_kind` | TEXT | no | — | — |
| `source_revision` | TEXT | no | — | — |
| `locator` | TEXT | no | — | — |
| `observed_at` | TEXT | no | — | — |
| `assertion_type` | TEXT | no | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE evidence (
  evidence_id INTEGER PRIMARY KEY,
  source_url TEXT NOT NULL, source_kind TEXT NOT NULL CHECK(source_kind IN
    ('official_registry','employer_site','job_board','occupational_dataset','research_dataset','review')),
  source_revision TEXT NOT NULL, locator TEXT NOT NULL, observed_at TEXT NOT NULL,
  assertion_type TEXT NOT NULL CHECK(assertion_type IN ('source_stated','verified','inferred')),
  UNIQUE(source_url, source_revision, locator, observed_at, assertion_type)
);
```

</details>

## `job_families` (table)

One internal grouping of related role archetypes; not an SOC occupation.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `family_id` | TEXT | no | PK 1 | — |
| `name` | TEXT | no | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE job_families (
  family_id TEXT PRIMARY KEY NOT NULL, name TEXT NOT NULL UNIQUE
);
```

</details>

## `jobs` (table)

One role archetype (legacy table name), never an advertisement.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `job_id` | TEXT | no | PK 1 | — |
| `family_id` | TEXT | no | FK → job_families.family_id | — |
| `slug` | TEXT | no | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE jobs (
  job_id TEXT PRIMARY KEY NOT NULL,
  family_id TEXT NOT NULL REFERENCES job_families(family_id),
  slug TEXT NOT NULL UNIQUE
);
```

</details>

## `job_revisions` (table)

One reviewed version of a role archetype.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `job_id` | TEXT | no | PK 1; FK → jobs.job_id | — |
| `revision` | INTEGER | no | PK 2 | — |
| `canonical_title` | TEXT | no | — | — |
| `summary` | TEXT | no | — | — |
| `typical_responsibilities` | TEXT | no | — | — |
| `reviewed_at` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE job_revisions (
  job_id TEXT NOT NULL REFERENCES jobs(job_id), revision INTEGER NOT NULL CHECK(revision > 0),
  canonical_title TEXT NOT NULL, summary TEXT NOT NULL, typical_responsibilities TEXT NOT NULL,
  reviewed_at TEXT NOT NULL, evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(job_id, revision)
);
```

</details>

## `job_title_aliases` (table)

One alias, per role revision and locale.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `job_id` | TEXT | no | PK 1; FK → job_revisions.job_id | — |
| `revision` | INTEGER | no | PK 2; FK → job_revisions.revision | — |
| `alias_key` | TEXT | no | PK 3 | — |
| `display_title` | TEXT | no | — | — |
| `locale` | TEXT | no | PK 4 | 'en-US' |
| `alias_kind` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE job_title_aliases (
  job_id TEXT NOT NULL, revision INTEGER NOT NULL, alias_key TEXT NOT NULL, display_title TEXT NOT NULL,
  locale TEXT NOT NULL DEFAULT 'en-US', alias_kind TEXT NOT NULL CHECK(alias_kind IN ('synonym','search_variant','ambiguous')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(job_id, revision, alias_key, locale),
  FOREIGN KEY(job_id, revision) REFERENCES job_revisions(job_id, revision)
);
CREATE INDEX job_alias_lookup ON job_title_aliases(alias_key,locale);
```

</details>

## `skills` (table)

One vocabulary concept (skill, knowledge, ability, tool, or credential).

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `skill_id` | TEXT | no | PK 1 | — |
| `label` | TEXT | no | — | — |
| `description` | TEXT | no | — | — |
| `kind` | TEXT | no | — | — |
| `vocabulary` | TEXT | no | — | — |
| `vocabulary_version` | TEXT | no | — | — |
| `source_key` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE skills (
  skill_id TEXT PRIMARY KEY NOT NULL, label TEXT NOT NULL, description TEXT NOT NULL,
  kind TEXT NOT NULL CHECK(kind IN ('knowledge','skill','ability','tool','credential')),
  vocabulary TEXT NOT NULL, vocabulary_version TEXT NOT NULL, source_key TEXT NOT NULL,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  UNIQUE(vocabulary, vocabulary_version, source_key)
);
```

</details>

## `job_skills` (table)

One capability linked to a role revision.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `job_id` | TEXT | no | PK 1; FK → job_revisions.job_id | — |
| `revision` | INTEGER | no | PK 2; FK → job_revisions.revision | — |
| `skill_id` | TEXT | no | PK 3; FK → skills.skill_id | — |
| `importance` | TEXT | no | — | — |
| `proficiency` | TEXT | yes | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE job_skills (
  job_id TEXT NOT NULL, revision INTEGER NOT NULL, skill_id TEXT NOT NULL REFERENCES skills(skill_id),
  importance TEXT NOT NULL CHECK(importance IN ('core','common','specialized')),
  proficiency TEXT CHECK(proficiency IN ('foundational','working','advanced')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(job_id, revision, skill_id),
  FOREIGN KEY(job_id, revision) REFERENCES job_revisions(job_id, revision)
);
```

</details>

## `occupation_codes` (table)

One broad occupation in one version of a classification.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `taxonomy` | TEXT | no | PK 1 | — |
| `taxonomy_version` | TEXT | no | PK 2 | — |
| `occupation_code` | TEXT | no | PK 3 | — |
| `title` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE occupation_codes (
  taxonomy TEXT NOT NULL, taxonomy_version TEXT NOT NULL, occupation_code TEXT NOT NULL,
  title TEXT NOT NULL, evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(taxonomy,taxonomy_version,occupation_code)
);
```

</details>

## `job_occupations` (table)

One evidenced occupation mapping for one role revision.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `job_id` | TEXT | no | PK 1; FK → job_revisions.job_id | — |
| `revision` | INTEGER | no | PK 2; FK → job_revisions.revision | — |
| `taxonomy` | TEXT | no | PK 3; FK → occupation_codes (PK) | — |
| `taxonomy_version` | TEXT | no | PK 4; FK → occupation_codes (PK) | — |
| `occupation_code` | TEXT | no | PK 5; FK → occupation_codes (PK) | — |
| `relation` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE job_occupations (
  job_id TEXT NOT NULL, revision INTEGER NOT NULL,
  taxonomy TEXT NOT NULL, taxonomy_version TEXT NOT NULL, occupation_code TEXT NOT NULL,
  relation TEXT NOT NULL CHECK(relation IN ('exact','broader','narrower','candidate')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(job_id,revision,taxonomy,taxonomy_version,occupation_code),
  FOREIGN KEY(job_id,revision) REFERENCES job_revisions(job_id,revision),
  FOREIGN KEY(taxonomy,taxonomy_version,occupation_code) REFERENCES occupation_codes
);
```

</details>

## `ai_metrics` (table)

One exposure or other AI metric definition per method version.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `metric_id` | TEXT | no | PK 1 | — |
| `method_version` | TEXT | no | — | — |
| `metric_key` | TEXT | no | — | — |
| `description` | TEXT | no | — | — |
| `unit` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE ai_metrics (
  metric_id TEXT PRIMARY KEY NOT NULL, method_version TEXT NOT NULL, metric_key TEXT NOT NULL,
  description TEXT NOT NULL, unit TEXT NOT NULL, evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  UNIQUE(method_version,metric_key)
);
```

</details>

## `job_ai_exposure` (table)

Legacy role/proxy score; not a capability-derived profile.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `job_id` | TEXT | no | PK 1; FK → job_revisions.job_id | — |
| `revision` | INTEGER | no | PK 2; FK → job_revisions.revision | — |
| `metric_id` | TEXT | no | PK 3; FK → ai_metrics.metric_id | — |
| `as_of_date` | TEXT | no | PK 4 | — |
| `score` | REAL | yes | — | — |
| `unknown_task_weight_share` | REAL | yes | — | — |
| `measurement_basis` | TEXT | no | — | — |
| `status` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE job_ai_exposure (
  job_id TEXT NOT NULL, revision INTEGER NOT NULL, metric_id TEXT NOT NULL REFERENCES ai_metrics(metric_id),
  as_of_date TEXT NOT NULL, score REAL CHECK(score BETWEEN 0 AND 1),
  unknown_task_weight_share REAL CHECK(unknown_task_weight_share BETWEEN 0 AND 1),
  measurement_basis TEXT NOT NULL CHECK(measurement_basis IN ('occupation_proxy','direct_role_estimate')),
  status TEXT NOT NULL CHECK(status IN ('estimated','not_measured')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK((status='estimated' AND score IS NOT NULL) OR (status='not_measured' AND score IS NULL)),
  PRIMARY KEY(job_id,revision,metric_id,as_of_date),
  FOREIGN KEY(job_id,revision) REFERENCES job_revisions(job_id,revision)
);
```

</details>

## `companies` (table)

One organization or brand record, not necessarily the legal employer.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `company_id` | TEXT | no | PK 1 | — |
| `name` | TEXT | no | — | — |
| `website_url` | TEXT | yes | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE companies (
  company_id TEXT PRIMARY KEY NOT NULL, name TEXT NOT NULL, website_url TEXT UNIQUE
);
```

</details>

## `company_profiles` (table)

One dated descriptive profile of an organization.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `company_id` | TEXT | no | PK 1; FK → companies.company_id | — |
| `as_of_date` | TEXT | no | PK 2 | — |
| `description` | TEXT | no | — | — |
| `industry` | TEXT | yes | — | — |
| `org_type` | TEXT | yes | — | — |
| `business_stage` | TEXT | yes | — | — |
| `ownership_type` | TEXT | yes | — | — |
| `employee_count` | INTEGER | yes | — | — |
| `headquarters_country` | TEXT | yes | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE company_profiles (
  company_id TEXT NOT NULL REFERENCES companies(company_id),
  as_of_date TEXT NOT NULL, description TEXT NOT NULL, industry TEXT,
  org_type TEXT CHECK(org_type IN ('for_profit','nonprofit','government','university','other')),
  business_stage TEXT CHECK(business_stage IN ('startup','scaleup','established')),
  ownership_type TEXT CHECK(ownership_type IN ('public','private','government')),
  employee_count INTEGER CHECK(employee_count>=0), headquarters_country TEXT,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(company_id,as_of_date)
);
```

</details>

## `legal_employers` (table)

One resolved legal employing entity.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `employer_id` | TEXT | no | PK 1 | — |
| `legal_name` | TEXT | no | — | — |
| `country_code` | TEXT | no | — | — |
| `registry_namespace` | TEXT | yes | — | — |
| `registry_id` | TEXT | yes | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE legal_employers (
  employer_id TEXT PRIMARY KEY NOT NULL, legal_name TEXT NOT NULL,
  country_code TEXT NOT NULL, registry_namespace TEXT, registry_id TEXT,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK((registry_namespace IS NULL)=(registry_id IS NULL)),
  UNIQUE(country_code,registry_namespace,registry_id)
);
```

</details>

## `employer_company_links` (table)

One dated organization/legal-entity relationship.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `employer_id` | TEXT | no | PK 1; FK → legal_employers.employer_id | — |
| `company_id` | TEXT | no | PK 2; FK → companies.company_id | — |
| `valid_from` | TEXT | no | PK 3 | — |
| `valid_until` | TEXT | yes | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE employer_company_links (
  employer_id TEXT NOT NULL REFERENCES legal_employers(employer_id),
  company_id TEXT NOT NULL REFERENCES companies(company_id),
  valid_from TEXT NOT NULL, valid_until TEXT, evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK(valid_until IS NULL OR valid_until>=valid_from),
  PRIMARY KEY(employer_id,company_id,valid_from)
);
```

</details>

## `company_financials` (table)

One sourced company financial observation per metric, period and source.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `company_id` | TEXT | no | PK 1; FK → companies.company_id | — |
| `metric_key` | TEXT | no | PK 2 | — |
| `period_start` | TEXT | no | PK 3 | — |
| `period_end` | TEXT | no | PK 4 | — |
| `period_kind` | TEXT | no | PK 5 | — |
| `currency` | TEXT | no | — | — |
| `amount_minor_units` | INTEGER | no | — | — |
| `evidence_id` | INTEGER | no | PK 6; FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE company_financials (
  company_id TEXT NOT NULL REFERENCES companies(company_id),
  metric_key TEXT NOT NULL, period_start TEXT NOT NULL, period_end TEXT NOT NULL,
  period_kind TEXT NOT NULL CHECK(period_kind IN ('quarter','fiscal_year','year_to_date','point_in_time')),
  currency TEXT NOT NULL CHECK(length(currency)=3), amount_minor_units INTEGER NOT NULL,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK(period_end>=period_start),
  PRIMARY KEY(company_id,metric_key,period_start,period_end,period_kind,evidence_id)
);
```

</details>

## `company_ai_observations` (table)

One dated and sourced company AI observation; not a role measure.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `company_id` | TEXT | no | PK 1; FK → companies.company_id | — |
| `as_of_date` | TEXT | no | PK 2 | — |
| `measure_kind` | TEXT | no | PK 3 | — |
| `metric_id` | TEXT | no | PK 4; FK → ai_metrics.metric_id | — |
| `metric_value` | REAL | yes | — | — |
| `observation_text` | TEXT | yes | — | — |
| `evidence_id` | INTEGER | no | PK 5; FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE company_ai_observations (
  company_id TEXT NOT NULL REFERENCES companies(company_id),
  as_of_date TEXT NOT NULL, measure_kind TEXT NOT NULL CHECK(measure_kind IN ('workforce_exposure','reported_adoption','product_use','investment_plan','hiring_signal')),
  metric_id TEXT NOT NULL REFERENCES ai_metrics(metric_id), metric_value REAL, observation_text TEXT,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK(metric_value IS NOT NULL OR observation_text IS NOT NULL),
  PRIMARY KEY(company_id,as_of_date,measure_kind,metric_id,evidence_id)
);
```

</details>

## `boards` (table)

One provider-specific careers board.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `board_id` | TEXT | no | PK 1 | — |
| `provider` | TEXT | no | — | — |
| `provider_board_key` | TEXT | no | — | — |
| `company_id` | TEXT | yes | FK → companies.company_id | — |
| `board_url` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE boards (
  board_id TEXT PRIMARY KEY NOT NULL, provider TEXT NOT NULL, provider_board_key TEXT NOT NULL,
  company_id TEXT REFERENCES companies(company_id), board_url TEXT NOT NULL,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  UNIQUE(provider,provider_board_key)
);
```

</details>

## `board_checks` (table)

One attempted check of one source board.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `check_id` | INTEGER | row ID | PK 1 | — |
| `board_id` | TEXT | no | FK → boards.board_id | — |
| `checked_at` | TEXT | no | — | — |
| `result` | TEXT | no | — | — |
| `returned_count` | INTEGER | yes | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE board_checks (
  check_id INTEGER PRIMARY KEY, board_id TEXT NOT NULL REFERENCES boards(board_id), checked_at TEXT NOT NULL,
  result TEXT NOT NULL CHECK(result IN ('complete','partial','unavailable','redirect')),
  returned_count INTEGER CHECK(returned_count>=0), evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK(result!='complete' OR returned_count IS NOT NULL),
  UNIQUE(board_id,check_id)
);
CREATE INDEX board_checks_recent ON board_checks(board_id,checked_at DESC);
```

</details>

## `job_postings` (table)

One exact ad identified by board and external ID.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1 | — |
| `board_id` | TEXT | no | FK → boards.board_id | — |
| `external_posting_id` | TEXT | no | — | — |
| `canonical_url` | TEXT | no | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE job_postings (
  posting_id TEXT PRIMARY KEY NOT NULL, board_id TEXT NOT NULL REFERENCES boards(board_id),
  external_posting_id TEXT NOT NULL, canonical_url TEXT NOT NULL,
  UNIQUE(board_id,external_posting_id), UNIQUE(posting_id,board_id)
);
```

</details>

## `job_posting_revisions` (table)

One version of an exact ad.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1; FK → job_postings.posting_id | — |
| `revision` | INTEGER | no | PK 2 | — |
| `advertised_title` | TEXT | no | — | — |
| `company_id` | TEXT | yes | FK → companies.company_id | — |
| `employer_id` | TEXT | yes | FK → legal_employers.employer_id | — |
| `employer_evidence_id` | INTEGER | yes | FK → evidence.evidence_id | — |
| `workplace_mode` | TEXT | yes | — | — |
| `first_observed_at` | TEXT | no | — | — |
| `source_posted_at` | TEXT | yes | — | — |
| `sponsorship_statement` | TEXT | no | — | — |
| `sponsorship_evidence_id` | INTEGER | yes | FK → evidence.evidence_id | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE job_posting_revisions (
  posting_id TEXT NOT NULL REFERENCES job_postings(posting_id),
  revision INTEGER NOT NULL CHECK(revision>0), advertised_title TEXT NOT NULL,
  company_id TEXT REFERENCES companies(company_id), employer_id TEXT REFERENCES legal_employers(employer_id),
  employer_evidence_id INTEGER REFERENCES evidence(evidence_id),
  workplace_mode TEXT CHECK(workplace_mode IN ('onsite','hybrid','remote')),
  first_observed_at TEXT NOT NULL, source_posted_at TEXT,
  sponsorship_statement TEXT NOT NULL CHECK(sponsorship_statement IN ('explicit_yes','explicit_no','conditional','not_stated','uninspected')),
  sponsorship_evidence_id INTEGER REFERENCES evidence(evidence_id),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK((employer_id IS NULL)=(employer_evidence_id IS NULL)),
  CHECK(sponsorship_statement IN ('not_stated','uninspected') OR sponsorship_evidence_id IS NOT NULL),
  PRIMARY KEY(posting_id,revision)
);
CREATE INDEX posting_by_company ON job_posting_revisions(company_id,posting_id,revision);
```

</details>

## `posting_employment_types` (table)

One reported schedule/engagement combination for an ad revision.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1; FK → job_posting_revisions (PK) | — |
| `revision` | INTEGER | no | PK 2; FK → job_posting_revisions (PK) | — |
| `schedule` | TEXT | no | PK 3 | — |
| `engagement` | TEXT | no | PK 4 | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE posting_employment_types (
  posting_id TEXT NOT NULL, revision INTEGER NOT NULL,
  schedule TEXT NOT NULL CHECK(schedule IN ('full_time','part_time','other','unknown')),
  engagement TEXT NOT NULL CHECK(engagement IN ('employee','contract','internship','temporary','volunteer','other','unknown')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,revision,schedule,engagement),
  FOREIGN KEY(posting_id,revision) REFERENCES job_posting_revisions
);
```

</details>

## `posting_locations` (table)

One advertised place label per ad revision; not a physical organization site.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1; FK → job_posting_revisions (PK) | — |
| `revision` | INTEGER | no | PK 2; FK → job_posting_revisions (PK) | — |
| `ordinal` | INTEGER | no | PK 3 | — |
| `raw_label` | TEXT | no | — | — |
| `country_code` | TEXT | yes | — | — |
| `region_code` | TEXT | yes | — | — |
| `city` | TEXT | yes | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE posting_locations (
  posting_id TEXT NOT NULL, revision INTEGER NOT NULL, ordinal INTEGER NOT NULL CHECK(ordinal>=1),
  raw_label TEXT NOT NULL, country_code TEXT, region_code TEXT, city TEXT,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,revision,ordinal), FOREIGN KEY(posting_id,revision) REFERENCES job_posting_revisions
);
```

</details>

## `posting_observations` (table)

One recorded state for an ad in one board check.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1; FK → job_postings.posting_id | — |
| `board_id` | TEXT | no | FK → board_checks.board_id; FK → job_postings.board_id | — |
| `check_id` | INTEGER | no | PK 2; FK → board_checks.check_id | — |
| `state` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE posting_observations (
  posting_id TEXT NOT NULL, board_id TEXT NOT NULL, check_id INTEGER NOT NULL,
  state TEXT NOT NULL CHECK(state IN ('listed','explicitly_closed','not_listed','not_checked')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,check_id),
  FOREIGN KEY(posting_id,board_id) REFERENCES job_postings(posting_id,board_id),
  FOREIGN KEY(board_id,check_id) REFERENCES board_checks(board_id,check_id)
);
```

</details>

## `posting_job_matches` (table)

One candidate/confirmed/rejected posting-to-role-revision mapping.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1; FK → job_posting_revisions (PK) | — |
| `posting_revision` | INTEGER | no | PK 2; FK → job_posting_revisions (PK) | — |
| `job_id` | TEXT | no | PK 3; FK → job_revisions (PK) | — |
| `job_revision` | INTEGER | no | PK 4; FK → job_revisions (PK) | — |
| `match_method` | TEXT | no | — | — |
| `review_status` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE posting_job_matches (
  posting_id TEXT NOT NULL, posting_revision INTEGER NOT NULL, job_id TEXT NOT NULL, job_revision INTEGER NOT NULL,
  match_method TEXT NOT NULL CHECK(match_method IN ('exact_title','alias','duties','manual')),
  review_status TEXT NOT NULL CHECK(review_status IN ('candidate','confirmed','rejected')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,posting_revision,job_id,job_revision),
  FOREIGN KEY(posting_id,posting_revision) REFERENCES job_posting_revisions,
  FOREIGN KEY(job_id,job_revision) REFERENCES job_revisions
);
CREATE UNIQUE INDEX one_confirmed_job ON posting_job_matches(posting_id,posting_revision)
  WHERE review_status='confirmed';
CREATE INDEX posting_by_job ON posting_job_matches(job_id,job_revision,review_status,posting_id);
```

</details>

## `posting_requirement_groups` (table)

One required/preferred/unknown logical group per ad revision.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1; FK → job_posting_revisions (PK) | — |
| `revision` | INTEGER | no | PK 2; FK → job_posting_revisions (PK) | — |
| `group_no` | INTEGER | no | PK 3 | — |
| `priority` | TEXT | no | — | — |
| `logic` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE posting_requirement_groups (
  posting_id TEXT NOT NULL, revision INTEGER NOT NULL, group_no INTEGER NOT NULL CHECK(group_no>=1),
  priority TEXT NOT NULL CHECK(priority IN ('required','preferred','unknown')),
  logic TEXT NOT NULL CHECK(logic IN ('any_of','all_of')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,revision,group_no), FOREIGN KEY(posting_id,revision) REFERENCES job_posting_revisions
);
```

</details>

## `posting_requirement_items` (table)

One requirement inside a group.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1; FK → posting_requirement_groups (PK) | — |
| `revision` | INTEGER | no | PK 2; FK → posting_requirement_groups (PK) | — |
| `group_no` | INTEGER | no | PK 3; FK → posting_requirement_groups (PK) | — |
| `item_no` | INTEGER | no | PK 4 | — |
| `requirement_kind` | TEXT | no | — | — |
| `normalized_label` | TEXT | no | — | — |
| `skill_id` | TEXT | yes | FK → skills.skill_id | — |
| `minimum_months` | INTEGER | yes | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE posting_requirement_items (
  posting_id TEXT NOT NULL, revision INTEGER NOT NULL, group_no INTEGER NOT NULL, item_no INTEGER NOT NULL CHECK(item_no>=1),
  requirement_kind TEXT NOT NULL CHECK(requirement_kind IN ('knowledge','skill','ability','tool','credential','experience','education','other')),
  normalized_label TEXT NOT NULL, skill_id TEXT REFERENCES skills(skill_id),
  minimum_months INTEGER CHECK(minimum_months>=0), evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,revision,group_no,item_no),
  FOREIGN KEY(posting_id,revision,group_no) REFERENCES posting_requirement_groups
);
```

</details>

## `immigration_filings` (table)

One DOL LCA case; not a USCIS petition or approval.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `filing_id` | TEXT | no | PK 1 | — |
| `employer_id` | TEXT | no | FK → legal_employers.employer_id | — |
| `source_program` | TEXT | no | — | — |
| `case_number` | TEXT | no | — | — |
| `visa_class` | TEXT | no | — | — |
| `decision_date` | TEXT | yes | — | — |
| `case_status` | TEXT | no | — | — |
| `filed_title` | TEXT | yes | — | — |
| `filed_soc` | TEXT | yes | — | — |
| `worksite_region` | TEXT | yes | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE immigration_filings (
  filing_id TEXT PRIMARY KEY NOT NULL, employer_id TEXT NOT NULL REFERENCES legal_employers(employer_id),
  source_program TEXT NOT NULL CHECK(source_program = 'dol_lca'),
  case_number TEXT NOT NULL, visa_class TEXT NOT NULL CHECK(visa_class IN ('H-1B','H-1B1','E-3')), decision_date TEXT, case_status TEXT NOT NULL,
  filed_title TEXT, filed_soc TEXT, worksite_region TEXT,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  UNIQUE(source_program,case_number), UNIQUE(filing_id,employer_id)
);
CREATE INDEX filings_by_employer ON immigration_filings(employer_id,visa_class,decision_date);
```

</details>

## `filing_job_matches` (table)

One reviewed candidate role/family link per filing and role revision.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `filing_id` | TEXT | no | PK 1; FK → immigration_filings.filing_id | — |
| `job_id` | TEXT | no | PK 2; FK → job_revisions (PK) | — |
| `job_revision` | INTEGER | no | PK 3; FK → job_revisions (PK) | — |
| `match_scope` | TEXT | no | — | — |
| `review_status` | TEXT | no | — | — |
| `rationale` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE filing_job_matches (
  filing_id TEXT NOT NULL REFERENCES immigration_filings(filing_id), job_id TEXT NOT NULL, job_revision INTEGER NOT NULL,
  match_scope TEXT NOT NULL CHECK(match_scope IN ('role','family')),
  review_status TEXT NOT NULL CHECK(review_status IN ('candidate','confirmed','rejected')),
  rationale TEXT NOT NULL, evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(filing_id,job_id,job_revision), FOREIGN KEY(job_id,job_revision) REFERENCES job_revisions
);
```

</details>

## `current_job_revisions` (view)

Latest stored revision per role archetype.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `job_id` | TEXT | via view | — | — |
| `revision` | INTEGER | via view | — | — |
| `canonical_title` | TEXT | via view | — | — |
| `summary` | TEXT | via view | — | — |
| `typical_responsibilities` | TEXT | via view | — | — |
| `reviewed_at` | TEXT | via view | — | — |
| `evidence_id` | INTEGER | via view | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE VIEW current_job_revisions AS
  SELECT r.* FROM job_revisions r
  WHERE r.revision=(SELECT max(r2.revision) FROM job_revisions r2 WHERE r2.job_id=r.job_id);
```

</details>

## `current_posting_revisions` (view)

Latest stored revision per ad; not a claim that it is open.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | via view | — | — |
| `revision` | INTEGER | via view | — | — |
| `advertised_title` | TEXT | via view | — | — |
| `company_id` | TEXT | via view | — | — |
| `employer_id` | TEXT | via view | — | — |
| `employer_evidence_id` | INTEGER | via view | — | — |
| `workplace_mode` | TEXT | via view | — | — |
| `first_observed_at` | TEXT | via view | — | — |
| `source_posted_at` | TEXT | via view | — | — |
| `sponsorship_statement` | TEXT | via view | — | — |
| `sponsorship_evidence_id` | INTEGER | via view | — | — |
| `evidence_id` | INTEGER | via view | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE VIEW current_posting_revisions AS
  SELECT r.* FROM job_posting_revisions r
  WHERE r.revision=(SELECT max(r2.revision) FROM job_posting_revisions r2 WHERE r2.posting_id=r.posting_id);
```

</details>

## `reviewed_posting_filing_evidence` (view)

Historical evidence for the current posting revision, exact employer and reviewed role.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | via view | — | — |
| `revision` | INTEGER | via view | — | — |
| `employer_id` | TEXT | via view | — | — |
| `job_id` | TEXT | via view | — | — |
| `job_revision` | INTEGER | via view | — | — |
| `filing_id` | TEXT | via view | — | — |
| `source_program` | TEXT | via view | — | — |
| `visa_class` | TEXT | via view | — | — |
| `case_status` | TEXT | via view | — | — |
| `decision_date` | TEXT | via view | — | — |
| `filing_evidence_id` | INTEGER | via view | — | — |
| `role_match_evidence_id` | INTEGER | via view | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE VIEW reviewed_posting_filing_evidence AS
  SELECT p.posting_id,p.revision,p.employer_id,m.job_id,m.job_revision,f.filing_id,f.source_program,
         f.visa_class,f.case_status,f.decision_date,f.evidence_id AS filing_evidence_id,
         m.evidence_id AS role_match_evidence_id
  FROM current_posting_revisions p
  JOIN posting_job_matches j ON j.posting_id=p.posting_id AND j.posting_revision=p.revision AND j.review_status='confirmed'
  JOIN filing_job_matches m ON m.job_id=j.job_id AND m.job_revision=j.job_revision AND m.match_scope='role' AND m.review_status='confirmed'
  JOIN immigration_filings f ON f.filing_id=m.filing_id AND f.employer_id=p.employer_id;
```

</details>

## `uscis_employer_year_counts` (table)

One USCIS employer-group count row from a release.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `release_id` | TEXT | no | PK 1 | — |
| `row_locator` | TEXT | no | PK 2 | — |
| `fiscal_year` | INTEGER | no | — | — |
| `employer_name_as_reported` | TEXT | no | — | — |
| `tax_id_suffix` | TEXT | yes | — | — |
| `city` | TEXT | yes | — | — |
| `state` | TEXT | yes | — | — |
| `zip_code` | TEXT | yes | — | — |
| `naics_code` | TEXT | yes | — | — |
| `initial_approvals` | INTEGER | yes | — | — |
| `initial_denials` | INTEGER | yes | — | — |
| `continuing_approvals` | INTEGER | yes | — | — |
| `continuing_denials` | INTEGER | yes | — | — |
| `reviewed_employer_id` | TEXT | yes | FK → legal_employers.employer_id | — |
| `employer_match_evidence_id` | INTEGER | yes | FK → evidence.evidence_id | — |
| `evidence_id` | INTEGER | no | FK → evidence.evidence_id | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE uscis_employer_year_counts (
  release_id TEXT NOT NULL, row_locator TEXT NOT NULL,
  fiscal_year INTEGER NOT NULL CHECK(fiscal_year>=1900),
  employer_name_as_reported TEXT NOT NULL, tax_id_suffix TEXT,
  city TEXT, state TEXT, zip_code TEXT, naics_code TEXT,
  initial_approvals INTEGER CHECK(initial_approvals>=0),
  initial_denials INTEGER CHECK(initial_denials>=0),
  continuing_approvals INTEGER CHECK(continuing_approvals>=0),
  continuing_denials INTEGER CHECK(continuing_denials>=0),
  reviewed_employer_id TEXT REFERENCES legal_employers(employer_id),
  employer_match_evidence_id INTEGER REFERENCES evidence(evidence_id),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK((reviewed_employer_id IS NULL)=(employer_match_evidence_id IS NULL)),
  PRIMARY KEY(release_id,row_locator)
);
CREATE INDEX uscis_employer_year ON uscis_employer_year_counts(reviewed_employer_id,fiscal_year);
```

</details>

## `reviewed_posting_h1b_lca_evidence` (view)

Same as reviewed filing evidence, limited to H-1B LCA cases.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | via view | — | — |
| `revision` | INTEGER | via view | — | — |
| `employer_id` | TEXT | via view | — | — |
| `job_id` | TEXT | via view | — | — |
| `job_revision` | INTEGER | via view | — | — |
| `filing_id` | TEXT | via view | — | — |
| `source_program` | TEXT | via view | — | — |
| `visa_class` | TEXT | via view | — | — |
| `case_status` | TEXT | via view | — | — |
| `decision_date` | TEXT | via view | — | — |
| `filing_evidence_id` | INTEGER | via view | — | — |
| `role_match_evidence_id` | INTEGER | via view | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE VIEW reviewed_posting_h1b_lca_evidence AS
  SELECT * FROM reviewed_posting_filing_evidence
  WHERE source_program='dol_lca' AND visa_class='H-1B';
```

</details>

## `ai_dataset_releases` (table)

One dated/versioned published dataset.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `release_id` | TEXT | no | PK 1 | — |
| `dataset_key` | TEXT | no | — | — |
| `version` | TEXT | no | — | — |
| `released_on` | TEXT | yes | — | — |
| `source_url` | TEXT | no | — | — |
| `source_sha256` | TEXT | yes | — | — |
| `rights_status` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence (PK) | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE ai_dataset_releases (
  release_id TEXT PRIMARY KEY NOT NULL,
  dataset_key TEXT NOT NULL, version TEXT NOT NULL, released_on TEXT,
  source_url TEXT NOT NULL, source_sha256 TEXT CHECK(length(source_sha256)=64),
  rights_status TEXT NOT NULL CHECK(rights_status IN ('cleared','restricted','unreviewed')),
  evidence_id INTEGER NOT NULL REFERENCES evidence,
  UNIQUE(dataset_key,version)
);
```

</details>

## `ai_release_metrics` (table)

One metric at its original scope in a dataset release.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `release_id` | TEXT | no | PK 1; FK → ai_dataset_releases (PK) | — |
| `metric_id` | TEXT | no | PK 2; FK → ai_metrics (PK) | — |
| `native_grain` | TEXT | no | PK 3 | — |
| `measure_concept` | TEXT | no | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE ai_release_metrics (
  release_id TEXT NOT NULL REFERENCES ai_dataset_releases, metric_id TEXT NOT NULL REFERENCES ai_metrics,
  native_grain TEXT NOT NULL CHECK(native_grain IN ('task','work_activity','occupation','role','firm','posting')),
  measure_concept TEXT NOT NULL, PRIMARY KEY(release_id,metric_id,native_grain)
);
```

</details>

## `work_units` (table)

One task or work activity in a source release.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `work_unit_id` | TEXT | no | PK 1 | — |
| `release_id` | TEXT | no | FK → ai_dataset_releases (PK) | — |
| `unit_kind` | TEXT | no | — | — |
| `source_record_key` | TEXT | no | — | — |
| `label` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence (PK) | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE work_units (
  work_unit_id TEXT PRIMARY KEY NOT NULL, release_id TEXT NOT NULL REFERENCES ai_dataset_releases,
  unit_kind TEXT NOT NULL CHECK(unit_kind IN ('task','work_activity')),
  source_record_key TEXT NOT NULL, label TEXT NOT NULL,
  evidence_id INTEGER NOT NULL REFERENCES evidence,
  UNIQUE(release_id,unit_kind,source_record_key)
);
```

</details>

## `occupation_work_units` (table)

One occupation linked to one task or work activity.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `taxonomy` | TEXT | no | PK 1; FK → occupation_codes (PK) | — |
| `taxonomy_version` | TEXT | no | PK 2; FK → occupation_codes (PK) | — |
| `occupation_code` | TEXT | no | PK 3; FK → occupation_codes (PK) | — |
| `work_unit_id` | TEXT | no | PK 4; FK → work_units (PK) | — |
| `evidence_id` | INTEGER | no | FK → evidence (PK) | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE occupation_work_units (
  taxonomy TEXT NOT NULL, taxonomy_version TEXT NOT NULL, occupation_code TEXT NOT NULL,
  work_unit_id TEXT NOT NULL REFERENCES work_units, evidence_id INTEGER NOT NULL REFERENCES evidence,
  PRIMARY KEY(taxonomy,taxonomy_version,occupation_code,work_unit_id),
  FOREIGN KEY(taxonomy,taxonomy_version,occupation_code) REFERENCES occupation_codes
);
```

</details>

## `work_unit_exposure` (table)

One source exposure observation per release, row and metric.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `release_id` | TEXT | no | PK 1; FK → ai_release_metrics (PK) | — |
| `source_row_key` | TEXT | no | PK 2 | — |
| `metric_id` | TEXT | no | PK 3; FK → ai_release_metrics (PK) | — |
| `native_grain` | TEXT | no | FK → ai_release_metrics (PK) | — |
| `work_unit_id` | TEXT | yes | FK → work_units (PK) | — |
| `match_status` | TEXT | no | — | — |
| `score` | REAL | yes | — | — |
| `score_status` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence (PK) | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE work_unit_exposure (
  release_id TEXT NOT NULL, source_row_key TEXT NOT NULL, metric_id TEXT NOT NULL,
  native_grain TEXT NOT NULL CHECK(native_grain IN ('task','work_activity')),
  work_unit_id TEXT REFERENCES work_units,
  match_status TEXT NOT NULL CHECK(match_status IN ('exact_text','reviewed_id','unmatched')),
  score REAL, score_status TEXT NOT NULL CHECK(score_status IN ('observed','unknown')),
  evidence_id INTEGER NOT NULL REFERENCES evidence,
  PRIMARY KEY(release_id,source_row_key,metric_id),
  FOREIGN KEY(release_id,metric_id,native_grain) REFERENCES ai_release_metrics,
  CHECK((match_status='unmatched')=(work_unit_id IS NULL)),
  CHECK((score_status='observed')=(score IS NOT NULL))
);
```

</details>

## `occupation_ai_estimates` (table)

One occupation benchmark per release, metric, method and phase.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `release_id` | TEXT | no | PK 1; FK → ai_release_metrics (PK) | — |
| `metric_id` | TEXT | no | PK 2; FK → ai_release_metrics (PK) | — |
| `native_grain` | TEXT | no | FK → ai_release_metrics (PK) | 'occupation' |
| `taxonomy` | TEXT | no | PK 3; FK → occupation_codes (PK) | — |
| `taxonomy_version` | TEXT | no | PK 4; FK → occupation_codes (PK) | — |
| `occupation_code` | TEXT | no | PK 5; FK → occupation_codes (PK) | — |
| `weighting_model` | TEXT | no | PK 6 | — |
| `phase` | TEXT | no | PK 7 | — |
| `estimate` | REAL | yes | — | — |
| `unknown_weight_share` | REAL | yes | — | — |
| `status` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence (PK) | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE occupation_ai_estimates (
  release_id TEXT NOT NULL, metric_id TEXT NOT NULL, native_grain TEXT NOT NULL DEFAULT 'occupation' CHECK(native_grain='occupation'),
  taxonomy TEXT NOT NULL, taxonomy_version TEXT NOT NULL, occupation_code TEXT NOT NULL,
  weighting_model TEXT NOT NULL, phase TEXT NOT NULL,
  estimate REAL, unknown_weight_share REAL CHECK(unknown_weight_share BETWEEN 0 AND 1),
  status TEXT NOT NULL CHECK(status IN ('estimated','not_measured')),
  evidence_id INTEGER NOT NULL REFERENCES evidence,
  PRIMARY KEY(release_id,metric_id,taxonomy,taxonomy_version,occupation_code,weighting_model,phase),
  FOREIGN KEY(release_id,metric_id,native_grain) REFERENCES ai_release_metrics,
  FOREIGN KEY(taxonomy,taxonomy_version,occupation_code) REFERENCES occupation_codes,
  CHECK((status='estimated')=(estimate IS NOT NULL))
);
```

</details>

## `firm_ai_estimates` (table)

One published firm estimate per release, metric, identifier and date.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `release_id` | TEXT | no | PK 1; FK → ai_release_metrics (PK) | — |
| `metric_id` | TEXT | no | PK 2; FK → ai_release_metrics (PK) | — |
| `native_grain` | TEXT | no | FK → ai_release_metrics (PK) | 'firm' |
| `identifier_namespace` | TEXT | no | PK 3 | — |
| `external_firm_id` | TEXT | no | PK 4 | — |
| `as_of_date` | TEXT | no | PK 5 | — |
| `employer_id` | TEXT | yes | FK → legal_employers (PK) | — |
| `match_evidence_id` | INTEGER | yes | FK → evidence (PK) | — |
| `estimate` | REAL | yes | — | — |
| `status` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence (PK) | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE firm_ai_estimates (
  release_id TEXT NOT NULL, metric_id TEXT NOT NULL, native_grain TEXT NOT NULL DEFAULT 'firm' CHECK(native_grain='firm'),
  identifier_namespace TEXT NOT NULL, external_firm_id TEXT NOT NULL, as_of_date TEXT NOT NULL,
  employer_id TEXT REFERENCES legal_employers, match_evidence_id INTEGER REFERENCES evidence,
  estimate REAL, status TEXT NOT NULL CHECK(status IN ('estimated','not_measured')),
  evidence_id INTEGER NOT NULL REFERENCES evidence,
  PRIMARY KEY(release_id,metric_id,identifier_namespace,external_firm_id,as_of_date),
  FOREIGN KEY(release_id,metric_id,native_grain) REFERENCES ai_release_metrics,
  CHECK((employer_id IS NULL)=(match_evidence_id IS NULL)),
  CHECK((status='estimated')=(estimate IS NOT NULL))
);
```

</details>

## `posting_ai_signals` (table)

One reported or inferred AI term from a posting revision.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `posting_id` | TEXT | no | PK 1; FK → job_posting_revisions (PK) | — |
| `revision` | INTEGER | no | PK 2; FK → job_posting_revisions (PK) | — |
| `signal_no` | INTEGER | no | PK 3 | — |
| `signal_kind` | TEXT | no | — | — |
| `normalized_label` | TEXT | no | — | — |
| `evidence_id` | INTEGER | no | FK → evidence (PK) | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE TABLE posting_ai_signals (
  posting_id TEXT NOT NULL, revision INTEGER NOT NULL, signal_no INTEGER NOT NULL,
  signal_kind TEXT NOT NULL CHECK(signal_kind IN ('ai_skill_stated','ai_duty_stated','ai_tool_stated','ai_language_inferred')),
  normalized_label TEXT NOT NULL, evidence_id INTEGER NOT NULL REFERENCES evidence,
  PRIMARY KEY(posting_id,revision,signal_no),
  FOREIGN KEY(posting_id,revision) REFERENCES job_posting_revisions
);
```

</details>

## `role_occupation_exposure` (view)

Legacy context join to occupation benchmarks; never a role exposure measurement.

| Field | Type | Null policy | Key / reference | Default |
| --- | --- | --- | --- | --- |
| `job_id` | TEXT | via view | — | — |
| `job_revision` | INTEGER | via view | — | — |
| `mapping_relation` | TEXT | via view | — | — |
| `mapping_evidence_id` | INTEGER | via view | — | — |
| `release_id` | TEXT | via view | — | — |
| `metric_id` | TEXT | via view | — | — |
| `native_grain` | TEXT | via view | — | — |
| `taxonomy` | TEXT | via view | — | — |
| `taxonomy_version` | TEXT | via view | — | — |
| `occupation_code` | TEXT | via view | — | — |
| `weighting_model` | TEXT | via view | — | — |
| `phase` | TEXT | via view | — | — |
| `estimate` | REAL | via view | — | — |
| `unknown_weight_share` | REAL | via view | — | — |
| `status` | TEXT | via view | — | — |
| `evidence_id` | INTEGER | via view | — | — |

<details><summary>Exact SQL, checks, enums and keys</summary>

```sql
CREATE VIEW role_occupation_exposure AS
  SELECT j.job_id,j.revision AS job_revision,j.relation AS mapping_relation,
         j.evidence_id AS mapping_evidence_id,e.*
  FROM job_occupations j JOIN occupation_ai_estimates e
   USING(taxonomy,taxonomy_version,occupation_code)
  WHERE j.relation IN ('exact','broader','narrower');
```

</details>
