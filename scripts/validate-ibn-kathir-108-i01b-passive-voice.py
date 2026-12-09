#!/usr/bin/env python3
"""Validate the bounded, non-mutating Ibn Kathir 108-I01-B checkpoint."""
import json
import sys
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else "data/tafsir/staging/ibn-kathir-108-i01b-passive-voice-2026-12-07.json")
data = json.loads(path.read_text(encoding="utf-8"))
pre = data["preflight"]
claim = data["claim"]

assert data["repository"] == "qurangeez114/Quran-scholar-platform"
assert data["separation_scope"].startswith("QuranHikma Tafsir only")
assert pre["closure_baseline"] == {
    "matrix_date": "2026-11-11",
    "source_level_claims": 74,
    "active_holds": 48,
    "surah_108_complete": False,
}
assert pre["draft_pr_470"]["state"] == "open_draft_unmerged"
assert pre["draft_pr_470"]["database_changed"] is False
assert pre["overlap_check"]["pr_492"].endswith("I01-B not in its scope")

assert claim["claim_id"] == "108-I01-B"
assert claim["surah_ayah"] == "108:1"
assert claim["live_witnesses"]["arabic"]["entry_id"] == 48457
assert claim["live_witnesses"]["english"]["entry_id"] == 11079
assert claim["live_witnesses"]["arabic"]["exact_anchor"] == "وَهِيَ مَدَنِيَّةٌ، وَقِيلَ: مَكِّيَّةٌ."
assert claim["live_witnesses"]["english"]["source_url_value"] == "774"
assert "legacy numeric source identifier" in claim["live_witnesses"]["english"]["source_url_semantics"]
assert claim["claim_plan"]["originating_voice"] == "anonymous alternative introduced by qila"
assert claim["edition_locator"]["volume"] == 8 and claim["edition_locator"]["page"] == 498
assert "passive/impersonal formula" in claim["bounded_finding"]
assert claim["status"]["independent_review"] == "pending"
assert claim["status"]["published"] is False
assert claim["status"]["live_database_changed"] is False
assert claim["status"]["ui_validated"] is False
assert claim["status"]["hold_cleared"] is False
assert len(data["unresolved_holds"]) >= 3
assert data["next_bounded_target"]["claim_id"] == "108-I01-B"
print("PASS: I01-B paired-witness attribution invariants; no authority, approval, publication, live write, or hold clearance asserted.")
