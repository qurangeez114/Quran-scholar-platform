#!/usr/bin/env python3
"""Read-only validator for staged Qurtubi 108-Q04I pronoun checkpoint."""
import json, sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["claim_id"] == "108-Q04I"
assert d["scope"]["surah"] == 108 and d["scope"]["verse"] == 1
assert d["preflight"]["main_sha"] == "b52f99190516c638da07898dfe1830ea94fdacbc"
assert d["preflight"]["q04i_specific_open_pr_found"] is False
assert d["closure_baseline"]["baseline_claims"] == 74
assert d["closure_baseline"]["active_holds"] == 48
assert d["closure_baseline"]["qurtubi_claims"] == 23
assert d["closure_baseline"]["qurtubi_publication_ready"] == 0
assert d["closure_baseline"]["holds_cleared"] == 0
assert d["live_read_only"]["counts"] == {
    "tafsir_entries": {"total": 54992, "surah_108": 27},
    "tafsir_accuracy_analysis": {"total": 331, "surah_108": 0},
}
rows = {r["id"]: r for r in d["live_read_only"]["rows"]}
assert rows[13239]["sha256"] == "e1c72b12ee5bf92aae47d85847ccd2daaf144a215235afbdcf882a075955ecc9"
assert rows[38030]["sha256"] == "60fa566a5a6b2f311d99e467d6c8569b3ad2c4c398f8a792642d4e7822760520"
assert rows[13239]["source_url"] == rows[38030]["source_url"] == "671"
assert rows[13239]["q04i_anchor_position_1based"] == 2514
assert rows[13239]["q04h_preceding_anchor_position_1based"] == 2463
assert rows[13239]["author_evaluation_position_1based"] == 2898
assert rows[38030]["contains_q04i_anchor"] is False
assert rows[38030]["contains_q04i_meaning"] is False
assert d["source_witnesses"]["ksu_qurtubi"]["q04i_anchor"] == "وعنه : هو الشفاعة ; وهو الحادي عشر"
assert "does not name that person" in d["finding"]["clause_reading"]
assert d["source_witnesses"]["existing_voice_plan"]["originating_voice_name"] is None
assert d["source_witnesses"]["existing_voice_plan"]["attributed_authority_name"] is None
assert "do not resolve the pronoun" in d["finding"]["attribution_boundary"]
assert "Do not create a route" in d["finding"]["route_boundary"]
assert "does not identify Q04I's reported source" in d["finding"]["author_position_boundary"]
assert "abridged-translation absence" in d["finding"]["english_absence"]
assert d["review_state"]["claim_hold"] == "active"
assert d["review_state"]["independent_review"] == "pending"
assert d["review_state"]["scholarly_approval"] == "pending"
assert not d["review_state"]["published"]
assert not d["review_state"]["ui_validation"]
assert not d["review_state"]["live_write"]
assert not d["review_state"]["chapter_complete"]
assert d["live_read_only"]["database_write_performed"] is False
print("PASS: Qurtubi 108-Q04I pronoun remains unresolved; staged/held; no live writes.")
