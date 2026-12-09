import collections,json,re,sys,html,hashlib
from html.parser import HTMLParser
agent=r"\b(?:agentic(?:\s+ai)?|(?:ai|llm)[ -]agents?|multi[ -]agents?|agent(?:s|[ -]based)?)\b"
eng=r"\b(?:engineer(?:ing)?|developer|programmer|architect|scientist|researcher)\b"
qual=r"\b(?:software|research|machine learning|ml|ai|llm|platform|infra(?:structure)?|evals?|agentic|developer|backend|front[ -]?end|full[ -]?stack|applied|systems|runtime|automation|product)\b"
exact=r"\bagentic(?:[ -]+ai)?[ -]+(?:software[ -]+)?engineer(?:ing)?\b"
phrase=r"\bagentic[ -]+(?:ai[ -]+)?engineering\b"
strong=r"\b(?:build|design|implement|develop|evaluate|test|deploy|maintain|orchestrate|monitor|operate|architect)\w*\b"
artifact=r"\b(?:agentic(?: ai)? (?:systems?|applications?|platforms?|workflows?|pipelines?|infrastructure)|(?:llm|ai)[ -]agents?|multi[ -]agent (?:systems?|workflows?))\b"
exclude=r"\b(?:real estate|insurance|travel|patent|sales|support|talent|estate|customer service|secret|booking|purchasing)\s+agents?\b"
class Strip(HTMLParser):
 def __init__(self): super().__init__(); self.p=[]
 def handle_data(self,s): self.p.append(s)
def body(v):
 if not isinstance(v,str): return ""
 p=Strip(); p.feed(v); return " ".join(p.p)
def classify(title,desc):
 t=title.lower()
 if re.search(exact,t): return "explicit_agentic_engineering_title"
 if re.search(agent,t) and re.search(eng,t) and re.search(qual,t) and not re.search(exclude,t): return "other_agent_related_technical_title"
 d=body(html.unescape(desc)).lower()
 if d and re.search(eng,t) and re.search(qual,t):
  if re.search(phrase,d): return "description_explicit_phrase_candidate"
  for m in re.finditer(artifact,d):
   if re.search(strong,d[max(0,m.start()-95):m.start()]): return "description_build_or_eval_candidate"
 return None
assert classify("Staff Agentic AI Engineer","")=="explicit_agentic_engineering_title"
assert classify("Software Engineer, AI Agents","")=="other_agent_related_technical_title"
assert classify("Real Estate Agent","") is None
assert classify("Software Engineer","<li>Build and deploy AI agents</li>")=="description_build_or_eval_candidate"
assert classify("Lawyer","We are building AI agents") is None
paths=sys.argv[1:]
f=open(paths[0],"rb") if paths and paths[0]!="-" else sys.stdin.buffer
counts=collections.Counter(); org=collections.defaultdict(collections.Counter); matched=[]; seen=set(); digest=hashlib.sha256(); n=texts=dupes=0
for line in f:
 digest.update(line)
 if not line.strip():continue
 j=json.loads(line)
 if j.get("status","open")!="open":continue
 k=j["id"]
 if k in seen:dupes+=1;continue
 seen.add(k); n+=1
 t=j.get("title") or ""; fields=("description","description_text","description_html","content","job_description","text")
 d=next((j[x] for x in fields if isinstance(j.get(x),str) and j[x].strip()),"")
 texts+=bool(d)
 match=classify(t,d)
 if match:
  counts[match]+=1
  co=j.get("company_id") or j.get("company") or "unknown"
  org[co][match]+=1
  matched.append(dict(id=k,company_id=co,company=j.get("company"),title=t,url=j.get("url"),tier=match))
report=dict(source_sha256=digest.hexdigest(),dedup_open_rows=n,duplicate_rows=dupes,rows_with_description=texts,counts=dict(counts),total_matches=len(matched),distinct_employer_ids=len(org),employers=[dict(company_id=k,counts=dict(v),total=sum(v.values())) for k,v in sorted(org.items(),key=lambda a:(-sum(a[1].values()),a[0]))],postings=matched)
print(json.dumps(report,indent=2))
