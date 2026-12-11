#!/usr/bin/env python3
import json
from pathlib import Path
p = Path(__file__).parent.parent / "data/tafsir/staging/qurtubi-108-q06-locator-pagination-nonuniqueness-2026-12-06.json"
d = json.loads(p.read_text(encoding="utf-8"))
assert d["target"]["claim_id"] == "108-Q06"
assert d["preflight"]["closure_matrix"]["claims"] == 74
assert d["preflight"]["closure_matrix"]["active_holds"] == 48
assert d["preflight"]["closure_matrix"]["resolved_holds"] == 0
assert d["finding"]["edition_identity_from_locator_alone"] == "unresolved_non_unique"
assert d["finding"]["nii_copy_inspected"] is False
assert d["finding"]["printed_page_image_inspected"] is False
assert d["finding"]["live_source_url_671_mapped"] is False
assert d["action"]["live_rows_changed"] is False
assert d["action"]["sql_executed"] is False
assert d["action"]["holds_cleared"] == 0
assert d["action"]["published"] is False
assert d["action"]["ui_validated"] is False
assert d["action"]["deployed"] is False
assert len(d["source_anchors"]) == 4
print("PASS: page citation is non-unique across cataloged witnesses; no edition, live write, or hold clearance inferred")
