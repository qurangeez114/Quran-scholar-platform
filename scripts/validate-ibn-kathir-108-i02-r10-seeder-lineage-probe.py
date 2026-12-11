#!/usr/bin/env python3
"""Guard the historical Arabic seeder lineage probe against provenance overclaim."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
p=ROOT/"data/tafsir/staging/ibn-kathir-108-i02-r10-seeder-lineage-probe-2026-12-11.json"
d=json.loads(p.read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="ibn-kathir-108-i02-r10-seeder-lineage-probe-2026-12-11"
assert d["preflight"]["main_sha"]=="09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert d["preflight"]["blockers"]["claims"]==74 and d["preflight"]["blockers"]["active_holds"]==48
assert d["target"]["claim_id"]=="108-I02" and d["target"]["route_id"]=="108-I02-R10"
assert d["historical_candidate"]["commit"]=="51823b5a852217841ce45d2ab1e085742bf5ae5c"
assert d["historical_candidate"]["row_alignment"].startswith("Seeder's configured source_name")
assert d["historical_candidate"]["temporal_gap"].startswith("Seeder commit")
live=d["live_readback"]["row"]
assert live["id"]==48457 and live["source_url"] is None
assert live["content_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert d["current_upstream_snapshot"]["text_md5"]=="19fb5a267a53810ead33bb8eb2996128"
assert d["current_upstream_snapshot"]["text_md5"]!=live["content_md5"]
assert d["finding"]["no_provenance_assignment"] is True
assert d["action"]["holds_cleared"]==0 and d["action"]["live_writes"]==0
assert d["status"]["staged"] is True and d["status"]["reviewed"] is False
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert d["unresolved"]["active_holds"]==48
assert d["unresolved"]["ibn_kathir_active_holds"]==8 and d["unresolved"]["ibn_kathir_resolved_holds"]==0
assert d["next_bounded_step"].startswith("Locate a pinned upstream")
print("PASS: seeder lead recorded as unproven; 74/48 holds and live NULL source URL preserved.")
