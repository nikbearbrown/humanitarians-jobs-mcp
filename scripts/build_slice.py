#!/usr/bin/env python3
"""Build the pinned Greater Boston robotics and applied-AI organization slice.

Reads accepted organization records from jobs-mcp-dataset at one pinned commit and writes:
  slice/manifest.json  snapshot id, source commit, checksum, counts, allowlisted fields
  slice/seed.sql       D1/SQLite schema and rows served by worker/
  slice/REVIEW.md      one row per organization, all pending human review

Selection rule (deterministic):
  * organization type is company, lab, research_institute or nonprofit
  * display name, website and description are source_checked, and every cited source
    resolves in sources.json to a URL and a checked_on date
  * a source_checked headquarters or office city in Greater Boston, Massachusetts
  * the description names robotics or applied-AI work (ROBOTICS_TERMS / AI_TERMS)
  * at most MAX_ORGS, keeping first those with a source-checked careers route, then
    robotics matches, then by id
Occupation and role records are never read into the organization projection.

Usage: python3 scripts/build_slice.py [--dataset PATH] [--out slice]
The dataset is fetched into .cache/jobs-mcp-dataset at PINNED_COMMIT when missing.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATASET_REPO = "https://github.com/nikbearbrown/jobs-mcp-dataset"
PINNED_COMMIT = "088f51f87241ea76c0d3d93e52452fb4e0b4eaf0"
SNAPSHOT_ID = "pilot-slice-boston-robotics-ai-2026-12-18-v1"
MAX_ORGS = 25
TYPES = ("company", "lab", "research_institute", "nonprofit")
GREATER_BOSTON = {
    "boston", "cambridge", "somerville", "waltham", "medford", "lexington", "burlington",
    "woburn", "watertown", "newton", "brookline", "bedford", "westford", "weston",
    "north reading", "framingham",
}
ROBOTICS_TERMS = re.compile(r"\b(robot\w*|autonomous)\b", re.I)
AI_TERMS = re.compile(r"\b(artificial intelligence|machine learning|AI|computer vision|deep learning)\b")

CAREERS_NOTE = "A place to look, not evidence of an opening."
# Fields an organization record may carry in this projection. Anything else fails the build.
RECORD_FIELDS = [
    "id", "type", "record_source", "name", "website", "description", "locations", "focus",
    "part_of", "careers", "internship_program", "not_served",
]
NOT_SERVED = {
    "current_openings": "Not served. Check the organization's careers route yourself; a careers page is not an opening.",
    "internships_or_coops": "Not served. No source in this snapshot says whether an internship or co-op exists now.",
    "role_requirements": "Not served. Occupation-level information is not a role requirement; only a specific listing states requirements.",
    "occupation_details": "Not served by this endpoint. Occupation records exist in the dataset but are not part of the organization projection.",
    "sponsorship_eligibility": "Not served. Historical filings are not current sponsorship.",
    "pay": "Not served.",
    "organization_size": "Not served.",
    "legal_name": "Not served by this endpoint.",
    "legal_jurisdiction": "Not served by this endpoint.",
    "external_ids": "Not served by this endpoint.",
}


def git(*args: str, cwd: Path) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def ensure_dataset(path: Path) -> Path:
    if not (path / ".git").exists():
        path.mkdir(parents=True, exist_ok=True)
        git("init", "-q", cwd=path)
        git("remote", "add", "origin", DATASET_REPO + ".git", cwd=path)
    head = ""
    try:
        head = git("rev-parse", "HEAD", cwd=path)
    except subprocess.CalledProcessError:
        pass
    if head != PINNED_COMMIT:
        git("fetch", "-q", "--depth", "1", "origin", PINNED_COMMIT, cwd=path)
        git("checkout", "-q", PINNED_COMMIT, cwd=path)
    head = git("rev-parse", "HEAD", cwd=path)
    if head != PINNED_COMMIT:
        sys.exit(f"dataset is at {head}, expected {PINNED_COMMIT}")
    return path


class Sources:
    def __init__(self, sources: dict):
        self.sources = sources

    def resolve(self, evidence: list) -> list | None:
        """Return [{source_url, checked_at}] or None if any source lacks a URL or checked date."""
        out = []
        for e in evidence or []:
            s = self.sources.get(e.get("source_id"))
            if not s or not s.get("url") or not s.get("checked_on"):
                return None
            item = {"source_url": s["url"], "checked_at": s["checked_on"]}
            if item not in out:
                out.append(item)
        return out or None

    def checked(self, field: dict | None) -> list | None:
        if not field or field.get("review_status") != "source_checked":
            return None
        return self.resolve(field.get("evidence"))


def boston_locations(rec: dict, src: Sources) -> list:
    locs = []
    for area in [rec.get("headquarters_area")] + list(rec.get("office_areas") or []):
        sources = src.checked(area)
        v = (area or {}).get("value") or {}
        if sources and v.get("city"):
            loc = {"city": v["city"], "region": v.get("region"), "country_code": v.get("country_code"), "sources": sources}
            if loc not in locs:
                locs.append(loc)
    return locs


def project(rec: dict, path: Path, dataset: Path, src: Sources, names: dict) -> dict:
    status = rec["value_status"]
    rel = path.relative_to(dataset).as_posix()

    def field(key: str, value_key: str, label: str | None = None) -> dict:
        sources = src.checked(rec[value_key])
        if sources:
            out = {"status": "verified", "value": rec[value_key]["value"], "sources": sources}
            if label:
                out["label"] = label
            return out
        # The dataset's "unknown" (researched, no verified value) stays distinct from "not_researched".
        return {"status": "unknown" if status.get(value_key) == "unknown" else "not_researched", "value": None}

    locations = boston_locations(rec, src)
    focus = field("focus", "focus_areas")
    if focus["status"] == "verified" and not focus["value"]:
        focus = {"status": "not_researched", "value": None}

    host = (rec.get("subtype_details") or {}).get("host_organization_id")
    host_sources = src.checked(host) if host else None
    if host_sources and host.get("value"):
        part_of = {"status": "verified", "value": {"id": host["value"], "name": names.get(host["value"])}, "sources": host_sources}
    else:
        part_of = {"status": "not_researched", "value": None}

    routes = []
    for r in rec.get("recruiting_routes") or []:
        sources = src.checked(r)
        if not sources or not r.get("route_url"):
            continue
        verified = r.get("verification_status") == "verified"
        whose = {"employer": "organization", "organization": "organization", "parent": "parent_institution"}.get(
            r.get("link_ownership") or "", "organization" if r["route_type"] == "official_careers_page" else "not_established"
        )
        route = {
            "url": r["route_url"],
            "route_status": r["route_type"] if verified else "not_verified",
            "kind": r["route_type"],
            "whose": whose,
            "link_check": "verified" if verified else "not_checked",
            "link_checked_at": r.get("verified_on") if verified else None,
            "scope": r.get("scope"),
            "sources": sources,
            "note": CAREERS_NOTE,
        }
        if r.get("ats_provider"):
            route["ats_provider"] = r["ats_provider"]
            route["board_key"] = r.get("board_key")
        routes.append(route)
    route_status = status.get("recruiting_routes", "not_researched")
    if routes:
        careers = {"status": "verified", "routes": routes}
    else:
        careers = {"status": "unknown" if route_status == "unknown" else "not_researched", "routes": []}

    record = {
        "id": rec["organization_id"],
        "type": rec["organization_type"],
        "record_source": f"{DATASET_REPO}/blob/{PINNED_COMMIT}/{rel}",
        "name": field("name", "display_name"),
        "website": field("website", "website_url"),
        "description": field("description", "description", "source_checked_description"),
        "locations": {"status": "verified", "value": locations} if locations else {"status": "not_researched", "value": None},
        "focus": focus,
        "part_of": part_of,
        "careers": careers,
        "internship_program": {
            "status": "not_researched",
            "note": "No source in this snapshot says whether it runs an internship or co-op program.",
        },
        "not_served": {k: {"status": "not_served_by_endpoint", "note": v} for k, v in NOT_SERVED.items()},
    }
    assert list(record) == RECORD_FIELDS, record.keys()
    return record


def select(dataset: Path) -> tuple[list, dict]:
    data = dataset / "dataset"
    src = Sources(json.loads((data / "sources.json").read_text()))
    paths = sorted((data / "records/organizations").glob("*/*/record.json"))
    recs = [(p, json.loads(p.read_text())) for p in paths]
    names = {r["organization_id"]: r["display_name"]["value"] for _, r in recs}
    stats = {"organization_records": len(recs), "rejected": {}}

    def reject(reason: str):
        stats["rejected"][reason] = stats["rejected"].get(reason, 0) + 1

    candidates = []
    for p, r in recs:
        if r.get("record_type") != "organization" or r["organization_type"] not in TYPES:
            reject("type_out_of_scope")
            continue
        if not all(src.checked(r[k]) for k in ("display_name", "website_url", "description")):
            reject("name_website_or_description_not_source_checked")
            continue
        boston = [l for l in boston_locations(r, src) if l["city"].lower() in GREATER_BOSTON and l["region"] == "Massachusetts"]
        if not boston:
            reject("no_source_checked_greater_boston_location")
            continue
        desc = r["description"]["value"]
        robotics, ai = bool(ROBOTICS_TERMS.search(desc)), bool(AI_TERMS.search(desc))
        if not (robotics or ai):
            reject("description_not_robotics_or_applied_ai")
            continue
        rec = project(r, p, dataset, src, names)
        rec["locations"]["value"] = [l for l in rec["locations"]["value"] if l["city"].lower() in GREATER_BOSTON]
        has_route = rec["careers"]["status"] == "verified"
        candidates.append(((not has_route, not robotics, r["organization_id"]), rec, robotics, ai))

    candidates.sort(key=lambda c: c[0])
    stats["eligible"] = len(candidates)
    stats["dropped_by_cap"] = [c[1]["id"] for c in candidates[MAX_ORGS:]]
    chosen = []
    for _, rec, robotics, ai in candidates[:MAX_ORGS]:
        rec["_topic"] = {"robotics": robotics, "applied_ai": ai}
        chosen.append(rec)
    chosen.sort(key=lambda r: r["id"])
    return chosen, stats


def sql_str(v) -> str:
    if v is None:
        return "NULL"
    if isinstance(v, int):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


SCHEMA = """-- Generated by scripts/build_slice.py. Do not edit by hand.
DROP TABLE IF EXISTS organizations;
DROP TABLE IF EXISTS meta;
CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE organizations (
  id TEXT PRIMARY KEY,
  type TEXT NOT NULL,
  name TEXT NOT NULL,
  city TEXT,
  region TEXT,
  country_code TEXT,
  description TEXT,
  focus_tags TEXT,
  focus_status TEXT NOT NULL,
  record_json TEXT NOT NULL
);
CREATE INDEX organizations_type ON organizations(type);
CREATE INDEX organizations_city ON organizations(city);
"""


def build_seed(chosen: list, meta: dict) -> str:
    lines = [SCHEMA]
    for r in chosen:
        loc = (r["locations"]["value"] or [{}])[0]
        focus = r["focus"]["value"] if r["focus"]["status"] == "verified" else None
        row = [
            r["id"], r["type"], r["name"]["value"], loc.get("city"), loc.get("region"), loc.get("country_code"),
            r["description"]["value"], json.dumps(focus) if focus else None, r["focus"]["status"],
            json.dumps({k: v for k, v in r.items() if not k.startswith("_")}, ensure_ascii=False, sort_keys=False),
        ]
        lines.append(
            "INSERT INTO organizations (id, type, name, city, region, country_code, description, focus_tags, focus_status, record_json) VALUES ("
            + ", ".join(sql_str(v) for v in row) + ");"
        )
    for k, v in meta.items():
        lines.append(f"INSERT INTO meta (key, value) VALUES ({sql_str(k)}, {sql_str(json.dumps(v, ensure_ascii=False))});")
    return "\n".join(lines) + "\n"


def build_review(chosen: list) -> str:
    out = [
        "# Slice review: Greater Boston robotics and applied AI",
        "",
        f"Snapshot `{SNAPSHOT_ID}` from [jobs-mcp-dataset @ `{PINNED_COMMIT[:7]}`]({DATASET_REPO}/tree/{PINNED_COMMIT}). "
        "Generated by `scripts/build_slice.py`; regenerate rather than editing.",
        "",
        "Every record below is an accepted dataset record whose served fields are source-checked. A second reviewer should open each "
        "evidence link and careers link, confirm the description and route still hold, and change the status to `approved` or `hold` "
        "in their review notes. Route status describes the link, not whether any opening exists.",
        "",
        "| # | Organization | Type | City | Evidence (description) | Careers link | Route status | Review |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for i, r in enumerate(chosen, 1):
        ev = r["description"]["sources"][0]
        city = (r["locations"]["value"] or [{}])[0].get("city", "")
        if r["careers"]["routes"]:
            route = r["careers"]["routes"][0]
            careers = f"[link]({route['url']})"
            rs = f"`{route['route_status']}` ({route['whose']})"
        else:
            careers, rs = "none recorded", f"`{r['careers']['status']}`"
        out.append(
            f"| {i} | {r['name']['value']} | {r['type']} | {city} | [{ev['checked_at']}]({ev['source_url']}) | {careers} | {rs} | pending human review |"
        )
    out.append("")
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dataset", type=Path, default=ROOT / ".cache/jobs-mcp-dataset")
    ap.add_argument("--out", type=Path, default=ROOT / "slice")
    args = ap.parse_args()

    dataset = ensure_dataset(args.dataset)
    chosen, stats = select(dataset)
    if not chosen:
        sys.exit("no organizations met the slice rule")

    by_type: dict = {}
    for r in chosen:
        by_type[r["type"]] = by_type.get(r["type"], 0) + 1
    route_status: dict = {}
    for r in chosen:
        key = r["careers"]["routes"][0]["route_status"] if r["careers"]["routes"] else r["careers"]["status"]
        route_status[key] = route_status.get(key, 0) + 1
    facets = {
        "organization_types": sorted(by_type),
        "cities": sorted({l["city"] for r in chosen for l in r["locations"]["value"] or []}),
        "topics": sorted({t for r in chosen for t in (r["focus"]["value"] or [])}),
    }
    counts = {
        "organizations": len(chosen),
        "by_type": dict(sorted(by_type.items())),
        "with_verified_careers_route": sum(1 for r in chosen if r["careers"]["status"] == "verified"),
        "careers_route_status": dict(sorted(route_status.items())),
        "with_verified_focus_tag": sum(1 for r in chosen if r["focus"]["status"] == "verified"),
        "with_parent_institution": sum(1 for r in chosen if r["part_of"]["status"] == "verified"),
        "topic_match": {
            "robotics": sum(1 for r in chosen if r["_topic"]["robotics"]),
            "applied_ai": sum(1 for r in chosen if r["_topic"]["applied_ai"]),
        },
    }
    snapshot = {
        "snapshot_id": SNAPSHOT_ID,
        "scope": "Greater Boston robotics and applied AI organizations (build plan Release 0)",
        "source": {
            "dataset": DATASET_REPO,
            "commit": PINNED_COMMIT,
            "dataset_snapshot_date": json.loads((dataset / "dataset/manifest.json").read_text())["snapshot_date"],
        },
    }
    meta = {
        "snapshot": snapshot,
        "counts": counts,
        "facets": facets,
    }
    seed_wo_checksum = build_seed(chosen, meta)
    checksum = hashlib.sha256(seed_wo_checksum.encode()).hexdigest()

    manifest = {
        **snapshot,
        "seed_sha256": checksum,
        "selection_rule": {
            "organization_types": list(TYPES),
            "greater_boston_cities": sorted(GREATER_BOSTON),
            "robotics_terms": ROBOTICS_TERMS.pattern,
            "applied_ai_terms": AI_TERMS.pattern,
            "required_source_checked": ["display_name", "website_url", "description", "Greater Boston location"],
            "every_source_has": ["url", "checked_on"],
            "max_organizations": MAX_ORGS,
            "order": "careers route first, then robotics match, then id",
            "excluded_record_types": ["occupation", "role", "skill", "knowledge", "ability", "course"],
        },
        "selection_stats": stats,
        "counts": counts,
        "allowlisted_fields": RECORD_FIELDS,
        "organizations": [
            {"id": r["id"], "type": r["type"], "record_source": r["record_source"]} for r in chosen
        ],
        "review_status": "pending human review",
    }

    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "seed.sql").write_text(seed_wo_checksum)
    (args.out / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    (args.out / "REVIEW.md").write_text(build_review(chosen))
    print(f"{len(chosen)} organizations -> {args.out} (sha256 {checksum[:12]})")
    print(json.dumps(counts, indent=1))


if __name__ == "__main__":
    main()
