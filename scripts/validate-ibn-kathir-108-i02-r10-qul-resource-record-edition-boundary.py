#!/usr/bin/env python3
"""Guard QUL metadata against over-attributing the live Ibn Kathir row."""
import json, sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "ibn-kathir-108-i02-r10-qul-resource-record-edition-boundary-2026-12-11"
assert d["preflight"]["baseline_source_claims"] == 74 and d["preflight"]["active_holds"] == 48
assert d["preflight"]["ibn_kathir_active_holds"] == 8 and d["preflight"]["ibn_kathir_resolved_holds"] == 0
assert d["preflight"]["pr470"]["merged_externally"] is True
assert d["preflight"]["pr470"]["live_qurtubi_english_correction_applied"] is False
assert "does not expose a printed publisher/editor/edition/year" in d["source_anchors"][0]["supports"]
assert "secondary site-level attribution" in d["source_anchors"][1]["supports"]
assert d["live_readback"]["rows"][0]["id"] == 48457
assert d["live_readback"]["rows"][0]["source_url"] is None
assert d["live_readback"]["rows"][0]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert d["live_readback"]["accuracy_analysis_rows_sura108"] == 0
assert "byte-identical" in d["finding"]["not_established"][0]
assert d["action"]["holds_cleared"] == d["action"]["live_writes"] == 0
assert d["status"]["staged"] is True and d["status"]["reviewed"] is False
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert d["status"]["live_database_written"] is False and d["status"]["holds_cleared"] == 0
assert d["reviewer"]["independent_scholarly_review"] == "pending"
print("PASS: QUL metadata does not establish print edition or live-row provenance; hold and publication safeguards preserved.")
