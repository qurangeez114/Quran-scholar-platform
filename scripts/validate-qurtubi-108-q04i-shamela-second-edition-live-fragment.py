#!/usr/bin/env python3
"""Validate T63 edition-specific digital witness and live-row boundary; offline only."""
import json
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "data/tafsir/staging/qurtubi-108-q04i-shamela-second-edition-live-fragment-2026-11-30.json"
d = json.loads(p.read_text(encoding="utf-8"))
assert d["target"]["claim_id"] == "108-Q04I"
assert (d["preflight"]["closure_matrix"]["claims"], d["preflight"]["closure_matrix"]["active_holds"], d["preflight"]["closure_matrix"]["cleared_holds"]) == (74,48,0)
assert d["preflight"]["six_scholar_readiness"]["publication_ready"] is False
assert d["preflight"]["six_scholar_readiness"]["advance_to_surah_107"] is False
assert d["preflight"]["qurtubi"]["active_holds"] == 8
w = d["edition_identified_witness"]
assert "1384/1964" in w["metadata"] and "pagination concordant with print" in w["metadata"]
assert w["locator"] == "vol.20, printed p.217 (digital page marker 20/217)"
assert "دلك علي" in w["tenth_view"] and "قطعك عما سواي" in w["tenth_view"]
assert "وعنه" in w["eleventh_view"]
live = d["live_row_collation"]
assert (live["entry_id"],live["source_url"],live["md5"],live["tenth_view_start_1_based"]) == (13239,"671","d813e9174d86a6f60a76cb2d88d67a0c",2463)
assert "same lexical reading" in live["comparison"] and "not the origin" in live["comparison"]
nyu = d["other_witnesses"]["nyu_columbia_aco"]
assert "دال على قطعك عما سواه" in nyu["tenth_view"] and "edition number not stated" in nyu["catalog_metadata"]
assert "same nominal volume/page" in d["assessment"]["supported"]
assert "does not map" in d["assessment"]["source_id_limit"]
assert "No oral transmission route" in d["assessment"]["voice_boundary"]
assert d["assessment"]["english_absence"].find("Q04I") >= 0
assert d["live_read_only_counts"]["tafsir_entries_sura_108"] == 27
assert d["live_read_only_counts"]["tafsir_accuracy_analysis_sura_108"] == 0
s = d["status"]
assert (s["active_holds"],s["cleared_holds"],s["qurtubi_active_holds"],s["q04i"]) == (48,0,8,"held")
assert all(s[k] is False for k in ("reviewed","published","live_changed","ui_validated","chapter_complete"))
print("PASS: T63 verifies second-edition digital text/live-fragment agreement while preserving provenance and attribution holds.")
