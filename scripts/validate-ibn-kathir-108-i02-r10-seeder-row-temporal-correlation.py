#!/usr/bin/env python3
"""Validate the R10 row/seeder timing lead without upgrading it to provenance."""
import json, sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="ibn-kathir-108-i02-r10-seeder-row-temporal-correlation-2026-12-12"
assert d["target"]["claim_id"]=="108-I02" and d["target"]["route_id"]=="108-I02-R10"
assert d["preflight"]["matrix"]=={"date":"2026-11-11","claims":74,"active_holds":48}
assert d["preflight"]["six_scholar"]["ibn_kathir_active_holds"]==8
assert d["preflight"]["six_scholar"]["ibn_kathir_resolved_holds"]==0
assert d["preflight"]["pr470"]["live_correction_applied"] is False
a={x["type"]:x for x in d["anchors"]}
assert a["repository_seeder_commit"]["created_at_utc"]=="2026-06-04T17:18:47Z"
assert a["live_select_readback"]["fetched_at_utc"]=="2026-06-04T19:56:28.898801Z"
assert a["live_select_readback"]["source_url"] is None
assert a["live_select_readback"]["content_md5"]=="56aa011d81a20c7c3a557d76a6305007"
assert "mutable main" in a["seeder_source"]["observation"]
assert a["current_external_payload"]["file_blob_sha"]=="48c028dca52ae288ddc0a3b7cfcb502bf143aa3e"
assert "2 hours, 37 minutes, 41.898801 seconds" in d["observation"]["time_order"]
assert "does not prove script execution" in d["observation"]["conclusion"]
assert "source_url is NULL" in d["observation"]["counterevidence"]
assert len(d["limits"])==4
assert d["status"]=={"staged":True,"reviewed":False,"published":False,"ui_validated":False,"live_database_written":False,"holds_cleared":0}
assert d["live_readback"]["operation"]=="SELECT only" and d["live_readback"]["writes"]==0
assert d["unresolved"]["active_holds"]==48 and d["unresolved"]["ibn_kathir_active_holds"]==8
assert d["unresolved"]["ibn_kathir_resolved_holds"]==0
print("PASS: timestamp supports candidacy only; null source URL and absent run record preserve the provenance hold.")
