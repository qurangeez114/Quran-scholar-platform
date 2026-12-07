#!/usr/bin/env python3
"""Validate the bounded source_url=671 crosswalk exclusion checkpoint."""
import json
from pathlib import Path

path = Path(__file__).parent.parent / "data/tafsir/staging/qurtubi-108-sourceurl-671-crosswalk-screen-2026-12-06.json"
checkpoint = json.loads(path.read_text(encoding="utf-8"))

assert checkpoint["target"]["claim_id"] == "108-Q01"
assert checkpoint["preflight"]["closure_baseline"]["claims"] == 74
assert checkpoint["preflight"]["closure_baseline"]["active_holds"] == 48
assert checkpoint["finding"]["candidate_csv_is_qurtubi_crosswalk"] is False
assert checkpoint["finding"]["target_row_ids_present"] == []
assert checkpoint["finding"]["source_url_671_mapped"] is False
assert checkpoint["action"]["staged_only"] is True
assert checkpoint["action"]["live_rows_changed"] is False
assert checkpoint["action"]["sql_executed"] is False
assert checkpoint["action"]["holds_cleared"] == 0
assert checkpoint["action"]["published"] is False
assert checkpoint["action"]["ui_validated"] is False
assert checkpoint["action"]["deployed"] is False
print("PASS: unrelated Sunnah.com URL map excluded; source ID and all holds remain unresolved")
