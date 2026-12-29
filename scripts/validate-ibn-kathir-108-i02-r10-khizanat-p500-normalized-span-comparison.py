#!/usr/bin/env python3
"""Guard the bounded R10 comparison checkpoint against overclaiming or live writes."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r10-khizanat-p500-normalized-span-comparison-2026-12-11.json"
d = json.loads(PATH.read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "ibn-kathir-108-i02-r10-khizanat-p500-normalized-span-comparison-2026-12-11"
assert d["preflight"]["main_sha"] == "09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert d["preflight"]["blocker_matrix"]["claims"] == 74
assert d["preflight"]["blocker_matrix"]["active_holds"] == 48
assert d["preflight"]["six_scholar_readiness"]["scholars_complete"] == 0
assert d["target"]["claim_id"] == "108-I02" and d["target"]["route_id"] == "108-I02-R10"
c = d["comparison"]
assert c["raw_text_equal"] is False and c["normalized_text_equal"] is True
assert c["normalized_character_count_each"] == 152
assert c["live_route_span_md5"] == "86ae777f902193e10e5a422e68c99957"
assert c["source_normalized_sha256"] == c["live_normalized_sha256"]
assert c["source_normalized_sha256"] == "e9a35395bbd3d43657c545e635247370525ee1e9c8340a32629f518a5775be67"
assert c["source_excerpt_retained_in_checkpoint"] is False
assert "not byte identity" in c["interpretation"]
assert d["live_readback"]["writes"] == 0
assert d["live_readback"]["tafsir_entries_rows"][0]["id"] == 48457
assert d["live_readback"]["tafsir_entries_rows"][0]["source_url"] is None
assert d["live_readback"]["tafsir_entries_rows"][0]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert d["live_readback"]["accuracy_analysis_rows_sura108"] == 0
assert d["closure_state"]["active_holds"] == 48
assert d["closure_state"]["ibn_kathir_active_holds"] == 8
assert d["closure_state"]["ibn_kathir_resolved_holds"] == 0
assert d["closure_state"]["holds_cleared"] == 0
assert d["closure_state"]["staged"] is True
assert d["closure_state"]["reviewed"] is False
assert d["closure_state"]["published"] is False
assert d["closure_state"]["ui_validated"] is False
assert d["next_bounded_step"].startswith("Obtain and inspect a readable page image")
print("PASS: bounded R10 normalized-span checkpoint; 74/48 preserved; no live write.")
