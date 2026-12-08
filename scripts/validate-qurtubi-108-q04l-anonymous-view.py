#!/usr/bin/env python3
"""Read-only validator for Qurtubi 108-Q04L checkpoint."""
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["claim_id"]=="108-Q04L" and d["scope"]["surah"]==108
assert d["preflight"]["main_sha"]=="b52f99190516c638da07898dfe1830ea94fdacbc"
assert d["preflight"]["q04l_specific_open_pr_found"] is False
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
assert rows[13239]["q04l_anchor_position_1based"]==2696
assert rows[38030]["contains_q04l_anchor"] is False and rows[38030]["contains_q04l_meaning"] is False
assert d["source_witnesses"]["ksu"]["q04l_anchor"]=="وقيل : الفقه في الدين"
assert d["source_witnesses"]["ksu"]["adjacent_q04m_anchor"]=="وقيل : الصلوات الخمس ; وهما الرابع عشر والخامس عشر"
assert d["source_witnesses"]["existing_plan"]["originating_voice_name"] is None
assert "anonymous reported interpretation" in d["finding"]["attribution"]
assert "applies to the pair" in d["finding"]["ordinal_boundary"]
assert "does not establish Q04L as his own preferred view" in d["finding"]["author_position_boundary"]
assert "Do not create a route" in d["finding"]["route_boundary"]
assert "abridged-translation absence" in d["finding"]["translation_absence"]
assert "not a finding of confirmed mistranslation" in d["finding"]["lexical_limit"]
assert d["review_state"]["claim_hold"]=="active"
assert d["review_state"]["independent_review"]=="pending" and d["review_state"]["scholarly_approval"]=="pending"
assert not d["review_state"]["published"] and not d["review_state"]["ui_validation"]
assert not d["review_state"]["live_write"] and not d["review_state"]["chapter_complete"]
assert d["live_read_only"]["database_write_performed"] is False
print("PASS: Qurtubi 108-Q04L anonymous/ordinal/translation boundaries; staged/held; no live writes.")
