#!/usr/bin/env python3
"""Validate a staged Qurtubi 108-Q02 source-attribution checkpoint; never writes to Supabase."""
import json
import sys
from pathlib import Path

p = Path(sys.argv[1] if len(sys.argv) > 1 else "data/tafsir/staging/qurtubi-108-q02-report-attribution-2026-12-07.json")
d = json.loads(p.read_text(encoding="utf-8"))
assert d["scope"]["claim_id"] == "108-Q02"
assert d["scope"]["scholar_key"] == "qurtubi" and d["scope"]["verse"] == 1
assert d["closure_baseline"]["claim_total"] == 74
assert d["closure_baseline"]["active_holds"] == 48
assert d["closure_baseline"]["qurtubi_publication_ready_claims"] == 0
assert d["closure_baseline"]["holds_cleared_by_this_checkpoint"] == 0
assert d["live_read_only"]["write_performed"] is False
assert d["live_read_only"]["tables"]["tafsir_entries"] == {"total": 54992, "surah_108": 27}
assert d["live_read_only"]["tables"]["tafsir_accuracy_analysis"] == {"total": 331, "surah_108": 0}
rows = {r["entry_id"]: r for r in d["live_read_only"]["rows"]}
assert rows[13239]["language"] == "ar" and rows[38030]["language"] == "en"
assert rows[13239]["sha256"] == "e1c72b12ee5bf92aae47d85847ccd2daaf144a215235afbdcf882a075955ecc9"
assert rows[38030]["sha256"] == "60fa566a5a6b2f311d99e467d6c8569b3ad2c4c398f8a792642d4e7822760520"
assert all(r["source_url_value"] == "671" and "not a navigable URL" in r["source_url_interpretation"] for r in rows.values())
assert "وروى الترمذي أيضا عن ابن عمر قال : قال رسول الله" in d["source_witness"]["arabic_anchors"]
assert "Al-Tirmidhi also reported from Ibn Umar, who said the Messenger of God" in d["source_witness"]["english_anchors"]
seq = d["bounded_finding"]["source_sequence"]
assert seq[0]["reported_by"] == ["al-Bukhari", "al-Tirmidhi"]
assert seq[0]["companion_named"] == "Anas" and seq[0]["quote_speaker_explicit_in_this_clause"] is False
assert seq[1]["reported_by"] == ["al-Tirmidhi"] and seq[1]["companion_named"] == "Ibn Umar"
assert seq[1]["quoted_speaker"] == "the Messenger of God"
assert d["bounded_finding"]["hadith_grade_boundary"].startswith("The displayed phrase")
assert d["bounded_finding"]["transmission_route_boundary"].startswith("No full oral isnad")
assert d["review_state"]["claim_hold"] == "remains_active"
assert d["review_state"]["independent_review"] == "pending"
assert d["review_state"]["scholarly_approval"] == "pending"
assert d["review_state"]["publication"] == "not_published"
assert d["review_state"]["ui_validation"] == "not_performed"
assert d["review_state"]["chapter_complete"] is False
assert d["next_bounded_step"].startswith("Independent reviewer")
print("PASS: Qurtubi 108-Q02 source attribution boundary; held/staged only; no live writes.")
