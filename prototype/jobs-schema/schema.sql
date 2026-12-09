-- Jobs & companies v2.2. Fresh SQLite prototype; not a migration or D1 deployment.
PRAGMA foreign_keys = ON;

CREATE TABLE evidence (
  evidence_id INTEGER PRIMARY KEY,
  source_url TEXT NOT NULL, source_kind TEXT NOT NULL CHECK(source_kind IN
    ('official_registry','employer_site','job_board','occupational_dataset','research_dataset','review')),
  source_revision TEXT NOT NULL, locator TEXT NOT NULL, observed_at TEXT NOT NULL,
  assertion_type TEXT NOT NULL CHECK(assertion_type IN ('source_stated','verified','inferred')),
  UNIQUE(source_url, source_revision, locator, observed_at, assertion_type)
);

CREATE TABLE job_families (
  family_id TEXT PRIMARY KEY NOT NULL, name TEXT NOT NULL UNIQUE
);
CREATE TABLE jobs (
  job_id TEXT PRIMARY KEY NOT NULL,
  family_id TEXT NOT NULL REFERENCES job_families(family_id),
  slug TEXT NOT NULL UNIQUE
);
CREATE TABLE job_revisions (
  job_id TEXT NOT NULL REFERENCES jobs(job_id), revision INTEGER NOT NULL CHECK(revision > 0),
  canonical_title TEXT NOT NULL, summary TEXT NOT NULL, typical_responsibilities TEXT NOT NULL,
  reviewed_at TEXT NOT NULL, evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(job_id, revision)
);
CREATE TABLE job_title_aliases (
  job_id TEXT NOT NULL, revision INTEGER NOT NULL, alias_key TEXT NOT NULL, display_title TEXT NOT NULL,
  locale TEXT NOT NULL DEFAULT 'en-US', alias_kind TEXT NOT NULL CHECK(alias_kind IN ('synonym','search_variant','ambiguous')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(job_id, revision, alias_key, locale),
  FOREIGN KEY(job_id, revision) REFERENCES job_revisions(job_id, revision)
);
CREATE TABLE skills (
  skill_id TEXT PRIMARY KEY NOT NULL, label TEXT NOT NULL, description TEXT NOT NULL,
  kind TEXT NOT NULL CHECK(kind IN ('knowledge','skill','ability','tool','credential')),
  vocabulary TEXT NOT NULL, vocabulary_version TEXT NOT NULL, source_key TEXT NOT NULL,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  UNIQUE(vocabulary, vocabulary_version, source_key)
);
CREATE TABLE job_skills (
  job_id TEXT NOT NULL, revision INTEGER NOT NULL, skill_id TEXT NOT NULL REFERENCES skills(skill_id),
  importance TEXT NOT NULL CHECK(importance IN ('core','common','specialized')),
  proficiency TEXT CHECK(proficiency IN ('foundational','working','advanced')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(job_id, revision, skill_id),
  FOREIGN KEY(job_id, revision) REFERENCES job_revisions(job_id, revision)
);
CREATE TABLE occupation_codes (
  taxonomy TEXT NOT NULL, taxonomy_version TEXT NOT NULL, occupation_code TEXT NOT NULL,
  title TEXT NOT NULL, evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(taxonomy,taxonomy_version,occupation_code)
);
CREATE TABLE job_occupations (
  job_id TEXT NOT NULL, revision INTEGER NOT NULL,
  taxonomy TEXT NOT NULL, taxonomy_version TEXT NOT NULL, occupation_code TEXT NOT NULL,
  relation TEXT NOT NULL CHECK(relation IN ('exact','broader','narrower','candidate')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(job_id,revision,taxonomy,taxonomy_version,occupation_code),
  FOREIGN KEY(job_id,revision) REFERENCES job_revisions(job_id,revision),
  FOREIGN KEY(taxonomy,taxonomy_version,occupation_code) REFERENCES occupation_codes
);
CREATE TABLE ai_metrics (
  metric_id TEXT PRIMARY KEY NOT NULL, method_version TEXT NOT NULL, metric_key TEXT NOT NULL,
  description TEXT NOT NULL, unit TEXT NOT NULL, evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  UNIQUE(method_version,metric_key)
);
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
CREATE TABLE companies (
  company_id TEXT PRIMARY KEY NOT NULL, name TEXT NOT NULL, website_url TEXT UNIQUE
);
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
CREATE TABLE legal_employers (
  employer_id TEXT PRIMARY KEY NOT NULL, legal_name TEXT NOT NULL,
  country_code TEXT NOT NULL, registry_namespace TEXT, registry_id TEXT,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK((registry_namespace IS NULL)=(registry_id IS NULL)),
  UNIQUE(country_code,registry_namespace,registry_id)
);
CREATE TABLE employer_company_links (
  employer_id TEXT NOT NULL REFERENCES legal_employers(employer_id),
  company_id TEXT NOT NULL REFERENCES companies(company_id),
  valid_from TEXT NOT NULL, valid_until TEXT, evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK(valid_until IS NULL OR valid_until>=valid_from),
  PRIMARY KEY(employer_id,company_id,valid_from)
);
CREATE TABLE company_financials (
  company_id TEXT NOT NULL REFERENCES companies(company_id),
  metric_key TEXT NOT NULL, period_start TEXT NOT NULL, period_end TEXT NOT NULL,
  period_kind TEXT NOT NULL CHECK(period_kind IN ('quarter','fiscal_year','year_to_date','point_in_time')),
  currency TEXT NOT NULL CHECK(length(currency)=3), amount_minor_units INTEGER NOT NULL,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK(period_end>=period_start),
  PRIMARY KEY(company_id,metric_key,period_start,period_end,period_kind,evidence_id)
);
CREATE TABLE company_ai_observations (
  company_id TEXT NOT NULL REFERENCES companies(company_id),
  as_of_date TEXT NOT NULL, measure_kind TEXT NOT NULL CHECK(measure_kind IN ('workforce_exposure','reported_adoption','product_use','investment_plan','hiring_signal')),
  metric_id TEXT NOT NULL REFERENCES ai_metrics(metric_id), metric_value REAL, observation_text TEXT,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK(metric_value IS NOT NULL OR observation_text IS NOT NULL),
  PRIMARY KEY(company_id,as_of_date,measure_kind,metric_id,evidence_id)
);
CREATE TABLE boards (
  board_id TEXT PRIMARY KEY NOT NULL, provider TEXT NOT NULL, provider_board_key TEXT NOT NULL,
  company_id TEXT REFERENCES companies(company_id), board_url TEXT NOT NULL,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  UNIQUE(provider,provider_board_key)
);
CREATE TABLE board_checks (
  check_id INTEGER PRIMARY KEY, board_id TEXT NOT NULL REFERENCES boards(board_id), checked_at TEXT NOT NULL,
  result TEXT NOT NULL CHECK(result IN ('complete','partial','unavailable','redirect')),
  returned_count INTEGER CHECK(returned_count>=0), evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  CHECK(result!='complete' OR returned_count IS NOT NULL),
  UNIQUE(board_id,check_id)
);
CREATE TABLE job_postings (
  posting_id TEXT PRIMARY KEY NOT NULL, board_id TEXT NOT NULL REFERENCES boards(board_id),
  external_posting_id TEXT NOT NULL, canonical_url TEXT NOT NULL,
  UNIQUE(board_id,external_posting_id), UNIQUE(posting_id,board_id)
);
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
CREATE TABLE posting_employment_types (
  posting_id TEXT NOT NULL, revision INTEGER NOT NULL,
  schedule TEXT NOT NULL CHECK(schedule IN ('full_time','part_time','other','unknown')),
  engagement TEXT NOT NULL CHECK(engagement IN ('employee','contract','internship','temporary','volunteer','other','unknown')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,revision,schedule,engagement),
  FOREIGN KEY(posting_id,revision) REFERENCES job_posting_revisions
);
CREATE TABLE posting_locations (
  posting_id TEXT NOT NULL, revision INTEGER NOT NULL, ordinal INTEGER NOT NULL CHECK(ordinal>=1),
  raw_label TEXT NOT NULL, country_code TEXT, region_code TEXT, city TEXT,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,revision,ordinal), FOREIGN KEY(posting_id,revision) REFERENCES job_posting_revisions
);
CREATE TABLE posting_observations (
  posting_id TEXT NOT NULL, board_id TEXT NOT NULL, check_id INTEGER NOT NULL,
  state TEXT NOT NULL CHECK(state IN ('listed','explicitly_closed','not_listed','not_checked')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,check_id),
  FOREIGN KEY(posting_id,board_id) REFERENCES job_postings(posting_id,board_id),
  FOREIGN KEY(board_id,check_id) REFERENCES board_checks(board_id,check_id)
);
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
CREATE TABLE posting_requirement_groups (
  posting_id TEXT NOT NULL, revision INTEGER NOT NULL, group_no INTEGER NOT NULL CHECK(group_no>=1),
  priority TEXT NOT NULL CHECK(priority IN ('required','preferred','unknown')),
  logic TEXT NOT NULL CHECK(logic IN ('any_of','all_of')),
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,revision,group_no), FOREIGN KEY(posting_id,revision) REFERENCES job_posting_revisions
);
CREATE TABLE posting_requirement_items (
  posting_id TEXT NOT NULL, revision INTEGER NOT NULL, group_no INTEGER NOT NULL, item_no INTEGER NOT NULL CHECK(item_no>=1),
  requirement_kind TEXT NOT NULL CHECK(requirement_kind IN ('knowledge','skill','ability','tool','credential','experience','education','other')),
  normalized_label TEXT NOT NULL, skill_id TEXT REFERENCES skills(skill_id),
  minimum_months INTEGER CHECK(minimum_months>=0), evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(posting_id,revision,group_no,item_no),
  FOREIGN KEY(posting_id,revision,group_no) REFERENCES posting_requirement_groups
);
CREATE TABLE immigration_filings (
  filing_id TEXT PRIMARY KEY NOT NULL, employer_id TEXT NOT NULL REFERENCES legal_employers(employer_id),
  source_program TEXT NOT NULL CHECK(source_program = 'dol_lca'),
  case_number TEXT NOT NULL, visa_class TEXT NOT NULL CHECK(visa_class IN ('H-1B','H-1B1','E-3')), decision_date TEXT, case_status TEXT NOT NULL,
  filed_title TEXT, filed_soc TEXT, worksite_region TEXT,
  evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  UNIQUE(source_program,case_number), UNIQUE(filing_id,employer_id)
);
CREATE TABLE filing_job_matches (
  filing_id TEXT NOT NULL REFERENCES immigration_filings(filing_id), job_id TEXT NOT NULL, job_revision INTEGER NOT NULL,
  match_scope TEXT NOT NULL CHECK(match_scope IN ('role','family')),
  review_status TEXT NOT NULL CHECK(review_status IN ('candidate','confirmed','rejected')),
  rationale TEXT NOT NULL, evidence_id INTEGER NOT NULL REFERENCES evidence(evidence_id),
  PRIMARY KEY(filing_id,job_id,job_revision), FOREIGN KEY(job_id,job_revision) REFERENCES job_revisions
);
CREATE INDEX job_alias_lookup ON job_title_aliases(alias_key,locale);
CREATE INDEX posting_by_job ON posting_job_matches(job_id,job_revision,review_status,posting_id);
CREATE INDEX posting_by_company ON job_posting_revisions(company_id,posting_id,revision);
CREATE INDEX filings_by_employer ON immigration_filings(employer_id,visa_class,decision_date);
CREATE INDEX board_checks_recent ON board_checks(board_id,checked_at DESC);
CREATE VIEW current_job_revisions AS
  SELECT r.* FROM job_revisions r
  WHERE r.revision=(SELECT max(r2.revision) FROM job_revisions r2 WHERE r2.job_id=r.job_id);
CREATE VIEW current_posting_revisions AS
  SELECT r.* FROM job_posting_revisions r
  WHERE r.revision=(SELECT max(r2.revision) FROM job_posting_revisions r2 WHERE r2.posting_id=r.posting_id);
-- Historical role evidence only. This never changes the posting's sponsorship_statement.
CREATE VIEW reviewed_posting_filing_evidence AS
  SELECT p.posting_id,p.revision,p.employer_id,m.job_id,m.job_revision,f.filing_id,f.source_program,
         f.visa_class,f.case_status,f.decision_date,f.evidence_id AS filing_evidence_id,
         m.evidence_id AS role_match_evidence_id
  FROM current_posting_revisions p
  JOIN posting_job_matches j ON j.posting_id=p.posting_id AND j.posting_revision=p.revision AND j.review_status='confirmed'
  JOIN filing_job_matches m ON m.job_id=j.job_id AND m.job_revision=j.job_revision AND m.match_scope='role' AND m.review_status='confirmed'
  JOIN immigration_filings f ON f.filing_id=m.filing_id AND f.employer_id=p.employer_id;

-- USCIS public data: one source row per employer grouping in a release, not an individual petition.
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
-- Public H-1B role-level lookup: DOL determinations only. Not USCIS approvals or current sponsorship.
CREATE VIEW reviewed_posting_h1b_lca_evidence AS
  SELECT * FROM reviewed_posting_filing_evidence
  WHERE source_program='dol_lca' AND visa_class='H-1B';

-- AI exposure detail, additive after jobs-and-companies-v2.1.sql.
PRAGMA foreign_keys=ON;

CREATE TABLE ai_dataset_releases (
  release_id TEXT PRIMARY KEY NOT NULL,
  dataset_key TEXT NOT NULL, version TEXT NOT NULL, released_on TEXT,
  source_url TEXT NOT NULL, source_sha256 TEXT CHECK(length(source_sha256)=64),
  rights_status TEXT NOT NULL CHECK(rights_status IN ('cleared','restricted','unreviewed')),
  evidence_id INTEGER NOT NULL REFERENCES evidence,
  UNIQUE(dataset_key,version)
);
CREATE TABLE ai_release_metrics (
  release_id TEXT NOT NULL REFERENCES ai_dataset_releases, metric_id TEXT NOT NULL REFERENCES ai_metrics,
  native_grain TEXT NOT NULL CHECK(native_grain IN ('task','work_activity','occupation','role','firm','posting')),
  measure_concept TEXT NOT NULL, PRIMARY KEY(release_id,metric_id,native_grain)
);
CREATE TABLE work_units (
  work_unit_id TEXT PRIMARY KEY NOT NULL, release_id TEXT NOT NULL REFERENCES ai_dataset_releases,
  unit_kind TEXT NOT NULL CHECK(unit_kind IN ('task','work_activity')),
  source_record_key TEXT NOT NULL, label TEXT NOT NULL,
  evidence_id INTEGER NOT NULL REFERENCES evidence,
  UNIQUE(release_id,unit_kind,source_record_key)
);
CREATE TABLE occupation_work_units (
  taxonomy TEXT NOT NULL, taxonomy_version TEXT NOT NULL, occupation_code TEXT NOT NULL,
  work_unit_id TEXT NOT NULL REFERENCES work_units, evidence_id INTEGER NOT NULL REFERENCES evidence,
  PRIMARY KEY(taxonomy,taxonomy_version,occupation_code,work_unit_id),
  FOREIGN KEY(taxonomy,taxonomy_version,occupation_code) REFERENCES occupation_codes
);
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
CREATE TABLE posting_ai_signals (
  posting_id TEXT NOT NULL, revision INTEGER NOT NULL, signal_no INTEGER NOT NULL,
  signal_kind TEXT NOT NULL CHECK(signal_kind IN ('ai_skill_stated','ai_duty_stated','ai_tool_stated','ai_language_inferred')),
  normalized_label TEXT NOT NULL, evidence_id INTEGER NOT NULL REFERENCES evidence,
  PRIMARY KEY(posting_id,revision,signal_no),
  FOREIGN KEY(posting_id,revision) REFERENCES job_posting_revisions
);
-- Connect versioned role archetypes to occupation estimates; leave each model/phase separate.
CREATE VIEW role_occupation_exposure AS
  SELECT j.job_id,j.revision AS job_revision,j.relation AS mapping_relation,
         j.evidence_id AS mapping_evidence_id,e.*
  FROM job_occupations j JOIN occupation_ai_estimates e
   USING(taxonomy,taxonomy_version,occupation_code)
  WHERE j.relation IN ('exact','broader','narrower');
