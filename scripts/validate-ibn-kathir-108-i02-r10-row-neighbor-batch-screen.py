#!/usr/bin/env python3
"""Validate row-neighborhood timing without inferring the importer."""
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="ibn-kathir-108-i02-r10-row-neighbor-batch-screen-2026-12-12"
assert d["baseline"]["claims"]==74 and d["baseline"]["active_holds"]==48
assert d["baseline"]["ibn_kathir_active_holds"]==8 and d["baseline"]["ibn_kathir_resolved_holds"]==0
assert d["target"]["entry_id"]==48457
q=d["read_only_query"]
assert q["row_count"]==121 and q["id_range"]==[48450,48570]
assert q["distinct_source_urls"]==[None]
assert q["fetched_at_utc_values"]==["2026-06-04T19:56:28.898801Z","2026-06-04T19:56:43.008095Z"]
assert q["grouped_rows"][0]["per_sura"]=={"107":7,"108":3,"109":6,"110":2,"111":5}
assert q["grouped_rows"][1]["per_sura"]=={"80":13,"81":29,"82":19,"83":36,"84":1}
assert "not a clean whole-corpus import manifest" in q["observations"][2]
h=d["repository_history"]
assert h["seeder_commit"].endswith("51823b5a852217841ce45d2ab1e085742bf5ae5c")
assert h["workflow_runs_for_commit_push"]==0
assert "does not rule out an external/manual execution" in h["interpretation"]
assert len(d["conclusion"]["not_established"])==4
assert d["status"]=={"staged":True,"reviewed":False,"published":False,"ui_validated":False,"live_database_written":False,"holds_cleared":0}
assert d["reviewer"]["independent_scholarly_review"]=="pending" and d["reviewer"]["human_approval"]=="pending"
assert "do not backfill source_url" in d["next_bounded_step"]
print("PASS: clustered neighboring rows are documented without attributing them to the seeder; no write or hold change.")
