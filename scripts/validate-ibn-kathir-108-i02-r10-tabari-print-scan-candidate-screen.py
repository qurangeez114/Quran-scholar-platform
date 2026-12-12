import json,sys
d=json.load(open(sys.argv[1],encoding="utf-8"))
assert d["checkpoint_id"]=="ibn-kathir-108-i02-r10-tabari-print-scan-candidate-screen-2026-12-10"
assert d["pull_request"]["number"]==540 and d["pull_request"]["state"]=="open_draft"
assert d["preflight"]["claims"]==74 and d["preflight"]["active_holds"]==48
assert d["preflight"]["ibn_kathir_active_holds"]==8 and d["preflight"]["ibn_kathir_resolved_holds"]==0
assert len(d["candidate_checks"])==4
assert d["result"]["exact_physical_scan"]=="not_verified_or_visually_inspected"
assert "No conclusion is made that a physical scan does not exist" in d["result"]["interpretation"]
assert d["live_readback"]["method"]=="SELECT only"
assert d["live_readback"]["ibn_kathir_arabic_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert d["live_readback"]["ibn_kathir_english_md5"]=="5593d647a3c023779db6fe6b778325e5"
assert d["live_readback"]["qurtubi_old_phrase_position_1based"]==31
assert d["live_readback"]["qurtubi_proposed_phrase_position_1based"]==0
assert d["status"]["holds_cleared"]==0 and not d["status"]["published"] and not d["status"]["ui_validated"] and not d["status"]["live_database_written"]
print("PASS: R10 scan-candidate edition boundaries, live anchors, 74/48 baseline, and pending review gates.")
