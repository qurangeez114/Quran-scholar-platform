#!/usr/bin/env python3
"""Guard the R10 Islamweb e-text locator from being promoted to print-source evidence."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "ibn-kathir-108-i02-r10-islamweb-page500-digital-witness-2026-12-11"
assert d["pull_request"]["number"] == 540 and d["pull_request"]["state"] == "open_draft"
assert d["preflight"]["baseline_source_claims"] == 74
assert d["preflight"]["active_holds"] == 48
assert d["preflight"]["ibn_kathir_active_holds"] == 8
assert d["preflight"]["ibn_kathir_resolved_holds"] == 0
assert d["preflight"]["pr470"]["database_correction_applied"] is False
assert len(d["source_anchors"]) == 3
islamweb = d["source_anchors"][0]
assert "Islamweb" in islamweb["witness"]
assert "1059" in islamweb["locator"] and "p.500 interval" in islamweb["supports"]
assert "does not identify the underlying print edition" in islamweb["supports"]
assert "print edition" in d["finding"]["not_established"][0] and "unidentified" in d["finding"]["not_established"][0]
assert d["action"]["holds_cleared"] == 0 and d["action"]["live_writes"] == 0
assert d["live_readback"]["access"] == "SELECT only"
assert d["live_readback"]["tafsir_entries"][0]["id"] == 48457
assert d["live_readback"]["tafsir_entries"][0]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert d["live_readback"]["tafsir_accuracy_analysis_rows_surah108"] == 0
assert d["reviewer"]["independent_scholarly_review"] == "pending"
assert d["reviewer"]["human_approval"] == "pending"
assert d["status"]["staged"] is True and d["status"]["reviewed"] is False
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert d["status"]["live_database_written"] is False and d["status"]["holds_cleared"] == 0
assert d["unresolved"]["route_authenticity"] == "not assessed"
print("PASS: Islamweb p.500 is recorded as an e-text locator only; edition/authenticity remain unresolved; 74/48 holds and SELECT-only live state preserved.")
