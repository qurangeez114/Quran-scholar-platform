#!/usr/bin/env python3
"""Validate the bounded Qurtubi source_url=671 importer screen."""
import json
from pathlib import Path

path = Path(__file__).parent.parent / "data/tafsir/staging/qurtubi-108-sourceurl-671-importer-screen-2026-12-06.json"
checkpoint = json.loads(path.read_text(encoding="utf-8"))

assert checkpoint["target"]["claim_id"] == "108-Q01"
assert checkpoint["preflight"]["closure_matrix"]["claims"] == 74
assert checkpoint["preflight"]["closure_matrix"]["active_holds"] == 48
assert checkpoint["preflight"]["closure_matrix"]["resolved_holds"] == 0
assert checkpoint["preflight"]["six_scholar_readiness"]["all_scholars_incomplete"] is True
assert checkpoint["finding"]["qurtubi_import_path_found"] is False
assert checkpoint["finding"]["candidate_importers_map_target_rows"] is False
assert checkpoint["finding"]["source_url_671_mapped"] is False
assert checkpoint["review_and_lifecycle"]["holds_cleared"] == 0
assert checkpoint["review_and_lifecycle"]["qurtubi_holds_cleared"] == 0
assert checkpoint["review_and_lifecycle"]["proposed_108_1_correction_applied"] is False
assert checkpoint["review_and_lifecycle"]["published"] is False
assert checkpoint["review_and_lifecycle"]["ui_validated"] is False
assert checkpoint["database_action"]["read_only_selects_only"] is True
assert checkpoint["database_action"]["rows_changed"] is False
assert checkpoint["database_action"]["sql_mutation_executed"] is False
assert checkpoint["database_action"]["deployment_performed"] is False
print("PASS: no screened importer maps source 671; all holds and publication gates remain unchanged")
