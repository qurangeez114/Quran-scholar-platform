#!/usr/bin/env python3
"""Validate T15j: distinguish read-only preflight from source URL provenance."""
import json, sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="tabari-108-t15j-preflight-workflow-is-not-source-importer-2026-12-01"
assert d["preflight"]["latest_main_sha"]=="5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert d["preflight"]["closure"]=={
 "matrix_date":"2026-11-11","source_claims":74,"active_holds":48,
 "complete_scholars":0,"publication_ready":False,"advance_to_107":False
}
assert len(d["preflight"]["related_open_drafts"])==3
assert [x["number"] for x in d["preflight"]["related_open_drafts"]]==[470,489,492]
live=d["preflight"]["live"]
assert live["project_ref"]=="ylosytbxpzxzwfzjpaej"
assert (live["tafsir_entries_total"],live["surah_108_entries"])==(54992,27)
assert (live["tafsir_accuracy_analysis_total"],live["surah_108_accuracy_rows"])==(331,0)
assert [r["id"] for r in live["tabari_rows"]]==[5261,5262,5263]
assert all(r["source_url"]=="310" and len(r["sha256"])==64 for r in live["tabari_rows"])
manifest,workflow,run=d["evidence"]
assert manifest["tabari_reporting_work_id"]==1 and manifest["tabari_claim_count"]==11
assert manifest["database_written"] is False
assert workflow["workflow_commit"]=="9cce80bb8c30b74a479ec2a03922df5f36fbf1b0" if "workflow_commit" in workflow else workflow["commit"]=="9cce80bb8c30b74a479ec2a03922df5f36fbf1b0"
assert workflow["read_only"] and not workflow["source_url_field_read"]
assert not workflow["external_source_url_mapping"]
assert "not the historical source-entry importer" in workflow["conclusion"]
assert run["action_run"].endswith("38305557799")
assert d["disposition"]=="Keep source_url='310' unchanged and unresolved. Do not infer that it equals reporting_work_id=1 or any source catalog ID."
assert d["holds"]=={"source_claims":74,"active":48,"cleared":0,"tabari_active":8}
assert d["status"]["live_database"]=="read-only; no writes"
assert d["status"]["published"] is False and d["status"]["deployed"] is False
print("T15j preflight/source URL boundary validation: PASS")
