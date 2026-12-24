#!/usr/bin/env python3
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["schema_version"] == "quranhikma-tafsir-source-fidelity-checkpoint-v1"
assert d["target"]["claim_id"] == "108-I02" and d["target"]["route_id"] == "108-I02-R10"
assert d["preflight"]["latest_main_sha"] == "09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
m = d["preflight"]["blocker_matrix"]
assert (m["claim_count"], m["active_holds"], m["resolved_holds"]) == (74, 48, 0)
r = d["preflight"]["closure_readiness"]
assert r["complete_scholars"] == 0 and r["publication_ready"] is False and r["advance_to_surah_107"] is False
assert d["preflight"]["ibn_kathir_holds"] == {"active": 8, "resolved": 0}
assert d["source_anchors"][0]["locator"] == "PDF viewer p.179; OCR/text extraction, not a new direct image inspection"
assert "تفسير سورة الكوثر" in d["source_anchors"][0]["observed_text_anchors"][0]
assert "Candidate page lead only" in d["source_anchors"][0]["evidentiary_scope"]
assert "not identified as the edition behind" in d["source_anchors"][0]["evidentiary_scope"]
assert d["action"] == {"kind":"ocr_locator_lead_recorded","database_sql_executed":False,"production_rows_changed":False,"hold_cleared":False}
assert d["live_read_only"]["select_only"] is True and d["live_read_only"]["writes"] is False
assert d["live_read_only"]["surah108_accuracy_rows"] == 0
assert d["live_read_only"]["rows"][0]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert d["status"]["staging"] == "staged" and d["status"]["independent_scholarly_review"] == "pending"
assert d["status"]["human_approval"] == "pending" and d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert len(d["unresolved_holds"]) == 3
print("PASS: Bulaq PDF p.179 recorded as OCR-only candidate; exact R10 locator, provenance, and all 74/48 plus live no-write gates remain held.")
