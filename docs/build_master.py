"""Assemble the complete one-page Jobs MCP reference from tracked source docs."""
import argparse
import posixpath
import re
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"docs/humanitarians-jobs-mcp.md"
SC="prototype/jobs-schema/"
D=SC+"data-dictionary/"
SECTIONS=[
 ("Project overview",["README.md"]),
 ("Build plan and data rights",["docs/build-plan.md","docs/data-rights.md"]),
 ("What the data can serve",["docs/data-analysis/README.md","docs/data-analysis/source-register.md","docs/data-analysis/audit-results.json"]),
 ("Architecture and tool contracts",["docs/architecture.md","docs/tool-contracts.md","docs/cloudflare-funding.md","docs/career-exploration.md"]),
 ("Diagrams and worked examples",[SC+"README.md",*sorted(str(x.relative_to(ROOT)) for x in (ROOT/SC/"mermaid").glob("*.mmd"))]),
 ("Field dictionary and private workspace",[D+"README.md",D+"implemented-sql.md",D+"target-fields.md",D+"source-crosswalk.md",D+"private-workspace.md",D+"examples/private-workspace-abridged.json"]),
 ("Prior trial and current review gates",["prototype/data-model/README.md","prototype/data-model/trial-results-2026-11-22.json","docs/review-findings.md","docs/historical/posting-search-pilot.md"]),
 ("Prompts for independent review",sorted(str(x.relative_to(ROOT)) for x in (ROOT/"docs/prompts").glob("*.md"))),
]
def slug(s):
    return re.sub(r"[^a-z0-9-]","",s.lower().replace(" ","-"))
def relocate(raw,src):
    u=urlsplit(raw)
    if u.scheme or raw.startswith(("/","//")):
        return raw
    here=src.parent
    target=here/unquote(u.path) if u.path else src
    # Preserve exact anchors into the original when headings recur in this combined copy.
    p=posixpath.relpath(target.resolve(),OUT.parent)
    return p + ("?"+u.query if u.query else "") + ("#"+u.fragment if u.fragment else "")
def render_piece(src):
    raw=src.read_text().rstrip()
    if src.suffix!=".md":
        lang={".mmd":"mermaid",".json":"json"}[src.suffix]
        return f"### {src.name}\n\n```{lang}\n{raw}\n```"
    out=[]
    fence=None
    for line in raw.splitlines():
        if mark:=re.match(r"^\s*(`{3,}|~{3,})",line):
            m=mark[1]
            if not fence: fence=m
            elif m[0]==fence[0] and len(m)>=len(fence):fence=None
            out.append(line)
            continue
        if not fence:
            line=re.sub(r"^(#{1,6})(?= )",lambda m:"#"*min(len(m[1])+2,6),line)
            line=re.sub(r"(\]\()([^\s)]+)(\))",lambda m:m[1]+relocate(m[2],src)+m[3],line)
        out.append(line)
    return "\n".join(out)

def render():
    intro=(
        "# Humanitarians Jobs MCP\n\n"
        "One reference for the source audit, serving design, database, private workspace, diagrams, worked examples and independent review. "
        "The first MCP feature is organization discovery, followed by occupation/role and course discovery. "
        "The AI Jobs companion keeps gap analysis and fresh posting collection on the user's side.\n\n"
        "**Status:** tested SQLite prototype and local comparison code. The richer geography, capability-first calculation and education graph are target designs. No hosted service or production data load is claimed.\n\n"
        "_Generated from the individual files by `python3 docs/build_master.py`. Edit the source files, then regenerate this document._\n\n"
        "## Contents\n\n")
    features=render_piece(ROOT/"docs/product-priorities.md").replace("#### ", "## ", 4).replace("### Product priorities and boundaries", "## Product priorities and boundaries", 1)
    feature_links="\n".join(f"- [{label}](#{slug(label)})" for label in ("1. Organization discovery","2. Occupation and role discovery","3. Course discovery","4. Gap analysis"))
    toc=feature_links+"\n\n**Reference material**\n\n"+"\n".join(f"- [{title}](#{slug(title)})" for title,_ in SECTIONS)
    blocks=[]
    for title,rels in SECTIONS:
        parts=[]
        for rel in rels:
            src=ROOT/rel
            body=render_piece(src)
            parts.append(f"<!-- source: {rel} -->\n{body}")
        blocks.append(f"## {title}\n\n"+"\n\n---\n\n".join(parts))
    return intro+toc+"\n\n"+features+"\n\n---\n\n"+"\n\n---\n\n".join(blocks)+"\n"

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check",action="store_true")
    a=p.parse_args()
    result=render()
    if a.check:
        if not OUT.exists() or OUT.read_text()!=result:
            raise SystemExit("Master document out of date; run python3 docs/build_master.py")
    else:
        OUT.write_text(result)
    print(f"{len(SECTIONS)} sections, {sum(len(rs) for _,rs in SECTIONS)} inputs, {len(result.encode())} bytes")

if __name__=="__main__":
    main()
