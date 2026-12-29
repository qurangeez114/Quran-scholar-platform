#!/usr/bin/env python3
"""Validate bounded repository-history evidence for the Ibn Kathir 108:1 row."""
import json,sys
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path("data/tafsir/staging/ibn-kathir-108-i02-write-path-history-screen-2026-12-13.json")
d=json.loads(p.read_text(encoding="utf-8"))
assert d["schema_version"]=="quranhikma-ibn-kathir-108-write-path-history-screen-v1"
assert d["target"]["row_id"]==48457 and d["target"]["sura"]==108 and d["target"]["aya"]==1
assert d["baseline"]["claims"]==74 and d["baseline"]["active_holds"]==48
assert d["baseline"]["ibn_kathir_active_holds"]==8 and d["baseline"]["ibn_kathir_resolved_holds"]==0
assert d["live_readonly"]["source_url"] is None and d["live_readonly"]["writes"]==0
assert len(d["git_history"]["migration_search_commits"])==2
assert all("chapter 9" in x["summary"].lower() for x in d["git_history"]["migration_search_commits"])
assert "not an exhaustive" in d["git_history"]["finding"]
assert d["status"]["published"] is False and d["status"]["live_change"] is False
assert d["status"]["independent_review"]=="pending" and d["status"]["scholarly_approval"]=="pending"
assert "does not rule out" in d["conclusion"]
print("PASS: indexed migration screen is bounded; 108:1 provenance remains unresolved.")
