"""Read-only source trial; in-memory SQLite, stdout aggregates only."""
import argparse
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import sqlite3
import subprocess
from zipfile import ZipFile

parser = argparse.ArgumentParser(description=__doc__)
for flag in ("jobs", "startup", "shape", "postings", "onet-aliases", "onet-31-archive"):
    parser.add_argument("--" + flag, type=Path, required=True)
parser.add_argument("--date", required=True)
a = parser.parse_args()
db = sqlite3.connect(":memory:")
db.executescript(Path(__file__).with_name("schema.sql").read_text())
counts = Counter()

def csvrows(path, sep=","):
    with path.open(encoding="utf-8-sig", newline="") as fh:
        yield from csv.DictReader(fh, delimiter=sep)

def rev(root):
    return subprocess.check_output(["git", "-C", root, "rev-parse", "HEAD"], text=True).strip()

def key(title):
    return re.sub(r"\s+", " ", title.strip()).casefold()

def claim(test, message):
    if not test:
        raise ValueError(message)

def scalar(sql, args=()):
    return db.execute(sql, args).fetchone()[0]

jobs, startup, shape = map(rev, (a.jobs, a.startup, a.shape))
db.executemany("INSERT INTO sources VALUES(?,?,?)", [
    ("jobs", "https://github.com/nikbearbrown/ai-jobs", jobs),
    ("startup", "https://github.com/nikbearbrown/startup-jobs", startup),
    ("shape", "https://github.com/nikbearbrown/a-new-shape-for-work/tree/main/research-data", shape),
    ("onet", "https://www.onetcenter.org/dl_files/database/db_30_2_text/Alternate%20Titles.txt", "30.2"),
    ("onet31", "https://www.onetcenter.org/dl_files/database/db_31_0_text.zip", "31.0"),
])
for r in csvrows(a.jobs/"data/companies/companies.csv"):
    db.execute("INSERT INTO companies VALUES(?,?,?,?,?)", (r["company_id"], r["name"], r["sector"],r["segment"],"jobs"))
for r in csvrows(a.startup/"data/companies.csv"):
    db.execute("INSERT INTO directory_companies VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)", (
        r["id"],r["name"],r["website"] or None,r["industries"] or None,r["cities"] or None,
        r["review_status"],r["checked_on"] or None,r["careers_url"] or None,r["headcount_minimum"] or None,
        r["headcount_maximum"] or None,r["headcount_as_of"] or None,r["headcount_source_url"] or None,"startup"))
families = json.loads((a.jobs/"data/titles/titles.json").read_text())["families"]
for f in families:
    db.execute("INSERT INTO role_families VALUES(?,?,?)",(jobs,f["key"],f["label"]))
    db.executemany("INSERT INTO title_aliases VALUES(?,?,?,?,?,?,?)",
        (("jobs", t,key(t),jobs,f["key"],None,None) for t in f["titles"]))
for r in csvrows(a.onet_aliases,"\t"):
    soc, t = r["O*NET-SOC Code"],r["Alternate Title"]
    db.execute("INSERT OR IGNORE INTO occupations VALUES(?,?,?)",("30.2",soc,soc))
    db.execute("INSERT INTO title_aliases VALUES(?,?,?,?,?,?,?)",("onet",t,key(t),None,None,"30.2",soc))
for r in csvrows(a.shape/"research-data/activity-profiles.csv"):
    soc=r["onet_soc"]
    db.execute("INSERT OR IGNORE INTO occupations VALUES(?,?,?)",("31.0",soc,r["occupation"]))
    db.execute("INSERT INTO role_exposure VALUES(?,?,?,?,?,?,?,?,?)",("31.0",soc,r["weighting_model"],r["phase"],
        r["activity_share"] or None,r["ai_penetration_weighted_share"] or None,r["task_count"],r["unmatched_task_penetration_count"],"shape"))
claim(hashlib.sha256(a.onet_31_archive.read_bytes()).hexdigest() ==
      "6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9", "O*NET archive checksum mismatch")
def archive_rows(archive, name):
    with io.TextIOWrapper(archive.open("db_31_0_text/"+name+".txt"),encoding="utf-8-sig") as f:
        yield from csv.DictReader(f, delimiter="\t")
with ZipFile(a.onet_31_archive) as archive:
    for r in archive_rows(archive,"Occupation Data"):
        db.execute("INSERT OR IGNORE INTO occupations VALUES(?,?,?)", ("31.0",r["O*NET-SOC Code"],r["Title"]))
    for r in archive_rows(archive,"Job Titles"):
        soc,t=r["O*NET-SOC Code"],r["Job Title"]
        db.execute("INSERT INTO title_aliases VALUES(?,?,?,?,?,?,?)", ("onet31",t,key(t),None,None,"31.0",soc))
    for name,kind in (("Knowledge","knowledge"),("Abilities","ability"),("Essential Skills","skill"),("Transferable Skills","skill")):
        for r in archive_rows(archive,name):
            if r["Recommend Suppress"]=="Y" or r["Not Relevant"]=="Y":
                counts["onet_suppressed_or_not_relevant"]+=1
                continue
            db.execute("INSERT INTO occupation_requirements VALUES(?,?,?,?,?,?,?,?)",
                ("31.0",r["O*NET-SOC Code"],kind,r["Element ID"],r["Element Name"],r["Scale ID"],r["Data Value"],"onet31"))
day = a.jobs/"data/jobs"/a.date
boards = json.loads((day/"boards.json").read_text())
for b in boards:
    db.execute("INSERT INTO board_checks VALUES(?,?,?,?,?,?,?)", (b["provider"],b["board"],a.date,b["company_id"],
        "ok" if b["read_ok"] else "error",b["postings"] if b["read_ok"] else None,b["source_url"]))
contract = json.loads((a.jobs/"schema/job.schema.json").read_text())
req, allowed = set(contract["required"]), set(contract["properties"])
with a.postings.open() as fh:
    for line in fh:
        j = json.loads(line)
        claim(req <= j.keys() <= allowed and j["schema_version"] == 1,"not canonical v1")
        claim(j["id"] == ":".join(j[k] for k in ("provider","board","source_id")), "invalid posting identity")
        claim(j["employment_type"] in contract["properties"]["employment_type"]["enum"],"invalid employment type")
        claim(j["last_seen"] <= a.date,"posting snapshot is newer than board check")
        i = j.get("inferred") or {}
        fam=i.get("title_family")
        pay=j.get("compensation")
        db.execute("INSERT INTO postings VALUES("+",".join("?"*21)+")",(
            j["id"],j["provider"],j["board"],j["source_id"],j.get("company_id"),a.date,j["title"],key(j["title"]),j["url"],
            j.get("workplace"),j["employment_type"],j["first_seen"],j["last_seen"],j.get("posted_at"),j.get("updated_at"),
            j["status"],j.get("description_sha256"),(j.get("provenance") or {}).get("source_url"),jobs if fam else None,fam,i.get("title_rule")))
        db.executemany("INSERT INTO posting_locations VALUES(?,?,?)",((j["id"],n,x) for n,x in enumerate(j.get("locations") or [])))
        if pay:
            db.execute("INSERT INTO posting_compensation VALUES(?,?,?,?,?)",(j["id"],pay.get("min"),pay.get("max"),pay.get("currency"),pay.get("interval")))
        counts["loaded"] += 1
        counts["open_source"] += j["status"] == "open"
        counts["family_unassigned_open"] += j["status"] == "open" and fam is None

summary=json.loads((day/"summary.json").read_text())
counts["summary_open"]=summary["postings_open"]
claim(counts["open_source"]==counts["summary_open"], "collector current-state open count disagrees with the pinned summary")
claim(scalar("SELECT count(*) FROM board_checks WHERE outcome='ok'")==summary["boards_read_ok"],"board counts disagree")
claim(db.execute("PRAGMA foreign_key_check").fetchone() is None,"foreign-key violation")
for table in ("companies","directory_companies","role_families","board_checks","role_exposure","posting_requirements","financial_observations","company_ai_observations"):
    counts[table]=scalar(f"SELECT count(*) FROM {table}")
counts["taxonomy_titles"]=scalar("SELECT count(*) FROM title_aliases WHERE source='jobs'")
counts["observed_open"]=scalar("SELECT count(*) FROM posting_snapshot_status WHERE evidence_status='observed_open'")
counts["open_unverified"]=scalar("SELECT count(*) FROM posting_snapshot_status WHERE collector_status='open' AND evidence_status='unverified'")
claim(counts["observed_open"]+counts["open_unverified"]==counts["open_source"],"open verification partition is incomplete")
counts["open_multilocation"]=scalar("""SELECT count(*) FROM (SELECT p.id FROM postings p JOIN posting_locations l ON p.id=l.posting_id
 WHERE p.status='open' GROUP BY p.id HAVING count(*)>1)""")
counts["open_exact_data_engineer"]=scalar("SELECT count(*) FROM postings WHERE title_lookup='data engineer' AND status='open'")
counts["open_family_data_engineering"]=scalar("SELECT count(*) FROM postings WHERE family_version=? AND family_id='data-engineering' AND status='open'",(jobs,))
counts["data_analyst_alias_30_2_candidate_socs"]=scalar("SELECT count(DISTINCT occupation_soc) FROM title_aliases WHERE source='onet' AND lookup='data analyst'")
counts["occupation_knowledge_skill_ability_ratings"]=scalar("SELECT count(*) FROM occupation_requirements")
counts["data_analyst_alias_31_candidate_socs"]=scalar("SELECT count(DISTINCT occupation_soc) FROM title_aliases WHERE source='onet31' AND lookup='data analyst'")
counts["exposure_occupations_with_ksa"]=scalar("SELECT count(DISTINCT e.soc) FROM role_exposure e JOIN occupation_requirements k USING(version,soc)")
counts["exposure_occupations"]=scalar("SELECT count(DISTINCT soc) FROM role_exposure")
claim(counts["data_analyst_alias_30_2_candidate_socs"]>1,"expected ambiguous Data Analyst title")
claim(not scalar("SELECT count(*) FROM family_occupation_mapping"),"no manual mapping was reviewed")
claim(counts["open_exact_data_engineer"] != counts["open_family_data_engineering"],"expected exact and category counts to differ")
print(json.dumps({"date":a.date,"revisions":{"ai-jobs":jobs,"startup-jobs":startup,"a-new-shape-for-work":shape},
 "sqlite":sqlite3.sqlite_version,"counts":dict(counts)},indent=2,sort_keys=True))
