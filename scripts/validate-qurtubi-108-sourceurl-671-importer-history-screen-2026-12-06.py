#!/usr/bin/env python3
"""Validate the bounded historical importer screen for Qurtubi source ID 671."""
import json
from pathlib import Path

p = Path(__file__).parent.parent / "data/tafsir/staging/qurtubi-108-sourceurl-671-importer-history-screen-2026-12-06.json"
d = json.loads(p.read_text(encoding="utf-8"))

assert d["target"]["claim_id"] == "108-Q01"
assert d["preflight"]["closure_matrix"]["claims"] == 74
assert d["preflight"]["closure_matrix"]["active_holds"] == 48
assert d["preflight"]["closure_matrix"]["resolved_holds"] == 0
assert d["conclusion"]["screened_importer_history_maps_671"] is False
assert d["conclusion"]["tafsir_source_url_671_mapped"] is False
assert d["conclusion"]["qurtubi_108_1_correction_applied"] is False
for item in d["history_screen"][:2]:
    assert len(item["retained_commits_examined"]) == 2
    for commit in item["retained_commits_examined"]:
        assert commit["screen"]["qurtubi_term"] is False
        assert commit["screen"]["entry_13239"] is False
        assert commit["screen"]["entry_38030"] is False
        assert commit["screen"]["value_671"] is False
assert d["history_screen"][2]["adding_commit"]["sha"] == "6b05e74910b46d314b555b754e93a50de959da13"
assert "hadith_corpus" in d["history_screen"][2]["adding_commit"]["message_excerpt"]
assert d["review_lifecycle"]["holds_cleared"] == 0
assert d["review_lifecycle"]["independent_review"] == "pending"
assert d["review_lifecycle"]["human_approval"] == "pending"
assert d["review_lifecycle"]["published"] is False
assert d["review_lifecycle"]["ui_validated"] is False
assert d["review_lifecycle"]["database_write"] is False
assert d["review_lifecycle"]["sql_mutation"] is False
print("PASS: retained importer revisions and CSV commit do not map Qurtubi 671; holds remain active")
