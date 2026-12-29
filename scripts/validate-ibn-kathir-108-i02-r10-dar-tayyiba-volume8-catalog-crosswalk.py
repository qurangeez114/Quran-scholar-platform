#!/usr/bin/env python3
"""Guard distinct Dar Tayyiba catalog years against false print-edition reconciliation."""
import json, sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="ibn-kathir-108-i02-r10-dar-tayyiba-volume8-catalog-crosswalk-2026-12-11"
assert d["preflight"]["baseline_source_claims"]==74 and d["preflight"]["active_holds"]==48
assert d["preflight"]["ibn_kathir_active_holds"]==8 and d["preflight"]["ibn_kathir_resolved_holds"]==0
assert d["preflight"]["main_sha"]=="09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert d["preflight"]["pr470"]["merged_externally"] is True and d["preflight"]["pr470"]["live_qurtubi_english_correction_applied"] is False
assert "1420/1999" in d["source_anchors"][1]["locator"] and "copy no.2" in d["source_anchors"][1]["locator"]
assert "1422 AH / 2002 CE" in d["source_anchors"][0]["locator"] and "edition number shown as ---" in d["source_anchors"][0]["locator"]
assert "exact identity is not established" in d["source_anchors"][1]["supports"]
assert "inaccessible-resource error" in d["source_anchors"][2]["locator"]
assert "1422/2002 electronic text" in d["finding"]["not_established"][0]
assert d["live_readback"]["access"]=="SELECT only" and d["live_readback"]["writes"]==0
assert d["live_readback"]["rows"][0]["id"]==48457 and d["live_readback"]["rows"][0]["source_url"] is None
assert d["live_readback"]["rows"][0]["content_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert d["live_readback"]["accuracy_analysis_rows_sura108"]==0
assert d["status"]["staged"] is True and d["status"]["reviewed"] is False
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert d["status"]["holds_cleared"]==0 and d["action"]["holds_cleared"]==0
assert d["reviewer"]["independent_scholarly_review"]=="pending"
print("PASS: 1420/1999 and 1422/2002 catalog records remain unreconciled; no scan or live-row attribution inferred; holds preserved.")
