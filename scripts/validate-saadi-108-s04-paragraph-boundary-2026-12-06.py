import json,sys,copy
d=json.load(open(sys.argv[1],encoding="utf-8"))
assert d["checkpoint_id"]=="saadi-108-s04-paragraph-boundary-2026-12-06"
a=d["live_read_only"]["arabic"]; e=d["live_read_only"]["english"]
assert (a["id"],a["source_url"],a["md5"])==(36287,"1376","82dfdf1f36f96975777e996b6b0417b8")
assert "... وأجل القربات.ولأن الصلاة" in a["boundary_text"]
assert (e["id"],e["source_url"],e["md5"])==(48104,"1376","df76dabb80dba94c8a1aac60a34c9152")
assert "drawing near [to God]. And because prayer" in e["boundary_text"]
assert d["status"]=={"staged":True,"independent_review":False,"human_approval":False,"published":False,"ui_validated":False}
assert d["safeguards"]["live_database_changed"] is False and d["safeguards"]["sql_executed"] is False and d["safeguards"]["holds_cleared"]==0
assert d["safeguards"]["baseline_claims"]==74 and d["safeguards"]["baseline_active_holds"]==48
assert "does not by itself establish missing meaning" in d["bounded_finding"]
for field,val in [("source_url","https://example.invalid"),("md5","0"*32)]:
 x=copy.deepcopy(d); x["live_read_only"]["arabic"][field]=val
 assert x["live_read_only"]["arabic"]["source_url"]=="1376" and x["live_read_only"]["arabic"]["md5"]=="82dfdf1f36f96975777e996b6b0417b8"
print("PASS: S04 source paragraph boundary, live row fingerprints, no-edit guard, and 74/48 lifecycle gates")
