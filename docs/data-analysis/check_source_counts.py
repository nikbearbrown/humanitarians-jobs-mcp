"""Reproduce only aggregate source checks from pre-existing, authorized inputs.
No fetches, no personal rows printed, no source files written.
"""
import argparse, csv, json, zipfile, collections, re, unicodedata, io, pathlib, hashlib
ap=argparse.ArgumentParser(description=__doc__)
for flag in ("onet31","task-penetration","alternate-titles","syllabus-index","ai-jobs-root","startup-coverage"):
    ap.add_argument("--"+flag,type=pathlib.Path,required=True)
ap.add_argument("--latest-board-summary",type=pathlib.Path)
args=ap.parse_args()
A=args.ai_jobs_root
def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""):h.update(block)
    return h.hexdigest()
out={"source_sha256":{"onet31":sha(args.onet31),"task_penetration":sha(args.task_penetration)}}
def tab(p,delim=','):
 with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter=delim))
def norm(s): return ' '.join(re.findall(r'\w+',unicodedata.normalize('NFKC',s).casefold()))
with zipfile.ZipFile(args.onet31) as z:
 def rows(n):return list(csv.DictReader(io.TextIOWrapper(z.open(f'db_31_0_text/{n}.txt'),encoding='utf-8-sig'),delimiter='\t'))
 occ=rows('Occupation Data'); task=rows('Task Statements'); t2d=rows('Tasks to DWAs'); hier=rows('GWAs to IWAs to DWAs')
 aids=rows('Abilities to Work Activities'); essentials=rows('Essential Skills to Work Activities'); transfer=rows('Transferable Skills to Work Activities')
 score=tab(args.task_penetration)
 match=collections.defaultdict(set)
 for x in score:match[x['task']].add(x['penetration'])
 key=lambda x:(x['O*NET-SOC Code'],x['Task ID'])
 taskdict={key(x):x['Task'] for x in task}
 rated={key(x) for x in rows('Task Ratings') if x['Scale ID']=='IM' and x['Data Value']}
 tg=collections.defaultdict(set); gw={x['DWA Element ID']:x['GWA Element ID'] for x in hier}
 for x in t2d:
  if x['DWA Element ID'] in gw:tg[key(x)].add(gw[x['DWA Element ID']])
 cap=collections.defaultdict(set)
 for typ,rs,k in [('ability',aids,'Abilities'),('essential_skill',essentials,'Essential Skills'),('transferable_skill',transfer,'Transferable Skills')]:
  for x in rs:cap[x['Work Activities Element ID']].add((typ,x[k+' Element ID']))
 hits={k for k in rated if len(match[taskdict.get(k,'')])==1}
 linked={k for k in hits if any(cap[g] for g in tg[k])}
 caps=set().union(*(cap[g] for k in linked for g in tg[k]))
 out['onet']=dict(occupation_rows=len(occ),task_rows=len(task),rated_pairs=len(rated),rated_occupations=len({x[0] for x in rated}),score_rows=len(score),known_exact=len(hits),exact_numeric_zero=sum(1 for k in hits if float(next(iter(match[taskdict[k]])))==0),task_dwa_rows=len(t2d),hierarchy_rows=len(hier),ability_activity_edges=len(aids),essential_skill_activity_edges=len(essentials),transferable_skill_activity_edges=len(transfer),with_candidate_capability_path=len(linked),candidate_concepts=dict(collections.Counter(k for k,_ in caps)))
 titles=tab(args.alternate_titles,'\t'); titlemap=collections.defaultdict(set)
 for x in titles:
  if norm(x['Alternate Title']):titlemap[norm(x['Alternate Title'])].add(x['O*NET-SOC Code'])
 out['titles']=dict(rows=len(titles),normalized_keys=len(titlemap),ambiguous_keys=sum(len(v)>1 for v in titlemap.values()),maximum_codes_per_key=max(map(len,titlemap.values())))
 stats=collections.Counter()
 for x in tab(args.syllabus_index,'\t'):
  evidence=x['evidence']
  if evidence.startswith('syllabus; graded work via'):
   evidence='syllabus; separately indexed assessment material'
  stats[(x['kind'],evidence,bool(x['source_url']))]+=1
 out['education_metadata']=[dict(kind=k[0],evidence=k[1],has_source_url=k[2],rows=v) for k,v in sorted(stats.items())]
 out['company_board']=dict(companies=len(tab(A/'data/companies/companies.csv')),board_rows=len(tab(A/'data/companies/boards.csv')))
 out['company_startup_pilot']={k:v for k,v in json.loads(args.startup_coverage.read_text()).items() if isinstance(v,int)}
 keylist=['boards_requested','boards_read_ok','postings_open','new_this_run','gone_this_run']
 out['board_receipts']={}
 for p in sorted((A/'data/jobs').glob('2026-12-0*/summary.json'))+([args.latest_board_summary] if args.latest_board_summary else []):
  x=json.loads(p.read_text());out['board_receipts'][x['date']]={k:x.get(k) for k in keylist}
print(json.dumps(out,indent=2,sort_keys=True))
