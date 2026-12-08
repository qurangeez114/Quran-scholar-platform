#!/usr/bin/env python3
"""Read-only validator for the staged Qurtubi 108-Q04H checkpoint."""
import json, sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"] == {
    "project": "QuranHikma", "surah": 108, "verse": 1,
    "scholar_key": "qurtubi", "claim_id": "108-Q04H",
    "review_kind": "anonymous_voice_and_translation_coverage_boundary",
}
assert d["preflight"]["main_sha"] == "b52f99190516c638da07898dfe1830ea94fdacbc"
assert d["preflight"]["q04h_specific_open_pr_found"] is False
assert d["preflight"]["related_open_prs"][0]["number"] == 470
assert d["preflight"]["related_open_prs"][0]["merged"] is False
assert d["closure_baseline"]["baseline_claims"] == 74
assert d["closure_baseline"]["active_holds"] == 48
assert d["closure_baseline"]["qurtubi_claims"] == 23
assert d["closure_baseline"]["qurtubi_publication_ready"] == 0
assert d["closure_baseline"]["holds_cleared"] == 0
assert len(d["closure_baseline"]["qurtubi_active_hold_ids"]) == 8
assert d["live_read_only"]["counts"] == {
    "tafsir_entries": {"total": 54992, "surah_108": 27},
    "tafsir_accuracy_analysis": {"total": 331, "surah_108": 0},
}
rows = {r["id"]: r for r in d["live_read_only"]["rows"]}
assert rows[13239]["sha256"] == "e1c72b12ee5bf92aae47d85847ccd2daaf144a215235afbdcf882a075955ecc9"
assert rows[38030]["sha256"] == "60fa566a5a6b2f311d99e467d6c8569b3ad2c4c398f8a792642d4e7822760520"
assert rows[13239]["source_url"] == rows[38030]["source_url"] == "671"
assert rows[13239]["q04h_anchor_position_1based"] == 2463
assert rows[13239]["q04i_adjacent_anchor_position_1based"] == 2514
assert rows[38030]["contains_q04h_anchor"] is False
assert rows[38030]["contains_q04h_meaning"] is False
assert d["source_witness"]["tafsir"]["arabic_anchor"] == "العاشر : أنه نور في قلبك دلك علي ، وقطعك عما سواي"
assert d["source_witness"]["tafsir"]["author_evaluation_anchor"] == "قلت : أصح هذه الأقوال الأول والثاني"
assert d["source_witness"]["existing_voice_plan"]["attributed_authority_name"] is None
assert d["source_witness"]["existing_voice_plan"]["route_action"] == "none_until_explicit_route_extracted"
assert "no named authority" in d["finding"]["attribution"]
assert "does not make Q04H his preferred view" in d["finding"]["author_position_boundary"]
assert "leave any embedded-speaker classification unresolved" in d["finding"]["deictic_voice_boundary"]
assert "Do not resolve its pronoun" in d["finding"]["adjacent_claim_boundary"]
assert "abridged-translation absence" in d["finding"]["english_absence"]
assert d["review_state"]["claim_hold"] == "active"
assert d["review_state"]["independent_review"] == "pending"
assert d["review_state"]["scholarly_approval"] == "pending"
assert not d["review_state"]["published"]
assert not d["review_state"]["ui_validation"]
assert not d["review_state"]["live_write"]
assert not d["review_state"]["chapter_complete"]
assert d["live_read_only"]["database_write_performed"] is False
print("PASS: Qurtubi 108-Q04H anonymous voice/ranking/absence boundary; staged/held; no live writes.")
