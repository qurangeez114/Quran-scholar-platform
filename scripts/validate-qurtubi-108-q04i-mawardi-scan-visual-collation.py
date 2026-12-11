#!/usr/bin/env python3
"""Validate T59 visual collation record; does not access the network or database."""
import json
from pathlib import Path
p=Path(__file__).resolve().parents[1]/"data/tafsir/staging/qurtubi-108-q04i-mawardi-scan-visual-collation-2026-11-30.json"
d=json.loads(p.read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="qurtubi-108-q04i-mawardi-scan-visual-collation-2026-11-30"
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
scan=d["source_access"]["internet_archive_item"]
assert scan["volume_6_file"]=="06_60484.pdf" and scan["pdf_pages"]==472 and scan["bytes"]==7818924
assert scan["sha256"]=="69345367d0b16ef2da1a5203d8a411014b2c80bc2361f284deb49dc4837545f7"
assert [x["printed_page"] for x in d["source_access"]["scan_observations"]]==[354,355]
assert "interpretations one through five" in d["source_access"]["scan_observations"][0]["visible_content"]
p355=d["source_access"]["scan_observations"][1]["visible_content"]
assert "رفعة الذكر" in p355 and "next verse" in p355
assert d["claim_assessment"]["bounded_absence"].startswith("The tenth and eleventh views are absent from this specific scanned")
assert "antecedent" in d["claim_assessment"]["unresolved"]
assert all(d["status"][k] is False for k in ("reviewed","published","live_changed","ui_validated","chapter_complete"))
print("PASS: T59 scan and page boundary recorded; ninth-view match bounded; all 48 holds retained")
