#!/usr/bin/env python3
"""Validate the 2026-12-14 R10 read-only source/live boundary checkpoint."""
import json, sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert (d["surah"],d["verse"],d["claim_id"],d["route_id"]) == (108,1,"108-I02","108-I02-R10")
p=d["preflight"]
assert (p["total_source_claims"],p["chapter_active_holds"],p["chapter_resolved_holds"]) == (74,48,0)
assert (p["ibn_kathir_active_holds"],p["ibn_kathir_resolved_holds"]) == (8,0)
assert p["pr470"]["state"] == "closed" and p["pr470"]["merged"] is True
assert p["pr470"]["correction_applied"] is False
rows={r["id"]:r for r in d["live_read_only"]["rows"]}
assert rows[48457]["source_url"] is None and rows[48457]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert rows[11079]["source_url"] == "774" and rows[11079]["content_md5"] == "5593d647a3c023779db6fe6b778325e5"
assert rows[38030]["source_url"] == "671" and rows[38030]["mujahid_position"] == 82
assert d["live_read_only"]["tafsir_accuracy_analysis_sura108_rows"] == 0
assert d["bounded_action"]["holds_cleared"] == 0
assert d["bounded_action"]["production_rows_changed"] is False
assert d["approval_and_publication"]["published"] is False
assert d["approval_and_publication"]["ui_validation"] == "not performed"
assert "do not establish route authenticity" in d["source_review"]["voice_boundary"]
w=d["source_review"]["first_edition_digital_witness"]
assert w["locator"].startswith("page lines 49-50")
assert "based on the Bulaq 1323 printing" in w["bibliographic_label"]
assert "Separate digital witness" in w["relation_to_bulaq_1329_scan"]
assert "does not locate or authenticate" in w["relation_to_bulaq_1329_scan"]
a=d["source_review"]["bulaq_1329_scan_access_attempt"]
assert "239-page PDF" in a["metadata_observation"]
assert "No printed page assigned" in a["locator_decision"]
assert "screenshot viewer" in a["outcome"]
assert "print behind live Arabic row" in d["source_review"]["edition_limit"]
print("PASS: R10 source/live boundary retained; 74 claims, 48 holds, no live writes.")
