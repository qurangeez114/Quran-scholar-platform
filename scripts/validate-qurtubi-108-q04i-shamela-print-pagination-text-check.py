#!/usr/bin/env python3
"""Validate T57 Shamela edition-text checkpoint; no network or DB access."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
d=json.loads((root/"data/tafsir/staging/qurtubi-108-q04i-shamela-print-pagination-text-check-2026-11-29.json").read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="qurtubi-108-q04i-shamela-print-pagination-text-check-2026-11-29"
assert d["preflight"]["closure_baseline"]=={"source_level_claims":74,"active_holds":48,"cleared_holds":0}
assert d["preflight"]["six_scholar_readiness"]["publication_ready"] is False
assert d["preflight"]["six_scholar_readiness"]["advance_to_surah_107"] is False
assert d["status"]["active_holds"]==48 and d["status"]["cleared_holds"]==0
assert d["status"]["qurtubi_active_holds"]==8
assert d["live_read_only"]["writes"]==0
assert (d["live_read_only"]["tafsir_entries_sura_108"],d["live_read_only"]["tafsir_accuracy_analysis_sura_108"])==(27,0)
rows=d["live_read_only"]["rows"]
assert (rows[0]["id"],rows[0]["md5"],rows[0]["source_url"])==(13239,"d813e9174d86a6f60a76cb2d88d67a0c","671")
assert (rows[1]["id"],rows[1]["md5"],rows[1]["source_url"])==(38030,"a2ed72b9348cbf3c4fbcfff5e7567bb7","671")
page=next(x for x in d["source_access"] if x["role"]=="edition-paginated digital text witness")
assert page["locator"]=="volume 6, printed page label 354; heading identifies al-Kawthar"
assert "items one through five" in page["observed"]
assert "does not include items six through nine" in page["observed"]
assert all(d["status"][k] is False for k in ("reviewed","published","live_changed","ui_validated","chapter_complete"))
assert d["evidence_review"]["not_established"] and d["assessment"]["unresolved"]
print("PASS: T57 records the edition-paginated fragment and its limit; all 48 holds remain active and live is read-only")
