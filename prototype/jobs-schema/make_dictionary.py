"""Render the exact field and constraint inventory from the Jobs MCP SQLite prototype."""
import argparse
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "data-dictionary" / "implemented-sql.md"

GRAIN = {
    "evidence": "One dated assertion about a source locator.",
    "job_families": "One internal grouping of related role archetypes; not an SOC occupation.",
    "jobs": "One role archetype (legacy table name), never an advertisement.",
    "job_revisions": "One reviewed version of a role archetype.",
    "job_title_aliases": "One alias, per role revision and locale.",
    "skills": "One vocabulary concept (skill, knowledge, ability, tool, or credential).",
    "job_skills": "One capability linked to a role revision.",
    "occupation_codes": "One broad occupation in one version of a classification.",
    "job_occupations": "One evidenced occupation mapping for one role revision.",
    "ai_metrics": "One exposure or other AI metric definition per method version.",
    "job_ai_exposure": "Legacy role/proxy score; not a capability-derived profile.",
    "companies": "One organization or brand record, not necessarily the legal employer.",
    "company_profiles": "One dated descriptive profile of an organization.",
    "legal_employers": "One resolved legal employing entity.",
    "employer_company_links": "One dated organization/legal-entity relationship.",
    "company_financials": "One sourced company financial observation per metric, period and source.",
    "company_ai_observations": "One dated and sourced company AI observation; not a role measure.",
    "boards": "One provider-specific careers board.",
    "board_checks": "One attempted check of one source board.",
    "job_postings": "One exact ad identified by board and external ID.",
    "job_posting_revisions": "One version of an exact ad.",
    "posting_employment_types": "One reported schedule/engagement combination for an ad revision.",
    "posting_locations": "One advertised place label per ad revision; not a physical organization site.",
    "posting_observations": "One recorded state for an ad in one board check.",
    "posting_job_matches": "One candidate/confirmed/rejected posting-to-role-revision mapping.",
    "posting_requirement_groups": "One required/preferred/unknown logical group per ad revision.",
    "posting_requirement_items": "One requirement inside a group.",
    "immigration_filings": "One DOL LCA case; not a USCIS petition or approval.",
    "filing_job_matches": "One reviewed candidate role/family link per filing and role revision.",
    "uscis_employer_year_counts": "One USCIS employer-group count row from a release.",
    "ai_dataset_releases": "One dated/versioned published dataset.",
    "ai_release_metrics": "One metric at its original scope in a dataset release.",
    "work_units": "One task or work activity in a source release.",
    "occupation_work_units": "One occupation linked to one task or work activity.",
    "work_unit_exposure": "One source exposure observation per release, row and metric.",
    "occupation_ai_estimates": "One occupation benchmark per release, metric, method and phase.",
    "firm_ai_estimates": "One published firm estimate per release, metric, identifier and date.",
    "posting_ai_signals": "One reported or inferred AI term from a posting revision.",
    "current_job_revisions": "Latest stored revision per role archetype.",
    "current_posting_revisions": "Latest stored revision per ad; not a claim that it is open.",
    "reviewed_posting_filing_evidence": "Historical evidence for the current posting revision, exact employer and reviewed role.",
    "reviewed_posting_h1b_lca_evidence": "Same as reviewed filing evidence, limited to H-1B LCA cases.",
    "role_occupation_exposure": "Legacy context join to occupation benchmarks; never a role exposure measurement."
}

def render():
    db = sqlite3.connect(":memory:")
    db.executescript((HERE / "schema.sql").read_text())
    objects = db.execute("SELECT type,name,sql FROM sqlite_master WHERE type IN ('table','view') ORDER BY rowid").fetchall()
    assert set(GRAIN) == {name for _,name,_ in objects}, "Document the row grain for every schema object"
    out = ["# Implemented SQLite fields", "",
           "Generated from [schema.sql](../schema.sql), not served by a live endpoint. "
           "This is the existing storage contract, including legacy names. See the [target dictionary](target-fields.md) for missing fields.", "",
           "TEXT dates are strings in SQLite; format and semantics are not necessarily validated by the DDL. "
           "For views, keys and nullability below are not asserted by introspection. An INTEGER PRIMARY KEY can receive a row ID automatically.", ""]
    count = 0
    for kind, name, ddl in objects:
        cols = db.execute(f"PRAGMA table_xinfo({name})").fetchall()
        count += len(cols)
        fk = {}
        for _, _, target, source, column, *_ in db.execute(f"PRAGMA foreign_key_list({name})"):
            fk.setdefault(source, []).append(f"{target}.{column}" if column else f"{target} (PK)")
        out += [f"## `{name}` ({kind})", "", GRAIN[name], "",
                "| Field | Type | Null policy | Key / reference | Default |",
                "| --- | --- | --- | --- | --- |"]
        for _, col, typ, nn, default, pk, _ in cols:
            label = "via view" if kind == "view" else ("row ID" if pk and typ == "INTEGER" and len([c for c in cols if c[5]]) == 1 else "no" if nn else "yes")
            keys = ([f"PK {pk}"] if pk else []) + ["FK → " + v for v in fk.get(col, [])]
            out.append(f"| `{col}` | {typ or 'expression'} | {label} | {'; '.join(keys) or '—'} | {default if default is not None else '—'} |")
        out += ["", "<details><summary>Exact SQL, checks, enums and keys</summary>", "", "```sql", ddl + ";"]
        for (ix,) in db.execute("SELECT sql FROM sqlite_master WHERE type='index' AND tbl_name=? AND sql IS NOT NULL ORDER BY name",(name,)):
            out.append(ix + ";")
        out += ["```", "", "</details>", ""]
    nt = sum(k=="table" for k,*_ in objects)
    out.insert(4, f"**{nt} tables, {len(objects)-nt} views, {count} field entries (including view outputs).**")
    out.insert(5, "")
    return "\n".join(out)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = render()
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text() != result:
            raise SystemExit("Dictionary out of date; regenerate with make_dictionary.py")
    else:
        OUTPUT.parent.mkdir(exist_ok=True)
        OUTPUT.write_text(result)
    print(result.splitlines()[4])

if __name__ == "__main__":
    main()
