import json,sys
d=json.load(open(sys.argv[1],encoding="utf-8"))
assert d["checkpoint_id"]=="ibn-kathir-108-i02-r05-waqfeya-scan-access-lead-2026-12-06"
e=d["edition_record"]
assert (e["editor"],e["publisher"],e["edition"],e["publication"],e["volume"],e["file_size_mb"])==("Sami ibn Muhammad al-Salama","Dar Taybah",2,"1420 AH / 1999 CE",8,115)
assert e["archive_accession"]=="FP43005" and e["volume_pdf"].endswith("/FP43005/tqa8.pdf")
r=d["live_read_only"]["row"]
assert (r["id"],r["source_url"],r["md5"])==(48457,None,"56aa011d81a20c7c3a557d76a6305007")
assert d["retrieval"]["target_print_page"]==499 and "no visual scan inspection" in d["retrieval"]["result"]
assert d["status"]=={"staged":True,"independent_review":False,"human_approval":False,"published":False,"ui_validated":False}
assert d["safeguards"]["holds_cleared"]==0 and d["safeguards"]["baseline_claims"]==74 and d["safeguards"]["baseline_active_holds"]==48
assert d["safeguards"]["live_database_changed"] is False and d["safeguards"]["sql_executed"] is False
print("PASS: edition metadata, archive locator, no-scan-claim boundary, live fingerprint, and hold gates")
