import json,sys,urllib.request,concurrent.futures
boards=json.loads(sys.argv[1])
def fetch(b):
 try:
  req=urllib.request.Request("https://boards-api.greenhouse.io/v1/boards/"+b["board"]+"/jobs?content=true",headers={"User-Agent":"Mozilla/5.0"})
  with urllib.request.urlopen(req,timeout=15) as f: js=json.load(f)["jobs"]
  rows=[dict(id="greenhouse:"+b["board"]+":"+str(j["id"]),company=b["company"],company_id=b["company_id"],title=j.get("title"),url=j.get("absolute_url"),description=j.get("content")) for j in js]
  return rows,{"board":b["board"],"rows":len(rows)}
 except Exception as e: return [],{"board":b["board"],"error":type(e).__name__}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 for rows,status in pool.map(fetch,boards):
  print(json.dumps(status),file=sys.stderr)
  for row in rows: print(json.dumps(row))
