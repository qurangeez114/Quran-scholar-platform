#!/usr/bin/env python3
"""Guard the Maymuniyya OCR heading locator as provisional and staging-only."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["claim_id"] == "108-I02" and d["scope"]["route_id"] == "R10"
assert "PDF viewer p.179" in d["finding"]
assert d["source_alignment"]["exact_R10_route_verified"] is False
assert d["source_alignment"]["live_row_edition_verified"] is False
assert d["baseline"] == {
    "source_level_claims": 74, "active_holds": 48, "resolved_holds": 0,
    "scholars_complete": 0, "publication_ready": False, "chapter_complete": False,
}
assert d["hold_changes"] == 0
assert d["status"]["database"] == "SELECT-only; no writes"
assert d["status"]["published"] is False
assert d["status"]["ui_validation"] == "not performed"
assert d["live_readback"]["accuracy_analysis_sura_108_count"] == 0
print("PASS: PDF p.179 is an OCR locator lead only; R10, provenance, approval and 74/48 hold boundaries remain unresolved.")
