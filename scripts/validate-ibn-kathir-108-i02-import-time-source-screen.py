#!/usr/bin/env python3
"""Validate the June 4 temporal comparison without promoting correlation to lineage."""
import json, sys
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path("data/tafsir/staging/ibn-kathir-108-i02-import-time-source-screen-2026-12-12.json")
d=json.loads(p.read_text(encoding="utf-8"))
assert d["schema_version"]=="quranhikma-ibn-kathir-import-time-source-screen-v1"
assert d["baseline"]["matrix_claims"]==74 and d["baseline"]["matrix_active_holds"]==48
assert d["baseline"]["ibn_kathir_active_holds"]==8 and d["baseline"]["ibn_kathir_resolved_holds"]==0
src=d["source_timeline"]
assert src[0]["utc"]<src[1]["utc"]<src[2]["utc"]
assert src[0]["blob"]=="48c028dca52ae288ddc0a3b7cfcb502bf143aa3e"
assert d["live_readonly"]["entry_id"]==d["target"]["entry_id"] if "entry_id" in d["live_readonly"] else d["live_readonly"]["content_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert d["live_readonly"]["source_url"] is None
assert d["comparison"]["exact_match"] is False and d["comparison"]["common_prefix_chars"]==569
assert d["status"]["reviewed_independently"] is False and d["status"]["scholarly_approval"] is False
assert d["status"]["published"] is False and d["status"]["live_changed"] is False
assert "does not prove" in d["comparison"]["conclusion"]
print("PASS: June 4 source/live timeline bounded; provenance hold preserved.")
