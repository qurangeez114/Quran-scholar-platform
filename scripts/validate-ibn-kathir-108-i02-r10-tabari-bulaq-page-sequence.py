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
obs = d["source_scope"]["scan_observations"]
assert [(x["pdf_page"], x["printed_page"]) for x in obs] == [(188, 185), (189, 186), (190, 187)]
assert "closes Tafsir Surat al-Kawthar" in obs[2]["visible_observation"]
assert all(x["route_text_identified"] is False for x in obs)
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
assert "candidate only" in d["unresolved"][0]
assert d["next_bounded_step"].startswith("Read the exact R10 branch text")
print("PASS: Bulaq folio window and separate 1321 scan recorded; R10 locator remains unverified; 74/48 holds preserved.")
