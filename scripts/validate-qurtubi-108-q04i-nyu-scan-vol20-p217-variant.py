#!/usr/bin/env python3
"""Validate T60 evidence boundaries; no network or database access."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
p = root / "data/tafsir/staging/qurtubi-108-q04i-nyu-scan-vol20-p217-variant-2026-11-30.json"
d = json.loads(p.read_text(encoding="utf-8"))
assert d["target"]["claim_id"] == "108-Q04I"
assert d["preflight"]["closure_matrix"]["claims"] == 74
assert d["preflight"]["closure_matrix"]["active_holds"] == 48
assert d["preflight"]["closure_matrix"]["cleared_holds"] == 0
assert d["preflight"]["six_scholar_readiness"]["publication_ready"] is False
assert d["preflight"]["six_scholar_readiness"]["advance_to_surah_107"] is False
assert d["status"]["active_holds"] == 48 and d["status"]["qurtubi_active_holds"] == 8
assert d["status"]["cleared_holds"] == 0
assert d["source_access"]["witness"]["work_locator"] == "vol.20, printed p.217, PDF page 237 (sequence 237)"
assert d["source_access"]["witness"]["sha256"] == "2564566e2da4be74fcb5ed75ee550b00d70f361dabdddb400e6fab5ef69353b0"
scan = d["source_access"]["scanned_page_transcription"]
assert "حكاه الماوردي" in scan["ninth_boundary"]
assert "دال على قطعك عما سواه" in scan["tenth"]
assert "وعنه" in scan["eleventh"] and "الشفاعة" in scan["eleventh"]
assert "دلك علي" in d["source_access"]["digital_comparison"]["observation"]
assert "cause" in d["assessment"]["witness_divergence"]
assert "do not assign it to al-Mawardi" in d["assessment"]["voice_and_attribution"]
assert d["live_read_only"]["writes"] == 0
assert (d["live_read_only"]["tafsir_entries_sura_108"], d["live_read_only"]["tafsir_accuracy_analysis_sura_108"]) == (27, 0)
rows = d["live_read_only"]["rows"]
assert (rows[0]["id"], rows[0]["md5"], rows[0]["source_url"]) == (13239, "d813e9174d86a6f60a76cb2d88d67a0c", "671")
assert (rows[1]["id"], rows[1]["md5"], rows[1]["source_url"]) == (38030, "a2ed72b9348cbf3c4fbcfff5e7567bb7", "671")
assert all(d["status"][k] is False for k in ("reviewed", "published", "live_changed", "ui_validated", "chapter_complete"))
print("PASS: T60 scan variant recorded; Q04I antecedent and wording cause held; all 48 holds preserved.")
