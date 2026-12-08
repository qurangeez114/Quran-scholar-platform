#!/usr/bin/env python3
"""Validate the bounded, non-mutating Tanwir 108-W05 checkpoint."""
import json
import sys
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else "data/tafsir/staging/tanwir-108-w05-specificity-boundary-2026-12-07.json")
data = json.loads(path.read_text(encoding="utf-8"))
claim = data["claim"]
preflight = data["preflight"]

assert data["repository"] == "qurangeez114/Quran-scholar-platform"
assert data["separation_scope"].startswith("QuranHikma Tafsir only")
assert preflight["closure_baseline"]["source_level_claims"] == 74
assert preflight["closure_baseline"]["active_holds"] == 48
assert preflight["closure_baseline"]["surah_108_complete"] is False
assert preflight["draft_pr_470"]["state"] == "open_draft_unmerged"
assert preflight["draft_pr_470"]["database_change"] is False
assert "legacy numeric source identifier" in preflight["draft_pr_470"]["source_url_note"]

assert claim["claim_id"] == "108-W05"
assert claim["surah_ayah"] == "108:2"
assert claim["live_entry_id"] == 29981
assert claim["live_source_url_value"] == "68"
assert claim["live_expected_sha256"] == "9c2e89421a4567bbe4b0c40b018a2826a8712988fcaf82e74926f656854ebd47"
assert claim["source_anchor_ar"] == "صل لربك صلاة يوم النحر وانحر البدن"
assert claim["anchor_segments"]["reporting_marker"] == "ويقال"
assert claim["attribution_and_voice"]["mufassir_own_position"] == "reported_only"
assert claim["attribution_and_voice"]["authenticated_oral_chain_attested_for_this_claim"] is False
assert claim["attribution_and_voice"]["transmission_route_action"] == "none"

statuses = claim["statuses"]
assert statuses == {
    "staged": True,
    "independently_reviewed": False,
    "human_approved": False,
    "published": False,
    "live_database_changed": False,
    "ui_validated": False,
}
assert claim["live_english_observation"]["text"] == "pray to your Lord on the day of immolation and offer a sacrifice."\nassert "not a verified error or authorized correction" in claim["live_english_observation"]["scope_note"]
assert "does not independently settle" in claim["lexical_context"]["limit"]
assert data["reviewer_and_approval"]["review_status"] == "pending"
assert len(data["unresolved_holds"]) >= 3
assert data["next_bounded_target"]["claim_id"] == "108-W05"
print("PASS: W05 checkpoint invariants; no approval, publication, live write, or hold clearance asserted.")
