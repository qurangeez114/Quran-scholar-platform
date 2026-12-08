#!/usr/bin/env python3
"""Validate the bounded, non-mutating Qurtubi 108-Q06 voice-boundary checkpoint."""
import json
import sys
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else "data/tafsir/staging/qurtubi-108-q06-nested-voice-boundary-2026-12-07.json")
data = json.loads(path.read_text(encoding="utf-8"))
claim = data["claim"]
preflight = data["preflight"]

assert data["repository"] == "qurangeez114/Quran-scholar-platform"
assert data["separation_scope"].startswith("QuranHikma Tafsir only")
assert preflight["main_sha"] == "b52f99190516c638da07898dfe1830ea94fdacbc"
assert preflight["closure_baseline"] == {
    "matrix_date": "2026-11-11",
    "source_level_claims": 74,
    "active_holds": 48,
    "surah_108_complete": False,
}
assert preflight["draft_pr_470"]["state"] == "open_draft_unmerged"
assert preflight["draft_pr_470"]["database_change"] is False
assert preflight["draft_pr_470"]["source_url_value"] == "671"
assert "not a URL" in preflight["draft_pr_470"]["source_url_semantics"]

assert claim["claim_id"] == "108-Q06"
assert claim["surah_ayah"] == "108:2"
ar = claim["arabic_entry"]
en = claim["english_entry"]
assert (ar["entry_id"], en["entry_id"]) == (13240, 38031)
assert ar["language"] == "ar" and en["language"] == "en"
assert ar["content_md5"] == "3d2217a0c2f75f6efc3f01b0b64c41cd"
assert en["content_md5"] == "3ed8c6131721eb40bfd56416ad88be28"
assert "فأما مالك فقال" in ar["reported_malik_span"]
assert "والذي يقع في نفسي" in ar["first_person_assessment_span"]
assert en["malik_intro_span"] == "As for Malik, he said"
assert "what occurs to my mind" in en["first_person_assessment_span"]
assert claim["source_and_voice_status"]["authenticated_chain_attested_for_this_claim"] is False
assert claim["source_and_voice_status"]["transmission_route_action"] == "none"

statuses = claim["statuses"]
assert statuses == {
    "staged": True,
    "source_text_pair_read": True,
    "independently_reviewed": False,
    "human_approved": False,
    "published": False,
    "live_database_changed": False,
    "ui_validated": False,
}
assert data["reviewer_and_approval"]["review_status"] == "pending"
assert len(data["unresolved_holds"]) >= 3
assert data["next_bounded_target"]["claim_id"] == "108-Q06"
print("PASS: Q06 paired-witness and voice-boundary invariants; no route, approval, publication, live write, or hold clearance asserted.")
