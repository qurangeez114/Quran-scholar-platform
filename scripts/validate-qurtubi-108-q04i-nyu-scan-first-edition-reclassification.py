#!/usr/bin/env python3
"""Offline guard for T64 edition-aware Qurtubi Q04I witness classification."""
import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "data/tafsir/staging/qurtubi-108-q04i-nyu-scan-first-edition-reclassification-2026-11-30.json"
d = json.loads(path.read_text(encoding="utf-8"))
assert d["target"]["claim_id"] == "108-Q04I"
assert d["preflight"]["closure_matrix"]["claims"] == 74
assert d["preflight"]["closure_matrix"]["active_holds"] == 48
assert d["preflight"]["closure_matrix"]["cleared_holds"] == 0
assert d["preflight"]["six_scholar_readiness"]["publication_ready"] is False
assert d["preflight"]["six_scholar_readiness"]["advance_to_surah_107"] is False
assert d["preflight"]["qurtubi"]["active_holds"] == 8
scan = d["archival_scan"]
assert scan["scan_internal_title_page"]["volume"] == "20"
assert scan["scan_internal_title_page"]["edition"] == "explicitly stamped first edition"
assert scan["scan_internal_title_page"]["date"] == "1369 AH / 1950 CE"
assert scan["item_catalog"]["catalog_date"] == "1935-"
assert scan["passage_locator"]["printed_page"] == 217
assert scan["passage_locator"]["pdf_sequence"] == 237
assert scan["passage_locator"]["current_image_inspection"].startswith("not performed")
assert "previously inspected page image" in scan["passage_locator"]["prior_checkpoint_assertion"]
second = d["second_edition_digital"]
assert "1384/1964" in second["edition_claim"]
assert "vol.20 printed p.217" in second["witness"]
cmp = d["comparison"]
assert "does not establish" in cmp["result"]
assert "edition alone caused the variant" in cmp["result"]
assert "دال على قطعك عما سواها" not in scan["scan_reading"]
assert "وعنه" in scan["scan_reading"]
assert "دلك علي" in second["tenth_reading"]
live = d["live_read_only"]
assert (live["tafsir_entries_total"], live["surah108_entries"], live["tafsir_accuracy_analysis_total"], live["surah108_accuracy_rows"]) == (54992,27,331,0)
assert live["arabic_md5"] == "d813e9174d86a6f60a76cb2d88d67a0c"
assert live["english_md5"] == "a2ed72b9348cbf3c4fbcfff5e7567bb7"
assert live["source_url"] == "671"
s = d["status"]
assert (s["active_holds"],s["cleared_holds"],s["qurtubi_active_holds"],s["q04i"]) == (48,0,8,"held")
assert all(s[k] is False for k in ("reviewed","published","live_changed","ui_validated","chapter_complete"))
print("PASS: T64 verifies first-edition scan identification, second-edition digital distinction, and unchanged review/live holds.")
