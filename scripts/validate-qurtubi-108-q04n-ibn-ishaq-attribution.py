#!/usr/bin/env python3
"""Read-only validator for the Qurtubi 108-Q04N attribution checkpoint."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["claim_id"] == "108-Q04N"
assert d["repository_state"]["main_sha"] == "b52f99190516c638da07898dfe1830ea94fdacbc"
assert d["repository_state"]["pr470"]["state"] == "open_draft_unmerged"
assert d["repository_state"]["q04n_specific_open_pr_found"] is False
assert d["preflight"]["baseline_claims"] == 74
assert d["preflight"]["active_holds"] == 48
assert d["preflight"]["qurtubi_claim_count"] == 23
assert d["preflight"]["qurtubi_publication_ready_rows"] == 0
assert d["preflight"]["holds_cleared"] == 0
assert d["live_read_only"]["counts"] == {
    "tafsir_entries": {"total": 54992, "surah_108": 27},
    "tafsir_accuracy_analysis": {"total": 331, "surah_108": 0},
}
rows = {r["id"]: r for r in d["live_read_only"]["rows"]}
assert rows[13239]["sha256"] == "e1c72b12ee5bf92aae47d85847ccd2daaf144a215235afbdcf882a075955ecc9"
assert rows[38030]["sha256"] == "60fa566a5a6b2f311d99e467d6c8569b3ad2c4c398f8a792642d4e7822760520"
assert rows[13239]["source_url"] == rows[38030]["source_url"] == "671"
assert rows[13239]["anchor_positions_1based"] == {
    "ibn_ishaq": 2773, "labid_poem_intro": 2811, "post_poem_gloss": 2889
}
assert rows[38030]["contains_q04n_anchor"] is False
assert rows[38030]["contains_corresponding_english_meaning"] is False
assert d["source_anchors"]["arabic"] == "وقال ابن إسحاق : هو العظيم من الأمر"
assert "do not upgrade that report into a verified transmission chain" in d["finding"]["attribution"]
assert "do not represent it as a hadith" in d["finding"]["poetry_boundary"]
assert "translation coverage absence" in d["finding"]["english_absence"]
assert d["status_ledger"]["claim_hold"] == "active"
assert d["status_ledger"]["independent_review"] == "pending"
assert d["status_ledger"]["scholarly_approval"] == "pending"
assert d["status_ledger"]["publication_status"] == "not_published"
assert d["status_ledger"]["ui_validation"] == "not_performed"
assert d["status_ledger"]["live_write"] is False
assert d["status_ledger"]["chapter_complete"] is False
assert d["live_read_only"]["database_write_performed"] is False
print("PASS: Q04N attribution/poetry/English-absence boundaries staged; claim held; no live write.")
