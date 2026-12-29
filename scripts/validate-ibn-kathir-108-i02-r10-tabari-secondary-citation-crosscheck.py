#!/usr/bin/env python3
import json, sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert (d["surah"],d["verse"],d["claim_id"],d["route_id"]) == (108,1,"108-I02","108-I02-R10")
assert d["preflight"]["latest_main_sha"] == "09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert d["preflight"]["matrix"]["claims"] == 74 and d["preflight"]["matrix"]["active_holds"] == 48
assert d["preflight"]["matrix"]["resolved_holds"] == 0 and d["preflight"]["ibn_kathir_holds"] == {"active":8,"resolved":0}
assert d["preflight"]["open_draft_prs"][0]["number"] == 540 and d["preflight"]["open_draft_prs"][0]["draft"] is True
assert d["preflight"]["open_draft_prs"][1]["number"] == 541 and d["preflight"]["open_draft_prs"][1]["draft"] is True
assert d["preflight"]["pr470"]["merged"] is True and d["preflight"]["pr470"]["correction_applied"] is False
assert d["preflight"]["six_scholar_readiness"]["publication_ready"] is False
assert d["preflight"]["six_scholar_readiness"]["advance_to_surah_107"] is False
assert d["source_review"]["scholarly_study"]["evidence_class"].startswith("secondary-study")
assert "716-721" in d["source_review"]["scholarly_study"]["finding"]
assert "38163" in d["source_review"]["scholarly_study"]["finding"]
assert "does not itself map" in d["source_review"]["scholarly_study"]["bibliographic_note"]
assert "volume 13 is the hadith index" in d["source_review"]["catalog"]["finding"]
assert "no exact imprint page or p.717 scan was inspected" in d["source_review"]["catalog"]["inference_boundary"]
assert "does not identify" in d["source_review"]["exact_route_status"]
rows={r["id"]:r for r in d["live_read_only"]["rows"]}
assert rows[48457]["content_md5"]=="56aa011d81a20c7c3a557d76a6305007" and rows[48457]["source_url"] is None
assert rows[11079]["content_md5"]=="5593d647a3c023779db6fe6b778325e5" and rows[11079]["source_url"]=="774"
assert rows[38030]["content_md5"]=="a2ed72b9348cbf3c4fbcfff5e7567bb7" and rows[38030]["source_url"]=="671"
assert d["live_read_only"]["surah108_tafsir_accuracy_analysis_rows"]==0 and d["live_read_only"]["writes"] is False
assert d["bounded_action"]["claim_count_effect"]==0 and d["bounded_action"]["holds_cleared"]==0 and d["bounded_action"]["production_mutations"] is False
assert d["approval_and_publication"]["reviewer"]=="pending" and d["approval_and_publication"]["human_approval"]=="pending"
assert d["approval_and_publication"]["published"] is False and d["approval_and_publication"]["ui_validation"]=="not performed"
assert d["status"]=="staged_secondary_bibliography_narrows_candidate_page_range_exact_route_locator_unverified"
print("PASS: secondary citation narrows Tabari vol.12 page span; exact R10/page scan stays unverified; 74/48 holds and no-write boundary retained.")
