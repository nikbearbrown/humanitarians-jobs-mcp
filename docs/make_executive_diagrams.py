"""Render the executive summary's two accessible SVG illustrations."""
import argparse
from html import escape
from pathlib import Path

DIR=Path(__file__).resolve().parent/"images"
INK="#162635"; MUTED="#405266"; PAPER="#F7F9F8"; WHITE="#FFFFFF"
TEAL="#135E58"; TEAL_PALE="#E6F3EE"; PLUM="#4B386F"; PLUM_PALE="#F0EAF9"
AMBER="#855011"; AMBER_PALE="#FFF2D9"; BLUE="#274A7B"; BLUE_PALE="#E9F0FA"
STROKE="#CBD8D7"

class Drawing:
    def __init__(self, height, title, desc):
        self.p=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1240 {height}" width="1240" height="{height}" role="img" aria-labelledby="title desc">',
                f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>',
                '<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0 10 5 0 10z" fill="#405266"/></marker></defs>']
        self.box(0,0,1240,height,PAPER,stroke=STROKE,rx=23)
    def box(self,x,y,w,h,fill,stroke="none",rx=15):
        self.p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>')
    def text(self,x,y,s,size=18,color=MUTED,weight=400,anchor="start"):
        self.p.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')
    def arrow(self,x,y,x2,y2):
        self.p.append(f'<path d="M{x} {y} L{x2} {y2}" fill="none" stroke="{MUTED}" stroke-width="2.5" marker-end="url(#arr)"/>')
    def pill(self,x,y,w,label,fill,color=WHITE):
        self.box(x,y,w,28,fill,rx=14)
        self.text(x+w/2,y+19,label,13,color,700,"middle")
    def header(self,tag,title):
        self.text(34,37,tag,14,TEAL,700)
        self.text(34,79,title,35,INK,700)
    def data_card(self,x,y,n,title,lines,fill,accent):
        self.box(x,y,256,114,fill,rx=13)
        self.pill(x+12,y+12,34,n,accent)
        self.text(x+55,y+32,title,16,INK,700)
        for j,s in enumerate(lines):
            self.text(x+14,y+63+22*j,s,16,MUTED)
    def result(self):
        return "\n".join(self.p+["</svg>"])+"\n"

def overview():
    d=Drawing(550,"Discover the work. Then find openings.",
              "Jobs MCP helps you discover occupations and roles. AI Jobs Skills searches live boards for specific openings. Personal evidence stays in your workspace.")
    d.header("HOW IT WORKS  /  01","Discover the work. Then find openings.")
    d.box(34,108,560,372,WHITE,STROKE,18)
    d.box(723,108,483,372,WHITE,STROKE,18)
    d.pill(48,122,116,"JOBS MCP",TEAL)
    d.pill(737,122,147,"YOUR AI JOBS SKILL",PLUM)
    d.text(48,179,"Returns a vetted slice of public data",22,INK,700)
    d.text(737,179,"Runs the search in your workspace",22,INK,700)
    d.data_card(48,199,"01","Organizations",["What they do, who recruits,","and historical H-1B evidence"],TEAL_PALE,TEAL)
    d.data_card(316,199,"02","Occupations & roles",["Software Developer →","React Developer"],BLUE_PALE,BLUE)
    d.data_card(48,328,"03","Courses",["What they teach or assess,","with catalog or syllabus links"],AMBER_PALE,AMBER)
    d.data_card(316,328,"04","Gap-analysis inputs",["Public capability evidence","for a private comparison"],PLUM_PALE,PLUM)
    d.text(48,465,"Source links, check dates, and coverage",16,TEAL,700)
    for y, n, title, sub in [
        (201,"A","Compare with your evidence","Use your résumé and goals locally."),
        (263,"B","Fetch live job listings","Check chosen boards for target roles."),
        (325,"C","Save and send results","Keep a private list; opt into a digest."),
        (387,"D","Prepare application materials","Tailor your résumé; draft a cover letter.")
    ]:
        d.pill(738,y+9,31,n,PLUM)
        d.text(780,y+25,title,18,INK,700)
        d.text(780,y+48,sub,16,MUTED)
    d.text(658,238,"DATA",14,TEAL,700,"middle")
    d.text(658,259,"HANDOFF",14,TEAL,700,"middle")
    d.arrow(598,277,716,277)
    d.text(659,307,"Public context",14,MUTED,400,"middle")
    d.text(659,326,"only",14,MUTED,400,"middle")
    d.box(34,493,1172,39,TEAL_PALE,rx=10)
    d.text(54,519,"Your résumé, saved targets, job listings and gap report stay on your side.",17,TEAL,700)
    return d.result()

def example():
    d=Drawing(405,"From a robotics interest to a personal shortlist",
              "An illustrative job search: discover a lab and role, check skills locally, collect today's postings and send an optional digest.")
    d.header("ILLUSTRATIVE SEARCH  /  02","From a robotics interest to a personal shortlist")
    d.box(34,105,1172,49,BLUE_PALE,rx=10)
    d.text(51,136,"“I want to work on mobile robots. Which labs do that, and what should I learn?”",21,BLUE,700)
    cards=[
       (34,TEAL_PALE,TEAL,"01  DISCOVER","Jobs MCP",["Find a robotics lab and","its recruiting route. See","the role’s work and courses."]),
       (334,AMBER_PALE,AMBER,"02  COMPARE","Your AI Jobs skill",["Your projects show Python.","Real-time C++ is not yet","documented. Find a course."]),
       (634,PLUM_PALE,PLUM,"03  COLLECT","Your AI Jobs skill",["Check your approved boards.","Narrow relevant openings and","explain which ones fit."]),
       (934,BLUE_PALE,BLUE,"04  KEEP OR SEND","Your workspace",["Save your private shortlist.","Opt into Slack, Discord","or email updates."])
    ]
    for x,bg,c,tag,t,lines in cards:
        d.box(x,173,272,161,bg,rx=15)
        d.text(x+16,202,tag,14,c,700)
        d.text(x+16,231,t,20,INK,700)
        for j,l in enumerate(lines):
            d.text(x+16,260+22*j,l,17,MUTED)
    for x in (306,606,906):
        d.arrow(x+1,250,x+24,250)
    d.text(34,364,"The Map gives you leads and evidence. Your AI Jobs skill checks what is open now.",18,INK,700)
    d.text(34,387,"Illustrative workflow. The MCP is not hosted; the local skill can start with manually chosen boards.",14,MUTED)
    return d.result()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check",action="store_true")
    args=p.parse_args()
    for name,content in [("discovery-and-personal-search.svg",overview()),("from-discovery-to-digest.svg",example())]:
        f=DIR/name
        if args.check:
            if not f.exists() or f.read_text()!=content:
                raise SystemExit(f"Executive diagram out of date: {name}")
        else:
            DIR.mkdir(exist_ok=True)
            f.write_text(content)

if __name__=="__main__":
    main()
