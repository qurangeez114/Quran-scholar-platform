#!/usr/bin/env python3
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["schema_version"] == "quranhikma-tafsir-source-fidelity-checkpoint-v1"
assert d["target"]["claim_id"] == "108-I02" and d["target"]["route_id"] == "108-I02-R10"
assert d["preflight"]["latest_main_sha"] == "09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
m=d["preflight"]["blocker_matrix"]
assert (m["claim_count"],m["active_holds"],m["resolved_holds"]) == (74,48,0)
assert d["preflight"]["ibn_kathir_holds"] == {"active":8,"resolved":0}
assert "Maymuniyya Press, Egypt 1321 AH" in d["source_anchors"][0]["observed"][0]
assert "204 pages" in d["source_anchors"][0]["observed"][0]
assert "298 pages" in d["source_anchors"][1]["observed"][0]
assert "Distinct scan record" in d["source_anchors"][0]["scope"]
assert "pagination is not interchangeable" in d["unresolved_holds"][0]
assert d["action"]["database_sql_executed"] is False and d["action"]["production_rows_changed"] is False and d["action"]["hold_cleared"] is False
assert d["live_read_only"]["select_only"] is True and d["live_read_only"]["writes"] is False
assert d["live_read_only"]["surah108_accuracy_rows"] == 0
assert d["live_read_only"]["rows"][0]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert d["status"]["independent_scholarly_review"] == "pending" and d["status"]["human_approval"] == "pending"
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
print("PASS: distinct Tabari vol.30 scan records kept separate; page mapping, source provenance and 74/48 holds remain unresolved.")
