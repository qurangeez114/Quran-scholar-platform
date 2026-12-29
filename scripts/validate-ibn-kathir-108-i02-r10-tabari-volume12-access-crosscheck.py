#!/usr/bin/env python3
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert (d["surah"],d["verse"],d["claim_id"],d["route_id"])==(108,1,"108-I02","108-I02-R10")
assert d["preflight"]["main_sha"]=="09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert d["preflight"]["matrix"]=={"sha":"c867554bad096b2c3c66cd4d55266ef58929f42d","claims":74,"active_holds":48,"resolved":0}
assert d["preflight"]["readiness"]["publication_ready"] is False and d["preflight"]["readiness"]["advance_to_107"] is False
assert d["preflight"]["ibn_kathir_holds"]=={"active":8,"resolved":0}
assert d["preflight"]["open_drafts"][0]["number"]==540 and d["preflight"]["open_drafts"][0]["draft"] is True
assert d["preflight"]["open_drafts"][1]["number"]==541
assert d["preflight"]["pr470"]["merged"] is True and d["preflight"]["pr470"]["correction_applied"] is False
assert "2745128477" in d["source_review"]["google_books"]["metadata"] and "no page preview" in d["source_review"]["google_books"]["access_result"]
assert "vol.12 covers" in d["source_review"]["cinii"]["metadata"]
assert "inaccessible" in d["source_review"]["uae_catalog_lead"]["detail_access"]
assert "does not map exact live R10" in d["source_review"]["prior_scholarly_range"]["finding"]
assert "neither supplies an inspected printed p.717" in d["source_review"]["inference_boundary"]
rows={x["id"]:x for x in d["live_read_only"]["rows"]}
assert rows[48457]["md5"]=="56aa011d81a20c7c3a557d76a6305007" and rows[48457]["source_url"] is None
assert rows[11079]["md5"]=="5593d647a3c023779db6fe6b778325e5" and rows[11079]["source_url"]=="774"
assert rows[38030]["md5"]=="a2ed72b9348cbf3c4fbcfff5e7567bb7" and rows[38030]["source_url"]=="671"
assert d["live_read_only"]["accuracy_rows_sura108"]==0 and d["live_read_only"]["writes"] is False
assert d["bounded_action"]["claim_count_effect"]==0 and d["bounded_action"]["holds_cleared"]==0 and d["bounded_action"]["production_mutations"] is False
assert d["published"] is False and d["ui_validated"] is False and d["human_approval"]=="pending"
print("PASS: vol.12 bibliographic crosswalk and physical access lead staged; scan/page and R10 mapping unresolved; holds and live boundary retained.")
