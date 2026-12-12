#!/usr/bin/env python3
"""Validate route-boundary witness alignment without inferring live-row provenance."""
import json, sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "ibn-kathir-108-i02-r10-dar-tayyiba-qul-live-text-alignment-2026-12-11"
assert d["preflight"]["baseline_source_claims"] == 74 and d["preflight"]["active_holds"] == 48
assert d["preflight"]["ibn_kathir_active_holds"] == 8 and d["preflight"]["ibn_kathir_resolved_holds"] == 0
assert d["preflight"]["main_sha"] == "09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert d["preflight"]["pr470"]["merged_externally"] is True
assert d["preflight"]["pr470"]["live_qurtubi_english_correction_applied"] is False
assert "Dar Tayyiba" in d["source_anchors"][0]["locator"] and "QUL digital library" in d["source_anchors"][0]["locator"]
assert "line 76" in d["source_anchors"][1]["locator"] and "line 77" in d["source_anchors"][1]["locator"]
assert d["live_readback"]["route_markers"] == {
    "ibn_jarir_route_marker_present": True,
    "second_israel_statement_present": True,
    "following_ibn_humayd_report_present": True,
}
assert d["live_readback"]["rows"][0]["id"] == 48457
assert d["live_readback"]["rows"][0]["source_url"] is None
assert d["live_readback"]["rows"][0]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert d["live_readback"]["accuracy_analysis_rows_sura108"] == 0
assert "exact QUL or Dar Tayyiba edition" in d["finding"]["not_established"][0]
assert "authentication" in d["finding"]["not_established"][3]
assert d["action"]["holds_cleared"] == d["action"]["live_writes"] == 0
assert d["status"]["staged"] is True and d["status"]["reviewed"] is False
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert d["status"]["live_database_written"] is False and d["status"]["holds_cleared"] == 0
assert d["reviewer"]["independent_scholarly_review"] == "pending"
print("PASS: live R10 boundary aligns with the displayed QUL-attributed text; no edition provenance, authentication, publication, or hold clearance inferred.")
