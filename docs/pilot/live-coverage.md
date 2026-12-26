# Live coverage check

Generated 2026-12-26 by `node scripts/check_live_coverage.ts`. Compares the live endpoint (`https://jobs-mcp-pilot.humanitarians-jobs-worker.workers.dev/mcp`, snapshot `jobs-mcp-pilot-2026-12-20-v4`, dataset revision `088f51f`) with the pinned dataset (`088f51f`, 1077 organization records) and this branch's slice (`pilot-slice-boston-robotics-ai-2026-12-18-v1`, 25 organizations).

Live serves 1066 organizations; 25 of the 25 slice organizations were found live.

## Organization fields

"Populated" counts records whose `value_status` is `populated`. Categories: **served live**: the live `get_organization` returns it; **in pinned dataset, not served**: at least one accepted record has a source-checked value, but live does not return it; **not researched**: no accepted organization record has a value yet.

| Dataset field | Live endpoint | Populated in dataset (of 1077) | Populated in slice (of 25) | Pilot slice serves as | Category |
| --- | --- | ---: | ---: | --- | --- |
| `aliases` | no | 2 | 0 | not served | in pinned dataset, not served |
| `business_stage` | no | 0 | 0 | not served | not researched |
| `description` | yes, as `description` | 899 | 25 | `description` | served live |
| `display_name` | yes, as `name` | 1077 | 25 | `name` | served live |
| `employee_count` | no | 0 | 0 | not served | not researched |
| `external_ids` | no | 110 | 9 | not served | in pinned dataset, not served (listed by live describe_coverage) |
| `focus_areas` | yes, as `focus` | 2 | 2 | `focus` | served live |
| `founded_on` | no | 9 | 0 | not served | in pinned dataset, not served |
| `headquarters_area` | yes, as `locations` | 644 | 24 | `locations` | served live |
| `industry` | no | 0 | 0 | not served | not researched |
| `legal_employer_ids` | no | 0 | 0 | not served | not researched |
| `legal_jurisdiction` | no | 16 | 6 | not served | in pinned dataset, not served (listed by live describe_coverage) |
| `legal_name` | no | 66 | 6 | not served | in pinned dataset, not served (listed by live describe_coverage) |
| `locations` | no | 0 | 0 | not served | not researched |
| `office_areas` | yes, as `locations` | 3 | 1 | `locations` | served live |
| `ownership` | no | 8 | 0 | not served | in pinned dataset, not served |
| `recruiting_routes` | yes, as `careers` | 230 | 11 | `careers` | served live |
| `sponsorship_policy` | no | 0 | 0 | not served | not researched |
| `subtype_details.accreditation` | no | 8 | 0 | not served | in pinned dataset, not served |
| `subtype_details.exchange` | no | 0 | 0 | not served | not researched |
| `subtype_details.government_level` | no | 2 | 0 | not served | in pinned dataset, not served |
| `subtype_details.host_organization_id` | yes, as `part_of` | 758 | 10 | `part_of` | served live |
| `subtype_details.institution_type` | no | 8 | 0 | not served | in pinned dataset, not served |
| `subtype_details.provider_kind` | no | 9 | 0 | not served | in pinned dataset, not served |
| `subtype_details.registration_id` | no | 1 | 0 | not served | in pinned dataset, not served |
| `subtype_details.research_areas` | no | 0 | 0 | not served | not researched |
| `subtype_details.statutory_mandate` | no | 0 | 0 | not served | not researched |
| `subtype_details.tax_classification` | no | 1 | 0 | not served | in pinned dataset, not served |
| `subtype_details.ticker` | no | 0 | 0 | not served | not researched |
| `subtype_details.unit_kind` | no | 202 | 0 | not served | in pinned dataset, not served |
| `website_url` | yes, as `website` | 1066 | 25 | `website` | served live |

Live also returns: `vacancy_status`, `internship_program`. The pilot slice returns `internship_program` (always `not_researched`) and a `not_served` block marking each field below as `not_served_by_endpoint`.

## Never served (live `describe_coverage`)

- current vacancies
- open internships or co-ops
- role details
- occupation details
- sponsorship eligibility
- organization size
- pay

Record types in the dataset but not served live: ability (52), certificate (1), certification (4), course (7), degree (1), degree-program (1), discipline (1), experience-type (1), knowledge (35), license (1), nonprofit-extension (1), occupation (1016), role (1162), skill (41), technology (19).

## Slice vs live, per organization

Same pinned revision, so descriptions and URLs should agree; route labels differ by design. Live splits a route into `kind / whose / link_check`; the slice adds the contract's single `route_status`, which is `not_verified` whenever the link check is not `verified`.

| Organization | Description | Careers URL | Live route label | Slice route status |
| --- | --- | --- | --- | --- |
| acumino | same | same | official_careers_page / organization / verified | official_careers_page (organization) |
| axoft | same | same | none | unknown |
| boston-dynamics | same | same | official_careers_page / organization / not_checked | not_verified (organization) |
| code-metal | same | same | none | unknown |
| dana-farber-cancer-institute-andrew-hantel-lab | same | same | none | not_researched |
| dana-farber-cancer-institute-william-m-shih-lab | same | same | none | not_researched |
| greensight | same | same | official_careers_page / organization / verified | official_careers_page (organization) |
| harvard-child-centered-ai-lab | same | same | none | not_researched |
| hyperlight | same | same | official_careers_page / organization / verified | official_careers_page (organization) |
| isee | same | same | official_careers_page / organization / verified | official_careers_page (organization) |
| luminous | same | same | none | unknown |
| magnendo | same | same | official_careers_page / organization / verified | official_careers_page (organization) |
| mass-general-brigham-mahmood-lab | same | same | none | not_researched |
| mass-general-brigham-tokuda-laboratory | same | same | none | not_researched |
| mass-general-brigham-vesela-kovacheva-lab | same | same | none | not_researched |
| massrobotics | same | same | shared_or_parent_route / not_established / not_checked | not_verified (not_established) |
| mit-csail | same | same | shared_or_parent_route / parent_institution / verified | shared_or_parent_route (parent_institution) |
| mit-ibm-lab | same | same | none | not_researched |
| mit-orc | same | same | none | not_researched |
| northeastern-university-mhealth-research-group | same | same | none | not_researched |
| northeastern-university-synergetic-media-learning-lab | same | same | none | not_researched |
| realtime-robotics | same | same | official_careers_page / organization / verified | official_careers_page (organization) |
| synthium | same | same | official_careers_page / organization / verified | official_careers_page (organization) |
| tutor-intelligence | same | same | official_careers_page / organization / verified | official_careers_page (organization) |
| ubiros | same | same | none | not_researched |
