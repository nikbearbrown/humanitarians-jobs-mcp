# MCP Inspector log (CLI mode)

Run on 2026-12-26 against the local Worker (`wrangler dev`, local D1 seeded from `slice/seed.sql`) at `http://127.0.0.1:8787/mcp`, using `@modelcontextprotocol/inspector` installed in `worker/`. Regenerate with `npm run inspect` while `npm run dev` is running.

Tool calls show `structuredContent` only; the text content carries the same JSON. Undeclared arguments (such as `resume`) are rejected by the server's closed schemas; see `worker/test/release-gate.test.ts`, which sends them directly because the Inspector CLI types arguments by the declared schema.

## tools/list

```sh
mcp-inspector --cli http://127.0.0.1:8787/mcp --transport http --method tools/list
```

```json
[
  {
    "name": "describe_coverage",
    "annotations": {
      "readOnlyHint": true,
      "destructiveHint": false,
      "idempotentHint": true,
      "openWorldHint": false
    },
    "inputs": {},
    "required": [],
    "additionalProperties": false
  },
  {
    "name": "list_organization_facets",
    "annotations": {
      "readOnlyHint": true,
      "destructiveHint": false,
      "idempotentHint": true,
      "openWorldHint": false
    },
    "inputs": {},
    "required": [],
    "additionalProperties": false
  },
  {
    "name": "discover_organizations",
    "annotations": {
      "readOnlyHint": true,
      "destructiveHint": false,
      "idempotentHint": true,
      "openWorldHint": false
    },
    "inputs": {
      "query": "string ≤120",
      "match": "string any|all",
      "name": "string ≤80",
      "location": "string ≤80",
      "topic": "string ≤80",
      "organization_type": "string ≤80",
      "limit": "integer",
      "cursor": "string ≤180"
    },
    "required": [],
    "additionalProperties": false
  },
  {
    "name": "get_organization",
    "annotations": {
      "readOnlyHint": true,
      "destructiveHint": false,
      "idempotentHint": true,
      "openWorldHint": false
    },
    "inputs": {
      "organization_id": "string",
      "snapshot_id": "string ≤120"
    },
    "required": [
      "organization_id"
    ],
    "additionalProperties": false
  }
]
```

## describe_coverage

```sh
mcp-inspector --cli http://127.0.0.1:8787/mcp --transport http --method tools/call --tool-name describe_coverage
```

```json
{
  "isError": false,
  "structuredContent": {
    "status": "ok",
    "snapshot_id": "pilot-slice-boston-robotics-ai-2026-12-18-v1",
    "snapshot": {
      "scope": "Greater Boston robotics and applied AI organizations (build plan Release 0)",
      "dataset": "https://github.com/nikbearbrown/jobs-mcp-dataset",
      "dataset_revision": "088f51f87241ea76c0d3d93e52452fb4e0b4eaf0",
      "dataset_snapshot_date": "2026-12-18",
      "manifest": "slice/manifest.json in github.com/nikbearbrown/humanitarians-jobs-mcp (branch pilot/real-data-advisor)",
      "review_status": "pending human review"
    },
    "about": "Organization leads from a small, pinned, source-checked slice. Not job openings, internships, co-ops or a live board. The live pilot (https://jobs-mcp-pilot.humanitarians-jobs-worker.workers.dev/mcp) serves the wider 1,066-organization snapshot from the same dataset revision.",
    "served": {
      "organizations": 25,
      "by_type": {
        "company": 13,
        "lab": 10,
        "nonprofit": 1,
        "research_institute": 1
      },
      "with_verified_careers_route": 11,
      "careers_route_status": {
        "not_researched": 11,
        "not_verified": 2,
        "official_careers_page": 8,
        "shared_or_parent_route": 1,
        "unknown": 3
      },
      "with_verified_focus_tag": 2,
      "with_parent_institution": 10,
      "topic_match": {
        "robotics": 13,
        "applied_ai": 13
      }
    },
    "field_status": {
      "verified": "Source-checked value with source_url and checked_at for each source.",
      "unknown": "Researched in the dataset, but no verified value was found. Not the same as 'none'.",
      "not_researched": "No research pass has covered this field yet. Not the same as 'none'.",
      "not_served_by_endpoint": "May exist in the dataset or elsewhere, but this endpoint does not serve it."
    },
    "careers_route_status": {
      "official_careers_page": "The organization's own careers page, link checked.",
      "verified_board": "A supported job board for this organization, link checked.",
      "shared_or_parent_route": "A route shared with or owned by a parent institution, link checked.",
      "not_verified": "A recorded route whose link or ownership has not been checked.",
      "note": "A careers page is a place to look, not evidence of an opening, including an internship or co-op."
    },
    "response_status": {
      "ok": "Results returned. Check coverage.complete: false means some organizations could not be evaluated for a filter.",
      "no_matches_in_snapshot": "Every organization was evaluated and none matched.",
      "no_matches_coverage_incomplete": "Nothing matched, but some organizations lack the data needed to evaluate a filter.",
      "unavailable": "The data store could not be read. Not a zero-match result.",
      "invalid_cursor": "The cursor is malformed, from another snapshot, or from a different query.",
      "invalid_argument": "An argument value is not one this snapshot accepts.",
      "rejected_private_data": "A lookup looked like personal data (email, phone number, URL). Send public terms only.",
      "not_in_snapshot": "No organization with that id in this slice.",
      "snapshot_mismatch": "The snapshot_id sent does not match this snapshot."
    },
    "in_dataset_not_served": {
      "record_types": [
        "occupation",
        "role",
        "skill",
        "knowledge",
        "ability",
        "technology",
        "course",
        "certification",
        "degree"
      ],
      "organization_fields": [
        "legal_name",
        "legal_jurisdiction",
        "external_ids"
      ]
    },
    "not_served": [
      "current vacancies",
      "open internships or co-ops",
      "role details or role requirements",
      "occupation details",
      "sponsorship eligibility",
      "organization size",
      "pay"
    ],
    "search": {
      "tool": "discover_organizations",
      "query": "Words or \"quoted phrases\" matched in names, verified focus tags and source-checked descriptions. match: any (default) or all.",
      "filters": {
        "location": "city, state/region or country code, e.g. \"Boston\" or \"Cambridge, MA\"",
        "organization_type": [
          "company",
          "lab",
          "nonprofit",
          "research_institute"
        ],
        "topic": "exact verified focus tag (Mobile robotics, Physical AI, Robotics)",
        "name": "substring of the organization name"
      },
      "labels": {
        "verified_topic_tag": "Query word found in a source-checked focus tag.",
        "name_match": "Query word found in the organization's name.",
        "text_match": "Query word found in a source-checked description. A text match, not a verified topic tag."
      },
      "page": {
        "default": 5,
        "cap": 25,
        "cursor": "Send next.arguments back unchanged."
      },
      "ranking": "Most query terms matched first, then verified focus tag > name > description, then id A-Z. No size, fame or popularity signal."
    },
    "examples": [
      {
        "tool": "discover_organizations",
        "arguments": {
          "query": "robot",
          "location": "Boston"
        }
      },
      {
        "tool": "discover_organizations",
        "arguments": {
          "query": "\"machine learning\"",
          "organization_type": "lab"
        }
      },
      {
        "tool": "get_organization",
        "arguments": {
          "organization_id": "mit-csail"
        }
      }
    ],
    "note": "A careers page is a place to look, not evidence of an opening, including an internship or co-op."
  }
}
```

## list_organization_facets

```sh
mcp-inspector --cli http://127.0.0.1:8787/mcp --transport http --method tools/call --tool-name list_organization_facets
```

```json
{
  "isError": false,
  "structuredContent": {
    "status": "ok",
    "snapshot_id": "pilot-slice-boston-robotics-ai-2026-12-18-v1",
    "organization_types": [
      "company",
      "lab",
      "nonprofit",
      "research_institute"
    ],
    "cities": [
      "Boston",
      "Cambridge",
      "Framingham",
      "Newton",
      "Waltham",
      "Watertown"
    ],
    "topics": [
      "Mobile robotics",
      "Physical AI",
      "Robotics"
    ],
    "coverage": {
      "organizations": 25,
      "by_type": {
        "company": 13,
        "lab": 10,
        "nonprofit": 1,
        "research_institute": 1
      },
      "with_verified_focus_tag": 2,
      "with_verified_careers_route": 11,
      "note": "Topics are verified focus tags only. Most organizations have no researched focus tag, so prefer query words."
    }
  }
}
```

## discover_organizations: robot in Boston, page 1

```sh
mcp-inspector --cli http://127.0.0.1:8787/mcp --transport http --method tools/call --tool-name discover_organizations --tool-arg query=robot location=Boston limit=3
```

```json
{
  "isError": false,
  "structuredContent": {
    "status": "ok",
    "snapshot_id": "pilot-slice-boston-robotics-ai-2026-12-18-v1",
    "applied": {
      "query": "robot",
      "terms": [
        "robot"
      ],
      "match": "any",
      "location": "Boston"
    },
    "total": 8,
    "page": {
      "from": 1,
      "to": 3,
      "size": 3,
      "cap": 25
    },
    "results": [
      {
        "id": "massrobotics",
        "name": "MassRobotics",
        "type": "nonprofit",
        "location": "Boston, Massachusetts, US",
        "match": {
          "basis": "terms",
          "terms": [
            {
              "term": "robot",
              "in": "focus_tag",
              "label": "verified_topic_tag"
            }
          ],
          "tag": "Robotics",
          "evidence": {
            "source_url": "https://www.massrobotics.org/",
            "checked_at": "2026-12-12"
          }
        },
        "careers": {
          "route_status": "not_verified",
          "url": "https://www.massrobotics.org/massrobotics-resident-startups/",
          "whose": "not_established",
          "link_check": "not_checked",
          "link_checked_at": null,
          "note": "A place to look, not evidence of an opening."
        },
        "details": {
          "tool": "get_organization",
          "arguments": {
            "organization_id": "massrobotics"
          }
        }
      },
      {
        "id": "realtime-robotics",
        "name": "Realtime Robotics",
        "type": "company",
        "location": "Boston, Massachusetts, US",
        "match": {
          "basis": "terms",
          "terms": [
            {
              "term": "robot",
              "in": "name",
              "label": "name_match"
            }
          ],
          "evidence": {
            "source_url": "https://rtr.ai/",
            "checked_at": "2026-12-18"
          }
        },
        "careers": {
          "route_status": "official_careers_page",
          "url": "https://rtr.ai/careers/",
          "whose": "organization",
          "link_check": "verified",
          "link_checked_at": "2026-12-15",
          "note": "A place to look, not evidence of an opening."
        },
        "details": {
          "tool": "get_organization",
          "arguments": {
            "organization_id": "realtime-robotics"
          }
        }
      },
      {
        "id": "acumino",
        "name": "ACUMINO",
        "type": "company",
        "location": "Boston, Massachusetts, US",
        "match": {
          "basis": "terms",
          "terms": [
            {
              "term": "robot",
              "in": "description",
              "label": "text_match"
            }
          ],
          "excerpt": "A company developing AI models that let robots carry out dexterous tasks in industrial automation.",
          "evidence": {
            "source_url": "https://acumino.ai/",
            "checked_at": "2026-12-18"
          }
        },
        "careers": {
          "route_status": "official_careers_page",
          "url": "https://acumino.ai/jobs/",
          "whose": "organization",
          "link_check": "verified",
          "link_checked_at": "2026-12-15",
          "note": "A place to look, not evidence of an opening."
        },
        "details": {
          "tool": "get_organization",
          "arguments": {
            "organization_id": "acumino"
          }
        }
      }
    ],
    "coverage": {
      "complete": true
    },
    "next_cursor": "pilot-slice-boston-robotics-ai-2026-12-18-v1:6a0111fb:3",
    "next": {
      "tool": "discover_organizations",
      "arguments": {
        "query": "robot",
        "location": "Boston",
        "limit": 3,
        "cursor": "pilot-slice-boston-robotics-ai-2026-12-18-v1:6a0111fb:3"
      }
    },
    "ranking": "Most query terms matched first, then verified focus tag > name > description, then id A-Z. No size, fame or popularity signal.",
    "notes": [
      "A careers page is a place to look, not evidence of an opening, including an internship or co-op.",
      "Results are leads from a fixed snapshot, not a ranking of employers."
    ]
  }
}
```

## discover_organizations: page 2 with the returned cursor

```sh
mcp-inspector --cli http://127.0.0.1:8787/mcp --transport http --method tools/call --tool-name discover_organizations --tool-arg query=robot location=Boston limit=3 cursor=pilot-slice-boston-robotics-ai-2026-12-18-v1:6a0111fb:3
```

```json
{
  "isError": false,
  "structuredContent": {
    "status": "ok",
    "snapshot_id": "pilot-slice-boston-robotics-ai-2026-12-18-v1",
    "applied": {
      "query": "robot",
      "terms": [
        "robot"
      ],
      "match": "any",
      "location": "Boston"
    },
    "total": 8,
    "page": {
      "from": 4,
      "to": 6,
      "size": 3,
      "cap": 25
    },
    "results": [
      {
        "id": "dana-farber-cancer-institute-william-m-shih-lab",
        "name": "William M. Shih Lab",
        "type": "lab",
        "location": "Boston, Massachusetts, US",
        "match": {
          "basis": "terms",
          "terms": [
            {
              "term": "robot",
              "in": "description",
              "label": "text_match"
            }
          ],
          "excerpt": "A group that uses DNA nanotechnology to explore design principles for molecular robotics and synthetic biology.",
          "evidence": {
            "source_url": "https://www.shih.hms.harvard.edu/",
            "checked_at": "2026-12-18"
          }
        },
        "careers": {
          "route_status": null,
          "status": "not_researched",
          "url": null,
          "note": "No careers route recorded in this snapshot."
        },
        "details": {
          "tool": "get_organization",
          "arguments": {
            "organization_id": "dana-farber-cancer-institute-william-m-shih-lab"
          }
        }
      },
      {
        "id": "greensight",
        "name": "GreenSight",
        "type": "company",
        "location": "Boston, Massachusetts, US",
        "match": {
          "basis": "terms",
          "terms": [
            {
              "term": "robot",
              "in": "description",
              "label": "text_match"
            }
          ],
          "excerpt": "A company offering robotics, automation and analytics for golf, sports turf, defense and government uses.",
          "evidence": {
            "source_url": "https://www.greensightag.com/",
            "checked_at": "2026-12-18"
          }
        },
        "careers": {
          "route_status": "official_careers_page",
          "url": "https://www.greensightag.com/career/career",
          "whose": "organization",
          "link_check": "verified",
          "link_checked_at": "2026-12-15",
          "note": "A place to look, not evidence of an opening."
        },
        "details": {
          "tool": "get_organization",
          "arguments": {
            "organization_id": "greensight"
          }
        }
      },
      {
        "id": "luminous",
        "name": "Luminous",
        "type": "company",
        "location": "Boston, Massachusetts, US",
        "match": {
          "basis": "terms",
          "terms": [
            {
              "term": "robot",
              "in": "description",
              "label": "text_match"
            }
          ],
          "excerpt": "A company building autonomous robots for installing heavy solar modules at large solar projects.",
          "evidence": {
            "source_url": "https://luminousrobotics.com/",
            "checked_at": "2026-12-18"
          }
        },
        "careers": {
          "route_status": null,
          "status": "unknown",
          "url": null,
          "note": "No careers route recorded in this snapshot."
        },
        "details": {
          "tool": "get_organization",
          "arguments": {
            "organization_id": "luminous"
          }
        }
      }
    ],
    "coverage": {
      "complete": true
    },
    "next_cursor": "pilot-slice-boston-robotics-ai-2026-12-18-v1:6a0111fb:6",
    "next": {
      "tool": "discover_organizations",
      "arguments": {
        "query": "robot",
        "location": "Boston",
        "limit": 3,
        "cursor": "pilot-slice-boston-robotics-ai-2026-12-18-v1:6a0111fb:6"
      }
    },
    "ranking": "Most query terms matched first, then verified focus tag > name > description, then id A-Z. No size, fame or popularity signal.",
    "notes": [
      "A careers page is a place to look, not evidence of an opening, including an internship or co-op.",
      "Results are leads from a fixed snapshot, not a ranking of employers."
    ]
  }
}
```

## discover_organizations: a complete zero

```sh
mcp-inspector --cli http://127.0.0.1:8787/mcp --transport http --method tools/call --tool-name discover_organizations --tool-arg query=zzqxv
```

```json
{
  "isError": false,
  "structuredContent": {
    "status": "no_matches_in_snapshot",
    "snapshot_id": "pilot-slice-boston-robotics-ai-2026-12-18-v1",
    "message": "No matches in this snapshot. Every organization was evaluated.",
    "applied": {
      "query": "zzqxv",
      "terms": [
        "zzqxv"
      ],
      "match": "any"
    },
    "total": 0,
    "results": [],
    "coverage": {
      "complete": true
    },
    "suggestion": {
      "tool": "describe_coverage",
      "arguments": {},
      "why": "see what this snapshot can search, with example queries."
    },
    "notes": [
      "A careers page is a place to look, not evidence of an opening, including an internship or co-op."
    ]
  }
}
```

## discover_organizations: zero with incomplete coverage

```sh
mcp-inspector --cli http://127.0.0.1:8787/mcp --transport http --method tools/call --tool-name discover_organizations --tool-arg 'topic=Underwater acoustics'
```

```json
{
  "isError": false,
  "structuredContent": {
    "status": "no_matches_coverage_incomplete",
    "snapshot_id": "pilot-slice-boston-robotics-ai-2026-12-18-v1",
    "message": "No matches among the organizations that could be evaluated; some lack the data this filter needs.",
    "applied": {
      "topic": "Underwater acoustics"
    },
    "total": 0,
    "results": [],
    "coverage": {
      "complete": false,
      "not_evaluated": {
        "no researched focus tag": 23
      },
      "note": "These organizations could not be checked against a filter; they are neither matches nor non-matches."
    },
    "suggestion": {
      "tool": "describe_coverage",
      "arguments": {},
      "why": "see what this snapshot can search, with example queries."
    },
    "notes": [
      "A careers page is a place to look, not evidence of an opening, including an internship or co-op."
    ]
  }
}
```

## discover_organizations: labs doing machine learning

```sh
mcp-inspector --cli http://127.0.0.1:8787/mcp --transport http --method tools/call --tool-name discover_organizations --tool-arg 'query="machine learning"' organization_type=lab
```

```json
{
  "isError": false,
  "structuredContent": {
    "status": "ok",
    "snapshot_id": "pilot-slice-boston-robotics-ai-2026-12-18-v1",
    "applied": {
      "query": "machine learning",
      "terms": [
        "machine",
        "learning"
      ],
      "match": "any",
      "organization_type": "lab"
    },
    "total": 2,
    "page": {
      "from": 1,
      "to": 2,
      "size": 5,
      "cap": 25
    },
    "results": [
      {
        "id": "northeastern-university-synergetic-media-learning-lab",
        "name": "Synergetic Media Learning Lab",
        "type": "lab",
        "location": "Boston, Massachusetts, US",
        "match": {
          "basis": "terms",
          "terms": [
            {
              "term": "machine",
              "in": "description",
              "label": "text_match"
            },
            {
              "term": "learning",
              "in": "name",
              "label": "name_match"
            }
          ],
          "excerpt": "A lab researching artificial intelligence, especially data mining, computer vision and machine learning, using large, varied real-world data such as web, social media and sensor data.",
          "evidence": {
            "source_url": "https://fulab.sites.northeastern.edu/",
            "checked_at": "2026-12-18"
          }
        },
        "careers": {
          "route_status": null,
          "status": "not_researched",
          "url": null,
          "note": "No careers route recorded in this snapshot."
        },
        "details": {
          "tool": "get_organization",
          "arguments": {
            "organization_id": "northeastern-university-synergetic-media-learning-lab"
          }
        }
      },
      {
        "id": "mass-general-brigham-mahmood-lab",
        "name": "Mahmood Lab",
        "type": "lab",
        "location": "Boston, Massachusetts, US",
        "match": {
          "basis": "terms",
          "terms": [
            {
              "term": "machine",
              "in": "description",
              "label": "text_match"
            },
            {
              "term": "learning",
              "in": "description",
              "label": "text_match"
            }
          ],
          "excerpt": "A lab that aims to develop data fusion, machine learning and imaging analysis methods that help pathologists diagnose cancer, predict prognosis and find biomarkers objectively.",
          "evidence": {
            "source_url": "https://faisal.ai/",
            "checked_at": "2026-12-18"
          }
        },
        "careers": {
          "route_status": null,
          "status": "not_researched",
          "url": null,
          "note": "No careers route recorded in this snapshot."
        },
        "details": {
          "tool": "get_organization",
          "arguments": {
            "organization_id": "mass-general-brigham-mahmood-lab"
          }
        }
      }
    ],
    "coverage": {
      "complete": true
    },
    "next_cursor": null,
    "next": null,
    "ranking": "Most query terms matched first, then verified focus tag > name > description, then id A-Z. No size, fame or popularity signal.",
    "notes": [
      "A careers page is a place to look, not evidence of an opening, including an internship or co-op.",
      "Results are leads from a fixed snapshot, not a ranking of employers."
    ]
  }
}
```

## get_organization: a lab with a parent-institution route

```sh
mcp-inspector --cli http://127.0.0.1:8787/mcp --transport http --method tools/call --tool-name get_organization --tool-arg organization_id=mit-csail
```

```json
{
  "isError": false,
  "structuredContent": {
    "status": "ok",
    "snapshot_id": "pilot-slice-boston-robotics-ai-2026-12-18-v1",
    "record": {
      "id": "mit-csail",
      "type": "lab",
      "record_source": "https://github.com/nikbearbrown/jobs-mcp-dataset/blob/088f51f87241ea76c0d3d93e52452fb4e0b4eaf0/dataset/records/organizations/labs/mit-csail/record.json",
      "name": {
        "status": "verified",
        "value": "MIT Computer Science and Artificial Intelligence Laboratory",
        "sources": [
          {
            "source_url": "https://www.csail.mit.edu/about",
            "checked_at": "2026-12-12"
          }
        ]
      },
      "website": {
        "status": "verified",
        "value": "https://www.csail.mit.edu/",
        "sources": [
          {
            "source_url": "https://www.csail.mit.edu/about",
            "checked_at": "2026-12-12"
          }
        ]
      },
      "description": {
        "status": "verified",
        "value": "An MIT laboratory that conducts research in computing and artificial intelligence.",
        "sources": [
          {
            "source_url": "https://www.csail.mit.edu/about",
            "checked_at": "2026-12-12"
          }
        ],
        "label": "source_checked_description"
      },
      "locations": {
        "status": "verified",
        "value": [
          {
            "city": "Cambridge",
            "region": "Massachusetts",
            "country_code": "US",
            "sources": [
              {
                "source_url": "https://www.csail.mit.edu/",
                "checked_at": "2026-12-18"
              }
            ]
          }
        ]
      },
      "focus": {
        "status": "not_researched",
        "value": null
      },
      "part_of": {
        "status": "verified",
        "value": {
          "id": "mit",
          "name": "Massachusetts Institute of Technology"
        },
        "sources": [
          {
            "source_url": "https://www.csail.mit.edu/about/jobs-csail",
            "checked_at": "2026-12-15"
          }
        ]
      },
      "careers": {
        "status": "verified",
        "routes": [
          {
            "url": "https://www.csail.mit.edu/about/jobs-csail",
            "route_status": "shared_or_parent_route",
            "kind": "shared_or_parent_route",
            "whose": "parent_institution",
            "link_check": "verified",
            "link_checked_at": "2026-12-15",
            "scope": "CSAIL recruiting instructions link to MIT’s job search for staff positions. This is not an individual opening.",
            "sources": [
              {
                "source_url": "https://www.csail.mit.edu/about/jobs-csail",
                "checked_at": "2026-12-15"
              }
            ],
            "note": "A place to look, not evidence of an opening."
          }
        ]
      },
      "internship_program": {
        "status": "not_researched",
        "note": "No source in this snapshot says whether it runs an internship or co-op program."
      },
      "not_served": {
        "current_openings": {
          "status": "not_served_by_endpoint",
          "note": "Not served. Check the organization's careers route yourself; a careers page is not an opening."
        },
        "internships_or_coops": {
          "status": "not_served_by_endpoint",
          "note": "Not served. No source in this snapshot says whether an internship or co-op exists now."
        },
        "role_requirements": {
          "status": "not_served_by_endpoint",
          "note": "Not served. Occupation-level information is not a role requirement; only a specific listing states requirements."
        },
        "occupation_details": {
          "status": "not_served_by_endpoint",
          "note": "Not served by this endpoint. Occupation records exist in the dataset but are not part of the organization projection."
        },
        "sponsorship_eligibility": {
          "status": "not_served_by_endpoint",
          "note": "Not served. Historical filings are not current sponsorship."
        },
        "pay": {
          "status": "not_served_by_endpoint",
          "note": "Not served."
        },
        "organization_size": {
          "status": "not_served_by_endpoint",
          "note": "Not served."
        },
        "legal_name": {
          "status": "not_served_by_endpoint",
          "note": "Not served by this endpoint."
        },
        "legal_jurisdiction": {
          "status": "not_served_by_endpoint",
          "note": "Not served by this endpoint."
        },
        "external_ids": {
          "status": "not_served_by_endpoint",
          "note": "Not served by this endpoint."
        }
      }
    },
    "vacancy_status": "not_served",
    "careers_note": "No live job posting check was performed. A careers page is a place to look, not evidence of an opening, including an internship or co-op."
  }
}
```

## get_organization: careers route researched, none found (unknown)

```sh
mcp-inspector --cli http://127.0.0.1:8787/mcp --transport http --method tools/call --tool-name get_organization --tool-arg organization_id=axoft
```

```json
{
  "isError": false,
  "structuredContent": {
    "status": "ok",
    "snapshot_id": "pilot-slice-boston-robotics-ai-2026-12-18-v1",
    "record": {
      "id": "axoft",
      "type": "company",
      "record_source": "https://github.com/nikbearbrown/jobs-mcp-dataset/blob/088f51f87241ea76c0d3d93e52452fb4e0b4eaf0/dataset/records/organizations/companies/axoft/record.json",
      "name": {
        "status": "verified",
        "value": "Axoft",
        "sources": [
          {
            "source_url": "https://axoft.us/",
            "checked_at": "2026-12-15"
          },
          {
            "source_url": "https://github.com/nikbearbrown/startup-jobs/blob/10277b848a951c7cf48cac1508a5b7435bfffdab/data/companies.json",
            "checked_at": "2026-12-15"
          }
        ]
      },
      "website": {
        "status": "verified",
        "value": "https://axoft.us/",
        "sources": [
          {
            "source_url": "https://axoft.us/",
            "checked_at": "2026-12-15"
          },
          {
            "source_url": "https://github.com/nikbearbrown/startup-jobs/blob/10277b848a951c7cf48cac1508a5b7435bfffdab/data/companies.json",
            "checked_at": "2026-12-15"
          }
        ]
      },
      "description": {
        "status": "verified",
        "value": "A company building a scalable neural interface for two-way communication with the brain, drawing on materials science, electronics and AI.",
        "sources": [
          {
            "source_url": "https://axoft.us/about",
            "checked_at": "2026-12-18"
          }
        ],
        "label": "source_checked_description"
      },
      "locations": {
        "status": "verified",
        "value": [
          {
            "city": "Cambridge",
            "region": "Massachusetts",
            "country_code": "US",
            "sources": [
              {
                "source_url": "https://www.sec.gov/files/datastandardsinnovation/data/form-d-data-sets/2026q2_d.zip",
                "checked_at": "2026-12-18"
              }
            ]
          }
        ]
      },
      "focus": {
        "status": "not_researched",
        "value": null
      },
      "part_of": {
        "status": "not_researched",
        "value": null
      },
      "careers": {
        "status": "unknown",
        "routes": []
      },
      "internship_program": {
        "status": "not_researched",
        "note": "No source in this snapshot says whether it runs an internship or co-op program."
      },
      "not_served": {
        "current_openings": {
          "status": "not_served_by_endpoint",
          "note": "Not served. Check the organization's careers route yourself; a careers page is not an opening."
        },
        "internships_or_coops": {
          "status": "not_served_by_endpoint",
          "note": "Not served. No source in this snapshot says whether an internship or co-op exists now."
        },
        "role_requirements": {
          "status": "not_served_by_endpoint",
          "note": "Not served. Occupation-level information is not a role requirement; only a specific listing states requirements."
        },
        "occupation_details": {
          "status": "not_served_by_endpoint",
          "note": "Not served by this endpoint. Occupation records exist in the dataset but are not part of the organization projection."
        },
        "sponsorship_eligibility": {
          "status": "not_served_by_endpoint",
          "note": "Not served. Historical filings are not current sponsorship."
        },
        "pay": {
          "status": "not_served_by_endpoint",
          "note": "Not served."
        },
        "organization_size": {
          "status": "not_served_by_endpoint",
          "note": "Not served."
        },
        "legal_name": {
          "status": "not_served_by_endpoint",
          "note": "Not served by this endpoint."
        },
        "legal_jurisdiction": {
          "status": "not_served_by_endpoint",
          "note": "Not served by this endpoint."
        },
        "external_ids": {
          "status": "not_served_by_endpoint",
          "note": "Not served by this endpoint."
        }
      }
    },
    "vacancy_status": "not_served",
    "careers_note": "No live job posting check was performed. A careers page is a place to look, not evidence of an opening, including an internship or co-op."
  }
}
```

## get_organization: not in this slice

```sh
mcp-inspector --cli http://127.0.0.1:8787/mcp --transport http --method tools/call --tool-name get_organization --tool-arg organization_id=no-such-org
```

```json
{
  "isError": false,
  "structuredContent": {
    "status": "not_in_snapshot",
    "snapshot_id": "pilot-slice-boston-robotics-ai-2026-12-18-v1",
    "record": null,
    "message": "No organization \"no-such-org\" in this pilot slice. The live pilot covers more organizations."
  }
}
```

## error: cursor from a different query

```sh
mcp-inspector --cli http://127.0.0.1:8787/mcp --transport http --method tools/call --tool-name discover_organizations --tool-arg query=AI cursor=pilot-slice-boston-robotics-ai-2026-12-18-v1:6a0111fb:3
```

```json
{
  "isError": true,
  "structuredContent": {
    "status": "invalid_cursor",
    "snapshot_id": "pilot-slice-boston-robotics-ai-2026-12-18-v1",
    "message": "The cursor belongs to a different query. Send next.arguments back unchanged.",
    "next": {
      "tool": "discover_organizations",
      "arguments": {
        "query": "AI"
      }
    }
  }
}
// inspector: {"error":{"code":"tool_is_error","message":"Tool 'discover_organizations' returned isError:true."}}
```

## error: personal data in a lookup

```sh
mcp-inspector --cli http://127.0.0.1:8787/mcp --transport http --method tools/call --tool-name discover_organizations --tool-arg query=jane.doe@example.com
```

```json
{
  "isError": true,
  "structuredContent": {
    "status": "rejected_private_data",
    "snapshot_id": "pilot-slice-boston-robotics-ai-2026-12-18-v1",
    "message": "The query looks like an email address. Send only public lookup terms; keep personal details in your own workspace."
  }
}
// inspector: {"error":{"code":"tool_is_error","message":"Tool 'discover_organizations' returned isError:true."}}
```
