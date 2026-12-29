#!/usr/bin/env python3
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["schema_version"] == "quranhikma-tafsir-source-fidelity-checkpoint-v1"
assert d["target"]["claim_id"] == "108-I02"
assert d["target"]["route_id"] == "108-I02-R10"
assert d["preflight"]["latest_main_sha"] == "09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
m = d["preflight"]["blocker_matrix"]
assert (m["claim_count"], m["active_holds"], m["resolved_holds"]) == (74, 48, 0)
r = d["preflight"]["closure_readiness"]
assert r["complete_scholars"] == 0 and r["publication_ready"] is False and r["advance_to_surah_107"] is False
assert d["preflight"]["ibn_kathir_holds"] == {"active": 8, "resolved": 0}
assert d["correction"]["supersedes_prior_checkpoint"].endswith("tabari-bulaq-page-sequence-2026-12-09.json")
assert "closes al-Kawthar" in d["correction"]["superseded_statement"]
assert "closes al-Takathur and introduces al-Asr" in d["correction"]["corrected_statement"]
assert d["source_anchors"][0]["locator"] == "PDF viewer page 190/239; printed folio 187"
assert "آخر تفسير سورة التكاثر" in d["source_anchors"][0]["direct_visual_observation"][0]
assert "تفسير سورة العصر" in d["source_anchors"][0]["direct_visual_observation"][1]
assert d["source_claim_status"].startswith("unresolved")
assert d["live_read_only"]["surah108_accuracy_rows"] == 0
assert d["live_read_only"]["select_only"] is True and d["live_read_only"]["writes"] is False
assert d["action"]["database_sql_executed"] is False
assert d["action"]["production_rows_changed"] is False and d["action"]["hold_cleared"] is False
assert d["status"]["staging"] == "staged"
assert d["status"]["independent_scholarly_review"] == "pending"
assert d["status"]["human_approval"] == "pending"
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
print("PASS: p.187 al-Takathur/al-Asr correction staged; R10 remains unresolved; 74/48 and live/no-write gates intact.")
