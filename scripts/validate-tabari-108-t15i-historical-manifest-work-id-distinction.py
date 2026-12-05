#!/usr/bin/env python3
"""Validate T15i: keep legacy source_url separate from work identity."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "tabari-108-t15i-historical-manifest-work-id-distinction-2026-12-01"
assert d["preflight"]["latest_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert d["preflight"]["closure_baseline"] == {
    "matrix_at": "2026-11-11T21:02:30-08:00",
    "claim_rows": 74,
    "active_holds": 48,
    "complete_scholars": 0,
    "publication_ready": False,
    "chapter_complete": False,
    "advance_to_surah_107": False,
}
assert len(d["preflight"]["related_open_drafts"]) == 3
assert [p["number"] for p in d["preflight"]["related_open_drafts"]] == [470, 489, 492]
live = d["preflight"]["live_readback"]
assert live["project_ref"] == "ylosytbxpzxzwfzjpaej"
assert live["tafsir_entries_total"] == 54992
assert live["surah_108_entries"] == 27
assert live["tafsir_accuracy_analysis_total"] == 331
assert live["surah_108_accuracy_rows"] == 0
assert [r["id"] for r in live["tabari_rows"]] == [5261, 5262, 5263]
assert all(r["source_url"] == "310" and len(r["sha256"]) == 64 for r in live["tabari_rows"])
historical = d["source_anchors"][0]
assert historical["commit"] == "a2f658afdc2005e0402a38878f8bf97548887fec"
assert historical["file"].endswith("surah-108-chapter-manifest-2026-10-12.json")
claim_anchor = d["source_anchors"][1]
assert claim_anchor["tabari_reporting_work_id"] == 1
assert claim_anchor["claim_count"] == 11
assert claim_anchor["claim_entry_map"]["108-T11"] == 5263
assert d["source_anchors"][2]["source_url_310_mapping_present"] is False
assert d["source_anchors"][2]["external_source_url_for_310_present"] is False
assert d["result"]["disposition"] == "Keep live source_url='310' unchanged and unresolved. Do not replace it with 1 or convert it to a URL."
assert d["reviewer_approval_status"]["source_url_crosswalk"] == "unresolved"
assert d["chapter_status"] == {
    "source_claims": 74,
    "active_holds": 48,
    "cleared_holds": 0,
    "tabari_active_holds": 8,
    "published": False,
    "ui_validated": False,
    "deployed": False,
}
print("T15i manifest/source-ID separation validation: PASS")
