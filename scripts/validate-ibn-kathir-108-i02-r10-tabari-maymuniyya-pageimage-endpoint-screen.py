#!/usr/bin/env python3
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["schema_version"]=="quranhikma-tafsir-source-fidelity-checkpoint-v1"
assert d["target"]["claim_id"]=="108-I02" and d["target"]["route_id"]=="108-I02-R10"
assert d["preflight"]["latest_main_sha"]=="09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
m=d["preflight"]["blocker_matrix"]
assert (m["claim_count"],m["active_holds"],m["resolved_holds"])==(74,48,0)
assert d["preflight"]["closure_readiness"]["publication_ready"] is False
assert d["preflight"]["ibn_kathir_holds"]=={"active":8,"resolved":0}
assert "not accessible" in d["source_anchors"][1]["observed"][0]
assert "not accessible" in d["source_anchors"][2]["observed"][0]
assert "does not establish API failure outside the viewer" in d["source_anchors"][2]["scope"]
assert d["action"]=={"kind":"alternate_image_endpoint_screen","database_sql_executed":False,"production_rows_changed":False,"hold_cleared":False}
assert d["live_read_only"]["select_only"] is True and d["live_read_only"]["writes"] is False
assert d["live_read_only"]["surah108_accuracy_rows"]==0
assert d["live_read_only"]["rows"][0]["content_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert d["status"]["independent_scholarly_review"]=="pending" and d["status"]["human_approval"]=="pending"
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
print("PASS: alternate image endpoint access limits recorded without asserting source absence; 74/48 and live no-write status held.")
