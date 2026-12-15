#!/usr/bin/env python3
"""Validate the staged physical scan review without changing any Tafsir data."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r10-waqfeya-physical-scan-page500-2026-12-11.json"
d = json.loads(PATH.read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "ibn-kathir-108-i02-r10-waqfeya-physical-scan-page500-2026-12-11"
assert d["project"] == "QuranHikma Tafsir"
assert d["scope_boundary"].endswith("separate from Global Equb.")
assert d["preflight"]["main_sha"] == "09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert d["preflight"]["blocker_matrix"]["claims"] == 74
assert d["preflight"]["blocker_matrix"]["active_holds"] == 48
assert d["preflight"]["six_scholar_readiness"]["complete_scholars"] == 0
assert d["preflight"]["pr470"]["merged"] is True
assert d["preflight"]["pr470"]["live_qurtubi_correction_applied"] is False
assert d["target"]["claim_id"] == "108-I02" and d["target"]["route_id"] == "108-I02-R10"
assert d["scan_observation"]["direct_image_inspected"] is True
assert d["scan_observation"]["pdf_page_index"] == 512
assert d["scan_observation"]["printed_page"] == 500
assert d["scan_observation"]["volume"] == 8
assert d["scan_observation"]["source_scan_route_matches_transcription"] is True
assert "does not establish" in d["scan_observation"]["limitation"]
assert "4,486" in d["finding"]["prior_edition_discrepancy"]
assert "4,664" in d["finding"]["prior_edition_discrepancy"]
assert d["live_readback"]["writes"] == 0
assert d["live_readback"]["accuracy_analysis_rows_sura108"] == 0
live = next(r for r in d["live_readback"]["rows"] if r["id"] == 48457)
assert live["source_url"] is None
assert live["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert d["closure_state"]["active_holds"] == 48
assert d["closure_state"]["ibn_kathir_active_holds"] == 8
assert d["closure_state"]["ibn_kathir_resolved_holds"] == 0
assert d["closure_state"]["holds_cleared"] == 0
assert d["closure_state"]["staged"] is True
assert d["closure_state"]["reviewed"] is False
assert d["closure_state"]["published"] is False
assert d["closure_state"]["ui_validated"] is False
assert d["reviewer"]["independent_scholarly_review"] == "pending"
assert d["reviewer"]["human_approval"] == "pending"
assert d["next_bounded_step"].startswith("Inspect the repository's original import lineage")
print("PASS: page-500 scan checkpoint preserves 74/48 holds and live provenance boundary.")
