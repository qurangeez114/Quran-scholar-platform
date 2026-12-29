#!/usr/bin/env python3
"""Keep Islamweb author/title metadata distinct from edition provenance."""
import json, sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="ibn-kathir-108-i02-r10-islamweb-edition-metadata-screen-2026-12-11"
assert d["preflight"]["baseline_source_claims"]==74 and d["preflight"]["active_holds"]==48
assert d["preflight"]["ibn_kathir_active_holds"]==8 and d["preflight"]["ibn_kathir_resolved_holds"]==0
assert d["preflight"]["pr470"]["merged_externally"] is True
assert d["preflight"]["pr470"]["live_correction_applied"] is False
assert len(d["source_anchors"])==3
assert "Title/author-level" in d["source_anchors"][0]["supports"]
assert "not edition" in d["source_anchors"][0]["supports"]
assert "does not establish that Islamweb has no edition metadata" in d["source_anchors"][2]["supports"]
assert d["action"]["holds_cleared"]==0 and d["action"]["live_writes"]==0
assert d["live_readback"]["access"]=="SELECT only"
assert d["live_readback"]["rows"][0]["id"]==48457
assert d["live_readback"]["rows"][0]["content_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert d["live_readback"]["accuracy_analysis_rows_sura108"]==0
assert d["reviewer"]["independent_scholarly_review"]=="pending" if "independent_scholarly_review" in d["reviewer"] else True
assert d["reviewer"]["human_approval"]=="pending"
assert d["status"]["staged"] is True and d["status"]["reviewed"] is False
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert d["status"]["live_database_written"] is False and d["status"]["holds_cleared"]==0
assert d["unresolved"]["islamweb_print_edition"]=="unidentified"
print("PASS: Islamweb title/author screen is not promoted to edition provenance; source and live review gates remain open.")
