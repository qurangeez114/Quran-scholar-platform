#!/usr/bin/env python3
"""Validate the staging-only Maymuniyya OCR pagination-conflict checkpoint."""
import json
import sys
from pathlib import Path

checkpoint = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert checkpoint["scope"]["claim_id"] == "108-I02"
assert checkpoint["scope"]["route_id"] == "R10"
assert checkpoint["locator_status"] == "unverified"
assert checkpoint["chapter_baseline"] == {
    "source_level_claims": 74,
    "active_holds": 48,
    "resolved_holds": 0,
    "scholars_complete": 0,
    "publication_ready": False,
    "chapter_complete": False,
}
assert checkpoint["hold_changes"] == 0
assert checkpoint["database_action"] == "SELECT-only readback; no writes"
assert checkpoint["published_status"] is False
assert checkpoint["ui_validation_status"] == "not performed"
assert checkpoint["reviewer_status"] == "independent review pending"
assert checkpoint["attribution_and_text"]["exact_R10_wording_verified"] is False
assert checkpoint["attribution_and_text"]["live_row_edition_identified"] is False
assert checkpoint["accuracy_analysis"]["row_count"] == 0
print("PASS: OCR page-number conflict is held as unverified; 74/48 holds and live-only/read-only boundaries preserved.")
