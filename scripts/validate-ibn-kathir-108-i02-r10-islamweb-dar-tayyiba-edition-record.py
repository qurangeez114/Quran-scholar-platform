#!/usr/bin/env python3
"""Validate the Islamweb Dar Tayyiba catalog lead without claiming live-row provenance."""
import json, sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="ibn-kathir-108-i02-r10-islamweb-dar-tayyiba-edition-record-2026-12-11"
assert d["preflight"]["baseline_source_claims"]==74 and d["preflight"]["active_holds"]==48
assert d["preflight"]["ibn_kathir_active_holds"]==8 and d["preflight"]["ibn_kathir_resolved_holds"]==0
assert d["preflight"]["pr470"]["merged_externally"] is True
assert d["preflight"]["pr470"]["live_qurtubi_correction_applied"] is False
meta=d["source_anchors"][0]
assert "Dār Ṭayyiba" in meta["supports"] and "does not identify a numbered printing" in meta["supports"]
assert "1422 AH / 2002 CE" in meta["locator"] and "eight parts" in meta["locator"]
assert "source_url null" in d["source_anchors"][2]["locator"]
assert "do not assign it to the live row" in d["finding"]["scope_guard"]
assert d["live_readback"]["access"]=="SELECT only"
assert d["live_readback"]["rows"][0]["id"]==48457
assert d["live_readback"]["rows"][0]["source_url"] is None
assert d["live_readback"]["rows"][0]["content_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert d["live_readback"]["tafsir_accuracy_analysis_rows_sura108"]==0
assert d["live_readback"]["writes"]==0 and d["action"]["live_writes"]==0
assert d["preflight"]["active_holds"]==48 and d["action"]["holds_cleared"]==0
assert d["status"]["staged"] is True and d["status"]["reviewed"] is False
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert d["reviewer"]["independent_scholarly_review"]=="pending"
print("PASS: Dār Ṭayyiba is recorded as an Islamweb catalog lead only; no printed copy/live-row attribution inferred; 74/48 holds preserved.")
