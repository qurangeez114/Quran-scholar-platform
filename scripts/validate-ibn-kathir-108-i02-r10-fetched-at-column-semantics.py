#!/usr/bin/env python3
"""Validate fetched_at metadata as a candidate timing signal, not importer proof."""
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="ibn-kathir-108-i02-r10-fetched-at-column-semantics-2026-12-12"
assert d["baseline"]["claims"]==74 and d["baseline"]["active_holds"]==48
assert d["baseline"]["ibn_kathir_active_holds"]==8 and d["baseline"]["ibn_kathir_resolved_holds"]==0
assert d["target"]["entry_id"]==48457
assert d["live_select"]["project_id"]=="ylosytbxpzxzwfzjpaej"
assert d["live_select"]["source_url"] is None
assert d["live_select"]["content_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert d["live_select"]["accuracy_analysis_rows_sura108"]==0 and d["live_select"]["writes"]==0
m=d["metadata_inspection"]
assert m["fetched_at_column"]=={"default":"now()","nullable":True}
assert len(m["triggers"])==1 and m["triggers"][0]["events"]==["INSERT","UPDATE"]
assert m["no_fetched_at_update_trigger_found"] is True
assert "explicit values or later manual edits cannot be excluded" in m["interpretation"]
assert m["related_seeder"]["payload_omits_fetched_at"] is True
assert m["related_seeder"]["constructs_source_url"] is True
assert m["batch_context"]["neighbor_rows"]==121 and m["batch_context"]["all_neighbor_source_urls_null"] is True
assert m["batch_context"]["log_window_result_rows"]==0
assert "does not identify the process" in d["conclusion"]["limit"]
assert d["status"]=={"staged":True,"reviewed":False,"published":False,"ui_validated":False,"live_database_written":False,"holds_cleared":0}
assert d["review"]["independent_scholarly_review"]=="pending" and d["review"]["human_approval"]=="pending"
assert "leave the provenance hold" in d["next_bounded_step"]
print("PASS: fetched_at metadata supports insertion-time candidacy only; source lineage remains held and live data unchanged.")
