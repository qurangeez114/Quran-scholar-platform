import json, pathlib, sys

d=json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["preflight"]["claims"]==74 and d["preflight"]["active_holds"]==48
assert d["preflight"]["resolved_holds"]==0 and d["preflight"]["publication_ready_rows"]==0
hist=d["history"]["source_research_file"]["commits"]
assert [x["sha"] for x in hist]==["8c700ac66f55e322b1b21569589c304e499f31d4","9d3083397835e7478de7b2ccaf47325e5eeaadcb"]
assert d["history"]["historical_audit_run"]["run_id"]==38292202096
assert d["database_provenance_checks"]["database_writes"]==0
assert d["database_provenance_checks"]["qh_external_sources_matching_saadi_or_1376"]==0
assert d["database_provenance_checks"]["source_references_matching_saadi_or_luwayhiq_or_risala"]==0
ar,en=d["live_read_only"]["rows"]
assert (ar["id"],ar["md5"],ar["source_url"])==(36287,"82dfdf1f36f96975777e996b6b0417b8","1376")
assert (en["id"],en["md5"],en["source_url"])==(48104,"df76dabb80dba94c8a1aac60a34c9152","1376")
assert d["assessment"]["holds_cleared"]==0
assert d["lifecycle"]["publication"]=="not published" and d["lifecycle"]["ui_validation"]=="not performed"
print("PASS: bounded Git history, database provenance limits, live fingerprints, and hold status")
