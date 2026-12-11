#!/usr/bin/env python3
"""Validate T58 al-Mawardi/ Qurtubi ninth-view boundary; no network or DB access."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
d=json.loads((root/"data/tafsir/staging/qurtubi-108-q04i-mawardi-islamweb-nine-view-crosscheck-2026-11-30.json").read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="qurtubi-108-q04i-mawardi-islamweb-nine-view-crosscheck-2026-11-30"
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
iw=d["source_access"][0]
assert iw["locator"]=="part 6, p. 354 and p. 355"
assert "nine interpretations" in iw["observed"] and "items six through nine" in iw["observed"]
assert "raf'at al-dhikr" in iw["observed"]
assert "explicitly says حكاه الماوردي" in d["source_access"][1]["observed"]
assert d["status"]["bounded_claim_review"]=="supported_for_ninth_only"
assert d["assessment"]["unresolved"] and d["assessment"]["limits"]
assert all(d["status"][k] is False for k in ("reviewed","published","live_changed","ui_validated","chapter_complete"))
print("PASS: T58 supports the ninth-view link only; 48 holds remain active and live is read-only")
