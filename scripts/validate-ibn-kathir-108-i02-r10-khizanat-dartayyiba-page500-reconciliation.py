#!/usr/bin/env python3
"""Validate page-specific digital route alignment without assigning it to the live row."""
import json, sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "ibn-kathir-108-i02-r10-khizanat-dartayyiba-page500-reconciliation-2026-12-11"
assert d["preflight"]["baseline_source_claims"] == 74 and d["preflight"]["active_holds"] == 48
assert d["preflight"]["ibn_kathir_active_holds"] == 8 and d["preflight"]["ibn_kathir_resolved_holds"] == 0
assert d["preflight"]["main_sha"] == "09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert "2nd ed. 1420/1999" in d["source_anchors"][0]["locator"]
assert "page 500" in d["source_anchors"][1]["locator"] and "OpenITI" in d["source_anchors"][1]["supports"]
assert "Islamweb book 49 says 1422/2002" in d["finding"]["not_established"][2]
assert d["live_readback"]["route_markers"] == {
    "ibn_jarir_route_marker_present": True,
    "second_israel_statement_present": True,
    "next_report_boundary_present": True
}
assert d["live_readback"]["rows"][0]["id"] == 48457
assert d["live_readback"]["rows"][0]["source_url"] is None
assert d["live_readback"]["rows"][0]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert d["live_readback"]["accuracy_analysis_rows_sura108"] == 0
assert d["action"]["holds_cleared"] == d["action"]["live_writes"] == 0
assert d["status"]["staged"] is True and d["status"]["reviewed"] is False
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert d["status"]["live_database_written"] is False and d["status"]["holds_cleared"] == 0
print("PASS: 2nd ed. 1420/1999 digital p.500 boundary aligned; no physical scan or live-row provenance inferred.")
