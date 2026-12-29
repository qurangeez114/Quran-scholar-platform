#!/usr/bin/env python3
"""Guard the historical-log negative result from being treated as proof of no run."""
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="ibn-kathir-108-i02-r10-june4-unified-log-retention-screen-2026-12-12"
assert d["baseline"]["claims"]==74 and d["baseline"]["active_holds"]==48
assert d["baseline"]["ibn_kathir_active_holds"]==8 and d["baseline"]["ibn_kathir_resolved_holds"]==0
assert d["target"]["entry_id"]==48457
i=d["investigation"]
assert i["project_id"]=="ylosytbxpzxzwfzjpaej"
assert i["log_window_utc"]==["2026-06-04T19:45:00Z","2026-06-04T20:10:00Z"]
assert i["returned_rows"]==0
assert "cannot establish which process" in i["interpretation"]
assert len(i["limits"])==3
assert d["linked_context"]["live_source_url"] is None
assert d["linked_context"]["row_content_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert d["linked_context"]["sampled_neighbor_rows"]==121
assert d["linked_context"]["sampled_neighbor_source_urls"]==[None]
assert d["action"]=={"database_read_only":True,"log_query_read_only":True,"live_writes":0,"holds_cleared":0}
assert d["review"]=={"independent_scholarly_review":"pending","human_approval":"pending"}
assert d["status"]=={"staged":True,"reviewed":False,"published":False,"ui_validated":False,"live_database_written":False}
assert d["unresolved"]["importer_identity"]=="unproven" and d["unresolved"]["active_holds"]==48
assert "do not update source_url" in d["next_bounded_step"]
print("PASS: empty historical log query is recorded as unavailable evidence, not proof of no importer run.")
