import json,sys,copy
d=json.load(open(sys.argv[1],encoding="utf-8"))
def valid(x):
 a=x["live_read_only"]["arabic"]; e=x["live_read_only"]["english"]
 return ((a["id"],a["source_url"],a["md5"])==(36287,"1376","82dfdf1f36f96975777e996b6b0417b8")
  and "... وأجل القربات.ولأن الصلاة" in a["boundary_text"]
  and (e["id"],e["source_url"],e["md5"])==(48104,"1376","df76dabb80dba94c8a1aac60a34c9152")
  and "drawing near [to God]. And because prayer" in e["boundary_text"]
  and x["status"]=={"staged":True,"independent_review":False,"human_approval":False,"published":False,"ui_validated":False}
  and x["safeguards"]["live_database_changed"] is False and x["safeguards"]["sql_executed"] is False and x["safeguards"]["holds_cleared"]==0
  and x["safeguards"]["baseline_claims"]==74 and x["safeguards"]["baseline_active_holds"]==48
  and "does not by itself establish missing meaning" in x["bounded_finding"])
assert d["checkpoint_id"]=="saadi-108-s04-paragraph-boundary-2026-12-06" and valid(d)
for field,val in [("source_url","https://example.invalid"),("md5","0"*32)]:
 x=copy.deepcopy(d); x["live_read_only"]["arabic"][field]=val
 assert not valid(x), "unsafe mutation accepted"
print("PASS: S04 source paragraph boundary, live row fingerprints, no-edit guard, and 74/48 lifecycle gates")
