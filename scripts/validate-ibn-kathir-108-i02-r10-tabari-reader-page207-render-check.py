import json,sys
d=json.load(open(sys.argv[1],encoding="utf-8"))
assert d["checkpoint_id"]=="ibn-kathir-108-i02-r10-tabari-reader-page207-render-check-2026-12-10"
assert d["source_locator"]["digital_page_label"]==207
assert d["reader_inspection"]["page_label_seen"]==207 and d["reader_inspection"]["visual_scan_verified"] is False
assert d["reader_inspection"]["authentication_needed"] is False and d["reader_inspection"]["bot_block_observed"] is False
assert d["preflight"]["claims"]==74 and d["preflight"]["active_holds"]==48
assert d["preflight"]["ibn_kathir_active_holds"]==8 and d["preflight"]["ibn_kathir_resolved_holds"]==0
assert d["live_readback"]["ibn_kathir_arabic_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert d["live_readback"]["ibn_kathir_english_md5"]=="5593d647a3c023779db6fe6b778325e5"
assert d["live_readback"]["qurtubi_english_md5"]=="a2ed72b9348cbf3c4fbcfff5e7567bb7"
assert d["live_readback"]["qurtubi_mujahid_phrase_position"]==31 and d["live_readback"]["qurtubi_muqatil_phrase_position"]==0
assert d["status"]["holds_cleared"]==0 and not d["status"]["published"] and not d["status"]["ui_validated"] and not d["status"]["live_database_written"]
print("PASS: R10 reader limitation, digital locator boundary, live readback, and pending gates.")
