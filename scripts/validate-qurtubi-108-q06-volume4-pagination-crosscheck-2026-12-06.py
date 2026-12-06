#!/usr/bin/env python3
import json
from pathlib import Path

p = Path(__file__).parent.parent / "data/tafsir/staging/qurtubi-108-q06-volume4-pagination-crosscheck-2026-12-06.json"
d = json.loads(p.read_text(encoding="utf-8"))
assert d["target"]["claim_id"] == "108-Q06"
assert d["preflight"]["chapter_blocker_matrix"]["claims"] == 74
assert d["preflight"]["chapter_blocker_matrix"]["active_holds"] == 48
assert d["preflight"]["chapter_blocker_matrix"]["cleared_holds"] == 0
assert d["finding"]["page_sequence_compatibility"].startswith("SUPPORTED")
assert d["finding"]["quranpedia_citation_mapped_to_nii_copy"] is False
assert d["finding"]["printed_page_image_inspected"] is False
assert d["finding"]["live_source_url_671_mapped"] is False
assert d["action"]["staged_only"] is True
assert d["action"]["live_rows_changed"] is False
assert d["action"]["sql_executed"] is False
assert d["action"]["holds_cleared"] == 0
assert d["action"]["independent_review"] == "pending"
assert d["action"]["human_approval"] == "pending"
assert d["action"]["published"] is False
assert d["action"]["ui_validated"] is False
assert d["action"]["deployed"] is False
assert len(d["unresolved_holds"]) == 8
print("PASS: Q06 page-sequence lead is bounded, unlinked edition remains unresolved, production and closure gates preserved")
