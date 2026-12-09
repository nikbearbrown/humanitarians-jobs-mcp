"""Render editable-source SVG schema plates using the Python standard library."""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent
P = {"ink":"#182729","muted":"#40575A","paper":"#F7F8F3","line":"#A4B4B1",
     "teal":"#136255","teal_bg":"#E7F2EA","white":"#FFFFFF",
     "rust":"#8A411E","rust_bg":"#FFF1E1","blue":"#2D557F","blue_bg":"#E9F1F9"}

class Plate:
    def __init__(self, number, title, subtitle, description):
        self.parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 775" width="1200" height="775" role="img" aria-labelledby="title desc">',
          f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>',
          '<defs><marker id="arrow" markerWidth="9" markerHeight="8" refX="8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0 L9 4 L0 8Z" fill="#40575A"/></marker></defs>']
        self.box(0,0,1200,775,"paper",None,0)
        self.text(32,36,f"HUMANITARIANS JOBS MCP  /  SCHEMA  /  {number}",15,"teal",True)
        self.text(32,82,title,39,"ink",True)
        self.text(32,113,subtitle,19)
        self.parts.append(f'<path d="M32 131 H1168" stroke="{P["line"]}"/>')
    def box(self,x,y,w,h,fill,stroke="line",r=10):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{P[fill]}" stroke="{P[stroke] if stroke else "none"}"/>')
    def text(self,x,y,s,size=17,color="muted",bold=False,mono=False,anchor="start"):
        font = "Menlo, Consolas, monospace" if mono else "Arial, sans-serif"
        self.parts.append(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{P[color]}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{escape(s)}</text>')
    def column(self,x,label,color):
        self.box(x,152,354,500,color+"_bg")
        self.text(x+16,181,label,15,color,True)
    def card(self,x,y,table,fields,h=109):
        self.box(x,y,322,h,"white")
        self.text(x+12,y+24,table,16,"ink",True,True)
        for i,line in enumerate(fields):
            self.text(x+12,y+47+i*19,line,14,"muted",False,True)
    def arrow(self,x1,y1,x2,y2,dashed=False):
        dash=' stroke-dasharray="6 5"' if dashed else ''
        self.parts.append(f'<path d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="{P["muted"]}" stroke-width="2"{dash} marker-end="url(#arrow)"/>')
    def foot(self,headline,detail):
        self.box(32,675,1136,68,"teal_bg",None)
        self.text(48,702,headline,18,"teal",True)
        self.text(48,726,detail,16)
        self.text(32,762,"PK = primary key   •   FK = foreign key   •   Selected columns shown; see schema.sql for all fields.",13)
    def save(self,filename):
        (OUT/filename).write_text("\n".join(self.parts+['</svg>'])+"\n",encoding="utf-8")

def first():
    p=Plate("01","One job type, many ads",
      "Software Developer is a role in the catalog. Each employer ad is a separate record.",
      "Role and ad revisions meet in posting_job_matches. Typical role skills do not become posting requirements.")
    for x,l,c in [(32,"01  ROLE CATALOG","teal"),(423,"02  POSTING-TO-ROLE MATCH","rust"),(814,"03  INDIVIDUAL ADS","blue")]:p.column(x,l,c)
    p.card(48,201,"jobs",["PK job_id", "FK family_id", "slug (unique)"])
    p.card(48,342,"job_revisions",["PK/FK job_id + PK revision","canonical_title","typical_responsibilities"])
    p.card(48,483,"job_skills / job_title_aliases",["FK job_id + revision","FK skill_id / alias_key","importance / alias_kind"])
    p.card(439,342,"posting_job_matches",["FK posting_id + posting_revision","FK job_id + job_revision","match_method · review_status"])
    p.card(830,201,"job_postings",["PK posting_id · FK board_id","external_posting_id","canonical_url"])
    p.card(830,342,"job_posting_revisions",["PK/FK posting_id + PK revision","advertised_title","FK company_id · FK employer_id"])
    p.card(830,483,"posting_requirement_groups",["FK posting_id + revision","PK group_no","priority · logic"])
    for x in [209,991]:
        p.arrow(x,310,x,342);p.arrow(x,451,x,483)
    p.arrow(370,395,439,395);p.arrow(830,395,761,395)
    p.foot("The match joins exact revisions, not free-text titles.","Many ads can point to one role. Each ad revision can have candidates but at most one confirmed role.")
    p.save("01-jobs-and-postings.svg")

def second():
    p=Plate("02","Company, legal employer, and hiring evidence",
      "A company profile, a legal filing entity, and a live job ad answer different questions.",
      "Company identity links to a legal employer through dated evidence, and to postings via boards. Filings are not hiring promises.")
    for x,l,c in [(32,"01  ORGANIZATION","teal"),(423,"02  LEGAL ENTITY AND HISTORY","rust"),(814,"03  LIVE BOARD AND ADS","blue")]:p.column(x,l,c)
    p.card(48,201,"companies",["PK company_id","name","website_url"])
    p.card(48,342,"company_profiles",["PK/FK company_id + PK as_of_date","industry · org_type","business_stage · employee_count"])
    p.card(48,483,"company_financials",["FK company_id · metric_key","period_start · period_end","currency · amount_minor_units"])
    p.card(439,201,"employer_company_links",["PK/FK company_id + employer_id","PK valid_from · valid_until","FK evidence_id"])
    p.card(439,342,"legal_employers",["PK employer_id","legal_name","registry_namespace · registry_id"])
    p.card(439,483,"immigration_filings",["PK filing_id · FK employer_id","case_number · visa_class","decision_date · case_status"])
    p.card(830,201,"boards",["PK board_id · FK company_id","provider · provider_board_key","board_url"])
    p.card(830,342,"job_postings",["PK posting_id · FK board_id","external_posting_id","canonical_url"])
    p.card(830,483,"job_posting_revisions",["PK/FK posting_id + PK revision","FK employer_id · FK company_id","sponsorship_statement"])
    p.arrow(370,250,439,250);p.arrow(209,310,209,342)
    p.parts.append('<path d="M48 275 H40 V535 H48" fill="none" stroke="#40575A" stroke-width="2" marker-end="url(#arrow)"/>')
    p.parts.append('<path d="M209 201 V194 H991 V201" fill="none" stroke="#40575A" stroke-width="2" marker-end="url(#arrow)"/>')
    p.arrow(600,342,600,310);p.arrow(600,451,600,483)
    p.arrow(991,310,991,342);p.arrow(991,451,991,483)
    p.foot("Only exact legal employer plus a reviewed role match qualifies as historical role evidence.","USCIS employer-year totals stay separate from DOL case rows and ads’ current sponsorship statements.")
    p.save("02-companies-and-hiring.svg")

def third():
    p=Plate("03","AI exposure belongs at its source grain",
      "Keep task, occupation, firm, and ad evidence separate. Preserve every measure’s method and date.",
      "Versioned research inputs retain raw measurement scope. Role projections, firm estimates, company observations and ad signals are separate.")
    for x,l,c in [(32,"01  SOURCE DATA AND METHOD","teal"),(423,"02  OCCUPATION AND ROLE","rust"),(814,"03  EMPLOYER AND POSTING","blue")]:p.column(x,l,c)
    p.card(48,201,"ai_dataset_releases",["PK release_id · version","dataset_key · source_url","source_sha256 · rights_status"])
    p.card(48,342,"ai_release_metrics",["PK/FK release_id + metric_id","PK native_grain","measure_concept"])
    p.card(48,483,"work_unit_exposure",["FK work_unit_id (nullable)","source_row_key · match_status","score · score_status"])
    p.card(439,342,"occupation_ai_estimates",["FK taxonomy + version + code","weighting_model · phase","estimate · unknown_weight_share"])
    p.card(439,483,"role_occupation_exposure",["job_id · job_revision","mapping_relation (view)","inherits source metric and phase"])
    p.card(830,201,"firm_ai_estimates",["external_firm_id · as_of_date","FK employer_id (reviewed link)","estimate · status"])
    p.card(830,342,"company_ai_observations",["FK company_id · as_of_date","measure_kind · observation_text","FK evidence_id"])
    p.card(830,483,"posting_ai_signals",["FK posting_id + revision","signal_kind · normalized_label","FK evidence_id"])
    p.arrow(209,310,209,342);p.arrow(209,451,209,483);p.arrow(370,395,439,395)
    p.arrow(600,451,600,483,True)
    p.foot("Exposure is not adoption. Unknown is not zero.","Keep Anthropic, Microsoft, occupational weights, and firm estimates as distinct source-backed measures.")
    p.save("03-ai-exposure.svg")

if __name__=="__main__":
    first();second();third()
