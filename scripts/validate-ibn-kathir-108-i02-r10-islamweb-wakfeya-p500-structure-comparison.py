#!/usr/bin/env python3
"""Validate bounded cross-witness structure review without asserting provenance."""
import json, sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="ibn-kathir-108-i02-r10-islamweb-wakfeya-p500-structure-comparison-2026-12-12"
assert d["target"]["claim_id"]=="108-I02" and d["target"]["route_id"]=="108-I02-R10"
assert d["preflight"]["latest_main_verified"] is True
assert d["preflight"]["branch_head_verified"] is True
assert d["preflight"]["matrix"]["claims"]==74 and d["preflight"]["matrix"]["active_holds"]==48
assert d["preflight"]["closure_readiness"]["ibn_kathir_active_holds"]==8
assert d["preflight"]["closure_readiness"]["ibn_kathir_resolved_holds"]==0
assert d["preflight"]["pr470"]["state"]=="merged"
assert d["preflight"]["pr470"]["live_qurtubi_correction_applied"] is False
assert len(d["source_anchors"])==4
assert "electronic p.500" in d["source_anchors"][0]["locator"]
assert "PDF page 500/544" in d["source_anchors"][1]["locator"]
assert "1420/1999" in d["source_anchors"][2]["supports"]
assert "1422 AH/2002 CE" in d["source_anchors"][3]["locator"]
assert "do not establish that the e-text was transcribed from this scan" in d["comparison"]["result"]
assert "Page-500 locator agreement is not edition equivalence" in d["comparison"]["distinctions"][2]
assert d["comparison"]["live_row_exact_name_check"].startswith("SELECT-only")
assert "all false" in d["comparison"]["live_row_exact_name_check"]
assert d["comparison"]["not_established"][0].startswith("That Islamweb's electronic text derives")
assert d["action"]["holds_cleared"]==0 and d["action"]["live_writes"]==0
assert d["live_readback"]["access"]=="SELECT only"
assert len(d["live_readback"]["entries"])==4
assert d["live_readback"]["entries"][0]["id"]==48457
assert d["live_readback"]["entries"][0]["content_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert d["live_readback"]["entries"][0]["source_url"] is None
assert d["live_readback"]["row48457_exact_names"]=={"waki":False,"israil":False,"abu_ubayda":False}
assert d["live_readback"]["accuracy_analysis_rows_sura108"]==0
assert d["live_readback"]["writes"]==0
assert d["reviewer"]["independent_scholarly_review"]=="pending"
assert d["reviewer"]["human_approval"]=="pending"
assert d["status"]["staged"] is True and d["status"]["reviewed"] is False
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert d["status"]["live_database_written"] is False and d["status"]["holds_cleared"]==0
assert d["unresolved"]["active_holds"]==48
assert d["unresolved"]["ibn_kathir_active_holds"]==8
assert d["unresolved"]["ibn_kathir_resolved_holds"]==0
assert "keeping source lineage unresolved" in d["next_bounded_step"]
print("PASS: p.500 witnesses align structurally only; edition/row lineage, holds, and publication remain unresolved.")
