# Source register

**52 top-level catalog rows + 67 entries in the expanded Human Share manifest.** These are entries, not unique datasets: the portfolios repeat sources and the expanded manifest includes umbrella entries.

Pinned sources: [HAI Research dataset catalog](https://github.com/nikbearbrown/hai-research/blob/99ac3ccab18e1db1df458e5a525a015189330ece/datasets/README.md) and [Human Share manifest](https://github.com/nikbearbrown/the-human-share/blob/8392fe117349c0d1a602275892879ac4122db174/data/manifest.yaml). Catalog status is not independently verified access. See the [analysis](README.md) and [field crosswalk](../../prototype/jobs-schema/data-dictionary/source-crosswalk.md) for inspected fields, counts and serving gates.

## AI exposure, jobs, skills, and curricula

| Catalog entry | Disposition for this MCP |
| --- | --- |
| O*NET occupation tasks, ratings, titles and work descriptors | Buildable official occupation/task/capability context. Archive headers and path counts checked. |
| Anthropic Economic Index task penetration | Buildable pinned task evidence after terms and definition check; matched counts reproduced. |
| Microsoft Working with AI work-activity scores | Independent IWA/occupation context; pinned headers and license checked. |
| LinkedIn job-ad snapshot, January 2024 | Historical title research only; no raw ads or current vacancy claims. |
| Humanitarians AI employer-board snapshots | Buildable public posting facts and dated board receipts; pinned Dec 9 receipt read. |
| Employer filings and organization evidence | Registry/company enrichment and scoped historical filing evidence after identity and coverage checks. |
| Seven-facet mapping and fixed study snapshots | Research-grade derived labels; hold pending adjudication. |
| Northeastern SEIS/MGEN syllabus corpus ([Newton term indexes](#northeastern-seismgen-syllabus-portal)) | Only approved catalog/section links and reviewed capability claims; no PDF, private path or student work. |
| Irreducibly Human Work Lexicon and Skills Lexicon | Vocabulary concept IDs and versioned edges; independently review labels and reuse. |

## AI-Attributed Layoffs

| Catalog entry | Disposition for this MCP |
| --- | --- |
| AI Layoffs register (AI Layoffs Index) | Research-only event context; licensed or unverified inputs excluded. |
| Layoffs.fyi AI tracker | Research-only event context; licensed or unverified inputs excluded. |
| Revelio Labs on WRDS: Individual, WARN Layoffs, Workforce Dynamics, Job Postings | Research-only event context; licensed or unverified inputs excluded. |
| Layoff disclosures: SEC 8-K Item 2.05, 10-K text, state WARN notices, earnings calls | Research-only event context; licensed or unverified inputs excluded. |

## The Creative Engineer

| Catalog entry | Disposition for this MCP |
| --- | --- |
| Revelio Labs on WRDS: Job Postings (with text), Individual, Workforce Dynamics | Research only or unavailable; do not serve. |
| Lightcast (formerly Burning Glass) historical job postings | Research only or unavailable; do not serve. |
| O*NET release from before November 2022 | Separate earlier release for research comparison; not live enrichment. |
| Eloundou et al. task-level exposure labels ("GPTs are GPTs") | Pinned independent task-label dataset; stage separate rubric after mapping checks. |
| Occupational slack: CPS monthly microdata | Research only or unavailable; do not serve. |
| SEC Form D filings | Issuer and offering evidence candidate, not employer/site identity without review. |
| Effort survey of co-op supervisors or alumni | Research only or unavailable; do not serve. |

## Treating AI as a Macro Shock

| Catalog entry | Disposition for this MCP |
| --- | --- |
| SEC Financial Statement Data Sets and EDGAR bulk | Reviewed public issuer identity and dated financial facts candidate; do not ship the research panel. |
| FRED, published macro shocks and French factor returns | Research-only context; no listing, skills or company serving projection. |
| CRSP daily stock file, CIZ | Restricted research only; no reads or exports in this audit. |
| Compustat North America quarterly fundamentals | Restricted research only; no reads or exports in this audit. |
| CRSP–Compustat Merged historical links | Restricted research only; no reads or exports in this audit. |
| Pre-2020 exposure and later comparison measures | Research-only context; no listing, skills or company serving projection. |
| Dated AI events, prices, and capability measures | Research-only context; no listing, skills or company serving projection. |

## Paper-by-paper crosswalk

| Catalog entry | Disposition for this MCP |
| --- | --- |
| A New Shape for Work | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| The Human Share | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| The Shape of the First Rung | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| The Junior's Curve: Employer Demand | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| The Junior's Curve: Coding Agents | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| AI Jobs Map / Shape of Company | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| Reading Work Through Seven Facets | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| Treating AI as a Macro Shock | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| AI-Attributed Layoffs | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| The Creative Engineer | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| Who Gets an Interview? | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| Irreducibly Human Work Lexicon | Research lineage only; deduplicate inputs against source-level entries. No participant records or research-only derived rows. |
| NanoLex | Out of scope for this MCP; no derivation. |
| Clinical Treatments and Procedures Lexicon | Out of scope for this MCP; no derivation. |
| Disease, Syndromes and Symptoms Lexicon | Out of scope for this MCP; no derivation. |
| Drugs and Recreational Drug Use Lexicon | Out of scope for this MCP; no derivation. |
| Computational Skepticism for AI Pilot Assurance | Out of scope for this MCP; no derivation. |
| AI+1 | Out of scope for this MCP; no derivation. |
| Frictional: Measuring the Struggle | Out of scope for this MCP; no derivation. |
| Auditing the Making | Out of scope for this MCP; no derivation. |
| Process Evidence in Practice | Out of scope for this MCP; no derivation. |
| Medhavy oncology glossary ensemble | Out of scope for this MCP; no derivation. |
| Residual connections in Raman spectroscopy | Out of scope for this MCP; no derivation. |
| SERS machine-learning review | Out of scope for this MCP; no derivation. |
| MoE Causal Atlas; Teaching a CNN to Know When It Is Wrong; HEP streaming fraud series | Out of scope for this MCP; no derivation. |

## Human Share source manifest (expanded)

Status is the manifest's own label (`have`, `partial`, `missing`, `needs_human`), not a fresh verification of the copy or rights. The audit supplement identifies what was inspected in this pass.

| Dataset ID | Manifest status | Serving disposition |
| --- | --- | --- |
| `onet_31_0_full_text` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_abilities` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_essential_skills` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_transferable_skills` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_knowledge` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_work_activities` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_iwas` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_dwas` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_task_statements` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_tasks_to_dwas` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_work_context` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_work_styles` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_occupation_data` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_job_zones` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_content_model_reference` | have | Occupation/capability/task context; only approved release and scoped mappings. |
| `onet_30_2_full_text` | have | Catalogued only; do not assume live access or serving readiness. |
| `explorer_neon_onet_bls` | missing | Catalogued only; do not assume live access or serving readiness. |
| `bls_oews_national_may2024` | partial | Context for wages, occupation or education only; no current ad claims. |
| `bls_oews_may2025` | needs_human | Context for wages, occupation or education only; no current ad claims. |
| `bls_employment_projections` | needs_human | Context for wages, occupation or education only; no current ad claims. |
| `bls_ai_exposure_categories` | have | Context for wages, occupation or education only; no current ad claims. |
| `yale_budget_lab_exposure` | have | Research only or missing. No serving rights assumed. |
| `felten_aioe` | have | Research only or missing. No serving rights assumed. |
| `eloundou_gpts_are_gpts` | have | Official header/license verified here; separate research measure pending crosswalk. |
| `eisfeldt_genai_exposure` | partial | Research only or missing. No serving rights assumed. |
| `webb_patents` | missing | Research only or missing. No serving rights assumed. |
| `microsoft_ai_applicability` | have | Official header/license verified here; separate research measure pending crosswalk. |
| `daioe_dynamic_aioe` | missing | Research only or missing. No serving rights assumed. |
| `aei_labor_market_impacts_task_penetration` | partial | Keep native scope and release; only the pinned penetration file was measured here. Missing releases are not ready. |
| `aei_release_2025_02_10` | missing | Keep native scope and release; only the pinned penetration file was measured here. Missing releases are not ready. |
| `aei_release_2025_03_27` | have | Keep native scope and release; only the pinned penetration file was measured here. Missing releases are not ready. |
| `aei_release_2025_09_15` | missing | Keep native scope and release; only the pinned penetration file was measured here. Missing releases are not ready. |
| `aei_release_2026_01_15` | missing | Keep native scope and release; only the pinned penetration file was measured here. Missing releases are not ready. |
| `aei_release_2026_03_24` | missing | Keep native scope and release; only the pinned penetration file was measured here. Missing releases are not ready. |
| `aei_release_2026_06_26` | have | Keep native scope and release; only the pinned penetration file was measured here. Missing releases are not ready. |
| `aei_robot_exposure` | missing | Keep native scope and release; only the pinned penetration file was measured here. Missing releases are not ready. |
| `ai_jobs_open_postings_daily` | have | Pilot input; inspected dated receipts. Approved fields only. |
| `ats_descriptions_2026_11_11` | have | Historical or candidate coverage only; provenance and rights gate. No bulk ad text. |
| `lectern_runs` | partial | Historical or candidate coverage only; provenance and rights gate. No bulk ad text. |
| `reallocation_engine_listings` | missing | Historical or candidate coverage only; provenance and rights gate. No bulk ad text. |
| `kaggle_linkedin_2024_asaniczka` | have | Historical or candidate coverage only; provenance and rights gate. No bulk ad text. |
| `kaggle_jobs_archive` | partial | Historical or candidate coverage only; provenance and rights gate. No bulk ad text. |
| `web_data_commons_jobposting` | partial | Historical or candidate coverage only; provenance and rights gate. No bulk ad text. |
| `usajobs_api` | needs_human | Historical or candidate coverage only; provenance and rights gate. No bulk ad text. |
| `lightcast_postings` | needs_human | Historical or candidate coverage only; provenance and rights gate. No bulk ad text. |
| `seis_fall_2026_syllabi` | partial | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `seis_newton_syllabus_snapshots` | partial | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `course_info7375_prompt_engineering` | have | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `course_info7375_computational_skepticism` | have | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `course_info7375_branding_and_ai` | have | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `course_info7375_conducting_ai` | have | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `course_info7375_irreducibly_human` | have | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `course_csye7270` | have | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `course_info6205_algorithms` | have | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `course_design_engineering` | partial | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `neu_course_catalog` | missing | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `mit_ocw_problem_sets` | missing | Education pilot pointers if allowed; no raw audio/PDF/coursework ingest. Current offerings require catalog/section evidence. |
| `irreducibly_human_work_lexicon` | partial | Concept vocabulary and reviewed mapping input, not independent proficiency evidence. |
| `onet_abilities_facet_crosswalk` | partial | Versioned candidate mapping. Check scope, ambiguity and usage rights before promoting. |
| `onet_soc_2010_to_2019` | have | Versioned candidate mapping. Check scope, ambiguity and usage rights before promoting. |
| `onet_soc_2019_to_soc_2018` | have | Versioned candidate mapping. Check scope, ambiguity and usage rights before promoting. |
| `bls_soc_2010_to_2018` | needs_human | Versioned candidate mapping. Check scope, ambiguity and usage rights before promoting. |
| `bls_nem_onet_to_soc` | partial | Context for wages, occupation or education only; no current ad claims. |
| `bls_soc_2018_structure_and_titles` | have | Versioned candidate mapping. Check scope, ambiguity and usage rights before promoting. |
| `title_to_occupation_maps` | partial | Versioned candidate mapping. Check scope, ambiguity and usage rights before promoting. |
| `isco08_onet_crosswalk_kaggle` | partial | Versioned candidate mapping. Check scope, ambiguity and usage rights before promoting. |
| `yale_documented_crosswalks` | missing | Versioned candidate mapping. Check scope, ambiguity and usage rights before promoting. |

## Northeastern SEIS/MGEN syllabus portal

Use Newton as a term-specific syllabus source. The reported URL pattern is `http://newton.neu.edu/<term><year>/`, with a lowercase term and four-digit year (for example, `fall2026`).

| Term | Source URL | Coverage note |
| --- | --- | --- |
| Fall 2026 | [Fall 2026 syllabus index](http://newton.neu.edu/fall2026/) | Recorded source pointer; current contents not independently verified. |
| Spring 2027 | [Spring 2027 syllabus index](http://newton.neu.edu/spring2027/) | Reported unpopulated on November 21, 2026. Current population is unverified. |
| Spring 2024 | [Spring 2024 syllabus index](http://newton.neu.edu/spring2024) | Historical reference; current accessibility unverified. |

A term URL is a lead, not proof that the index is populated or that a course is offered. Before using a syllabus as evidence, record the access date and verify the term, course, section, and syllabus version. Serve only approved links and reviewed capability claims; do not redistribute syllabus files.
