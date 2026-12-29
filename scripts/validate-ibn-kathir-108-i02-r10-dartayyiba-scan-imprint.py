#!/usr/bin/env python3
"""Validate the bounded staged-only R10 scan imprint checkpoint."""
import json
from pathlib import Path

p = Path(__file__).parents[1] / "data/tafsir/staging/ibn-kathir-108-i02-r10-dartayyiba-scan-imprint-2026-12-12.json"
d = json.loads(p.read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "ibn-kathir-108-i02-r10-dartayyiba-scan-imprint-2026-12-12"
assert d["repository"]["latest_main_sha"] == "09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert d["pull_request"]["number"] == 540 and d["pull_request"]["state"] == "open_draft"
assert d["preflight"]["blocker_matrix"]["claims"] == 74
assert d["preflight"]["blocker_matrix"]["active_holds"] == 48
assert d["preflight"]["blocker_matrix"]["resolved_holds"] == 0
assert d["preflight"]["six_scholar_readiness"]["ibn_kathir_active_holds"] == 8
assert d["preflight"]["six_scholar_readiness"]["ibn_kathir_resolved_holds"] == 0
assert d["preflight"]["pr470"]["state"] == "merged"
assert d["preflight"]["pr470"]["live_correction_applied"] is False
scan = d["source_anchors"]["inspected_scan"]
assert scan["directly_inspected"] is True and scan["pdf_page"] == 2
assert "١٤٢٠هـ - ١٩٩٩م" in scan["visible_imprint"]
assert scan["visible_publisher"] == "دار طيبة للنشر والتوزيع"
assert d["source_anchors"]["waqfeya_catalog"]["cataloged_edition"].startswith("Second edition; 1420 AH / 1999 CE; Dār Ṭayyiba")
assert "does not link any live" in scan["observation_limit"]
rows = {r["id"]: r for r in d["live_readback"]["sampled_rows"]}
assert rows[48457]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007" and rows[48457]["source_url"] is None
assert rows[11079]["content_md5"] == "5593d647a3c023779db6fe6b778325e5"
assert rows[38030]["content_md5"] == "a2ed72b9348cbf3c4fbcfff5e7567bb7" and rows[38030]["source_url"] == "671"
assert d["live_readback"]["accuracy_analysis_rows_surah108"] == 0
assert d["live_readback"]["writes"] == 0
assert d["status"]["staged"] and not d["status"]["reviewed"] and not d["status"]["published"]
assert not d["status"]["ui_validated"] and not d["status"]["live_database_written"]
assert d["status"]["holds_cleared"] == 0 and d["review"]["independent_scholarly_review"] == "pending"
assert d["review"]["human_approval"] == "pending"
print("PASS: scan imprint matched catalog; live provenance and all holds remain unresolved; no write/publication.")
