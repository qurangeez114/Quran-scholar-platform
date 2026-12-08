#!/usr/bin/env python3
"""Validate the bounded, non-mutating Tabari 108-T01 voice-boundary checkpoint."""
import json
import sys
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else "data/tafsir/staging/tabari-108-t01-anonymous-summary-boundary-2026-12-07.json")
data = json.loads(path.read_text(encoding="utf-8"))
pre = data["preflight"]
claim = data["claim"]

assert data["repository"] == "qurangeez114/Quran-scholar-platform"
assert data["separation_scope"].startswith("QuranHikma Tafsir only")
assert pre["main_sha"] == "b52f99190516c638da07898dfe1830ea94fdacbc"
assert pre["closure_baseline"] == {
    "matrix_date": "2026-11-11",
    "source_level_claims": 74,
    "active_holds": 48,
    "surah_108_complete": False,
}
assert pre["open_scope_check"]["pr_470"].startswith("open draft")
assert "no T01 checkpoint found" in pre["open_scope_check"]["pr_489"]
assert pre["open_scope_check"]["pr_501"].endswith("W05 only")
assert pre["open_scope_check"]["pr_502"].endswith("Q06 only")

assert claim["claim_id"] == "108-T01"
assert claim["surah_ayah"] == "108:1"
assert claim["live_entry"]["id"] == 5261
assert claim["live_entry"]["source_url_value"] == "310"
assert "legacy numeric identifier" in claim["live_entry"]["source_url_semantics"]
assert claim["live_entry"]["content_md5"] == "c7008e66655d6b5138a26da25e2744d3"
assert claim["staged_plan"]["originating_voice"] == "unresolved in the claim-level plan"
assert claim["staged_plan"]["english_coverage"] == "absent"
assert claim["primary_witness"]["url"] == "https://quran.ksu.edu.sa/tafseer/tabary/sura108-aya1.html"
assert "فقال بعضهم" in claim["primary_witness"]["anchors"]["anonymous_summary_line_24"]
assert "عندنا" not in claim["primary_witness"]["anchors"]["own_preference_lines_64_65"]
assert claim["source_voice"]["summary_voice"] == "anonymous reported interpretation (قال بعضهم)"
assert claim["source_voice"]["claim_level_route_action"] == "none"
assert claim["status"]["independent_review"] == "pending"
assert claim["status"]["published"] is False
assert claim["status"]["live_database_changed"] is False
assert claim["status"]["ui_validated"] is False
assert claim["status"]["hold_cleared"] is False
assert len(data["unresolved_holds"]) >= 3
assert data["next_bounded_target"]["claim_id"] == "108-T01"
print("PASS: T01 source/voice/status invariants; no route, approval, publication, live write, or hold clearance asserted.")
