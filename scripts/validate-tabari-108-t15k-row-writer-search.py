#!/usr/bin/env python3
"""Validate T15k bounded search for Tabari row writer."""
import json, sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="tabari-108-t15k-no-repository-row-writer-located-2026-12-01"
assert d["preflight"]["latest_main_sha"]=="5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert d["preflight"]["closure_matrix"]=={
 "dated":"2026-11-11","source_claims":74,"active_holds":48,"cleared_holds":0,
 "complete_scholars":0,"publication_ready":False,"advance_to_107":False}
assert [x["number"] for x in d["preflight"]["open_related_prs"]]==[470,489,492]
live=d["preflight"]["live_readback"]
assert live["project_ref"]=="ylosytbxpzxzwfzjpaej"
assert (live["tafsir_entries_total"],live["surah_108_entries"])==(54992,27)
assert (live["tafsir_accuracy_analysis_total"],live["surah_108_accuracy_rows"])==(331,0)
assert [x["id"] for x in live["rows"]]==[5261,5262,5263]
assert all(x["source_url"]=="310" and x["source_name"]=="Tafsir al-Tabari" for x in live["rows"])
assert all(x["fetched_at"]=="2026-05-05 02:23:27.262765+00" for x in live["rows"])
logs=d["database_history_checks"]["supabase_log_query"]
assert logs["range_start"]=="2026-05-05T00:00:00Z" and logs["range_end"]=="2026-05-06T00:00:00Z"
assert logs["result"]=="empty result set"
assert d["database_history_checks"]["migrations"]["inventory_count"]==612
assert all(len(x["sha256"])==64 for x in live["rows"])
manual=next(x for x in d["inspected_artifacts"] if x["path"]=="import_last5_manual_pending.py")
assert "does not insert or update tafsir_entries" in manual["finding"]
assert "does not assign source_url" in manual["finding"]
assert d["disposition"]=="Keep live source_url='310' unchanged and unresolved. Do not substitute reporting_work_id=1, catalog id 1, or an inferred URL."
assert d["holds"]=={"source_claims":74,"active":48,"cleared":0,"tabari_active":8}
assert d["status"]["live_database"]=="read-only; no writes"
assert d["status"]["published"] is False and d["status"]["deployed"] is False
assert "retained database audit export" in d["next_bounded_step"]
assert "move to another unfinished" in d["next_bounded_step"]
print("T15k row-writer provenance validation: PASS")
