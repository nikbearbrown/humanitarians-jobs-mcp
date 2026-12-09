import argparse,collections,concurrent.futures,datetime,hashlib,html,json,re,sys,urllib.request
from html.parser import HTMLParser
from urllib.parse import urlparse
V="seis-requirement-screen-0.1"
ROLES={
 "agentic-engineering":r"\b(agentic|ai agents?|llm agents?|multi[- ]agents?|agent (?:runtime|platform|infrastructure|systems?|engine)|(?:customer|coding) agent)\b",
 "ai-evaluations":r"\b(?:model evaluations?|ai evals?|llm evals?|agent(?:ic)? evals?|post-training model evaluations?)\b",
 "data-engineering":r"\b(?:data engineer(?:ing)?|data platform engineer|(?:software|staff|senior) engineer[, -]+.*data platform)\b",
 "ml-engineering":r"\b(?:machine learning (?:engineer|engineering)|ml (?:engineer|engineering)|deep learning (?:engineer|engineering))\b",
 "knowledge-graph-engineering":r"\b(?:knowledge graph|ontology|semantic graph)\b",
 "interface-engineering":r"\b(?:front[- ]?end (?:engineer|developer)|(?:software|product) engineer[, -]+.*front[- ]?end|design engineer|ux engineer|ui engineer)\b"
}
ROLE_GATE=re.compile(r"\b(?:engineer(?:ing)?|developer|architect|research scientist|researcher)\b",re.I)
TERMS={
 "python":("skill",r"\bpython\b"), "sql":("skill",r"\bsql\b"),"typescript":("skill",r"\btypescript\b"),
 "pytorch":("skill",r"\bpytorch\b"),"kubernetes":("skill",r"\bkubernetes\b"),"spark":("skill",r"\b(?:apache )?spark\b"),
 "rag":("knowledge",r"\b(?:retrieval[- ]augmented generation|RAG)\b"), "distributed-systems":("knowledge",r"\bdistributed systems?\b"),
 "machine-learning":("knowledge",r"\bmachine learning\b"),"knowledge-graphs":("knowledge",r"\bknowledge graphs?\b"),
 "agent-orchestration":("skill",r"\b(?:agent orchestration|multi[- ]agent orchestration|orchestrat\w+ (?:ai |llm )?agents)\b"),
 "model-evaluation":("skill",r"\b(?:(?:model|llm|agent) (?:evaluation|evals?)|evaluation (?:harness(?:es)?|frameworks?))\b"),
 "data-pipelines":("skill",r"\b(?:data pipelines?|ETL|ELT)\b"),"accessibility":("knowledge",r"\b(?:accessibility|WCAG)\b"),
 "technical-communication":("ability",r"\babilit(?:y|ies) to (?:clearly )?communicate (?:complex )?(?:technical|engineering)\b"),
 "problem-solving":("ability",r"\b(?:problem[- ]solving abilit(?:y|ies)|ability to solve (?:complex |technical )?problems)\b")
}
HEAD={
 "required":r"^(?:minimum|required|basic|essential) (?:qualifications|requirements|skills|experience)\b|^must[- ]haves?\b",
 "preferred":r"^(?:preferred|desirable) (?:qualifications|requirements|skills|experience)\b|^(?:nice[- ]to[- ]have|bonus points?|a plus)\b",
 "qualification_unspecified":r"^(?:qualifications|requirements|what (?:you(?:'ll| will) bring|we(?:'re| are) looking for)|you may be a good fit|you might be a good fit|what we look for|about you|who you are|your background)\b",
 "responsibilities":r"^(?:responsibilities|what you(?:'ll| will) do|the role|about the role|in this role|day to day)\b",
 "outside":r"^(?:about us|about the company|compensation|salary|benefits|equal opportunity|how to apply|visa sponsorship|accommodations|logistics|our commitment|who we are)\b"
}
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def classify_title(t):
 if re.search(r"\b(?:sales|account|marketing|recruiting|support|civil|mechanical|electrical|optical|audio|thermal)\b",t,re.I): return []
 if not ROLE_GATE.search(t):return []
 return [k for k,v in ROLES.items() if re.search(v,t,re.I)]
class Blocks(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.text=[];self.blocks=[]
 def flush(self):
  t=" ".join("".join(self.text).split())
  if t:self.blocks.append(t)
  self.text=[]
 def handle_data(self,d):self.text.append(d)
 def handle_starttag(self,tag,attrs):
  if tag in ("li","br","p","div","h1","h2","h3","h4","h5","h6"):self.flush()
 def handle_endtag(self,tag):
  if tag in ("li","p","div","h1","h2","h3","h4","h5","h6"):self.flush()
def extract(d):
 parser=Blocks();parser.feed(html.unescape(d) if re.search(r"&lt;(?:p|div|ul|li|strong|h[1-6])\b",d,re.I) else d);parser.flush()
 seen={}
 sec="outside"
 for i,t in enumerate(parser.blocks,1):
  heading=next((k for k,v in HEAD.items() if len(t)<=90 and re.search(v,t,re.I)),None)
  if heading:sec=heading;continue
  if sec not in ("required","preferred","qualification_unspecified"):continue
  if re.search(r"\b(?:not required|no .{0,35}required)\b",t,re.I):continue
  for cap,(kind,pattern) in TERMS.items():
   m=re.search(pattern,t,re.I)
   if not m:continue
   if cap=="spark" and m.group()!="Spark" and not m.group().lower().startswith("apache "):continue
   level="preferred" if re.search(r"\b(?:preferred|nice to have|a plus|bonus)\b",t,re.I) else sec
   key=(cap,level)
   if key not in seen:seen[key]=dict(capability=cap,kind=kind,requirement_status=level,listing_block=i,block_sha256=sha(t))
 return list(seen.values())
assert classify_title("Software Engineer, Agent Runtime")==["agentic-engineering"]
assert not classify_title("Agentic AI Sales Engineer")
assert not classify_title("Knowledge Graph Marketing Manager")
assert classify_title("Senior Machine Learning Engineer")==["ml-engineering"]
fixture=extract("<h2>Responsibilities</h2><li>Use Kubernetes</li><h3>Required Qualifications</h3><li>Python or SQL</li><li>Python</li><h3>Preferred qualifications</h3><li>PyTorch</li><h3>Benefits</h3><li>We use Spark</li>")
assert {(x["capability"],x["requirement_status"]) for x in fixture}=={("python","required"),("sql","required"),("pytorch","preferred")}
assert not extract("<h3>Required qualifications</h3><li>Python not required</li>")
def fetch(b):
 endpoint="https://boards-api.greenhouse.io/v1/boards/"+b["board"]+"/jobs?content=true"
 try:
  req=urllib.request.Request(endpoint,headers={"User-Agent":"Mozilla/5.0"})
  with urllib.request.urlopen(req,timeout=20) as f:raw=f.read()
  jobs=json.loads(raw)["jobs"]
  stamp=datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()
  return b,jobs,dict(board=b["board"],company=b["company"],retrieved_at_utc=stamp,rows=len(jobs),source_url=endpoint,source_sha256=hashlib.sha256(raw).hexdigest())
 except Exception as e:return b,[],dict(board=b["board"],error=type(e).__name__,source_url=endpoint)
p=argparse.ArgumentParser();p.add_argument("boards_json");a=p.parse_args()
boards=json.loads(a.boards_json)
assert all(re.fullmatch(r"[a-z0-9-]+",x["board"]) for x in boards)
seen=set(); observations=[]; proofs=[]; receipts=[]; hits=collections.defaultdict(set); groups=collections.defaultdict(set); elig=collections.defaultdict(set); role_employers=collections.defaultdict(set)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 for b,jobs,receipt in pool.map(fetch,boards):
  receipts.append(receipt)
  for j in jobs:
   pid="greenhouse:"+b["board"]+":"+str(j["id"])
   if pid in seen:continue
   seen.add(pid)
   d=j.get("content") or "";t=(j.get("title") or "").strip()
   roles=classify_title(t)
   if not roles:continue
   url=j.get("absolute_url") or ""
   stamp=receipt["retrieved_at_utc"]; hash_d=sha(d) if d else None
   oid=sha(pid+"|"+stamp+"|"+str(hash_d))[:24]
   evidence=extract(d) if d else []
   obs=dict(observation_id=oid,posting_id=pid,observed_at_utc=stamp,title=t,url=url,employer_id=b["company_id"],description_sha256=hash_d,roles=roles)
   observations.append(obs)
   for role in roles:
    elig[role].add(pid);role_employers[role].add(b["company_id"])
    if evidence: groups[role].add(pid)
    for e in evidence:
     hits[(role,e["capability"],e["kind"],e["requirement_status"])].add(pid)
     proofs.append(dict(role=role,observation_id=oid,**e))
lookup={r["observation_id"]:r for r in observations}
for key,ids in hits.items():
 assert {lookup[x["observation_id"]]["posting_id"] for x in proofs if (x["role"],x["capability"],x["kind"],x["requirement_status"])==key}==ids
summary=dict(method=V,board_receipts=receipts,distinct_postings_scanned=len(seen),matched_postings=len(observations),evidence_edges=len(proofs),
 roles={r:dict(postings=len(elig[r]),employers=len(role_employers[r]),postings_with_detected_qualification_signal=len(groups[r])) for r in ROLES},
 counts=[dict(role=r,capability=c,kind=k,requirement_status=s,postings=len(ids)) for (r,c,k,s),ids in sorted(hits.items(),key=lambda z:(z[0][0],-len(z[1]),z[0][1:]))])
print(json.dumps(dict(summary=summary,observations=observations,evidence=proofs),separators=(",",":")))
