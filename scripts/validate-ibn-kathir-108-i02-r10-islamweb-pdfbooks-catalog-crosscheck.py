#!/usr/bin/env python3
"""Prevent a catalog-screen observation from being promoted to print provenance."""
import json, sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="ibn-kathir-108-i02-r10-islamweb-pdfbooks-catalog-crosscheck-2026-12-12"
assert d["preflight"]["baseline_source_claims"]==74 and d["preflight"]["active_holds"]==48
assert d["preflight"]["ibn_kathir_active_holds"]==8 and d["preflight"]["ibn_kathir_resolved_holds"]==0
assert d["preflight"]["pr470"]["state"]=="merged"
assert d["preflight"]["pr470"]["live_qurtubi_correction_applied"] is False
assert len(d["source_anchors"])==4
assert "five visible" in d["source_anchors"][0]["locator"]
assert "does not establish that Islamweb has no PDF" in d["source_anchors"][0]["supports"]
assert "1422/2002" in d["source_anchors"][1]["supports"]
assert "1420/1999" in d["source_anchors"][3]["supports"]
assert "same printing" in d["finding"]["not_established"][1]
assert "live Ibn Kathir Arabic row 48457" in d["finding"]["not_established"][2]
assert d["action"]["holds_cleared"]==0 and d["action"]["live_writes"]==0
assert d["live_readback"]["access"]=="SELECT only"
assert d["live_readback"]["entries"][0]["id"]==48457
assert d["live_readback"]["entries"][0]["content_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert d["live_readback"]["entries"][1]["id"]==11079
assert d["live_readback"]["accuracy_analysis_rows_sura108"]==0
assert d["reviewer"]["independent_scholarly_review"]=="pending"
assert d["reviewer"]["human_approval"]=="pending"
assert d["status"]["staged"] is True and d["status"]["reviewed"] is False
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert d["status"]["live_database_written"] is False and d["status"]["holds_cleared"]==0
assert d["unresolved"]["active_holds"]==48 and d["unresolved"]["ibn_kathir_active_holds"]==8
assert d["unresolved"]["ibn_kathir_resolved_holds"]==0
assert "retain live-row source provenance as unresolved" in d["next_bounded_step"]
print("PASS: catalog index non-result and separate edition dates remain scoped; no holds, publication or live write were claimed.")
