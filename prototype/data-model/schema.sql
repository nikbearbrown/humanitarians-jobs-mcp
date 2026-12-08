PRAGMA foreign_keys=ON;
CREATE TABLE sources(id TEXT PRIMARY KEY NOT NULL, uri TEXT NOT NULL, revision TEXT NOT NULL);
CREATE TABLE companies(id TEXT PRIMARY KEY NOT NULL, name TEXT NOT NULL, sector TEXT, segment TEXT, source TEXT NOT NULL REFERENCES sources);
-- Additional directory identities remain separate until a sourced identity match is reviewed.
CREATE TABLE directory_companies(id TEXT PRIMARY KEY NOT NULL, name TEXT NOT NULL, website TEXT, industry TEXT, city TEXT,
 review_status TEXT, checked_on TEXT, careers_url TEXT, headcount_min INTEGER, headcount_max INTEGER,
 headcount_as_of TEXT, evidence_url TEXT, source TEXT NOT NULL REFERENCES sources);
CREATE TABLE company_links(directory_id TEXT REFERENCES directory_companies, company_id TEXT REFERENCES companies,
 evidence_locator TEXT NOT NULL, PRIMARY KEY(directory_id,company_id));
CREATE TABLE legal_entities(id TEXT PRIMARY KEY NOT NULL, company_id TEXT REFERENCES companies, name TEXT NOT NULL,
 registry TEXT, registry_id TEXT, source TEXT NOT NULL REFERENCES sources, evidence_locator TEXT NOT NULL,
 UNIQUE(registry,registry_id));
CREATE TABLE company_facts(company_id TEXT REFERENCES companies, fact_kind TEXT NOT NULL, value TEXT NOT NULL,
 observed_on TEXT NOT NULL, source TEXT REFERENCES sources, evidence_locator TEXT NOT NULL,
 PRIMARY KEY(company_id,fact_kind,observed_on,source,evidence_locator));
CREATE TABLE financial_observations(entity_id TEXT REFERENCES legal_entities, metric TEXT NOT NULL, period_end TEXT NOT NULL,
 period_start TEXT NOT NULL, filed_on TEXT NOT NULL, value REAL NOT NULL, unit TEXT NOT NULL,
 source TEXT REFERENCES sources, evidence_locator TEXT NOT NULL,
 PRIMARY KEY(entity_id,metric,period_end,period_start,unit,source,evidence_locator));
CREATE TABLE role_families(version TEXT NOT NULL, id TEXT NOT NULL, label TEXT NOT NULL, PRIMARY KEY(version,id));
CREATE TABLE occupations(version TEXT NOT NULL, soc TEXT NOT NULL, title TEXT NOT NULL, PRIMARY KEY(version,soc));
CREATE TABLE title_aliases(source TEXT REFERENCES sources, alias TEXT NOT NULL, lookup TEXT NOT NULL,
 family_version TEXT, family_id TEXT, occupation_version TEXT, occupation_soc TEXT,
 CHECK((family_id IS NOT NULL AND family_version IS NOT NULL AND occupation_soc IS NULL AND occupation_version IS NULL)
    OR (occupation_soc IS NOT NULL AND occupation_version IS NOT NULL AND family_id IS NULL AND family_version IS NULL)),
 FOREIGN KEY(family_version,family_id) REFERENCES role_families,
 FOREIGN KEY(occupation_version,occupation_soc) REFERENCES occupations);
CREATE INDEX alias_lookup ON title_aliases(lookup,source);
CREATE TABLE family_occupation_mapping(family_version TEXT, family_id TEXT, occupation_version TEXT, soc TEXT,
 method TEXT NOT NULL, reviewed INTEGER NOT NULL CHECK(reviewed IN (0,1)), source TEXT NOT NULL REFERENCES sources,
 evidence_locator TEXT NOT NULL,
 FOREIGN KEY(family_version,family_id) REFERENCES role_families,
 FOREIGN KEY(occupation_version,soc) REFERENCES occupations,
 PRIMARY KEY(family_version,family_id,occupation_version,soc,source,evidence_locator));
CREATE TABLE occupation_requirements(version TEXT, soc TEXT, kind TEXT NOT NULL CHECK(kind IN ('knowledge','skill','ability','experience','credential')),
 concept_id TEXT NOT NULL, label TEXT NOT NULL, scale TEXT NOT NULL, score REAL, source TEXT REFERENCES sources,
 FOREIGN KEY(version,soc) REFERENCES occupations, PRIMARY KEY(version,soc,kind,concept_id,scale,source));
CREATE TABLE board_checks(provider TEXT NOT NULL, board TEXT NOT NULL, checked_on TEXT NOT NULL,
 company_id TEXT REFERENCES companies, outcome TEXT NOT NULL CHECK(outcome IN ('ok','error')),
 postings INTEGER, source_url TEXT, CHECK((outcome='ok' AND postings>=0 AND postings IS NOT NULL) OR (outcome='error' AND postings IS NULL)),
 PRIMARY KEY(provider,board,checked_on));
CREATE TABLE postings(id TEXT PRIMARY KEY NOT NULL, provider TEXT NOT NULL, board TEXT NOT NULL, source_id TEXT NOT NULL,
 company_id TEXT REFERENCES companies, snapshot_day TEXT NOT NULL, title TEXT NOT NULL, title_lookup TEXT NOT NULL, url TEXT NOT NULL,
 workplace TEXT, employment_type TEXT, first_seen TEXT NOT NULL,last_seen TEXT NOT NULL, posted_at TEXT, updated_at TEXT,
 status TEXT NOT NULL CHECK(status IN ('open','gone')), description_sha256 TEXT, source_url TEXT,
 family_version TEXT, family_id TEXT, title_rule TEXT,
 FOREIGN KEY(family_version,family_id) REFERENCES role_families, UNIQUE(provider,board,source_id));
CREATE INDEX posting_title ON postings(title_lookup,status);
CREATE INDEX posting_family ON postings(family_version,family_id,status);
CREATE INDEX posting_company ON postings(company_id,status);
CREATE TABLE posting_locations(posting_id TEXT REFERENCES postings, ordinal INTEGER, location_raw TEXT NOT NULL, PRIMARY KEY(posting_id,ordinal));
CREATE TABLE posting_compensation(posting_id TEXT PRIMARY KEY REFERENCES postings, min_value REAL, max_value REAL, currency TEXT, interval TEXT);
CREATE TABLE posting_requirements(posting_id TEXT REFERENCES postings, revision TEXT, requirement_key TEXT, alternative_group TEXT,
 kind TEXT NOT NULL, term TEXT NOT NULL, priority TEXT NOT NULL CHECK(priority IN ('required','preferred','unknown')),
 min_months INTEGER CHECK(min_months>=0), source TEXT REFERENCES sources, evidence_locator TEXT NOT NULL,
 PRIMARY KEY(posting_id,revision,requirement_key));
CREATE TABLE role_exposure(version TEXT,soc TEXT,weight_model TEXT,phase TEXT, activity_share REAL,
 ai_weighted_share REAL,task_count INTEGER NOT NULL,unmatched_task_count INTEGER NOT NULL,
 source TEXT REFERENCES sources, CHECK(unmatched_task_count BETWEEN 0 AND task_count),
 FOREIGN KEY(version,soc) REFERENCES occupations, PRIMARY KEY(version,soc,weight_model,phase,source));
CREATE TABLE posting_ai_signals(posting_id TEXT REFERENCES postings, revision TEXT, signal TEXT,
 source TEXT REFERENCES sources,evidence_locator TEXT NOT NULL, PRIMARY KEY(posting_id,revision,signal,source));
CREATE TABLE company_ai_observations(company_id TEXT REFERENCES companies, metric TEXT, observed_on TEXT,
 window_start TEXT, window_end TEXT, numerator REAL, denominator REAL, unit TEXT NOT NULL, method TEXT NOT NULL,
 basis TEXT NOT NULL CHECK(basis IN ('direct_evidence','posting_mix_proxy','occupational_mix_model')),
 source TEXT REFERENCES sources,evidence_locator TEXT NOT NULL,
 CHECK(basis='direct_evidence' OR (denominator>0 AND denominator IS NOT NULL AND numerator IS NOT NULL AND window_start IS NOT NULL AND window_end IS NOT NULL)),
 PRIMARY KEY(company_id,metric,observed_on,basis,source,evidence_locator));
CREATE VIEW posting_snapshot_status AS
SELECT p.id,p.company_id,p.status AS collector_status,p.last_seen,b.outcome AS board_outcome,
 CASE WHEN b.outcome='ok' AND p.status='open' AND p.last_seen=p.snapshot_day THEN 'observed_open'
 WHEN b.outcome='ok' AND p.status='gone' THEN 'not_listed_in_snapshot'
 ELSE 'unverified' END AS evidence_status
FROM postings p LEFT JOIN board_checks b ON p.provider=b.provider AND p.board=b.board AND p.snapshot_day=b.checked_on;
