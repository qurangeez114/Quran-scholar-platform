import json
from pathlib import Path
d=json.loads(Path("data/tafsir/staging/ibn-kathir-108-i02-r10-dartayyiba-scan-access-crosswalk-2026-12-12.json").read_text())
assert d["preflight"]["claims"]==74 and d["preflight"]["active_holds"]==48
assert d["preflight"]["ibn_kathir_active_holds"]==8 and d["preflight"]["ibn_kathir_resolved_holds"]==0
assert d["source_anchors"]["waqfeya"]["scan_url"] != d["source_anchors"]["maktabana"]["scan_url"]
assert "no image/page inspected" in d["source_anchors"]["waqfeya"]["access_result"]
assert "no image/page inspected" in d["source_anchors"]["maktabana"]["access_result"]
assert d["live_readback"]["arabic_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert d["live_readback"]["accuracy_analysis_rows_sura108"]==0
assert d["live_readback"]["writes"]==d["live_readback"]["holds_cleared"]==0
assert not d["status"]["published"] and not d["status"]["ui_validated"]
print("PASS: scan leads kept separate; failed access is not represented as visual verification.")
