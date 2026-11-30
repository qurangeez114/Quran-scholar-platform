#!/usr/bin/env python3
"""Validate T56 archive-access boundary; no network or database access."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
d = json.loads((root / "data/tafsir/staging/qurtubi-108-q04i-waqfeya-scan-access-check-2026-11-29.json").read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "qurtubi-108-q04i-waqfeya-scan-access-check-2026-11-29"
assert d["target"]["claim_id"] == "108-Q04I"
assert d["preflight"]["closure_baseline"] == {"source_level_claims": 74, "active_holds": 48, "cleared_holds": 0}
assert d["preflight"]["six_scholar_readiness"]["publication_ready"] is False
assert d["preflight"]["six_scholar_readiness"]["advance_to_surah_107"] is False
assert d["status"]["active_holds"] == 48 and d["status"]["cleared_holds"] == 0
assert d["status"]["qurtubi_active_holds"] == 8
assert d["live_read_only"]["writes"] == 0
assert (d["live_read_only"]["tafsir_entries_sura_108"], d["live_read_only"]["tafsir_accuracy_analysis_sura_108"]) == (27, 0)
ar, en = d["live_read_only"]["rows"]
assert (ar["id"], ar["md5"], ar["source_url"]) == (13239, "d813e9174d86a6f60a76cb2d88d67a0c", "671")
assert (en["id"], en["md5"], en["source_url"]) == (38030, "a2ed72b9348cbf3c4fbcfff5e7567bb7", "671")
assert all(d["status"][k] is False for k in ("reviewed", "published", "live_changed", "ui_validated", "chapter_complete"))
scan = d["source_access"][0]
assert "waq60479" in scan["archive_url"] and "06_60484.pdf" in scan["volume_6_pdf_url"]
assert "not inspected" in scan["access_boundary"]
assert d["source_access"][1]["locator"] == "volume 6, page 354; page heading identifies al-Kawthar"
assert "has not been inspected" in d["assessment"]["unresolved"]
assert "does not establish" in d["assessment"]["limits"]
print("PASS: T56 records edition-linked scan access without claiming page text; live baseline/holds preserved")
