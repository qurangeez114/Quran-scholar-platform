#!/usr/bin/env python3
"""Validate the staged R10 cross-witness comparison without changing production."""
import json
import sys
from pathlib import Path

p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    "data/tafsir/staging/ibn-kathir-108-i02-r10-parallel-route-scope-cross-witness-2026-12-10.json"
)
d = json.loads(p.read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "ibn-kathir-108-i02-r10-parallel-route-scope-cross-witness-2026-12-10"
assert d["repository"]["main_sha"] == "09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert d["pull_request"]["number"] == 540 and d["pull_request"]["state"] == "open_draft"
assert d["target"]["route_id"] == "108-I02-R10"
assert d["preflight"]["source_claims"] == 74 and d["preflight"]["active_holds"] == 48
assert d["preflight"]["ibn_kathir_active_holds"] == 8 and d["preflight"]["ibn_kathir_resolved_holds"] == 0
live = d["live_read_only"]
assert live["qurtubi_english"]["id"] == 38030
assert live["qurtubi_english"]["correction_applied"] is False
assert live["qurtubi_english"]["opening_still_contains"] == "Mujahid"
assert live["ibn_kathir_arabic"]["id"] == 48457 and live["ibn_kathir_arabic"]["source_url"] is None
assert live["ibn_kathir_english"]["id"] == 11079
assert live["ibn_kathir_english"]["route_status"] == "R10 route absent from the abridged English witness"
assert live["tafsir_accuracy_analysis_rows_sura108"] == 0 and live["writes"] == 0
assert d["status"]["staged"] is True
assert d["status"]["reviewed"] is False and d["status"]["published"] is False
assert d["status"]["ui_validated"] is False and d["status"]["live_database_written"] is False
assert d["status"]["holds_cleared"] == 0
assert d["bounded_finding"]["not_established"] and d["unresolved"]["authentication"] == "not assessed"
anchors = {(a["witness"], a["locator"]) for a in d["source_anchors"]}
assert ("KSU Ibn Kathir digital tafsir", "Sūrah 108:1, displayed line 42") in anchors
assert ("Al-Tabari, KSU digital tafsir", "Sūrah 108:1, digital page label 602, displayed lines 31-32") in anchors
assert any("Beirut edition digital transcription" in a["witness"] and "p.474" in a["locator"] for a in d["source_anchors"])
print("PASS: R10 source-display checkpoint preserves live rows, abridgment, unresolved edition/authentication, and all 48 holds.")
