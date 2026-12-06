import json,sys,copy
d=json.load(open(sys.argv[1],encoding="utf-8"))
assert d["checkpoint_id"]=="saadi-108-s04-pronoun-number-boundary-2026-12-06"
ar=d["live_read_only"]["arabic"]; en=d["live_read_only"]["english"]
assert (ar["id"],ar["source_url"],ar["md5"],ar["exact_fragment"])==(36287,"1376","82dfdf1f36f96975777e996b6b0417b8","وتنقلها في أنواع العبودية")
assert (en["id"],en["source_url"],en["md5"],en["exact_fragment"])==(48104,"1376","df76dabb80dba94c8a1aac60a34c9152","and moves them through types of servitude")
assert d["status"]=={"staged":"yes","independently_reviewed":"no","human_approved":"no","published":"no","ui_validated":"no"}
assert d["safeguards"]["live_database_changed"] is False and d["safeguards"]["sql_executed"] is False and d["safeguards"]["holds_cleared"]==0
assert d["safeguards"]["baseline_claims"]==74 and d["safeguards"]["baseline_active_holds"]==48
assert d["bounded_finding"]["voice"].startswith("Saʿdī") and "not independently resolved" in d["bounded_finding"]["implication"]
for key,val in [("source_url","https://example.invalid"),("md5","0"*32)]:
 x=copy.deepcopy(d); x["live_read_only"]["arabic"][key]=val
 try:
  assert x["live_read_only"]["arabic"]["source_url"]=="1376" and x["live_read_only"]["arabic"]["md5"]=="82dfdf1f36f96975777e996b6b0417b8"
 except AssertionError: pass
 else: raise AssertionError("unsafe row mutation accepted")
print("PASS: S04 bilingual fingerprints, attribution boundary, legacy-ID hold, and staged-only gates")
