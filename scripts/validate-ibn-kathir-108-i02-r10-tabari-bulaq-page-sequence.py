#!/usr/bin/env python3
"""Validate the bounded Bulaq scan page-sequence checkpoint."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert (d["surah"], d["verse"], d["claim_id"], d["route_id"]) == (108, 1, "108-I02", "108-I02-R10")
p = d["preflight"]
assert p["latest_main"] == "b10046e7de34b9dc07362a9658e005834d680771"
assert p["blocker_matrix"]["claims"] == 74 and p["blocker_matrix"]["active_holds"] == 48
assert p["six_scholar_readiness"]["chapter_complete"] is False
assert p["six_scholar_readiness"]["publication_ready"] is False
assert p["six_scholar_readiness"]["ibn_kathir_active_holds"] == 8
assert p["six_scholar_readiness"]["ibn_kathir_resolved_holds"] == 0
assert p["pr470"] == {"state": "open", "draft": True, "merged": False, "correction_applied": False, "source_url_671": "legacy source identifier, not a URL"}
live = d["live_read_only"]
assert live["arabic_entry"]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert live["english_entry"]["content_md5"] == "5593d647a3c023779db6fe6b778325e5"
assert live["surah108_analysis_rows"] == 0
route_check = live["arabic_entry"]["route_presence_check"]
assert route_check["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert route_check["positions"] == {"وكيع": 0, "إسرائيل": 0, "أبي عبيدة": 0, "عائشة": 7420}
assert "does not rule out orthographic or paraphrastic equivalents" in route_check["interpretation"]
obs = d["source_scope"]["scan_observations"]
assert [(x["pdf_page"], x["printed_page"]) for x in obs] == [(188, 185), (189, 186), (190, 187)]
assert "closes Tafsir Surat al-Kawthar" in obs[2]["visible_observation"]
assert all(x["route_text_identified"] is False for x in obs)
scan_attempt = d["source_scope"]["direct_scan_attempt"]
assert (scan_attempt["pdf_page"], scan_attempt["printed_page"]) == (189, 186)
assert scan_attempt["route_text_verified_from_scan"] is False and scan_attempt["page_locator_confirmed"] is False
recheck = d["source_scope"]["search_recheck"]
assert recheck["route_text_verified_from_bulaq_scan"] is False and recheck["page_locator_confirmed"] is False
assert recheck["holds_cleared"] == 0
assert "239 PDF pages" in recheck["source_results"][0]["extent"]
assert "298 PDF pages" in recheck["source_results"][1]["extent"]
assert recheck["source_results"][0]["edition"] != recheck["source_results"][1]["edition"]
assert d["bounded_action"]["holds_cleared"] == 0
assert d["bounded_action"]["propositions_added"] == 0
assert d["bounded_action"]["translation_changed"] is False
assert d["bounded_action"]["authentication_assessed"] is False
assert d["published"] is False and d["ui_validated"] is False and d["database_written"] is False
assert any("candidate only" in x for x in d["unresolved"])
assert "Reconcile the R10 source-branch wording" in d["next_bounded_step"]
assert d["bounded_action"]["exact_live_route_strings_found"] == 0
assert any("current live Arabic row 48457" in x for x in d["unresolved"])
print("PASS: Bulaq p.186 candidate remains unverified; exact live route strings absent; 74/48 holds and staging-only status preserved.")
