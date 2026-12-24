import json,sys
d=json.load(open(sys.argv[1],encoding="utf-8"))
assert d["checkpoint_id"]=="ibn-kathir-108-i02-r10-tabari-visible-text-recheck-2026-12-10"
assert d["chapter_baseline"]["source_claims"]==74 and d["chapter_baseline"]["active_holds"]==48
assert d["chapter_baseline"]["holds_cleared_by_this_checkpoint"]==0
assert d["target"]["claim_id"]=="108-I02" and d["target"]["route_id"]=="108-I02-R10"
assert d["repository"]["pull_request"]==540 and d["repository"]["pull_request_state"]=="open_draft"
live=d["live_readback"]
assert live["access"]=="SELECT only"
assert live["ibn_kathir_arabic_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert live["ibn_kathir_english_md5"]=="5593d647a3c023779db6fe6b778325e5"
assert live["full_R10_route_in_abridged_english"]=="not present"
assert live["old_Mujahid_phrase_position_1based"]==31 and live["proposed_Muqatil_phrase_position_1based"]==0
assert d["comparison"]["physical_scan_inspected"] is False and d["comparison"]["authentication_assessed"] is False
assert d["status"]["independent_scholarly_review"]=="pending" and d["status"]["human_approval"]=="pending"
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False and d["status"]["live_database_written"] is False
assert len(d["source_anchors"])==3 and len(d["unresolved"])==4
print("PASS: R10 displayed-text comparison, source/edition limits, unchanged live hashes, 74/48 baseline, and pending review gates.")
