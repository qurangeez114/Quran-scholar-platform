import json
from pathlib import Path

p = Path("data/tafsir/staging/ibn-kathir-108-i02-r10-dartayyiba-scan-visual-verification-2026-12-12.json")
d = json.loads(p.read_text(encoding="utf-8"))

assert d["checkpoint_id"] == "ibn-kathir-108-i02-r10-dartayyiba-scan-visual-verification-2026-12-12"
assert d["repository"]["latest_main_sha"] == "09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert d["pull_request"]["number"] == 540 and d["pull_request"]["state"] == "open_draft"
assert d["target"]["claim_id"] == "108-I02" and d["target"]["route_id"] == "108-I02-R10"
m = d["preflight"]["blocker_matrix"]
r = d["preflight"]["six_scholar_readiness"]
assert (m["claims"], m["active_holds"], m["resolved_holds"]) == (74, 48, 0)
assert m["publication_ready"] is False and m["chapter_complete"] is False
assert (r["baseline_total"], r["active_holds"], r["ibn_kathir_active_holds"], r["ibn_kathir_resolved_holds"]) == (74, 48, 8, 0)
scan = d["source_anchors"]["inspected_scan"]
assert (scan["pdf_page"], scan["printed_folio"], scan["image_inspected"]) == (500, 500, True)
assert "سورة الكوثر" in scan["visible_header"]
obs = d["visual_observation"]
assert obs["report_intro"] == "وقال ابن جرير"
assert "أبو كريب" in obs["route_span"] and "وكيع" in obs["route_span"]
assert "سفيان" in obs["route_span"] and "إسرائيل" in obs["route_span"]
assert obs["subsequent_reporter_boundary"] == "وقال إسرائيل"
assert "تفسير الطبري (30/209)" in obs["footnote_observation"]
assert "not assigned" in obs["footnote_observation"]
live = d["live_readback"]
assert live["arabic_row_id"] == 48457 and live["arabic_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert live["arabic_source_url"] is None
assert "حدثنا أبو كريب، حدثنا وكيع" in live["normalized_live_span"]
assert "وقال إسرائيل" in live["normalized_live_span"]
assert live["english_row_id"] == 11079 and live["english_md5"] == "5593d647a3c023779db6fe6b778325e5"
assert live["accuracy_analysis_rows_surah108"] == 0 and live["writes"] == 0
assert d["preflight"]["pr470"]["state"] == "merged"
assert d["preflight"]["pr470"]["qurtubi_108_1_correction_applied_live"] is False
assert d["review"]["independent_scholarly_review"] == "pending"
assert d["review"]["human_approval"] == "pending"
assert d["status"]["staged"] and not d["status"]["reviewed"]
assert not d["status"]["published"] and not d["status"]["ui_validated"]
assert not d["status"]["live_database_written"] and d["status"]["holds_cleared"] == 0
assert d["finding"]["not_established"]
print("PASS: scanned page 500 and bounded R10 wording verified; provenance/authentication and all holds remain unresolved.")
