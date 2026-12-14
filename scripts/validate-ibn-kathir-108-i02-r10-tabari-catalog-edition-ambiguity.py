#!/usr/bin/env python3
"""Validate edition ambiguity evidence for the Ibn Kathir R10 source locator."""
import json, sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert (d["surah"],d["verse"],d["claim_id"],d["route_id"]) == (108,1,"108-I02","108-I02-R10")
assert d["preflight"]["latest_main"] == "09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert d["preflight"]["source_claims"] == 74
assert (d["preflight"]["chapter_active_holds"],d["preflight"]["chapter_resolved_holds"]) == (48,0)
assert (d["preflight"]["ibn_kathir_active_holds"],d["preflight"]["ibn_kathir_resolved_holds"]) == (8,0)
assert d["preflight"]["pr540"]["state"] == "open" and d["preflight"]["pr540"]["draft"] is True
assert d["preflight"]["pr540"]["merged"] is False
assert d["preflight"]["pr470"]["merged"] is True and d["preflight"]["pr470"]["correction_applied"] is False
assert d["live_read_only"]["project_id"] == "ylosytbxpzxzwfzjpaej"
rows={r["id"]:r for r in d["live_read_only"]["rows"]}
assert rows[48457]["source_url"] is None and rows[48457]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert rows[11079]["source_url"] == "774" and rows[11079]["content_md5"] == "5593d647a3c023779db6fe6b778325e5"
assert rows[38030]["source_url"] == "671" and rows[38030]["content_md5"] == "a2ed72b9348cbf3c4fbcfff5e7567bb7"
assert d["live_read_only"]["tafsir_accuracy_analysis_sura108_rows"] == 0
assert d["live_read_only"]["queries_select_only"] is True and d["live_read_only"]["writes_performed"] is False
assert "prevents assigning a unique printing" in d["source_review"]["conclusion"]
assert len(d["source_review"]["catalog_crosscheck"]) == 3
assert d["bounded_action"]["claim_count_effect"] == 0 and d["bounded_action"]["holds_cleared"] == 0
assert d["bounded_action"]["production_mutations"] is False
assert d["approval_and_publication"]["independent_reviewer"] == "pending"
assert d["approval_and_publication"]["human_approval"] == "pending"
assert d["approval_and_publication"]["published"] is False
assert d["approval_and_publication"]["ui_validation"] == "not performed"
print("PASS: ISBN cross-catalog ambiguity documented; edition and p.717 remain unverified; live-read-only and 74/48 holds preserved.")
