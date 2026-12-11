#!/usr/bin/env python3
"""Read-only validator for Qurtubi 108-Q04K attribution checkpoint."""
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["claim_id"]=="108-Q04K" and d["scope"]["surah"]==108
assert d["preflight"]["main_sha"]=="b52f99190516c638da07898dfe1830ea94fdacbc"
assert d["preflight"]["q04k_specific_open_pr_found"] is False
assert d["preflight"]["related_open_prs"][0]["number"]==470
assert d["preflight"]["related_open_prs"][0]["merged"] is False
assert d["closure_baseline"]["baseline_claims"]==74 and d["closure_baseline"]["active_holds"]==48
assert d["closure_baseline"]["qurtubi_claims"]==23 and d["closure_baseline"]["qurtubi_publication_ready"]==0
assert d["closure_baseline"]["holds_cleared"]==0
assert d["live_read_only"]["counts"]=={"tafsir_entries":{"total":54992,"surah_108":27},"tafsir_accuracy_analysis":{"total":331,"surah_108":0}}
rows={x["id"]:x for x in d["live_read_only"]["rows"]}
assert rows[13239]["sha256"]=="e1c72b12ee5bf92aae47d85847ccd2daaf144a215235afbdcf882a075955ecc9"
assert rows[38030]["sha256"]=="60fa566a5a6b2f311d99e467d6c8569b3ad2c4c398f8a792642d4e7822760520"
assert rows[13239]["source_url"]==rows[38030]["source_url"]=="671"
assert rows[13239]["q04k_anchor_present"] is True
assert rows[38030]["q04k_anchor_present"] is False and rows[38030]["q04k_meaning_present"] is False
assert d["source_witnesses"]["ksu"]["anchor"]=="الثالث عشر : قال هلال بن يساف : هو لا إله إلا الله محمد رسول الله"
assert d["source_witnesses"]["existing_plan"]["originating_voice_name"]=="Hilal ibn Yasaf"
assert "does not establish that Hilal originated it" in d["finding"]["attribution"]
assert "fabricate a full direct-speech context" in d["finding"]["quotation_boundary"]
assert "No transmitter chain or isnad" in d["finding"]["route_boundary"]
assert "do not label Q04K his preferred view" in d["finding"]["author_position_boundary"]
assert "abridged-translation absence" in d["finding"]["english_absence"]
assert d["review_state"]["claim_hold"]=="active"
assert d["review_state"]["independent_review"]=="pending" and d["review_state"]["scholarly_approval"]=="pending"
assert not d["review_state"]["published"] and not d["review_state"]["ui_validation"]
assert not d["review_state"]["live_write"] and not d["review_state"]["chapter_complete"]
assert d["live_read_only"]["database_write_performed"] is False
print("PASS: Qurtubi 108-Q04K named-attribution boundary; staged/held; no live writes.")
