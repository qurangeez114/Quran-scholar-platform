#!/usr/bin/env python3
"""Validate scan-access boundary for the Tabari 1999 third-edition candidate."""
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert (d["surah"],d["verse"],d["claim_id"],d["route_id"])==(108,1,"108-I02","108-I02-R10")
assert d["preflight"]["latest_main"]=="09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert d["preflight"]["claims"]==74 and d["preflight"]["active_holds"]==48 and d["preflight"]["resolved_holds"]==0
assert d["preflight"]["ibn_kathir_active_holds"]==8 and d["preflight"]["ibn_kathir_resolved_holds"]==0
assert d["preflight"]["pr540"]["state"]=="open" and d["preflight"]["pr540"]["draft"] is True and d["preflight"]["pr540"]["merged"] is False
assert d["preflight"]["pr470"]["merged"] is True and d["preflight"]["pr470"]["correction_applied"] is False
rows={x["id"]:x for x in d["live_read_only"]["tafsir_entries"]}
assert rows[48457]["source_url"] is None and rows[48457]["content_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert rows[11079]["source_url"]=="774" and rows[11079]["content_md5"]=="5593d647a3c023779db6fe6b778325e5"
assert rows[38030]["source_url"]=="671" and rows[38030]["content_md5"]=="a2ed72b9348cbf3c4fbcfff5e7567bb7"
assert d["live_read_only"]["tafsir_accuracy_analysis_sura108_rows"]==0 and d["live_read_only"]["writes_performed"] is False
assert "no attached scan" in d["source_review"]["scan_access_finding"]
assert "not transferable" in d["source_review"]["scan_access_finding"]
assert "not proven" in d["source_review"]["digital_access_limitation"]
assert d["bounded_action"]["claim_count_effect"]==0 and d["bounded_action"]["holds_cleared"]==0 and d["bounded_action"]["production_mutations"] is False
assert d["approval_and_publication"]["independent_reviewer"]=="pending"
assert d["approval_and_publication"]["human_approval"]=="pending"
assert d["approval_and_publication"]["published"] is False and d["approval_and_publication"]["ui_validation"]=="not performed"
print("PASS: scan-access limit recorded; Bulaq pagination not transferred; 74/48 holds and live-read-only boundary retained.")
